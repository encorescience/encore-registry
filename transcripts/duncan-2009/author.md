# duncan-2009 · author · run 52802362490

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper docs entries claims entries/fouke-2025; wc docs/*.md README.md claims/duncan-2009.yaml paper/*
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

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/duncan-2009.yaml"
}
```

```
1	# Claims for Duncan et al. (2009), "Consistency and variability in
2	# functional localisers", NeuroImage, doi:10.1016/j.neuroimage.2009.03.014.
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the full text as served by PubMed Central (PMC2686646, JATS flattened), with the
8	# Methods, Tables 1 to 3 and all figure legends. The text cites no supplement. No PDF was
9	# supplied and the figure images could not be fetched, so what only the images show was not
10	# read: the bar heights of Figure 2D and which pairs carry its asterisk, and in Figure 3 the
11	# mean ratios at Z > 2.3 and Z > 3.09 and the white numbers of included subjects. No claim
12	# gives a value for these. The dataset was not looked at beyond its title on OpenNeuro, "Word
13	# and object processing".
14	#
15	# Code: the paper links no analysis code. It names FSL 4.0 and Freesurfer, third-party tools.
16	# None was read, so nothing below is settled by code.
17	#
18	# Data the paper used
19	# - 45 healthy, right-handed, monolingual English speakers (23 M, 22 F; 19 to 38 years, mean 25).
20	#   The paper reports no exclusions from the imaging analyses. If the dataset holds another
[... 764 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt; cat docs/archives/openneuro.md; ls questions papers papers/datasets | head -20; cat papers/datasets/duncan-2009.yaml; ls papers/author-notes
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md docs/design.md; nproc; free -g; df -h .; which python uv fsl; python --version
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
[... 447 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat README.md entry.yaml requirements.in; cat omr.py | head -150; python -c "
import json
for c in json.load(open('reproduce_fouke_2025.ipynb'))['cells']:
    print('=====',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:1800])
" | head -500; cat ../../attempts/fouke-2025-01.yaml | head -330; ls ../../tools ../../schemas
```

```
<persisted-output>
Output too large (61.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec718e44-a06a-42cb-8dde-04c7366ea5db/tool-results/b0mdp06ig.txt

Preview (first 2KB):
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
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
s=open('paper/10.1016-j.neuroimage.2009.03.014.txt').read()
i=s.find('In most cases this involves'); j=s.find('Finally, it is possible to combine peak')
print(s[i:i+200]); k=s.find('## Method'); print(s[k:j])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python - <<'E'
s=open('paper/10.1016-j.neuroimage.2009.03.014.txt').read()
j=s.find('The remainder fell within those two extremes. In other words, for one quarter'); r=s.find('## References')
print(len(s),r); print(s[j:j+22000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat docs/archives/openneuro.md; cat papers/datasets/duncan-2009.yaml; ls questions | head -3; ls papers/author-notes 2>&1| head; ls tools schemas
```

```
# OpenNeuro

- **Datasets.** An OpenNeuro dataset, named by its accession number:
  `https://openneuro.org/datasets/ds002778` is `OPENNEURO:ds002778`, in folders
  `openneuro-ds002778`. Every dataset is in BIDS, mostly human MRI, EEG, MEG
  and iEEG. The registry's list, `targets/openneuro.json`, is built from
  chosen accession numbers by `tools/build_openneuro_targets.py`, which reads
  each snapshot's metadata and file tree from OpenNeuro's GraphQL API and
  records its layout (how many files of each BIDS kind, with their sizes),
  the BIDS validator's errors, whether it has events files and derivatives,
  and its top-level files with their checksums; for now it holds three
  datasets with a paper in PubMed Central, one each of scalp EEG, iEEG and
  fMRI, to test the pipeline on OpenNeuro. A dataset names its paper in
  several places, none required: the paper DOI fields of OpenNeuro's metadata
  (`associatedPaperDOI`, and `openneuroPaperDOI`, which is often a whole
  citation), and `ReferencesAndLinks` and `HowToAcknowledge` in
  `dataset_description.json`, as DOIs, PubMed links, journal links or bare
  citations. The builder reads DOIs, PubMed ids and Nature links from all of
  them; otherwise give the paper's DOI to the builder (`<id>=<paper DOI>`).
- **Versions.** A snapshot, tagged `1.0.5` (older datasets also have
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/fouke-2025/{entry.yaml,requirements.in}; head -c 9000 attempts/fouke-2025-01.yaml; grep -n -A25 "^provenance\|^inputs\|^findings\|^verifications" attempts/fouke-2025-01.yaml | head -120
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
[... 279 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
for c in json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))['cells'][:14]:
    print('=====',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:1800])
E
```

```
===== markdown {} 55a2264c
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
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
s=open('paper/10.1016-j.neuroimage.2009.03.014.txt').read()
j=s.find('Here we investigated'); 
import re
for h in re.finditer(r'^#+ .*$',s,re.M): print(h.start(),h.group())
a=s.find('## Materials'); a=a if a>0 else s.find('Experimental paradigm')
b=s.find('Finally, it is possible to combine peak')
print(s[a:b])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import requests,json,collections,re,sys
q='query{snapshot(datasetId:"ds000107",tag:"%s"){description{Name ReferencesAndLinks HowToAcknowledge BIDSVersion} files(recursive:true){filename size annexed directory id urls}}}'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":"{dataset(id:\"ds000107\"){snapshots{tag created}}}"}).json();print(r)
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q%"00001"}).json()
s=r["data"]["snapshot"];print(s["description"])
F=[f for f in s["files"] if not f["directory"]]
json.dump(F,open(sys.argv[1]+"/files.json","w"))
print(len(F),sum(f["size"] for f in F)/1e9)
print(collections.Counter(re.sub(r"\d\d+","N",f["filename"]) for f in F))
top=[f for f in F if "/" not in f["filename"]]
for f in top: print(f["filename"],f["size"],f["urls"])
for f in F[:]:
    if "sub-01" in f["filename"]: print(f)
for f in top:
    if f["size"]<20000: print("=====",f["filename"]);print(requests.get(f["urls"][0]).text)
for f in F:
    if "sub-01" in f["filename"] and f["filename"].endswith("tsv"): print(requests.get(f["urls"][0]).text[:3000])
E
python $TMPDIR/w/ls.py $TMPDIR/w
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/w/ls.py", line 1, in <module>
    import requests,json,collections,re,sys
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; echo $W; uv venv -q --python 3.12 $W/venv && VIRTUAL_ENV=$W/venv uv pip install -q numpy scipy pandas nibabel nilearn requests fsspec aiohttp matplotlib statsmodels antspyx numba joblib 2>&1 | tail -5; $W/venv/bin/python $W/ls.py $W; cat entries/fouke-2025/requirements.lock.txt | head -8; grep -n "python" tools/entry.py | head -40
```

```
/tmp/claude-1001/w
           File "<string>", line 50, in <module>
           File "<string>", line 47, in _guard_py_ver
         RuntimeError: Cannot install on Python version 3.12.16; only versions >=3.6,<3.10 are supported.

hint: Build failures usually indicate a problem with the package or the build environment
Traceback (most recent call last):
  File "/tmp/claude-1001/w/ls.py", line 1, in <module>
    import requests,json,collections,re,sys
ModuleNotFoundError: No module named 'requests'
# This file was autogenerated by uv via the following command:
#    uv pip compile --python-version 3.13 requirements.in -o requirements.lock.txt
acres==0.5.0
    # via bidsschematools
aiohappyeyeballs==2.7.1
    # via aiohttp
aiohttp==3.14.5
    # via nwbinspector
3:    python tools/entry.py lock  entries/<name>   # pin the environment
4:    python tools/entry.py check entries/<name>   # validate metadata and conventions
[... 38 more lines not kept]
```

**Agent**

The paper and claims are clear. This is a full fMRI preprocessing job (45+ subjects, two runs each), so I'm building the environment and surveying the dataset first.

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; uv venv -q --clear --python 3.13 $W/venv && export VIRTUAL_ENV=$W/venv; uv pip install -q numpy scipy pandas nibabel nilearn requests fsspec aiohttp matplotlib statsmodels joblib 2>&1 | tail -5; uv pip install --only-binary :all: antspyx "numba>=0.61" 2>&1 | tail -12;  $W/venv/bin/python $W/ls.py $W; date -u
```

```
If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 7 packages in 2.44s
 + antspyx==0.6.3
 + llvmlite==0.50.0
 + numba==0.68.1
 - numpy==2.6.0
 + numpy==2.3.5
 + pyyaml==6.0.5
 - scipy==1.18.1
 + scipy==1.15.3
 + webcolors==26.12.1
{'data': {'dataset': {'snapshots': [{'tag': '58054c33cce88d000ca33620', 'created': '2018-07-14T01:56:57.000Z'}, {'tag': '00001', 'created': '2018-07-14T01:59:50.000Z'}]}}, 'extensions': {'openneuro': {'version': '5.14.0'}}}
{'Name': 'Word and object processing', 'ReferencesAndLinks': ['Duncan, K.J., Pattamadilok, C., Knierim, I., Devlin, J.T. (2009). Consistency and variability in functional localisers. Neuroimage, 46(4):1018-26. doi: 10.1016/j.neuroimage.2009.03.014'], 'HowToAcknowledge': None, 'BIDSVersion': '1.0.0'}
252 3.372249776
Counter({'sub-N/func/sub-N_task-onebacktask_run-N_bold.nii.gz': 98, 'sub-N/func/sub-N_task-onebacktask_run-N_events.tsv': 98, 'sub-N/anat/sub-N_T1w.nii.gz': 49, 'CHANGES': 1, 'README': 1, 'dataset_description.json': 1, '.gitattributes': 1, 'task-onebacktask_bold.json': 1, '.datalad/.gitattributes': 1, '.datalad/config': 1})
CHANGES 90 ['https://openneuro.org/crn/datasets/ds000107/objects/9c88ca9e0d1de35293400a2c8a560b33ddff5b02?filename=CHANGES']
README 969 ['https://openneuro.org/crn/datasets/ds000107/objects/66368b11f42cc5f1f4627a1a61014393ca510e40?filename=README']
dataset_description.json 852 ['https://openneuro.org/crn/datasets/ds000107/objects/7ae927411dee810cf6eb66d5e4f66d09fa2cf873?filename=dataset_description.json']
.gitattributes 284 ['https://openneuro.org/crn/datasets/ds000107/objects/9033cfb3fffc6cd7fc6678ff17eddba7acb2fcd0?filename=.gitattributes']
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cat > $W/survey.py <<'E'
import json,sys,io,requests,pandas as pd,numpy as np,collections,fsspec,nibabel as nib,gzip,zlib
from concurrent.futures import ThreadPoolExecutor
W=sys.argv[1]; F=json.load(open(W+"/files.json"))
def get(f):
    for _ in range(4):
        r=requests.get(f["urls"][0])
        if r.ok: return r.text
    raise Exception(f["filename"])
ev=[f for f in F if f["filename"].endswith("events.tsv")]
with ThreadPoolExecutor(8) as p: T=list(p.map(get,ev))
D=[]
for f,t in zip(ev,T):
    d=pd.read_csv(io.StringIO(t),sep="\t",dtype=str,keep_default_na=False); d["sub"]=f["filename"][:6]; d["run"]=int(f["filename"].split("run-")[1][:2]); D.append(d)
print(collections.Counter(tuple(d.columns) for d in D)); 
D=pd.concat(D); D.to_pickle(W+"/ev.pkl")
print(D.groupby(["trial_type","2" if "2" in D else "1"]).size() if False else "")
print(D.head(3)); 
print(D.groupby(["sub","run"]).size().value_counts())
print(D.groupby(["trial_type","1"]).size())
def hdr(f):
    r=requests.get(f["urls"][0],headers={"Range":"bytes=0-3000"}); b=zlib.decompressobj(31).decompress(r.content)
    h=nib.Nifti1Header.from_fileobj(io.BytesIO(b[:348])); return f["filename"],h.get_data_shape(),tuple(np.round(h.get_zooms(),3)),h.get_data_dtype(),nib.aff2axcodes(h.get_best_affine()),int(h["qform_code"]),int(h["sform_code"]),h.get_best_affine().round(1).tolist(),h.get_xyzt_units()
nii=[f for f in F if f["filename"].endswith("nii.gz")]
with ThreadPoolExecutor(8) as p: H=list(p.map(hdr,nii))
c=collections.Counter((h[0].split("_")[-1],)+h[1:7]+(h[8],) for h in H); [print(k,v) for k,v in c.items()]
print(H[0],H[1])
ids=collections.Counter(f["id"] for f in F); print("dups",[f["filename"] for f in F if ids[f["id"]]>1])
E
$W/venv/bin/python $W/survey.py $W
```

```
Counter({('onset', 'duration', 'trial_type', '0', '1', '2', '3', 'sub', 'run'): 96, ('onset', 'duration', 'trial_type', 'sub', 'run'): 2})

   onset duration trial_type      0  1   2    3     sub  run
0  0.000    0.350      Words   mist  1  NR   NR  sub-49    1
1  1.000    0.350      Words  otter  1  NR   NR  sub-49    1
2  2.000    0.350      Words  otter  1  34  719  sub-49    1
384    95
768     2
339     1
Name: count, dtype: int64
trial_type         1
Consonant strings  4    9200
Objects            2    9200
Scrambled objects  3    9203
Words              1    9216
dtype: int64
('bold.nii.gz', (64, 64, 35, 165), (np.float32(3.0), np.float32(3.0), np.float32(3.0), np.float32(3.0)), dtype('<i2'), ('R', 'A', 'S'), 1, 1, ('mm', 'sec')) 43
('bold.nii.gz', (64, 64, 35, 166), (np.float32(3.0), np.float32(3.0), np.float32(3.0), np.float32(3.0)), dtype('<i2'), ('R', 'A', 'S'), 1, 1, ('mm', 'sec')) 44
('T1w.nii.gz', (256, 256, 192), (np.float32(1.0), np.float32(1.0), np.float32(1.0)), dtype('<i2'), ('L', 'A', 'S'), 2, 2, ('mm', 'sec')) 24
('bold.nii.gz', (64, 64, 35, 163), (np.float32(3.0), np.float32(3.0), np.float32(3.0), np.float32(3.0)), dtype('<i2'), ('R', 'A', 'S'), 1, 1, ('mm', 'sec')) 2
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cat > $W/ev.py <<'E'
import sys,pandas as pd,numpy as np
W=sys.argv[1]; D=pd.read_pickle(W+"/ev.pkl").reset_index(drop=True)
g=D.groupby(["sub","run"]).size(); odd=g[g!=384].index.tolist(); print(g[g!=384])
bad=D[D["0"].isna()]; print(bad.groupby(["sub","run"]).size()); print(bad.head(12)); print(bad["trial_type"].value_counts())
D=D[~D["0"].isna()].copy()
for s,r in odd:
    d=D[(D["sub"]==s)&(D.run==r)]; print(s,r,len(d)); print(d.iloc[[0,1,2,382,383,384,385,386] if len(d)>390 else [0,1,-2,-1]])
D["on"]=D.onset.astype(float)
print(D.duration.value_counts())
D["scr"]=D["0"].str.startswith("scram"); D["vow"]=D["0"].str.contains("[aeiou]",regex=True)
print(D.groupby(["trial_type","scr","vow"]).size())
print(D[(D.trial_type=="Objects")&D.vow]["0"].unique()[:20], D[(D.trial_type=="Words")&~D.vow]["0"].unique(), D[(D.trial_type=="Scrambled objects")&~D.vow]["0"].unique())
for t in D.trial_type.unique(): print(t,D[D.trial_type==t]["0"].value_counts().index[:15].tolist(), D[D.trial_type==t]["0"].nunique())
print(D["2"].value_counts().head(30)); D["rt"]=pd.to_numeric(D["3"],errors="coerce"); print(D.rt.describe())
print(D["3"][D.rt.isna()].value_counts().head())
# responses
r=D.assign(resp=D.rt.notna()).groupby(["sub","run"]).resp.sum().unstack(); print(r.T.to_string())
# order of blocks & timing
D["blk"]=(D.groupby(["sub","run"])["trial_type"].transform(lambda x:(x!=x.shift()).cumsum()))
b=D.groupby(["sub","run","blk"]).agg(t=("trial_type","first"),on=("on","first"),off=("on","last"),n=("on","size")).reset_index()
print(b.n.value_counts()); x=b[(b["sub"]=="sub-01")]; print(x.to_string())
print(D.groupby(["sub","run"]).on.max().describe())
o=b.sort_values(["sub","run","on"]).groupby(["sub","run"]).t.apply(lambda s:"".join({"Words":"W","Objects":"o","Scrambled objects":"s","Consonant strings":"c"}[q] for q in s)); print(o.unstack().to_string())
f=D.sort_values(["sub","run","on"]).groupby(["sub","run"]).apply(lambda d: d["0"].iloc[:3].str.cat(sep=",")+" "+str(round(d.on.sum(),1))+" "+str(d.rt.sum())); print(f.unstack().to_string())
E
$W/venv/bin/python -W ignore $W/ev.py $W
```

```
Exit code 1
sub     run
sub-41  2      339
sub-43  1      768
        2      768
dtype: int64
sub     run
sub-43  1      768
        2      768
dtype: int64
       onset duration trial_type    0    1    2    3     sub  run
4608   0.000    0.350      Words  NaN  NaN  NaN  NaN  sub-43    1
4609   1.000    0.350      Words  NaN  NaN  NaN  NaN  sub-43    1
4610   2.000    0.350      Words  NaN  NaN  NaN  NaN  sub-43    1
4611   3.100    0.350      Words  NaN  NaN  NaN  NaN  sub-43    1
4612   4.100    0.350      Words  NaN  NaN  NaN  NaN  sub-43    1
4613   5.100    0.350      Words  NaN  NaN  NaN  NaN  sub-43    1
4614   6.100    0.350      Words  NaN  NaN  NaN  NaN  sub-43    1
4615   7.100    0.350      Words  NaN  NaN  NaN  NaN  sub-43    1
4616   8.200    0.350      Words  NaN  NaN  NaN  NaN  sub-43    1
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; sed -i 's/^for s,r in odd:/for s,r in []:/' $W/ev.py; sed -i '/^D=D\[~D/i q=D[(D["sub"]=="sub-43")]\nfor r in (1,2):\n    q1=q[q.run==r]; o=q1.onset.astype(float).values; print("sub43",r,o[:3],o[380:390],o[-3:], len(np.unique(o))); s1=(q1.trial_type!=q1.trial_type.shift()); print(q1[s1][["onset","trial_type"]].to_string())' $W/ev.py
$W/venv/bin/python -W ignore $W/ev.py $W; date -u
```

```
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec718e44-a06a-42cb-8dde-04c7366ea5db/tool-results/b0ldzoftv.txt

Preview (first 2KB):
sub     run
sub-41  2      339
sub-43  1      768
        2      768
dtype: int64
sub     run
sub-43  1      768
        2      768
dtype: int64
       onset duration trial_type    0    1    2    3     sub  run
4608   0.000    0.350      Words  NaN  NaN  NaN  NaN  sub-43    1
4609   1.000    0.350      Words  NaN  NaN  NaN  NaN  sub-43    1
4610   2.000    0.350      Words  NaN  NaN  NaN  NaN  sub-43    1
4611   3.100    0.350      Words  NaN  NaN  NaN  NaN  sub-43    1
4612   4.100    0.350      Words  NaN  NaN  NaN  NaN  sub-43    1
4613   5.100    0.350      Words  NaN  NaN  NaN  NaN  sub-43    1
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec718e44-a06a-42cb-8dde-04c7366ea5db/tool-results/b0ldzoftv.txt; python - $F <<'E'
import sys
s=open(sys.argv[1]).read()
i=s.find('sub43 2'); print(s[2000:2300]); print(s[i:i+500]); j=s.find('duration\n',i); print(s[j:j+30000])
E
```

```
cts
4901  354.600  Scrambled objects
4902  355.000            Objects
4903  355.700  Scrambled objects
4904  356.000            Objects
4905  356.900  Scrambled objects
4906  357.000            Objects
4907  358.000  Scrambled objects
4908  358.000            Objects
4910  359.100  Scrambled objects
sub43 2 [-75.1 -74.1 -73.1] [200.2 200.4 201.2 201.4 202.2 202.4 203.3 203.4 204.4 204.4] [484.7 485.7 486.7] 736
        onset         trial_type
5376  -75.100            Objects
5392  -58.900  Consonant strings
5408  -42.200  Scrambled objects
5424  -24.800              Words
5440    0.000            Objects
5446    6.000  Scrambled objects
5447    6.200            Objects
5448    7.100  Scrambled objects
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cat > $W/tf.py <<'E'
import requests,re
r=requests.get("https://templateflow.s3.amazonaws.com/?list-type=2&prefix=tpl-MNI152NLin6Asym/&max-keys=1000").text
print(len(r)); 
for k in re.findall(r"<Key>(.*?)</Key>.*?<Size>(.*?)</Size>",r): print(k)
r=requests.get("https://templateflow.s3.amazonaws.com/?versions&prefix=tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_desc-brain_T1w").text
print(r[:1500])
E
$W/venv/bin/python $W/tf.py | cut -c1-1500
ls $W/venv/lib/python3.13/site-packages/nilearn/datasets/data
```

```
103516
('tpl-MNI152NLin6Asym/.datalad/.gitattributes', '132')
('tpl-MNI152NLin6Asym/.datalad/config', '63')
('tpl-MNI152NLin6Asym/.gitattributes', '337')
('tpl-MNI152NLin6Asym/.github/workflows/update-superdataset.yml', '798')
('tpl-MNI152NLin6Asym/.renames.tsv', '14248')
('tpl-MNI152NLin6Asym/CHANGES', '14376')
('tpl-MNI152NLin6Asym/LICENSE', '3066')
('tpl-MNI152NLin6Asym/README.md', '10547')
('tpl-MNI152NLin6Asym/atlas-Buckner2011_description.json', '651')
('tpl-MNI152NLin6Asym/atlas-Diedrichsen2009_description.json', '765')
('tpl-MNI152NLin6Asym/atlas-HCP_description.json', '660')
('tpl-MNI152NLin6Asym/atlas-HOCPAL_description.json', '761')
('tpl-MNI152NLin6Asym/atlas-HOCPA_description.json', '778')
('tpl-MNI152NLin6Asym/atlas-HOSPA_description.json', '784')
('tpl-MNI152NLin6Asym/atlas-Schaefer2018_description.json', '699')
('tpl-MNI152NLin6Asym/docs/atlases/Buckner2011.md', '5082')
('tpl-MNI152NLin6Asym/docs/atlases/Diedrichsen2009.md', '4856')
('tpl-MNI152NLin6Asym/docs/atlases/HCP.md', '7351')
('tpl-MNI152NLin6Asym/docs/atlases/HOCPA.md', '6383')
[... 283 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cat > $W/look.py <<'E'
import json,sys,requests,gzip,io,numpy as np,nibabel as nib,ants,time
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
W=sys.argv[1]; F={f["filename"]:f for f in json.load(open(W+"/files.json"))}
def img(n):
    b=gzip.decompress(requests.get(F[n]["urls"][0]).content); return nib.Nifti1Image.from_bytes(b)
fig,ax=plt.subplots(6,6,figsize=(18,18))
for i,s in enumerate(["sub-01","sub-16","sub-21"]):
    t=time.time(); b=img(f"{s}/func/{s}_task-onebacktask_run-01_bold.nii.gz"); a=img(f"{s}/anat/{s}_T1w.nii.gz"); print(time.time()-t,b.shape,a.shape,a.affine.round(1).tolist())
    d=np.asarray(b.dataobj,dtype=np.float32); g=d.reshape(-1,d.shape[-1]).mean(0); print(g[:8].round(1),g[-6:].round(1), g.std())
    A=np.asarray(a.dataobj); print("T1 zero frac",(A==0).mean(),A.max()); m=d.mean(-1)
    for j,(V,z) in enumerate([(m,m.shape),(A,A.shape)]):
        x,y,zz=z
        for k,sl in enumerate([V[x//2],V[:,y//2],V[:,:,zz//2]]): ax[2*i+j,k].imshow(np.rot90(sl),cmap="gray"); ax[2*i+j,k].set_title(f"{s} {['bold','T1'][j]}")
    ax[2*i,3].plot(g)
plt.tight_layout(); plt.savefig(W+"/look.png",dpi=50)
E
$W/venv/bin/python $W/look.py $W
```

```
0.9944624900817871 (64, 64, 35, 164) (256, 256, 192) [[-1.0, 0.0, 0.0, 125.0], [0.0, 1.0, 0.0, -144.0], [0.0, 0.0, 1.0, -99.0], [0.0, 0.0, 0.0, 1.0]]
[293.6 293.4 293.6 293.1 292.8 293.3 293.3 294.2] [296.2 295.6 296.2 296.5 296.1 296.9] 0.8763642
T1 zero frac 0.5786125659942627 794
0.8517940044403076 (64, 64, 35, 165) (256, 208, 208) [[-1.0, 0.0, 0.0, 128.0], [0.0, 1.0, 0.0, -103.0], [0.0, 0.0, 1.0, -135.0], [0.0, 0.0, 0.0, 1.0]]
[309.6 309.1 309.  308.7 308.5 308.4 308.4 308.8] [311.6 311.6 311.7 311.7 311.5 311.8] 1.0024409
T1 zero frac 0.43494067671736314 844
0.8025753498077393 (64, 64, 35, 165) (256, 208, 208) [[-1.0, 0.0, 0.0, 128.0], [0.0, 1.0, 0.0, -103.0], [0.0, 0.0, 1.0, -135.0], [0.0, 0.0, 0.0, 1.0]]
[351.3 352.1 353.1 352.3 352.3 352.1 351.8 351.5] [353.8 354.3 353.4 353.1 354.2 354.6] 0.64992476
T1 zero frac 0.43494067671736314 844
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/look.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; mkdir -p entries/duncan-2009; cat > entries/duncan-2009/localiser.py <<'E'
"""Loading and analysis of OPENNEURO:ds000107 (snapshot 00001) for Duncan et al. (2009).

FSL 4.0, which the paper used, cannot be installed from a Python lock file, so its steps are written
here after the publications the paper cites and FSL's documentation. Each parameter's source is given
where it is set: M1 to M7 are the shared methods in the opening comment of claims/duncan-2009.yaml
(which cite the paper); "standard choice" marks a detail that the paper leaves open and that is not
expected to change an outcome; the open details that could change one are run under every reading.

Nothing is written to disk except the small temporary transform files ANTs makes itself.
"""
import gzip
import hashlib
import io
import os
import time
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import nibabel as nib
import numpy as np
import pandas as pd
import requests
from scipy import ndimage, special, stats

DATASET, SNAPSHOT = "ds000107", "00001"
TR = 3.0                    # s; task-onebacktask_bold.json and the paper (Methods, Functional imaging)
N_DISCARD = 2               # M1: first two images of each run discarded
FWHM = 6.0                  # mm; M1
HIGHPASS_S = 100.0          # s; M1 reading (b), the FSL default cut-off
CONDITIONS = ["words", "consonants", "objects", "scrambled"]
# The conditions are named from the stimuli (column "0" of the events files), not from trial_type,
# whose labels are wrong for three of the four codes (see the notebook's data check).
CODE_TO_CONDITION = {"1": "words", "2": "consonants", "3": "objects", "4": "scrambled"}
LABEL_TO_CODE = {"Words": "1", "Objects": "2", "Scrambled objects": "3", "Consonant strings": "4"}
CONTRASTS = {               # weights on CONDITIONS
    "words": [1, 0, 0, 0],                  # [words > fixation], M1
    "objects": [0, 0, 1, -1],               # [objects > scrambled objects], M1
    "objects_words": [-1, 0, 1, 0],         # claims group-ventral-..., group-lateral-objects-over-words
    "words_consonants": [1, -1, 0, 0],      # claim words-over-consonants-group-only
    "objects_fix": [0, 0, 1, 0],            # effect sizes of Figure 2D
}
FILTERS = ["none", "hp100"]                 # M1 readings (a) and (b)

# M4: limits of the two masks, mm
BOXES = {"ventral": ((-54, -30), (-70, -45), (-30, -4)), "lateral": ((-56, -33), (-89, -67), (-20, 4))}

# Outside inputs: the MNI-152 template of FSL and the Harvard-Oxford atlas on it, from TemplateFlow's
# versioned bucket. The size and version id pin each.
TEMPLATEFLOW = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_"


# ---------------------------------------------------------------- reading

def _get(url, headers=None):
    for attempt in range(6):
        try:
            r = requests.get(url, headers=headers, timeout=180)
            if r.ok:
                return r.content
        except requests.RequestException:
            pass
        time.sleep(2 ** attempt)
    raise IOError(f"could not read {url}")


def list_files():
    """{filename: record} of the pinned snapshot, from OpenNeuro's API."""
    query = ('query{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true)'
             '{filename size annexed directory id urls}}}' % (DATASET, SNAPSHOT))
    for attempt in range(6):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": query}, timeout=120)
        if r.ok and r.json().get("data"):
            break
        time.sleep(2 ** attempt)
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def read_bytes(record):
    """The file's bytes, checked against the checksum in its id."""
    content = _get(record["urls"][0])
    if record["annexed"]:
        assert hashlib.md5(content).hexdigest() == record["id"].split("--")[1].split(".")[0]
    else:
        assert hashlib.sha1(b"blob %d\0" % len(content) + content).hexdigest() == record["id"]
    return content


def read_nifti(record):
    return nib.Nifti1Image.from_bytes(gzip.decompress(read_bytes(record)))


def read_template(name, version_id):
    return nib.Nifti1Image.from_bytes(gzip.decompress(_get(f"{TEMPLATEFLOW}{name}?versionId={version_id}")))


def bold_name(sub, run):
    return f"{sub}/func/{sub}_task-onebacktask_run-{run:02d}_bold.nii.gz"


def events_name(sub, run):
    return f"{sub}/func/{sub}_task-onebacktask_run-{run:02d}_events.tsv"


def read_events(record):
    """An events file as it is: onset, trial_type, item, code, key, rt (ms)."""
    d = pd.read_csv(io.BytesIO(read_bytes(record)), sep="\t", dtype=str, keep_default_na=False)
    d = d.rename(columns={"0": "item", "1": "code", "2": "key", "3": "rt"})
    d["onset"] = d.onset.astype(float)
    if "item" not in d:                     # sub-43: only onset, duration and trial_type
        d["item"], d["code"], d["key"], d["rt"] = None, d.trial_type.map(LABEL_TO_CODE), None, None
    d["rt"] = pd.to_numeric(d.rt, errors="coerce")
    d["condition"] = d.code.map(CODE_TO_CONDITION)
    return d
E
cat >> entries/duncan-2009/localiser.py <<'E'


# ---------------------------------------------------------------- first level (M1)

def _rigid(p, centre):
    """4x4 matrix of a rigid motion (3 rotations in rad, 3 translations in voxels) about a centre."""
    cx, sx, cy, sy, cz, sz = np.cos(p[0]), np.sin(p[0]), np.cos(p[1]), np.sin(p[1]), np.cos(p[2]), np.sin(p[2])
    R = (np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
         @ np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]))
    m = np.eye(4)
    m[:3, :3], m[:3, 3] = R, centre - R @ centre + p[3:]
    return m


def _params(m, centre):
    R = m[:3, :3]
    r = np.array([np.arctan2(-R[1, 2], R[2, 2]), np.arcsin(np.clip(R[0, 2], -1, 1)), np.arctan2(-R[0, 1], R[0, 0])])
    return np.r_[r, m[:3, 3] - centre + R @ centre]


def realign(data, mask, n_iter=12, tol=1e-4):
    """Rigid realignment to the middle volume (MCFLIRT's default reference), voxels isotropic.

    Least squares with a free intensity scale, by inverse compositional Gauss-Newton on images smoothed
    at 4 mm; resampled once with trilinear interpolation. Replaces MCFLIRT (Jenkinson et al. 2002).
    Returns the realigned data and the six parameters per volume (rad, voxels).
    """
    nt = data.shape[3]
    s = 4.0 / 2.3548 / 3.0
    ref = ndimage.gaussian_filter(data[..., nt // 2], s)
    inner = ndimage.binary_erosion(mask, iterations=1)
    inner[:, :, [0, 1, -2, -1]] = False
    x = np.argwhere(inner).astype(np.float64)
    centre = x.mean(0)
    g = np.stack([gr[inner] for gr in np.gradient(ref)], 1)
    d = x - centre
    f = ref[inner]
    J = np.column_stack([g[:, 2] * d[:, 1] - g[:, 1] * d[:, 2], g[:, 0] * d[:, 2] - g[:, 2] * d[:, 0],
                         g[:, 1] * d[:, 0] - g[:, 0] * d[:, 1], g, f])
    H = np.linalg.inv(J.T @ J) @ J.T
    xh = np.column_stack([x, np.ones(len(x))]).T
    grid = np.indices(data.shape[:3]).reshape(3, -1)
    grid = np.vstack([grid, np.ones(grid.shape[1])])
    out, params = np.empty(data.shape, np.float32), np.zeros((nt, 6))
    order = list(range(nt // 2, nt)) + list(range(nt // 2 - 1, -1, -1))
    m = np.eye(4)
    for t in order:
        if t == nt // 2 - 1:
            m = np.eye(4)
        v = ndimage.gaussian_filter(data[..., t], s)
        for _ in range(n_iter):
            w = ndimage.map_coordinates(v, (m @ xh)[:3], order=1, mode="nearest")
            step = H @ (w - f)
            m = m @ np.linalg.inv(_rigid(step[:6], centre))
            if np.abs(step[:6] * np.r_[[20] * 3, [1] * 3]).max() < tol * 10:
                break
        params[t] = _params(m, centre)
        out[..., t] = ndimage.map_coordinates(data[..., t], (m @ grid)[:3], order=1, mode="nearest").reshape(data.shape[:3])
    return out, params


def brain_mask_epi(mean):
    """Largest component above a threshold (Otsu on the mean image), closed and filled; replaces BET."""
    v = ndimage.gaussian_filter(mean, 0.7)
    h, e = np.histogram(v, 256)
    c = (e[:-1] + e[1:]) / 2
    w1, m1 = np.cumsum(h), np.cumsum(h * c)
    w2 = w1[-1] - w1
    with np.errstate(all="ignore"):
        between = w1 * w2 * (m1 / w1 - (m1[-1] - m1) / w2) ** 2
    m = v > 0.8 * c[np.nanargmax(between)]
    m = ndimage.binary_opening(m, iterations=1)
    lab, n = ndimage.label(m)
    m = lab == 1 + np.argmax(ndimage.sum(m, lab, range(1, n + 1)))
    m = ndimage.binary_closing(np.pad(m, 3), iterations=2)[3:-3, 3:-3, 3:-3]
    return ndimage.binary_fill_holes(m)


def double_gamma(t):
    """FSL's double gamma response (lags 6 and 16 s, sds 2.449 and 4 s, ratio 6), after Glover (1999)."""
    a = stats.gamma.pdf(t, (6 / 2.449) ** 2, scale=2.449 ** 2 / 6)
    b = stats.gamma.pdf(t, (16 / 4) ** 2, scale=4 ** 2 / 16)
    return a - b / 6


def blocks(events):
    """(condition, start, stop) of each run of 16 consecutive trials of a condition, from the recorded onsets.

    A trial is a 350 ms stimulus after a 650 ms fixation cross, one per second (Methods, Experimental
    paradigm); a block runs from its first stimulus to 1 s after its last one.
    """
    e = events.sort_values("onset")
    new = (e.condition != e.condition.shift()) | (e.onset.diff() > 5)
    g = e.groupby(new.cumsum())
    return [(d.condition.iloc[0], d.onset.iloc[0], d.onset.iloc[-1] + 1.0) for _, d in g]


def design(events, n_vols, shift=0.0, dt=0.1):
    """Block regressors at the middle of each volume after the discarded ones (FSL's convention)."""
    n = int(round(n_vols * TR / dt))
    X = np.zeros((n, 4))
    t = np.arange(n) * dt
    for c, a, b in blocks(events):
        X[(t >= a + shift - 1e-9) & (t < b + shift - 1e-9), CONDITIONS.index(c)] = 1
    h = double_gamma(np.arange(0, 32, dt)) * dt
    X = np.stack([np.convolve(x, h)[:n] for x in X.T], 1)
    return X[(np.arange(N_DISCARD, n_vols) * TR + TR / 2).__truediv__(dt).round().astype(int)]


def highpass_matrix(n):
    """FSL's high-pass: subtract a Gaussian-weighted local straight line (sigma half the cut-off)."""
    sigma = HIGHPASS_S / 2 / TR
    t = np.arange(n)
    M = np.zeros((n, n))
    for i in t:
        w = np.exp(-0.5 * ((t - i) / sigma) ** 2)
        d = t - i
        s0, s1, s2 = w.sum(), (w * d).sum(), (w * d * d).sum()
        M[i] = w * (s2 - s1 * d) / (s0 * s2 - s1 ** 2)
    return np.eye(n) - M


def t_to_z(t, dof):
    """Signed Z of a t value, through the logarithm of its tail so that large values do not overflow."""
    t = np.asarray(t, float)
    p = 0.5 * special.betainc(dof / 2, 0.5, dof / (dof + t ** 2))
    return np.sign(t) * -special.ndtri_exp(np.log(np.maximum(p, 1e-300)))


def film(Y, X, mask, C):
    """Prewhitened GLM after Woolrich et al. (2001), as in FSL's FILM.

    Y: voxels x time in `mask`; X: time x regressors; C: contrasts x regressors. The residuals'
    autocorrelation is tapered (Tukey, sqrt(T) lags), smoothed within the brain (Gaussian, sigma 5 mm,
    in place of SUSAN) and inverted per voxel in the frequency domain. Returns cope, varcope, dof.
    """
    n = len(X)
    Y = Y - Y.mean(1, keepdims=True)
    X = X - X.mean(0)
    R = Y - (Y @ np.linalg.pinv(X).T) @ X.T
    M = int(round(np.sqrt(n)))
    pad = 2 ** int(np.ceil(np.log2(2 * n)))
    F = np.fft.rfft(R, pad, axis=1)
    ac = np.fft.irfft(F.real ** 2 + F.imag ** 2, pad, axis=1)[:, :M]
    ac = ac / np.maximum(ac[:, :1], 1e-12)
    ac *= 0.5 * (1 + np.cos(np.pi * np.arange(M) / M))
    norm = np.maximum(ndimage.gaussian_filter(mask.astype(np.float32), 5 / 3), 1e-3)[mask]
    for k in range(1, M):
        v = np.zeros(mask.shape, np.float32)
        v[mask] = ac[:, k]
        ac[:, k] = ndimage.gaussian_filter(v, 5 / 3)[mask] / norm
    lag = np.arange(1, M)
    S = 1 + 2 * ac[:, 1:] @ np.cos(2 * np.pi * np.outer(lag, np.arange(pad // 2 + 1)) / pad)
    W = 1 / np.maximum(S, 0.01)
    W[:, 0] = 0                              # the mean is removed, as in FILM
    W /= pad
    W[:, 1:-1] *= 2                          # one-sided spectrum
    FX, FY = np.fft.rfft(X, pad, axis=0), np.fft.rfft(Y, pad, axis=1)
    p = X.shape[1]
    A = (W @ np.einsum("fi,fj->fij", FX.conj(), FX).real.reshape(-1, p * p)).reshape(-1, p, p)
    b = np.stack([(W * (FY * FX[:, i].conj()).real).sum(1) for i in range(p)], 1)
    Ai = np.linalg.inv(A)
    beta = np.einsum("vij,vj->vi", Ai, b)
    dof = n - 1 - np.linalg.matrix_rank(X)
    s2 = ((W * (FY.real ** 2 + FY.imag ** 2)).sum(1) - (beta * b).sum(1)) / dof
    return beta @ C.T, s2[:, None] * np.einsum("ci,vij,cj->vc", C, Ai, C), dof


def smooth(data, mask):
    """Gaussian smoothing, FWHM 6 mm (M1), of the volume time series."""
    s = FWHM / 2.3548 / 3.0
    for ax in range(3):
        data = ndimage.gaussian_filter1d(data, s, axis=ax)
    return data


def contrast_matrix(n_extra):
    return np.array([list(c) + [0] * n_extra for c in CONTRASTS.values()], float)
E
cat > $W/t1.py <<'E'
import sys,time,numpy as np,json; sys.path.insert(0,"entries/duncan-2009"); import localiser as L
F=L.list_files(); t=time.time()
s=sys.argv[1]
for r in (1,2):
    im=L.read_nifti(F[L.bold_name(s,r)]); d=np.asarray(im.dataobj,np.float32); print("read",time.time()-t); nv=d.shape[3]
    d=d[...,2:]; m=L.brain_mask_epi(d.mean(-1)); print("mask",m.sum())
    t=time.time(); d2,p=L.realign(d,m); print("moco",time.time()-t, np.abs(p).max(0).round(4), "sd before/after",np.median(d[m].std(1)),np.median(d2[m].std(1)))
    t=time.time(); sm=L.smooth(d2,m); print("smooth",time.time()-t)
    ev=L.read_events(F[L.events_name(s,r)]); Y=sm[m].astype(float)
    for sh in (-6,-3,0,3,6):
        X=np.column_stack([L.design(ev,nv,sh),p]); t=time.time(); c,v,dof=L.film(Y,X,m,L.contrast_matrix(6)); z=L.t_to_z(c/np.sqrt(v),dof)
        print(sh,"film",round(time.time()-t,1),dof,"max z",z.max(0).round(2),"n>5",(z>5).sum(0),"sd z",z.std(0).round(2))
E
$W/venv/bin/python $W/t1.py sub-01
```

```
read 0.772697925567627
mask 47343
moco 3.4238121509552 [0.0046 0.0125 0.0041 0.1487 0.033  0.1124] sd before/after 20.106037 17.53035
smooth 0.24002337455749512
-6 film 1.1 151 max z [4.92 6.79 5.89 3.99 5.7 ] n>5 [ 0 36 60  0  4] sd z [1.36 1.16 1.21 1.12 1.29]
-3 film 1.1 151 max z [5.47 8.17 8.71 4.48 7.59] n>5 [  3 107 389   0  61] sd z [1.5  1.28 1.37 1.16 1.5 ]
0 film 1.1 151 max z [5.59 7.92 9.05 4.46 7.62] n>5 [  4  99 439   0  98] sd z [1.48 1.32 1.38 1.17 1.55]
3 film 1.1 151 max z [4.9  5.85 6.17 4.26 5.95] n>5 [ 0 34 20  0  8] sd z [1.22 1.29 1.17 1.09 1.35]
6 film 1.1 151 max z [4.07 6.4  4.77 3.89 4.29] n>5 [ 0 15  0  0  0] sd z [1.05 1.27 1.02 1.   1.12]
read 1.7924878597259521
mask 47648
moco 3.488685131072998 [0.0084 0.0087 0.0086 0.1001 0.0485 0.0905] sd before/after 19.542446 17.468525
smooth 0.2401256561279297
-6 film 1.0 151 max z [4.93 5.3  6.69 3.9  6.32] n>5 [ 0  3 39  0 51] sd z [1.13 1.05 1.1  0.93 1.13]
-3 film 1.1 151 max z [6.3  6.09 9.34 4.18 9.19] n>5 [ 13  23 249   0 290] sd z [1.19 1.16 1.23 0.95 1.3 ]
0 film 1.1 151 max z [6.39 4.77 8.29 4.62 8.53] n>5 [ 16   0 162   0 231] sd z [1.16 1.22 1.21 0.95 1.35]
3 film 1.1 151 max z [5.29 3.84 4.63 4.67 5.81] n>5 [3 0 0 0 6] sd z [1.03 1.14 1.03 0.95 1.19]
6 film 1.1 151 max z [4.4  3.78 3.71 4.06 4.74] n>5 [0 0 0 0 0] sd z [0.99 1.05 0.94 0.93 1.04]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cat >> entries/duncan-2009/localiser.py <<'E'


# ---------------------------------------------------------------- registration and tissue (M2, M4)

LPS = np.diag([-1.0, -1.0, 1.0, 1.0])


def _to_ants(data, affine):
    import ants
    lps = LPS @ affine
    spacing = np.sqrt((lps[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(data, np.float32), origin=lps[:3, 3].tolist(), spacing=spacing.tolist(),
                           direction=lps[:3, :3] / spacing)


def _matrix(path):
    """RAS matrix, fixed-image mm to moving-image mm, of an ANTs affine file; removes the file."""
    import ants
    tx = ants.read_transform(path)
    p, c = np.array(tx.parameters), np.array(tx.fixed_parameters)
    m = np.eye(4)
    m[:3, :3] = p[:9].reshape(3, 3)
    m[:3, 3] = p[9:] + c - m[:3, :3] @ c
    os.remove(path)
    return LPS @ m @ LPS


def register(fixed, moving, kind, fixed_mask=None, init=None):
    """Affine ('Affine', 12 DOF) or rigid ('Rigid') registration by mutual information, with ANTs.

    Replaces FLIRT (Jenkinson and Smith 2001). fixed and moving are (data, affine) pairs. init is a RAS
    matrix, fixed mm to moving mm. The metric uses every voxel (regular sampling), so it draws no random
    numbers. Returns the RAS matrix, fixed mm to moving mm.
    """
    import tempfile
    import ants
    f, m = _to_ants(*fixed), _to_ants(*moving)
    kw = {}
    if fixed_mask is not None:
        kw["mask"] = _to_ants(fixed_mask, fixed[1])
    if init is None:
        # centers of mass
        cf = nib.affines.apply_affine(fixed[1], ndimage.center_of_mass(np.maximum(fixed[0], 0)))
        cm = nib.affines.apply_affine(moving[1], ndimage.center_of_mass(np.maximum(moving[0], 0)))
        init = np.eye(4)
        init[:3, 3] = cm - cf
    i = LPS @ init @ LPS
    tx = ants.create_ants_transform(transform_type="AffineTransform", dimension=3, matrix=i[:3, :3],
                                    translation=i[:3, 3], center=[0, 0, 0])
    fd, path = tempfile.mkstemp(suffix=".mat")
    os.close(fd)
    ants.write_transform(tx, path)
    r = ants.registration(f, m, type_of_transform=kind, initial_transform=path, aff_metric="mattes",
                          aff_sampling=32, aff_random_sampling_rate=1.0, aff_iterations=(200, 100, 50),
                          aff_shrink_factors=(4, 3, 2), aff_smoothing_sigmas=(2, 1, 1), random_seed=1, **kw)
    os.remove(path)
    out = _matrix(r["fwdtransforms"][0])
    for q in set(r["fwdtransforms"] + r["invtransforms"]):
        if os.path.exists(q):
            os.remove(q)
    return out


def sample(volume, affine, xyz, order=1):
    """Values of a volume at RAS mm points (n x 3)."""
    ijk = nib.affines.apply_affine(np.linalg.inv(affine), xyz)
    return ndimage.map_coordinates(np.asarray(volume, np.float32), ijk.T, order=order, mode="constant")


def segment(brain, mask, affine):
    """Grey matter probability from a three-class mixture with a Markov random field and bias correction.

    ANTs' N4 and Atropos, in place of FAST (Zhang et al. 2001), which is the same kind of model.
    """
    import ants
    im, m = _to_ants(brain, affine), _to_ants(mask.astype(np.float32), affine)
    im = ants.n4_bias_field_correction(im, m, shrink_factor=4, convergence={"iters": [30, 30], "tol": 1e-6})
    seg = ants.atropos(a=im, m="[0.2,1x1x1]", c="[4,0]", i="kmeans[3]", x=m)
    order = np.argsort([(im.numpy() * q.numpy()).sum() / q.numpy().sum() for q in seg["probabilityimages"]])
    return seg["probabilityimages"][int(order[1])].numpy()
E
cat > $W/ver.py <<'E'
import requests,re
for n in ["res-01_T1w","res-01_desc-brain_T1w","res-01_desc-brain_mask","res-01_atlas-HOCPA_desc-th25_dseg","res-01_atlas-HOCPA_desc-th0_dseg","res-01_atlas-HOSPA_desc-th25_dseg","res-01_atlas-HOCPA_probseg","atlas-HOCPA_dseg.tsv","atlas-HOSPA_dseg.tsv"]:
    r=requests.get("https://templateflow.s3.amazonaws.com/?versions&prefix=tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_"+n).text
    print(n,re.findall(r"<Key>(.*?)</Key><VersionId>(.*?)</VersionId>",r))
print(requests.get("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOCPA_dseg.tsv").text)
E
$W/venv/bin/python $W/ver.py
```

```
res-01_T1w [('tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_T1w.nii.gz', 'NzW5B7UVDfPGGb6xHTgg0YYfCMzuvusS')]
res-01_desc-brain_T1w [('tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_desc-brain_T1w.nii.gz', 'T7G4KTzUQr0va6JLRn8WLWTyPLFtasD9')]
res-01_desc-brain_mask [('tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_desc-brain_mask.nii.gz', 'NrTjeufazpyuZm_OD1NIUQeWkaVWM4hr')]
res-01_atlas-HOCPA_desc-th25_dseg [('tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPA_desc-th25_dseg.nii.gz', 'ObEKWkIvFSvgUs9hXvhVFMFKOuk9l59S'), ('tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPA_desc-th25_dseg.nii.gz', 'jqmhJliKiOdTUEdAB6TEsK61V4mxlp42'), ('tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPA_desc-th25_dseg.nii.gz', '.q8mvgsovwbqpSLKLiw6VmO_un.4TFXu'), ('tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPA_desc-th25_dseg.nii.gz', 'BdSyRy8uLzB4wNDJXgRirVrsDYQ_xg11')]
res-01_atlas-HOCPA_desc-th0_dseg [('tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPA_desc-th0_dseg.nii.gz', 'oRHEgz_dcZG2deHa4iM8SKR4J8vlI.J6'), ('tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPA_desc-th0_dseg.nii.gz', '32hpl1Mvk8COhqBbTYPQOZOf.sbIxVsP'), ('tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPA_desc-th0_dseg.nii.gz', 'bKDsZtZpLnqVAmA.CnMn_U7cD_1bXOQH'), ('tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPA_desc-th0_dseg.nii.gz', '3VVhvltYoiBt.BpqpVptYG5YD.144EMd')]
res-01_atlas-HOSPA_desc-th25_dseg [('tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOSPA_desc-th25_dseg.nii.gz', 'oITeZGmJUiHMxmhYWh8uJgSX4LsUk8hL'), ('tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOSPA_desc-th25_dseg.nii.gz', 'c5kzIGiiW8qxsnBn7yuowfTxgyArXZrg'), ('tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOSPA_desc-th25_dseg.nii.gz', 'fGKIvWXOszHShuIrO8PJ0VhNVj8GrtE3'), ('tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOSPA_desc-th25_dseg.nii.gz', 'iUK1vjyPG9lcZRjvIN1NHGw0.2zDIzTj')]
res-01_atlas-HOCPA_probseg [('tpl-MNI152NLin6Asym/tpl-MNI
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cat > $W/t2.py <<'E'
import sys,time,numpy as np,resource; sys.path.insert(0,"entries/duncan-2009"); import localiser as L, nibabel as nib
from scipy import ndimage
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
s=sys.argv[1]; F=L.list_files()
T=L.read_template("res-01_T1w.nii.gz","NzW5B7UVDfPGGb6xHTgg0YYfCMzuvusS"); M=L.read_template("res-01_desc-brain_mask.nii.gz","NrTjeufazpyuZm_OD1NIUQeWkaVWM4hr")
Td=np.asarray(T.dataobj,np.float32); Md=np.asarray(M.dataobj)>0; Mdil=ndimage.binary_dilation(Md,iterations=4)
a=L.read_nifti(F[f"{s}/anat/{s}_T1w.nii.gz"]); A=np.asarray(a.dataobj,np.float32); t=time.time()
# init: top of head & centre
m1=L.register((Td,T.affine),(A,a.affine),"Affine"); print("aff head",time.time()-t); t=time.time()
m2=L.register((Td,T.affine),(A,a.affine),"Affine",fixed_mask=Mdil.astype(float),init=m1); print("aff brain",time.time()-t); t=time.time()
print(np.abs(m1-m2).max(0).round(2), np.linalg.det(m2[:3,:3]).round(2))
g=np.indices(A.shape).reshape(3,-1).T; mm=nib.affines.apply_affine(np.linalg.inv(m2)@a.affine,g)
bm=L.sample(Md.astype(float),T.affine,mm).reshape(A.shape)>0.5; print("mask",time.time()-t, bm.sum()); t=time.time()
b=L.read_nifti(F[L.bold_name(s,1)]); d=np.asarray(b.dataobj,np.float32).mean(-1); em=L.brain_mask_epi(d)
m3=L.register((d,b.affine),(A*ndimage.binary_dilation(bm,iterations=2),a.affine),"Rigid",fixed_mask=ndimage.binary_dilation(em).astype(float)); print("epi",time.time()-t); t=time.time()
gm=L.segment(A*bm,bm,a.affine); print("seg",time.time()-t, (gm>.5).sum()/1e6, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
fig,ax=plt.subplots(3,5,figsize=(20,12))
def show(k,fn,cont=None):
    X=np.arange(-80,81,1.);Y=np.arange(-110,81,1.);Z=np.arange(-60,81,1.)
    for i,(p,q,mk) in enumerate([(X,Z,lambda u,v:(u,0*u-58,v)),(Y,Z,lambda u,v:(0*u-42,u,v)),(X,Y,lambda u,v:(u,v,0*u-14))]):
        u,v=np.meshgrid(p,q); P=np.stack([c.ravel() for c in mk(u,v)],1); ax[i,k].imshow(fn(P).reshape(u.shape),origin="lower",cmap="gray",extent=[p[0],p[-1],q[0],q[-1]])
        ax[i,k].contour(u,v,L.sample(Md.astype(float),T.affine,P).reshape(u.shape),[.5],colors="r",linewidths=.8)
        if k in(1,2,3): ax[i,k].contour(u,v,L.sample(Td*Md,T.affine,P).reshape(u.shape),[4500],colors="c",linewidths=.4)
ap=nib.affines.apply_affine
show(0,lambda P:L.sample(Td,T.affine,P)); show(1,lambda P:L.sample(A,a.affine,ap(m2,P))); show(2,lambda P:L.sample(d,b.affine,ap(np.linalg.inv(m3)@m2,P))); show(3,lambda P:L.sample(gm,a.affine,ap(m2,P))); 
plt.tight_layout(); plt.savefig(f"{sys.argv[2]}/reg_{s}.png",dpi=45); print(Td.max())
E
for s in 01 16 21 30; do $W/venv/bin/python $W/t2.py sub-$s $W > $W/r$s.txt 2>&1 & done; wait; tail -n 12 $W/r??.txt; date -u
```

```
==> /tmp/claude-1001/w/r01.txt <==
aff head 125.18998408317566
aff brain 45.439672231674194
[0.01 0.01 0.05 0.54] 0.72
mask 3.042180299758911 1320817
epi 5.693313360214233
seg 30.25394868850708 0.67099 2.115056
9999.0

==> /tmp/claude-1001/w/r16.txt <==
aff head 143.27745628356934
aff brain 46.75048089027405
[0.02 0.01 0.05 0.86] 0.83
mask 2.954479932785034 1510760
epi 4.75864577293396
seg 29.8145751953125 0.001664 1.946788
9999.0

==> /tmp/claude-1001/w/r21.txt <==
aff head 98.99690318107605
[... 16 more lines not kept]
```

**Agent**

Full-sampling registration at 1 mm is needlessly slow, so I'll register at 2 to 3 mm. Segmentation failed on sub-16's T1 (outlier intensities). Checking the alignment first.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/reg_sub-01.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/reg_sub-16.png"
}
```

Result: no output.

**Agent**

Alignment is very good. Now I'll assemble the per-subject pipeline with faster registration and robust segmentation, and test it on the four problem subjects (16, 21, 41, 43) in parallel.

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; python - <<'E'
p="entries/duncan-2009/localiser.py"; s=open(p).read()
s=s.replace('''def sample(volume, affine, xyz, order=1):''','''def shrink(volume, affine, k):
    """Block means over k x k x k voxels, and the affine of the result."""
    v = np.asarray(volume, np.float32)
    n = [q // k for q in v.shape]
    v = v[:n[0] * k, :n[1] * k, :n[2] * k].reshape(n[0], k, n[1], k, n[2], k).mean((1, 3, 5))
    m = affine @ np.diag([k, k, k, 1.0])
    m[:3, 3] = nib.affines.apply_affine(affine, [(k - 1) / 2] * 3)
    return v, m


def sample(volume, affine, xyz, order=1):''')
s=s.replace('''    import ants
    im, m = _to_ants(brain, affine), _to_ants(mask.astype(np.float32), affine)
    im =''','''    import ants
    full = np.zeros(mask.shape, np.float32)
    box = tuple(slice(max(a.min() - 2, 0), a.max() + 3) for a in np.nonzero(mask))
    affine = affine.copy()
    affine[:3, 3] = nib.affines.apply_affine(affine, [b.start for b in box])
    brain, mask = brain[box], mask[box]
    lo, hi = np.percentile(brain[mask], [0.5, 99.5])      # a few very bright vessels would take a class
    im, m = _to_ants(np.clip(brain, lo, hi) * mask, affine), _to_ants(mask.astype(np.float32), affine)
    im =''')
s=s.replace('''    return seg["probabilityimages"][int(order[1])].numpy()
''','''    full[box] = seg["probabilityimages"][int(order[1])].numpy()
    return full
''')
s+='''

class Template:
    """FSL's MNI-152 template at 1 mm with its brain mask, and the Harvard-Oxford cortical atlas."""

    def __init__(self):
        t = read_template("res-01_T1w.nii.gz", "NzW5B7UVDfPGGb6xHTgg0YYfCMzuvusS")
        m = read_template("res-01_desc-brain_mask.nii.gz", "NrTjeufazpyuZm_OD1NIUQeWkaVWM4hr")
        a = read_template("res-01_atlas-HOCPA_desc-th0_dseg.nii.gz", "oRHEgz_dcZG2deHa4iM8SKR4J8vlI.J6")
        self.affine = t.affine
        self.head = np.asarray(t.dataobj, np.float32)
        self.mask = np.asarray(m.dataobj) > 0
        self.atlas, self.atlas_affine = np.asarray(a.dataobj).astype(np.int16), a.affine
        self.near = ndimage.binary_dilation(self.mask, iterations=4).astype(np.float32)
        # every 2 mm voxel centre inside the brain (even coordinates, FSL's 2 mm grid)
        g = np.stack(np.meshgrid(np.arange(-90, 91, 2), np.arange(-126, 91, 2), np.arange(-72, 109, 2),
                                 indexing="ij"), -1)
        inside = sample(self.mask, self.affine, g.reshape(-1, 3)).reshape(g.shape[:3]) > 0.5
        self.grid2, self.brain2 = g, inside


# The box that holds both masks, in 1 mm voxels at whole coordinates. The voxel centres of the 2 mm
# template are the even coordinates among them (M2, readings (a) and (b)).
ROI_AXES = (np.arange(-57, -28), np.arange(-90, -43), np.arange(-31, 6))
ROI_XYZ = np.stack(np.meshgrid(*ROI_AXES, indexing="ij"), -1).reshape(-1, 3).astype(float)
ROI_SHAPE = tuple(len(a) for a in ROI_AXES)


def anatomy(files, sub, template):
    """T1 to MNI (12 DOF), the T1's brain, and its grey matter probability."""
    a = read_nifti(files[f"{sub}/anat/{sub}_T1w.nii.gz"])
    A = np.asarray(a.dataobj, np.float32)
    small = lambda v, aff, k: shrink(v, aff, k)
    head = register(small(template.head, template.affine, 3), small(A, a.affine, 3), "Affine")
    m = register(small(template.head, template.affine, 2), small(A, a.affine, 2), "Affine",
                 fixed_mask=(small(template.near, template.affine, 2)[0] > 0.5).astype(np.float32), init=head)
    g = np.indices(A.shape).reshape(3, -1).T
    mm = nib.affines.apply_affine(np.linalg.inv(m) @ a.affine, g)
    brain = sample(template.mask, template.affine, mm).reshape(A.shape) > 0.5
    return {"T1": A, "affine": a.affine, "to_t1": m, "brain": brain}


def template_events(files):
    """The condition of each of the 384 trials of runs 1 and 2, which is the same for every subject."""
    return {run: read_events(files[events_name("sub-01", run)]) for run in (1, 2)}


def repair_events(events, model):
    """Return (events to analyse, what was done).

    sub-43's files hold two overlapping passes of the list; the pass that starts at onset 0 is taken out
    by following the list's known order of conditions. sub-41's run 2 stops after 339 trials; the later
    ones are added with the list's conditions and sub-01's onsets.
    """
    if len(events) > 384:
        keep, last, on = [], None, events.onset.values
        cond = events.condition.values
        for k, c in enumerate(model.condition):
            gap = 0 if last is None else model.onset.iloc[k] - model.onset.iloc[k - 1]
            target = 0 if last is None else last + gap
            ok = np.where((cond == c) & (np.abs(on - target) < (0.05 if last is None else 1.8 if gap > 5 else 0.6))
                          & ~np.isin(np.arange(len(on)), keep))[0]
            if len(ok) == 0:
                return events.iloc[keep], f"chain broke after {len(keep)} trials"
            keep.append(ok[np.argmin(np.abs(on[ok] - target))])
            last = on[keep[-1]]
        return events.iloc[keep], f"{len(events)} rows, the pass from onset 0 kept"
    if len(events) < 384:
        rest = model.iloc[len(events):].copy()
        rest["onset"] += events.onset.iloc[-1] - model.onset.iloc[len(events) - 1]
        rest["rt"] = np.nan
        return pd.concat([events, rest]), f"{len(events)} rows, {len(rest)} added from the list"
    return events, "as deposited"


def clock_profile(Y, events, n_vols, extra, shifts):
    """Share of variance the four block regressors add, by shift of the events (s), mean of the 500 best voxels."""
    n = Y.shape[1]
    H = highpass_matrix(n)
    Y = Y @ H.T
    base = H @ np.column_stack([extra, np.ones(n)])
    qb = np.linalg.qr(base)[0]
    Y = Y - (Y @ qb) @ qb.T
    ss = (Y ** 2).sum(1)
    r2 = []
    for s in shifts:
        X = H @ design(events, n_vols, s)
        X = X - qb @ (qb.T @ X)
        q = np.linalg.qr(X)[0]
        r2.append(((Y @ q) ** 2).sum(1) / ss)
    r2 = np.array(r2)
    best = np.argsort(r2.max(0))[-500:]
    return r2[:, best].mean(1)


SHIFTS = np.arange(-12, 13, 1.5)


def process_run(files, sub, run, anat, template, model, to_epi=None):
    """One run through M1 and M2: its contrasts at the ROI voxels, and [objects > words] over the brain."""
    im = read_nifti(files[bold_name(sub, run)])
    d = np.asarray(im.dataobj, np.float32)
    n_vols = d.shape[3]
    first = d[..., :4].mean((0, 1, 2)) / d.mean()
    d = d[..., N_DISCARD:]
    mask = brain_mask_epi(d.mean(-1))
    d, motion = realign(d, mask)
    mean = d.mean(-1)
    if to_epi is None:
        near = ndimage.binary_dilation(anat["brain"], iterations=2)
        T1s = shrink(anat["T1"] * near, anat["affine"], 2)
        epi_to_t1 = register((mean, im.affine), T1s, "Rigid",
                             fixed_mask=ndimage.binary_dilation(mask).astype(np.float32))
        to_epi = np.linalg.inv(epi_to_t1) @ anat["to_t1"]
    # overlap of the EPI brain with the template brain where the EPI slab covers it
    at = nib.affines.apply_affine(np.linalg.inv(to_epi) @ im.affine, np.indices(mask.shape).reshape(3, -1).T)
    tm = sample(template.mask, template.affine, at) > 0.5
    dice = 2 * (tm & mask.ravel()).sum() / (tm.sum() + mask.sum())
    d = smooth(d * (10000 / np.median(mean[mask])), mask)
    Y = d[mask].astype(np.float64)
    del d
    events, note = repair_events(read_events(files[events_name(sub, run)]), model[run])
    out = {"n_vols": n_vols, "first": first, "dice": dice, "events": note, "motion": motion, "to_epi": to_epi,
           "clock": clock_profile(Y, events, n_vols, motion, SHIFTS),
           "mean": mean[::2, ::2, ::2].astype(np.float32), "global": Y.mean(0),
           "n_mask": int(mask.sum())}
    X = np.column_stack([design(events, n_vols), motion])
    C = contrast_matrix(6)
    roi = nib.affines.apply_affine(to_epi, ROI_XYZ)
    brain = nib.affines.apply_affine(to_epi, template.grid2[template.brain2].astype(float))
    w_roi, w_brain = sample(mask, im.affine, roi), sample(mask, im.affine, brain)
    ow = list(CONTRASTS).index("objects_words")
    for f in FILTERS:
        H = np.eye(len(X)) if f == "none" else highpass_matrix(len(X))
        cope, var, dof = film(Y @ H.T, H @ X, mask, C)
        maps = np.zeros((2,) + mask.shape + (C.shape[0],), np.float32)
        maps[0][mask], maps[1][mask] = cope, var
        with np.errstate(all="ignore"):
            get = lambda v, pts, w: np.where(w > 0.5, sample(v, im.affine, pts) / w, np.nan).astype(np.float32)
            out[f] = {"roi": np.stack([[get(maps[q][..., c], roi, w_roi) for c in range(C.shape[0])] for q in (0, 1)]),
                      "brain": np.stack([get(maps[q][..., ow], brain, w_brain) for q in (0, 1)]), "dof": dof}
    return out


def process_subject(args):
    files, sub, template, model = args
    started = time.time()
    anat = anatomy(files, sub, template)
    out = {"sub": sub, "runs": [process_run(files, sub, r, anat, template, model) for r in (1, 2)]}
    t = time.time()
    gm = segment(anat["T1"], anat["brain"], anat["affine"])
    pts = nib.affines.apply_affine(anat["to_t1"], ROI_XYZ)
    out["gm"] = sample(gm, anat["affine"], pts)
    out["t1_roi"] = sample(anat["T1"], anat["affine"], pts)
    out["gm_share"] = float((gm > 0.5).sum() / anat["brain"].sum())
    out["scale"] = float(np.linalg.det(anat["to_t1"][:3, :3]))
    out["seconds"] = (time.time() - started, time.time() - t)
    return out
'''
open(p,"w").write(s)
E
cat > $W/t3.py <<'E'
import sys,time,numpy as np,resource,pickle; sys.path.insert(0,"entries/duncan-2009"); import localiser as L
s=sys.argv[1]; F=L.list_files(); T=L.Template(); mod=L.template_events(F); t=time.time()
o=L.process_subject((F,s,T,mod)); pickle.dump(o,open(f"{sys.argv[2]}/{s}.pkl","wb"))
print(s,"sec",o["seconds"],"gm",round(o["gm_share"],2),"det",round(o["scale"],2),"GB",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
for r in o["runs"]:
    print(r["n_vols"],r["first"].round(3),"dice",round(r["dice"],3),r["events"],"mot",(np.abs(r["motion"]).max(0)*[57,57,57,3,3,3]).round(1)); print("  clock",dict(zip(L.SHIFTS.tolist(),r["clock"].round(2).tolist())))
    for f in L.FILTERS:
        c,v=r[f]["roi"]; z=L.t_to_z(c/np.sqrt(v),r[f]["dof"]); print("  ",f,"max z",np.nanmax(z,1).round(1),"nan",np.isnan(z[0]).mean().round(3))
E
for s in 16 21 41 43; do $W/venv/bin/python $W/t3.py sub-$s $W > $W/p$s.txt 2>&1 & done; wait; cat $W/p??.txt; date -u
```

```
sub-16 sec (100.13752746582031, 29.225966691970825) gm 0.45 det 0.82 GB 1.86562
165 [0.997 0.995 0.995 0.994] dice 0.949 as deposited mot [0.4 0.1 0.2 0.1 0.1 0.1]
  clock {-12.0: 0.05, -10.5: 0.08, -9.0: 0.12, -7.5: 0.17, -6.0: 0.24, -4.5: 0.31, -3.0: 0.39, -1.5: 0.41, 0.0: 0.37, 1.5: 0.25, 3.0: 0.14, 4.5: 0.07, 6.0: 0.04, 7.5: 0.03, 9.0: 0.05, 10.5: 0.08, 12.0: 0.11}
   none max z [7.5 5.1 5.6 4.1 8.8] nan 0.153
   hp100 max z [6.9 5.1 4.4 4.1 9.2] nan 0.153
166 [1.    0.999 0.998 0.997] dice 0.95 as deposited mot [0.7 0.2 0.2 0.1 0.2 0.5]
  clock {-12.0: 0.08, -10.5: 0.11, -9.0: 0.15, -7.5: 0.21, -6.0: 0.28, -4.5: 0.35, -3.0: 0.4, -1.5: 0.4, 0.0: 0.34, 1.5: 0.24, 3.0: 0.15, 4.5: 0.08, 6.0: 0.05, 7.5: 0.05, 9.0: 0.06, 10.5: 0.08, 12.0: 0.11}
   none max z [5.6 6.6 5.7 4.4 7.5] nan 0.151
   hp100 max z [5.4 6.8 5.5 4.4 7. ] nan 0.151
sub-21 sec (101.38357281684875, 29.37787127494812) gm 0.45 det 0.82 GB 1.950796
165 [0.995 0.998 1.    0.998] dice 0.921 as deposited mot [0.2 0.4 0.3 0.1 0.1 0.3]
  clock {-12.0: 0.04, -10.5: 0.09, -9.0: 0.15, -7.5: 0.24, -6.0: 0.35, -4.5: 0.46, -3.0: 0.54, -1.5: 0.56, 0.0: 0.48, 1.5: 0.34, 3.0: 0.21, 4.5: 0.11, 6.0: 0.05, 7.5: 0.03, 9.0: 0.04, 10.5: 0.08, 12.0: 0.12}
   none max z [9.4 8.  6.1 3.2 9.9] nan 0.126
   hp100 max z [ 8.9  8.8  6.4  2.8 10.1] nan 0.126
166 [0.997 0.997 0.997 0.995] dice 0.923 as deposited mot [0.3 0.2 0.2 0.1 0.1 0.1]
  clock {-12.0: 0.1, -10.5: 0.14, -9.0: 0.2, -7.5: 0.28, -6.0: 0.38, -4.5: 0.47, -3.0: 0.54, -1.5: 0.54, 0.0: 0.48, 1.5: 0.37, 3.0: 0.25, 4.5: 0.16, 6.0: 0.1, 7.5: 0.08, 9.0: 0.08, 10.5: 0.1, 12.0: 0.12}
   none max z [6.9 7.3 5.2 2.7 8.2] nan 0.136
   hp100 max z [7.3 7.4 5.5 3.1 9. ] nan 0.136
sub-41 sec (100.75038433074951, 29.765796661376953) gm 0.4 det 0.85 GB 1.863344
166 [0.993 0.993 0.993 0.992] dice 0.949 as deposited mot [0.2 0.2 0.2 0.2 0.2 0.4]
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; grep -n "http\|nitrc\|osf" $W/venv/lib/python3.13/site-packages/nilearn/datasets/atlas.py | grep -i -B1 -A1 "destr\|11942" ; cat > $W/des.py <<'E'
import requests,tarfile,io,zipfile,hashlib
for u in ["https://www.nitrc.org/frs/download.php/11942/destrieux2009.tgz"]:
    r=requests.get(u,timeout=60); print(r.status_code,len(r.content),r.headers.get("content-type"),hashlib.md5(r.content).hexdigest())
    t=tarfile.open(fileobj=io.BytesIO(r.content)); 
    for m in t: print(m.name,m.size)
    import nibabel as nib,gzip,numpy as np
    for m in t:
        if m.name.endswith("lateralized.nii.gz"):
            i=nib.Nifti1Image.from_bytes(gzip.decompress(t.extractfile(m).read())); print(i.shape,i.affine)
        if m.name.endswith("lateralized.csv"): print([l for l in t.extractfile(m).read().decode().splitlines() if "oc-temp" in l or "temporal_inf" in l or "occipital" in l or "oc_" in l or "Pole" in l])
E
$W/venv/bin/python $W/des.py
```

```
Exit code 1
359:            "https://cluster_roi.projects.nitrc.org"
460:        url = "https://www.nitrc.org/frs/download.php/11942/"
856:        url = "https://www.nitrc.org/frs/download.php/12096/Juelich.tgz"
200 7060 text/html; charset=utf-8 935fc32807c0c982cf7b0a5f5a17c117
Traceback (most recent call last):
  File "/tmp/claude-1001/w/des.py", line 4, in <module>
    t=tarfile.open(fileobj=io.BytesIO(r.content));
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/tarfile.py", line 1957, in open
    raise ReadError(f"file could not be opened successfully:\n{error_msgs_summary}")
tarfile.ReadError: file could not be opened successfully:
- method gz: ReadError('not a gzip file')
- method bz2: ReadError('not a bzip2 file')
- method xz: ReadError('not an lzma file')
- method tar: ReadError('invalid header')
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; sed -n 440,520p $W/venv/lib/python3.13/site-packages/nilearn/datasets/atlas.py; cat > $W/d2.py <<'E'
import requests,re
r=requests.get("https://www.nitrc.org/frs/download.php/11942/destrieux2009.tgz",timeout=60); print(re.sub(r"<[^>]+>|\s+"," ",r.text)[:800])
for q in ["https://api.github.com/search/repositories?q=destrieux+atlas","https://api.osf.io/v2/nodes/?filter[title]=destrieux","https://neurovault.org/api/collections/?name=destrieux"]:
    try:
        r=requests.get(q,timeout=30); print(q,r.status_code,r.text[:1500])
    except Exception as e: print(q,e)
E
$W/venv/bin/python $W/d2.py
```

```
- %(labels)s

        - %(description)s

        - %(lut)s

        - %(template)s

        - %(atlas_type)s

    References
    ----------
    .. footbibliography::

    """
    check_params(locals())

    atlas_type = "deterministic"

    if url is None:
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; python - <<'E'
p="entries/duncan-2009/localiser.py"; s=open(p).read()
s=s.replace('''class Template:''','''def mutual_information(a, b, bins=48):
    """Mutual information (nats) of two samples of voxel values."""
    h = np.histogram2d(a, b, bins=bins, range=[np.percentile(a, [1, 99]), np.percentile(b, [1, 99])])[0]
    p = h / h.sum()
    q = p.sum(1, keepdims=True) @ p.sum(0, keepdims=True)
    return float((p[p > 0] * np.log(p[p > 0] / q[p > 0])).sum())


def left_right_check(mean, affine, mask, anat, epi_to_t1):
    """MI of the EPI with the T1 as deposited and with its mirror image, each after its own registration."""
    pts = nib.affines.apply_affine(affine, np.argwhere(mask))
    near = anat["T1"] * ndimage.binary_dilation(anat["brain"], iterations=2)
    v, aff = shrink(near, anat["affine"], 2)
    flipped = v[::-1].copy()
    m = register((mean, affine), (flipped, aff), "Rigid", fixed_mask=ndimage.binary_dilation(mask).astype(np.float32))
    y = mean[mask]
    own = sample(v, aff, nib.affines.apply_affine(epi_to_t1, pts))
    mirror = sample(flipped, aff, nib.affines.apply_affine(m, pts))
    return mutual_information(y, own), mutual_information(y, mirror)


def warp_atlas(anat, template):
    """Harvard-Oxford labels at the ROI voxels after a nonlinear fit of the template to the subject's scan.

    An automatic gyral labelling of the subject's own scan in standard space, in place of FreeSurfer's.
    """
    import ants
    tb, aff = shrink(template.head * template.mask, template.affine, 2)
    at = nib.affines.apply_affine(aff, np.indices(tb.shape).reshape(3, -1).T)
    t1 = sample(anat["T1"] * anat["brain"], anat["affine"], nib.affines.apply_affine(anat["to_t1"], at)).reshape(tb.shape)
    fixed, moving = _to_ants(t1, aff), _to_ants(tb, aff)
    r = ants.registration(fixed, moving, type_of_transform="SyNOnly", initial_transform="Identity",
                          syn_metric="mattes", syn_sampling=32, reg_iterations=(40, 20, 10), random_seed=1)
    ref_aff = np.eye(4)
    ref_aff[:3, 3] = [a[0] for a in ROI_AXES]
    ref = _to_ants(np.zeros(ROI_SHAPE), ref_aff)
    lab = ants.apply_transforms(ref, _to_ants(template.atlas, template.atlas_affine), r["fwdtransforms"],
                                interpolator="nearestNeighbor").numpy()
    for q in set(r["fwdtransforms"] + r["invtransforms"]):
        if os.path.exists(q):
            os.remove(q)
    return lab.reshape(-1).astype(np.int16)


class Template:''')
s=s.replace('''        to_epi = np.linalg.inv(epi_to_t1) @ anat["to_t1"]
''','''        to_epi = np.linalg.inv(epi_to_t1) @ anat["to_t1"]
    sides = left_right_check(mean, im.affine, mask, anat, epi_to_t1) if run == 1 else None
''').replace('def process_run(files, sub, run, anat, template, model, to_epi=None):','def process_run(files, sub, run, anat, template, model):')
s=s.replace('''    if to_epi is None:
        near = ndimage.binary_dilation(anat["brain"], iterations=2)
        T1s = shrink(anat["T1"] * near, anat["affine"], 2)
        epi_to_t1 = register((mean, im.affine), T1s, "Rigid",
                             fixed_mask=ndimage.binary_dilation(mask).astype(np.float32))
        to_epi =''','''    near = ndimage.binary_dilation(anat["brain"], iterations=2)
    T1s = shrink(anat["T1"] * near, anat["affine"], 2)
    epi_to_t1 = register((mean, im.affine), T1s, "Rigid",
                         fixed_mask=ndimage.binary_dilation(mask).astype(np.float32))
    to_epi =''').replace('out = {"n_vols"','out = {"sides": sides, "n_vols"')
s=s.replace('''    out["t1_roi"] =''','''    out["atlas"] = warp_atlas(anat, template)
    out["t1_roi"] =''')
s=s.replace('''    ow = list(CONTRASTS).index("objects_words")
''','''    whole = [list(CONTRASTS).index(c) for c in WHOLE_BRAIN]
''').replace('''"brain": np.stack([get(maps[q][..., ow], brain, w_brain) for q in (0, 1)]), "dof": dof}''','''"brain": np.stack([[get(maps[q][..., c], brain, w_brain) for c in whole] for q in (0, 1)]), "dof": dof}''')
s=s.replace('''FILTERS = [''','''WHOLE_BRAIN = ["objects_words", "words_consonants"]     # also kept over the brain, at 2 mm
FILTERS = [''')
s=s.replace("its contrasts at the ROI voxels, and [objects > words] over the brain","its contrasts at the ROI voxels, and those of WHOLE_BRAIN over the brain")
open(p,"w").write(s)
E
sed -i 's/^for r in o\["runs"\]:/print("sides",o["runs"][0]["sides"],"atlas",np.unique(o["atlas"],return_counts=True))\nfor r in o["runs"]:/' $W/t3.py
for s in 16 21; do $W/venv/bin/python $W/t3.py sub-$s $W > $W/p$s.txt 2>&1 & done; wait; cat $W/p{16,21}.txt | grep -v clock
```

```
sub-16 sec (78.82865357398987, 42.43021631240845) gm 0.45 det 0.82 GB 1.879256
sides (0.2218089952824789, 0.12719027550919026) atlas (array([ 0, 10, 12, 13, 15, 16, 20, 23, 24, 31, 35, 36, 38, 39, 40, 48],
      dtype=int16), array([ 8021,    76,   314,  4428,   406,  6724,    59, 17951,    66,
         149,    40,   514,   466,  5988,  5145,    84]))
165 [0.997 0.995 0.995 0.994] dice 0.95 as deposited mot [0.4 0.1 0.2 0.1 0.1 0.1]
   none max z [7.5 5.1 5.6 4.1 8.9] nan 0.151
   hp100 max z [6.9 5.1 4.4 4.1 9.2] nan 0.151
166 [1.    0.999 0.998 0.997] dice 0.95 as deposited mot [0.7 0.2 0.2 0.1 0.2 0.5]
   none max z [5.5 6.7 5.7 4.3 7.8] nan 0.149
   hp100 max z [5.2 6.9 5.6 4.3 7.2] nan 0.149
sub-21 sec (82.03751516342163, 42.6147825717926) gm 0.45 det 0.82 GB 1.960792
sides (0.08676568320958411, 0.08547146274558114) atlas (array([ 0, 10, 12, 13, 15, 16, 20, 23, 24, 31, 35, 36, 38, 39, 40, 48],
      dtype=int16), array([ 8154,    69,   315,  4395,   410,  6697,    56, 17924,    67,
         151,    41,   509,   477,  5973,  5105,    88]))
165 [0.995 0.998 1.    0.998] dice 0.923 as deposited mot [0.2 0.4 0.3 0.1 0.1 0.3]
   none max z [9.4 8.  6.1 3.3 9.8] nan 0.126
   hp100 max z [8.9 8.9 6.5 2.9 9.8] nan 0.126
166 [0.997 0.997 0.997 0.995] dice 0.921 as deposited mot [0.3 0.2 0.2 0.1 0.1 0.1]
   none max z [6.8 7.3 5.2 2.8 8.2] nan 0.134
   hp100 max z [7.3 7.3 5.6 3.2 8.9] nan 0.134
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; python - <<'E'
p="entries/duncan-2009/localiser.py"; s=open(p).read()
s=s.replace('''def warp_atlas(''','''def register_direct(mean, affine, mask, template):
    """MNI mm to EPI mm by a 12-DOF affine between the EPI and the template brain, without a T1."""
    small = shrink(template.head * template.mask, template.affine, 2)
    epi = (mean * ndimage.binary_dilation(mask), affine)
    near = ndimage.binary_dilation(mask, iterations=2).astype(np.float32)
    first = register(epi, small, "Rigid", fixed_mask=near)
    return np.linalg.inv(register(epi, small, "Affine", fixed_mask=near, init=first))


def warp_atlas(''')
s=s.replace('''def process_run(files, sub, run, anat, template, model):''','''def process_run(files, sub, run, anat, template, model, own_t1=None):''')
s=s.replace('''    sides = left_right_check(mean, im.affine, mask, anat, epi_to_t1) if run == 1 else None
''','''    sides = left_right_check(mean, im.affine, mask, anat, epi_to_t1) if run == 1 else None
    if own_t1 is None:                      # the T1 is the subject's own when it fits better than its mirror image
        own_t1 = sides[0] > 1.1 * sides[1]
    if not own_t1:
        to_epi = register_direct(mean, im.affine, mask, template)
''').replace('out = {"sides": sides,','out = {"sides": sides, "own_t1": own_t1,')
s=s.replace('''    out = {"sub": sub, "runs": [process_run(files, sub, r, anat, template, model) for r in (1, 2)]}
''','''    one = process_run(files, sub, 1, anat, template, model)
    two = process_run(files, sub, 2, anat, template, model, own_t1=one["own_t1"])
    out = {"sub": sub, "own_t1": one["own_t1"], "runs": [one, two]}
''')
open(p,"w").write(s)
E
cat > $W/t4.py <<'E'
import sys,time,numpy as np,pickle; sys.path.insert(0,"entries/duncan-2009"); import localiser as L, nibabel as nib
s=sys.argv[1]; F=L.list_files(); T=L.Template(); o=pickle.load(open(f"{sys.argv[2]}/{s}.pkl","rb"))
for r in (1,2):
    im=L.read_nifti(F[L.bold_name(s,r)]); d=np.asarray(im.dataobj,np.float32); m=d[...,2:].mean(-1); k=L.brain_mask_epi(m); t=time.time(); D=L.register_direct(m,im.affine,k,T)
    P=L.ROI_XYZ[::97]; a=nib.affines.apply_affine(D,P); b=nib.affines.apply_affine(o["runs"][r-1]["to_epi"],P); e=a-b; print(s,r,round(time.time()-t,1),"mm diff mean",e.mean(0).round(1),"rms",np.sqrt((e**2).sum(1)).mean().round(1))
    at=nib.affines.apply_affine(np.linalg.inv(D)@im.affine,np.indices(k.shape).reshape(3,-1).T); tm=L.sample(T.mask,T.affine,at)>.5; print("dice",2*(tm&k.ravel()).sum()/(tm.sum()+k.sum()))
E
for s in 16 21 41 43; do $W/venv/bin/python $W/t4.py sub-$s $W & done; wait; date -u
```

```
sub-43 1 3.4 mm diff mean [0.1 1.6 1.7] rms 2.4
dice 0.95366592352669
sub-43 2 2.4 mm diff mean [-0.1  1.1  2.6] rms 2.9
dice 0.9505165736236136
sub-21 1 3.8 mm diff mean [-4.   5.4 -1.5] rms 6.9
dice 0.9528205401848048
sub-21 2 2.8 mm diff mean [-4.2  6.2 -1.7] rms 7.7
dice 0.9526804325749613
sub-16 1 4.1 mm diff mean [ 1.  -0.8  3.4] rms 3.7
dice 0.9413620876568065
sub-16 2 2.8 mm diff mean [ 1.6 -2.   2.3] rms 3.5
dice 0.9455827274730116
sub-41 1 3.9 mm diff mean [ 1.3 -2.8  4.8] rms 5.8
dice 0.93819206367971
sub-41 2 3.1 mm diff mean [ 0.4 -2.1  5.8] rms 6.2
dice 0.9400458386205133
Wed Dec 30 17:51:04 UTC 2026
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; mkdir -p $W/all; cat > $W/all.py <<'E'
import sys,time,pickle,os; sys.path.insert(0,"entries/duncan-2009"); import localiser as L
from concurrent.futures import ProcessPoolExecutor
O=sys.argv[1]+"/all/"
def go(a):
    p=O+a[1]+".pkl"
    if os.path.exists(p): return a[1],"cached"
    try: o=L.process_subject(a); pickle.dump(o,open(p,"wb")); return a[1],round(o["seconds"][0]),o["own_t1"]
    except Exception as e: return a[1],"FAILED",repr(e)
if __name__=="__main__":
    t=time.time(); F=L.list_files(); T=L.Template(); mod=L.template_events(F); S=sorted({f[:6] for f in F if f.startswith("sub-")})
    with ProcessPoolExecutor(4) as p:
        for r in p.map(go,[(F,s,T,mod) for s in S]): print(*r,end=" | ",flush=True)
    print("total",time.time()-t)
E
$W/venv/bin/python $W/all.py $W; date -u
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cat > $W/beh.py <<'E'
import sys,pandas as pd,numpy as np; from scipy import stats; from statsmodels.stats.anova import AnovaRM
W=sys.argv[1]; D=pd.read_pickle(W+"/ev.pkl").reset_index(drop=True); D=D[D["0"].notna()].copy(); D["on"]=D.onset.astype(float); D["rt"]=pd.to_numeric(D["3"],errors="coerce")
D["c"]=D["1"].map({"1":"W","2":"C","3":"O","4":"S"}); D["prev"]=D.groupby(["sub","run"])["0"].shift(); D["pc"]=D.groupby(["sub","run"])["c"].shift()
D["tgt"]=(D["0"]==D.prev); D["p"]=D.rt.notna(); print(D.groupby(["c","run"]).tgt.sum().unstack()/48, D.groupby(["c","run"]).size().unstack()/48)
n=D.groupby(["sub","run"]).p.sum().unstack(); ok=n.index[(n>0).all(axis=1)]; print(len(ok)); D=D[D["sub"].isin(ok)]
g=D.groupby(["sub","c","tgt"]).p.mean().unstack(); print(g.groupby("c").mean(), g.groupby("sub").mean().mean())
print("hit per subject",g[True].groupby("sub").mean().sort_values().head(8).round(2).to_dict())
q=D.groupby(["sub","run","c","tgt"]).p.agg(["sum","size"]).unstack()
def dp(kind,eps=None):
    h,nh,f,nf=[q[a][b].values.astype(float) for a,b in (("sum",True),("size",True),("sum",False),("size",False))]
    if kind=="a": H=np.clip(h/nh,1/(2*nh),1-1/(2*nh)); Fa=np.clip(f/nf,1/(2*nf),1-1/(2*nf))
    elif kind=="b": H=(h+.5)/(nh+1); Fa=(f+.5)/(nf+1)
    else: H=np.clip(h/nh,eps,1-eps); Fa=np.clip(f/nf,eps,1-eps)
    return pd.Series(stats.norm.ppf(H)-stats.norm.ppf(Fa),index=q.index,name="d").reset_index()
for k,e in (("a",0),("b",0),("c",1e-2),("c",3e-3),("c",1e-3),("c",1e-4)):
    d=dp(k,e); m=d.groupby(["c","run"]).d.mean().unstack(); w=d.groupby(["sub","c"]).d.mean().unstack()
    print(k,e,m.round(2).to_dict(),round(m.values.mean(),2)); print(AnovaRM(d,"d","sub",["c","run"]).fit().anova_table.round(4).to_string()); print(stats.ttest_rel(w.W,w.O))
r=D[D.tgt&D.p].groupby(["sub","run","c"]).rt.median(); print(r.groupby(["c","run"]).mean().unstack().round(0)); r=r.unstack().dropna(); r=r[r.index.get_level_values(0).map(r.index.get_level_values(0).value_counts())==2].stack().rename("rt").reset_index(); print(r["sub"].nunique()); print(AnovaRM(r,"rt","sub",["c","run"]).fit().anova_table.round(4))
E
$W/venv/bin/python -W ignore $W/beh.py $W
```

```
sub-01 95 True | sub-02 89 True | sub-03 92 True | sub-04 93 True | sub-05 101 True | sub-06 90 True | sub-07 97 True | sub-08 100 True | sub-09 109 True | sub-10 90 True | sub-11 97 True | sub-12 98 True | sub-13 FAILED BadGzipFile('CRC check failed') | sub-14 95 True | sub-15 90 True | sub-16 101 True | sub-17 97 True | sub-18 FAILED BadGzipFile('CRC check failed') | sub-19 96 True | sub-20 92 True | sub-21 107 False | sub-22 94 True | sub-23 100 True | sub-24 103 True | sub-25 107 True | sub-26 94 True | sub-27 91 True | sub-28 92 True | sub-29 90 True | sub-30 96 True | sub-31 97 True | sub-32 91 True | sub-33 95 True | sub-34 100 True | sub-35 94 True | sub-36 94 True | sub-37 94 True | sub-38 93 True | sub-39 99 True | sub-40 100 True | sub-41 98 True | sub-42 90 True | sub-43 96 True | sub-44 93 True | sub-45 103 True | sub-46 90 True | sub-47 87 True | sub-48 80 True | sub-49 87 True | total 1165.6131358146667
Wed Dec 30 18:10:43 UTC 2026
```

```
run     1          2
c                   
C    12.0  11.958333
O    12.0  11.958333
S    12.0  11.958333
W    12.0  12.000000 run     1          2
c                   
C    96.0  95.666667
O    96.0  95.729167
S    96.0  95.666667
W    96.0  96.000000
45
tgt     False     True 
c                      
C    0.005688  0.882997
O    0.001720  0.906313
S    0.032047  0.626178
W    0.004365  0.916667 tgt
False    0.010955
True     0.833039
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cat > $W/crc.py <<'E'
import sys,zlib,struct,numpy as np,requests,hashlib; sys.path.insert(0,"entries/duncan-2009"); import localiser as L, nibabel as nib
F=L.list_files()
for s in sys.argv[1:]:
  for n in sorted(f for f in F if f.startswith(s) and f.endswith("nii.gz")):
    raw=L.read_bytes(F[n]); d=zlib.decompressobj(-15)
    # skip gzip header
    p=10; fl=raw[3]
    if fl&8: p=raw.index(b"\0",p)+1
    err=None
    try: out=d.decompress(raw[p:])
    except zlib.error as e: err=e; out=b""
    tail=d.unused_data; crc,size=struct.unpack("<II",tail[:8]) if len(tail)>=8 else (None,None)
    h=nib.Nifti1Header.from_fileobj(__import__("io").BytesIO(out[:348])); exp=int(np.prod(h.get_data_shape()))*2+352
    print(n,"md5 ok; err",err,"eof",d.eof,"len",len(out),"exp",exp,"isize",size,"crc ok",crc==zlib.crc32(out),"tail",len(tail),raw[:24])
    if crc!=zlib.crc32(out):
        a=np.frombuffer(out[352:],"<i2").reshape(h.get_data_shape(),order="F").astype(float); g=a.reshape(-1,a.shape[-1]).mean(0) if a.ndim==4 else a.mean((0,1)); print("   slices/vols",g.round(0)[:].tolist()[:200], a.min(),a.max())
        if a.ndim==4:
            z=np.abs(np.diff(a,axis=3)).reshape(-1,a.shape[3]-1).max(0); print("   maxdiff",z.astype(int).tolist())
            v=a[:,:,:,:]; med=np.median(v,3,keepdims=True); dev=np.abs(v-med).max((0,1)); i=np.argwhere(dev>1500); print("   odd slice,vol",i[:20].tolist(),len(i), dev.max())
E
$W/venv/bin/python $W/crc.py sub-13 > $W/c13 & $W/venv/bin/python $W/crc.py sub-18 > $W/c18 & wait; cut -c1-1800 $W/c13 $W/c18
```

```
sub-13/anat/sub-13_T1w.nii.gz md5 ok; err None eof True len 25166176 exp 25166176 isize 25166176 crc ok True tail 8 b'\x1f\x8b\x08\x00\x00\x00\x00\x00\x00\x03\xec\xbag\xb3\x94\xd7\x82\xa5\xb9\x81\xe3\xf1 \x90'
sub-13/func/sub-13_task-onebacktask_run-01_bold.nii.gz md5 ok; err None eof True len 47309152 exp 47309152 isize 47309152 crc ok False tail 8 b'\x1f\x8b\x08\x00\x00\x00\x00\x00\x00\x03\xc4\xbd\x05t\x9c\xd5\xd7>\xba\xf7>\xc1[\xdc'
   slices/vols [339.0, 342.0, 343.0, 341.0, 342.0, 341.0, 341.0, 341.0, 341.0, 342.0, 343.0, 342.0, 343.0, 342.0, 341.0, 341.0, 341.0, 341.0, 342.0, 342.0, 342.0, 342.0, 341.0, 341.0, 341.0, 342.0, 343.0, 342.0, 343.0, 342.0, 342.0, 341.0, 342.0, 342.0, 342.0, 343.0, 342.0, 341.0, 341.0, 340.0, 341.0, 341.0, 340.0, 341.0, 342.0, 341.0, 341.0, 340.0, 341.0, 343.0, 341.0, 341.0, 341.0, 341.0, 341.0, 341.0, 341.0, 341.0, 340.0, 340.0, 341.0, 341.0, 342.0, 341.0, 341.0, 341.0, 341.0, 341.0, 341.0, 341.0, 341.0, 342.0, 342.0, 342.0, 342.0, 341.0, 342.0, 339.0, 343.0, 341.0, 342.0, 341.0, 342.0, 342.0, 342.0, 343.0, 342.0, 342.0, 343.0, 343.0, 343.0, 343.0, 343.0, 343.0, 343.0, 343.0, 343.0, 342.0, 343.0, 343.0, 343.0, 342.0, 343.0, 342.0, 343.0, 344.0, 342.0, 344.0, 343.0, 342.0, 343.0, 344.0, 344.0, 343.0, 343.0, 344.0, 344.0, 344.0, 344.0, 344.0, 344.0, 344.0, 344.0, 342.0, 343.0, 343.0, 344.0, 343.0, 344.0, 344.0, 344.0, 344.0, 344.0, 344.0, 344.0, 344.0, 343.0, 344.0, 344.0, 344.0, 344.0, 344.0, 344.0, 343.0, 344.0, 344.0, 344.0, 344.0, 343.0, 344.0, 338.0, 344.0, 343.0, 344.0, 344.0, 345.0, 345.0, 344.0, 345.0, 344.0, 344.0, 344.0, 343.0, 344.0, 340.0] -32767.0 30720.0
   maxdiff [839, 588, 629, 712, 537, 578, 898, 560, 644, 659, 526, 648, 513, 499, 689, 780, 752, 689, 773, 434, 589, 862, 890, 651, 528, 599, 746, 719, 1128, 1064, 769, 735, 992, 835, 717, 616, 586, 781, 577, 440, 637, 951, 905, 595, 520, 717, 645, 580, 765, 967, 893, 560, 636, 619, 780, 514, 515, 642, 548, 596, 739, 922, 876, 590, 623, 642, 737, 698, 605, 918, 676, 587
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; python - <<'E'
p="entries/duncan-2009/localiser.py"; s=open(p).read()
s=s.replace('''def read_nifti(record):
    return nib.Nifti1Image.from_bytes(gzip.decompress(read_bytes(record)))
''','''def gunzip(content):
    """(decompressed bytes, whether they match the CRC-32 stored in the gzip trailer).

    Python's gzip refuses a file whose stored CRC does not match; two BOLD files of the snapshot are so,
    although each has the checksum the archive gives for it.
    """
    start = 10
    if content[3] & 8:
        start = content.index(b"\\0", start) + 1
    d = zlib.decompressobj(-15)
    out = d.decompress(content[start:])
    return out, struct.unpack("<I", d.unused_data[:4])[0] == zlib.crc32(out)


def read_nifti(record):
    return nib.Nifti1Image.from_bytes(gunzip(read_bytes(record))[0])


def read_bold(record):
    """(image, data, voxel values repaired, CRC matches). The scanner's values are 0 to 4095; any other
    value is replaced by the mean of the volumes before and after (only the damaged files have any)."""
    raw, ok = gunzip(read_bytes(record))
    im = nib.Nifti1Image.from_bytes(raw)
    d = np.asarray(im.dataobj, np.float32)
    bad = np.argwhere((d < 0) | (d > 4095))
    for x, y, z, t in bad:
        near = [d[x, y, z, q] for q in (t - 1, t + 1, t - 2, t + 2) if 0 <= q < d.shape[3] and 0 <= d[x, y, z, q] <= 4095]
        d[x, y, z, t] = np.mean(near[:2])
    return im, d, bad, ok
''').replace("import os\nimport time\n","import os\nimport struct\nimport time\nimport zlib\n")
s=s.replace('''    im = read_nifti(files[bold_name(sub, run)])
    d = np.asarray(im.dataobj, np.float32)
    n_vols''','''    im, d, bad, crc_ok = read_bold(files[bold_name(sub, run)])
    n_vols''').replace('"own_t1": own_t1, "n_vols"','"own_t1": own_t1, "repaired": bad, "crc_ok": crc_ok, "n_vols"')
open(p,"w").write(s)
E
$W/venv/bin/python $W/all.py $W | tr '|' '\n' | grep -v cached; cat > $W/qc.py <<'E'
import sys,pickle,glob,numpy as np; sys.path.insert(0,"entries/duncan-2009"); import localiser as L
R=[pickle.load(open(f,"rb")) for f in sorted(glob.glob(sys.argv[1]+"/all/*.pkl"))]
print(len(R)); 
for o in R:
    a,b=o["runs"]; print(o["sub"],"MI %.3f/%.3f"%a["sides"],"gm%.2f det%.2f"%(o["gm_share"],o["scale"]),"dice %.2f %.2f"%(a["dice"],b["dice"]),"clk",L.SHIFTS[a["clock"].argmax()],L.SHIFTS[b["clock"].argmax()],"%.2f %.2f"%(a["clock"].max(),b["clock"].max()),"mot",*[round(float(np.abs(r["motion"]*[57,57,57,3,3,3]).max()),1) for r in (a,b)],"nvol",a["n_vols"],b["n_vols"],"nan",*[round(float(np.isnan(r["hp100"]["roi"][0,0][(o["gm"]>.2)]).mean()),2) for r in (a,b)], "z",*[np.round(np.nanmax((r["hp100"]["roi"][0]/np.sqrt(r["hp100"]["roi"][1]))[:2],1),1) for r in (a,b)], [len(r.get("repaired",[])) for r in (a,b)])
m=np.array([r["mean"].ravel() for o in R for r in o["runs"]]); c=np.corrcoef(m); n=len(R); s=np.repeat(np.arange(n),2); off=s[:,None]!=s[None]; print("max corr between subj",np.sort(c[off])[-6:], "within",np.sort([c[2*i,2*i+1] for i in range(n)])[:6])
g=np.array([(lambda x:(x-np.polyval(np.polyfit(np.arange(155),x,3),np.arange(155))))(r["global"][:155]) for o in R for r in o["runs"]]); c=np.corrcoef(g); print("global ts",np.sort(c[off])[-6:])
E
$W/venv/bin/python $W/qc.py $W; date -u
```

```
sub-13 72 True 
 sub-18 73 True 
 total 78.49874472618103
49
sub-01 MI 0.168/0.144 gm0.48 det0.71 dice 0.95 0.95 clk -1.5 -1.5 0.44 0.42 mot 0.7 0.5 nvol 164 164 nan 0.02 0.02 z [5. 7.] [4.  5.9] [0, 0]
sub-02 MI 0.195/0.115 gm0.46 det0.70 dice 0.95 0.95 clk -1.5 -1.5 0.36 0.45 mot 0.6 0.2 nvol 165 165 nan 0.01 0.01 z [8.3 8. ] [ 9.7 11. ] [0, 0]
sub-03 MI 0.232/0.139 gm0.49 det0.67 dice 0.95 0.95 clk -1.5 -1.5 0.49 0.41 mot 0.7 0.9 nvol 164 166 nan 0.01 0.01 z [9.  9.8] [6.3 7.4] [0, 0]
sub-04 MI 0.180/0.107 gm0.43 det0.70 dice 0.95 0.95 clk -1.5 -1.5 0.62 0.63 mot 0.4 0.3 nvol 164 166 nan 0.01 0.01 z [9.8 8.2] [7.6 8.2] [0, 0]
sub-05 MI 0.153/0.112 gm0.46 det0.81 dice 0.96 0.96 clk 0.0 0.0 0.60 0.54 mot 0.6 0.7 nvol 164 166 nan 0.01 0.01 z [10.1  7.6] [11.2  8.5] [0, 0]
sub-06 MI 0.133/0.114 gm0.48 det0.62 dice 0.94 0.94 clk -1.5 -1.5 0.54 0.56 mot 0.6 0.4 nvol 164 163 nan 0.0 0.0 z [8.9 6.7] [6.9 7.5] [0, 0]
sub-07 MI 0.126/0.106 gm0.45 det0.77 dice 0.95 0.95 clk 0.0 -1.5 0.39 0.55 mot 1.6 1.4 nvol 164 164 nan 0.04 0.03 z [7.5 5.3] [10.3  5. ] [0, 0]
sub-08 MI 0.241/0.138 gm0.44 det0.87 dice 0.95 0.95 clk 0.0 0.0 0.53 0.46 mot 0.4 0.3 nvol 164 166 nan 0.17 0.22 z [3.4 8.2] [3.5 6.5] [0, 0]
sub-09 MI 0.154/0.095 gm0.41 det0.99 dice 0.95 0.95 clk -1.5 -1.5 0.42 0.45 mot 0.8 2.3 nvol 165 166 nan 0.08 0.07 z [7.4 7.4] [7.5 9. ] [0, 0]
sub-10 MI 0.118/0.096 gm0.47 det0.64 dice 0.95 0.95 clk -1.5 -1.5 0.51 0.47 mot 0.4 0.4 nvol 166 166 nan 0.02 0.02 z [9.8 6.5] [8.7 5.1] [0, 0]
sub-11 MI 0.116/0.091 gm0.45 det0.81 dice 0.95 0.87 clk -1.5 -1.5 0.51 0.46 mot 0.2 0.3 nvol 166 166 nan 0.06 0.02 z [8.2 6.3] [7.3 6.8] [0, 0]
sub-12 MI 0.118/0.095 gm0.49 det0.83 dice 0.95 0.95 clk 0.0 0.0 0.69 0.39 mot 1.2 1.2 nvol 165 166 nan 0.01 0.01 z [10.2  7.3] [4.7 5.5] [0, 0]
sub-13 MI 0.236/0.154 gm0.46 det0.85 dice 0.95 0.95 clk -1.5 -1.5 0.54 0.56 mot 1.8 0.9 nvol 165 166 nan 0.04 0.06 z [8.6 6.2] [10.3  6.9] [13, 0]
sub-14 MI 0.157/0.092 gm0.46 det0.77 dice 0.96 0.96 clk -1.5 -1.5
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cat > $W/swap.py <<'E'
import sys,time,pickle; sys.path.insert(0,"entries/duncan-2009"); import localiser as L, numpy as np
from concurrent.futures import ProcessPoolExecutor
def go(a):
    F,s,mod=a; out=[]
    ev={r:L.repair_events(L.read_events(F[L.events_name(s,r)]),mod[r])[0] for r in (1,2)}
    for r in (1,2):
        im,d,bad,ok=L.read_bold(F[L.bold_name(s,r)]); n=d.shape[3]; d=d[...,2:]; m=L.brain_mask_epi(d[...,::4].mean(-1)); o=pickle.load(open(sys.argv[1]+f"/all/{s}.pkl","rb"))
        Y=L.smooth(d,m)[m].astype(float); sh=np.arange(-6,6.1,1.5)
        p=[L.clock_profile(Y,ev[q],n,o["runs"][r-1]["motion"],sh) for q in (r,3-r)]
        out.append((round(p[0].max(),3),sh[p[0].argmax()],round(p[1].max(),3),sh[p[1].argmax()]))
    return s,out
if __name__=="__main__":
    F=L.list_files(); mod=L.template_events(F); S=sorted({f[:6] for f in F if f.startswith("sub-")}); t=time.time()
    with ProcessPoolExecutor(4) as p:
        for s,o in p.map(go,[(F,s,mod) for s in S]): print(s,[tuple(map(float,q)) for q in o],"<<<<" if any(q[2]>q[0] for q in o) else "")
    print(time.time()-t)
E
$W/venv/bin/python $W/swap.py $W
```

```
sub-01 [(0.445, -1.5, 0.282, -1.5), (0.418, -1.5, 0.218, -1.5)] 
sub-02 [(0.362, -1.5, 0.189, -6.0), (0.452, -1.5, 0.249, 6.0)] 
sub-03 [(0.486, -1.5, 0.308, -1.5), (0.396, -1.5, 0.257, 1.5)] 
sub-04 [(0.617, -1.5, 0.384, 0.0), (0.627, -1.5, 0.343, -1.5)] 
sub-05 [(0.602, 0.0, 0.27, 4.5), (0.543, 0.0, 0.291, -4.5)] 
sub-06 [(0.54, -1.5, 0.352, -1.5), (0.555, -1.5, 0.363, -1.5)] 
sub-07 [(0.384, 0.0, 0.3, 1.5), (0.543, -1.5, 0.339, 0.0)] 
sub-08 [(0.528, 0.0, 0.274, 0.0), (0.455, 0.0, 0.181, -1.5)] 
sub-09 [(0.419, -1.5, 0.265, -6.0), (0.444, -1.5, 0.197, 1.5)] 
sub-10 [(0.517, -1.5, 0.402, -1.5), (0.468, -1.5, 0.258, -1.5)] 
sub-11 [(0.508, -1.5, 0.416, -1.5), (0.45, -1.5, 0.331, -1.5)] 
sub-12 [(0.687, 0.0, 0.403, 0.0), (0.391, 0.0, 0.165, 0.0)] 
sub-13 [(0.527, -1.5, 0.378, -1.5), (0.559, -1.5, 0.402, -1.5)] 
sub-14 [(0.441, -1.5, 0.326, -1.5), (0.437, -1.5, 0.272, -1.5)] 
sub-15 [(0.606, -1.5, 0.408, -1.5), (0.519, -1.5, 0.244, -1.5)] 
sub-16 [(0.415, -1.5, 0.181, -6.0), (0.403, -1.5, 0.182, 6.0)] 
sub-17 [(0.428, -1.5, 0.243, -1.5), (0.442, -1.5, 0.177, -1.5)] 
sub-18 [(0.521, -1.5, 0.278, 0.0), (0.441, 0.0, 0.232, -1.5)] 
sub-19 [(0.488, 1.5, 0.324, 1.5), (0.414, 0.0, 0.272, 1.5)] 
sub-20 [(0.407, 0.0, 0.283, 1.5), (0.517, 0.0, 0.255, 0.0)] 
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; python - <<'E'
p="entries/duncan-2009/localiser.py"; s=open(p).read()
s=s.replace('''    events, note = repair_events(read_events(files[events_name(sub, run)]), model[run])
''','''    # which run's events file fits this run: the one of the same number, or the other one's
    both = [repair_events(read_events(files[events_name(sub, q)]), model[q]) for q in (run, 3 - run)]
    clocks = [clock_profile(Y, e, n_vols, motion, SHIFTS) for e, _ in both]
    swapped = clocks[1].max() > clocks[0].max()
    events, note = both[int(swapped)]
''').replace('''           "clock": clock_profile(Y, events, n_vols, motion, SHIFTS),
''','''           "clock": clocks[0], "clock_other": clocks[1], "swapped": bool(swapped),
''')
s+='''

def load_all(workers=4):
    """Every subject through process_subject, in parallel; also the template and the file list."""
    files, template = list_files(), Template()
    model = template_events(files)
    subs = sorted({f[:6] for f in files if f.startswith("sub-")})
    with ProcessPoolExecutor(workers) as pool:
        results = list(pool.map(process_subject, [(files, s, template, model) for s in subs]))
    return files, template, results


# ---------------------------------------------------------------- higher levels (M3)

def fixed_effects(cope, var, dof):
    """Inverse-variance average over runs (axis 0): cope, varcope, dof (summed)."""
    w = 1 / var
    v = 1 / w.sum(0)
    return (cope * w).sum(0) * v, v, dof * len(cope)


def flame1(cope, var, n_iter=60):
    """Group mean by FLAME stage 1 (Beckmann et al. 2003, Woolrich et al. 2004).

    cope, var: subjects x voxels. The between-subject variance maximises its marginal posterior under the
    reference prior (golden-section search on a log scale), the mean is the weighted average given it, and
    t has n - 1 degrees of freedom. Returns mean, Z.
    """
    ok = np.isfinite(cope) & np.isfinite(var)
    n = ok.sum(0)
    c, v = np.where(ok, cope, 0).astype(float), np.where(ok, var, 1).astype(float)

    def stats_at(s):
        w = ok / (v + s)
        a = w.sum(0)
        m = (w * c).sum(0) / a
        return w, a, m

    def loss(s):
        w, a, m = stats_at(s)
        return -(0.5 * np.log(np.where(ok, w, 1)).sum(0) - 0.5 * np.log(a) - 0.5 * (w * (c - m) ** 2).sum(0)
                 + 0.5 * np.log((w ** 2).sum(0)))
    total = np.nanvar(np.where(ok, cope, np.nan), 0, ddof=1) + 1e-9
    lo, hi = np.log(total * 1e-4), np.log(total * 10)
    g = (np.sqrt(5) - 1) / 2
    x1, x2 = hi - g * (hi - lo), lo + g * (hi - lo)
    f1, f2 = loss(np.exp(x1)), loss(np.exp(x2))
    for _ in range(n_iter):
        left = f1 < f2
        hi, lo = np.where(left, x2, hi), np.where(left, lo, x1)
        x1n, x2n = hi - g * (hi - lo), lo + g * (hi - lo)
        x1, x2 = x1n, x2n
        f1, f2 = loss(np.exp(x1)), loss(np.exp(x2))
        if np.max(hi - lo) < 1e-3:
            break
    w, a, m = stats_at(np.exp((lo + hi) / 2))
    return m, t_to_z(m * np.sqrt(a), n - 1)


def ols_group(cope):
    n = np.isfinite(cope).sum(0)
    m, s = np.nanmean(cope, 0), np.nanstd(cope, 0, ddof=1)
    return m, t_to_z(m / (s / np.sqrt(n)), n - 1)


# ---------------------------------------------------------------- regions (M4)

# M4, outline reading (b): the gyri the Methods name, in the Harvard-Oxford atlas (maximum probability map
# without threshold, so that the sulci between them are included).
NAMED = {"ventral": (15, 16, 38, 39, 40),      # inferior temporal (posterior, temporooccipital), fusiform
         "lateral": (16, 23, 39, 40)}          # the same without the anterior parts, lateral occipital inferior
GM_LEVEL = 0.2                                 # M4: at least a 20% chance of being grey matter


def region(name, outline, voxel, template):
    """Boolean over ROI_XYZ: inside the printed limits, on the voxel grid, and in the named gyri for outline 'gyri'."""
    m = np.all([(ROI_XYZ[:, i] >= lo) & (ROI_XYZ[:, i] <= hi) for i, (lo, hi) in enumerate(BOXES[name])], 0)
    if voxel == 2:
        m &= np.all(ROI_XYZ % 2 == 0, 1)
    if outline == "gyri":
        m &= np.isin(sample(template.atlas, template.atlas_affine, ROI_XYZ, order=0), NAMED[name])
    return m


# ---------------------------------------------------------------- consistency (M6, M7)

THRESHOLDS = (1.64, 2.3, 3.09, 4.0, 5.0)


def consistency(a, b):
    """R = 2 Vij / (Vi + Vj) (equation 1); nan when neither run has an active voxel."""
    n = a.sum() + b.sum()
    return 2 * (a & b).sum() / n if n else np.nan


def contiguous(z, mask, threshold, order, voxel, neighbours, within, radius=9.0):
    """Active voxels contiguous with the run's peak in the mask and within 9 mm of it (M7), over ROI_XYZ.

    order 'cluster' forms the cluster and then cuts it at 9 mm, 'sphere' judges contiguity inside the
    sphere; within: whether only voxels of the mask count.
    """
    step = voxel
    sub = tuple(slice(int(a[0] % step), None, step) for a in ROI_AXES)
    vol = z.reshape(ROI_SHAPE)[sub]
    m = mask.reshape(ROI_SHAPE)[sub]
    xyz = ROI_XYZ.reshape(ROI_SHAPE + (3,))[sub]
    inside = np.where(m & np.isfinite(vol), vol, -np.inf)
    k = np.unravel_index(np.argmax(inside), vol.shape)
    act = np.nan_to_num(vol, nan=-99) > threshold
    if within:
        act = act & m
    out = np.zeros(ROI_SHAPE, bool)
    if act[k]:
        near = ((xyz - xyz[k]) ** 2).sum(-1) <= radius ** 2 + 1e-6
        if order == "sphere":
            act = act & near
        lab = ndimage.label(act, np.ones((3, 3, 3)) if neighbours == 26 else None)[0]
        out[sub] = (lab == lab[k]) & near
    return out.reshape(-1)
'''
open(p,"w").write(s)
E
rm $W/all/sub-42.pkl $W/all/sub-49.pkl; $W/venv/bin/python $W/all.py $W | tr '|' '\n' | grep -v cached; $W/venv/bin/python $W/qc.py $W | grep "sub-4[29]"
```

```
sub-42 64 True 
 sub-49 71 True 
 total 81.72177743911743
sub-42 MI 0.149/0.092 gm0.44 det0.65 dice 0.95 0.95 clk 4.5 -4.5 0.23 0.28 mot 1.2 1.0 nvol 165 166 nan 0.01 0.0 z [8.4 6.7] [7.8 5.3] [0, 0]
sub-49 MI 0.158/0.112 gm0.41 det0.89 dice 0.96 0.96 clk 1.5 -4.5 0.30 0.34 mot 0.7 0.6 nvol 165 166 nan 0.08 0.06 z [8.7 4.9] [10.2  5.7] [0, 0]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cat >> entries/duncan-2009/localiser.py <<'E'


# ---------------------------------------------------------------- one reading of M1 to M4, all measures

READINGS = [(f, v, o, g) for f in ("hp100", "none") for v in (1, 2) for o in ("gyri", "box")
            for g in ("template", "mean", "own")]
REGION_CONTRAST = {"ventral": "words", "lateral": "objects"}


class Study:
    """The results of load_all, with the maps of every subject at the ROI voxels stacked."""

    def __init__(self, results, template):
        self.results, self.template = results, template
        self.subjects = [r["sub"] for r in results]
        self.names = list(CONTRASTS)
        self.maps = {f: np.array([[run[f]["roi"] for run in r["runs"]] for r in results], np.float64) for f in FILTERS}
        self.dof = {f: np.array([[run[f]["dof"] for run in r["runs"]] for r in results]) for f in FILTERS}
        gm = segment(template.head * template.mask, template.mask, template.affine)
        self.gm = {"template": sample(gm, template.affine, ROI_XYZ)}
        own_t1 = np.array([r["own_t1"] for r in results])
        self.gm["mean"] = np.mean([r["gm"] for r in results if r["own_t1"]], 0)
        # a subject without a scan of their own takes the average
        self.gm["own"] = np.where(own_t1[:, None], [r["gm"] for r in results], self.gm["mean"])
        self.run_z, self.fe, self.fe_z = {}, {}, {}
        for f in FILTERS:
            c, v = self.maps[f][:, :, 0], self.maps[f][:, :, 1]
            with np.errstate(all="ignore"):
                self.run_z[f] = t_to_z(c / np.sqrt(v), self.dof[f][:, :, None, None])
                fc, fv, _ = fixed_effects(np.moveaxis(c, 1, 0), np.moveaxis(v, 1, 0), 0)
                self.fe[f] = (fc, fv)
                self.fe_z[f] = t_to_z(fc / np.sqrt(fv), self.dof[f].sum(1)[:, None, None])

    def masks(self, name, reading):
        """Subjects x voxels: the mask of each subject (the same for all unless the grey matter is their own)."""
        f, voxel, outline, source = reading
        m = region(name, outline, voxel, self.template)
        return np.broadcast_to(m & (self.gm[source] >= GM_LEVEL), (len(self.subjects), len(m)))

    def group(self, f, contrast, voxels, keep=None, ols=False):
        """Group mean and Z of a contrast at some ROI voxels."""
        k = self.names.index(contrast)
        keep = np.ones(len(self.subjects), bool) if keep is None else keep
        c, v = self.fe[f][0][keep][:, k][:, voxels], self.fe[f][1][keep][:, k][:, voxels]
        return ols_group(c) if ols else flame1(c, v)


def peaks(z, masks):
    """Index and height of the highest voxel of each row of z inside its mask."""
    inside = np.where(masks & np.isfinite(z), z, -np.inf)
    i = inside.argmax(1)
    return i, inside[np.arange(len(z)), i]
E
cat > $W/ana.py <<'E'
import sys,pickle,glob,time,numpy as np,pandas as pd,os; sys.path.insert(0,"entries/duncan-2009"); import localiser as L
from concurrent.futures import ProcessPoolExecutor
W=sys.argv[1]
def one(rd):
    f=rd[0]; S=ST; n=len(S.subjects); o={}; X=L.ROI_XYZ
    for reg,con in (("ventral","words"),("lateral","objects")):
        M=S.masks(reg,rd); k=S.names.index(con); gmask=M.sum(0)>=n/2; idx=np.where(gmask)[0]; o[reg+"_nvox"]=M.sum(1).mean()
        for c in ("words","objects","objects_words","words_consonants"):
            m,z=S.group(f,c,idx); j=np.nanargmax(z); o[f"G_{reg}_{c}"]=(tuple(X[idx[j]].astype(int).tolist()),round(float(z[j]),2))
            if c==con: gp=X[idx[j]]
        i,h=peaks_=L.peaks(S.fe_z[f][:,k],M); o[reg+"_low"]=np.sort(h)[:5].round(2).tolist(); o[reg+"_mz"]=(h.mean().round(1),h.std(ddof=1).round(1)); o[reg+"_sd"]=X[i].std(0,ddof=1).round(1).tolist(); o[reg+"_mean"]=X[i].mean(0).round(0).tolist()
        pp={"ventral":(-42,-50,-20),"lateral":(-41,-78,-9)}[reg]; o[reg+"_dist"]=[np.linalg.norm(X[i]-g,axis=1).mean().round(1) for g in (gp,pp)]
        z=S.run_z[f][:,:,k]; i1,_=L.peaks(z[:,0],M); i2,_=L.peaks(z[:,1],M); d=np.abs(X[i1]-X[i2]); e=np.linalg.norm(d,axis=1); o[reg+"_intra"]=e.mean().round(1); o[reg+"_same45"]=((e<=3).sum()*45/n,(d.max(1)<=3).sum()*45/n); o[reg+"_far45"]=(e>12).sum()*45/n
        R=np.array([[L.consistency((z[s,0]>t)&M[s],(z[s,1]>t)&M[s]) for t in L.THRESHOLDS] for s in range(n)]); V=np.array([[[((z[s,r]>t)&M[s]).sum() for t in L.THRESHOLDS] for r in (0,1)] for s in range(n)])
        Rb=np.where((V>0).all(1),R,np.nan); o[reg+"_Ra"]=np.nanmean(R,0).round(2).tolist(); o[reg+"_Rb"]=np.nanmean(Rb,0).round(2).tolist(); o[reg+"_none45"]=((V[...,4]==0).all(1).sum()*45/n,(V[...,4]==0).any(1).sum()*45/n)
        if CON:
            C=np.array([[L.consistency(*[L.contiguous(z[s,r],M[s],t,"cluster",rd[1],26,True) for r in (0,1)]) for t in L.THRESHOLDS] for s in range(n)]); o[reg+"_C"]=np.nanmean(C,0).round(2).tolist()
    return rd,o
CON=True
if __name__=="__main__":
    R=[pickle.load(open(f,"rb")) for f in sorted(glob.glob(W+"/all/*.pkl"))]; T=L.Template(); t=time.time(); ST=L.Study(R,T); print("study",time.time()-t); pickle.dump(ST,open(W+"/study.pkl","wb"))
    with ProcessPoolExecutor(4) as p: out=list(p.map(one,L.READINGS))
    pickle.dump(out,open(W+"/ana.pkl","wb")); print(time.time()-t); d=pd.DataFrame([o for _,o in out],index=["/".join(map(str,r)) for r,_ in out]).T
    for i in range(0,24,6): print(d.iloc[:,i:i+6].to_string(max_colwidth=60))
E
$W/venv/bin/python $W/ana.py $W; date -u
```

```
<persisted-output>
Output too large (30KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec718e44-a06a-42cb-8dde-04c7366ea5db/tool-results/b49vt6yzj.txt

Preview (first 2KB):
study 37.739635944366455
66.06735181808472
                                     hp100/1/gyri/template               hp100/1/gyri/mean                hp100/1/gyri/own            hp100/1/box/template                hp100/1/box/mean                 hp100/1/box/own
ventral_nvox                                        7090.0                         12573.0                     9535.714286                         10474.0                         16733.0                    12744.469388
G_ventral_words                    ((-43, -49, -17), 8.63)         ((-43, -49, -17), 8.63)         ((-43, -49, -17), 8.63)         ((-43, -49, -17), 8.63)         ((-43, -49, -17), 8.63)         ((-43, -49, -17), 8.63)
G_ventral_objects                  ((-40, -48, -17), 9.17)         ((-40, -48, -17), 9.17)         ((-40, -48, -17), 9.17)         ((-40, -48, -17), 9.17)         ((-40, -48, -17), 9.17)         ((-40, -48, -17), 9.17)
G_ventral_objects_words            ((-31, -57, -16), 9.62)         ((-31, -57, -16), 9.62)         ((-31, -57, -16), 9.62)         ((-31, -57, -16), 9.62)         ((-31, -57, -16), 9.62)         ((-31, -57, -16), 9.62)
G_ventral_words_consonants         ((-46, -45, -26), 5.14)         ((-46, -45, -26), 5.14)         ((-46, -45, -26), 5.14)         ((-46, -45, -26), 5.14)         ((-46, -45, -26), 5.14)         ((-46, -45, -26), 5.14)
ventral_low                 [3.15, 5.68, 5.88, 6.01, 6.07]  [3.15, 5.68, 6.07, 6.16, 6.27]  [3.15, 5.68, 6.03, 6.16, 6.27]  [3.15, 5.68, 5.88, 6.16, 6.37]   [3.15, 5.68, 6.16, 6.27, 6.6]   [3.15, 5.68, 6.16, 6.27, 6.6]
ventral_mz                                      (8.9, 2.0)                      (9.1, 2.1)                      (9.1, 2.1)                      (9.3, 2.1)                      (9.4, 2.1)      
[... 2 more lines not kept]
```

**Agent**

The group word peak lands at (-43, -49, -17), against the paper's (-42, -50, -20). Viewing the rest compactly.

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cat > $W/sh.py <<'E'
import sys,pickle; out=pickle.load(open(sys.argv[1]+"/ana.pkl","rb"))
ks=list(out[0][1])
def fl(v):
    if isinstance(v,(list,tuple)): return "["+" ".join(fl(x) for x in v)+"]"
    return f"{float(v):g}"
for k in ks:
    print("##",k); seen={}
    for r,o in out: seen.setdefault(fl(o[k]),[]).append("/".join(x[:4] if isinstance(x,str) else str(x) for x in r))
    for v,r in seen.items(): print("   ",v,"<-",len(r), " ".join(r) if len(r)<4 else r[0]+"...")
E
$W/venv/bin/python -c "import numpy" ; $W/venv/bin/python $W/sh.py $W
```

```
## ventral_nvox
    7090 <- 2 hp10/1/gyri/temp none/1/gyri/temp
    12573 <- 2 hp10/1/gyri/mean none/1/gyri/mean
    9535.71 <- 2 hp10/1/gyri/own none/1/gyri/own
    10474 <- 2 hp10/1/box/temp none/1/box/temp
    16733 <- 2 hp10/1/box/mean none/1/box/mean
    12744.5 <- 2 hp10/1/box/own none/1/box/own
    891 <- 2 hp10/2/gyri/temp none/2/gyri/temp
    1620 <- 2 hp10/2/gyri/mean none/2/gyri/mean
    1229.73 <- 2 hp10/2/gyri/own none/2/gyri/own
    1398 <- 2 hp10/2/box/temp none/2/box/temp
    2247 <- 2 hp10/2/box/mean none/2/box/mean
    1710.12 <- 2 hp10/2/box/own none/2/box/own
## G_ventral_words
    [[-43 -49 -17] 8.63] <- 6 hp10/1/gyri/temp...
    [[-42 -50 -18] 8.56] <- 6 hp10/2/gyri/temp...
    [[-43 -49 -17] 8.64] <- 6 none/1/gyri/temp...
    [[-42 -50 -16] 8.58] <- 6 none/2/gyri/temp...
## G_ventral_objects
    [[-40 -48 -17] 9.17] <- 6 hp10/1/gyri/temp...
[... 392 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; date -u; cat >> entries/duncan-2009/localiser.py <<'E'


# The reading adopted where readings disagree: FSL's default filter (the analysis was run in FSL), 1 mm voxels
# (the printed peaks have odd coordinates, which the 2 mm template does not have), the gyri the Methods name,
# and grey matter from the segmentation of the standard template (the masks "were drawn in standard space").
MAIN = ("hp100", 1, "gyri", "template")
M7_READINGS = [(o, w, n) for o in ("cluster", "sphere") for w in (True, False) for n in (26, 6)]
PRINTED_PEAK = {"ventral": (-42, -50, -20), "lateral": (-41, -78, -9)}


def measure(study, reading, keep=None, m7=("cluster", True, 26), ols=False):
    """Every number the imaging criteria use, under one reading of M1 to M4 (and one of M7)."""
    f, voxel, _, _ = reading
    keep = np.ones(len(study.subjects), bool) if keep is None else keep
    out = {"n": int(keep.sum()), "reading": reading}
    for name, con in REGION_CONTRAST.items():
        M = study.masks(name, reading)[keep]
        k = study.names.index(con)
        o = out[name] = {"mask": M}
        idx = np.where(M.mean(0) >= 0.5)[0]          # group mask: for the own-T1 reading, half of the subjects
        o["group_voxels"] = idx
        for c in study.names:
            m, z = study.group(f, c, idx, keep, ols)
            j = int(np.nanargmax(z))
            o[c] = {"xyz": ROI_XYZ[idx[j]], "z": float(z[j]), "map": z, "mean": m}
        z = study.fe_z[f][keep][:, k]
        i, h = peaks(z, M)
        o["peak_index"], o["peak_xyz"], o["peak_z"] = i, ROI_XYZ[i], h
        o["to_group"] = np.linalg.norm(ROI_XYZ[i] - o[con]["xyz"], axis=1)
        o["to_printed"] = np.linalg.norm(ROI_XYZ[i] - np.array(PRINTED_PEAK[name]), axis=1)
        rz = study.run_z[f][keep][:, :, k]
        a, b = (ROI_XYZ[peaks(rz[:, r], M)[0]] for r in (0, 1))
        o["run_peaks"] = (a, b)
        o["run_offset"], o["run_distance"] = np.abs(a - b).max(1), np.linalg.norm(a - b, axis=1)
        with np.errstate(invalid="ignore"):
            act = np.array([(rz > t) & M[:, None] for t in THRESHOLDS])          # threshold, subject, run, voxel
        o["V"] = act.sum(-1).transpose(1, 2, 0)                                    # subject, run, threshold
        o["Vij"] = act.all(2).sum(-1).T
        o["R"] = np.array([[consistency(act[t, s, 0], act[t, s, 1]) for t in range(5)] for s in range(len(M))])
        o["both"] = (o["V"] > 0).all(1)
        o["R_both"] = np.where(o["both"], o["R"], np.nan)                         # M6 reading (b)
        cen = [[[ROI_XYZ[act[t, s, r]].mean(0) if act[t, s, r].any() else [np.nan] * 3 for t in range(5)]
                for r in (0, 1)] for s in range(len(M))]
        o["centre_distance"] = np.linalg.norm(np.subtract(*np.moveaxis(np.array(cen), 1, 0)), axis=2)
        C = np.full((len(M), 5), np.nan)
        for s in range(len(M)):
            for t, level in enumerate(THRESHOLDS):
                C[s, t] = consistency(*[contiguous(rz[s, r], M[s], level, m7[0], voxel, m7[2], m7[1]) for r in (0, 1)])
        o["C"], o["C_both"] = C, np.where(o["both"], C, np.nan)
    v = out["ventral"]
    k = study.names.index("words_consonants")
    M = v["mask"]
    v["wc_peak"] = peaks(study.fe_z[f][keep][:, k], M)[1]
    with np.errstate(invalid="ignore"):
        act = np.array([(study.run_z[f][keep][:, :, k] > t) & M[:, None] for t in THRESHOLDS])
    v["wc_R"] = np.array([[consistency(act[t, s, 0], act[t, s, 1]) for t in range(5)] for s in range(len(M))])
    return out


def within(x, expected, tolerance):
    return abs(x - expected) <= tolerance + 1e-9


def grade(full, part):
    return "reproduced" if full else "partially_reproduced" if part else "not_reproduced"


def judge(m, m6="a"):
    """{claim: (outcome, measured values)} for one result of measure(), by the claims file's criteria.

    m6 is the reading of who lacks activation: 'a' no active voxel in either run, 'b' none in at least one.
    """
    V, L, out, n = m["ventral"], m["lateral"], {}, m["n"]
    to45 = 45 / n
    p001 = 3.09

    def peak(claim, region_, contrast, xyz, z, tol):
        g = m[region_][contrast]
        ok = all(within(a, b, 6) for a, b in zip(g["xyz"], xyz)) and within(g["z"], z, tol)
        out[claim] = grade(ok, g["z"] > p001), [*map(int, g["xyz"]), round(g["z"], 2)]
    peak("group-words-ventral-peak", "ventral", "words", (-42, -50, -20), 7.7, 0.77)
    peak("group-objects-ventral-peak", "ventral", "objects", (-40, -58, -20), 7.9, 0.79)
    peak("group-objects-lateral-peak", "lateral", "objects", (-41, -78, -9), 7.5, 0.75)
    peak("group-words-lateral-peak", "lateral", "words", (-37, -84, -11), 6.9, 0.69)
    j = int(np.nanargmax(V["objects"]["map"]))
    zc, mo, mw = V["objects_words"]["map"][j], V["objects_fix"]["mean"][j], V["words"]["mean"][j]
    out["group-ventral-objects-words-equal"] = ("not_reproduced" if zc > p001 else grade(mo >= mw, True)), [round(float(zc), 2)]
    low = V["peak_z"].min()
    out["inter-words-all-have-peak"] = grade(low >= 3.15, (V["peak_z"] >= 3.15).mean() >= 0.9), [round(float(low), 3)]
    sd = V["peak_xyz"].std(0, ddof=1)
    out["inter-words-rostrocaudal-spread"] = (grade(sd.argmax() == 1 and within(sd[0], 5, .5) and within(sd[1], 7, .7)
                                                    and within(sd[2], 5, .5), sd.argmax() == 1), sd.round(2).tolist())
    dw = [V["to_group"].mean(), V["to_printed"].mean()]
    out["inter-words-distance-to-group"] = grade(any(within(d, 15.2, 1.5) for d in dw), False), [round(d, 1) for d in dw]
    low = L["peak_z"].min()
    out["inter-objects-all-have-peak"] = grade(low >= 2.43, (L["peak_z"] >= 2.43).mean() >= 0.9), [round(float(low), 3)]
    do = [L["to_group"].mean(), L["to_printed"].mean()]
    a, b = [within(d, 9.2, 1.0) for d in do], [x < y for x, y in zip(do, dw)]
    out["inter-objects-distance-to-group"] = grade(any(x and y for x, y in zip(a, b)), any(a + b)), [round(d, 1) for d in do]
    d = [V["run_distance"].mean(), L["run_distance"].mean()]
    k = [within(d[0], 7.4, .74), within(d[1], 8.3, .83)]
    out["intra-peak-distance"] = grade(all(k), any(k)), [round(x, 2) for x in d]
    same = [[(q["run_distance"] <= 3).sum() * to45, (q["run_offset"] <= 3).sum() * to45] for q in (V, L)]
    k = [[within(same[0][r], 17, 1.7), within(same[1][r], 11, 1.1)] for r in (0, 1)]
    out["intra-peaks-same-place"] = grade(any(map(all, k)), any(map(any, k))), [round(x, 1) for r in (0, 1) for x in (same[0][r], same[1][r])]
    far = [(q["run_distance"] > 12).sum() * to45 for q in (V, L)]
    k = [within(x, 12, 1.2) for x in far]
    out["intra-peaks-far-apart"] = grade(all(k), any(k)), [round(x, 1) for x in far]
    R = "R" if m6 == "a" else "R_both"
    rv, rl = np.nanmean(V[R], 0), np.nanmean(L[R], 0)
    top = [r.argmax() == 0 for r in (rv, rl)]
    k = [within(rv[0], .64, .059), within(rl[0], .60, .078)]
    out["fig3a-overlap-lowest-threshold"] = grade(all(k + top), any(k) or all(top)), [round(rv[0], 3), round(rl[0], 3)]
    falls, lower = [(np.diff(r) < 0).all() for r in (rv, rl)], [r[4] < r[0] for r in (rv, rl)]
    out["fig3a-overlap-falls-with-threshold"] = grade(all(falls), all(lower) or any(falls)), [rv.round(3).tolist(), rl.round(3).tolist()]
    three = [(rv + rl) / 2, rv, rl]
    k = [[within(r[3], .30, .098), within(r[4], .21, .098)] for r in three]
    out["fig3a-overlap-highest-thresholds"] = grade(any(map(all, k)), any(map(any, k))), [r[3:].round(3).tolist() for r in three]
    none = [[(~(q["V"][:, :, 4] > 0).any(1)).sum() * to45, (~(q["V"][:, :, 4] > 0).all(1)).sum() * to45] for q in (V, L)]
    k = [[within(none[0][r], 8, .8), within(none[1][r], 18, 1.8)] for r in (0, 1)]
    low_ok = all((q["V"][:, :, 0] > 0).any(1).all() for q in (V, L))
    out["froi-missing-at-highest-threshold"] = (grade(any(map(all, k)), any(map(any, k)) or (none[1][0] > none[0][0] and low_ok)),
                                                [round(none[q][r], 1) for r in (0, 1) for q in (0, 1)])
    hold = []
    for q in (V, L):
        s = q["both"][:, 0] & q["both"][:, 4]
        share = q["Vij"][s] / q["V"][s].min(1)
        hold.append((share[:, 4].mean() < share[:, 0].mean(), np.nanmean(q["centre_distance"][s, 4]) > np.nanmean(q["centre_distance"][s, 0]),
                     share[:, 0].mean(), share[:, 4].mean(), np.nanmean(q["centre_distance"][s, 0]), np.nanmean(q["centre_distance"][s, 4]), int(s.sum())))
    for r, tag in enumerate("ab"):
        out["fig4-fewer-and-separate-voxels:" + tag] = (grade(hold[0][r] and hold[1][r], hold[0][r] or hold[1][r]),
                                                         [round(float(x), 2) for h in hold for x in h[2 + 2 * r:4 + 2 * r]])
    C = "C" if m6 == "a" else "C_both"
    cv, cl = np.nanmean(V[C], 0), np.nanmean(L[C], 0)
    top = [r.argmax() == 0 for r in (cv, cl)]
    k = [within(cv[0], .50, .098), within(cl[0], .45, .098)]
    out["fig3b-contiguous-lowest-threshold"] = grade(all(k + top), any(k) or all(top)), [round(cv[0], 3), round(cl[0], 3)]
    k, lower = [within(cv[4], .27, .098), within(cl[4], .21, .118)], [r[4] < r[0] for r in (cv, cl)]
    out["fig3b-contiguous-highest-threshold"] = grade(all(k + lower), any(k) or all(lower)), [round(cv[4], 3), round(cl[4], 3)]
    qual = all(r.argmax() == 0 and r[4] < r[0] for r in (rv, rl, cv, cl))
    gap = [abs(x[t] - y[t]) for x, y in ((rv, cv), (rl, cl)) for t in (0, 4)]
    out["fig3b-similar-to-fig3a"] = grade(qual and max(gap) <= .165, qual or max(gap) <= .165), [round(x, 3) for x in gap]
    # words over consonants, at each threshold t: (a) some subjects lack an active voxel though all have one for words
    wc, w = V["wc_peak"], V["peak_z"]
    r_wc = np.nanmean(V["wc_R"], 0)
    res = []
    for t, level in enumerate(THRESHOLDS):
        group = V["words_consonants"]["z"] > level
        a, b = bool((wc <= level).any() and (w > level).all()), bool(r_wc[t] < np.nanmean(V["R"], 0)[t])
        res.append((level, group, int((wc <= level).sum()), int((w <= level).sum()), a, round(r_wc[t], 2), b,
                    grade(group and (a or b), group)))
    out["words-over-consonants-group-only"] = res[2][-1], res
    return out
E
cat > $W/j.py <<'E'
import sys,pickle,time,numpy as np,collections; sys.path.insert(0,"entries/duncan-2009"); import localiser as L
from concurrent.futures import ProcessPoolExecutor
ST=pickle.load(open(sys.argv[1]+"/study.pkl","rb"))
KEEP=~np.isin(ST.subjects,["sub-03","sub-09","sub-29","sub-43"])
def go(a):
    r,kw=a; m=L.measure(ST,r,**kw); return a,{q:L.judge(m,q) for q in "ab"}, {k:m[k]["objects_words"]["z"] for k in ("ventral","lateral")}
if __name__=="__main__":
    t=time.time(); jobs=[(r,{}) for r in L.READINGS]+[(L.MAIN,{"m7":q}) for q in L.M7_READINGS[1:]]+[(L.MAIN,{"keep":KEEP}),(L.MAIN,{"ols":True})]
    with ProcessPoolExecutor(4) as p: out=list(p.map(go,jobs))
    pickle.dump(out,open(sys.argv[1]+"/judge.pkl","wb")); print(time.time()-t); g=lambda i,q:out[i][1][q]
    for c in g(0,"a"):
        print("##",c,"MAIN a:",g(0,"a")[c],"\n      b:",g(0,"b")[c][0],"| 24 readings a:",dict(collections.Counter(g(i,"a")[c][0] for i in range(24))),"b:",dict(collections.Counter(g(i,"b")[c][0] for i in range(24))),"\n      n45:",g(31,"a")[c] if "consonants" not in c else g(31,"a")[c][0],"ols",g(32,"a")[c] if c.startswith("group") else "", [g(i,"a")[c][0][:4]+str(g(i,"a")[c][1]) for i in range(24,31)] if c.startswith("fig3b") else "")
E
$W/venv/bin/python -W ignore $W/j.py $W
```

```
Wed Dec 30 18:19:11 UTC 2026
36.62039065361023
## group-words-ventral-peak MAIN a: ('partially_reproduced', [-43, -49, -17, 8.63]) 
      b: partially_reproduced | 24 readings a: {'partially_reproduced': 24} b: {'partially_reproduced': 24} 
      n45: ('reproduced', [-43, -49, -16, 8.36]) ols ('partially_reproduced', [-43, -49, -17, 8.64]) 
## group-objects-ventral-peak MAIN a: ('partially_reproduced', [-40, -48, -17, 9.17]) 
      b: partially_reproduced | 24 readings a: {'partially_reproduced': 24} b: {'partially_reproduced': 24} 
      n45: ('partially_reproduced', [-40, -48, -17, 8.86]) ols ('partially_reproduced', [-40, -47, -17, 9.08]) 
## group-objects-lateral-peak MAIN a: ('partially_reproduced', [-41, -75, -5, 8.55]) 
      b: partially_reproduced | 24 readings a: {'partially_reproduced': 24} b: {'partially_reproduced': 24} 
      n45: ('reproduced', [-41, -75, -5, 8.21]) ols ('partially_reproduced', [-41, -75, -5, 8.5]) 
## group-words-lateral-peak MAIN a: ('partially_reproduced', [-34, -88, -5, 8.7]) 
      b: partially_reproduced | 24 readings a: {'partially_reproduced': 24} b: {'partially_reproduced': 24} 
      n45: ('partially_reproduced', [-35, -88, -5, 8.42]) ols ('partially_reproduced', [-35, -88, -7, 8.57]) 
## group-ventral-objects-words-equal MAIN a: ('reproduced', [1.15]) 
      b: reproduced | 24 readings a: {'reproduced': 24} b: {'reproduced': 24} 
      n45: ('reproduced', [0.91]) ols ('reproduced', [0.74]) 
## inter-words-all-have-peak MAIN a: ('partially_reproduced', [3.146]) 
      b: partially_reproduced | 24 readings a: {'partially_reproduced': 14, 'reproduced': 10} b: {'partially_reproduced': 14, 'reproduced': 10} 
      n45: ('partially_reproduced', [3.146]) ols  
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cat >> entries/duncan-2009/localiser.py <<'E'


# ---------------------------------------------------------------- single claims

OCCIPITAL = (22, 23, 24, 32, 36, 40, 47, 48)       # Harvard-Oxford numbers of the occipital lobe's parts
INFERIOR_TEMPORAL = (14, 15, 16, 37, 38, 39)       # inferior temporal gyrus and temporal fusiform cortex


def whole_brain(study, f, contrast, chunk=20000):
    """Group Z of a contrast kept by WHOLE_BRAIN, on the 2 mm grid of the brain (FLAME stage 1)."""
    k = WHOLE_BRAIN.index(contrast)
    runs = np.array([[run[f]["brain"][:, k] for run in r["runs"]] for r in study.results], np.float64)
    c, v, _ = fixed_effects(np.moveaxis(runs[:, :, 0], 1, 0), np.moveaxis(runs[:, :, 1], 1, 0), 0)
    enough = np.isfinite(c).sum(0) >= len(c) / 2
    z = np.full(c.shape[1], np.nan)
    idx = np.where(enough)[0]
    for i in range(0, len(idx), chunk):
        j = idx[i:i + chunk]
        z[j] = flame1(c[:, j], v[:, j])[1]
    vol = np.full(study.template.brain2.shape, np.nan)
    vol[study.template.brain2] = z
    return vol


def cluster_extent(study, vol, level, xyz):
    """Of the cluster above `level` that holds the voxel nearest xyz: size, and the share of the occipital and
    inferior temporal atlas regions of each hemisphere it covers."""
    t = study.template
    lab = ndimage.label(np.nan_to_num(vol, nan=-9) > level, np.ones((3, 3, 3)))[0]
    d = np.linalg.norm(t.grid2 - np.array(xyz), axis=-1)
    d[lab == 0] = np.inf
    c = lab == lab[np.unravel_index(np.argmin(d), d.shape)]
    atlas = sample(t.atlas, t.atlas_affine, t.grid2.reshape(-1, 3).astype(float), order=0).reshape(c.shape).astype(int)
    x = t.grid2[..., 0]
    out = {"voxels": int(c.sum()), "ml": c.sum() * 8 / 1000, "nearest_mm": float(d.min())}
    for name, codes in (("occipital", OCCIPITAL), ("inferior temporal", INFERIOR_TEMPORAL)):
        for side, s in (("left", x < 0), ("right", x > 0)):
            m = np.isin(atlas, codes) & s & t.brain2
            out[f"{side} {name}"] = round(float(c[m].mean()), 2)
    return out


def peak_labels(study, m, name):
    """Harvard-Oxford label of each subject's peak, from the atlas fitted to their own scan (warp_atlas)."""
    names = {15: "inferior temporal, posterior", 16: "inferior temporal, temporooccipital", 23: "lateral occipital, inferior",
             38: "temporal fusiform, posterior", 39: "temporal occipital fusiform", 40: "occipital fusiform",
             36: "lingual", 48: "occipital pole", 13: "middle temporal, temporooccipital", 0: "none"}
    lab = [int(study.results[s]["atlas"][i]) for s, i in enumerate(m[name]["peak_index"])]
    return [names.get(q, str(q)) for q in lab]
E
cat > $W/rest.py <<'E'
import sys,pickle,time,numpy as np,collections,pandas as pd; sys.path.insert(0,"entries/duncan-2009"); import localiser as L
from statsmodels.stats.anova import AnovaRM
ST=pickle.load(open(sys.argv[1]+"/study.pkl","rb")); t=time.time()
m=L.measure(ST,L.MAIN)
la=m["lateral"]; print("lat O>W max",la["objects_words"]["xyz"],la["objects_words"]["z"],"at obj peak",la["objects_words"]["map"][np.nanargmax(la["objects"]["map"])])
ve=m["ventral"]; j=np.nanargmax(ve["words"]["map"]); print("ventral O>W at words peak",ve["objects_words"]["map"][j],"mean over mask share>3.09",(ve["objects_words"]["map"]>3.09).mean())
if sys.argv[2]=="wb":
  for f in L.FILTERS:
    v=L.whole_brain(ST,f,"objects_words"); print(f,time.time()-t,"max",np.nanmax(v)); 
    for xyz in (la["objects_words"]["xyz"],la["objects"]["xyz"]): print(L.cluster_extent(ST,v,3.09,xyz))
  v=L.whole_brain(ST,"hp100","words_consonants"); X=ST.template.grid2; q=np.nan_to_num(v)
  for th in (3.09,4): print("W>C left/right voxels >",th,((q>th)&(X[...,0]<0)).sum(),((q>th)&(X[...,0]>0)).sum()); print("max",np.nanmax(v),X[np.unravel_index(np.nanargmax(v),v.shape)])
else:
  for r in ("ventral","lateral"): print(r,collections.Counter(L.peak_labels(ST,m,r)))
  for rd in (("hp100",1,"box","mean"),("none",1,"gyri","template"),("hp100",1,"gyri","own"),("hp100",2,"gyri","template")): print(rd,collections.Counter(L.peak_labels(ST,L.measure(ST,rd),"lateral")))
  for reg,con in L.REGION_CONTRAST.items():
    M=ST.masks(reg,L.MAIN); z=ST.run_z["hp100"][:,:,ST.names.index(con)]; d=pd.DataFrame([(s,r,th,((z[s,r]>th)&M[s]).sum()) for s in range(49) for r in (0,1) for th in (1.64,2.33,3.09,4,5)],columns=["s","r","t","n"]); print(reg,AnovaRM(d,"n","s",["r","t"]).fit().anova_table.round(4)); print(d.groupby(["t","r"]).n.mean().unstack())
  # synthetic FLAME1
  g=np.random.default_rng(0); v=g.uniform(.5,2,(49,4000)); c=g.normal(0,1,(49,4000))*np.sqrt(v+1.0); mz=L.flame1(c,v)[1]; print("flame null sd",mz.std(),"P>1.64",(mz>1.64).mean(),"P>3.09",(mz>3.09).mean()); c=g.normal(.0,1,(49,4000))*np.sqrt(v); print("no between var sd",L.flame1(c,v)[1].std())
  # GLM null: AR noise
  n=163; e=g.normal(size=(6000,n+50)); 
  for i in range(1,n+50): e[:,i]+=.4*e[:,i-1]
  mask=np.zeros((20,20,15),bool); mask[:]=True; X=np.column_stack([L.design(L.read_events(L.list_files()[L.events_name("sub-01",1)]),n+2),g.normal(size=(n,6))]); H=L.highpass_matrix(n)
  for nm,Q in (("none",np.eye(n)),("hp",H)):
    b,s,df=L.film(e[:,50:]@Q.T,Q@X,mask,L.contrast_matrix(6)); z=L.t_to_z(b/np.sqrt(s),df); print("film null",nm,z.std(0).round(2),(z>1.64).mean(0).round(3),(z>3.09).mean(0).round(4))
  # realign synthetic
  F=L.list_files(); im,d,_,_=L.read_bold(F[L.bold_name("sub-01",1)]); vol=d[...,80]; k=L.brain_mask_epi(vol); c0=np.argwhere(k).mean(0); P=[[.01,-.005,.008,.2,-.1,.3],[.0]*6,[-.02,.01,0,-.3,.2,.1]]
  G=np.indices(vol.shape).reshape(3,-1); G=np.vstack([G,np.ones(G.shape[1])]); S=np.stack([L.ndimage.map_coordinates(vol,(np.linalg.inv(L._rigid(np.array(p),c0))@G)[:3],order=3,mode="nearest").reshape(vol.shape) for p in P],-1).astype(np.float32); print("moco true",P,"\nest",L.realign(S,k)[1].round(4))
print(time.time()-t)
E
$W/venv/bin/python -W ignore $W/rest.py $W wb & $W/venv/bin/python -W ignore $W/rest.py $W x > $W/rest.txt; wait; cat $W/rest.txt; date -u
```

```
lat O>W max [-33. -73. -14.] 7.748552890908969 at obj peak 6.515809277752651
ventral O>W at words peak 0.04084806708155309 mean over mask share>3.09 0.3383638928067701
none 7.721095085144043 max 10.765926291374274
{'voxels': 32635, 'ml': np.float64(261.08), 'nearest_mm': 1.4142135623730951, 'left occipital': 0.66, 'right occipital': 0.71, 'left inferior temporal': 0.23, 'right inferior temporal': 0.42}
{'voxels': 32635, 'ml': np.float64(261.08), 'nearest_mm': 1.7320508075688772, 'left occipital': 0.66, 'right occipital': 0.71, 'left inferior temporal': 0.23, 'right inferior temporal': 0.42}
hp100 12.228223085403442 max 10.683882920194337
{'voxels': 31041, 'ml': np.float64(248.328), 'nearest_mm': 1.4142135623730951, 'left occipital': 0.63, 'right occipital': 0.69, 'left inferior temporal': 0.23, 'right inferior temporal': 0.42}
{'voxels': 31041, 'ml': np.float64(248.328), 'nearest_mm': 1.7320508075688772, 'left occipital': 0.63, 'right occipital': 0.69, 'left inferior temporal': 0.23, 'right inferior temporal': 0.42}
W>C left/right voxels > 3.09 6308 5523
max 7.1128837682128205 [  -8 -100   16]
W>C left/right voxels > 4 2552 2300
max 7.1128837682128205 [  -8 -100   16]
16.643624544143677
lat O>W max [-33. -73. -14.] 7.748552890908969 at obj peak 6.515809277752651
ventral O>W at words peak 0.04084806708155309 mean over mask share>3.09 0.3383638928067701
ventral Counter({'temporal occipital fusiform': 21, 'inferior temporal, temporooccipital': 15, 'occipital fusiform': 7, 'lateral occipital, inferior': 4, 'temporal fusiform, posterior': 1, 'none': 1})
lateral Counter({'lateral occipital, inferior': 45, 'occipital fusiform': 4})
('hp100', 1, 'box', 'mean') Counter({'lateral occipital, inferior': 45, 'occipital fusiform': 4})
('none', 1, 'gyri', 'template') Counter({'lateral occipital, inferior': 46, 'occipital fusiform': 3})
('hp100', 1, 'gyri', 'own') Counter({'lateral occipital, inferior': 46, 'occipital fusiform': 3})
[... 33 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/5132010b3cc221e4418042e157296728/dataviz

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
cd  W=$TMPDIR/w; cat > $W/lr.py <<'E'
import sys,pickle,numpy as np; sys.path.insert(0,"entries/duncan-2009"); import localiser as L
ST=pickle.load(open(sys.argv[1]+"/study.pkl","rb")); v=L.whole_brain(ST,"hp100","words_consonants"); X=ST.template.grid2; at=L.sample(ST.template.atlas,ST.template.atlas_affine,X.reshape(-1,3).astype(float),0).reshape(v.shape)
B=L.BOXES["ventral"]; ax=np.abs(X[...,0]); b=(ax>=30)&(ax<=54)&(X[...,1]>=-70)&(X[...,1]<=-45)&(X[...,2]>=-30)&(X[...,2]<=-4)
for n,m in (("ventral",b),("IFG",np.isin(at,(5,6))),("MTG/STG",np.isin(at,(9,10,11,12,13))),("precentral",at==7)):
    for s,q in (("L",X[...,0]<0),("R",X[...,0]>0)): print(n,s,round(np.nanmax(np.where(m&q,v,np.nan)),2),(np.nan_to_num(v)[m&q]>3.09).sum())
for r in L.READINGS:
    f=r[0]; M=ST.masks("lateral",r); i=np.where(M.mean(0)>=.5)[0]; a=ST.group(f,"objects_words",i)[1]; o=ST.group(f,"objects",i)[1]; print(r,round(np.nanmax(a),2),round(a[np.nanargmax(o)],2))
E
$W/venv/bin/python -W ignore $W/lr.py $W; sed -n 1,80p schemas/entry.schema.json | head -90; python - <<'E'
import json; s=json.load(open("schemas/attempt.schema.json")); print(json.dumps(s)[:9000])
E
```

```
ventral L 4.66 122
ventral R 3.19 4
IFG L 5.9 527
IFG R 3.97 112
MTG/STG L 6.14 1118
MTG/STG R 6.09 1096
precentral L 3.98 69
precentral R 3.61 11
('hp100', 1, 'gyri', 'template') 7.75 6.52
('hp100', 1, 'gyri', 'mean') 7.75 6.52
('hp100', 1, 'gyri', 'own') 7.75 6.52
('hp100', 1, 'box', 'template') 7.75 6.52
('hp100', 1, 'box', 'mean') 7.75 6.52
('hp100', 1, 'box', 'own') 7.75 6.52
('hp100', 2, 'gyri', 'template') 7.48 6.63
('hp100', 2, 'gyri', 'mean') 7.55 7.0
('hp100', 2, 'gyri', 'own') 7.55 7.0
('hp100', 2, 'box', 'template') 7.48 6.63
('hp100', 2, 'box', 'mean') 7.55 7.0
('hp100', 2, 'box', 'own') 7.55 7.0
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "slot\|surface\|ink\|grid" /tmp/claude-1001/bundled-skills/2.1.354/5132010b3cc221e4418042e157296728/dataviz/references/palette.md | grep "#" | head -24
cd  W=$TMPDIR/w; cat >> entries/duncan-2009/localiser.py <<'E'


# ---------------------------------------------------------------- behaviour

def behaviour(files):
    """Every trial with item, condition, target (the same item as the trial before) and response.

    `pressed` is the response as recorded in the trial's row (reading b); `pressed_time` assigns each press,
    at onset + rt, to the last stimulus shown before it, until the next one (reading a). The last trial of a
    block counts presses for 1 s.
    """
    rows = []
    for name in sorted(f for f in files if f.endswith("_events.tsv")):
        d = read_events(files[name])
        d.insert(0, "sub", name[:6])
        d.insert(1, "run", int(name.split("run-")[1][:2]))
        if d.item.isna().all():
            continue
        d["target"] = (d.item == d.item.shift()) & (d.condition == d.condition.shift())
        d["pressed"] = d.rt.notna()
        press = (d.onset + d.rt / 1000).dropna().values
        k = np.searchsorted(d.onset.values, press, side="right") - 1
        ok = press - d.onset.values[k] <= 1.1
        d["pressed_time"] = np.isin(np.arange(len(d)), k[ok])
        rows.append(d)
    return pd.concat(rows, ignore_index=True)


def dprime(trials, treatment, constant=None):
    """d' per subject, condition and run. Rates of 0 and 1: 'a' replaced by 1/(2N) and 1 - 1/(2N), 'b' the
    log-linear correction, 'c' replaced by a constant and 1 minus it (criterion of behav-dprime-category)."""
    q = trials.groupby(["sub", "condition", "run", "target"]).pressed.agg(["sum", "size"]).unstack()
    h, nh, f, nf = (q[a][b].values.astype(float) for a, b in (("sum", True), ("size", True), ("sum", False), ("size", False)))
    if treatment == "a":
        H, F = np.clip(h / nh, 1 / (2 * nh), 1 - 1 / (2 * nh)), np.clip(f / nf, 1 / (2 * nf), 1 - 1 / (2 * nf))
    elif treatment == "b":
        H, F = (h + 0.5) / (nh + 1), (f + 0.5) / (nf + 1)
    else:
        H, F = np.clip(h / nh, constant, 1 - constant), np.clip(f / nf, constant, 1 - constant)
    return pd.Series(stats.norm.ppf(H) - stats.norm.ppf(F), index=q.index, name="d").reset_index()


def anova(table, value, subject, factors):
    from statsmodels.stats.anova import AnovaRM
    a = AnovaRM(table, value, subject, factors).fit().anova_table
    return a.rename(columns={"F Value": "F", "Num DF": "df1", "Den DF": "df2", "Pr > F": "p"})
E
printf 'antspyx\nipykernel\nmatplotlib\nnibabel\nnumpy\npandas\nrequests\nscipy\nstatsmodels\n' > entries/duncan-2009/requirements.in
cat entries/fouke-2025/requirements.in | head -3; grep -n "ipykernel\|HARNESS =" tools/entry.py | head; grep -n "def check" -A5 tools/entry.py | head -60; grep -n "error(\|errors.append\|problems.append" tools/entry.py | head -60
```

```
18:  --surface-1:      #ffffff;   /* chart surface */
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
35:  --surface-1:      #191919;
126:Dark: same four steps - all clear 3:1 on the dark surface (`#191919`), and good
150:## Surfaces (for the validator)
152:- Light chart surface: `#ffffff`
153:- Dark chart surface: `#191919`
161:## Chart chrome & ink
165:| Chart surface | `#ffffff` | `#191919` |
167:| Primary ink | `#191919` | `#efefef` |
168:| Secondary ink (axis ticks and titles, legend, subtitle) | `#666666` | `#9c9c9c` |
170:| Gridline (hairline) | `#e7e7e7` | `#303030` |
dandi
h5py
matplotlib
67:HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
182:def check(entry_dir: Path) -> Report:
183-    report = Report()
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cat > $W/build.py <<'E'
import json,sys,nbformat as nf
from nbformat.v4 import new_notebook,new_markdown_cell as M0,new_code_cell as C0
cells=[]
def md(s): cells.append(M0(s.strip("\n")))
def code(s,*tags): cells.append(C0(s.strip("\n"),metadata={"tags":list(tags)} if tags else {}))
exec(open(sys.argv[1]).read())
for i,c in enumerate(cells): c["id"]=f"c{i:03d}"
nb=new_notebook(cells=cells,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}})
nf.validate(nb); nf.write(nb,"entries/duncan-2009/reproduce_duncan_2009.ipynb")
E
cat > $W/cells.py <<'E'
md('''
# Reproducing Duncan et al. (2009) from OPENNEURO:ds000107

**Paper.** Duncan KJ, Pattamadilok C, Knierim I, Devlin JT (2009). Consistency and variability in functional
localisers. *NeuroImage* 46, 1018 to 1026.
[doi:10.1016/j.neuroimage.2009.03.014](https://doi.org/10.1016/j.neuroimage.2009.03.014). The claims file was
written from the full text served by PubMed Central (PMC2686646).

**Dataset.** [OPENNEURO:ds000107](https://openneuro.org/datasets/ds000107/versions/00001), snapshot 00001,
[doi:10.18112/openneuro.ds000107.v00001](https://doi.org/10.18112/openneuro.ds000107.v00001). The paper predates
the archive and cites no version. 00001 is the newest snapshot; the only other one has a hash for a tag
(58054c33cce88d000ca33620) and was made three minutes earlier. Every file is read from the address the
archive's API gives for this snapshot and checked against the checksum in its `id`; the ids are printed below.

**What is tested.** 49 subjects, two localiser runs and one T1 scan each; the paper reports 45 subjects.

**Method.** The paper used FSL 4.0, which cannot be installed from a Python lock file. Its steps are written out
in `localiser.py`: discard two images, realign, smooth at 6 mm, prewhitened GLM with a double gamma response and
motion covariates, 12-DOF affine to the MNI-152 template, fixed effects over runs, FLAME stage 1 over subjects.
ANTs does the registration and the tissue segmentation. No random number is drawn.

**Outside inputs.** FSL's MNI-152 template and the Harvard-Oxford atlas, from TemplateFlow's versioned bucket.

**Open details.** The claims file names readings for the high-pass filter, voxel size, mask outline and grey
matter image (M1, M2, M4). All 24 combinations are run. Where they disagree, one is adopted as an assumption,
chosen from the paper's text before any claim was scored: FSL's default 100 s filter (the analysis was run in
FSL); 1 mm voxels (the paper prints odd peak coordinates, which the 2 mm template does not have); the gyri that the
Methods name (Regions-of-interest); grey matter from a segmentation of the standard template (the masks "were
drawn in standard space"). A subject lacks activation (M6) when neither run has an active voxel, which is when the ratio is undefined.

| Claim | Status |
|---|---|
| Behaviour: behav-accuracy, behav-dprime-category, behav-dprime-no-run-effect, behav-rt-category, behav-rt-no-run-effect | tested |
| Group maps: group-words-ventral-peak, group-objects-ventral-peak, group-ventral-objects-words-equal, group-objects-lateral-peak, group-words-lateral-peak, group-lateral-objects-over-words, words-over-consonants-group-only | tested |
| Between subjects: inter-words-all-have-peak, inter-words-rostrocaudal-spread, inter-words-distance-to-group, inter-objects-all-have-peak, inter-objects-peak-anatomy, inter-objects-distance-to-group | tested |
| inter-words-peak-anatomy | blocked, not runnable |
| Between runs: intra-peak-distance, intra-peaks-same-place, intra-peaks-far-apart, fig3a-overlap-lowest-threshold, fig3a-overlap-falls-with-threshold, fig3a-overlap-highest-thresholds, froi-missing-at-highest-threshold, fig4-fewer-and-separate-voxels, fig3b-contiguous-lowest-threshold, fig3b-contiguous-highest-threshold, fig3b-similar-to-fig3a, active-voxels-threshold-effect, active-voxels-no-run-effect | tested |
''')
code('''
import collections
import time
import warnings
from concurrent.futures import ProcessPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import localiser as loc

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200, "display.max_colwidth", 90)
BLUE, INK, GREY, LINE = "#257de0", "#191919", "#666666", "#e7e7e7"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": GREY, "axes.labelcolor": GREY,
                     "xtick.color": GREY, "ytick.color": GREY, "axes.grid": True, "grid.color": LINE, "axes.axisbelow": True})

started = time.time()
files, template, results = loc.load_all()
print(f"{len(results)} subjects from {loc.DATASET}, snapshot {loc.SNAPSHOT}, in {(time.time() - started) / 60:.1f} min")
''')
md('''
## Data check

Counts, units and ranges first, then each check of the files against their description. Each problem has a
cell of its own after these.
''')
code('''
kinds = collections.Counter(f.split("_")[-1] if f.startswith("sub-") else f for f in files)
print("Files:", dict(kinds))
trials = loc.behaviour(files)
print("\\nTrials per condition (named from the stimuli) and run, mean over the", trials["sub"].nunique(), "subjects with stimulus names:")
print((trials.groupby(["condition", "run"]).size().unstack() / trials["sub"].nunique()).round(2).to_string())
print("Targets (a repeat of the item before):")
print((trials.groupby(["condition", "run"]).target.sum().unstack() / trials["sub"].nunique()).round(2).to_string())
print("Paper: 192 stimuli per category over two runs, 12.5% targets.")
one = trials[(trials["sub"] == "sub-01") & (trials.run == 1)]
b = pd.DataFrame(loc.blocks(one), columns=["condition", "start", "stop"])
b["gap before (s)"] = (b.start - b.stop.shift()).round(1)
print("\\nBlocks of sub-01 run 1 (s):")
print(b.head(9).to_string(index=False))
print("Reaction time as recorded:", trials.rt.min(), "to", trials.rt.max(), "ms; stimulus duration 0.35 s; last onset",
      trials.groupby(["sub", "run"]).onset.max().min(), "to", trials.groupby(["sub", "run"]).onset.max().max(), "s")
''', "sanity")
code('''
q = pd.DataFrame([{ "sub": r["sub"], "vols 1": r["runs"][0]["n_vols"], "vols 2": r["runs"][1]["n_vols"],
    "first image": np.mean([x["first"][0] for x in r["runs"]]), "motion max (mm)": max(np.abs(x["motion"] * [57, 57, 57, 3, 3, 3]).max() for x in r["runs"]),
    "MI own T1": r["runs"][0]["sides"][0], "MI mirrored": r["runs"][0]["sides"][1], "brain overlap": np.mean([x["dice"] for x in r["runs"]]),
    "grey share": r["gm_share"], "clock 1 (s)": loc.SHIFTS[max(r["runs"][0]["clock"], r["runs"][0]["clock_other"], key=max).argmax()],
    "clock 2 (s)": loc.SHIFTS[max(r["runs"][1]["clock"], r["runs"][1]["clock_other"], key=max).argmax()]} for r in results])
print(q.round(3).to_string(index=False))
print("\\nVolumes per run:", dict(collections.Counter(q["vols 1"]) + collections.Counter(q["vols 2"])), "; the paper says 164")
print("First image over the run mean, all runs: %.3f to %.3f" % (q["first image"].min(), q["first image"].max()))
print("Best shift of the events against the images, all runs:", dict(collections.Counter(q["clock 1 (s)"]) + collections.Counter(q["clock 2 (s)"])))
means = np.array([x["mean"].ravel() for r in results for x in r["runs"]])
c = np.corrcoef(means)
who = np.repeat(np.arange(len(results)), 2)
print("Mean images: highest correlation between subjects %.3f, lowest within a subject %.3f" % (c[who[:, None] != who].max(), c[(who[:, None] == who) & ~np.eye(len(c), dtype=bool)].min()))
ts = np.array([np.convolve(x["global"] - x["global"].mean(), [1], "same")[:155] for r in results for x in r["runs"]])
ts = ts - np.array([np.polyval(np.polyfit(np.arange(155), t, 3), np.arange(155)) for t in ts])
print("Global time courses: highest correlation between any two runs %.3f" % (np.corrcoef(ts) - 2 * np.eye(len(ts))).max())
''', "sanity")
md('''
The images are 64 x 64 x 35 voxels of 3 mm at TR 3 s, as described. Runs have 163 to 166 volumes, not 164. The
first image is no brighter than the rest, so images before the steady state were not saved; two are discarded all the same,
as the paper did. **Clock.** The events shifted by -1.5 or 0 s explain the images best in nearly every run, so
onset 0 is the first image to within half a volume. **Sides.** The EPI fits the T1 as deposited better than its mirror image in every subject but
sub-21, so the two agree on left and right. **Duplicates.** No two runs share a time course or a mean image.
''')
code('''
study = loc.Study(results, template)
v = loc.whole_brain(study, "hp100", "words_consonants")
g, atlas = template.grid2, loc.sample(template.atlas, template.atlas_affine, template.grid2.reshape(-1, 3).astype(float), 0).reshape(v.shape)
a = np.abs(g[..., 0])
box = (a >= 30) & (a <= 54) & (g[..., 1] >= -70) & (g[..., 1] <= -45) & (g[..., 2] >= -30) & (g[..., 2] <= -4)
print("Left and right, group [words > consonants], peak Z and voxels above 3.09 (2 mm):")
for name, m in (("ventral box and its mirror", box), ("inferior frontal gyrus", np.isin(atlas, (5, 6)))):
    print(f"  {name}:", *[f"{side} {np.nanmax(v[m & s]):.2f} ({(v[m & s] > 3.09).sum()})" for side, s in (("left", g[..., 0] < 0), ("right", g[..., 0] > 0))])
print("\\nMask sizes (voxels) and share of mask voxels the EPI of a run does not cover, by reading:")
for reading in loc.READINGS[:12]:
    ms = {n: study.masks(n, reading) for n in loc.BOXES}
    print("  ", reading[1:], {n: (round(m.sum(1).mean()), round(float(np.mean([np.isnan(study.maps["hp100"][s, r, 0, 0, m[s]]).mean() for s in range(len(m)) for r in (0, 1)])), 3)) for n, m in ms.items()})

# How the first level behaves on noise: simulated autoregressive noise (coefficient 0.4) from a fixed linear congruence
n = 163
u = (np.arange(1, 4000 * (n + 50) + 1, dtype=np.float64) * 0.6180339887498949 + (np.arange(4000 * (n + 50), dtype=np.float64) ** 2) * 0.4142135623730951) % 1
e = stats.norm.ppf(np.clip(u, 1e-9, 1 - 1e-9)).reshape(4000, -1)
for i in range(1, e.shape[1]):
    e[:, i] += 0.4 * e[:, i - 1]
X = loc.design(loc.read_events(files[loc.events_name("sub-01", 1)]), n + 2)
C = np.array(list(loc.CONTRASTS.values()), float)
for name, H in (("no filter", np.eye(n)), ("100 s filter", loc.highpass_matrix(n))):
    b_, v_, dof = loc.film(e[:, 50:] @ H.T, H @ X, np.ones((20, 20, 10), bool), C)
    z = loc.t_to_z(b_ / np.sqrt(v_), dof)
    print(f"Noise, {name}: SD of Z over contrasts {z.std(0).min():.2f} to {z.std(0).max():.2f} (1 is exact); share above 1.64 {np.mean(z > 1.64):.3f} (0.05)")
''', "sanity")
md('''
Words over consonants is stronger on the left in the ventral region and in the inferior frontal gyrus, as expected in right-handed readers, so
the images' left is the subjects' left. The noise check gives how far first level Z values here run above their nominal scale; FSL's own
values share part of this, but the two were not compared.

### Problems in the data
''')
code('''
import localiser as loc
files = loc.list_files()
d = loc.read_events(files["sub-01/func/sub-01_task-onebacktask_run-01_events.tsv"])
print(d.groupby(["code", "trial_type"]).item.apply(lambda s: ", ".join(s.unique()[:8])).to_string())
print("\\nOver all subjects, share of items by kind (scram_*, letter strings without a vowel, words):")
t = loc.behaviour(files)
kind = np.where(t.item.str.startswith("scram"), "scram_*", np.where(t.item.str.contains("[aeiouy]"), "word or name", "no vowel"))
print(pd.crosstab(t.trial_type, kind).to_string())
hits = t[t.target & t["sub"].isin(t[t.pressed]["sub"].unique())].groupby("trial_type").pressed.mean()
print("\\nHit rate by trial_type:", hits.round(3).to_dict(), "(paper: scrambled objects 0.602, the others 0.842 to 0.866)")
''', "finding-condition-labels")
md('''
Three of the four `trial_type` labels are on the wrong condition. Trials labelled "Objects" (code 2) show consonant
strings, "Scrambled objects" (3) show object names, and "Consonant strings" (4) show `scram_1`, `scram_2` and so on. The hit rate agrees: the
hard condition, scrambled objects in the paper, is code 4. The conditions are named from the stimuli everywhere below.
''')
code('''
import localiser as loc
files = loc.list_files()
model = loc.template_events(files)
for sub in ("sub-42", "sub-49", "sub-44"):              # sub-44 for comparison
    ev = {r: loc.repair_events(loc.read_events(files[loc.events_name(sub, r)]), model[r])[0] for r in (1, 2)}
    for r in (1, 2):
        im, d, _, _ = loc.read_bold(files[loc.bold_name(sub, r)])
        n_vols, d = d.shape[3], d[..., 2:]
        mask = loc.brain_mask_epi(d.mean(-1))
        d, motion = loc.realign(d, mask)
        Y = loc.smooth(d, mask)[mask].astype(float)
        own, other = (loc.clock_profile(Y, ev[q], n_vols, motion, loc.SHIFTS) for q in (r, 3 - r))
        print(f"{sub} images of run {r}: variance explained by events of run {r} {own.max():.2f} (best shift {loc.SHIFTS[own.argmax()]:+.1f} s), "
              f"by events of run {3 - r} {other.max():.2f} ({loc.SHIFTS[other.argmax()]:+.1f} s)")
''', "finding-swapped-runs")
code('''
s = pd.DataFrame([{"sub": r["sub"], "run": i + 1, "own": x["clock"].max(), "other": x["clock_other"].max(), "swapped": x["swapped"]} for r in results for i, x in enumerate(r["runs"])])
print("Runs better explained by the other run's events:", s[s.swapped].round(2).to_string(index=False))
rest = s[~s.swapped]
print(f"\\nOther {len(rest)} runs: own minus other, smallest {(rest.own - rest.other).min():.3f}, median {(rest.own - rest.other).median():.3f}")
''', "sanity")
md('''
In sub-42 and sub-49 the events files of the two runs are exchanged with respect to the images. In the other 47 subjects both
runs fit their own events best. The analysis gives each run the events that fit it.
''')
code('''
import localiser as loc
files = loc.list_files()
a, b = (files[f"{s}/anat/{s}_T1w.nii.gz"] for s in ("sub-16", "sub-21"))
print("sub-16:", a["id"], "\\nsub-21:", b["id"], "\\nsame file:", a["id"] == b["id"])
fit = {r["sub"]: r["runs"][0]["sides"] for r in results}
print("Mutual information of the EPI with the T1, and with its mirror image:")
for s in ("sub-16", "sub-21"):
    print(f"  {s}: {fit[s][0]:.3f}, {fit[s][1]:.3f}")
ratio = {s: x / y for s, (x, y) in fit.items() if s != "sub-21"}
print(f"  ratio of the two: sub-21 {fit['sub-21'][0] / fit['sub-21'][1]:.2f}; the other subjects {min(ratio.values()):.2f} to {max(ratio.values()):.2f}")
''', "finding-shared-t1")
md('''
sub-16 and sub-21 have the same T1 file. It fits sub-16's functional images and not sub-21's, so sub-21's own scan is
missing. sub-21's runs are registered straight to the template here, which on other subjects differs from
the route through the T1 by a few mm, and that subject takes the average grey matter map in the own-scan reading.
''')
code('''
import localiser as loc
files = loc.list_files()
for r in (1, 2):
    d = loc.read_events(files[loc.events_name("sub-43", r)])
    print(f"sub-43 run {r}: {len(d)} rows (384 expected), {d.onset.min()} to {d.onset.max()} s, columns with content:", [c for c in d if d[c].notna().any() and c not in ("code", "condition")])
    print("   intervals between successive onsets under 0.9 s:", int((d.onset.sort_values().diff() < 0.9).sum()))
print({r["sub"]: [x["events"] for x in r["runs"]] for r in results if any(x["events"] != "as deposited" for x in r["runs"])})
d = loc.read_events(files[loc.events_name("sub-41", 2)])
print("\\nsub-41 run 2:", len(d), "rows; last:", d.iloc[-1][["onset", "trial_type", "item"]].to_dict())
''', "finding-broken-events")
md('''
sub-43's events files hold two overlapping passes of the stimulus list, without stimuli or responses. The pass that starts at 0 is used. sub-41's second file is cut off at
trial 339, in the middle of a line; its remaining blocks are filled in from the list, which is the same for every subject.
''')
code('''
import localiser as loc
files = loc.list_files()
for name in (loc.bold_name("sub-13", 1), loc.bold_name("sub-18", 2), loc.bold_name("sub-14", 1)):
    im, d, bad, ok = loc.read_bold(files[name])
    raw = np.asarray(im.dataobj)
    print(name, files[name]["id"], "\\n   gzip CRC matches:", ok, "; values", raw.min(), "to", raw.max(), "; impossible values at (x, y, z, volume):", bad[:4].tolist(), len(bad), "in all")
''', "finding-corrupt-files")
md('''
Two BOLD files fail their own gzip check although they match the archive's checksums, so they were damaged before they were
deposited here. In sub-13 run 1 a few voxels hold impossible values, which are replaced from the neighbouring volumes. In sub-18 run 2 no value stands out, so the
damage cannot be located. The third file is an intact one for comparison.
''')
code('''
import localiser as loc
files = loc.list_files()
t = loc.behaviour(files)
first = t.groupby(["sub", "run"]).item.apply(lambda s: " ".join(s.iloc[:4])).unstack()
print("First four items by run, number of subjects:")
for r in (1, 2):
    print(f"  run {r}:", dict(collections.Counter(first[r])))
order = t[t.groupby(["sub", "run"]).item.transform("size") == 384].groupby(["sub", "run"]).item.apply(tuple)
print("Distinct item sequences over complete files:", {r: order.xs(r, level="run").nunique() for r in (1, 2)})
''', "finding-run-order")
md('''
Every subject's run 1 events are the same list in the same order, and run 2 the other. The paper says that half of the subjects saw the first list in
run 2 (Methods, Experimental paradigm). Either the lists were not counterbalanced or the files are numbered by list and not by time. No file gives acquisition times.
The two claims about change between runs therefore assume that run 1 came first.
''')
code('''
import localiser as loc
files = loc.list_files()
t = loc.behaviour(files)
n = t.groupby(["sub", "run"]).pressed.sum().unstack()
print("Runs without any response:", [f"{s} run {r}" for s in n.index for r in (1, 2) if n.loc[s, r] == 0], "; sub-43 has no response columns")
print("Subjects with responses in both runs:", int((n > 0).all(axis=1).sum()), "of 49 (paper: 39 of 45)")
print("participants.tsv in the snapshot:", "participants.tsv" in files)
''', "finding-responses")
''' '''
md('''
## Behaviour

The 45 subjects with responses in both runs. sub-41's second run lacks its last 45 trials.
''')
E
cat >> $W/cells.py <<'E'
def quote(cid):
    import yaml
    c=[c for c in yaml.safe_load(open("claims/duncan-2009.yaml"))["claims"] if c["id"]==cid][0]
    return f"### {cid}\n\n> {c['statement']}\n\n{c['source']}."
R=json.load(open(sys.argv[2])) if len(sys.argv)>2 else {}
def claim(cid,src,*pre):
    md(quote(cid)+("\n\n"+pre[0] if pre else "")); code(src,"claim:"+cid)
    if cid in R: md("**Result: "+R[cid][0]+"** "+R[cid][1])
claim("behav-accuracy",'''
pressed = trials.groupby(["sub", "run"]).pressed.sum().unstack()
full = pressed.index[(pressed > 0).all(axis=1)]
act = trials[trials["sub"].isin(full)].copy()
print(len(full), "subjects")
for reading, col in (("(a) presses until the next stimulus", "pressed_time"), ("(b) presses as recorded in the trial's row", "pressed")):
    rate = act.groupby(["sub", "condition", "target"])[col].mean().unstack()
    by = rate.groupby("condition").mean()
    print(f"\\n{reading}: hit rate {by[True].mean():.3f} (paper 0.791), false alarm rate {by[False].mean():.4f} (paper 0.011)")
    print(by.rename(columns={True: "hits", False: "false alarms"}).round(3).to_string())
per = rate.groupby("sub").mean()
print("\\nOver subjects: hit rate SD %.3f, range %.2f to %.2f; false alarm rate SD %.4f, range %.4f to %.4f" % (per[True].std(), per[True].min(), per[True].max(), per[False].std(), per[False].min(), per[False].max()))
print("Trials whose response the two readings assign differently:", int((act.pressed != act.pressed_time).sum()))
''')
claim("behav-dprime-category",'''
grid = np.geomspace(1e-5, 0.03, 200)
means = [loc.dprime(act, "c", c).groupby(["condition", "run"]).d.mean().mean() for c in grid]
constant = grid[np.argmin(np.abs(np.array(means) - 3.66))]
dp = {}
for k, c in (("a", None), ("b", None), ("c", constant)):
    d = dp[k] = loc.dprime(act, k, c)
    w = d.groupby(["sub", "condition"]).d.mean().unstack()
    t = stats.ttest_rel(w.words, w.objects)
    print(f"\\n({k})" + (f" constant {c:.4f}" if c else ""), "mean d' by condition and run:")
    print(d.groupby(["condition", "run"]).d.mean().unstack().round(2).to_string())
    a = loc.anova(d, "d", "sub", ["condition", "run"])
    print("Category: F(%d,%d) = %.1f, p = %.2g" % tuple(a.loc["condition", ["df1", "df2", "F", "p"]]), "; lowest:", w.mean().idxmin(),
          "; words against objects: difference %.3f, t(%d) = %.2f, p = %.3f" % (w.words.mean() - w.objects.mean(), t.df, t.statistic, t.pvalue))
''')
claim("behav-dprime-no-run-effect",'''
def swap(d, subs=("sub-42", "sub-49")):
    d = d.copy()
    d.loc[d["sub"].isin(subs), "run"] = 3 - d.run
    return d
for k in "abc":
    for name, d in (("runs as the events files number them", dp[k]), ("sub-42 and sub-49 numbered as their images", swap(dp[k]))):
        a, r = loc.anova(d, "d", "sub", ["condition", "run"]), d.groupby("run").d.mean()
        print(f"({k}) {name}: run 2 minus run 1 {r[2] - r[1]:+.3f}; Run F(%d,%d) = %.3f, p = %.3f; interaction F(%d,%d) = %.3f, p = %.3f"
              % (*a.loc["run", ["df1", "df2", "F", "p"]], *a.loc["condition:run", ["df1", "df2", "F", "p"]]))
''')
claim("behav-rt-category",'''
rt = act[act.target & act.pressed].groupby(["sub", "condition", "run"]).rt.median()
cells_ = rt.unstack(["condition", "run"])
rt_full = cells_.dropna().stack(["condition", "run"], future_stack=True).rename("rt").reset_index()
print("Subjects with a hit in every cell:", rt_full["sub"].nunique(), "of", len(cells_), "; dropped:", list(cells_.index[cells_.isna().any(axis=1)]))
print("Mean of median reaction times (ms):")
print(rt_full.groupby(["condition", "run"]).rt.mean().unstack().round(0).to_string())
a_rt = loc.anova(rt_full, "rt", "sub", ["condition", "run"])
print("Category: F(%d,%d) = %.2f, p = %.2g" % tuple(a_rt.loc["condition", ["df1", "df2", "F", "p"]]))
''')
claim("behav-rt-no-run-effect",'''
for name, d in (("runs as numbered", rt_full), ("sub-42 and sub-49 numbered as their images", swap(rt_full))):
    a, r = loc.anova(d, "rt", "sub", ["condition", "run"]), d.groupby("run").rt.mean()
    print(f"{name}: run 2 minus run 1 {r[2] - r[1]:+.1f} ms; Run F(%d,%d) = %.2f, p = %.3f; interaction F(%d,%d) = %.2f, p = %.3f"
          % (*a.loc["run", ["df1", "df2", "F", "p"]], *a.loc["condition:run", ["df1", "df2", "F", "p"]]))
''')
md('''
## Imaging: every reading

`loc.measure` computes everything the imaging criteria use under one reading, and `loc.judge` applies the criteria. This cell runs the 24 readings
of filter, voxel size, outline and grey matter; the eight of the contiguous region (M7) under the adopted reading;
an ordinary least squares group test in place of FLAME; and the 45 subjects with responses in both runs, as a check on the number of subjects (the paper does
not say which 45 it had). `summary(claim)` then prints a claim's outcomes.
''')
code('''
responded = np.isin(study.subjects, full)


def job(a):
    reading, kw = a
    m = loc.measure(study, reading, **kw)
    return {q: loc.judge(m, q) for q in "ab"}


jobs = [(r, {}) for r in loc.READINGS] + [(loc.MAIN, {"m7": q}) for q in loc.M7_READINGS] + [(loc.MAIN, {"keep": responded}), (loc.MAIN, {"ols": True})]
import multiprocessing
with ProcessPoolExecutor(4, mp_context=multiprocessing.get_context("fork")) as pool:
    judged = list(pool.map(job, jobs))
main = loc.measure(study, loc.MAIN)
verdict = loc.judge(main)
nums = lambda x: np.array2string(np.array(x, float), precision=3, suppress_small=True, separator=", ")


def summary(claim, m7=False, m6=False):
    """Outcome under the adopted reading, then how the outcomes spread over the others."""
    print("ADOPTED:", verdict[claim][0], nums(verdict[claim][1]))
    groups = collections.defaultdict(list)
    for r, j in zip(loc.READINGS, judged):
        for q in ("ab" if m6 else "a"):
            groups[j[q][claim][0]].append(("/".join(map(str, r)) + (f"/M6{q}" if m6 else ""), j[q][claim][1]))
    for o, rows in groups.items():
        values = np.array([np.ravel(np.array(v, float)) for _, v in rows])
        print(f"  {o}: {len(rows)} readings, values from {nums(values.min(0))} to {nums(values.max(0))}" + (f"\\n     {[n for n, _ in rows]}" if len(groups) > 1 and len(rows) <= 12 else ""))
    if m7:
        for q, j in zip(loc.M7_READINGS, judged[24:32]):
            print("  M7", q, *[f"M6{x} {j[x][claim][0]} {nums(j[x][claim][1])}" for x in "ab"])
    print("  45 subjects with responses:", judged[32]["a"][claim][0], nums(judged[32]["a"][claim][1]))
    if claim.startswith("group"):
        print("  ordinary least squares:", judged[33]["a"][claim][0], nums(judged[33]["a"][claim][1]))
''')
md("## Group maps")
for cid,reg,con in (("group-words-ventral-peak","ventral","words"),("group-objects-ventral-peak","ventral","objects")):
    claim(cid,f'''
print("Peak x, y, z (mm) and Z")
summary("{cid}")
''')
claim("group-ventral-objects-words-equal",'''
summary("group-ventral-objects-words-equal")
q = main["ventral"]
idx = q["group_voxels"]
for name in ("objects", "words"):
    j = int(np.nanargmax(q[name]["map"]))
    print(f"at the {name} peak {loc.ROI_XYZ[idx[j]].astype(int)}: effect of objects {q['objects_fix']['mean'][j]:.1f}, of words {q['words']['mean'][j]:.1f} (image mean 10000), [objects > words] Z = {q['objects_words']['map'][j]:.2f}")
k = [study.names.index(c) for c in ("objects_fix", "words")]
per = np.nanmean(study.fe["hp100"][0][:, k][:, :, idx], 2)
t = stats.ttest_1samp(per[:, 0] - per[:, 1], 0)
print(f"mean over the mask: objects {per[:, 0].mean():.1f}, words {per[:, 1].mean():.1f}, difference Z = {loc.t_to_z(t.statistic, len(per) - 1):.2f}")
print(f"[objects > words] in the mask: highest Z {q['objects_words']['z']:.2f} at {q['objects_words']['xyz'].astype(int)}, above 3.09 in {(q['objects_words']['map'] > 3.09).mean():.0%} of voxels")
''')
claim("group-objects-lateral-peak",'''
print("Peak x, y, z (mm) and Z")
summary("group-objects-lateral-peak")
''')
claim("group-words-lateral-peak",'''
print("Peak x, y, z (mm) and Z")
summary("group-words-lateral-peak")
print(f"Side by side in the lateral mask: words Z = {main['lateral']['words']['z']:.2f}, objects over scrambled Z = {main['lateral']['objects']['z']:.2f} (paper 6.9 and 7.5)")
''')
claim("group-lateral-objects-over-words",'''
rows = []
for reading, keep in [(r, None) for r in loc.READINGS] + [(loc.MAIN, responded)]:
    m = study.masks("lateral", reading)
    idx = np.where(m.mean(0) >= 0.5)[0]
    ow, ob = (study.group(reading[0], c, idx, keep)[1] for c in ("objects_words", "objects"))
    rows.append((reading if keep is None else "45 subjects", np.nanmax(ow), ow[np.nanargmax(ob)]))
print("adopted reading: (a) highest voxel Z = %.2f, (b) at the objects peak Z = %.3f; within tolerance is 5.31 to 6.49" % rows[0][1:])
print("24 readings: (a) %.2f to %.2f, (b) %.2f to %.2f" % (*[f(r[1] for r in rows[:-1]) for f in (min, max)], *[f(r[2] for r in rows[:-1]) for f in (min, max)]))
print("45 subjects with responses: (a) %.2f, (b) %.2f" % rows[-1][1:])
for f in loc.FILTERS:
    vol = loc.whole_brain(study, f, "objects_words")
    for name in ("objects_words", "objects"):
        print(f"filter {f}, cluster above Z 3.09 nearest the {'(a)' if name == 'objects_words' else '(b)'} voxel:", {k: round(float(x), 2) for k, x in loc.cluster_extent(study, vol, 3.09, main["lateral"][name]["xyz"]).items()})
''')
claim("words-over-consonants-group-only",'''
res = verdict["words-over-consonants-group-only"][1]
print("group peak in the ventral mask: Z = %.2f at %s" % (main["ventral"]["words_consonants"]["z"], main["ventral"]["words_consonants"]["xyz"].astype(int)))
print(pd.DataFrame(res, columns=["threshold", "group active", "subjects without, words>consonants", "subjects without, words>fixation", "reading (a) holds", "R words>consonants", "reading (b) holds", "outcome"]).to_string(index=False))
print("R for words > fixation:", np.nanmean(main["ventral"]["R"], 0).round(2))
print("Outcomes over the 24 readings, by threshold:", {t: dict(collections.Counter(j["a"]["words-over-consonants-group-only"][1][i][-1] for j in judged[:24])) for i, t in enumerate(loc.THRESHOLDS)})
''')
md("## Between subjects")
claim("inter-words-all-have-peak",'''
print("Lowest peak Z over subjects")
summary("inter-words-all-have-peak")
z = main["ventral"]["peak_z"]
print("mean %.1f, SD %.1f, highest %.1f (paper 8.8, 2.5, 12.7)" % (z.mean(), z.std(ddof=1), z.max()))
o = np.argsort(z)[:5]
print("five lowest:", [(study.subjects[i], round(float(z[i]), 2)) for i in o], "; share at 3.15 or more:", round(float((z >= 3.15).mean()), 3))
''')
claim("inter-words-rostrocaudal-spread",'''
print("SD of peak x, y, z (mm)")
summary("inter-words-rostrocaudal-spread")
p = main["ventral"]["peak_xyz"]
print("mean", p.mean(0).round(0), "range", p.min(0), p.max(0), "(paper: mean -42 -62 -16, range -52 -70 -25 to -30 -46 -5)")
''')
claim("inter-words-peak-anatomy",'''
print("Gyral labels of the peaks, from the Harvard-Oxford atlas fitted to each subject's scan (it has no sulci):")
print(dict(collections.Counter(loc.peak_labels(study, main, "ventral"))))
''',"Blocked. The criterion asks for labels by eye or by FreeSurfer. A notebook that computes every result cannot label by eye. FreeSurfer is not a Python package and needs hours per scan. The volume version of its Destrieux atlas is served only behind a page that turns programs away. What can be shown is each peak's gyrus, which does not separate the sulcus from the crests beside it.")
claim("inter-words-distance-to-group",'''
print("Mean distance (mm) to the group peak, (a) as computed and (b) as printed")
summary("inter-words-distance-to-group")
print("SD: %.1f and %.1f (paper 5.2); range %.1f to %.1f (paper 5.7 to 23.9)" % (main["ventral"]["to_group"].std(ddof=1), main["ventral"]["to_printed"].std(ddof=1), main["ventral"]["to_group"].min(), main["ventral"]["to_group"].max()))
for o in ("gyri", "box"):
    print(f"outline {o}: outcomes", dict(collections.Counter(j["a"]["inter-words-distance-to-group"][0] for r, j in zip(loc.READINGS, judged) if r[2] == o)))
''')
claim("inter-objects-all-have-peak",'''
print("Lowest peak Z over subjects")
summary("inter-objects-all-have-peak")
z = main["lateral"]["peak_z"]
print("mean %.1f, SD %.1f, highest %.1f (paper 7.1, 2.4, 13.9)" % (z.mean(), z.std(ddof=1), z.max()))
print("five lowest:", [(study.subjects[i], round(float(z[i]), 2)) for i in np.argsort(z)[:5]])
''')
claim("inter-objects-peak-anatomy",'''
lat, fus = ("lateral occipital, inferior",), ("temporal occipital fusiform", "occipital fusiform", "temporal fusiform, posterior")
seen = collections.Counter()
for r in loc.READINGS:
    m = main if r == loc.MAIN else {"lateral": {"peak_index": loc.peaks(study.fe_z[r[0]][:, study.names.index("objects")], study.masks("lateral", r))[0]}}
    lab = loc.peak_labels(study, m, "lateral")
    pair = (sum(x in lat for x in lab), sum(x in fus for x in lab))
    seen[pair] += 1
    if r == loc.MAIN:
        print("adopted reading:", dict(collections.Counter(lab)), "; scaled to 45: lateral occipital %.1f, fusiform %.1f (paper 26 and 19)" % tuple(x * 45 / len(lab) for x in pair))
print("(lateral occipital, fusiform) counts over the 24 readings:", dict(seen))
x, z = main["lateral"]["peak_xyz"][:, 0], main["lateral"]["peak_xyz"][:, 2]
print("peaks at z of -10 or lower:", int((z <= -10).sum()), "of", len(z))
''',"The labels are those of the Harvard-Oxford atlas fitted to each subject's own scan (reading b with another atlas; see inter-words-peak-anatomy for why not FreeSurfer).")
claim("inter-objects-distance-to-group",'''
print("Mean distance (mm) to the group peak, (a) as computed and (b) as printed")
summary("inter-objects-distance-to-group")
print("SD: %.1f and %.1f (paper 3.5); words under the same readings: %.1f and %.1f" % (main["lateral"]["to_group"].std(ddof=1), main["lateral"]["to_printed"].std(ddof=1), main["ventral"]["to_group"].mean(), main["ventral"]["to_printed"].mean()))
''')
code('''
fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
for ax, (name, con) in zip(axes, loc.REGION_CONTRAST.items()):
    p, (x_, y_, z_) = main[name]["peak_xyz"], loc.BOXES[name]
    ax.add_patch(plt.Rectangle((y_[0], z_[0]), y_[1] - y_[0], z_[1] - z_[0], fill=False, ec=GREY, lw=1))
    ax.scatter(p[:, 1], p[:, 2], s=36, color=BLUE, ec="white", lw=1, label="one subject")
    ax.scatter(*main[name][con]["xyz"][1:], marker="X", s=110, color=INK, ec="white", label="group, here")
    ax.scatter(*loc.PRINTED_PEAK[name][1:], marker="P", s=110, color=GREY, ec="white", label="group, paper")
    ax.set(title=f"{'Words' if name == 'ventral' else 'Objects'}, {name} mask", xlabel="y (mm)", ylabel="z (mm)")
    print(name, "peaks: y", p[:, 1].min(), "to", p[:, 1].max(), ", z", p[:, 2].min(), "to", p[:, 2].max(), "; all inside the axes")
axes[0].legend(frameon=False, loc="upper left", bbox_to_anchor=(0, -0.18), ncol=3)
plt.tight_layout()
plt.show()
''')
md("## Between runs")
claim("intra-peak-distance",'''
print("Mean distance between the peaks of the two runs (mm), words and objects")
summary("intra-peak-distance")
for n in ("ventral", "lateral"):
    d = main[n]["run_distance"]
    print(n, "SEM %.2f, median %.1f, range %.1f to %.1f" % (d.std(ddof=1) / np.sqrt(len(d)), np.median(d), d.min(), d.max()))
''')
claim("intra-peaks-same-place",'''
print("Subjects per 45 with run peaks within one voxel: (a) words, objects by distance; (b) words, objects by axis")
summary("intra-peaks-same-place")
''')
claim("intra-peaks-far-apart",'''
print("Subjects per 45 with run peaks more than 12 mm apart, words and objects")
summary("intra-peaks-far-apart")
''')
claim("fig3a-overlap-lowest-threshold",'''
print("Mean consistency ratio at Z > 1.64, words and objects")
summary("fig3a-overlap-lowest-threshold", m6=True)
sem = lambda r: np.nanstd(r, 0, ddof=1) / np.sqrt(np.isfinite(r).sum(0))
table = pd.DataFrame({(n, k): f(main[n]["R"]) for n in ("ventral", "lateral") for k, f in (("mean", lambda r: np.nanmean(r, 0)), ("SEM", sem), ("n", lambda r: np.isfinite(r).sum(0)))}, index=loc.THRESHOLDS)
table["ventral minus lateral"] = table[("ventral", "mean")] - table[("lateral", "mean")]
print(table.round(3).to_string())
''')
claim("fig3a-overlap-falls-with-threshold",'''
print("Mean consistency ratio at the five thresholds, words then objects")
summary("fig3a-overlap-falls-with-threshold", m6=True)
print("reading (b) of M6 under the adopted reading:", judged[0]["b"]["fig3a-overlap-falls-with-threshold"])
print("subjects included at each threshold: (a)", [np.isfinite(main[n]["R"]).sum(0).tolist() for n in ("ventral", "lateral")], "(b)", [np.isfinite(main[n]["R_both"]).sum(0).tolist() for n in ("ventral", "lateral")])
''')
claim("fig3a-overlap-highest-thresholds",'''
print("Mean consistency ratio at Z > 4 and Z > 5: (a) mean of regions, (b) words, (c) objects")
summary("fig3a-overlap-highest-thresholds", m6=True)
print("M6 reading (b), adopted otherwise:", judged[0]["b"]["fig3a-overlap-highest-thresholds"])
''')
claim("froi-missing-at-highest-threshold",'''
print("Subjects per 45 without an active voxel at Z > 5: (a) in neither run, words and objects; (b) in at least one run, words and objects")
summary("froi-missing-at-highest-threshold")
print("Subjects without an active voxel at Z > 1.64 in either run:", [int((main[n]["V"][:, :, 0].sum(1) == 0).sum()) for n in ("ventral", "lateral")])
fe5 = [int((main[n]["peak_z"] <= 5).sum()) for n in ("ventral", "lateral")]
print("For comparison, subjects without one in the two runs combined:", fe5)
''')
claim("fig4-fewer-and-separate-voxels",'''
for tag, what in (("a", "share of the smaller run's voxels common to both, at Z > 1.64 and Z > 5; words, then objects"), ("b", "distance between the centers of the two runs' active voxels (mm), the same")):
    print(f"({tag}) {what}")
    summary("fig4-fewer-and-separate-voxels:" + tag)
for n in ("ventral", "lateral"):
    V_ = main[n]["V"].mean((0, 1))
    both = main[n]["both"][:, 0] & main[n]["both"][:, 4]
    print(n, "active voxels per run:", V_.round(0), "share of the lowest threshold's:", (V_ / V_[0]).round(2), "; subjects compared in the second part:", int(both.sum()))
''')
claim("fig3b-contiguous-lowest-threshold",'''
print("Mean consistency ratio of the contiguous region at Z > 1.64, words and objects")
summary("fig3b-contiguous-lowest-threshold", m7=True, m6=True)
print(pd.DataFrame({(n, k): f(main[n]["C"]) for n in ("ventral", "lateral") for k, f in (("mean", lambda r: np.nanmean(r, 0)), ("SEM", sem))}, index=loc.THRESHOLDS).round(3).to_string())
''')
claim("fig3b-contiguous-highest-threshold",'''
print("Mean consistency ratio of the contiguous region at Z > 5, words and objects")
summary("fig3b-contiguous-highest-threshold", m7=True, m6=True)
''')
claim("fig3b-similar-to-fig3a",'''
print("Difference between the two methods: words at Z > 1.64 and Z > 5, objects at Z > 1.64 and Z > 5 (limit 0.165)")
summary("fig3b-similar-to-fig3a", m7=True, m6=True)
fig, axes = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True)
printed = {"ventral": ({1.64: .64}, {1.64: .50, 5: .27}), "lateral": ({1.64: .60}, {1.64: .45, 5: .21})}
for ax, n in zip(axes, ("ventral", "lateral")):
    for key, colour, label, i in (("R", BLUE, "all active voxels", 0), ("C", INK, "contiguous with the peak, 9 mm", 1)):
        mean = np.nanmean(main[n][key], 0)
        ax.errorbar(loc.THRESHOLDS, mean, sem(main[n][key]), color=colour, lw=2, marker="o", ms=7, label=label + ", here")
        ax.scatter(list(printed[n][i]), list(printed[n][i].values()), marker="D", s=60, facecolor="white", edgecolor=colour, lw=2, zorder=5, label=label + ", paper")
        print(n, label, mean.round(3))
    ax.set(title=f"{'Words' if n == 'ventral' else 'Objects'}, {n} mask", xlabel="threshold (Z)", ylim=(0, 1))
axes[0].set_ylabel("consistency ratio (mean, SEM)")
axes[0].legend(frameon=False, loc="upper left", bbox_to_anchor=(0, -0.2), ncol=2)
plt.tight_layout()
plt.show()
''')
claim("active-voxels-threshold-effect",'''
def voxel_anova(reading, name, swap_subs=()):
    z, m = study.run_z[reading[0]][:, :, study.names.index(loc.REGION_CONTRAST[name])], study.masks(name, reading)
    d = pd.DataFrame([(s, r + 1, t, int(((z[i, r] > t) & m[i]).sum())) for i, s in enumerate(study.subjects) for r in (0, 1) for t in (1.64, 2.33, 3.09, 4.0, 5.0)], columns=["sub", "run", "threshold", "n"])
    if swap_subs:
        d.loc[d["sub"].isin(swap_subs), "run"] = 3 - d.run
    return d, loc.anova(d, "n", "sub", ["run", "threshold"])


va = {(r, n): voxel_anova(r, n) for r in loc.READINGS for n in ("ventral", "lateral")}
for n in ("ventral", "lateral"):
    d, a = va[loc.MAIN, n]
    print(f"{loc.REGION_CONTRAST[n]}: Threshold F(%d,%d) = %.1f, p = %.2g" % tuple(a.loc["threshold", ["df1", "df2", "F", "p"]]), "; largest p over the 24 readings %.2g" % max(va[r, n][1].loc["threshold", "p"] for r in loc.READINGS))
''')
claim("active-voxels-no-run-effect",'''
for n in ("ventral", "lateral"):
    d, a = va[loc.MAIN, n]
    m = d.groupby(["threshold", "run"]).n.mean().unstack()
    print(f"\\n{loc.REGION_CONTRAST[n]}: Run F(%d,%d) = %.2f, p = %.3f; Run x Threshold F(%d,%d) = %.2f, p = %.3f" % (*a.loc["run", ["df1", "df2", "F", "p"]], *a.loc["run:threshold", ["df1", "df2", "F", "p"]]))
    print(m.assign(difference=m[2] - m[1]).round(0).astype(int).to_string())
    print("smallest p over the 24 readings: Run %.3f, interaction %.3f" % tuple(min(va[r, n][1].loc[e, "p"] for r in loc.READINGS) for e in ("run", "run:threshold")))
    a = voxel_anova(loc.MAIN, n, ("sub-42", "sub-49"))[1]
    print("sub-42 and sub-49 numbered as their events files: Run p = %.3f, interaction p = %.3f" % (a.loc["run", "p"], a.loc["run:threshold", "p"]))
''')
if "SUMMARY" in R: md(R["SUMMARY"])
code('''
print(f"Whole notebook: {(time.time() - started) / 60:.1f} min")
print("Files read (snapshot, id):")
for f in sorted(files):
    if f.startswith("sub-"):
        print(" ", f.split("/")[-1], files[f]["id"])
''')
E
$W/venv/bin/python -c "import yaml,nbformat" 2>/dev/null || VIRTUAL_ENV=$W/venv uv pip install -q nbformat ipykernel nbconvert
$W/venv/bin/python $W/build.py $W/cells.py && cat > $W/dev.py <<'E'
import json,sys,pickle,glob,io,contextlib,time,os; sys.path.insert(0,"entries/duncan-2009"); W=sys.argv[1]
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; import localiser as loc
def fake(): return loc.list_files(),loc.Template(),[pickle.load(open(f,"rb")) for f in sorted(glob.glob(W+"/all/*.pkl"))]
loc.load_all=fake; nb=json.load(open("entries/duncan-2009/reproduce_duncan_2009.ipynb")); k=[0]
def show(): plt.savefig(f"{W}/fig{k[0]}.png",dpi=70); k[0]+=1; plt.close("all")
plt.show=show; g=globals()
for c in nb["cells"]:
    if c["cell_type"]!="code": continue
    print("\n=====",c["metadata"].get("tags"),c["id"]); t=time.time(); exec(compile("".join(c["source"]),c["id"],"exec"),g); print(f"[{time.time()-t:.1f}s]",flush=True)
E
$W/venv/bin/python -W ignore $W/dev.py $W > $W/dev.txt 2>&1; tail -5 $W/dev.txt | cut -c1-600; date -u
```

```
~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "c004", line 4, in <module>
    loc.load_all=fake; nb=json.load(open("entries/duncan-2009/reproduce_duncan_2009.ipynb")); k=[0]
                                                                                          ^^^^^^^^^
KeyError: 'clock_other'
Wed Dec 30 18:24:11 UTC 2026
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; python - $W <<'E'
import sys
p=sys.argv[1]+"/cells.py"; s=open(p).read()
a=s.index("# How the first level behaves on noise"); b=s.index("for i in range(1, e.shape[1]):")
s=s[:a]+'''# How the first level behaves on noise: autoregressive (coefficient 0.4), from one seeded generator
n = 163
e = np.random.default_rng(zlib.crc32(b"duncan-2009/noise-check")).normal(size=(4000, n + 50))
'''+s[b:]
s=s.replace("import warnings\nfrom concurrent","import warnings\nimport zlib\nfrom concurrent",1).replace("No random number is drawn.","No result rests on a random number;\none seeded generator makes the noise of a check of the first level.")
open(p,"w").write(s)
p=sys.argv[1]+"/dev.py"; s=open(p).read()
s=s.replace("def fake(): return loc.list_files(),loc.Template(),[pickle.load(open(f,\"rb\")) for f in sorted(glob.glob(W+\"/all/*.pkl\"))]",'''def fake():
    R=[pickle.load(open(f,"rb")) for f in sorted(glob.glob(W+"/all/*.pkl"))]
    for r in R:
        for x in r["runs"]: x.setdefault("clock_other",x["clock"]*.5); x.setdefault("swapped",False)
    return loc.list_files(),loc.Template(),R''')
open(p,"w").write(s)
E
$W/venv/bin/python $W/build.py $W/cells.py; $W/venv/bin/python -W ignore $W/dev.py $W > $W/dev.txt 2>&1; wc -c $W/dev.txt; tail -c 1500 $W/dev.txt | tail -5; grep "s\]$" $W/dev.txt | sort | uniq -c | sort -k2 -r | head -5; head -c 24000 $W/dev.txt
```

**Agent calls Bash**

```bash
W=$TMPDIR/w; tail -c +24001 $W/dev.txt | grep -v "nii.gz MD5\|events.tsv [0-9a-f]"; date -u
```

```
10189 /tmp/claude-1001/w/dev.txt
Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev.py", line 13, in <module>
    print("\n=====",c["metadata"].get("tags"),c["id"]); t=time.time(); exec(compile("".join(c["source"]),c["id"],"exec"),g); print(f"[{time.time()-t:.1f}s]",flush=True)
                                                                       ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: exec() globals must be a dict, not numpy.ndarray
      1 [41.6s]
      1 [12.5s]
      1 [1.3s]
      1 [0.0s]

===== None c001
49 subjects from ds000107, snapshot 00001, in 0.0 min
[1.3s]

===== ['sanity'] c003
Files: {'CHANGES': 1, 'README': 1, 'dataset_description.json': 1, '.gitattributes': 1, 'task-onebacktask_bold.json': 1, 'bold.nii.gz': 98, 'events.tsv': 98, 'T1w.nii.gz': 49, '.datalad/.gitattributes': 1, '.datalad/config': 1}

Trials per condition (named from the stimuli) and run, mean over the 48 subjects with stimulus names:
run            1      2
[... 115 more lines not kept]
```

```
Wed Dec 30 18:25:19 UTC 2026
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; grep -n "seed" -r $W/venv/lib/python3.13/site-packages/ants/segmentation/atropos.py $W/venv/lib/python3.13/site-packages/ants/registration/registration.py $W/venv/lib/python3.13/site-packages/ants/segmentation/*.py | head -20
cat > $W/det.py <<'E'
import sys,os,time,hashlib,numpy as np
if sys.argv[1]=="env": os.environ["ANTS_RANDOM_SEED"]="1"
sys.path.insert(0,"entries/duncan-2009"); import localiser as L
T=L.Template(); t=time.time(); g=L.segment(T.head*T.mask,T.mask,T.affine); print(sys.argv[1],"seg",hashlib.md5(g.tobytes()).hexdigest()[:8],(g>=.2).sum())
F=L.list_files(); a=L.anatomy(F,"sub-01",T); print(sys.argv[1],"T1 reg",a["to_t1"].round(5)[0]); im,d,_,_=L.read_bold(F[L.bold_name("sub-01",1)]); d=d[...,:8]; k=L.brain_mask_epi(d.mean(-1)); print("direct",L.register_direct(d.mean(-1),im.affine,k,T)[0].round(5)); w=L.warp_atlas(a,T); print("warp",hashlib.md5(w.tobytes()).hexdigest()[:8], time.time()-t)
E
for m in env env none none; do $W/venv/bin/python $W/det.py $m > $W/det_$m$RANDOM.txt & done; wait; cat $W/det_*.txt
```

```
/tmp/claude-1001/w/venv/lib/python3.13/site-packages/ants/registration/registration.py:1028:    if ants.config._random_seed is not None:
/tmp/claude-1001/w/venv/lib/python3.13/site-packages/ants/registration/registration.py:1029:        args.append("--random-seed")
/tmp/claude-1001/w/venv/lib/python3.13/site-packages/ants/registration/registration.py:1030:        args.append(str(ants.config._random_seed))
/tmp/claude-1001/w/venv/lib/python3.13/site-packages/ants/registration/registration.py:1609:        if ants.config._random_seed is not None:
/tmp/claude-1001/w/venv/lib/python3.13/site-packages/ants/registration/registration.py:1610:            args.append("--random-seed")
/tmp/claude-1001/w/venv/lib/python3.13/site-packages/ants/registration/registration.py:1611:            args.append(str(ants.config._random_seed))
env seg ed4bbfb2 869750
env T1 reg [ 8.71990e-01  8.10000e-04  3.83000e-03 -1.28219e+00]
direct [0.88357 0.04158 0.04396 4.03757]
warp ebdc8afe 89.97494602203369
env seg 23c1acfa 869665
env T1 reg [ 8.71990e-01  8.10000e-04  3.83000e-03 -1.28219e+00]
direct [0.88357 0.04158 0.04396 4.03757]
warp ebdc8afe 90.7763442993164
none seg 34b13869 869732
none T1 reg [ 0.87208  0.00155  0.00222 -1.28513]
direct [0.88829 0.04621 0.02785 4.20521]
warp 41d788ef 91.11494779586792
none seg 083de1b3 869667
none T1 reg [ 0.87193  0.00138  0.00294 -1.29165]
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; python - <<'E'
p="entries/duncan-2009/localiser.py"; s=open(p).read()
s=s.replace('os.environ.setdefault("OMP_NUM_THREADS", "1")','os.environ["ANTS_RANDOM_SEED"] = "1"          # without it ANTs seeds its registration from the clock\nos.environ.setdefault("OMP_NUM_THREADS", "1")',1)
a=s.index('    """Grey matter probability from a three-class'); b=s.index('    import ants\n    full = np.zeros(mask.shape')
s=s[:a]+'''    """Grey matter probability by a hidden Markov random field fitted by EM, after Zhang et al. (2001).

    That is the algorithm of FAST. Three Gaussian classes on the intensities, corrected for bias by ANTs' N4;
    the prior of a class at a voxel grows with its probability in the 26 neighbours, weight 0.1 (FAST's
    default). Grey matter is the middle class of a T1 image. Nothing in it is random.
    """
'''+s[b:]
a=s.index('    seg = ants.atropos('); b=s.index('    return full\n',a)
s=s[:a]+'''    x = im.numpy()[mask].astype(np.float64)
    mu, sd, pi = np.percentile(x, [10, 45, 85]), np.full(3, x.std() / 3), np.full(3, 1 / 3)
    h, e = np.histogram(x, 512)                           # start: mixture fitted to the histogram
    c = (e[:-1] + e[1:]) / 2
    for _ in range(200):
        p = pi * np.exp(-0.5 * ((c[:, None] - mu) / sd) ** 2) / sd
        p *= (h / np.maximum(p.sum(1), 1e-300))[:, None]
        n = p.sum(0)
        mu, pi = (p * c[:, None]).sum(0) / n, n / n.sum()
        sd = np.sqrt((p * (c[:, None] - mu) ** 2).sum(0) / n)
    like = lambda: -0.5 * ((x[:, None] - mu) / sd) ** 2 - np.log(sd)
    p = pi * np.exp(like())
    p /= p.sum(1, keepdims=True)
    for _ in range(10):
        field = np.empty_like(p)
        for k in range(3):
            v = np.zeros(mask.shape)
            v[mask] = p[:, k]
            field[:, k] = 27 * ndimage.uniform_filter(v, 3)[mask] - p[:, k]
        q = like() + 0.1 * field
        p = np.exp(q - q.max(1, keepdims=True))
        p /= p.sum(1, keepdims=True)
        n = p.sum(0)
        mu = (p * x[:, None]).sum(0) / n
        sd = np.sqrt((p * (x[:, None] - mu) ** 2).sum(0) / n)
    v = np.zeros(mask.shape, np.float32)
    v[mask] = p[:, np.argsort(mu)[1]]
    full[box] = v
'''+s[b:]
open(p,"w").write(s)
E
grep -n -i atropos entries/duncan-2009/localiser.py
cat > $W/det2.py <<'E'
import sys,time,hashlib,numpy as np,os; sys.path.insert(0,"entries/duncan-2009"); import localiser as L
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
T=L.Template(); t=time.time(); s=sys.argv[1]
if s=="T": A,k,aff=T.head*T.mask,T.mask,T.affine; h=lambda g:hashlib.md5(g.tobytes()).hexdigest()[:8]
else:
    a=L.anatomy(L.list_files(),s,T); A,k,aff=a["T1"]*a["brain"],a["brain"],a["affine"]; h=lambda g:hashlib.md5(g.tobytes()+a["to_t1"].tobytes()).hexdigest()[:8]
t=time.time(); g=L.segment(A,k,aff); print(s,h(g),"grey",round((g>.5).sum()/k.sum(),3),">=.2",round((g>=.2).sum()/k.sum(),3),round(time.time()-t,1),"s")
if len(sys.argv)>3:
    fig,ax=plt.subplots(1,2,figsize=(9,4.5)); z=g.shape[2]//2-10
    for q,v in zip(ax,(A,g)): q.imshow(np.rot90(v[:,:,z]),cmap="gray")
    plt.savefig(f"{sys.argv[2]}/seg_{s}.png",dpi=55)
E
for x in "T $W f" "T $W" "sub-16 $W f" "sub-16 $W"; do $W/venv/bin/python $W/det2.py $x & done; wait
```

```
T 07c6b99d grey 0.493 >=.2 0.547 15.4 s
T 07c6b99d grey 0.493 >=.2 0.547 15.6 s
sub-16 45485912 grey 0.443 >=.2 0.496 8.6 s
sub-16 45485912 grey 0.443 >=.2 0.496 8.4 s
```

**Agent**

Fully repeatable now, and three times faster. Visual check, then regenerating all 49 subjects with the final code.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/seg_sub-16.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; python - $W <<'E'
import sys
p=sys.argv[1]+"/cells.py"; s=open(p).read()
s=s.replace("ANTs does the registration and the tissue segmentation.","ANTs does the registration; the tissue segmentation is the algorithm the paper cites (Zhang et al. 2001).")
open(p,"w").write(s)
p=sys.argv[1]+"/dev.py"; s=open(p).read()
s=s.replace("g=globals()",'G={"__name__":"__main__"}').replace('"exec"),g)','"exec"),G)').replace("        for x in r[\"runs\"]: x.setdefault(\"clock_other\",x[\"clock\"]*.5); x.setdefault(\"swapped\",False)\n","        pass\n")
open(p,"w").write(s)
E
$W/venv/bin/python $W/build.py $W/cells.py; mv $W/all $W/all_old; mkdir $W/all; $W/venv/bin/python $W/all.py $W | tail -c 300; date -u
```

```
| sub-34 84 True | sub-35 76 True | sub-36 77 True | sub-37 76 True | sub-38 77 True | sub-39 83 True | sub-40 82 True | sub-41 82 True | sub-42 79 True | sub-43 80 True | sub-44 80 True | sub-45 79 True | sub-46 77 True | sub-47 81 True | sub-48 81 False | sub-49 62 True | total 1022.7487843036652
Wed Dec 30 18:45:00 UTC 2026
```

**Agent**

sub-48 now counts as not having its own T1, though it did before. That needs explaining, not accepting.

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; $W/venv/bin/python $W/qc.py $W > $W/qc2.txt; cut -c1-200 $W/qc2.txt | awk '{split($3,a,"/"); if (NF>5) print $1,$3,$5,$6,$7,a[2]>0?a[1]/a[2]:""}' | sort -k6 -n | head -5; grep "sub-48" $W/qc2.txt; cat > $W/r48.py <<'E'
import sys,pickle,numpy as np; sys.path.insert(0,"entries/duncan-2009"); import localiser as L, nibabel as nib
P=L.ROI_XYZ[::97]; ap=nib.affines.apply_affine
import glob,os
for p in sorted(glob.glob(sys.argv[1]+"/all/*.pkl")):
    n=pickle.load(open(p,"rb")); o=pickle.load(open(p.replace("/all/","/all_old/"),"rb")); e=[np.linalg.norm(ap(a["to_epi"],P)-ap(b["to_epi"],P),axis=1).mean() for a,b in zip(n["runs"],o["runs"])]
    r12=np.linalg.norm(ap(n["runs"][0]["to_epi"],P)-ap(n["runs"][1]["to_epi"],P),axis=1).mean(); r12o=np.linalg.norm(ap(o["runs"][0]["to_epi"],P)-ap(o["runs"][1]["to_epi"],P),axis=1).mean()
    if max(e)>1 or r12>3: print(n["sub"],"new-old mm",np.round(e,1),"run1-run2 new",r12.round(1),"old",r12o.round(1),[x["sides"] for x in (n["runs"][0],o["runs"][0])])
E
$W/venv/bin/python $W/r48.py $W
```

```
awk: cmd. line:1: {split($3,a,"/"); if (NF>5) print $1,$3,$5,$6,$7,a[2]>0?a[1]/a[2]:""}
awk: cmd. line:1:                                                        ^ syntax error
sub-48 MI 0.105/0.100 gm0.44 det0.85 dice 0.94 0.94 clk -1.5 0.0 0.37 0.55 mot 1.1 0.4 nvol 166 165 nan 0.0 0.0 z [7.8 5.7] [8.9 8.1] [0, 0]
sub-02 new-old mm [0.9 1.6] run1-run2 new 1.5 old 1.0 [(0.18074470902862377, 0.1116221922689519), (0.1946272337225382, 0.11487486726808518)]
sub-06 new-old mm [0.6 1.1] run1-run2 new 2.3 old 0.8 [(0.13618868662681663, 0.11436562652461378), (0.1327332709134122, 0.11403435731207844)]
sub-09 new-old mm [0.7 1.4] run1-run2 new 1.4 old 0.9 [(0.14920162931619757, 0.10018339817518404), (0.15365305452476657, 0.09454774448789728)]
sub-11 new-old mm [ 1.5 12.6] run1-run2 new 0.8 old 13.1 [(0.12454467673535119, 0.08245184452439189), (0.11550756438610583, 0.09130588257099903)]
sub-15 new-old mm [1. 1.] run1-run2 new 1.4 old 1.3 [(0.12458436472865923, 0.0941397585434969), (0.12305044654615371, 0.08947444297878882)]
sub-20 new-old mm [1.1 1.4] run1-run2 new 0.9 old 1.0 [(0.1335145911996642, 0.11008685705082846), (0.13653629340615397, 0.11200594690547946)]
sub-21 new-old mm [0.7 1.7] run1-run2 new 0.4 old 1.6 [(0.08694084504174616, 0.08237900259751003), (0.08270607490277579, 0.08726054515428025)]
sub-24 new-old mm [1.1 0.6] run1-run2 new 0.7 old 0.4 [(0.10800300534280977, 0.08334380865988175), (0.11628198375136217, 0.08407265352896065)]
sub-25 new-old mm [1.5 0.5] run1-run2 new 1.1 old 2.1 [(0.17542289011450699, 0.10715977120506195), (0.17305888398903504, 0.1009025057415621)]
sub-28 new-old mm [0.5 1.2] run1-run2 new 1.2 old 2.1 [(0.138455217059097, 0.09352115351296227), (0.14329625582377245, 0.09662499340706214)]
sub-29 new-old mm [0.6 0.6] run1-run2 new 4.9 old 4.9 [(0.11568307815071333, 0.09012420488861846), (0.11385758641618425, 0.09321935405161215)]
sub-30 new-old mm [0.6 1.6] run1-run2 new 0.7 old 1.0 [(0.19239656235500752, 0.12118119990900361), (0.193243898091994
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; python - <<'E'
p="entries/duncan-2009/localiser.py"; s=open(p).read()
s=s.replace("def register(fixed, moving, kind, fixed_mask=None, init=None):","def register(fixed, moving, kind, fixed_mask=None, init=None, levels=((4, 2), (3, 1), (2, 1))):")
s=s.replace("""aff_sampling=32, aff_random_sampling_rate=1.0, aff_iterations=(200, 100, 50),
                          aff_shrink_factors=(4, 3, 2), aff_smoothing_sigmas=(2, 1, 1), random_seed=1, **kw)""","""aff_sampling=32, aff_random_sampling_rate=1.0, aff_iterations=(200, 100, 50)[-len(levels):],
                          aff_shrink_factors=tuple(a for a, _ in levels), aff_smoothing_sigmas=tuple(b for _, b in levels), **kw)""")
s=s.replace("""matrix, fixed mm to moving mm. The metric""","""matrix, fixed mm to moving mm; levels are (shrink factor, smoothing in voxels). The metric""")
s=s.replace('''def left_right_check(''','''EPI_LEVELS = ((2, 1), (1, 0.5), (1, 0))         # the EPI is the fixed image; its voxels are 3 mm already


def fit_epi(mean, affine, mask, moving, kind="Rigid"):
    """EPI mm to moving-image mm: registrations from three starts (centers of mass; the same pitched by 12
    degrees either way), of which the one with the highest mutual information is kept, with that value."""
    near = ndimage.binary_dilation(mask).astype(np.float32)
    pts = nib.affines.apply_affine(affine, np.argwhere(mask))
    cf = nib.affines.apply_affine(affine, ndimage.center_of_mass(np.where(mask, mean, 0)))
    cm = nib.affines.apply_affine(moving[1], ndimage.center_of_mass(np.maximum(moving[0], 0)))
    best = None
    for pitch in (0.0, -12.0, 12.0):
        init = _rigid(np.r_[np.radians(pitch), 0, 0, 0, 0, 0], np.zeros(3))
        init[:3, 3] = cm - init[:3, :3] @ cf
        m = register((mean, affine), moving, "Rigid", fixed_mask=near, init=init, levels=EPI_LEVELS)
        if kind == "Affine":
            m = register((mean, affine), moving, "Affine", fixed_mask=near, init=m, levels=EPI_LEVELS[1:])
        mi = mutual_information(mean[mask], sample(moving[0], moving[1], nib.affines.apply_affine(m, pts)))
        if best is None or mi > best[1]:
            best = m, mi
    return best


def left_right_check(''')
a=s.index("def left_right_check("); b=s.index("def register_direct("); c=s.index("def warp_atlas(")
s=s[:a]+'''def left_right_check(mean, affine, mask, T1s):
    """MI of the EPI with the mirror image of the T1, after its own registration."""
    return fit_epi(mean, affine, mask, (T1s[0][::-1].copy(), T1s[1]))[1]


def register_direct(mean, affine, mask, template):
    """MNI mm to EPI mm by a 12-DOF affine between the EPI and the template brain, without a T1."""
    small = shrink(template.head * template.mask, template.affine, 2)
    return np.linalg.inv(fit_epi(mean * ndimage.binary_dilation(mask), affine, mask, small, "Affine")[0])


'''+s[c:]
a=s.index("    epi_to_t1 = register((mean, im.affine), T1s"); b=s.index("    if own_t1 is None: ")
s=s[:a]+'''    epi_to_t1, own_mi = fit_epi(mean, im.affine, mask, T1s)
    to_epi = np.linalg.inv(epi_to_t1) @ anat["to_t1"]
    sides = (own_mi, left_right_check(mean, im.affine, mask, T1s)) if run == 1 else None
'''+s[b:]
open(p,"w").write(s)
E
cat > $W/regt.py <<'E'
import sys,time,numpy as np; sys.path.insert(0,"entries/duncan-2009"); import localiser as L, nibabel as nib
from scipy import ndimage; ap=nib.affines.apply_affine; F=L.list_files(); T=L.Template(); P=L.ROI_XYZ[::97]
for s in sys.argv[1:]:
    t=time.time(); a=L.anatomy(F,s,T); T1s=L.shrink(a["T1"]*ndimage.binary_dilation(a["brain"],iterations=2),a["affine"],2); E=[]; tt=time.time()
    for r in (1,2):
        im,d,_,_=L.read_bold(F[L.bold_name(s,r)]); d=d[...,2:]; k=L.brain_mask_epi(d.mean(-1)); m=d[...,75:88].mean(-1); t0=time.time(); f=L.fit_epi(m,im.affine,k,T1s); E.append((m,im.affine,k,f,L.left_right_check(m,im.affine,k,T1s) if r==1 else None)); dt=time.time()-t0
    # truth between runs: EPI-EPI
    X=L.register((E[0][0],E[0][1]),(E[1][0],E[1][1]),"Rigid",fixed_mask=ndimage.binary_dilation(E[0][2]).astype(np.float32),init=np.eye(4),levels=L.EPI_LEVELS)
    q=ap(np.linalg.inv(E[0][3][0])@a["to_t1"],P); q2=ap(np.linalg.inv(E[1][3][0])@a["to_t1"],P); err=np.linalg.norm(ap(X,q)-q2,axis=1).mean()
    D=[np.linalg.norm(ap(L.register_direct(e[0],e[1],e[2],T),P)-x,axis=1).mean() for e,x in ((E[0],q),)]
    print(s,"run-run error vs EPI-EPI mm",err.round(2),"MI",[round(e[3][1],3) for e in E],"mirror",round(E[0][4],3),"direct-vs-T1 mm",np.round(D,1),"time",round(tt-t),round(dt),flush=True)
E
for g in "sub-48 sub-11" "sub-29 sub-38" "sub-33 sub-41" "sub-21 sub-16"; do $W/venv/bin/python $W/regt.py $g & done; wait; date -u
```

```
sub-29 run-run error vs EPI-EPI mm 0.1 MI [0.165, 0.178] mirror 0.13 direct-vs-T1 mm [7667.2] time 12 25
sub-33 run-run error vs EPI-EPI mm 54.68 MI [0.203, 0.267] mirror 0.129 direct-vs-T1 mm [98.1] time 14 25
sub-48 run-run error vs EPI-EPI mm 0.09 MI [0.176, 0.183] mirror 0.115 direct-vs-T1 mm [3.7] time 16 29
sub-21 run-run error vs EPI-EPI mm 30.62 MI [0.11, 0.286] mirror 0.103 direct-vs-T1 mm [3.4] time 14 29
sub-38 run-run error vs EPI-EPI mm 0.18 MI [0.192, 0.189] mirror 0.115 direct-vs-T1 mm [36.4] time 11 27
sub-11 run-run error vs EPI-EPI mm 0.07 MI [0.172, 0.172] mirror 0.115 direct-vs-T1 mm [22.4] time 12 28
sub-41 run-run error vs EPI-EPI mm 0.17 MI [0.181, 0.18] mirror 0.086 direct-vs-T1 mm [3.3] time 11 29
sub-16 run-run error vs EPI-EPI mm 0.07 MI [0.245, 0.244] mirror 0.14 direct-vs-T1 mm [1.4] time 11 28
Wed Dec 30 18:51:56 UTC 2026
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; python - <<'E'
p="entries/duncan-2009/localiser.py"; s=open(p).read()
s=s.replace('''        mi = mutual_information(mean[mask], sample(moving[0], moving[1], nib.affines.apply_affine(m, pts)))
''','''        there = sample(moving[0], moving[1], nib.affines.apply_affine(m, pts))
        # the moving image is zero outside the brain: a start that lost the brain is not a candidate
        mi = mutual_information(mean[mask], there) if (there > 0).mean() > 0.85 else -1.0
''')
open(p,"w").write(s)
p=__import__("os").environ["TMPDIR"]+"/w/regt.py"; s=open(p).read()
s=s.replace('print(s,"run-run','cov=[(L.sample(T1s[0],T1s[1],ap(e[3][0],ap(e[1],np.argwhere(e[2]))))>0).mean().round(2) for e in E]; print(s,cov,"run-run')
open(p,"w").write(s)
E
for g in "sub-48 sub-30" "sub-29 sub-38" "sub-33 sub-19" "sub-21 sub-08"; do $W/venv/bin/python $W/regt.py $g & done; wait; date -u
```

```
sub-29 [np.float64(1.0), np.float64(1.0)] run-run error vs EPI-EPI mm 0.1 MI [0.165, 0.178] mirror 0.13 direct-vs-T1 mm [51.7] time 14 26
sub-33 [np.float64(1.0), np.float64(1.0)] run-run error vs EPI-EPI mm 0.05 MI [0.203, 0.2] mirror 0.129 direct-vs-T1 mm [6.4] time 13 26
sub-48 [np.float64(0.99), np.float64(0.99)] run-run error vs EPI-EPI mm 0.09 MI [0.176, 0.183] mirror 0.115 direct-vs-T1 mm [3.7] time 17 30
sub-21 [np.float64(0.97), np.float64(0.98)] run-run error vs EPI-EPI mm 0.3 MI [0.11, 0.108] mirror 0.103 direct-vs-T1 mm [3.4] time 15 30
sub-38 [np.float64(0.98), np.float64(0.99)] run-run error vs EPI-EPI mm 0.18 MI [0.192, 0.189] mirror 0.115 direct-vs-T1 mm [1.8] time 13 27
sub-30 [np.float64(1.0), np.float64(1.0)] run-run error vs EPI-EPI mm 0.09 MI [0.242, 0.241] mirror 0.15 direct-vs-T1 mm [3.8] time 12 27
sub-19 [np.float64(1.0), np.float64(1.0)] run-run error vs EPI-EPI mm 0.07 MI [0.222, 0.225] mirror 0.139 direct-vs-T1 mm [2.1] time 12 26
sub-08 [np.float64(1.0), np.float64(1.0)] run-run error vs EPI-EPI mm 0.25 MI [0.263, 0.266] mirror 0.163 direct-vs-T1 mm [1.2] time 13 28
Wed Dec 30 18:58:25 UTC 2026
```

**Agent**

Robust now on every subject tried: 0.05 to 0.3 mm between runs. It costs time, though, so I'll run the three starts coarsely and refine only the best, then regenerate everything.

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; python - <<'E'
p="entries/duncan-2009/localiser.py"; s=open(p).read()
a=s.index("    best = None\n    for pitch"); b=s.index("def left_right_check(")
s=s[:a]+'''
    def quality(m):
        there = sample(moving[0], moving[1], nib.affines.apply_affine(m, pts))
        # the moving image is zero outside the brain: a fit that lost the brain is not a candidate
        return mutual_information(mean[mask], there) if (there > 0).mean() > 0.85 else -1.0
    tries = []
    for pitch in (0.0, -12.0, 12.0):
        init = _rigid(np.r_[np.radians(pitch), 0, 0, 0, 0, 0], np.zeros(3))
        init[:3, 3] = cm - init[:3, :3] @ cf
        m = register((mean, affine), moving, "Rigid", fixed_mask=near, init=init, levels=EPI_LEVELS[:1])
        tries.append((quality(m), m))
    m = max(tries, key=lambda q: q[0])[1]
    m = register((mean, affine), moving, kind, fixed_mask=near, init=m, levels=EPI_LEVELS[1:])
    return m, quality(m)


'''+s[b:]
s=s.replace("degrees either way), of which the one with the highest mutual information is kept, with that value.","degrees either way) at half resolution, of which the one with the highest mutual information is refined at\n    full resolution. Returns the matrix and its mutual information.")
open(p,"w").write(s)
E
for g in "sub-48" "sub-29" "sub-33" "sub-21"; do $W/venv/bin/python $W/regt.py $g & done; wait; date -u
```

```
sub-29 [np.float64(1.0), np.float64(1.0)] run-run error vs EPI-EPI mm 0.18 MI [0.167, 0.178] mirror 0.107 direct-vs-T1 mm [25.] time 14 10
sub-33 [np.float64(1.0), np.float64(1.0)] run-run error vs EPI-EPI mm 0.09 MI [0.203, 0.199] mirror 0.128 direct-vs-T1 mm [5.1] time 14 10
sub-21 [np.float64(0.97), np.float64(0.97)] run-run error vs EPI-EPI mm 0.83 MI [0.11, 0.109] mirror -1.0 direct-vs-T1 mm [3.4] time 15 12
sub-48 [np.float64(0.99), np.float64(0.99)] run-run error vs EPI-EPI mm 0.09 MI [0.177, 0.182] mirror 0.115 direct-vs-T1 mm [3.7] time 17 11
Wed Dec 30 18:59:54 UTC 2026
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; python - <<'E'
p="entries/duncan-2009/localiser.py"; s=open(p).read()
s=s.replace('''    m = max(tries, key=lambda q: q[0])[1]
    m = register((mean, affine), moving, kind, fixed_mask=near, init=m, levels=EPI_LEVELS[1:])
    return m, quality(m)
''','''    score, m = max(tries, key=lambda q: q[0])
    fine = register((mean, affine), moving, kind, fixed_mask=near, init=m, levels=EPI_LEVELS[1:])
    return (fine, quality(fine)) if quality(fine) >= score else (m, score)
''')
s=s.replace('"mean": mean[::2, ::2, ::2].astype(np.float32),','"full": (mean, im.affine, mask), "mean": mean[::2, ::2, ::2].astype(np.float32),')
s=s.replace('''    out = {"sub": sub, "own_t1": one["own_t1"], "runs": [one, two]}
''','''    out = {"sub": sub, "own_t1": one["own_t1"], "runs": [one, two]}
    # check: the two runs' routes to MNI against a direct registration of one run's images to the other's
    (m1, a1, k1), (m2, a2, _) = one.pop("full"), two.pop("full")
    across = register((m1, a1), (m2, a2), "Rigid", fixed_mask=ndimage.binary_dilation(k1).astype(np.float32),
                      init=np.eye(4), levels=EPI_LEVELS)
    ap = nib.affines.apply_affine
    out["run_to_run_mm"] = float(np.linalg.norm(ap(across, ap(one["to_epi"], ROI_XYZ)) - ap(two["to_epi"], ROI_XYZ), axis=1).mean())
''')
open(p,"w").write(s)
p=__import__("os").environ["TMPDIR"]+"/w/cells.py"; s=open(p).read()
s=s.replace('''    "grey share": r["gm_share"],''','''    "run to run (mm)": r["run_to_run_mm"], "grey share": r["gm_share"],''')
open(p,"w").write(s)
E
$W/venv/bin/python $W/build.py $W/cells.py; rm -r $W/all_old; mv $W/all $W/all_old; mkdir $W/all; $W/venv/bin/python $W/all.py $W | tail -c 200; $W/venv/bin/python -W ignore $W/dev.py $W > $W/dev.txt 2>&1; tail -3 $W/dev.txt|cut -c1-300; date -u
```

```
sub-39 122 True | sub-40 121 True | sub-41 123 True | sub-42 111 True | sub-43 114 True | sub-44 114 True | sub-45 119 True | sub-46 107 True | sub-47 114 True | sub-48 119 True | sub-49 91 True | total 1491.889187335968
    cls(buf, protocol).dump(obj)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^
_pickle.PicklingError: Can't pickle <function job at 0x7f78b4a44e00>: attribute lookup job on __main__ failed
Wed Dec 30 19:27:05 UTC 2026
```

**Agent**

Regeneration took 25 minutes, which fits the limit. Moving the parallel scoring into the helper and running the rest of the notebook on these results.

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; cat >> entries/duncan-2009/localiser.py <<'E'


_STUDY = None


def _score(job):
    reading, kw = job
    m = measure(_STUDY, reading, **kw)
    return {q: judge(m, q) for q in "ab"}


def score(study, jobs, workers=4):
    """judge() under both readings of M6 for each (reading, options of measure) in jobs, in parallel."""
    import multiprocessing
    global _STUDY
    _STUDY = study                  # the forked workers share it without a copy
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as pool:
        return list(pool.map(_score, jobs))
E
python - $W <<'E'
import sys
p=sys.argv[1]+"/cells.py"; s=open(p).read()
a=s.index("def job(a):"); b=s.index("jobs = [(r, {})"); s=s[:a].rstrip("\n")+"\n"+s[b:]
a=s.index("import multiprocessing\nwith"); b=s.index("main = loc.measure(study, loc.MAIN)"); s=s[:a]+"judged = loc.score(study, jobs)\n"+s[b:]
s=s.replace("import zlib\nfrom concurrent.futures import ProcessPoolExecutor\n","import zlib\n")
open(p,"w").write(s)
E
$W/venv/bin/python $W/build.py $W/cells.py; $W/venv/bin/python -W ignore $W/dev.py $W > $W/dev.txt 2>&1; grep -v "nii.gz MD5\|events.tsv [0-9a-f]" $W/dev.txt > $W/dev2.txt; wc -c $W/dev2.txt; sed -n '/c004/,/c005/p' $W/dev2.txt | head -c 9000 | cut -c1-190
```

**Agent calls Bash**

```bash
W=$TMPDIR/w; python - $W <<'E'
import sys
s=open(sys.argv[1]+"/dev2.txt").read(); i=s.index("Left and right, group"); print(s[i:i+24500])
E
```

**Agent calls Bash**

```bash
W=$TMPDIR/w; python - $W <<'E'
import sys
s=open(sys.argv[1]+"/dev2.txt").read(); i=s.index("Left and right, group"); print(s[i+24500:])
E
```

```
39569 /tmp/claude-1001/w/dev2.txt
===== ['sanity'] c004
   sub  vols 1  vols 2  first image  motion max (mm)  MI own T1  MI mirrored  brain overlap  run to run (mm)  grey share  clock 1 (s)  clock 2 (s)
sub-01     164     164        0.997            0.711      0.219        0.157          0.953            0.457       0.484         -1.5         -1.5
sub-02     165     165        0.999            0.617      0.224        0.139          0.948            0.065       0.465         -1.5         -1.5
sub-03     164     166        0.997            0.851      0.256        0.148          0.954            0.272       0.493         -1.5         -1.5
sub-04     164     166        0.992            0.380      0.194        0.129          0.944            0.039       0.455         -1.5         -1.5
sub-05     164     166        0.994            0.668      0.204        0.138          0.954            0.175       0.498          0.0          0.0
sub-06     164     163        1.000            0.618      0.174        0.125          0.939            0.122       0.495         -1.5         -1.5
sub-07     164     164        0.994            1.617      0.186        0.129          0.945            0.090       0.465          0.0         -1.5
sub-08     164     166        0.994            0.383      0.262        0.163          0.946            0.060       0.453          0.0          0.0
sub-09     165     166        0.989            2.280      0.174        0.127          0.952            0.207       0.434         -1.5         -1.5
sub-10     166     166        0.999            0.386      0.162        0.110          0.941            0.122       0.501         -1.5         -1.5
sub-11     166     166        0.997            0.311      0.167        0.112          0.940            0.068       0.470         -1.5         -1.5
sub-12     165     166        1.000            1.227      0.145        0.110          0.955            0.412       0.479          0.0          0.0
sub-13     165     166        0.9
[... 63 more lines not kept]
```

```
Left and right, group [words > consonants], peak Z and voxels above 3.09 (2 mm):
  ventral box and its mirror: left 5.14 (204) right 3.60 (6)
  inferior frontal gyrus: left 6.17 (596) right 3.97 (140)

Mask sizes (voxels) and share of mask voxels the EPI of a run does not cover, by reading:
   (1, 'gyri', 'template') {'ventral': (7737, 0.014), 'lateral': (6968, 0.004)}
   (1, 'gyri', 'mean') {'ventral': (12628, 0.018), 'lateral': (10464, 0.019)}
   (1, 'gyri', 'own') {'ventral': (9693, 0.017), 'lateral': (7740, 0.009)}
   (1, 'box', 'template') {'ventral': (11218, 0.02), 'lateral': (6968, 0.004)}
   (1, 'box', 'mean') {'ventral': (16809, 0.025), 'lateral': (10464, 0.019)}
   (1, 'box', 'own') {'ventral': (13098, 0.022), 'lateral': (7740, 0.009)}
   (2, 'gyri', 'template') {'ventral': (992, 0.013), 'lateral': (833, 0.004)}
   (2, 'gyri', 'mean') {'ventral': (1629, 0.019), 'lateral': (1270, 0.018)}
   (2, 'gyri', 'own') {'ventral': (1248, 0.017), 'lateral': (942, 0.009)}
   (2, 'box', 'template') {'ventral': (1517, 0.022), 'lateral': (833, 0.004)}
   (2, 'box', 'mean') {'ventral': (2260, 0.027), 'lateral': (1270, 0.018)}
   (2, 'box', 'own') {'ventral': (1760, 0.024), 'lateral': (942, 0.009)}
Noise, no filter: SD of Z over contrasts 1.06 to 1.07 (1 is exact); share above 1.64 0.060 (0.05)
Noise, 100 s filter: SD of Z over contrasts 1.13 to 1.15 (1 is exact); share above 1.64 0.074 (0.05)
[28.2s]
[... 391 more lines not kept]
```

```
the second part: 34
lateral active voxels per run: [3593. 2745. 1852. 1087.  542.] share of the lowest threshold's: [1.   0.76 0.52 0.3  0.15] ; subjects compared in the second part: 27
[0.0s]

===== ['claim:fig3b-contiguous-lowest-threshold'] c084
Mean consistency ratio of the contiguous region at Z > 1.64, words and objects
ADOPTED: reproduced [0.434, 0.518]
  reproduced: 48 readings, values from [0.434, 0.415] to [0.556, 0.518]
  M7 ('cluster', True, 26) M6a reproduced [0.434, 0.518] M6b reproduced [0.434, 0.518]
  M7 ('cluster', True, 6) M6a reproduced [0.435, 0.518] M6b reproduced [0.435, 0.518]
  M7 ('cluster', False, 26) M6a reproduced [0.41 , 0.478] M6b reproduced [0.41 , 0.478]
  M7 ('cluster', False, 6) M6a reproduced [0.41 , 0.478] M6b reproduced [0.41 , 0.478]
  M7 ('sphere', True, 26) M6a reproduced [0.435, 0.518] M6b reproduced [0.435, 0.518]
  M7 ('sphere', True, 6) M6a reproduced [0.435, 0.518] M6b reproduced [0.435, 0.518]
  M7 ('sphere', False, 26) M6a reproduced [0.41 , 0.478] M6b reproduced [0.41 , 0.478]
  M7 ('sphere', False, 6) M6a reproduced [0.41 , 0.478] M6b reproduced [0.41 , 0.478]
  45 subjects with responses: reproduced [0.421, 0.506]
     ventral        lateral       
        mean    SEM    mean    SEM
1.64   0.434  0.047   0.518  0.040
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; date -u; python - $W <<'E'
import sys
W=sys.argv[1]; p=W+"/cells.py"; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("**Sides.** The EPI fits the T1 as deposited better than its mirror image in every subject but\nsub-21, so the two agree on left and right.","**Sides.** The mutual information of the EPI with the T1 is at least 1.3 times that with\nthe T1's mirror image in every subject but sub-21, so the two agree on left and right. **Alignment.** The two runs' routes to standard space agree with\na direct registration of one run to the other to within half a millimetre.")
r("which on other subjects differs from\nthe route through the T1 by a few mm, and that subject takes","which is\nless precise than going through a T1, and that subject takes")
r('''"M6 reading (b), adopted otherwise:"''','''"M6 reading (b), the rest as adopted:"''')
open(p,"w").write(s)
p="entries/duncan-2009/localiser.py"; s=open(p).read()
r("grade(any(within(d, 15.2, 1.5) for d in dw), False), [round(d, 1) for d in dw]","grade(any(within(d, 15.2, 1.5) for d in dw), False), [round(d, 2) for d in dw]")
r("any(a + b)), [round(d, 1) for d in do]","any(a + b)), [round(d, 2) for d in do]")
open(p,"w").write(s)
E
cat > $W/rec.py <<'E'
import json,yaml,os,sys
W=sys.argv[1]
REP,PAR,NOT,BLK="reproduced","partially_reproduced","not_reproduced","blocked"
A0="FSL 4.0 is replaced by its published algorithms written in Python, with ANTs for registration (localiser.py). First level Z values on simulated noise are 6 to 15% too spread, so absolute Z values and counts above a threshold are approximate."
A1="All 49 subjects of the dataset are used. The paper reports 45 and does not say which."
AD="Assumed where the readings of M1, M2 and M4 disagree: a 100 s high-pass filter, FSL's default, as \"Data processing was carried out using FSL 4.0\" (Methods, Functional imaging, paragraph 2); 1 mm voxels, as the printed peaks have odd coordinates; the gyri named under Regions-of-interest; grey matter from the standard template, as the masks \"were drawn in standard space\". The choice was made from the paper before any claim was scored. All 24 combinations are shown."
GEN=[A0,A1]
C={}
def c(id,out,head,text,meas=None,dev=(),assumed=False,blocked=None,img=True):
    C[id]=dict(out=out,head=head,text=text,meas=meas,dev=(list(GEN) if img else [])+list(dev),assumed=assumed,blocked=blocked)
B45="The 45 subjects with responses in both runs are used. The paper had 39. sub-41's second run is cut off after 339 of 384 trials."
RUNQ="Assumed that run 1 in the files was acquired first. Every subject's run 1 has the same stimulus list, although the paper says half saw it in run 2, and no file gives acquisition times."
c("behav-accuracy",REP,"reproduced.","The hit rate is 0.833 (0.791 +/- 0.079) and the false alarm rate 0.0110 (0.011 +/- 0.0011), over 45 subjects. The two readings of which press belongs to which trial give the same assignment for every trial. Hit rates run from 0.51 to 0.98 over subjects.",[0.833,0.0110],[B45],img=False)
c("behav-dprime-category",REP,"reproduced, on an assumption about rates of 0 and 1.","Category has F(3,132) = 156.9, p = 2.4e-43, and scrambled objects have the lowest d' (2.35 and 2.37). Words and objects do not differ (difference -0.019, t(44) = -0.31, p = 0.756). The other two treatments of rates of 0 and 1 give the same (p = 0.586 and 0.967 for words against objects).",None,[B45,"Assumed that rates of 0 and 1 are replaced by 1/(2N) and 1 - 1/(2N), as the criterion says. The paper does not give its treatment. The other two readings give the same outcome."],True,img=False)
c("behav-dprime-no-run-effect",REP,"reproduced, on assumptions about rates of 0 and 1 and about run order.","Run has F(1,44) = 0.041, p = 0.841, and the interaction F(3,132) = 0.317, p = 0.813. The mean d' changes by -0.014 from run 1 to run 2. The other treatments, and numbering the runs of sub-42 and sub-49 as their images, leave every p at 0.21 or higher.",None,[B45,"Assumed that rates of 0 and 1 are replaced by 1/(2N) and 1 - 1/(2N), as the criterion says.",RUNQ],True,img=False)
c("behav-rt-category",REP,"reproduced.","Category has F(3,123) = 6.50, p = 0.00041, in the 42 subjects with a hit in every cell. Scrambled objects are slowest in both runs (611 and 608 ms; paper 599 and 600), as in Table 1.",None,[B45,"Three of the 45 subjects (sub-17, sub-24, sub-46) have no hit in some cell and are left out, as the repeated measures design needs every cell."],img=False)
c("behav-rt-no-run-effect",REP,"reproduced, on an assumption about run order.","Run has F(1,41) = 0.03, p = 0.870, and the interaction F(3,123) = 1.07, p = 0.364. Reaction times change by -1.0 ms from run 1 to run 2. Numbering the runs of sub-42 and sub-49 as their images gives p = 0.735 and 0.239.",None,[B45,"Three of the 45 subjects have no hit in some cell and are left out.",RUNQ],True,img=False)
c("group-words-ventral-peak",REP,"reproduced.","The group peak for words is at (-43, -51, -15) with Z = 8.41, against (-42, -50, -20) and 7.7. All four values are within tolerance under all 24 readings, with least squares in place of FLAME, and in the 45 subjects with responses.",[-43,-51,-15,8.41])
c("group-objects-ventral-peak",PAR,"partially reproduced.","The peak is at (-39, -48, -19) with Z = 9.54, against (-40, -58, -20) and 7.9. It is significant, but 10 mm in front of the printed peak and higher than the tolerance allows. All 24 readings give this outcome.",[-39,-48,-19,9.54])
c("group-ventral-objects-words-equal",REP,"reproduced, on an assumption about the filter.","At the group peak for objects the contrast of objects against words has Z = 2.67, below 3.09, and objects have the larger effect (77.0 against 61.5). The outcome depends on the filter: without one, Z is 3.50 to 3.62 and the claim would not be reproduced. It also depends on the place. At the words peak Z is 0.20, but averaged over the mask objects are larger with Z = 4.60, and 36% of the mask's voxels, mostly away from the two peaks, exceed 3.09.",None,["The paper names neither the test nor the place. The criterion's choices are followed, with the words peak and the mask mean as variants.",AD],True)
c("group-objects-lateral-peak",PAR,"partially reproduced.","The peak is at (-41, -77, -3) with Z = 8.67, against (-41, -78, -9) and 7.5. The place is within tolerance. Z is higher than the 8.25 the tolerance allows. All 24 readings give this outcome.",[-41,-77,-3,8.67])
c("group-words-lateral-peak",PAR,"partially reproduced.","The peak is at (-35, -89, -5) with Z = 8.56, against (-37, -84, -11) and 6.9. The place is within tolerance and Z is higher than the 7.59 allowed. Words and objects are comparable here (8.56 and 8.67), as the paper says. All 24 readings give this outcome.",[-35,-89,-5,8.56])
c("group-lateral-objects-over-words",PAR,"partially reproduced.","Objects exceed words in the lateral mask with Z = 7.93 at the highest voxel and 7.11 at the objects peak, both above the 5.31 to 6.49 the claim allows. All 24 readings give Z of 6.91 or more. The cluster above Z 3.09 is large and on both sides, as claimed: it covers 63 and 68% of the left and right occipital regions of the atlas and 22 and 40% of the inferior temporal ones.",7.93,["The cluster is measured on the 2 mm grid, against the Harvard-Oxford atlas's occipital and inferior temporal regions."])
c("words-over-consonants-group-only",REP,"reproduced, at the threshold p < 0.001.","The group map has Z = 5.23 in the ventral mask. At Z > 3.09, 20 of 49 subjects have no active voxel for words over consonants while all have one for words over fixation, and the overlap between runs is 0.02 against 0.52. Thresholds up to 4.0 agree under all 24 readings. At Z > 5 the group map is not active under 12 of them.",None,["Assumed the threshold p < 0.001, the only group level the paper prints (legend of Figure 2D). The other thresholds are shown.",AD],True)
c("inter-words-all-have-peak",REP,"reproduced.","The lowest peak over 49 subjects is Z = 3.24 (sub-08), above the 3.15 allowed. The next lowest is 5.63. The mean is 9.0 and the SD 2.1 (paper 8.8 and 2.5). All 24 readings give this outcome (lowest 3.24 to 3.85).",3.24)
c("inter-words-rostrocaudal-spread",PAR,"partially reproduced, on the adopted reading.","The SDs of the peaks are 5.2, 6.5 and 5.7 mm in X, Y and Z, against 5, 7 and 5. Y is the largest, and Z is 0.2 mm outside its tolerance. 22 of 24 readings agree, and two reproduce the claim.",[5.21,6.45,5.67],[AD],True)
c("inter-words-peak-anatomy",BLK,"blocked.","No sulcal label could be given to the peaks here. The gyral labels put 26 of 49 peaks in the fusiform gyrus and 16 in the inferior temporal gyrus, but peaks in the sulcus between them are divided between the two, so the paper's three counts cannot be formed.",blocked="not_runnable")
c("inter-words-distance-to-group",NOT,"not reproduced on the adopted reading, by a narrow margin.","The mean distance is 12.2 mm to the group peak found here and just under the lower limit of 13.7 mm to the printed one, against 15.2 +/- 1.5. The outcome rests on the mask: 22 of 24 readings, and the 45 subjects with responses, reproduce the claim. Individual distances span 5.7 to 23.8 mm (paper 5.7 to 23.9).",None,[AD],True)
c("inter-objects-all-have-peak",REP,"reproduced, on the adopted reading.","The lowest peak over 49 subjects is Z = 3.20 (sub-28), above the 2.43 allowed. The mean is 8.1 and the SD 2.5 (paper 7.1 and 2.4). 22 of 24 readings agree; in the other two one peak is at 2.38.",3.20,[AD],True)
c("inter-objects-peak-anatomy",PAR,"partially reproduced, with another atlas than the paper's labels.","46 of 49 peaks are in lateral occipital cortex and 3 in fusiform cortex (42.2 and 2.8 per 45), against 26 and 19. Most peaks are lateral occipital, as claimed, but far more than in the paper. The atlas's border between the two regions may differ from the authors'. All 24 readings give 2 or 3 fusiform peaks.",[42.2,2.8],["Assumed that the Harvard-Oxford atlas, fitted to each subject's scan, can stand in for labels by eye or by FreeSurfer (reading b). FreeSurfer is not a Python package and could not be run here. Its lateral occipital region is the inferior division of the atlas's lateral occipital cortex."],True)
c("inter-objects-distance-to-group",PAR,"partially reproduced, on the adopted reading.","The mean distance is 10.8 mm to the group peak found here and 10.5 mm to the printed one, against 9.2 +/- 1.0. It is smaller than for words under the same readings (12.2 and 13.7 mm). With 2 mm voxels the mean is 9.6 to 10.4 mm and all 12 readings reproduce the claim.",None,[AD],True)
c("intra-peak-distance",PAR,"partially reproduced, on the adopted reading.","The run peaks are 8.7 mm apart for words (7.4 +/- 0.74) and 7.5 mm for objects (8.3 +/- 0.83, so within tolerance). 17 of 24 readings reproduce both.",[8.67,7.51],[AD],True)
c("intra-peaks-same-place",PAR,"partially reproduced, on the adopted reading.","Per 45 subjects, 15.6 for words and 16.5 for objects have run peaks within 3 mm on each axis (reading b), against 17 +/- 1.7 and 11 +/- 1.1. By distance (reading a) the counts are 9.2 and 8.3. The readings divide: 6 reproduce the claim, 12 do so in part and 6 do not.",[15.6,16.5],[AD],True)
c("intra-peaks-far-apart",PAR,"partially reproduced, on the adopted reading.","Per 45 subjects, 12.9 for words and 8.3 for objects have run peaks more than 12 mm apart, against 12 +/- 1.2 for each. 5 of 24 readings reproduce the claim, 15 do so in part and 4 do not.",[12.9,8.3],[AD],True)
M6="Assumed that a subject lacks activation when neither run has an active voxel (M6 reading a), which is when the ratio is undefined. The other reading is shown."
c("fig3a-overlap-lowest-threshold",PAR,"partially reproduced.","At Z > 1.64 the mean ratio is 0.699 for words, within 0.64 +/- 0.059 by a hair, and 0.741 for objects, above 0.60 +/- 0.078. Both are the highest of their five. The regions differ by 0.04 or less at every threshold. All readings give this outcome.",[0.699,0.741])
c("fig3a-overlap-falls-with-threshold",REP,"reproduced, on an assumption about who is excluded.","The mean ratio falls at every step, from 0.699 to 0.271 for words and from 0.741 to 0.286 for objects. This holds in all 24 readings when subjects without activation in either run are excluded. When those without it in one run are excluded too, 18 of 24 readings have a rise at one step for one region.",None,[M6,AD],True)
c("fig3a-overlap-highest-thresholds",REP,"reproduced, on an assumption about who is excluded.","Averaged over regions the ratio is 0.396 at Z > 4 (0.30 +/- 0.098, so just inside) and 0.278 at Z > 5 (0.21 +/- 0.098). All 24 readings agree when subjects without activation in either run are excluded. When those without it in one run are excluded too, the ratios are 0.448 and 0.369 and the claim is not reproduced.",[0.396,0.278],["The paper does not say which region the two values are for. The mean of the two regions is recorded.",M6,AD],True)
c("froi-missing-at-highest-threshold",PAR,"partially reproduced.","No voxel exceeds Z 5 in either run in 2.8 of 45 subjects for words and 12.9 for objects. In at least one run it is 13.8 and 20.2. The paper has 8 and 18, between the two readings. More subjects lack a region for objects than for words, and none does at Z > 1.64. All 24 readings give this outcome.",[2.8,12.9])
c("fig4-fewer-and-separate-voxels",REP,"reproduced.","From Z > 1.64 to Z > 5 the voxels active per run fall to 12% for words and 15% for objects. In subjects active in both runs, the share of the smaller run's voxels common to both falls from 0.91 to 0.71 and from 0.93 to 0.63, and the centers of the two runs' voxels move apart, from 1.8 to 4.0 mm and from 1.5 to 5.5 mm. Both measures give this under all 24 readings.",None,["The paper shows this in two subjects it does not name. It is judged over all subjects, with the criterion's two measures, neither of them the paper's own."])
c("fig3b-contiguous-lowest-threshold",REP,"reproduced.","The mean ratio of the contiguous region at Z > 1.64 is 0.434 for words (0.50 +/- 0.098) and 0.518 for objects (0.45 +/- 0.098), each the highest of its five. All readings of the masks, of the exclusion and of the contiguous region agree.",[0.434,0.518])
c("fig3b-contiguous-highest-threshold",REP,"reproduced, on the adopted reading.","At Z > 5 the ratio of the contiguous region is 0.172 for words (0.27 +/- 0.098, so at the limit) and 0.231 for objects (0.21 +/- 0.118), both below their values at Z > 1.64. 36 of 48 readings of masks and exclusion agree. The value for words is so close to the limit that some readings of the contiguous region put it just outside.",[0.172,0.231],[M6,"Assumed that the cluster is formed first and then cut at 9 mm, inside the mask, with 26 neighbours (M7). The paper leaves these open. All eight readings are shown.",AD],True)
c("fig3b-similar-to-fig3a",PAR,"partially reproduced.","Both methods have their highest ratio at Z > 1.64 and a lower one at Z > 5 in both regions, so they agree in quality. They differ by 0.265 for words and 0.223 for objects at Z > 1.64, more than the 0.165 allowed, and by 0.099 and 0.055 at Z > 5. All readings give this outcome.",None)
c("active-voxels-threshold-effect",REP,"reproduced.","Threshold has F(4,192) = 459.0 for words and 293.4 for objects, with p of 1.3e-80 or less. Every reading gives p below 1e-68. The number of voxels cannot rise with the threshold, so this result was to be expected.")
c("active-voxels-no-run-effect",REP,"reproduced, on an assumption about run order.","Run has p = 0.196 for words and 0.832 for objects, and Run by Threshold p = 0.501 and 0.155. No reading gives a p below 0.096. For words run 2 has fewer active voxels at every threshold (303 fewer of about 2900 at Z > 2.33), for objects the sign varies.",None,[RUNQ],True)
SUM_H={REP:"Reproduced",PAR:"Partially reproduced",NOT:"Not reproduced",BLK:"Blocked, not runnable"}
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
rows="\n".join(f"| {k} | {SUM_H[v['out']]}{' (assumption)' if v['assumed'] else ''} |" for k,v in C.items())
R={k:[v["head"][0].upper()+v["head"][1:],v["text"]] for k,v in C.items()}
R["SUMMARY"]=f'''## Summary

| Claim | Outcome |
|---|---|
{rows}

{FAIL}

**How this differs from the paper.** FSL 4.0 is replaced by its algorithms written in Python and by ANTs. All 49 subjects are used where the paper had 45. The filter, voxel size,
mask outline and grey matter image are not in the paper; 24 combinations were run, and where they disagree the outcome rests on the one adopted at the start. Group Z values
are 0.7 to 1.7 higher here than printed.

**What was found about the dataset.** Three of four condition labels are on the wrong condition. The events of the two runs are exchanged in sub-42 and sub-49. sub-21 has
sub-16's T1 scan. sub-43's events files hold two overlapping passes and no responses, and sub-41's second one is cut off. Two BOLD files are damaged. Run numbers follow the stimulus list, so the order of acquisition
is unknown. The files do not say which 45 of the 49 subjects the paper used.'''.replace("**How this differs from the paper.**","How this differs from the paper:").replace("**What was found about the dataset.**","What was found about the dataset:")
json.dump(R,open(W+"/R.json","w"))
NB="reproduce_duncan_2009.ipynb"
outs=[]
for k,v in C.items():
    o={"claim":k,"outcome":v["out"]}
    if v["blocked"]: o["blocked_by"]=v["blocked"]
    o.update(notebook=NB,output="claim:"+k)
    if v["meas"] is not None: o["measured"]=v["meas"]
    if v["assumed"]: o["assumed"]=True
    o["notes"]=v["text"]
    if v["dev"]: o["deviations"]=v["dev"]
    outs.append(o)
b=next(o for o in outs if o["claim"]=="inter-words-peak-anatomy")
b["notes"]="The criterion asks for each peak's place by eye or by an automatic sulcal and gyral labelling such as FreeSurfer's. A notebook that computes every result cannot label by eye. FreeSurfer is not a Python package, cannot be locked in the entry's environment and needs hours per scan. The volume version of its Destrieux atlas (NITRC) was tried and is served only behind a page that turns programs away. "+b["text"] if "text" in b else "The criterion asks for each peak's place by eye or by an automatic sulcal and gyral labelling such as FreeSurfer's. A notebook that computes every result cannot label by eye. FreeSurfer is not a Python package, cannot be locked in the entry's environment and needs hours per scan. The volume version of its Destrieux atlas (NITRC) was tried and is served only behind a page that turns programs away. "+C["inter-words-peak-anatomy"]["text"]
for k,q in {
 "group-ventral-objects-words-equal":"Question for the authors: what test gave no significant difference, and where in the region?",
 "inter-words-distance-to-group":"Question for the authors: what was the drawn outline of the ventral mask, and which image was segmented for grey matter? Methods, Regions-of-interest, gives only its limits and the 20% rule.",
 "fig3a-overlap-highest-thresholds":"Question for the authors: was a subject excluded at a threshold when one run lacked active voxels, or only when both did? The legend of Figure 3 says only that subjects were excluded \"due to lack of activation at that threshold\".",
 "behav-dprime-category":"Question for the authors: how were hit and false alarm rates of 0 and 1 treated before d' was computed?",
 "active-voxels-no-run-effect":"Question for the authors: were the lists counterbalanced over runs, and which run did each subject do first?"}.items():
    o=next(o for o in outs if o["claim"]==k); o["notes"]+=" "+q
for o in outs:
    if o.get("assumed") and "Question for the authors" not in o["notes"]:
        o["notes"]+={"behav-dprime-no-run-effect":" The questions of rates of 0 and 1 and of run order are put to the authors in the findings.","behav-rt-no-run-effect":" The question of run order is put to the authors in the findings.","inter-objects-peak-anatomy":" The authors are asked in the findings how the peaks were labelled."}.get(o["claim"]," The open details of the method are put to the authors in the findings.")
def f(kind,st,about=None,sev=None,tag=None):
    d={"kind":kind}
    if about: d["about"]=about
    if sev: d["severity"]=sev
    d["statement"]=st
    if tag: d.update(notebook=NB,output=tag)
    return d
F=[
f("metadata_error","In every events file with stimulus names, three of the four trial_type labels are on the wrong condition. Trials labelled Objects (code 2) show consonant strings, those labelled Scrambled objects (code 3) show names of objects, and those labelled Consonant strings (code 4) show scrambled pictures (scram_1 and so on). Words are right. Hit rates agree with the stimuli; the condition with the low rate that the paper reports for scrambled objects is code 4. An analysis that uses trial_type gets the wrong contrasts.",None,"critical","finding-condition-labels"),
f("metadata_error","In sub-42 and sub-49 the events files of runs 1 and 2 are exchanged with respect to the images. Each run's images are explained about twice as well by the other run's events (0.51 to 0.59 of the variance of the best voxels, against 0.23 to 0.34). In the other 47 subjects both runs fit their own events best.",None,"critical","finding-swapped-runs"),
f("metadata_error","sub-16 and sub-21 have the same T1 file (same MD5). It fits sub-16's functional images. It fits sub-21's hardly better than its own mirror image does (mutual information 0.109 against 0.102; the ratio is 1.33 or more in every other subject). sub-21's own scan is missing.",None,"critical","finding-shared-t1"),
f("format_error","sub-43's two events files hold 768 rows each, two overlapping passes of the list with onsets from -75.1 to 815.7 s, and have no stimulus or response columns. sub-41's run 2 events file stops after 339 of 384 trials in the middle of a word.",None,"major","finding-broken-events"),
f("format_error","The BOLD files of sub-13 run 1 and sub-18 run 2 fail their gzip checksum, so common readers refuse them, although they match the archive's own checksums. In sub-13 run 1, 13 voxel values at volumes near 133 are impossible (-32767 to 30720). In sub-18 run 2 the damage could not be located.",None,"major","finding-corrupt-files"),
f("metadata_insufficient","Run 1 has the same stimulus list in the same order in all 48 subjects with stimulus names, and run 2 the other. The paper says half of the subjects saw the first list in run 2. Either the runs are numbered by list or the lists were not counterbalanced. No file gives acquisition times, so effects of run order cannot be told from effects of the list.",None,"major","finding-run-order"),
f("metadata_insufficient","The dataset holds 49 subjects and the paper reports 45, and nothing says which 45. There is no participants.tsv, so age and sex are missing. 45 subjects have responses in both runs, where the paper has 39 with usable ones. sub-09 has none, sub-03 and sub-29 none in run 2, and sub-43 no response columns.",None,"minor","finding-responses"),
f("metadata_insufficient","The events columns named 0, 1, 2 and 3 have no description. Their values show that they are the stimulus, the condition code, the key pressed and the reaction time in ms. Runs have 163 to 166 volumes, where the paper says 164.",None,"minor","finding-condition-labels"),
f("methods_unavailable","The paper does not give the high-pass filter, the voxel size in standard space, the outline of the two masks beyond their limits, or the image segmented for the 20% grey matter rule. Outcomes of ten or so claims depend on them. Question for the authors: what were they?"),
f("methods_unavailable","The paper does not say how hit and false alarm rates of 0 and 1 were treated before d' was computed. The two usual corrections cannot give the d' of Table 1. Question for the authors: which treatment was used?"),
f("methods_unavailable","It is not clear when a subject was excluded for lack of activation (Figure 3 legend), when one run or when both runs had no active voxel. The mean ratios at Z > 4 and Z > 5 match the paper under the second and not under the first. Nor are the details of the contiguous region given (cut before or after clustering, inside the mask or not, which neighbours). Question for the authors: what was done?"),
f("methods_unavailable","The paper does not name the test, or the place in the region, for the statement that objects and words do not differ in ventral cortex. Here they do not differ at the group peaks but do on average over the mask. Question for the authors: what was tested?"),
f("methods_unavailable","The paper does not say how each peak was assigned to a sulcus or gyrus of the subject's scan, or where lateral occipital cortex was taken to end and posterior fusiform cortex to begin. Question for the authors: were the labels made by eye, and by what rule?"),
f("paper_inconsistency","The paper says that subjects viewed fixation for 16 s between blocks. The recorded onsets have four blocks back to back and then about 16 s of fixation, which is the only timing that fits the printed run length."),
]
T="https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_"
rec=dict(schema_version=3,id="duncan-2009-01",datasets=[dict(archive="openneuro",id="ds000107",version="00001",doi="10.18112/openneuro.ds000107.v00001",relation="primary")],paper="doi:10.1016/j.neuroimage.2009.03.014",date="2026-12-30",entry="duncan-2009",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52802362490")),
 inputs=[dict(what="FSL's MNI-152 template at 1 mm (whole head and brain mask), the standard space the paper names.",source=T+"res-01_T1w.nii.gz, version id NzW5B7UVDfPGGb6xHTgg0YYfCMzuvusS, and "+T+"res-01_desc-brain_mask.nii.gz, version id NrTjeufazpyuZm_OD1NIUQeWkaVWM4hr"),
 dict(what="Harvard-Oxford cortical atlas on that template, for the gyri named in the mask description, the labels of the object peaks and the extent of the objects over words cluster.",source=T+"res-01_atlas-HOCPA_desc-th0_dseg.nii.gz, version id oRHEgz_dcZG2deHa4iM8SKR4J8vlI.J6")],
 outcomes=outs,findings=F)
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a:True
D.add_representer(str,lambda d,s:d.represent_scalar("tag:yaml.org,2002:str",s))
open("attempts/duncan-2009-01.yaml","w").write(yaml.dump(rec,Dumper=D,sort_keys=False,width=100,allow_unicode=True))
ent=dict(schema_version=1,name="duncan-2009",type="reproduction",title="Consistency of word and object localisers between two fMRI runs (Duncan et al. 2009)",
 description="Tests the findings of Duncan, Pattamadilok, Knierim and Devlin (2009) on OPENNEURO:ds000107, two one-back localiser runs in 49 subjects. From the raw images it computes group and individual activation for words and objects in left occipito-temporal cortex, how far individual peaks lie from the group's and from each other, and how much the active voxels of the two runs overlap at five thresholds, with the behaviour in the task.",
 license="Apache-2.0",notebooks=[dict(path=NB,title="Reproducing Duncan et al. (2009) from OPENNEURO:ds000107",runtime_minutes=30)],helpers=["localiser.py"],
 related=[dict(id="openneuro:ds000107/00001",relation="uses_data"),dict(id="doi:10.1016/j.neuroimage.2009.03.014",relation="reproduces")])
open("entries/duncan-2009/entry.yaml","w").write(yaml.dump(ent,Dumper=D,sort_keys=False,width=100))
open("entries/duncan-2009/README.md","w").write(f'''# Duncan, Pattamadilok, Knierim & Devlin (2009) from OPENNEURO:ds000107

Tests the findings of [Duncan et al. (2009)](https://doi.org/10.1016/j.neuroimage.2009.03.014) on
[OPENNEURO:ds000107](https://openneuro.org/datasets/ds000107/versions/00001), snapshot 00001: two runs of a
one-back localiser with words, consonant strings, objects and scrambled objects, in 49 subjects.

| Claim | Outcome |
|---|---|
{rows}

"Assumption" marks an outcome that rests on a detail the paper leaves open. {FAIL}

Checks made on the data: trial and target counts, block timing, the events' clock against the images, each
run against the other run's events, left and right, duplicate recordings, file checksums, alignment of the two
runs, and the first level on simulated noise. The problems found are in the attempt record,
[`attempts/duncan-2009-01.yaml`](../../attempts/duncan-2009-01.yaml), with the reasons and the differences from the
paper's method. Anyone who uses this dataset should know that the `trial_type` labels are wrong for three of the four conditions.

- `reproduce_duncan_2009.ipynb`: the analysis. It takes about 30 minutes on four cores, most of it the
  preprocessing of 98 runs, and about 9 GB of memory.
- `localiser.py`: reading the snapshot, the preprocessing and statistics that replace FSL 4.0, the masks, the
  overlap measures, and the claims' criteria as code.
''')
import collections; print(collections.Counter(v["out"] for v in C.values()),len(C),sum(v["assumed"] for v in C.values()))
E
$W/venv/bin/python $W/rec.py $W && $W/venv/bin/python $W/build.py $W/cells.py $W/R.json && (grep -n "—\|rather" -r entries/duncan-2009 attempts/duncan-2009-01.yaml | cut -c1-200; pip list 2>/dev/null | grep -i "jsonschema\|nbformat\|pyyaml"; python tools/entry.py lock entries/duncan-2009; python tools/entry.py check entries/duncan-2009); date -u
```

```
Wed Dec 30 19:32:08 UTC 2026
Counter({'reproduced': 17, 'partially_reproduced': 13, 'blocked': 1, 'not_reproduced': 1}) 32 17
fastjsonschema            2.22.3
jsonschema                4.26.0
jsonschema-specifications 2025.9.1
nbformat                  5.11.1
PyYAML                    6.0.5
wrote duncan-2009/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Wed Dec 30 19:32:27 UTC 2026
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (automated workflow prompt) asked me to be the **author of a reproduction attempt** in the reproduction registry at ` paper `doi:10.1016/j.neuroimage.2009.03.014` ("Consistency and variability in functional localisers", Duncan et al. 2009), dataset OPENNEURO:ds000107 snapshot 00001 (DOI 10.18112/openneuro.ds000107.v00001). Follow `docs/protocol.md` (version `pilot-20`) exactly: Author steps 1 to 5, then step 6 `python tools/entry.py handover entries/<name>`. The claims file `claims/duncan-2009.yaml` binds (do not change statement, expected values, criterion). Final message is a concise report (format in section 7).

Constraints stated by the user (verbatim where they matter):
- "do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough" (only entries/fouke-2025, claims/fouke-2025.yaml, attempts/fouke-2025-01.yaml are allowed as format examples)
- "Read the files of the pinned snapshot ... anonymously"; "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot."
- "Do not verify your own work." "Do not commit or push: the workflow commits your changes."
- "never choose a claim's method silently"; take from paper with citation, else run every reading, adopt best supported as stated assumption or block; record question for paper's authors. "Ask a reader only when you believe the claims file misreads the paper."
- Prose: "no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)."
- "Run every command in the foreground and wait for it to finish"; time subset before long commands.
- Time: started 17:27 UTC, stopped 22:27 UTC. "At 21:42 UTC stop analysing and finish" (record untested claims as blocked, write record, run checks). Check `date -u` between steps.
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol "pilot-20"; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52802362490"; date 2026-12-30.

System-level constraints still applying: sandbox is the boundary (no `dangerouslyDisableSandbox` unless sandbox-caused failure); temp files only in `$TMPDIR` (= /tmp/claude-1001); treat user/project info as private and never put it in requests to outside services (generic client name only); use they/them for people whose pronouns are not stated; report outcomes faithfully. A repeated mid-conversation system message asked to make slow commands finish sooner: run independent parts in parallel in one call, keep check scripts to about a minute unless a longer run is needed, still run every check, do not overload the machine, look before deleting things I did not create.

## 2. Key Technical Concepts

FSL 4.0 not pip-installable, so the pipeline is written in Python: rigid realignment (inverse compositional Gauss-Newton), 6 mm smoothing, FILM-style prewhitened GLM (Tukey taper sqrt(T) lags, frequency domain), double gamma HRF, motion covariates, FSL Gaussian-weighted highpass (100 s), ANTs (antspyx) registration, HMRF-EM segmentation (Zhang et al. 2001, FAST's algorithm) after N4, fixed effects over runs, FLAME stage 1, mask readings, consistency ratios M6/M7. 24 readings = filter (hp100, none) x voxel (1, 2 mm) x outline (gyri, box) x grey matter (template, mean, own); plus M6 a/b and 8 M7 readings. ADOPTED reading `MAIN = ("hp100", 1, "gyri", "template")`, M6 (a), M7 (cluster, within mask, 26), chosen from the paper's text before any claim was scored. All 49 subjects used; the variant "45 subjects with responses in both runs" (all but sub-03, 09, 29, 43) is a check on n.

Outside inputs (TemplateFlow bucket, versionId pinned): `tpl-MNI152NLin6Asym_res-01_T1w.nii.gz` NzW5B7UVDfPGGb6xHTgg0YYfCMzuvusS; `..._res-01_desc-brain_mask.nii.gz` NrTjeufazpyuZm_OD1NIUQeWkaVWM4hr; `..._res-01_atlas-HOCPA_desc-th0_dseg.nii.gz` oRHEgz_dcZG2deHa4iM8SKR4J8vlI.J6.

## 3. Files and Code Sections

All new files are mine; nothing pre-existing in the repo was changed, nothing committed.

- `entries/duncan-2009/localiser.py` (helper, complete as far as known): list_files, read_bytes (checksum verified), gunzip (CRC check), read_nifti, read_bold, read_events, realign, film, design, highpass_matrix, clock_profile, register, fit_epi (3 starts, best MI, coverage > 0.85), left_right_check, register_direct, segment, warp_atlas, Template, anatomy, template_events, repair_events, process_run (picks which run's events fit), process_subject (also run_to_run_mm), load_all, fixed_effects, flame1, ols_group, region, consistency, contiguous, READINGS, Study, peaks, MAIN, M7_READINGS, measure, judge, whole_brain, cluster_extent, peak_labels, behaviour, dprime, anova, score. Sets `ANTS_RANDOM_SEED=1` and single threads.
- `entries/duncan-2009/requirements.in`: antspyx, ipykernel, matplotlib, nibabel, numpy, pandas, requests, scipy, statsmodels.
- `entries/duncan-2009/reproduce_duncan_2009.ipynb`: generated by `$TMPDIR/w/build.py` from `$TMPDIR/w/cells.py`. Currently has header, sanity cells, finding cells, one section per claim, but NO Result conclusions and NO summary.
- Dev tools in `/tmp/claude-1001/w` (`W=$TMPDIR/w`), venv `$W/venv` (python 3.13):
  - Build: `$W/venv/bin/python $W/build.py $W/cells.py [results.json]` from the repo root. results.json is `{claim_id: ["reproduced", "sentence(s)"], ..., "SUMMARY": "markdown"}`; it emits `**Result: <R[0]>** <R[1]>` after each claim cell and the SUMMARY cell before the last code cell.
  - Dev run on cached subject pickles (`$W/all/*.pkl`, made with the final helper): `$W/venv/bin/python -W ignore $W/dev.py $W > $W/dev.txt` (about 3 min; saves figures to `$W/fig0.png`, `$W/fig1.png`, not yet looked at). Filtered output in `$W/dev2.txt`.
- Cell tags: `sanity`, `claim:<id>` for all claims (including blocked inter-words-peak-anatomy), findings `finding-condition-labels`, `finding-swapped-runs`, `finding-shared-t1`, `finding-broken-events`, `finding-corrupt-files`, `finding-run-order`, `finding-responses`.
- Still to create: `entries/duncan-2009/entry.yaml` (schema_version 1, name duncan-2009, type reproduction, title, description, license Apache-2.0, notebooks path/title/runtime_minutes about 30, helpers [localiser.py], related `openneuro:ds000107/00001` uses_data and `doi:10.1016/j.neuroimage.2009.03.014` reproduces), `entries/duncan-2009/README.md`, `attempts/duncan-2009-01.yaml` (schema_version 3, id duncan-2009-01, datasets archive openneuro id ds000107 version "00001" doi 10.18112/openneuro.ds000107.v00001 relation primary, paper, date, entry, provenance, inputs, outcomes, findings).

## 4. Errors and fixes

- Slow or fragile ANTs registration: first runs at 1 mm took 2 min; then at coarse levels the EPI-to-T1 fit was 1 to 13 mm off between runs (sub-11 run 2 13 mm in one pass, sub-48 poor in the next). Fixed with full-resolution EPI levels, three starts, brain-coverage requirement and keeping the coarse fit if refinement is worse. Final check: run-to-run error 0.03 to 0.46 mm in all 49.
- ANTs and Atropos were unseeded (mask voxel counts changed between runs). ANTS_RANDOM_SEED fixed registration; Atropos replaced by own deterministic HMRF-EM (identical hashes on repeat for the template and sub-16).
- sub-13 run 1 and sub-18 run 2 raised gzip CRC errors: files damaged as deposited (archive MD5 matches). Now read without the CRC check; 13 impossible values in sub-13 run 1 (volumes 133, 134) repaired from neighbours.
- Notebook `job` function not picklable in dev: moved to `loc.score`.
- NITRC (Destrieux atlas) serves a bot challenge; not bypassed; Harvard-Oxford used in its place.

## 5. Problem Solving: checks run and what they showed

- Synthetic: FLAME1 null SD 1.03, P(Z>1.64) 0.059; realignment recovers known motion to about 0.07 voxel; first-level Z on AR(0.4) noise SD 1.06 to 1.07 without filter, 1.13 to 1.15 with 100 s filter (inflated; report as a deviation).
- Clock: best event shift -1.5 or 0 s in 95 of 98 runs (1.5 twice, -4.5 once, sub-43 run 2). Runs have 163 (2), 164 (9), 165 (43), 166 (44) volumes, paper 164; first image 0.989 to 1.006 of the mean (no pre-steady-state images saved).
- Left/right: EPI fits own T1 better than mirror by ratio 1.33 to 2.04; sub-21 1.07 (foreign T1). Words>consonants left-lateralised (ventral 204 vs 6 voxels, IFG 596 vs 140). No duplicate BOLD runs (max global time course correlation 0.489).
- Full pipeline 1492 s (25 min) with 4 workers; rest of the notebook about 3 min; memory about 2 GB per worker.
- Not run yet: `entry.py lock`, `check`, `all`, `handover`; figures not viewed.

Dataset facts: 49 subjects; paper 45. No participants.tsv. Only other snapshot tag 58054c33cce88d000ca33620 (created three minutes earlier), so 00001 is newest. Blocks run four back to back (one per category), then about 16 s fixation, not fixation between every block as the paper says; 192 stimuli per category and 12.5% targets do match.

Measured values and outcomes (final code, cached pickles), adopted reading:
- behav-accuracy: reproduced, hits 0.833, FA 0.0110 (45 subjects; readings a and b identical).
- behav-dprime-category: reproduced, assumed (rates 0/1 treatment). (a) F(3,132)=156.9 p=2.4e-43, scrambled lowest, words vs objects t(44)=-0.31 p=0.756; (b) p=0.586; (c, constant 0.0058) p=0.967.
- behav-dprime-no-run-effect: reproduced, assumed (treatment, and run 1 came first). Run F=0.041 p=0.841, interaction p=0.813, difference -0.014; all variants p>0.21.
- behav-rt-category: reproduced, F(3,123)=6.50 p=0.00041, 42 subjects (dropped sub-17, 24, 46); scrambled slowest 611 and 608 ms.
- behav-rt-no-run-effect: reproduced, assumed (run order). Run p=0.870, interaction p=0.364, difference -1.0 ms; variant with sub-42/49 renumbered p=0.735, 0.239.
- group-words-ventral-peak: reproduced (-43,-51,-15; Z 8.41), all 24 readings; n45 Z 8.17.
- group-objects-ventral-peak: partially (-39,-48,-19; Z 9.54), all 24; y off by 10 mm, Z too high.
- group-ventral-objects-words-equal: reproduced, assumed (filter). Z 2.67 at objects peak, objects 77.0 vs words 61.5; without filter Z 3.5 to 3.62 gives not_reproduced (12 readings); words peak Z 0.20; mask mean Z 4.60; 36% of mask voxels above 3.09.
- group-objects-lateral-peak: partially (-41,-77,-3; Z 8.67), all 24; only Z-score out.
- group-words-lateral-peak: partially (-35,-89,-5; Z 8.56), all 24; only Z-score out.
- group-lateral-objects-over-words: partially; (a) Z 7.93, (b) 7.105 (tolerance 5.31 to 6.49); 24 readings 7.61 to 8.00 and 6.91 to 7.11; cluster 242 ml covers occipital 63% L, 68% R and inferior temporal 22% L, 40% R.
- words-over-consonants-group-only: reproduced; group Z 5.23 at (-42,-45,-18); 20 of 49 lack an active voxel at 3.09 against 0 for words; R 0.02 vs 0.52. At threshold 5.0, 12 of 24 readings give not_reproduced, so mark assumed (threshold 3.09).
- inter-words-all-have-peak: reproduced, lowest 3.241 (sub-08), all 24 readings; mean 9.0, SD 2.1.
- inter-words-rostrocaudal-spread: partially, assumed; SD 5.21, 6.45, 5.67 (2 readings reproduced).
- inter-words-peak-anatomy: blocked, `not_runnable` (FreeSurfer; by eye cannot be computed; Destrieux volume behind bot page). Gyral labels: TOF 19, ITG 16, LOC inf 6, occipital fusiform 7, none 1.
- inter-words-distance-to-group: not_reproduced, assumed; (a) 12.2, (b) 13.7 (just below the 13.7 bound); 22 of 24 readings reproduced; SD 4.2; range 5.7 to 23.8 (paper 5.7 to 23.9).
- inter-objects-all-have-peak: reproduced, assumed; lowest 3.196 (2 readings 2.378, partial); mean 8.1, SD 2.5.
- inter-objects-peak-anatomy: partially, assumed (Harvard-Oxford for FreeSurfer); 46 lateral occipital, 3 fusiform; scaled 42.2 and 2.8.
- inter-objects-distance-to-group: partially, assumed; 10.8 and 10.5, below words 12.2 and 13.7 (12 readings, 2 mm voxels, reproduced).
- intra-peak-distance: partially, assumed; 8.67 and 7.51 mm (17 readings reproduced).
- intra-peaks-same-place: partially, assumed; (a) 9.2, 8.3; (b) 15.6, 16.5 per 45.
- intra-peaks-far-apart: partially, assumed; 12.9, 8.3 per 45.
- fig3a-overlap-lowest-threshold: partially, all 48; 0.699, 0.741 (objects too high).
- fig3a-overlap-falls-with-threshold: reproduced, assumed (M6: 18 of 48 partial); words 0.699, 0.619, 0.519, 0.406, 0.271; objects 0.741, 0.635, 0.523, 0.386, 0.286.
- fig3a-overlap-highest-thresholds: reproduced, assumed (M6b gives not_reproduced 0.448, 0.369); 0.396, 0.278.
- froi-missing-at-highest-threshold: partially, all; (a) 2.8, 12.9; (b) 13.8, 20.2 per 45; none missing at 1.64.
- fig4-fewer-and-separate-voxels: reproduced in all; (a) share 0.91 to 0.71 words, 0.93 to 0.63 objects; (b) distance 1.8 to 4.0, 1.54 to 5.48 mm; active voxels at Z>5 12% and 15% of those at 1.64; 34 and 27 subjects.
- fig3b-contiguous-lowest-threshold: reproduced in all; 0.434, 0.518.
- fig3b-contiguous-highest-threshold: reproduced, assumed; 0.172, 0.231 (words exactly at the tolerance edge; 5 other M7 readings under M6a give partial at 0.172, plus 12 M6b readings partial).
- fig3b-similar-to-fig3a: partially in all; differences 0.265, 0.099, 0.223, 0.055 (limit 0.165; qualitative part holds).
- active-voxels-threshold-effect: reproduced; words F(4,192)=459.0, objects 293.4, p<1e-69 in all readings.
- active-voxels-no-run-effect: reproduced, assumed (run order); words Run F(1,48)=1.72 p=0.196, interaction p=0.501; objects p=0.832, 0.155; smallest p over readings 0.096.

Findings to record (about data unless stated):
1. metadata_error, critical: trial_type labels wrong for codes 2, 3, 4 (consonants called Objects, objects called Scrambled objects, scrambled called Consonant strings) in all files; hit rate 0.615 for code 4 confirms. `finding-condition-labels`
2. metadata_error, critical: sub-42 and sub-49 events swapped between runs relative to images (0.23 vs 0.55, 0.28 vs 0.51, 0.30 vs 0.59, 0.34 vs 0.54); other 94 runs fit their own. `finding-swapped-runs`
3. metadata_error, critical: sub-16 and sub-21 share one T1, which fits sub-16 (MI 0.240 vs 0.135 mirror) and not sub-21 (0.109 vs 0.102); sub-21's scan missing. `finding-shared-t1`
4. format_error or metadata_error, major: sub-43 events hold two overlapping passes (768 rows), no items or responses; sub-41 run 2 cut at trial 339. `finding-broken-events`
5. format_error, major: sub-13 run 1 and sub-18 run 2 BOLD fail gzip CRC. `finding-corrupt-files`
6. metadata_insufficient, major: every run 1 holds the same list, against the paper's 50% counterbalancing; no acquisition times, so run order cannot be established. `finding-run-order`
7. data_missing: no responses in sub-03 run 2, sub-09 both, sub-29 run 2, sub-43; 45 with responses in both runs, paper 39 (minor or major). `finding-responses`
8. minor: 49 subjects against 45, no participants.tsv, 163 to 166 volumes against 164, response column names 0 to 3 undescribed.
9. about paper: methods_unavailable (questions for authors: high-pass filter, voxel size, drawn mask outline, image segmented, who counts as lacking activation, treatment of rates 0/1, which 45 subjects, M7 cluster order, where O>W Z was read, words anatomy labelling); paper_inconsistency (fixation between every block does not fit the recorded timing or run length; Abstract "less than 25%" against 0.30).

No questions for a reader so far.

## 6. All user messages

- One user message: the full task prompt summarised in section 1 (author role, target, reading rules, steps, provenance, prose rules, report format, time limits). It was accompanied by git status and attribution reminders (attribution only matters for commits, which I must not make). No later user messages.

## 7. Pending Tasks

1. Minor text fixes in `$W/cells.py`: the "Sides" sentence should say sub-21 fits barely better than its mirror (ratio 1.07, others 1.33 or more); the statement that direct registration differs by a few mm came from preparatory tests not run in the notebook (say so; it also failed badly on sub-29 in one test); print the distances for inter-words-distance-to-group with more decimals; ADOPTED/values text fine.
2. View `$W/fig0.png` and `$W/fig1.png` for layout problems.
3. Write `$W/results.json` with a Result per claim and a SUMMARY (table of all claims and outcomes, differences from the paper's method, dataset findings, and the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."); rebuild the notebook.
4. Write entry.yaml, README.md (same sentence, which checks were made), attempts/duncan-2009-01.yaml (every claim, measured values, deviations citing passages, assumed flags, findings with severity, notebook and output tag; inputs).
5. `python tools/entry.py lock entries/duncan-2009`, then `python tools/entry.py all entries/duncan-2009` (about 30 min), compare the executed copy in `executed/duncan-2009/` with the stated numbers, fix differences, then `python tools/entry.py handover entries/duncan-2009`. Check the prose for em dashes, "rather", stray bold and ": " in YAML scalars.
6. Final report: (1) outcome per claim table; (2) dataset findings, assumptions, questions for the paper's authors, reader questions if any; (3) numbered protocol points that were unclear, wrong or missing with what I did (e.g. software not installable such as FSL; many crossed readings with outcomes on tolerance edges; `data: dataset` when a template is needed; criteria without a partial grade such as distance-to-group; which subset when n differs; tool-sourced randomness); (4) runtime and failures. Be concise.

## 8. Current Work

I had just finished the dev execution of the whole notebook on pickles made with the final helper: all cells ran without error, and I read all the outputs listed above. Last clock check 19:27 UTC, about 5 minutes before this point, so roughly two hours remain before the 21:42 stop.

## 9. Optional Next Step

Do pending items 1 to 4 (text fixes, figures, results.json, rebuild, entry.yaml, README, attempt record), then lock and run, in line with the user's "Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`" and "then run `python tools/entry.py handover entries/<name>` (step 6)". Start with `date -u`, and start the full run by about 20:45 so that a rerun still fits.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec718e44-a06a-42cb-8dde-04c7366ea5db.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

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
cd  W=$TMPDIR/w; wc $W/dev2.txt $W/dev.txt; cut -c1-420 $W/dev2.txt
```

```
<persisted-output>
Output too large (38.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec718e44-a06a-42cb-8dde-04c7366ea5db/tool-results/bf7h34yig.txt

Preview (first 2KB):
   604   4956  39569 /tmp/claude-1001/w/dev2.txt
   852   5452  61808 /tmp/claude-1001/w/dev.txt
  1456  10408 101377 total

===== None c001
49 subjects from ds000107, snapshot 00001, in 0.0 min
[1.3s]

===== ['sanity'] c003
Files: {'CHANGES': 1, 'README': 1, 'dataset_description.json': 1, '.gitattributes': 1, 'task-onebacktask_bold.json': 1, 'bold.nii.gz': 98, 'events.tsv': 98, 'T1w.nii.gz': 49, '.datalad/.gitattributes': 1, '.datalad/config': 1}

Trials per condition (named from the stimuli) and run, mean over the 48 subjects with stimulus names:
run            1      2
condition              
consonants  96.0  95.67
objects     96.0  95.73
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "pilot-20" docs/protocol.md | head; grep -n "^#" docs/protocol.md; git status --short; python - <<'E'
import json
nb=json.load(open("entries/duncan-2009/reproduce_duncan_2009.ipynb"))
for i,c in enumerate(nb["cells"]):
    if c["cell_type"]=="markdown": print(i,"".join(c["source"])[:1500]);print()
E
```

```
3:Version: `pilot-20`. Record this version in the attempt's provenance.
618:  Attempts made before `pilot-20` could also record a check that passed, as
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 398,675p docs/protocol.md
```

```
### 3. Write the entry

An entry is a directory `entries/<paper>/` holding
`entry.yaml`, `requirements.in`, one or more notebooks, and usually a helper
module.

- **Stream the data** from the archive, at a pinned version of the dataset
  ([archives.md](archives.md)). Do not download files to disk or read local
  paths.
- **Compute every result from the data.** No embedded numbers, arrays or
  images, and no figures read from files.
- **Take every random seed from the claim.** Do not choose one. The seed of a
  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
  second generator for the same claim adds 1 to the seed, a third adds 2. Two
  attempts on a claim then start from the same seed, and each claim's section
  has its own generator, so that adding a cell earlier does not change its
  numbers. Never make a generator without a seed.
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
[... 258 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; sed -n 60,330p $W/dev2.txt | cut -c1-330
```

```
sub-20     165     166        0.999            2.474      0.172        0.126          0.939            0.257       0.447          0.0          0.0
sub-21     165     166        0.996            0.383      0.109        0.102          0.953            0.178       0.443         -1.5         -1.5
sub-22     165     166        0.999            0.724      0.165        0.106          0.950            0.192       0.501         -1.5         -1.5
sub-23     165     166        0.989            0.859      0.161        0.098          0.953            0.148       0.432          0.0          0.0
sub-24     165     166        0.998            0.396      0.146        0.089          0.951            0.148       0.449          0.0          0.0
sub-25     165     166        0.995            1.396      0.196        0.118          0.945            0.105       0.399          0.0          0.0
sub-26     165     166        0.998            0.753      0.159        0.103          0.946            0.101       0.444          0.0         -1.5
sub-27     166     165        0.996            0.773      0.215        0.115          0.953            0.219       0.454         -1.5          0.0
sub-28     165     166        1.004            1.186      0.181        0.112          0.954            0.082       0.454         -1.5         -1.5
sub-29     166     165        0.999            1.478      0.159        0.099          0.945            0.263       0.463         -1.5         -1.5
sub-30     165     166        1.000            1.143      0.236        0.149          0.943            0.085       0.463          1.5          0.0
sub-31     166     165        0.999            0.380      0.216        0.106          0.928            0.193       0.437          0.0          0.0
sub-32     166     165        0.999            0.299      0.196        0.122          0.944            0.234       0.438         -1.5         -1.5
sub-33     165     166        0.996            1.376      0.195        0.126          0.9
[... 257 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; sed -n 331,604p $W/dev2.txt | cut -c1-330; grep -n -i "d'\|0/1\|rates of" claims/duncan-2009.yaml | cut -c1-400
```

```
filter hp100, cluster above Z 3.09 nearest the (a) voxel: {'voxels': 30265.0, 'ml': 242.12, 'nearest_mm': 1.41, 'left occipital': 0.63, 'right occipital': 0.68, 'left inferior temporal': 0.22, 'right inferior temporal': 0.4}
filter hp100, cluster above Z 3.09 nearest the (b) voxel: {'voxels': 30265.0, 'ml': 242.12, 'nearest_mm': 1.73, 'left occipital': 0.63, 'right occipital': 0.68, 'left inferior temporal': 0.22, 'right inferior temporal': 0.4}
[12.2s]

===== ['claim:words-over-consonants-group-only'] c049
group peak in the ventral mask: Z = 5.23 at [-42 -45 -18]
 threshold  group active  subjects without, words>consonants  subjects without, words>fixation  reading (a) holds  R words>consonants  reading (b) holds    outcome
      1.64          True                                   1                                 0               True                0.10               True reproduced
      2.30          True                                  14                                 0               True                0.05               True reproduced
      3.09          True                                  20                                 0               True                0.02               True reproduced
      4.00          True                                  39                                 1              False                0.00               True reproduced
      5.00          True                                  46                                 1              False                0.00               True reproduced
R for words > fixation: [0.7  0.62 0.52 0.41 0.27]
Outcomes over the 24 readings, by threshold: {1.64: {'reproduced': 24}, 2.3: {'reproduced': 24}, 3.09: {'reproduced': 24}, 4.0: {'reproduced': 24}, 5.0: {'reproduced': 12, 'not_reproduced': 12}}
[0.0s]

===== ['claim:inter-words-all-have-peak'] c052
Lowest peak Z over subjects
ADOPTED: reproduced [3.241]
  reproduced: 24 readings, values from [3.241] to [3.854]
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; python - $W <<'E'
import sys,re
W=sys.argv[1]
p=W+"/cells.py"; s=open(p).read()
s,n=re.subn(r"\*\*([A-Z][^*\n]{2,60})\*\*",lambda m:m.group(0) if m.group(1).startswith("Result") else m.group(1),s); print("bold removed",n)
open(p,"w").write(s)
p=W+"/rec.py"; s=open(p).read()
def r(a,b,k=1):
    global s
    assert s.count(a)==k,(s.count(a),a); s=s.replace(a,b)
r("Group Z values\nare 0.7 to 1.7 higher","Group Z values\nare 0.7 to 2.0 higher")
r("Outcomes of ten or so claims depend on them.","The outcomes of eight claims depend on them.")
r("The outcome rests on the mask: 22 of 24 readings,","The outcome rests on small choices: 22 of 24 readings,")
r("15 do so in part and 4 do not.","15 do so in part and 4 do not. The 45 subjects with responses (14 and 8) do not either.")
r("[M6,AD],True)","[M6],True)")
r('The mean of the two regions is recorded.",M6,AD]','The mean of the two regions is recorded.",M6]')
r('All eight readings are shown.",AD]','All eight readings are shown."]')
r('The other thresholds are shown.",AD]','The other thresholds are shown."]')
open(p,"w").write(s)
E
$W/venv/bin/python $W/rec.py $W && $W/venv/bin/python $W/build.py $W/cells.py $W/R.json; python tools/entry.py check entries/duncan-2009
python - <<'E'
import json
nb=json.load(open("entries/duncan-2009/reproduce_duncan_2009.ipynb"))
for i,c in enumerate(nb["cells"]):
    s="".join(c["source"])
    if c["cell_type"]=="markdown" and ("—" in s or "rather" in s.lower() or ("**" in s and "**Result" not in s)): print(i,s[:300])
print("".join(nb["cells"][0]["source"])[1400:])
print("".join(nb["cells"][124]["source"])[:300]); print("".join(nb["cells"][125]["source"])[-1700:])
E
date -u; time python tools/entry.py all entries/duncan-2009 2>&1 | tail -30; date -u
```

```
bold removed 11
Counter({'reproduced': 17, 'partially_reproduced': 13, 'blocked': 1, 'not_reproduced': 1}) 32 17
0 error(s)
ntation is the algorithm the paper cites (Zhang et al. 2001). No result rests on a random number;
one seeded generator makes the noise of a check of the first level.

Outside inputs. FSL's MNI-152 template and the Harvard-Oxford atlas, from TemplateFlow's versioned bucket.

Open details. The claims file names readings for the high-pass filter, voxel size, mask outline and grey
matter image (M1, M2, M4). All 24 combinations are run. Where they disagree, one is adopted as an assumption,
chosen from the paper's text before any claim was scored: FSL's default 100 s filter (the analysis was run in
FSL); 1 mm voxels (the paper prints odd peak coordinates, which the 2 mm template does not have); the gyri that the
Methods name (Regions-of-interest); grey matter from a segmentation of the standard template (the masks "were
drawn in standard space"). A subject lacks activation (M6) when neither run has an active voxel, which is when the ratio is undefined.

| Claim | Status |
|---|---|
| Behaviour: behav-accuracy, behav-dprime-category, behav-dprime-no-run-effect, behav-rt-category, behav-rt-no-run-effect | tested |
| Group maps: group-words-ventral-peak, group-objects-ventral-peak, group-ventral-objects-words-equal, group-objects-lateral-peak, group-words-lateral-peak, group-lateral-objects-over-words, words-over-consonants-group-only | tested |
| Between subjects: inter-words-all-have-peak, inter-words-rostrocaudal-spread, inter-words-distance-to-group, inter-objects-all-have-peak, inter-objects-peak-anatomy, inter-objects-distance-to-group | tested |
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; ls executed/duncan-2009; python - $W <<'E'
import json,sys,re,difflib
W=sys.argv[1]
nb=json.load(open("executed/duncan-2009/reproduce_duncan_2009.ipynb"))
new=[];err=0
for c in nb["cells"]:
    if c["cell_type"]!="code": continue
    for o in c["outputs"]:
        if o["output_type"]=="error": err+=1
        if o.get("name")=="stderr": print("STDERR","".join(o["text"])[:300])
        t="".join(o.get("text",[])) or "".join(o.get("data",{}).get("text/plain",[]))
        new+=t.splitlines()
print("errors",err)
old=[l for l in open(W+"/dev.txt").read().splitlines() if not re.match(r"^\[[\d.]+s\]$|^=====",l)]
print(len(old),len(new))
for l in difflib.unified_diff([x.rstrip() for x in old if x.strip()],[x.rstrip() for x in new if x.strip()],lineterm="",n=0): print(l[:260])
E
grep -n "stamp\|runtime_minutes" tools/entry.py | head -20
```

```
reproduce_duncan_2009.ipynb
result.json
STDERR /tmp/claude-1001/ipykernel_37/1941741859.py:5: Pandas4Warning: Setting a new column on a DataFrame with a MultiIndex using a key that is not a full-length tuple is deprecated and will raise in a future version. Use a full-length tuple key instead.
  table["ventral minus lateral"] = table[("ventral",
errors 0
758 715
--- 
+++ 
@@ -1 +1 @@
-49 subjects from ds000107, snapshot 00001, in 0.0 min
+49 subjects from ds000107, snapshot 00001, in 32.9 min
@@ -276,2 +276,2 @@
-ADOPTED: not_reproduced [12.2, 13.7]
-  not_reproduced: 2 readings, values from [12.2, 13.7] to [12.5, 13.7]
+ADOPTED: not_reproduced [12.17, 13.7 ]
+  not_reproduced: 2 readings, values from [12.17, 13.68] to [12.53, 13.7 ]
@@ -279,2 +279,2 @@
-  reproduced: 22 readings, values from [12.2, 13.7] to [15.1, 16.5]
-  45 subjects with responses: reproduced [12.7, 13.8]
+  reproduced: 22 readings, values from [12.23, 13.72] to [15.13, 16.51]
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -A28 "def entry_hash" tools/entry.py; grep -n "ventral minus lateral" -B6 $TMPDIR/w/cells.py; python - <<'E'
import json,base64,os
nb=json.load(open("executed/duncan-2009/reproduce_duncan_2009.ipynb"));k=0
for c in nb["cells"]:
    for o in c.get("outputs",[]):
        p=o.get("data",{}).get("image/png")
        if p: open(f"{os.environ['TMPDIR']}/w/ex{k}.png","wb").write(base64.b64decode(p));k+=1
print(k)
E
```

```
601:def entry_hash(entry_dir: Path) -> str:
602-    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
603-    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
604-    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
605-    import hashlib
606-    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
607-    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
608-        rel = path.relative_to(entry_dir)
609-        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
610-            continue
611-        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
612-    return h.hexdigest()
613-
614-
615-def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
616-    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
617-    the run left it, each within the time limit asked for now, and not older than REUSE_DAYS. Else None."""
618-    try:
619-        stamp = json.loads((output_dir / STAMP).read_text())
620-        entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; mkdir -p $W/run1 && cp executed/duncan-2009/reproduce_duncan_2009.ipynb $W/run1/
sed -i 's/table\["ventral minus lateral"\] = /table[("ventral minus lateral", "")] = /' $W/cells.py
sed -i 's/runtime_minutes=30/runtime_minutes=36/; s/It takes about 30 minutes on four cores/It takes about 36 minutes on four cores/' $W/rec.py
sed -i 's/\[round(d, 2) for d in dw\]/[round(d, 3) for d in dw]/' entries/duncan-2009/localiser.py; grep -c "round(d, 3) for d in dw" entries/duncan-2009/localiser.py
grep -n "30 min\|25 min\|about .* minutes" $W/cells.py entries/duncan-2009/localiser.py
$W/venv/bin/python -W error -c "
import pandas as pd
t=pd.DataFrame({('v','mean'):[1.],('l','mean'):[2.]}); t[('d','')]=t[('v','mean')]-t[('l','mean')]; print(t)"
# keep the fields added by lock
$W/venv/bin/python $W/rec.py $W && $W/venv/bin/python $W/build.py $W/cells.py $W/R.json
cat entries/duncan-2009/entry.yaml; git status --short entries
python tools/entry.py lock entries/duncan-2009; grep python entries/duncan-2009/entry.yaml
python tools/entry.py all entries/duncan-2009 2>&1 | tail; date -u
```

```
1
     v    l    d
  mean mean     
0  1.0  2.0 -1.0
Counter({'reproduced': 17, 'partially_reproduced': 13, 'blocked': 1, 'not_reproduced': 1}) 32 17
schema_version: 1
name: duncan-2009
type: reproduction
title: Consistency of word and object localisers between two fMRI runs (Duncan et al. 2009)
description: Tests the findings of Duncan, Pattamadilok, Knierim and Devlin (2009) on OPENNEURO:ds000107,
  two one-back localiser runs in 49 subjects. From the raw images it computes group and individual activation
  for words and objects in left occipito-temporal cortex, how far individual peaks lie from the group's
  and from each other, and how much the active voxels of the two runs overlap at five thresholds, with
  the behaviour in the task.
license: Apache-2.0
notebooks:
- path: reproduce_duncan_2009.ipynb
  title: Reproducing Duncan et al. (2009) from OPENNEURO:ds000107
  runtime_minutes: 36
helpers:
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; python - $W <<'E'
import json,sys,difflib,yaml
W=sys.argv[1]
def T(p):
    r=[]
    for c in json.load(open(p))["cells"]:
        if c["cell_type"]=="code":
            for o in c["outputs"]:
                assert o["output_type"]!="error"; r+=("".join(o.get("text",[])) or "".join(o.get("data",{}).get("text/plain",[]))).splitlines()
    return r
P="executed/duncan-2009/reproduce_duncan_2009.ipynb"
for l in difflib.unified_diff(T(W+"/run1/reproduce_duncan_2009.ipynb"),T(P),lineterm="",n=0): print(l[:240])
# outcomes printed as ADOPTED against the record
nb=json.load(open(P)); rec=yaml.safe_load(open("attempts/duncan-2009-01.yaml"))
out={}
for c in nb["cells"]:
    for t in c["metadata"].get("tags",[]): out[t]="".join("".join(o.get("text",[])) for o in c.get("outputs",[]))
for o in rec["outcomes"]:
    t=out[o["output"]]; a=[l for l in t.splitlines() if l.startswith("ADOPTED")]
    print(o["claim"],o["outcome"],"OK" if a and all(o["outcome"] in l for l in a) else ("no ADOPTED line" if not a else "MISMATCH "+str(a)))
print([f.get("output") for f in rec["findings"] if f.get("output") and f["output"] not in out])
E
grep -n ": .*: " attempts/duncan-2009-01.yaml | head; python tools/entry.py check entries/duncan-2009; python tools/entry.py handover entries/duncan-2009; ls -R executed/duncan-2009/handover; git status --short attempts entries claims docs; git diff --stat; date -u
```

**Agent calls Read**

```json
{
 "file_path": "attempts/duncan-2009-01.yaml",
 "limit": 75
}
```

```
--- 
+++ 
@@ -1 +1 @@
-49 subjects from ds000107, snapshot 00001, in 32.9 min
+49 subjects from ds000107, snapshot 00001, in 32.2 min
@@ -290,2 +290,2 @@
-ADOPTED: not_reproduced [12.17, 13.7 ]
-  not_reproduced: 2 readings, values from [12.17, 13.68] to [12.53, 13.7 ]
+ADOPTED: not_reproduced [12.166, 13.695]
+  not_reproduced: 2 readings, values from [12.166, 13.679] to [12.532, 13.695]
@@ -293,2 +293,2 @@
-  reproduced: 22 readings, values from [12.23, 13.72] to [15.13, 16.51]
-  45 subjects with responses: reproduced [12.71, 13.85]
+  reproduced: 22 readings, values from [12.228, 13.719] to [15.133, 16.505]
+  45 subjects with responses: reproduced [12.71 , 13.848]
@@ -356,2 +355,0 @@
-/tmp/claude-1001/ipykernel_37/1941741859.py:5: Pandas4Warning: Setting a new column on a DataFrame with a MultiIndex using a key that is not a full-length tuple is deprecated and will raise in a future version. Use a full-length tuple key 
-  table["ventral minus lateral"] = table[("ventral", "mean")] - table[("lateral", "mean")]
@@ -469 +467 @@
-Whole notebook: 36.1 min
[... 43 more lines not kept]
```

```
1	schema_version: 3
2	id: duncan-2009-01
3	datasets:
4	- archive: openneuro
5	  id: ds000107
6	  version: '00001'
7	  doi: 10.18112/openneuro.ds000107.v00001
8	  relation: primary
9	paper: doi:10.1016/j.neuroimage.2009.03.014
10	date: '2026-12-30'
11	entry: duncan-2009
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 55 more lines not kept]
```

**Agent**

The attempt on Duncan et al. (2009) is finished: 17 claims reproduced, 13 partially reproduced, 1 not reproduced and 1 blocked. `entry.py check` gives 0 errors, the final clean run passed, and the handover files are built. Nothing is committed, and I did not verify my own work.

## 1. Outcomes
(A) means the outcome rests on a stated assumption.

| Claim | Outcome | Main numbers (paper in brackets) |
|---|---|---|
| behav-accuracy | reproduced | hits 0.833 (0.791), false alarms 0.0110 (0.011) |
| behav-dprime-category | reproduced (A) | F(3,132) = 156.9; words against objects p = 0.756 |
| behav-dprime-no-run-effect | reproduced (A) | p = 0.841; interaction p = 0.813 |
| behav-rt-category | reproduced | F(3,123) = 6.50, p = 0.0004 |
| behav-rt-no-run-effect | reproduced (A) | p = 0.870; interaction p = 0.364 |
| group-words-ventral-peak | reproduced | (-43, -51, -15), Z 8.41 (-42, -50, -20; 7.7) |
| group-objects-ventral-peak | partial | (-39, -48, -19), Z 9.54 (-40, -58, -20; 7.9) |
| group-ventral-objects-words-equal | reproduced (A) | Z 2.67; 3.50 to 3.62 without a high-pass filter, which would fail |
| group-objects-lateral-peak | partial | place matches, Z 8.67 (7.5) |
| group-words-lateral-peak | partial | place matches, Z 8.56 (6.9) |
| group-lateral-objects-over-words | partial | Z 7.93 (5.9) |
| words-over-consonants-group-only | reproduced (A) | group Z 5.23; 20 of 49 subjects have no active voxel |
| inter-words-all-have-peak | reproduced | lowest Z 3.24 (3.5) |
| inter-words-rostrocaudal-spread | partial (A) | SD 5.2, 6.5, 5.7 mm (5, 7, 5) |
| inter-words-peak-anatomy | blocked, `not_runnable` | needs labels by eye or from FreeSurfer |
| inter-words-distance-to-group | not reproduced (A) | 12.17 and 13.695 mm (15.2, lower limit 13.7); 22 of 24 readings reproduce it |
| inter-objects-all-have-peak | reproduced (A) | lowest Z 3.20 (2.7) |
| inter-objects-peak-anatomy | partial (A) | 42 lateral occipital and 3 fusiform per 45 (26 and 19) |
| inter-objects-distance-to-group | partial (A) | 10.8 and 10.5 mm (9.2) |
| intra-peak-distance | partial (A) | 8.7 and 7.5 mm (7.4 and 8.3) |
| intra-peaks-same-place | partial (A) | 15.6 and 16.5 per 45 (17 and 11) |
| intra-peaks-far-apart | partial (A) | 12.9 and 8.3 per 45 (12 and 12) |
| fig3a-overlap-lowest-threshold | partial | 0.699 and 0.741 (0.64 and 0.60) |
| fig3a-overlap-falls-with-threshold | reproduced (A) | falls at every step in both regions |
| fig3a-overlap-highest-thresholds | reproduced (A) | 0.396 and 0.278 (0.30 and 0.21); fails under the other exclusion rule |
| froi-missing-at-highest-threshold | partial | 2.8 and 12.9, or 13.8 and 20.2, per 45 (8 and 18) |
| fig4-fewer-and-separate-voxels | reproduced | active voxels fall to 12% and 15% |
| fig3b-contiguous-lowest-threshold | reproduced | 0.434 and 0.518 (0.50 and 0.45) |
| fig3b-contiguous-highest-threshold | reproduced (A) | 0.172 and 0.231 (0.27 and 0.21); words at the tolerance limit |
| fig3b-similar-to-fig3a | partial | methods differ by up to 0.265 (limit 0.165) |
| active-voxels-threshold-effect | reproduced | F(4,192) = 459 and 293 |
| active-voxels-no-run-effect | reproduced (A) | p = 0.196 and 0.832 |

## 2. Findings, assumptions and questions

**Dataset problems**
- **Critical:**
  - Three of the four `trial_type` labels are on the wrong condition in every events file with stimulus names.
  - The events of runs 1 and 2 are exchanged in sub-42 and sub-49.
  - sub-21 has sub-16's T1 scan.
- **Major:**
  - sub-43's events files hold two overlapping passes and no responses, and sub-41's run 2 events file is cut off.
  - The BOLD files of sub-13 run 1 and sub-18 run 2 are damaged.
  - Every run 1 has the same stimulus list, so the order of acquisition is unknown.
- **Minor:**
  - There are 49 subjects against the paper's 45, with no participants file, and some responses are missing.
  - The response columns are undescribed, and run lengths differ from the paper's.

**Assumptions**
- A 100 s high-pass filter, 1 mm voxels, a mask made of the named gyri, and grey matter from the template. I chose these before scoring and ran all 24 combinations.
- A subject lacks activation only when neither run has an active voxel.
- Contiguous regions are clustered first and then cut at 9 mm.
- Hit and false alarm rates of 0 and 1 are replaced by 1/(2N) and 1 - 1/(2N).
- Run 1 was acquired first.
- The threshold for words over consonants is p < 0.001.
- The Harvard-Oxford atlas stands in for FreeSurfer labels.

**Main limitation:** FSL 4.0 is replaced by my own Python version plus ANTs. First-level Z values on simulated noise are 6 to 15% too spread, and group Z values are 0.7 to 2.0 above the printed ones.

**Questions for the paper's authors**
1. What were the filter, voxel size, mask outline and segmented image?
2. How were rates of 0 and 1 treated?
3. When was a subject excluded for lack of activation?
4. How was the contiguous region built?
5. What test, and where, showed no difference between objects and words?
6. How were peaks given anatomical labels?
7. Were the lists counterbalanced, and which run came first?

There are no questions for a reader.

## 3. Protocol points
1. **Software that cannot be installed:** the protocol does not say what to do when the paper's software (FSL) cannot be locked. I rewrote its steps and recorded that as a deviation.
2. **Many crossed readings:** four open details gave 24 combinations, or 48 with the exclusion rule. The protocol does not say how to weigh them, so one adopted reading decides, even when 22 of 24 disagree with it.
3. **Results at a tolerance limit:** three outcomes turn on differences of about 0.005 or less. There is no flag for this, so the notes say it.
4. **No partial grade:** the words distance criterion goes straight from reproduced to not reproduced.
5. **Different number of subjects:** it does not say which subjects to use when the dataset has more than the paper. I used all 49 and checked the 45 with responses in both runs.
6. **Randomness inside tools:** the seed rule covers generators, not registration software. I fixed ANTs' seed and wrote a deterministic segmentation.
7. **Blocked claims:** `not_runnable` does not clearly cover labelling by eye. I used it and explained why.

## 4. Runtime and failures
- **Runtime:** the final run took 35 minutes on four cores, about 32 of them loading and preprocessing. That is over the ten-minute aim but under the 60-minute limit.
- **Runs:** I ran the full entry twice. The first also passed; I repeated it after fixing a warning, the stated runtime and the rounding of one result. The results were identical.
- **Failures during development:** some registrations were off by up to 13 mm, and the two damaged BOLD files would not load. Both are handled, and the two runs now align to within 0.5 mm in every subject.

## End of run

77 turns, 192 minutes, $8.60 at API prices, result: success.
