# poppenk-2017 · author · run 52892990445

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/91da2eac-dc51-4363-98a9-0b14d45a454a/tool-results/bycjbslqa.txt

Preview (first 2KB):
Thu Dec 31 03:41:41 UTC 2026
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
cat claims/poppenk-2017.yaml; ls -R paper entries attempts claims tools | head -80; cat docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (60.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/91da2eac-dc51-4363-98a9-0b14d45a454a/tool-results/bi7jpys6w.txt

Preview (first 2KB):
# Claims for Poppenk & Norman (2017), Journal of Cognitive Neuroscience, "Multiple-object
# Tracking as a Tool for Parametrically Modulating Memory Reactivation",
# doi:10.1162/jocn_a_01132, on OpenNeuro dataset ds002311.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the full text as served by PubMed Central (PMC5502712, JATS XML flattened to text),
# in paper/10.1162-jocn_a_01132.txt, with Methods, Results, figure legends and Table 1. No PDF was
# supplied, so no figure image was read and no value is taken from a figure. The text cites no
# supplement. The figure numbers of the legends are not printed in the extracted text; they are
# assigned here from the citations in the Results.
#
# Code: the paper links no analysis code of its own, only the Princeton MVPA Toolbox
# (http://www.pni.princeton.edu/mvpa/). Read from github.com/PrincetonUniversity/
# princeton-mvpa-toolbox at commit 214b50db425aa5bbe3aeaa49bc088c9334787d0c (train_ridge.m,
# test_ridge.m, cross_validation.m, perfmet_maxclass.m, zscore_runs.m). It is a general library:
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/design.md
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
[... 438 more lines not kept]
```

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
 "file_path": "claims/poppenk-2017.yaml",
 "allow_large": true
}
```

```
1	# Claims for Poppenk & Norman (2017), Journal of Cognitive Neuroscience, "Multiple-object
2	# Tracking as a Tool for Parametrically Modulating Memory Reactivation",
3	# doi:10.1162/jocn_a_01132, on OpenNeuro dataset ds002311.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the full text as served by PubMed Central (PMC5502712, JATS XML flattened to text),
8	# in paper/10.1162-jocn_a_01132.txt, with Methods, Results, figure legends and Table 1. No PDF was
9	# supplied, so no figure image was read and no value is taken from a figure. The text cites no
10	# supplement. The figure numbers of the legends are not printed in the extracted text; they are
11	# assigned here from the citations in the Results.
12	#
13	# Code: the paper links no analysis code of its own, only the Princeton MVPA Toolbox
14	# (http://www.pni.princeton.edu/mvpa/). Read from github.com/PrincetonUniversity/
15	# princeton-mvpa-toolbox at commit 214b50db425aa5bbe3aeaa49bc088c9334787d0c (train_ridge.m,
16	# test_ridge.m, cross_validation.m, perfmet_maxclass.m, zscore_runs.m). It is a general library:
17	# it fixes how a ridge classifier is fitted and scored by default, not which options were used.
18	# The Methods also say the classifier was run "in the same manner as described in" Poppenk &
19	# Norman (2014), a separate paper that was not supplied and was not read.
20	#
[... 951 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper entries/fouke-2025 entries claims attempts | head -80; cat docs/archives/openneuro.md; nproc; free -g|head -2
```

```
attempts:
total 60192
drwxr-xr-x  2 runner runner  36864 Dec 31 03:20 .
drwxr-xr-x 20 runner runner   4096 Dec 31 03:41 ..
-rw-r--r--  1 runner runner  42660 Dec 31 03:20 abramson-2023-01.yaml
-rw-r--r--  1 runner runner  46589 Dec 31 03:20 adams-2017-01.yaml
-rw-r--r--  1 runner runner  53064 Dec 31 03:20 agarwal-2018-01.yaml
-rw-r--r--  1 runner runner  54157 Dec 31 03:20 aimon-2019-01.yaml
-rw-r--r--  1 runner runner  56956 Dec 31 03:20 aksenov-2026-01.yaml
-rw-r--r--  1 runner runner  64842 Dec 31 03:20 alagapan-2016-01.yaml
-rw-r--r--  1 runner runner 178059 Dec 31 03:20 alasfour-2024-01.yaml
-rw-r--r--  1 runner runner  72278 Dec 31 03:20 alatorre-cruz-2022-01.yaml
-rw-r--r--  1 runner runner 120044 Dec 31 03:20 ali-2023-01.yaml
-rw-r--r--  1 runner runner  66568 Dec 31 03:20 allen-2026-01.yaml
-rw-r--r--  1 runner runner  59056 Dec 31 03:20 alonso-2020-01.yaml
-rw-r--r--  1 runner runner  43070 Dec 31 03:20 alvarez-estevez-2022-01.yaml
-rw-r--r--  1 runner runner  81491 Dec 31 03:20 aminoff-2015-01.yaml
-rw-r--r--  1 runner runner  36003 Dec 31 03:20 amjad-2025-01.yaml
-rw-r--r--  1 runner runner  43703 Dec 31 03:20 amjad-2025-02.yaml
-rw-r--r--  1 runner runner  53075 Dec 31 03:20 ammann-2025-01.yaml
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls paper papers entries/fouke-2025; wc paper/*.txt; cat papers/datasets/poppenk-2017.yaml; ls papers/author-notes questions 2>/dev/null| grep -i poppenk; ls schemas; fold -s -w 400 paper/10.1162-jocn_a_01132.txt | sed -n '1,400p' | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import requests,json,os
q='{ snapshot(datasetId: "ds002311", tag: "1.1.0") { description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } }'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
json.dump(r,open(os.environ["TMPDIR"]+"/files.json","w"))
s=r["data"]["snapshot"];print(s["description"])
f=[x for x in s["files"] if not x.get("directory")]
print(len(f),sum(x["size"] or 0 for x in f)/1e9)
for x in f:
    if "sub-" not in x["filename"] or "sub-01/" in x["filename"]: print(x["filename"],x["size"],x["annexed"],x["id"],x["urls"][:1])
import collections,re
print(collections.Counter(re.sub(r"sub-\d+","S",x["filename"]) for x in f))
r=requests.post("https://openneuro.org/crn/graphql",json={"query":'{dataset(id:"ds002311"){snapshots{tag created}}}'}).json();print(r)
E
which python; python -c "import requests,nibabel" ; python $TMPDIR/ls.py
```

```
Exit code 1
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests,nibabel
ModuleNotFoundError: No module named 'requests'
Traceback (most recent call last):
  File "/tmp/claude-1001/ls.py", line 1, in <module>
    import requests,json,os
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v --python 3.12 && uv pip install -q --python v/bin/python requests aiohttp fsspec nibabel numpy scipy pandas matplotlib scikit-learn scikit-image ipykernel nbformat && v/bin/python ls.py
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-jocn_a_01132.txt",
 "offset": 14,
 "limit": 190,
 "allow_large": true
}
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat entries/fouke-2025/{README.md,entry.yaml,requirements.in,omr.py}; cat attempts/fouke-2025-01.yaml | head -c 45000
```

```
{'Name': 'Multiple-object tracking as atool for parametrically modulating memory reactivation', 'ReferencesAndLinks': ['http://compmem.princeton.edu/wp/wp-content/uploads/2017/07/multiple-object-tracking-as-a-tool-for-parametrically-modulating-memory-reactivation.pdf'], 'HowToAcknowledge': None}
332 12.691274584
CHANGES 81 False b4aff0949c58db07b42099239dd851a0cdabade6 ['https://openneuro.org/crn/datasets/ds002311/objects/b4aff0949c58db07b42099239dd851a0cdabade6?filename=CHANGES']
dataset_description.json 470 False f4017027c7c0a32242f6d075a6dd81d9b0e8d828 ['https://openneuro.org/crn/datasets/ds002311/objects/f4017027c7c0a32242f6d075a6dd81d9b0e8d828?filename=dataset_description.json']
.bidsignore 275 False bb950efabb4e28988de59322e4ec4fafe71b6370 ['https://openneuro.org/crn/datasets/ds002311/objects/bb950efabb4e28988de59322e4ec4fafe71b6370?filename=.bidsignore']
.gitattributes 284 False 9033cfb3fffc6cd7fc6678ff17eddba7acb2fcd0 ['https://openneuro.org/crn/datasets/ds002311/objects/9033cfb3fffc6cd7fc6678ff17eddba7acb2fcd0?filename=.gitattributes']
task-loc_bold.json 176 False a0f85b30be1e911a8bc616b9456b70057ae493bc ['https://openneuro.org/crn/datasets/ds002311/objects/a0f85b30be1e911a8bc616b9456b70057ae493bc?filename=task-loc_bold.json']
task-mot_bold.json 166 False 9eca91905d67ba2d99b44d621e5859360e53210f ['https://openneuro.org/crn/datasets/ds002311/objects/9eca91905d67ba2d99b44d621e5859360e53210f?filename=task-mot_bold.json']
task-postmemory_bold.json 178 False c43df6c6cdab312816445dfd540211baa4fe6ba6 ['https://openneuro.org/crn/datasets/ds002311/objects/c43df6c6cdab312816445dfd540211baa4fe6ba6?filename=task-postmemory_bold.json']
task-prememory_bold.json 177 False 50e521521f36e6fa532f227ea46d3c68fce3db32 ['https://openneuro.org/crn/datasets/ds002311/objects/50e521521f36e6fa532f227ea46d3c68fce3db32?filename=task-prememory_bold.json']
sub-01/func/sub-01_task-loc_bold.nii.gz 266111763 True MD5E-s266111763--08c9564bfb41e52dee332b9aae1b2856.nii.gz ['https://s3.amazonaw
[... 18 more lines not kept]
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (54.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/91da2eac-dc51-4363-98a9-0b14d45a454a/tool-results/bt38kict4.txt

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
cat > $TMPDIR/ev.py <<'E'
import json,os,requests,io,re,collections,concurrent.futures as cf
import pandas as pd
T=os.environ["TMPDIR"]
f={x["filename"]:x for x in json.load(open(T+"/files.json"))["data"]["snapshot"]["files"]}
get=lambda n:requests.get(f[n]["urls"][0]).content
for n in ["CHANGES","dataset_description.json",".bidsignore","task-loc_bold.json","task-mot_bold.json","task-postmemory_bold.json","task-prememory_bold.json"]: print("##",n,get(n).decode())
for n in f:
    if n.startswith("sub-01") and n.endswith("tsv"): print("##",n);print(get(n).decode()[:1800])
for k in ["loc_bold","mot_run-01_bold","mot_run-02_bold","mot_run-03_bold","premem","postmem","T1w","fieldmap"]:
    print(k,[round(x["size"]/1e6,1) for n,x in sorted(f.items()) if k in n and n.endswith("gz")])
E
$TMPDIR/v/bin/python $TMPDIR/ev.py
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; head -150 entries/fouke-2025/omr.py; grep -v "^    \|^  - " attempts/fouke-2025-01.yaml | head -60; head -c 9000 attempts/fouke-2025-01.yaml; echo; echo ======; tail -c 9000 attempts/fouke-2025-01.yaml
```

**Agent calls Bash**

```bash
cat schemas/attempt.schema.json schemas/entry.schema.json; head -20 papers/keys.yaml; grep poppenk papers/*.yaml | head
```

```
## CHANGES 1.1.0 2019-11-12
  - Added task tsv files

1.0.0	2019-11-12

	- Initial snapshot

## dataset_description.json {
    "Name": "Multiple-object tracking as atool for parametrically modulating memory reactivation",
    "BIDSVersion": "1.2.0",
    "Authors": [
        "Poppenk, J.",
        "Norman, K.A."
    ],
    "ReferencesAndLinks": [
        "http://compmem.princeton.edu/wp/wp-content/uploads/2017/07/multiple-object-tracking-as-a-tool-for-parametrically-modulating-memory-reactivation.pdf"
    ],
    "DatasetDOI": "10.18112/openneuro.ds002311.v1.1.0",
    "License": "CC0"
}
[... 248 more lines not kept]
```

```
<persisted-output>
Output too large (30.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/91da2eac-dc51-4363-98a9-0b14d45a454a/tool-results/bpb38xlel.txt

Preview (first 2KB):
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
[... 42 more lines not kept]
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/91da2eac-dc51-4363-98a9-0b14d45a454a/tool-results/b2gy1cj6q.txt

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

**Agent**

Behavioural files hold probe accuracy, RT and conditions, but no visualization ratings and no Phase 1 or 2 data, so those claims look blocked. Next I'll check the images.

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/hd.py <<'E'
import json,os,requests,io,gzip,zlib,nibabel as nib,numpy as np,concurrent.futures as cf
T=os.environ["TMPDIR"]
f={x["filename"]:x for x in json.load(open(T+"/files.json"))["data"]["snapshot"]["files"]}
def hdr(n):
    r=requests.get(f[n]["urls"][0],headers={"Range":"bytes=0-20000"}).content
    b=zlib.decompressobj(31).decompress(r)[:352]
    h=nib.Nifti1Header.from_fileobj(io.BytesIO(b))
    A=h.get_best_affine()
    return n[4:6]+" "+n.split("_",1)[1][:22],h.get_data_shape(),str(h.get_data_dtype()),[round(float(z),3) for z in h.get_zooms()],h.get_xyzt_units(),str(h["descrip"]),float(h["scl_slope"]),int(h["qform_code"]),int(h["sform_code"]),nib.aff2axcodes(A),A[:3,3].round(1).tolist(),int(h["slice_code"]),float(h["slice_duration"])
ns=sorted(n for n in f if n.endswith(".nii.gz"))
with cf.ThreadPoolExecutor(16) as ex:
    for r in ex.map(hdr,ns): print(*r)
E
$TMPDIR/v/bin/python $TMPDIR/hd.py
```

**Agent calls Bash**

```bash
sed -n '130,330p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/91da2eac-dc51-4363-98a9-0b14d45a454a/tool-results/bpb38xlel.txt | head -c 14000
```

```
Exit code 1
Thu Dec 31 03:42:41 UTC 2026
01 T1w.nii.gz (256, 256, 256) uint8 [1.0, 1.0, 1.0] ('mm', 'sec') np.bytes_(b'') 0.772549033164978 1 1 ('L', 'I', 'A') [126.1, -140.1, 114.4] 0 0.0
01 fieldmap.nii.gz (64, 64, 36) float32 [3.0, 3.0, 3.9] ('mm', 'sec') np.bytes_(b'') 1.0 1 1 ('L', 'A', 'S') [98.8, -99.6, -74.7] 0 0.0
01 task-loc_bold.nii.gz (64, 64, 36, 517) float32 [3.0, 3.0, 3.9, 2.0] ('mm', 'sec') np.bytes_(b'') 0.0 1 1 ('L', 'A', 'S') [98.8, -99.6, -74.7] 0 0.0
01 task-mot_run-01_bold.n (64, 64, 36, 405) float32 [3.0, 3.0, 3.9, 1.0] ('mm', 'sec') np.bytes_(b'') 0.0 1 1 ('L', 'A', 'S') [98.8, -99.6, -74.7] 0 0.0
01 task-mot_run-02_bold.n (64, 64, 36, 405) float32 [3.0, 3.0, 3.9, 1.0] ('mm', 'sec') np.bytes_(b'') 0.0 1 1 ('L', 'A', 'S') [98.8, -99.6, -74.7] 0 0.0
01 task-mot_run-03_bold.n (64, 64, 36, 405) float32 [3.0, 3.0, 3.9, 1.0] ('mm', 'sec') np.bytes_(b'') 0.0 1 1 ('L', 'A', 'S') [98.8, -99.6, -74.7] 0 0.0
01 task-postmemory_bold.n (64, 64, 36, 335) float32 [3.0, 3.0, 3.9, 1.0] ('mm', 'sec') np.bytes_(b'') 0.0 1 1 ('L', 'A', 'S') [98.8, -99.6, -74.7] 0 0.0
01 task-prememory_bold.ni (64, 64, 36, 335) float32 [3.0, 3.0, 3.9, 1.0] ('mm', 'sec') np.bytes_(b'') 0.0 1 1 ('L', 'A', 'S') [98.8, -99.6, -74.7] 0 0.0
Traceback (most recent call last):
  File "/tmp/claude-1001/hd.py", line 12, in <module>
    for r in ex.map(hdr,ns): print(*r)
             ^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 619, in result_iterator
    yield _result_or_cancel(fs.pop())
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 317, in _result_or_cancel
    return fut.result(timeout)
           ^^^^^^^^^^^^^^^^^^^
[... 12 more lines not kept]
```

```
"date",
        "reason"
      ],
      "properties": {
        "date": {
          "type": "string",
          "format": "date"
        },
        "reason": {
          "type": "string",
          "minLength": 1
        },
        "superseded_by": {
          "description": "The id of the attempt that replaces it, once there is one.",
          "type": "string"
        }
      }
    },
    "provenance": {
      "type": "object",
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 7000 attempts/fouke-2025-01.yaml; echo; echo =====; tail -c 7000 attempts/fouke-2025-01.yaml; grep -n "add_argument\|def \|tag\|forbid\|literal" tools/entry.py | head -120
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
[... 319 more lines not kept]
```

**Agent calls Bash**

```bash
for u in https://osf.io/3bxqt/download https://surfer.nmr.mgh.harvard.edu https://templateflow.s3.amazonaws.com https://pypi.org/simple/antspyx/ https://files.osf.io https://zenodo.org https://github.com https://www.nitrc.org https://ftp.nmr.mgh.harvard.edu; do echo "$u $(curl -sS -m 20 -o /dev/null -w '%{http_code} %{redirect_url}' $u 2>&1 | tail -1 | cut -c1-150)"; done
```

```
https://osf.io/3bxqt/download 301 https://osf.io/download/3bxqt
https://surfer.nmr.mgh.harvard.edu 200 
https://templateflow.s3.amazonaws.com 200 
https://pypi.org/simple/antspyx/ 200 
https://files.osf.io 404 
https://zenodo.org 200 
https://github.com 200 
https://www.nitrc.org 200 
https://ftp.nmr.mgh.harvard.edu 403
```

**Agent calls Bash**

```bash
cat > $TMPDIR/hd.py <<'E'
import json,os,requests,io,gzip,zlib,nibabel as nib,numpy as np,concurrent.futures as cf
T=os.environ["TMPDIR"]
f={x["filename"]:x for x in json.load(open(T+"/files.json"))["data"]["snapshot"]["files"]}
def hdr(n):
    r=requests.get(f[n]["urls"][0],headers={"Range":"bytes=0-3000"}); st=r.status_code; r=r.content
    try: b=zlib.decompressobj(31).decompress(r,400)[:352]
    except Exception as e: return n,st,len(r),r[:20],str(e),f[n]["urls"][0]
    h=nib.Nifti1Header.from_fileobj(io.BytesIO(b))
    A=h.get_best_affine()
    return n[4:6]+" "+n.split("_",1)[1][:22],h.get_data_shape(),str(h.get_data_dtype()),[round(float(z),3) for z in h.get_zooms()],float(h["scl_slope"]),"".join(nib.aff2axcodes(A)),A[:3,3].round(1).tolist(),A[:3,:3].round(2).tolist(),bytes(h["descrip"])[:20]
ns=sorted(n for n in f if n.endswith(".nii.gz"))
with cf.ThreadPoolExecutor(16) as ex:
    for r in ex.map(hdr,ns): print(*r)
E
$TMPDIR/v/bin/python $TMPDIR/hd.py > $TMPDIR/hd.txt; grep -E "^0[1-3] |^sub" $TMPDIR/hd.txt; echo; grep loc_b $TMPDIR/hd.txt;  cut -c4- $TMPDIR/hd.txt | awk '{print $1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$11}' | sort | uniq -c
```

```
01 T1w.nii.gz (256, 256, 256) uint8 [1.0, 1.0, 1.0] 0.772549033164978 LIA [126.1, -140.1, 114.4] [[-1.0, 0.0, -0.0], [-0.0, 0.0, 1.0], [0.0, -1.0, 0.0]] b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
01 fieldmap.nii.gz (64, 64, 36) float32 [3.0, 3.0, 3.9] 1.0 LAS [98.8, -99.6, -74.7] [[-2.98, -0.28, 0.2], [-0.28, 2.99, 0.12], [0.16, -0.08, 3.89]] b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
01 task-loc_bold.nii.gz (64, 64, 36, 517) float32 [3.0, 3.0, 3.9, 2.0] 0.0 LAS [98.8, -99.6, -74.7] [[-2.98, -0.28, 0.2], [-0.28, 2.99, 0.12], [0.16, -0.08, 3.89]] b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
01 task-mot_run-01_bold.n (64, 64, 36, 405) float32 [3.0, 3.0, 3.9, 1.0] 0.0 LAS [98.8, -99.6, -74.7] [[-2.98, -0.28, 0.2], [-0.28, 2.99, 0.12], [0.16, -0.08, 3.89]] b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
01 task-mot_run-02_bold.n (64, 64, 36, 405) float32 [3.0, 3.0, 3.9, 1.0] 0.0 LAS [98.8, -99.6, -74.7] [[-2.98, -0.28, 0.2], [-0.28, 2.99, 0.12], [0.16, -0.08, 3.89]] b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
01 task-mot_run-03_bold.n (64, 64, 36, 405) float32 [3.0, 3.0, 3.9, 1.0] 0.0 LAS [98.8, -99.6, -74.7] [[-2.98, -0.28, 0.2], [-0.28, 2.99, 0.12], [0.16, -0.08, 3.89]] b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
01 task-postmemory_bold.n (64, 64, 36, 335) float32 [3.0, 3.0, 3.9, 1.0] 0.0 LAS [98.8, -99.6, -74.7] [[-2.98, -0.28, 0.2], [-0.28, 2.99, 0.12], [0.16, -0.08, 3.89]] b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
01 task-prememory_bold.ni (64, 64, 36, 335) float32 [3.0, 3.0, 3.9, 1.0] 0.0 LAS [98.8, -99.6, -74.7] [[-2.98, -0.28, 0.2], [-0.28, 2.99, 0.12], [0.16, -0.08, 3.89]] b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
02 T1w.nii.gz (256, 256, 256) ui
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv pip install -q --python v/bin/python antspyx nilearn 2>&1 | tail -3; cat > look.py <<'E'
import json,os,requests,io,gzip,time,sys,nibabel as nib,numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
T=os.environ["TMPDIR"]
f={x["filename"]:x for x in json.load(open(T+"/files.json"))["data"]["snapshot"]["files"]}
def load(n):
    t=time.time();b=requests.get(f[n]["urls"][0]).content;t1=time.time()
    b=gzip.decompress(b);t2=time.time()
    im=nib.Nifti1Image.from_bytes(b);d=np.asanyarray(im.dataobj);print(n,round(t1-t,1),round(t2-t1,1),d.dtype,d.shape,d.min(),d.max(),flush=True);return im,d
for s in sys.argv[1:]:
    _,t1=load(f"sub-{s}/anat/sub-{s}_T1w.nii.gz"); _,fm=load(f"sub-{s}/fmap/sub-{s}_fieldmap.nii.gz")
    print("T1 zero frac",(t1==0).mean(),"fm pct",np.percentile(fm,[0,1,5,25,50,75,95,99,100]),"zero frac",(fm==0).mean())
    ms={}
    for r in ["loc","mot_run-01","postmemory"]:
        _,d=load(f"sub-{s}/func/sub-{s}_task-{r}_bold.nii.gz"); ms[r]=d.mean(-1)
        g=d.reshape(-1,d.shape[-1]).mean(0); print(r,"first vols global",g[:6].round(1),"zero frac",(d[...,5]==0).mean(), "nonint", bool((d[...,5]%1!=0).any()), "slice means", d[...,5].mean((0,1)).round(0)[[0,1,2,17,34,35]])
        m=ms[r]>ms[r].mean()*1.2; ii=np.indices(m.shape)
        com=np.array([[(d[...,t]*ii[a])[m].sum()/d[...,t][m].sum() for a in range(3)] for t in range(0,d.shape[-1],40)]);print(np.ptp(com,axis=0).round(3), com[0].round(2))
    fig,ax=plt.subplots(4,6,figsize=(18,12))
    for j,z in enumerate([6,12,17,22,27,31]):
        ax[0,j].imshow(ms["loc"][:,::-1,z].T,cmap="gray");ax[1,j].imshow(fm[:,::-1,z].T,cmap="gray");ax[2,j].imshow((ms["postmemory"]-ms["loc"])[:,::-1,z].T,cmap="gray");ax[3,j].imshow(t1[:,:,40+30*j].T if 0 else t1[:,60+25*j,:].T[::-1],cmap="gray")
    [a.axis("off") for a in ax.flat];plt.tight_layout();plt.savefig(f"look{s}.png",dpi=45);plt.close()
E
v/bin/python look.py 01 05; date -u
```

```
sub-01/anat/sub-01_T1w.nii.gz 0.7 0.0 float64 (256, 256, 256) 0.0 197.0000034570694
sub-01/fmap/sub-01_fieldmap.nii.gz 0.5 0.0 float32 (64, 64, 36) -1277.0691 1275.8219
T1 zero frac 0.7992129921913147 fm pct [-1277.0690918  -1180.69660645  -861.77227783  -230.7204895
   -42.40268326   116.60738373   809.39239502  1174.80383301
  1275.82189941] zero frac 0.016994900173611112
sub-01/func/sub-01_task-loc_bold.nii.gz 5.8 1.7 float32 (64, 64, 36, 517) -215.35358 2338.3254
loc first vols global [210.3 209.3 209.2 209.3 210.  210.7] zero frac 0.036051432291666664 nonint True slice means [ 61.  77. 106. 365.  17.   0.]
[0.034 0.054 0.062] [31.63 28.46 17.82]
sub-01/func/sub-01_task-mot_run-01_bold.nii.gz 4.6 1.3 float32 (64, 64, 36, 405) -116.9152 1994.2544
mot_run-01 first vols global [208.5 208.2 208.4 208.7 208.9 209.3] zero frac 0.06167941623263889 nonint True slice means [ 51.  80. 105. 362.  14.   0.]
[0.021 0.045 0.025] [31.71 28.63 17.85]
sub-01/func/sub-01_task-postmemory_bold.nii.gz 4.0 1.1 float32 (64, 64, 36, 335) -133.25876 1831.9972
postmemory first vols global [209.5 209.7 209.4 208.9 208.5 208.1] zero frac 0.06325276692708333 nonint True slice means [ 25.  78. 104. 362.  15.   3.]
[0.04  0.051 0.048] [31.58 28.63 17.88]
sub-05/anat/sub-05_T1w.nii.gz 0.8 0.0 float64 (256, 256, 256) 0.0 226.0000017285347
sub-05/fmap/sub-05_fieldmap.nii.gz 0.4 0.0 float32 (64, 64, 36) -1277.0691 1275.8219
T1 zero frac 0.7641341090202332 fm pct [-1277.0690918  -1164.82666016  -817.4987793   -241.94474792
   -51.75621796    82.31108856   710.40089417  1151.1081543
  1275.82189941] zero frac 0.016974555121527776
sub-05/func/sub-05_task-loc_bold.nii.gz 2.5 0.9 int16 (64, 64, 36, 517) -293 2441
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/look05.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
echo $TMPDIR; ls $TMPDIR; date -u; du -sh $TMPDIR/*.png
```

```
/tmp/claude-1001
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
bash-edit-diff
ev.py
files.json
hd.py
hd.txt
look.py
look01.png
look05.png
ls.py
plugin-tool-staging
v
Thu Dec 31 03:43:59 UTC 2026
312K	/tmp/claude-1001/look01.png
312K	/tmp/claude-1001/look05.png
```

**Agent**

The BOLD images look already resampled (negative and fractional values, blank edge planes), so I'll test for residual motion before correcting again. Behaviour comes first.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > beh.py <<'E'
import json,os,requests,io,re,zlib,numpy as np,pandas as pd,concurrent.futures as cf
T=os.environ["TMPDIR"]
f={x["filename"]:x for x in json.load(open(T+"/files.json"))["data"]["snapshot"]["files"]}
ns=sorted(n for n in f if n.endswith("events.tsv"))
def g(n):
    t=pd.read_csv(io.BytesIO(requests.get(f[n]["urls"][0]).content),sep="\t",na_values=["n/a"],keep_default_na=False,dtype={"stim":str})
    t["sub"]=n[4:6]; t["task"]=re.search("task-([a-z]+)",n)[1]; m=re.search("run-(\d+)",n); t["run"]=int(m[1]) if m else 1; t["trial"]=range(len(t)); return t
with cf.ThreadPoolExecutor(12) as ex: E=pd.concat(ex.map(g,ns),ignore_index=True)
E.to_pickle(T+"/ev.pkl")
print(E.groupby(["task","run"]).size(), E.dtypes)
print(E.groupby(["task","cond"]).agg(n=("rt","size"),nrt=("rt","count"),acc=("acc","mean"),rtmin=("rt","min"),rtmed=("rt","median"),rtmax=("rt","max")))
print(E.groupby(["sub","task","run"]).size().unstack([1,2]).drop_duplicates())
print(E[["acc","resp","cresp"]].apply(lambda s:s.unique()))
big=E[E.rt>5000]; print("big",big.groupby("task").rt.describe().to_string()); print(big.head(10).to_string()); print("rt 2000-5000 per task",E[(E.rt<5000)].groupby("task").rt.quantile([0,.01,.99,1]).unstack())
print("big rt/1000 vs dur", (big.rt/1000/1000-big.duration).describe())
E["ok"]=(E.resp==E.cresp).astype(int); print("acc mismatch",(E.ok!=E.acc).groupby(E.task).sum(), "resp nan & acc",E[E.resp.isna()].acc.value_counts(), "rt nan vs resp nan",pd.crosstab(E.rt.isna(),E.resp.isna()))
print("onset grid"); 
for t,(p,o) in {"loc":(32,26),"mot":(32,26),"prememory":(22,14),"postmemory":(22,14)}.items():
    e=E[E.task==t]; r=e.onset-o-p*e.trial; print(t,r.groupby(e["sub"]).agg(["min","median","max"]).T.round(2).to_string()); print(e.duration.describe()[["min","50%","max"]].tolist())
# condition consistency
m=E[E.task=="mot"].groupby(["sub","stim"]).cond.agg(["nunique","size","first"]); print(m["nunique"].value_counts(),m["size"].value_counts())
for t in ["prememory","postmemory"]:
    q=E[E.task==t].merge(m.reset_index(),on=["sub","stim"],how="left"); print(t,pd.crosstab(q.cond,q["first"].fillna("absent")))
print(E.groupby(["sub","task","cond"]).size().unstack(0).to_string())
h=E.groupby(["sub","task","run"]).apply(lambda d:hash(tuple(d.stim)+tuple(d.rt.fillna(-1)))); print("dups",h.duplicated().sum())
print(E[E.rt.isna()].groupby(["sub","task"]).size().unstack().to_string())
E
v/bin/python -W ignore beh.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > fs.py <<'E'
import requests,zipfile,io,fsspec,time
r=requests.get("https://api.osf.io/v2/files/3bxqt/versions/").json()
for v in r.get("data",[]): print(v["id"],v["attributes"]["size"],v["attributes"]["date_created"],v["links"].get("download"), (v["attributes"].get("extra") or {}).get("hashes") or v["attributes"])
t=time.time()
fs=fsspec.filesystem("https"); h=fs.open("https://osf.io/download/3bxqt/?version=2",block_size=2**20)
z=zipfile.ZipFile(h); print(h.size)
for i in z.infolist():
    if "mri/" in i.filename or "label/" in i.filename: print(i.filename,i.file_size,i.compress_size)
print(time.time()-t)
E
v/bin/python fs.py; grep -n "3bxqt" -B3 -A6 v/lib/python3.12/site-packages/mne/datasets/config.py 2>/dev/null | head
```

```
task        run
loc         1      736
mot         1      575
            2      575
            3      575
postmemory  1      690
prememory   1      690
dtype: int64 onset       float64
duration    float64
stim            str
cond            str
rt          float64
acc           int64
resp            str
cresp           str
sub             str
task            str
run           int64
trial         int64
dtype: object
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://raw.githubusercontent.com/PrincetonUniversity/princeton-mvpa-toolbox/214b50db425aa5bbe3aeaa49bc088c9334787d0c/core/learn/train_ridge.m | head -150; curl -s "https://api.github.com/repos/PrincetonUniversity/princeton-mvpa-toolbox/git/trees/214b50db425aa5bbe3aeaa49bc088c9334787d0c?recursive=1" | grep -E "ridge|zscore_runs|maxclass"
```

```
2 195753120 2019-04-23T13:27:31.807881 https://osf.io/download/3bxqt/?revision=2 {'size': 195753120, 'content_type': 'application/octet-stream', 'date_created': '2019-04-23T13:27:31.807881', 'name': 'root.zip'}
1 195858394 2019-04-22T12:57:50.494061 https://osf.io/download/3bxqt/?revision=1 {'size': 195858394, 'content_type': 'application/octet-stream', 'date_created': '2019-04-22T12:57:50.494061', 'name': 'root.zip'}
Traceback (most recent call last):
  File "/tmp/claude-1001/fs.py", line 6, in <module>
    z=zipfile.ZipFile(h); print(h.size)
      ^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/zipfile/__init__.py", line 1396, in __init__
    self._RealGetContents()
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/zipfile/__init__.py", line 1463, in _RealGetContents
    raise BadZipFile("File is not a zip file")
zipfile.BadZipFile: File is not a zip file
Shell cwd was reset to
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > beh2.py <<'E'
import os,numpy as np,pandas as pd,zlib
T=os.environ["TMPDIR"];E=pd.read_pickle(T+"/ev.pkl")
E["cue"]=E.cond.str.startswith("targ"); E["hard"]=E.cond.str.contains("hard"); E["resp1"]=E.resp.notna()
E.loc[E.rt>5000,"rt"]/=1000
def bsr(d,seed=0,n=10000):
    d=np.asarray(d,float);r=np.random.default_rng(seed);return d.mean()/d[r.integers(0,len(d),(n,len(d)))].mean(1).std()
def show(l,d): print(f"{l:60s} BSR {bsr(d):7.2f} mean {np.mean(d):8.4f} n {len(d)} range [{d.min():.3f} {d.max():.3f}]")
for ph in ["loc","mot"]:
    P=E[E.task==ph]
    for nr in ["wrong","out"]:
        Q=P if nr=="wrong" else P[P.resp1]
        a=lambda q:q.groupby("sub").acc.mean()
        h=Q[Q.hard]; e=Q[~Q.hard]
        show(f"{ph} {nr} hard-.85 pooled",a(h)-.85);show(f"{ph} {nr} hard cues-.85",a(h[h.cue])-.85);show(f"{ph} {nr} hard mean of conds",(a(h[h.cue])+a(h[~h.cue]))/2-.85)
        show(f"{ph} {nr} 1-5 all",a(e)-a(h));show(f"{ph} {nr} 1-5 cues",a(e[e.cue])-a(h[h.cue]))
        show(f"{ph} {nr} cue-lure hard",a(h[h.cue])-a(h[~h.cue]))
        if ph=="loc": show(f"{ph} {nr} cue-lure easy",a(e[e.cue])-a(e[~e.cue]))
    for sel in ["all","correct"]:
        Q=P[P.resp1] if sel=="all" else P[P.acc==1]
        a=lambda q:q.groupby("sub").rt.median()
        h=Q[Q.hard]; e=Q[~Q.hard]
        show(f"{ph} RT {sel} 1-5 all",a(e)-a(h));show(f"{ph} RT {sel} 1-5 cues",a(e[e.cue])-a(h[h.cue]))
        show(f"{ph} RT {sel} cue-lure hard",a(h[h.cue])-a(h[~h.cue]))
        if ph=="loc": show(f"{ph} RT {sel} cue-lure easy",a(e[e.cue])-a(e[~e.cue]))
for t in ["postmemory","prememory"]:
    P=E[E.task==t]
    for nr in ["wrong","out"]:
        Q=P if nr=="wrong" else P[P.resp1]; A=Q.groupby(["sub","cond"]).acc.mean().unstack(); print(A.mean().round(3).to_dict())
        for x,y in [("hard","omit"),("easy","omit"),("hard","easy")]: show(f"{t} acc {nr} {x}-{y}",A[x]-A[y])
    for lab,Q in {"all":P[P.resp1],"correct":P[P.acc==1],"no late":P[P.resp1&(P.rt<2500)]}.items():
        for st in ["median","mean"]:
            A=Q.groupby(["sub","cond"]).rt.agg(st).unstack(); print(A.mean().round(0).to_dict())
            for x,y in [("hard","omit"),("easy","omit"),("hard","easy")]: show(f"{t} RT {lab} {st} {x}-{y}",A[x]-A[y])
E
v/bin/python beh2.py
```

```
loc wrong hard-.85 pooled                                    BSR    0.83 mean   0.0141 n 23 range [-0.100 0.150]
loc wrong hard cues-.85                                      BSR    0.36 mean   0.0087 n 23 range [-0.225 0.150]
loc wrong hard mean of conds                                 BSR    0.83 mean   0.0141 n 23 range [-0.100 0.150]
loc wrong 1-5 all                                            BSR    3.28 mean   0.0598 n 23 range [-0.062 0.250]
loc wrong 1-5 cues                                           BSR    3.13 mean   0.0815 n 23 range [-0.250 0.250]
loc wrong cue-lure hard                                      BSR   -0.29 mean  -0.0109 n 23 range [-0.375 0.250]
loc wrong cue-lure easy                                      BSR    1.27 mean   0.0326 n 23 range [-0.375 0.250]
loc out hard-.85 pooled                                      BSR    1.16 mean   0.0185 n 23 range [-0.100 0.150]
loc out hard cues-.85                                        BSR    0.36 mean   0.0087 n 23 range [-0.225 0.150]
loc out hard mean of conds                                   BSR    1.15 mean   0.0184 n 23 range [-0.100 0.150]
loc out 1-5 all                                              BSR    3.77 mean   0.0627 n 23 range [-0.062 0.200]
loc out 1-5 cues                                             BSR    3.35 mean   0.0862 n 23 range [-0.250 0.250]
loc out cue-lure hard                                        BSR   -0.53 mean  -0.0194 n 23 range [-0.375 0.250]
loc out cue-lure easy                                        BSR    1.07 mean   0.0272 n 23 range [-0.375 0.250]
loc RT all 1-5 all                                           BSR   -1.48 mean -40.8913 n 23 range [-432.000 172.000]
loc RT all 1-5 cues                                          BSR   -1.03 mean -33.9348 n 23 range [-443.500 268.500]
loc RT all cue-lure hard                                     BSR    0.42 mean   9.1304 n 23 range [-206.500 330.500]
loc RT all cue-lure easy                                     BSR   
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > fs2.py <<'E'
import zipfile,io,requests,time
for u in ["https://osf.io/download/3bxqt/?revision=2","https://files.osf.io/v1/resources/rxvq7/providers/osfstorage/5cbf1067353c580016a2e86f?version=2"]:
    r=requests.get(u,headers={"Range":"bytes=0-99"}); print(r.status_code,r.url[:200],r.headers.get("content-range"),r.content[:10])
t=time.time(); b=requests.get("https://osf.io/download/3bxqt/?revision=2").content; print(len(b),time.time()-t)
import hashlib; print(hashlib.md5(b).hexdigest())
z=zipfile.ZipFile(io.BytesIO(b))
for i in z.infolist():
    if "mri/" in i.filename: print(i.filename,i.file_size,i.compress_size)
E
v/bin/python fs2.py; pip download mne --no-deps -q -d $TMPDIR/x 2>/dev/null; unzip -p $TMPDIR/x/mne*.whl mne/datasets/config.py | grep -n fsaverage -A8 | head -60; unzip -p $TMPDIR/x/mne*.whl mne/datasets/_fsaverage/base.py | sed -n 1,140p
```

```
206 https://idvyorynw6xy.compat.objectstorage.us-ashburn-1.oraclecloud.com/cos-prod-osf-1-files-ash/1270f22cbbdc6590ceded4ac48f1f456641cf0fdb0906a821632763d02ac9d83?response-content-disposition=attachment bytes 0-99/195753120 b'PK\x03\x04\n\x00\x00\x00\x00\x00'
404 https://files.osf.io/v1/resources/rxvq7/providers/osfstorage/5cbf1067353c580016a2e86f?version=2 None b'{"message_'
195753120 4.45644736289978
5133fe92b7b8f03ae19219d5f46e4177
fsaverage/mri/ 0 0
fsaverage/mri/subcort.prob.mgz 600542 520892
fsaverage/mri/aseg.mgz 365387 303822
fsaverage/mri/aparc.a2005s+aseg.mgz 372869 302217
fsaverage/mri/lh.ribbon.mgz 96288 80567
fsaverage/mri/brainmask.mgz 1857807 1832621
fsaverage/mri/aparc.a2009s+aseg.mgz 366546 296530
fsaverage/mri/mni305.cor.mgz 3285050 3255464
fsaverage/mri/ribbon.mgz 178339 158340
fsaverage/mri/transforms/ 0 0
fsaverage/mri/transforms/talairach.xfm 115 62
fsaverage/mri/transforms/reg.mni152.2mm.dat 222 134
fsaverage/mri/transforms/bak/ 0 0
fsaverage/mri/seghead.mgz 124824 94616
fsaverage/mri/rh.ribbon.mgz 95806 79845
fsaverage/mri/subcort.prob.log 180077 7211
[... 110 more lines not kept]
```

**Agent**

Behaviour matches closely: fig4c gives 2.52 and 2.61 against the paper's 2.51 and 2.62. Next is the imaging helper, tried on one subject.

**Agent calls Bash**

```bash
date -u; mkdir -p entries/poppenk-2017; cat > entries/poppenk-2017/motmem.py <<'E'
"""Loading and measures for OpenNeuro ds002311 (Poppenk & Norman 2017).

Where each parameter comes from:
- "criterion": the claim's criterion in claims/poppenk-2017.yaml, which cites the paper or the toolbox;
- "paper": the passage named (doi:10.1162/jocn_a_01132);
- "substitute": a step the paper made with FreeSurfer v5.1 or AFNI, which cannot be installed from a
  locked Python environment, made here another way;
- "standard": a usual choice for a detail that is not expected to change a result.

Files are read into memory from the address the archive pins to the snapshot; nothing is written to disk.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_v, "1")      # one thread per process; subjects run in four processes

import gzip
import hashlib
import io
import re
import time
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor

import nibabel as nib
import numpy as np
import pandas as pd
import requests
from scipy import ndimage

DATASET, TAG = "ds002311", "1.1.0"
API = "https://openneuro.org/crn/graphql"
SUBJECTS = [f"{i:02d}" for i in range(1, 24)]
RUNS = [("loc", 1), ("mot", 1), ("mot", 2), ("mot", 3), ("prememory", 1), ("postmemory", 1)]
TR = 2.0                                # s; paper, fMRI data collection (the JSON of four runs says 1)
FSAVERAGE_URL = "https://osf.io/download/3bxqt/?revision=2"
FSAVERAGE_MD5 = "5133fe92b7b8f03ae19219d5f46e4177"


# ---------------------------------------------------------------- reading

def fetch(url, tries=5):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=300)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def list_files(tag=TAG):
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    r = requests.post(API, json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def func_name(sub, task, run, kind):
    r = f"_run-{run:02d}" if task == "mot" else ""
    return f"sub-{sub}/func/sub-{sub}_task-{task}{r}_{kind}"


def load_events(files):
    """All trials of all subjects. `rt_raw` is the file's value, `rt` is in ms (see `rt_ms`)."""
    def one(key):
        s, (task, run) = key
        b = fetch(files[func_name(s, task, run, "events.tsv")]["urls"][0])
        t = pd.read_csv(io.BytesIO(b), sep="\t", na_values=["n/a"], keep_default_na=False)
        t.insert(0, "sub", s)
        return t.assign(task=task, run=run, trial=np.arange(len(t)))
    with ThreadPoolExecutor(12) as ex:
        ev = pd.concat(ex.map(one, [(s, r) for s in SUBJECTS for r in RUNS]), ignore_index=True)
    ev["cue"] = ~ev.cond.str.startswith("lure")
    ev["targets"] = np.where(ev.cond.str.contains("hard"), 5, np.where(ev.cond == "omit", 0, 1))
    ev["answered"] = ev.resp.notna()
    ev = ev.rename(columns={"rt": "rt_raw"})
    ev["rt"] = rt_ms(ev.rt_raw)
    return ev


def rt_ms(rt):
    """RT in ms. Values above 10,000 are in microseconds: see the notebook's `finding-rt-units`."""
    return rt.where(~(rt > 10000), rt / 1000.0)


def load_nii(files, name):
    img = nib.Nifti1Image.from_bytes(gzip.decompress(fetch(files[name]["urls"][0])))
    return np.asanyarray(img.dataobj), img.affine


# ---------------------------------------------------------------- statistics

def seed(claim, k=0):
    """The protocol's seed for a claim; k = 1000, 2000, ... for the check of the seeds."""
    return zlib.crc32(f"poppenk-2017/{claim}".encode()) + k


def bsr(d, sd, n=10000):
    """Bootstrap ratio (paper, Significance testing): mean over participants divided by the standard
    deviation of that mean in 10,000 resamples of the participants with replacement."""
    d = np.asarray(d, float)
    rng = np.random.default_rng(sd)
    return d.mean() / d[rng.integers(0, len(d), (n, len(d)))].mean(1).std()


def bsr5(d, claim):
    """The ratio under the claim's seed and the four further seeds the protocol asks for."""
    return [bsr(d, seed(claim, k)) for k in (0, 1000, 2000, 3000, 4000)]


# ---------------------------------------------------------------- residual motion

def _rot(p):
    a, b, c = p
    ca, sa, cb, sb, cc, sc = np.cos(a), np.sin(a), np.cos(b), np.sin(b), np.cos(c), np.sin(c)
    rx = np.array([[1, 0, 0], [0, ca, -sa], [0, sa, ca]])
    ry = np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]])
    rz = np.array([[cc, -sc, 0], [sc, cc, 0], [0, 0, 1]])
    return rz @ ry @ rx


class Rigid:
    """Rigid-body alignment of volumes to a reference by Gauss-Newton on the squared difference
    (standard). `fit` returns (rx, ry, rz in radians, tx, ty, tz in mm) about the brain's centre."""

    def __init__(self, ref, zooms, smooth=1.0):
        self.z = np.asarray(zooms, float)
        self.smooth = smooth
        r = ndimage.gaussian_filter(ref.astype(np.float32), smooth)
        m = ndimage.binary_erosion(r > 0.35 * np.percentile(r, 98), iterations=1)
        m[:3], m[-3:], m[:, :3], m[:, -3:], m[:, :, :3], m[:, :, -3:] = 0, 0, 0, 0, 0, 0
        idx = np.argwhere(m)[::3]
        self.vox = idx.T.astype(float)
        self.mm = (idx * self.z).T
        self.c = self.mm.mean(1, keepdims=True)
        g = [np.gradient(r, axis=k)[tuple(idx.T)] / self.z[k] for k in range(3)]
        x = self.mm - self.c
        self.J = np.stack([g[2] * x[1] - g[1] * x[2], g[0] * x[2] - g[2] * x[0],
                           g[1] * x[0] - g[0] * x[1], g[0], g[1], g[2]], 1)
        self.r = r[tuple(idx.T)]

    def fit(self, vol, iters=6):
        v = ndimage.gaussian_filter(vol.astype(np.float32), self.smooth)
        R, t = np.eye(3), np.zeros((3, 1))
        for _ in range(iters):
            q = (R @ (self.mm - self.c) + t + self.c) / self.z[:, None]
            s = ndimage.map_coordinates(v, q, order=1, mode="nearest")
            s = s * (self.r @ s) / (s @ s)
            dp = np.linalg.lstsq(self.J, self.r - s, rcond=None)[0]
            R, t = _rot(dp[:3]) @ R, t + dp[3:, None]
        ang = np.array([np.arctan2(R[2, 1], R[2, 2]), -np.arcsin(R[2, 0]), np.arctan2(R[1, 0], R[0, 0])])
        return np.r_[ang, t[:, 0]]


def displacement(p, radius=50.0):
    """Framewise size of a rigid transform in mm (sum of absolute shifts, rotations on a 50 mm sphere)."""
    p = np.atleast_2d(p)
    return np.abs(p[:, 3:]).sum(1) + radius * np.abs(p[:, :3]).sum(1)


# ---------------------------------------------------------------- the recall mask

# criterion, classifier-above-chance, reading (3): labels behind the paper's named gyri
DK = {"precuneus": [25], "fusiform": [7], "parahippocampal": [16], "inferior frontal": [18, 19, 20],
      "cingulate": [2, 10, 23, 26], "inferior parietal": [8], "superior parietal": [29]}
DESTRIEUX = {"precuneus": [30], "fusiform": [21], "parahippocampal": [23], "inferior frontal": [12, 13, 14],
             "cingulate": [6, 7, 8, 9, 10], "inferior parietal": [25, 26], "superior parietal": [27]}
ATLASES = {"DK": ("aparc+aseg", DK, 1000, 2000), "Destrieux": ("aparc.a2009s+aseg", DESTRIEUX, 11100, 12100)}


def load_fsaverage():
    """FreeSurfer's average subject with its two parcellations, as MNE-Python distributes it."""
    b = fetch(FSAVERAGE_URL)
    assert hashlib.md5(b).hexdigest() == FSAVERAGE_MD5
    z = zipfile.ZipFile(io.BytesIO(b))
    out = {}
    for k in ("T1", "brainmask", "aparc+aseg", "aparc.a2009s+aseg"):
        img = nib.MGHImage.from_bytes(gzip.decompress(z.read(f"fsaverage/mri/{k}.mgz")))
        out[k] = (np.asarray(img.dataobj).astype(np.float32), img.affine)
    return out


def _ants(data, affine):
    import ants
    a = np.diag([-1, -1, 1, 1.0]) @ affine
    sp = np.linalg.norm(a[:3, :3], axis=0)
    return ants.from_numpy(np.asarray(data, dtype=np.float32), origin=a[:3, 3].tolist(), spacing=sp.tolist(),
                           direction=a[:3, :3] / sp)


def anatomy(t1, aff, fsavg, quick=1.5):
    """Grey matter and the two parcellations in the subject's T1 space (substitute for recon-all).

    fsaverage is registered to the T1 (affine, then symmetric diffeomorphic, at 1.5 mm); its brain mask and
    labels are carried over; the T1 inside the mask is split in three tissues; each cortical grey-matter voxel
    takes the nearest cortical label within 3 mm."""
    import ants
    fixed = _ants(t1, aff)
    low = ants.resample_image(fixed, (quick,) * 3, use_voxels=False, interp_type=0)
    mov = _ants(*fsavg["T1"])
    reg = ants.registration(low, mov, type_of_transform="SyN", reg_iterations=(40, 20, 10), random_seed=1)

    def carry(k):
        return ants.apply_transforms(fixed, _ants(*fsavg[k]), reg["fwdtransforms"],
                                     interpolator="nearestNeighbor").numpy()
    brain = carry("brainmask") > 0
    seg = ants.atropos(fixed, ants.from_numpy(brain.astype(np.float32), origin=fixed.origin, spacing=fixed.spacing,
                                              direction=fixed.direction), i="kmeans[3]", m="[0.1,1x1x1]", c="[5,0]")
    seg = seg["segmentation"].numpy()
    means = [t1[seg == k].mean() for k in (1, 2, 3)]
    gm = seg == 1 + int(np.argsort(means)[1])
    labels = {}
    for name, (vol, _, lh, rh) in ATLASES.items():
        lab = carry(vol).round().astype(int)
        dist, ind = ndimage.distance_transform_edt(lab == 0, return_indices=True)
        near = lab[tuple(ind)]
        near[(dist > 3) | ~gm] = 0
        labels[name] = near
    score = np.corrcoef(low.numpy()[low.numpy() > 0], reg["warpedmovout"].numpy()[low.numpy() > 0])[0, 1]
    for p in reg["fwdtransforms"] + reg["invtransforms"]:
        if os.path.exists(p):
            os.remove(p)
    return dict(gm=gm, brain=brain, labels=labels, reg_r=float(score), tissue_means=np.sort(means))


def epi_to_t1(mean_epi, epi_aff, t1, aff, brain):
    """Rigid EPI-to-T1 transform by mutual information. Returns a 4 x 4 matrix, EPI world to T1 world (RAS, mm),
    and the final metric (mutual information, larger is better)."""
    import ants
    fixed, mov = _ants(t1 * ndimage.binary_dilation(brain, iterations=2), aff), _ants(mean_epi, epi_aff)
    reg = ants.registration(mov, fixed, type_of_transform="Rigid", random_seed=1, aff_metric="mattes")
    tx = ants.read_transform(reg["fwdtransforms"][0])
    M = np.asarray(tx.parameters[:9]).reshape(3, 3)
    c, t = np.asarray(tx.fixed_parameters), np.asarray(tx.parameters[9:])
    A = np.eye(4)
    A[:3, :3], A[:3, 3] = M, t + c - M @ c          # maps points of the fixed image (EPI) to the T1, LPS
    F = np.diag([-1, -1, 1, 1.0])
    for p in set(reg["fwdtransforms"] + reg["invtransforms"]):
        if os.path.exists(p):
            os.remove(p)
    return F @ A @ F


def sample_t1(vol, aff, E2T, epi_aff, shape, order=0):
    """Values of a T1-space volume at the centre of every EPI voxel."""
    ijk = np.indices(shape).reshape(3, -1)
    q = np.linalg.inv(aff) @ E2T @ epi_aff @ np.vstack([ijk, np.ones(ijk.shape[1])])
    return ndimage.map_coordinates(vol, q[:3], order=order, mode="constant").reshape(shape)


def mutual_information(a, b, bins=32):
    h = np.histogram2d(a, b, bins=bins)[0]
    p = h / h.sum()
    px, py = p.sum(1, keepdims=True), p.sum(0, keepdims=True)
    k = p > 0
    return float((p[k] * np.log(p[k] / (px @ py)[k])).sum())


def recall_mask(labels, atlas):
    _, regions, lh, rh = ATLASES[atlas]
    ids = [b + i for v in regions.values() for i in v for b in (lh, rh)]
    return np.isin(labels, ids)


# ---------------------------------------------------------------- time series

def highpass(X, fwhm=160.0):
    """Gaussian-weighted local-line high-pass filter (paper: "high-pass filter (full-width half maximum =
    160 s)"; the local line is that of FSL's temporal filter, standard). Keeps each voxel's mean. X: time x voxels."""
    n = len(X)
    t = np.arange(n) * TR
    s = fwhm / np.sqrt(8 * np.log(2))
    d = t[None] - t[:, None]
    w = np.exp(-0.5 * (d / s) ** 2)
    s0, s1, s2 = w.sum(1), (w * d).sum(1), (w * d * d).sum(1)
    S = w * (s2[:, None] - s1[:, None] * d) / (s0 * s2 - s1 ** 2)[:, None]
    return X - S @ X + X.mean(0)


def despike(X, c1=2.5, c2=4.0, iters=12):
    """AFNI 3dDespike's rule (substitute for the program): an L1 fit of a quadratic and NT/30 pairs of
    sinusoids, then residuals beyond c1 = 2.5 scaled MADs squeezed below c2 = 4 with a tanh (its defaults).
    The L1 fit is made by iteratively reweighted least squares. Returns the series and the share changed."""
    n, nv = X.shape
    t = np.linspace(-1, 1, n)
    k = np.arange(1, n // 30 + 1)
    ph = np.pi * np.outer(np.arange(n) * 2.0 / n, k)
    B = np.linalg.qr(np.column_stack([np.ones(n), t, t ** 2, np.sin(ph), np.cos(ph)]))[0]
    q = B.shape[1]
    BB = (B[:, :, None] * B[:, None, :]).reshape(n, -1)
    beta = B.T @ X
    for _ in range(iters):
        r = X - B @ beta
        w = 1.0 / np.maximum(np.abs(r), 1e-2 * np.abs(r).mean(0) + 1e-6)
        A = (w.T @ BB).reshape(nv, q, q)
        beta = np.linalg.solve(A, (B.T @ (w * X)).T[:, :, None])[:, :, 0].T
    r = X - B @ beta
    sig = np.sqrt(np.pi / 2) * np.median(np.abs(r - np.median(r, 0)), 0) + 1e-9
    s = r / sig
    big = np.abs(s) > c1
    s2 = np.sign(s) * (c1 + (c2 - c1) * np.tanh((np.abs(s) - c1) / (c2 - c1)))
    return np.where(big, X - r + s2 * sig, X), float(big.mean())
E
cat > $TMPDIR/t1.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m,numpy as np
T=os.environ["TMPDIR"]; t0=time.time(); tick=lambda s:print(f"{time.time()-t0:6.1f} {s}",flush=True)
files=m.list_files(); fs=m.load_fsaverage(); tick("fsavg")
s=sys.argv[1]
t1,aff=m.load_nii(files,f"sub-{s}/anat/sub-{s}_T1w.nii.gz"); t1=t1.astype(np.float32)
an=m.anatomy(t1,aff,fs); tick(f"anat r={an['reg_r']:.3f} means {an['tissue_means']} gm cm3 {an['gm'].sum()/1000}")
d,ea=m.load_nii(files,m.func_name(s,"loc",1,"bold.nii.gz")); me=d.mean(-1); tick("loc")
R=m.Rigid(me,[3,3,3.9]); t=time.time(); P=np.array([R.fit(d[...,i]) for i in range(0,517,26)]); tick(f"motion/vol {(time.time()-t)/len(P):.3f}"); print(m.displacement(P).round(3))
# self test: shift
import scipy.ndimage as nd
print("test shift .3 vox x", R.fit(nd.shift(me,(.3,0,0),order=3)).round(4))
E2T=m.epi_to_t1(me,ea,t1,aff,an["brain"]); tick("epi2t1"); print(E2T.round(3))
for a in m.ATLASES:
    L=m.sample_t1(an["labels"][a],aff,E2T,ea,me.shape); k=m.recall_mask(L,a); print(a,k.sum(), "low epi", (me[k]<0.35*np.percentile(me,98)).sum())
pickle.dump(dict(me=me,ea=ea,t1=t1,aff=aff,an=an,E2T=E2T),open(f"{T}/an{s}.pkl","wb"))
import resource;print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6); tick("end")
E
$TMPDIR/v/bin/python $TMPDIR/t1.py 05
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rt.py <<'E'
import os,numpy as np,pandas as pd,itertools
T=os.environ["TMPDIR"];E=pd.read_pickle(T+"/ev.pkl")
E["cue"]=E.cond.str.startswith("targ"); E["hard"]=E.cond.str.contains("hard")
E.loc[E.rt>5000,"rt"]/=1000
def b(d): d=np.asarray(d,float);d=d[~np.isnan(d)];return round(d.mean()/(d.std()/len(d)**.5),2)
print("paper loc 1-5 -1.03, cue-lure5 .73, cue-lure1 .78 ; mot 1-5 -2.41 cue-lure -.88")
for fill in [None,0,3000]:
  for sel in ["all","corr"]:
    for st in ["median","mean"]:
      P=E.copy()
      if fill is not None: P["rt"]=P.rt.fillna(fill)
      if sel=="corr": P=P[P.acc==1]
      A=P[P.task=="loc"].groupby(["sub","cond"]).rt.agg(st).unstack(); B=P[P.task=="mot"].groupby(["sub","cond"]).rt.agg(st).unstack()
      C=P[P.task=="mot"].groupby(["sub","run","cond"]).rt.agg(st).groupby(["sub","cond"]).mean().unstack()
      print(fill,sel,st,"loc",b((A.targ_easy+A.lure_easy-A.targ_hard-A.lure_hard)/2),b(A.targ_hard-A.lure_hard),b(A.targ_easy-A.lure_easy),"mot",b(B.targ_easy-(B.targ_hard+B.lure_hard)/2),b(B.targ_easy-B.targ_hard),b(B.targ_hard-B.lure_hard),"perrun",b(C.targ_easy-(C.targ_hard+C.lure_hard)/2),b(C.targ_easy-C.targ_hard),b(C.targ_hard-C.lure_hard))
B=E[E.task=="mot"].groupby(["sub","cond"]).acc.mean().unstack(); print("mot acc 1-mean(conds)",b(B.targ_easy-(B.targ_hard+B.lure_hard)/2), "hard mean -.85", b((B.targ_hard+B.lure_hard)/2-.85))
print("mem acc paper -1.47 -.95 -.29")
for t in ["postmemory","prememory"]:
  for lab,f in {"late wrong":lambda p:p.assign(acc=p.acc*(p.rt<2500)),"plain":lambda p:p}.items():
    A=f(E[E.task==t]).groupby(["sub","cond"]).acc.mean().unstack(); print(t,lab,b(A.hard-A.omit),b(A.easy-A.omit),b(A.hard-A.easy),A.mean().round(3).to_dict())
E
$TMPDIR/v/bin/python $TMPDIR/rt.py
```

```
Thu Dec 31 03:46:38 UTC 2026
   4.8 fsavg
 258.3 anat r=0.712 means [ 18.826187  68.9366   104.88564 ] gm cm3 943.388
 261.6 loc
 261.8 motion/vol 0.011
[0.336 0.297 0.271 0.252 0.214 0.161 0.192 0.119 0.095 0.119 0.13  0.088
 0.13  0.136 0.127 0.146 0.182 0.295 0.314 0.367]
test shift .3 vox x [-2.000e-04  4.000e-04  3.000e-04  9.362e-01  9.000e-04 -2.090e-02]
 267.9 epi2t1
[[ 0.999  0.008 -0.048  0.155]
 [-0.008  1.     0.007  0.093]
 [ 0.048 -0.007  0.999 -1.248]
 [ 0.     0.     0.     1.   ]]
DK 3557 low epi 155
Destrieux 2867 low epi 150
2.815408
 268.3 end
```

```
paper loc 1-5 -1.03, cue-lure5 .73, cue-lure1 .78 ; mot 1-5 -2.41 cue-lure -.88
None all median loc -1.27 0.42 0.66 mot -1.89 -1.99 -0.39 perrun -2.39 -2.42 -0.71
None all mean loc -2.48 0.49 0.01 mot -3.33 -3.45 -0.54 perrun -3.29 -3.43 -0.46
None corr median loc -1.34 -1.64 0.72 mot -1.64 -1.78 0.25 perrun -2.2 -2.04 -0.68
None corr mean loc -1.5 -1.2 0.14 mot -2.75 -2.77 -0.71 perrun -2.51 -2.63 -0.66
0 all median loc -1.33 0.52 0.77 mot -2.01 -2.18 -0.25 perrun -2.56 -2.58 -0.78
0 all mean loc -2.7 0.86 0.29 mot -3.33 -3.38 -0.39 perrun -3.33 -3.38 -0.39
0 corr median loc -1.34 -1.64 0.72 mot -1.64 -1.78 0.25 perrun -2.2 -2.04 -0.68
0 corr mean loc -1.5 -1.2 0.14 mot -2.75 -2.77 -0.71 perrun -2.51 -2.63 -0.66
3000 all median loc -1.13 0.29 0.25 mot -1.78 -1.81 -0.52 perrun -2.12 -2.12 -0.74
3000 all mean loc -1.91 -0.39 -0.47 mot -2.61 -2.64 -0.85 perrun -2.61 -2.64 -0.85
3000 corr median loc -1.34 -1.64 0.72 mot -1.64 -1.78 0.25 perrun -2.2 -2.04 -0.68
3000 corr mean loc -1.5 -1.2 0.14 mot -2.75 -2.77 -0.71 perrun -2.51 -2.63 -0.66
mot acc 1-mean(conds) 6.3 hard mean -.85 1.51
mem acc paper -1.47 -.95 -.29
postmemory late wrong -1.48 -0.95 -0.3 {'easy': 0.726, 'hard': 0.717, 'omit': 0.761}
postmemory plain -0.43 -0.68 0.35 {'easy': 0.752, 'hard': 0.761, 'omit': 0.774}
prememory late wrong -0.95 -1.46 0.8 {'easy': 0.613, 'hard': 0.648, 'omit': 0.678}
prememory plain -1.8 -1.26 -0.45 {'easy': 0.67, 'hard': 0.652, 'omit': 0.717}
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m,numpy as np,ants
T=os.environ["TMPDIR"]; D=pickle.load(open(T+"/an05.pkl","rb")); fs=m.load_fsaverage(); q=float(sys.argv[1]); it=eval(sys.argv[2]); typ=sys.argv[3]
t=time.time(); fx=m._ants(D["t1"],D["aff"]); low=ants.resample_image(fx,(q,)*3,use_voxels=False,interp_type=0); mv=m._ants(*fs["T1"])
mv=ants.resample_image(mv,(q,)*3,use_voxels=False,interp_type=0)
r=ants.registration(low,mv,type_of_transform=typ,reg_iterations=it,random_seed=1); tr=time.time()-t
x=r["warpedmovout"].numpy(); l=low.numpy(); 
br=ants.apply_transforms(fx,m._ants(*fs["brainmask"]),r["fwdtransforms"],interpolator="nearestNeighbor").numpy()>0
lab=ants.apply_transforms(fx,m._ants(*fs["aparc+aseg"]),r["fwdtransforms"],interpolator="nearestNeighbor").numpy()
wm=np.isin(lab,[2,41]);gm=lab>=1000
print(sys.argv[1:],round(tr,1),"r",round(np.corrcoef(l[l>0],x[l>0])[0,1],3),"T1 in warped wm/gm",D["t1"][wm].mean().round(1),D["t1"][gm].mean().round(1),"wm frac >87",(D["t1"][wm]>87).mean().round(3),"gm in 44-87",((D["t1"][gm]>44)&(D["t1"][gm]<87)).mean().round(3), "agree with prior labels", (np.round(lab)==0).mean().round(3))
E
cd $TMPDIR; export OMP_NUM_THREADS=1 ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1; (v/bin/python t2.py 1.5 "(40,20,10)" SyN & v/bin/python t2.py 2 "(40,20,10)" SyN & v/bin/python t2.py 2 "(100,50,20)" SyN & v/bin/python t2.py 2 "(40,20,10)" SyNCC & wait); date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q.py <<'E'
import sys,os,pickle; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m,numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
T=os.environ["TMPDIR"]; D=pickle.load(open(T+"/an05.pkl","rb")); an=D["an"]; me=D["me"]
L=m.sample_t1(an["labels"]["DK"],D["aff"],D["E2T"],D["ea"],me.shape); k=m.recall_mask(L,"DK"); t1e=m.sample_t1(D["t1"],D["aff"],D["E2T"],D["ea"],me.shape,1)
fig,ax=plt.subplots(3,7,figsize=(21,9))
for j,z in enumerate([9,12,15,19,22,26,30]):
    ax[0,j].imshow(me[:,::-1,z].T,cmap="gray");ax[0,j].contour(k[:,::-1,z].T,[.5],colors="r",linewidths=.7)
    ax[1,j].imshow(t1e[:,::-1,z].T,cmap="gray");ax[1,j].contour(k[:,::-1,z].T,[.5],colors="r",linewidths=.7)
    y=60+20*j; ax[2,j].imshow(D["t1"][:,y,:],cmap="gray"); ax[2,j].contour(m.recall_mask(an["labels"]["DK"],"DK")[:,y,:],[.5],colors="r",linewidths=.6)
[a.axis("off") for a in ax.flat];plt.tight_layout();plt.savefig(T+"/q.png",dpi=50)
E
$TMPDIR/v/bin/python $TMPDIR/q.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/q.png"
}
```

```
['2', '(40,20,10)', 'SyN'] 121.0 r 0.703 T1 in warped wm/gm 97.4 77.2 wm frac >87 0.747 gm in 44-87 0.663 agree with prior labels 0.936
['2', '(100,50,20)', 'SyN'] 192.1 r 0.681 T1 in warped wm/gm 98.2 77.5 wm frac >87 0.764 gm in 44-87 0.663 agree with prior labels 0.937
['1.5', '(40,20,10)', 'SyN'] 257.0 r 0.728 T1 in warped wm/gm 98.2 76.9 wm frac >87 0.763 gm in 44-87 0.682 agree with prior labels 0.935
['2', '(40,20,10)', 'SyNCC'] 2636.4 r 0.755 T1 in warped wm/gm 98.1 75.0 wm frac >87 0.76 gm in 44-87 0.696 agree with prior labels 0.933
Thu Dec 31 04:35:42 UTC 2026
Shell cwd was reset to
```

```
(Bash completed with no output)
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/fm.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m,numpy as np; from scipy import ndimage as nd
T=os.environ["TMPDIR"]; D=pickle.load(open(T+"/an05.pkl","rb")); files=m.list_files(); me=D["me"].astype(np.float32); an=D["an"]
fm,_=m.load_nii(files,"sub-05/fmap/sub-05_fieldmap.nii.gz")
br=ndb=nd.binary_dilation(an["brain"],iterations=1)
def score(img):
    E=m.epi_to_t1(img,D["ea"],D["t1"],D["aff"],an["brain"])
    b=m.sample_t1(an["brain"].astype(float),D["aff"],E,D["ea"],me.shape)>.5
    t=m.sample_t1(D["t1"],D["aff"],E,D["ea"],me.shape,1)
    hot=b&(np.abs(nd.gaussian_filter(fm,1))>150)&(np.abs(fm)<1000)
    return m.mutual_information(img[b],t[b]),m.mutual_information(img[hot],t[hot]),hot.sum()
b0=m.sample_t1(an["brain"].astype(float),D["aff"],D["E2T"],D["ea"],me.shape)>.5
med=np.median(fm[b0]); f=np.where(nd.binary_dilation(b0),fm-med,0); f=nd.gaussian_filter(f,.7); print("median",med,"pct in brain",np.percentile(fm[b0],[1,5,50,95,99]).round())
ii=np.indices(me.shape).astype(float)
for ax in (1,0):
    for s in (-.004,-.002,0,.002,.004):
        t=time.time();c=ii.copy(); c[ax]+=s*f; print(ax,s,[round(float(v),4) for v in score(nd.map_coordinates(me,c,order=3))],round(time.time()-t,1),flush=True)
E
timeout 240 $TMPDIR/v/bin/python $TMPDIR/fm.py; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ts.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m,numpy as np
T=os.environ["TMPDIR"]; D=pickle.load(open(T+"/an05.pkl","rb")); files=m.list_files()
L=m.sample_t1(D["an"]["labels"]["DK"],D["aff"],D["E2T"],D["ea"],D["me"].shape); k=m.recall_mask(L,"DK")
out={}
for tr in [("loc",1),("mot",1)]:
    d,_=m.load_nii(files,m.func_name("05",*tr,"bold.nii.gz")); X=d[k].T.astype(np.float64); 
    # low-frequency power of the deposited series
    Z=X-X.mean(0); P=(np.abs(np.fft.rfft(Z,axis=0))**2).mean(1); fr=np.fft.rfftfreq(len(X),2.0); print(tr,"share power <1/160Hz",P[(fr>0)&(fr<1/160)].sum()/P[1:].sum(),"1/160-1/80",P[(fr>=1/160)&(fr<1/80)].sum()/P[1:].sum(), "0var",(X.std(0)==0).sum(), "max |z|",np.abs(Z/Z.std(0)).max())
    t=time.time(); H=m.highpass(X); t1=time.time(); Y,fz=m.despike(H); print("hp",round(t1-t,2),"desp",round(time.time()-t1,2),"share",fz, "after max z",np.abs((Y-Y.mean(0))/Y.std(0)).max(), "sd before/after",X.std(0).mean(),H.std(0).mean(),Y.std(0).mean())
    out[tr]=Y
pickle.dump(out,open(T+"/ts05.pkl","wb"))
E
OMP_NUM_THREADS=1 timeout 200 $TMPDIR/v/bin/python $TMPDIR/ts.py
```

```
median -44.27339 pct in brain [-858. -426.  -44.  292.  765.]
1 -0.004 [0.3456, 0.2789, 15971.0] 7.2
1 -0.002 [0.3182, 0.2694, 15864.0] 6.0
1 0 [0.3792, 0.3217, 15929.0] 6.2
1 0.002 [0.3789, 0.3138, 15891.0] 6.0
1 0.004 [0.3163, 0.2637, 15739.0] 6.1
0 -0.004 [0.3494, 0.2702, 15768.0] 6.1
0 -0.002 [0.3689, 0.2981, 15791.0] 6.1
0 0 [0.3851, 0.3267, 15971.0] 6.0
0 0.002 [0.3799, 0.3097, 15842.0] 6.1
0 0.004 [0.3065, 0.2628, 16199.0] 6.1
Thu Dec 31 04:37:00 UTC 2026
```

```
('loc', 1) share power <1/160Hz 0.46519783604361703 1/160-1/80 0.037732216436966975 0var 0 max |z| 4.625347522438237
hp 0.05 desp 2.04 share 0.04895134175725638 after max z 4.296493716692074 sd before/after 14.574979959716194 10.773605016521405 10.733608916233967
('mot', 1) share power <1/160Hz 0.40318912040154226 1/160-1/80 0.051227152838316595 0var 0 max |z| 4.62092891219772
hp 0.03 desp 1.14 share 0.05269803586737332 after max z 4.535339289242566 sd before/after 11.6188808421854 9.289652313897799 9.244821812049263
```

**Agent calls Bash**

```bash
cd entries/poppenk-2017; python - <<'E'
p="motmem.py"; s=open(p).read()
a=s.index("def anatomy("); b=s.index("def epi_to_t1(")
s=s[:a]+'''def _kmeans3(x, iters=30):
    """Centres of three intensity classes (Lloyd's algorithm from the 10th, 50th and 90th percentiles)."""
    x = x[:: max(1, len(x) // 200000)]
    c = np.percentile(x, [10, 50, 90])
    for _ in range(iters):
        k = np.abs(x[:, None] - c).argmin(1)
        c = np.array([x[k == j].mean() for j in range(3)])
    return np.sort(c)


def anatomy(t1, aff, fsavg, mm=2.0):
    """Grey matter and the two parcellations in the subject's T1 space (substitute for recon-all).

    fsaverage is registered to the T1 (affine, then symmetric diffeomorphic, at 2 mm); its brain mask and labels
    are carried over; the T1 inside the mask is split in three intensity classes, the middle one being grey
    matter; each grey-matter voxel takes the nearest label of the parcellation within 3 mm."""
    import ants
    fixed = _ants(t1, aff)
    low, mov = (ants.resample_image(x, (mm,) * 3, use_voxels=False, interp_type=0) for x in (fixed, _ants(*fsavg["T1"])))
    reg = ants.registration(low, mov, type_of_transform="SyN", reg_iterations=(40, 20, 10), random_seed=1)

    def carry(k):
        return ants.apply_transforms(fixed, _ants(*fsavg[k]), reg["fwdtransforms"],
                                     interpolator="nearestNeighbor").numpy()
    brain = carry("brainmask") > 0
    c = _kmeans3(t1[brain])
    gm = brain & (t1 > c[:2].mean()) & (t1 < c[1:].mean())
    labels = {}
    for name, (vol, _, lh, rh) in ATLASES.items():
        lab = carry(vol).round().astype(np.int32)
        dist, ind = ndimage.distance_transform_edt(lab == 0, return_indices=True)
        near = lab[tuple(ind)]
        near[(dist > 3) | ~gm] = 0
        labels[name] = near
    x, y = low.numpy(), reg["warpedmovout"].numpy()
    score = float(np.corrcoef(x[x > 0], y[x > 0])[0, 1])
    for p in set(reg["fwdtransforms"] + reg["invtransforms"]):
        if os.path.exists(p):
            os.remove(p)
    return dict(brain=brain, labels=labels, reg_r=score, tissue_means=c)


'''+s[b:]
s+='''

# ---------------------------------------------------------------- one participant's images

UNWARP = (-0.004, -0.002, 0.0, 0.002, 0.004)     # voxels per rad/s tried in the distortion check


def distortion_check(mean_epi, epi_aff, fmap, t1, aff, brain, E2T):
    """Mutual information of the mean EPI with the T1 after shifting it along the phase-encoding axis (second
    axis) in proportion to the fieldmap. A peak at 0 means the deposited images need no further correction."""
    inb = sample_t1(brain.astype(float), aff, E2T, epi_aff, mean_epi.shape) > 0.5
    f = np.where(ndimage.binary_dilation(inb), fmap - np.median(fmap[inb]), 0)
    f = ndimage.gaussian_filter(f, 0.7)
    grid = np.indices(mean_epi.shape).astype(float)
    out = []
    for s in UNWARP:
        g = grid.copy()
        g[1] += s * f
        img = ndimage.map_coordinates(mean_epi, g, order=3)
        E = epi_to_t1(img, epi_aff, t1, aff, brain)
        b = sample_t1(brain.astype(float), aff, E, epi_aff, img.shape) > 0.5
        out.append(mutual_information(img[b], sample_t1(t1, aff, E, epi_aff, img.shape, 1)[b]))
    return out


def subject_series(sub, files, fsavg):
    """Filtered and despiked time series of the recall masks' voxels for the six runs, and checks."""
    t1, aff = load_nii(files, f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz")
    t1 = t1.astype(np.float32)
    an = anatomy(t1, aff, fsavg)
    out = dict(sub=sub, reg_r=an["reg_r"], tissue_means=an["tissue_means"], runs={}, checks={})
    for task, run in RUNS:
        d, ea = load_nii(files, func_name(sub, task, run, "bold.nii.gz"))
        mean = d.mean(-1, dtype=np.float64).astype(np.float32)
        if task == "loc":
            first, zooms = mean, nib.affines.voxel_sizes(ea)
            E2T = epi_to_t1(mean, ea, t1, aff, an["brain"])
            fmap, _ = load_nii(files, f"sub-{sub}/fmap/sub-{sub}_fieldmap.nii.gz")
            out["fmap_range"] = [float(fmap.min()), float(fmap.max())]
            out["unwarp_mi"] = distortion_check(mean, ea, fmap.astype(np.float32), t1, aff, an["brain"], E2T)
            masks = {a: recall_mask(sample_t1(an["labels"][a], aff, E2T, ea, mean.shape), a) for a in ATLASES}
            union = np.logical_or.reduce(list(masks.values()))
            rigid = Rigid(mean, zooms)
            out["epi_affine"], out["E2T"] = ea, E2T
            out["qc"] = dict(mean=mean, t1=sample_t1(t1, aff, E2T, ea, mean.shape, 1), mask=masks["DK"])
        p = np.array([rigid.fit(d[..., i]) for i in range(0, d.shape[-1], 20)])
        X = d[union].T.astype(np.float64)
        z = np.abs(np.fft.rfft(X - X.mean(0), axis=0)) ** 2
        fr = np.fft.rfftfreq(len(X), TR)
        out["checks"][task, run] = dict(
            volumes=d.shape[-1], dtype=str(d.dtype), minimum=float(d.min()), shift=displacement(p),
            fractional=bool((d[..., 5] % 1 != 0).any()), blank=float((d[..., 5] == 0).mean()), same_affine=bool(np.allclose(ea, out["epi_affine"])),
            slow_share=float(z[(fr > 0) & (fr < 1 / 160)].sum() / z[1:].sum()))
        blank = (X == 0).any(0) | (X.std(0) == 0)
        Y, changed = despike(highpass(X))
        out["checks"][task, run]["despiked"] = changed
        out["runs"][task, run] = Y.astype(np.float32)
        out["blank"] = out.get("blank", 0) | blank
        del d, X, Y, z
    keep = ~out.pop("blank")
    out["dropped"] = int((~keep).sum())
    out["masks"] = {a: masks[a][union][keep] for a in ATLASES}
    out["runs"] = {k: v[:, keep] for k, v in out["runs"].items()}
    return out
'''
open(p,"w").write(s)
E
cat > $TMPDIR/run.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m, resource
from concurrent.futures import ProcessPoolExecutor
T=os.environ["TMPDIR"]
def go(s):
    p=f"{T}/ser{s}.pkl"
    if os.path.exists(p): return s,"cached"
    t=time.time(); r=m.subject_series(s,FILES,FS); pickle.dump(r,open(p+".tmp","wb")); os.rename(p+".tmp",p)
    return s,round(time.time()-t),round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2),r["masks"]["DK"].sum(),r["dropped"],round(r["reg_r"],3),[round(x,3) for x in r["unwarp_mi"]],{k:round(float(v["shift"].max()),2) for k,v in r["checks"].items()}
FILES=m.list_files(); FS=m.load_fsaverage()
if __name__=="__main__":
    t=time.time()
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(go,sys.argv[1:]): print(*r,flush=True)
    print(time.time()-t)
E
cd ~/work/encore-registry/encore-registry; timeout 700 $TMPDIR/v/bin/python $TMPDIR/run.py 01 02 03 05; free -g | head -2; date -u
```

```
01 199 2.18 0 0 0.746 [0.395, 0.412, 0.403, 0.43, 0.412] {('loc', 1): 0.39, ('mot', 1): 1.67, ('mot', 2): 1.6, ('mot', 3): 1.07, ('prememory', 1): 2.43, ('postmemory', 1): 1.41}
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 264, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 213, in _process_chunk
    return [fn(*args) for args in chunk]
            ^^^^^^^^^
  File "/tmp/claude-1001/run.py", line 8, in go
    t=time.time(); r=m.subject_series(s,FILES,FS); pickle.dump(r,open(p+".tmp","wb")); os.rename(p+".tmp",p)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/poppenk-2017/motmem.py", line 341, in subject_series
    t1, aff = load_nii(files, f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz")
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/poppenk-2017/motmem.py", line 91, in load_nii
    img = nib.Nifti1Image.from_bytes(gzip.decompress(fetch(files[name]["urls"][0])))
                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/gzip.py", line 649, in decompress
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/md5.py <<'E'
import sys,os,hashlib,gzip,requests; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m
from concurrent.futures import ThreadPoolExecutor
F=m.list_files(); ns=[n for n in F if n.endswith(("T1w.nii.gz","fieldmap.nii.gz"))]
def g(n):
    b=requests.get(F[n]["urls"][0]); c=b.content; ok=hashlib.md5(c).hexdigest() in F[n]["id"]
    try: gzip.decompress(c); z="ok"
    except Exception as e: z=str(e)
    return n,F[n]["size"],len(c),ok,z,b.headers.get("content-encoding"),b.headers.get("content-type")
for k in range(2):
    with ThreadPoolExecutor(8) as ex: R=list(ex.map(g,ns))
    print(len(R)); [print(*r) for r in R if not r[3] or r[4]!="ok"]
E
timeout 170 $TMPDIR/v/bin/python $TMPDIR/md5.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c01.py <<'E'
import sys,os,pickle; T=os.environ["TMPDIR"]
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
D=pickle.load(open(T+"/ser01.pkl","rb")); print(D["tissue_means"],{a:len(v) for a,v in D["masks"].items()},D["dropped"],D["fmap_range"]); print(D["E2T"].round(2))
for k,v in D["checks"].items(): print(k,{a:(b if a!="shift" else b.round(2)) for a,b in v.items()})
q=D["qc"]; fig,ax=plt.subplots(2,6,figsize=(18,6))
for j,z in enumerate([9,12,17,22,26,30]):
    for i,im in enumerate([q["mean"],q["t1"]]): ax[i,j].imshow(im[:,::-1,z].T,cmap="gray")
plt.tight_layout();plt.savefig(T+"/q01.png",dpi=45)
E
$TMPDIR/v/bin/python $TMPDIR/c01.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/q01.png"
}
```

```
46
sub-20/fmap/sub-20_fieldmap.nii.gz 309426 309426 True Error -3 while decompressing data: invalid distance too far back None application/gzip
sub-19/fmap/sub-19_fieldmap.nii.gz 314260 314260 True Error -3 while decompressing data: invalid distance too far back None application/gzip
sub-17/fmap/sub-17_fieldmap.nii.gz 310678 310678 True Error -3 while decompressing data: invalid bit length repeat None application/gzip
sub-16/fmap/sub-16_fieldmap.nii.gz 314072 314072 True Error -3 while decompressing data: invalid distance too far back None application/gzip
sub-16/anat/sub-16_T1w.nii.gz 3066058 3066058 True Error -3 while decompressing data: invalid distance code None application/gzip
sub-12/fmap/sub-12_fieldmap.nii.gz 313037 313037 True Error -3 while decompressing data: invalid distance too far back None application/gzip
sub-11/fmap/sub-11_fieldmap.nii.gz 314456 314456 True Error -3 while decompressing data: invalid distance too far back None application/gzip
sub-04/fmap/sub-04_fieldmap.nii.gz 309486 309486 True Error -3 while decompressing data: invalid bit length repeat None application/gzip
sub-03/fmap/sub-03_fieldmap.nii.gz 315287 315287 True Error -3 while decompressing data: invalid bit length repeat None application/gzip
sub-02/fmap/sub-02_fieldmap.nii.gz 310685 310685 True Error -3 while decompressing data: invalid distance too far back None application/gzip
sub-02/anat/sub-02_T1w.nii.gz 4101087 4101087 True Error -3 while decompressing data: invalid stored block lengths None application/gzip
46
sub-20/fmap/sub-20_fieldmap.nii.gz 309426 309426 True Error -3 while decompressing data: invalid distance too far back None application/gzip
sub-19/fmap/sub-19_fieldmap.nii.gz 314260 314260 True Error -3 while decompressing data: invalid distance too far back None application/gzip
sub-17/fmap/sub-17_fieldmap.nii.gz 310678 310678 True Error -3 while decompressing data: invalid bit length repeat None application/gzip
sub-16/fmap/sub-16_fieldmap.nii.gz 314072 314072 Tr
[... 7 more lines not kept]
```

```
[ 18.121805  66.09671  103.97417 ] {'DK': 3489, 'Destrieux': 3489} 0 [-1277.069091796875, 1275.8218994140625]
[[ 1.   -0.04 -0.06 -1.99]
 [ 0.04  1.   -0.05 -1.77]
 [ 0.06  0.05  1.   -0.02]
 [ 0.    0.    0.    1.  ]]
('loc', 1) {'volumes': 517, 'dtype': 'float32', 'minimum': -215.35357666015625, 'shift': array([0.24, 0.16, 0.11, 0.14, 0.1 , 0.12, 0.12, 0.08, 0.13, 0.22, 0.24,
       0.38, 0.17, 0.13, 0.34, 0.39, 0.19, 0.31, 0.21, 0.12, 0.2 , 0.13,
       0.21, 0.21, 0.17, 0.16]), 'fractional': True, 'blank': 0.036051432291666664, 'same_affine': True, 'slow_share': 0.4283560878636758, 'despiked': 0.07407696917585138}
('mot', 1) {'volumes': 405, 'dtype': 'float32', 'minimum': -116.91519927978516, 'shift': array([1.61, 1.67, 1.56, 1.44, 1.41, 1.49, 1.49, 1.49, 1.49, 1.6 , 1.65,
       1.54, 1.46, 1.54, 1.46, 1.45, 1.53, 1.59, 1.61, 1.57, 1.39]), 'fractional': True, 'blank': 0.06167941623263889, 'same_affine': True, 'slow_share': 0.3552503561869476, 'despiked': 0.06589315980736636}
('mot', 2) {'volumes': 405, 'dtype': 'float32', 'minimum': -106.21926879882812, 'shift': array([1.16, 1.12, 1.25, 1.56, 1.45, 1.46, 1.4 , 1.46, 1.47, 1.21, 1.01,
       1.21, 1.22, 1.6 , 1.47, 1.26, 1.5 , 1.25, 1.35, 1.19, 1.37]), 'fractional': True, 'blank': 0.05953640407986111, 'same_affine': True, 'slow_share': 0.2902221782149458, 'despiked': 0.06298525524664819}
('mot', 3) {'volumes': 405, 'dtype': 'float32', 'minimum': -91.46856689453125, 'shift': array([0.85, 0.91, 0.87, 0.89, 0.87, 1.01, 0.96, 0.67, 0.69, 1.04, 1.07,
       0.88, 0.76, 0.66, 0.66, 0.73, 0.84, 0.9 , 0.98, 0.74, 0.91]), 'fractional': True, 'blank': 0.06654188368055555, 'same_affine': True, 'slow_share': 0.2918882167258766, 'despiked': 0.06082042680877113}
('prememory', 1) {'volumes': 335, 'dtype': 'float32', 'minimum': -71.8222427368164, 'shift': array([2.34, 2.33, 2.32, 2.23, 2.33, 2.27, 2.31, 2.27, 2.25, 2.24, 2.17,
       2.16, 2.17, 2.26, 2.35, 2.3 , 2.43]), 'fractional': True, 'blank': 0.06278483072916667, 'same_a
[... 2 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/gz.py <<'E'
import sys,os,zlib,requests,subprocess,struct; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m, numpy as np
F=m.list_files(); F0=m.list_files("1.0.0")
for n in ["sub-02/anat/sub-02_T1w.nii.gz","sub-16/anat/sub-16_T1w.nii.gz","sub-02/fmap/sub-02_fieldmap.nii.gz","sub-01/anat/sub-01_T1w.nii.gz","sub-03/fmap/sub-03_fieldmap.nii.gz"]:
    c=m.fetch(F[n]["urls"][0]); d=zlib.decompressobj(31); out=b""; pos=0
    try:
        for i in range(0,len(c),64): out+=d.decompress(c[i:i+64]); pos=i
    except Exception as e: print(e)
    p=subprocess.run(["gzip","-dc"],input=c,capture_output=True)
    print(n,"same id in 1.0.0:",F0.get(n,{}).get("id")==F[n]["id"],"decoded",len(out),"of; fail at byte",pos,"of",len(c),"isize",struct.unpack("<I",c[-4:]),"gzip:",len(p.stdout),p.stderr[:80], c[:16].hex(), "members", c.count(b"\x1f\x8b\x08"))
    import collections; h=np.bincount(np.frombuffer(c,np.uint8),minlength=256); print("  byte hist min/max",h.min(),h.max(), "EFBFBD", c.count(b"\xef\xbf\xbd"),"0d0a",c.count(b"\r\n"),"0a",c.count(b"\n"),"0d",c.count(b"\r"))
E
timeout 100 $TMPDIR/v/bin/python $TMPDIR/gz.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dk.py <<'E'
import os,pickle,numpy as np; T=os.environ["TMPDIR"]; D=pickle.load(open(T+"/ser01.pkl","rb"))
for a,v in D["masks"].items(): print(a,v.dtype,v.sum(),v.shape)
q=D["qc"]["mask"]; print(q.sum())
E
$TMPDIR/v/bin/python $TMPDIR/dk.py; which pigz 7z libdeflate-gunzip
```

```
Error -3 while decompressing data: invalid stored block lengths
sub-02/anat/sub-02_T1w.nii.gz same id in 1.0.0: True decoded 955117 of; fail at byte 16512 of 4101087 isize (16777568,) gzip: 950272 b'\ngzip: stdin: invalid compressed data--format violated\n' 1f8b0808c6b3c15d02ff7375622d3032 members 1
  byte hist min/max 0 24973 EFBFBD 2 0d0a 66 0a 16523 0d 13997
Error -3 while decompressing data: invalid distance code
sub-16/anat/sub-16_T1w.nii.gz same id in 1.0.0: True decoded 1704785 of; fail at byte 77888 of 3066058 isize (16777568,) gzip: 1703936 b'\ngzip: stdin: invalid compressed data--format violated\n' 1f8b0808d3dac15d02ff7375622d3136 members 1
  byte hist min/max 0 18493 EFBFBD 1 0d0a 41 0a 12049 0d 10536
Error -3 while decompressing data: invalid distance too far back
sub-02/fmap/sub-02_fieldmap.nii.gz same id in 1.0.0: True decoded 82 of; fail at byte 64 of 310685 isize (590176,) gzip: 0 b'\ngzip: stdin: invalid compressed data--format violated\n' 1f8b0800000000000003acdd67b455c5 members 1
  byte hist min/max 0 2264 EFBFBD 0 0d0a 3 0a 526 0d 1107
sub-01/anat/sub-01_T1w.nii.gz same id in 1.0.0: True decoded 16777568 of; fail at byte 2975872 of 2975912 isize (16777568,) gzip: 16777568 b'' 1f8b0808feb1c15d02ff7375622d3031 members 1
  byte hist min/max 8550 19115 EFBFBD 1 0d0a 50 0a 11773 0d 10454
Error -3 while decompressing data: invalid bit length repeat
sub-03/fmap/sub-03_fieldmap.nii.gz same id in 1.0.0: True decoded 0 of; fail at byte 0 of 315287 isize (590176,) gzip: 0 b'\ngzip: stdin: invalid compressed data--format violated\n' 1f8b0800000000000003ac9d65b8d7d5 members 1
  byte hist min/max 0 2343 EFBFBD 0 0d0a 0 0a 630 0d 1142
```

```
Exit code 1
DK bool 0 (3489,)
Destrieux bool 3489 (3489,)
2845
/usr/bin/pigz
/usr/bin/7z
```

**Agent calls Bash**

```bash
cat > $TMPDIR/by.py <<'E'
import sys,os; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m, numpy as np
F=m.list_files()
for n in sorted(F):
    if not n.endswith(("T1w.nii.gz","fieldmap.nii.gz")): continue
    c=np.frombuffer(m.fetch(F[n]["urls"][0]),np.uint8); h=np.bincount(c,minlength=256); med=np.median(h)
    lo=[(hex(i),int(h[i])) for i in np.where(h<.35*med)[0]]; hi=[(hex(i),round(h[i]/med,2)) for i in np.where(h>1.6*med)[0]]
    print(n[7:],"median",med,"low",lo,"high",hi)
E
timeout 120 $TMPDIR/v/bin/python $TMPDIR/by.py
```

```
anat/sub-01_T1w.nii.gz median 11718.5 low [] high [('0x0', np.float64(1.63))]
fmap/sub-01_fieldmap.nii.gz median 1196.0 low [] high [('0x3f', np.float64(1.66)), ('0x7e', np.float64(1.65)), ('0x7f', np.float64(1.7)), ('0x9f', np.float64(1.67)), ('0xbf', np.float64(1.76)), ('0xcf', np.float64(1.84)), ('0xdf', np.float64(1.64)), ('0xe7', np.float64(1.84)), ('0xee', np.float64(1.63)), ('0xef', np.float64(1.76)), ('0xf3', np.float64(1.65)), ('0xf7', np.float64(1.74)), ('0xf8', np.float64(1.63)), ('0xf9', np.float64(1.64)), ('0xfc', np.float64(1.66)), ('0xfe', np.float64(1.68)), ('0xff', np.float64(1.99))]
anat/sub-02_T1w.nii.gz median 16172.0 low [('0x20', 0)] high []
fmap/sub-02_fieldmap.nii.gz median 1205.5 low [('0x20', 0)] high [('0x7f', np.float64(1.7)), ('0xbf', np.float64(1.64)), ('0xcf', np.float64(1.68)), ('0xdf', np.float64(1.63)), ('0xe7', np.float64(1.67)), ('0xef', np.float64(1.66)), ('0xf7', np.float64(1.64)), ('0xf8', np.float64(1.65)), ('0xfd', np.float64(1.66)), ('0xfe', np.float64(1.61)), ('0xff', np.float64(1.88))]
anat/sub-03_T1w.nii.gz median 11564.0 low [] high [('0x0', np.float64(1.63))]
fmap/sub-03_fieldmap.nii.gz median 1221.5 low [('0x20', 0)] high [('0x7f', np.float64(1.63)), ('0xbf', np.float64(1.63)), ('0xcf', np.float64(1.65)), ('0xdf', np.float64(1.63)), ('0xe7', np.float64(1.62)), ('0xef', np.float64(1.65)), ('0xf7', np.float64(1.65)), ('0xfd', np.float64(1.6)), ('0xfe', np.float64(1.68)), ('0xff', np.float64(1.92))]
anat/sub-04_T1w.nii.gz median 13723.0 low [] high []
fmap/sub-04_fieldmap.nii.gz median 1189.5 low [('0x20', 0)] high [('0x3f', np.float64(1.62)), ('0x7f', np.float64(1.67)), ('0x9f', np.float64(1.63)), ('0xbf', np.float64(1.71)), ('0xcf', np.float64(1.8)), ('0xdf', np.float64(1.61)), ('0xe7', np.float64(1.7)), ('0xef', np.float64(1.77)), ('0xf7', np.float64(1.72)), ('0xfb', np.float64(1.61)), ('0xfc', np.float64(1.63)), ('0xfd', np.float64(1.68)), ('0xfe', np.float64(1.69)), ('0xff', np.float64(1.92))]
anat/sub-05_T1w.nii.gz 
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/bb.py <<'E'
import sys,os,requests; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m, numpy as np
from concurrent.futures import ThreadPoolExecutor
F=m.list_files(); ns=[n for n in F if n.endswith("bold.nii.gz")]
def g(n):
    c=np.frombuffer(requests.get(F[n]["urls"][0],headers={"Range":"bytes=1000000-1200000"}).content,np.uint8); h=np.bincount(c,minlength=256); return n,h.min(),hex(h.argmin()),len(c)
with ThreadPoolExecutor(16) as ex: R=list(ex.map(g,ns))
print(len(R),min(r[1] for r in R)); [print(*r) for r in R if r[1]<100]
print(len({F[n]["id"] for n in F if n.endswith("nii.gz")}),sum(n.endswith("nii.gz") for n in F))
E
timeout 100 $TMPDIR/v/bin/python $TMPDIR/bb.py
cd entries/poppenk-2017; python - <<'E'
p="motmem.py"; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
rep('''            s = ndimage.map_coordinates(v, q, order=1, mode="nearest")
            s = s * (self.r @ s) / (s @ s)
            dp = np.linalg.lstsq(self.J, self.r - s, rcond=None)[0]
            R, t = _rot(dp[:3]) @ R, t + dp[3:, None]
        ang = np.array([np.arctan2(R[2, 1], R[2, 2]), -np.arcsin(R[2, 0]), np.arctan2(R[1, 0], R[0, 0])])
        return np.r_[ang, t[:, 0]]
''','''            s = ndimage.map_coordinates(v, q, order=1, mode="nearest")
            s = s * (self.r @ s) / (s @ s)
            dp = self.pinv @ (self.r - s)
            R, t = _rot(dp[:3]) @ R, t + dp[3:, None]
        ang = np.array([np.arctan2(R[2, 1], R[2, 2]), -np.arcsin(R[2, 0]), np.arctan2(R[1, 0], R[0, 0])])
        return np.r_[ang, t[:, 0]]

    def sample(self, vol, p, vox):
        """The aligned volume's values at the voxels `vox` (3 x n), by cubic interpolation."""
        q = (_rot(p[:3]) @ (vox * self.z[:, None] - self.c) + p[3:, None] + self.c) / self.z[:, None]
        return ndimage.map_coordinates(vol.astype(np.float32), q, order=3, mode="nearest")
''')
rep('''        self.r = r[tuple(idx.T)]
''','''        self.r = r[tuple(idx.T)]
        self.pinv = np.linalg.pinv(self.J)
''')
rep('''def recall_mask(labels, atlas):''','''def anatomy_from_epi(mean_epi, epi_aff, fsavg):
    """The two parcellations carried from fsaverage straight to the mean EPI, for participants whose T1w file
    cannot be read. No tissue split is possible: a voxel is grey matter when its label is a cortical one."""
    import ants
    fixed = _ants(mean_epi, epi_aff)
    t1, aff = fsavg["T1"]
    mov = ants.resample_image(_ants(t1 * (fsavg["brainmask"][0] > 0), aff), (2.0,) * 3, use_voxels=False, interp_type=0)
    head = mean_epi > 0.35 * np.percentile(mean_epi, 98)
    head = ndimage.binary_fill_holes(ndimage.binary_opening(head, iterations=2))
    n, k = ndimage.label(head)[::-1]
    head = n == 1 + np.argmax(ndimage.sum(head, n, range(1, k + 1))) if False else head
    fixed_b = _ants(mean_epi * head, epi_aff)
    reg = ants.registration(fixed_b, mov, type_of_transform="SyN", reg_iterations=(40, 20, 10), random_seed=1)
    labels = {a: ants.apply_transforms(fixed, _ants(*fsavg[v[0]]), reg["fwdtransforms"],
                                       interpolator="nearestNeighbor").numpy().round().astype(np.int32)
              for a, v in ATLASES.items()}
    for p in set(reg["fwdtransforms"] + reg["invtransforms"]):
        if os.path.exists(p):
            os.remove(p)
    return labels


def recall_mask(labels, atlas):''')
rep('''    n, k = ndimage.label(head)[::-1]
    head = n == 1 + np.argmax(ndimage.sum(head, n, range(1, k + 1))) if False else head
''','')
a=s.index("def subject_series("); s=s[:a]+'''def subject_series(sub, files, fsavg):
    """Filtered and despiked time series of the recall masks' voxels for the six runs, in two versions
    (`aligned`: every volume realigned to the mean of the localizer run; `deposited`: as in the files), and checks."""
    out = dict(sub=sub, checks={}, unreadable=[])
    try:
        t1, aff = load_nii(files, f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz")
        t1 = t1.astype(np.float32)
        an = anatomy(t1, aff, fsavg)
        out.update(reg_r=an["reg_r"], tissue_means=an["tissue_means"])
    except zlib.error:
        t1 = None
        out["unreadable"].append("T1w")
    try:
        fmap = load_nii(files, f"sub-{sub}/fmap/sub-{sub}_fieldmap.nii.gz")[0].astype(np.float32)
        out["fmap_range"] = [float(fmap.min()), float(fmap.max())]
    except zlib.error:
        fmap = None
        out["unreadable"].append("fieldmap")
    runs, blank = {"aligned": {}, "deposited": {}}, None
    for task, run in RUNS:
        d, ea = load_nii(files, func_name(sub, task, run, "bold.nii.gz"))
        mean = d.mean(-1, dtype=np.float64).astype(np.float32)
        if task == "loc":                                   # the first functional run (Phase 3)
            out["epi_affine"] = ea
            epi = anatomy_from_epi(mean, ea, fsavg)
            from_epi = {a: recall_mask(epi[a], a) for a in ATLASES}
            if t1 is None:
                masks = from_epi
            else:
                E2T = epi_to_t1(mean, ea, t1, aff, an["brain"])
                if fmap is not None:
                    out["unwarp_mi"] = distortion_check(mean, ea, fmap, t1, aff, an["brain"], E2T)
                masks = {a: recall_mask(sample_t1(an["labels"][a], aff, E2T, ea, mean.shape), a) for a in ATLASES}
                out["dice_epi_t1"] = {a: 2 * float((masks[a] & from_epi[a]).sum()) / float(masks[a].sum() + from_epi[a].sum())
                                      for a in ATLASES}
            union = np.logical_or.reduce(list(masks.values()))
            vox = np.argwhere(union).T.astype(float)
            rigid = Rigid(mean, nib.affines.voxel_sizes(ea))
            out["qc"] = dict(mean=mean, mask=masks["DK"])
        n = d.shape[-1]
        p = np.zeros((n, 6))
        A = np.zeros((n, vox.shape[1]))
        for i in range(n):
            p[i] = rigid.fit(d[..., i], iters=4)
            A[i] = rigid.sample(d[..., i], p[i], vox)
        X = d[union].T.astype(np.float64)
        z = np.abs(np.fft.rfft(X - X.mean(0), axis=0)) ** 2
        fr = np.fft.rfftfreq(n, TR)
        b = (X == 0).any(0) | (X.std(0) == 0)
        blank = b if blank is None else blank | b
        out["checks"][task, run] = dict(
            volumes=n, dtype=str(d.dtype), minimum=float(d.min()), motion=p,
            fractional=bool((d[..., 5] % 1 != 0).any()), same_affine=bool(np.allclose(ea, out["epi_affine"])),
            slow_share=float(z[(fr > 0) & (fr < 1 / 160)].sum() / z[1:].sum()))
        del d, z
        for k, v in (("aligned", A), ("deposited", X)):
            Y, changed = despike(highpass(v))
            runs[k][task, run] = Y.astype(np.float32)
            out["checks"][task, run]["despiked_" + k] = changed
    keep = ~blank
    out["dropped"] = int(blank.sum())
    out["masks"] = {a: masks[a][union][keep] for a in ATLASES}
    out["runs"] = {k: {r: v[:, keep] for r, v in x.items()} for k, x in runs.items()}
    return out
'''
open(p,"w").write(s)
E
cd ../..; cat > $TMPDIR/t3.py <<'E'
import sys,os,pickle; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m, numpy as np; from scipy import ndimage as nd
D=pickle.load(open(os.environ["TMPDIR"]+"/an05.pkl","rb")); me=D["me"].astype(np.float32); R=m.Rigid(me,[3,3,3.9])
# known transform: vol2 = me resampled with p, then fit -> aligned should equal me
p=np.array([.02,-.015,.01,.8,-.5,.6]); ii=np.indices(me.shape).reshape(3,-1).astype(float); v=R.sample(me,p,ii).reshape(me.shape)
for it in (4,8):
    q=R.fit(v,it); a=R.sample(v,q,ii).reshape(me.shape); b=me>300; print(it,q.round(4),"rms before",np.std((v-me)[b]),"after",np.std((a-me)[b]))
E
timeout 60 $TMPDIR/v/bin/python $TMPDIR/t3.py
```

```
138 0
sub-20/func/sub-20_task-mot_run-01_bold.nii.gz 0 0x20 200001
sub-20/func/sub-20_task-prememory_bold.nii.gz 0 0x20 200001
sub-19/func/sub-19_task-mot_run-01_bold.nii.gz 0 0x20 200001
sub-19/func/sub-19_task-prememory_bold.nii.gz 0 0x20 200001
sub-17/func/sub-17_task-loc_bold.nii.gz 0 0x20 200001
sub-16/func/sub-16_task-mot_run-03_bold.nii.gz 0 0x20 200001
sub-12/func/sub-12_task-loc_bold.nii.gz 0 0x20 200001
sub-12/func/sub-12_task-postmemory_bold.nii.gz 0 0x20 200001
sub-11/func/sub-11_task-postmemory_bold.nii.gz 0 0x20 200001
sub-04/func/sub-04_task-mot_run-01_bold.nii.gz 0 0x20 200001
sub-04/func/sub-04_task-mot_run-03_bold.nii.gz 0 0x20 200001
sub-02/func/sub-02_task-prememory_bold.nii.gz 0 0x20 200001
184 184
4 [-0.0204  0.0152 -0.0099 -0.7901  0.4843 -0.6401] rms before 76.788765 after 27.881346
8 [-0.0204  0.0152 -0.0099 -0.7901  0.4843 -0.6401] rms before 76.788765 after 27.881351
```

**Agent calls Bash**

```bash
cat > $TMPDIR/bc.py <<'E'
import sys,os,requests,zlib; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m, numpy as np
F=m.list_files(); F0=m.list_files("1.0.0")
print("1.0.0 files",len(F0),"same id for nii:",sum(F[n]["id"]==F0.get(n,{}).get("id") for n in F if n.endswith("nii.gz")))
for n in ["sub-17/func/sub-17_task-loc_bold.nii.gz","sub-12/func/sub-12_task-loc_bold.nii.gz","sub-02/func/sub-02_task-prememory_bold.nii.gz","sub-05/func/sub-05_task-loc_bold.nii.gz"]:
    b=m.fetch(F[n]["urls"][0]); c=np.frombuffer(b,np.uint8); h=np.bincount(c,minlength=256)/len(c)*256; o=np.argsort(h)[::-1]
    d=zlib.decompressobj(31); k=0
    try: k=len(d.decompress(b))
    except Exception as e: pass
    print(n,len(c),"0x20:",h[32],"top",[(hex(i),round(float(h[i]),2)) for i in o[:8]],"low",[(hex(i),round(float(h[i]),2)) for i in o[-4:]])
    # what follows / precedes: any run-length structure
E
timeout 100 $TMPDIR/v/bin/python $TMPDIR/bc.py
```

```
1.0.0 files 194 same id for nii: 184
sub-17/func/sub-17_task-loc_bold.nii.gz 89965319 0x20: 0.0 top [('0xff', 2.06), ('0xfe', 1.65), ('0x7f', 1.65), ('0xef', 1.43), ('0xbf', 1.43), ('0xfc', 1.42), ('0xfd', 1.41), ('0xfb', 1.4)] low [('0x8', 0.67), ('0x0', 0.66), ('0x10', 0.63), ('0x20', 0.0)]
sub-12/func/sub-12_task-loc_bold.nii.gz 87790165 0x20: 0.0 top [('0xff', 2.01), ('0xfe', 1.61), ('0x7f', 1.6), ('0xef', 1.42), ('0xfc', 1.4), ('0xbf', 1.39), ('0xdf', 1.38), ('0x3f', 1.38)] low [('0x0', 0.67), ('0x30', 0.66), ('0x10', 0.62), ('0x20', 0.0)]
sub-02/func/sub-02_task-prememory_bold.nii.gz 169128646 0x20: 0.0 top [('0xff', 1.32), ('0x7f', 1.19), ('0xfe', 1.19), ('0xc7', 1.17), ('0xf1', 1.16), ('0xc3', 1.16), ('0xe1', 1.16), ('0xfc', 1.15)] low [('0x80', 0.69), ('0x1', 0.69), ('0x0', 0.49), ('0x20', 0.0)]
sub-05/func/sub-05_task-loc_bold.nii.gz 90244654 0x20: 0.7544121560929249 top [('0xff', 2.0), ('0x7f', 1.63), ('0xfe', 1.62), ('0xbf', 1.39), ('0xef', 1.38), ('0xfc', 1.38), ('0xfd', 1.38), ('0x3f', 1.36)] low [('0x88', 0.7), ('0x0', 0.69), ('0x8', 0.68), ('0x10', 0.61)]
```

**Agent calls Bash**

```bash
cd entries/poppenk-2017; python - <<'E'
p="motmem.py"; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''    for task, run in RUNS:
        d, ea = load_nii(files, func_name(sub, task, run, "bold.nii.gz"))
        mean =''','''    for task, run in RUNS:
        try:
            d, ea = load_nii(files, func_name(sub, task, run, "bold.nii.gz"))
        except zlib.error:
            out["unreadable"].append(f"{task} {run}")
            if task == "loc":                               # nothing to train the classifier on
                return out
            continue
        mean =''')
rep('''    out = dict(sub=sub, checks={}, unreadable=[])
    try:
        t1, aff''','''    out = dict(sub=sub, checks={}, unreadable=[])
    if damaged(files, func_name(sub, "loc", 1, "bold.nii.gz")):
        out["unreadable"].append("loc 1")                   # nothing to train the classifier on
        return out
    try:
        t1, aff''')
rep('''            out["unreadable"].append(f"{task} {run}")
            if task == "loc":                               # nothing to train the classifier on
                return out
            continue''','''            out["unreadable"].append(f"{task} {run}")
            continue''')
rep('''# ---------------------------------------------------------------- statistics
''','''def damaged(files, name, n=200_000):
    """True when the byte 0x20 is absent from the first 200 kB of a gzip file, where about 800 are expected."""
    r = requests.get(files[name]["urls"][0], headers={"Range": f"bytes=0-{n - 1}"}, timeout=120)
    r.raise_for_status()
    return r.content.count(b" ") == 0


# ---------------------------------------------------------------- statistics
''')
open(p,"w").write(s)
E
cd ../..; python - <<'E'
import os
p=os.environ["TMPDIR"]+"/run.py"; s=open(p).read()
i=s.index("    return s,round(time.time()-t)"); j=s.index("FILES=m.list")
s=s[:i]+'''    if "masks" not in r: return s,r["unreadable"]
    return s,round(time.time()-t),round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2),r["unreadable"],{a:int(v.sum()) for a,v in r["masks"].items()},r["dropped"],round(r.get("reg_r",0),3),r.get("dice_epi_t1"),[round(x,3) for x in r.get("unwarp_mi",[])],{k:round(float(m.displacement(v["motion"]).max()),2) for k,v in r["checks"].items()}
'''+s[j:]
open(p,"w").write(s)
E
rm -f $TMPDIR/ser*.pkl; date -u; timeout 900 $TMPDIR/v/bin/python $TMPDIR/run.py 01 02 12 05 16; date -u
```

```
Thu Dec 31 04:44:13 UTC 2026
01 270 2.18 [] {'DK': 2812, 'Destrieux': 2275} 0 0.754 {'DK': 0.25493885230479774, 'Destrieux': 0.23536511768255883} [0.34, 0.408, 0.419, 0.415, 0.389] {('loc', 1): 0.55, ('mot', 1): 1.69, ('mot', 2): 1.71, ('mot', 3): 1.18, ('prememory', 1): 2.54, ('postmemory', 1): 1.59}
02 110 1.48 ['T1w', 'fieldmap', 'prememory 1'] {'DK': 1690, 'Destrieux': 1179} 0 0 None [] {('loc', 1): 0.41, ('mot', 1): 1.88, ('mot', 2): 2.05, ('mot', 3): 0.68, ('postmemory', 1): 1.27}
12 ['loc 1']
05 245 2.18 [] {'DK': 3356, 'Destrieux': 2687} 13 0.694 {'DK': 0.22257488593533029, 'Destrieux': 0.203913491246138} [0.359, 0.383, 0.387, 0.359, 0.356] {('loc', 1): 0.43, ('mot', 1): 1.6, ('mot', 2): 1.45, ('mot', 3): 1.52, ('prememory', 1): 2.09, ('postmemory', 1): 1.52}
16 87 1.13 ['T1w', 'fieldmap', 'mot 3'] {'DK': 1530, 'Destrieux': 1085} 0 0 None [] {('loc', 1): 0.55, ('mot', 1): 1.88, ('mot', 2): 1.84, ('prememory', 1): 1.77, ('postmemory', 1): 1.46}
270.4065463542938
Thu Dec 31 04:48:49 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fb.py <<'E'
import sys,os,pickle; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m, numpy as np, ants; from scipy import ndimage as nd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fs=m.load_fsaverage(); T=os.environ["TMPDIR"]
fig,ax=plt.subplots(4,6,figsize=(18,12)); row=0
for s in ("05","01"):
    D=pickle.load(open(T+f"/ser{s}.pkl","rb")); me=D["qc"]["mean"]; k=D["qc"]["mask"]; ea=D["epi_affine"]
    fixed=m._ants(me,ea); head=me>.35*np.percentile(me,98); head=nd.binary_fill_holes(nd.binary_opening(head,iterations=2))
    lab0,n=nd.label(head); head=lab0==1+np.argmax(nd.sum(head,lab0,range(1,n+1)))
    t1,aff=fs["T1"]; 
    for tag,mvv in (("t1brain",t1*(fs["brainmask"][0]>0)),):
      for fx,typ,kw in ((me*head,"SyN",{}),(me*head,"SyNBold",{}),(me*head,"Affine",{}),(np.where(head,me,0),"SyNBoldAff",{})):
        mv=ants.resample_image(m._ants(mvv,aff),(2.,)*3,use_voxels=False,interp_type=0)
        r=ants.registration(m._ants(fx,ea),mv,type_of_transform=typ,random_seed=1)
        lab=ants.apply_transforms(fixed,m._ants(*fs["aparc+aseg"]),r["fwdtransforms"],interpolator="nearestNeighbor").numpy().round().astype(int)
        f=m.recall_mask(lab,"DK"); dist=nd.distance_transform_edt(~k,sampling=(3,3,3.9)); c=lab>=1000
        d2,ind=nd.distance_transform_edt(lab<1000,return_indices=True,sampling=(3,3,3.9)); near=lab[tuple(ind)]; near[d2>4]=0; g=m.recall_mask(near,"DK")
        print(s,typ,"dice",round(2*(f&k).sum()/(f.sum()+k.sum()),3),"n",f.sum(),k.sum(),"within 4mm",(dist[f]<=4).mean().round(3),"dilated: n",g.sum(),"dice",round(2*(g&k).sum()/(g.sum()+k.sum()),3),"covers",(g&k).sum()/k.sum(),flush=True)
        if typ in("SyN","SyNBold"):
            for j,z in enumerate([9,12,17,22,26,30]):
                ax[row,j].imshow(me[:,::-1,z].T,cmap="gray"); ax[row,j].contour(k[:,::-1,z].T,[.5],colors="r",linewidths=.6); ax[row,j].contour(f[:,::-1,z].T,[.5],colors="c",linewidths=.6); ax[row,j].axis("off")
            row+=1
plt.tight_layout();plt.savefig(T+"/fb.png",dpi=45)
E
(timeout 1500 $TMPDIR/v/bin/python $TMPDIR/run.py 03 04 06 07 08 09 10 11 13 14 & timeout 600 $TMPDIR/v/bin/python $TMPDIR/fb.py & wait); date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fb.png"
}
```

```
05 SyN dice 0.228 n 1756 3367 within 4mm 0.768 dilated: n 5495 dice 0.375 covers 0.4936144936144936
05 SyNBold dice 0.274 n 1895 3367 within 4mm 0.827 dilated: n 5920 dice 0.432 covers 0.5951885951885952
05 Affine dice 0.222 n 1695 3367 within 4mm 0.779 dilated: n 5386 dice 0.387 covers 0.5034155034155035
05 SyNBoldAff dice 0.224 n 1756 3367 within 4mm 0.774 dilated: n 5495 dice 0.373 covers 0.4912384912384912
01 SyN dice 0.251 n 1462 2812 within 4mm 0.78 dilated: n 4737 dice 0.384 covers 0.5152916073968705
01 SyNBold dice 0.299 n 1643 2812 within 4mm 0.868 dilated: n 5273 dice 0.442 covers 0.635846372688478
01 Affine dice 0.017 n 271 2812 within 4mm 0.251 dilated: n 1083 dice 0.063 covers 0.04338549075391181
01 SyNBoldAff dice 0.25 n 1458 2812 within 4mm 0.78 dilated: n 4660 dice 0.385 covers 0.5120910384068279
03 267 2.18 ['fieldmap'] {'DK': 2655, 'Destrieux': 2161} 0 0.659 {'DK': 0.2576804000952608, 'Destrieux': 0.2370783039306716} [] {('loc', 1): 0.86, ('mot', 1): 2.0, ('mot', 2): 1.27, ('mot', 3): 1.17, ('prememory', 1): 1.64, ('postmemory', 1): 1.9}
04 275 2.18 ['fieldmap', 'mot 1', 'mot 3'] {'DK': 3404, 'Destrieux': 2780} 0 0.726 {'DK': 0.22394846532777568, 'Destrieux': 0.19576333089846604} [] {('loc', 1): 0.21, ('mot', 2): 1.35, ('prememory', 1): 1.98, ('postmemory', 1): 1.66}
06 312 2.18 [] {'DK': 3314, 'Destrieux': 2682} 5 0.641 {'DK': 0.23597598840819706, 'Destrieux': 0.2043327092805563} [0.37, 0.39, 0.425, 0.398, 0.371] {('loc', 1): 0.72, ('mot', 1): 1.35, ('mot', 2): 0.91, ('mot', 3): 2.16, ('prememory', 1): 1.23, ('postmemory', 1): 0.97}
07 345 2.18 [] {'DK': 3453, 'Destrieux': 2798} 1 0.68 {'DK': 0.2610150585610708, 'Destrieux': 0.21755909310178484} [0.385, 0.377, 0.391, 0.401, 0.344] {('loc', 1): 0.22, ('mot', 1): 1.44, ('mot', 2): 1.37, ('mot', 3): 1.29, ('prememory', 1): 1.83, ('postmemory', 1): 2.28}
08 310 2.19 [] {'DK': 3355, 'Destrieux': 2702} 1 0.695 {'DK': 0.2757697456492637, 'Destrieux': 0.24838549428713363} [0.422, 0.445, 0.443, 0.451, 0.43
[... 7 more lines not kept]
```

Result: no output.

**Agent**

Direct EPI registration (SyNBold) with a 4 mm label margin gives the better fallback mask, so sub-02 and sub-16 will use it. I'll run the remaining subjects now.

**Agent calls Bash**

```bash
cd entries/poppenk-2017; python - <<'E'
p="motmem.py"; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''    cannot be read. No tissue split is possible: a voxel is grey matter when its label is a cortical one."""''','''    cannot be read. No tissue split is possible, so a voxel takes the nearest cortical label within 4 mm; the mask
    is larger and coarser than one from the T1 (the notebook gives their overlap where both exist)."""''')
rep('''    fixed_b = _ants(mean_epi * head, epi_aff)
    reg = ants.registration(fixed_b, mov, type_of_transform="SyN", reg_iterations=(40, 20, 10), random_seed=1)
    labels = {a: ants.apply_transforms(fixed, _ants(*fsavg[v[0]]), reg["fwdtransforms"],
                                       interpolator="nearestNeighbor").numpy().round().astype(np.int32)
              for a, v in ATLASES.items()}
''','''    reg = ants.registration(_ants(mean_epi * head, epi_aff), mov, type_of_transform="SyNBold", random_seed=1)
    labels = {}
    for a, v in ATLASES.items():
        lab = ants.apply_transforms(fixed, _ants(*fsavg[v[0]]), reg["fwdtransforms"],
                                    interpolator="nearestNeighbor").numpy().round().astype(np.int32)
        dist, ind = ndimage.distance_transform_edt(lab < 1000, return_indices=True,
                                                   sampling=nib.affines.voxel_sizes(epi_aff))
        labels[a] = np.where(dist <= 4, lab[tuple(ind)], 0)
''')
open(p,"w").write(s)
E
cd ../..; rm $TMPDIR/ser02.pkl $TMPDIR/ser16.pkl; timeout 1500 $TMPDIR/v/bin/python $TMPDIR/run.py 15 17 18 19 20 21 22 23 02 16; date -u; ls $TMPDIR/ser*.pkl | wc -l
```

```
15 298 2.18 [] {'DK': 2945, 'Destrieux': 2363} 1 0.799 {'DK': 0.456481048198409, 'Destrieux': 0.4274300932090546} [0.359, 0.4, 0.411, 0.408, 0.396] {('loc', 1): 0.81, ('mot', 1): 1.92, ('mot', 2): 1.61, ('mot', 3): 1.87, ('prememory', 1): 1.28, ('postmemory', 1): 1.45}
17 ['loc 1']
18 300 2.18 [] {'DK': 3218, 'Destrieux': 2650} 2 0.691 {'DK': 0.45248355636198684, 'Destrieux': 0.39816861383012314} [0.389, 0.407, 0.425, 0.403, 0.361] {('loc', 1): 0.5, ('mot', 1): 0.89, ('mot', 2): 1.0, ('mot', 3): 0.71, ('prememory', 1): 1.25, ('postmemory', 1): 0.85}
19 227 2.18 ['fieldmap', 'mot 1', 'prememory 1'] {'DK': 2801, 'Destrieux': 2319} 15 0.594 {'DK': 0.4929850024189647, 'Destrieux': 0.47575757575757577} [] {('loc', 1): 0.48, ('mot', 2): 1.23, ('mot', 3): 1.39, ('postmemory', 1): 1.7}
20 237 2.18 ['fieldmap', 'mot 1', 'prememory 1'] {'DK': 3155, 'Destrieux': 2523} 39 0.57 {'DK': 0.3178371249587867, 'Destrieux': 0.2757858158268836} [] {('loc', 1): 0.61, ('mot', 2): 1.33, ('mot', 3): 0.97, ('postmemory', 1): 1.11}
21 291 2.19 [] {'DK': 2592, 'Destrieux': 2152} 2 0.593 {'DK': 0.36200930676530246, 'Destrieux': 0.3281145902731512} [0.33, 0.352, 0.306, 0.322, 0.312] {('loc', 1): 0.49, ('mot', 1): 1.59, ('mot', 2): 2.1, ('mot', 3): 2.1, ('prememory', 1): 2.01, ('postmemory', 1): 2.34}
22 302 2.24 [] {'DK': 3626, 'Destrieux': 2891} 4 0.762 {'DK': 0.4558149016410152, 'Destrieux': 0.43580211609951386} [0.391, 0.453, 0.449, 0.442, 0.423] {('loc', 1): 0.47, ('mot', 1): 1.74, ('mot', 2): 1.69, ('mot', 3): 1.86, ('prememory', 1): 1.82, ('postmemory', 1): 2.41}
23 267 2.19 [] {'DK': 2916, 'Destrieux': 2272} 4 0.752 {'DK': 0.40303461356092934, 'Destrieux': 0.40068027210884355} [0.383, 0.395, 0.41, 0.369, 0.387] {('loc', 1): 0.6, ('mot', 1): 1.77, ('mot', 2): 1.66, ('mot', 3): 1.41, ('prememory', 1): 1.99, ('postmemory', 1): 1.3}
02 143 2.18 ['T1w', 'fieldmap', 'prememory 1'] {'DK': 5786, 'Destrieux': 3792} 0 0 None [] {('loc', 1): 0.41, ('mot', 1): 1.88, ('mot', 2): 2.05, ('mot', 3): 0.68
[... 4 more lines not kept]
```

**Agent**

All 23 processed. Now the classifier.

**Agent calls Bash**

```bash
cat >> entries/poppenk-2017/motmem.py <<'E'


# ---------------------------------------------------------------- the classifier

SHIFT = 2                                # volumes; paper, Classifier training ("four seconds (i.e., two TRs)")
ON_SCREEN = 9                            # volumes; criterion: the word is on screen 18 s
SCALINGS = ("mean kept", "mean removed", "z-scored")     # criterion, reading (2)
LAGS = range(-10, 13)
SPAN = {"loc": (-3, 13), "mot": (-3, 13), "prememory": (-2, 9), "postmemory": (-2, 9)}
# An MOT trial starts on a volume; the word appears 2 s later (paper, Phase 1), and the probe, which is what the
# events files time, 20 s after the start. In the memory tests the cue appears at the start of the trial, about
# 8 s before the choice that the files time (paper, Phases 4 and 6).
CUE_LEAD = {"loc": 18.0, "mot": 18.0, "prememory": 8.0, "postmemory": 8.0}


def cue_volume(ev):
    """Index of the volume on which each trial's word appears (nearest volume)."""
    return np.round((ev.onset - ev.task.map(CUE_LEAD)) / TR).astype(int).to_numpy()


def ridge(X, y, lam=1.0):
    """Weights of a ridge regression without intercept (train_ridge.m), solved in its dual form. With targets
    1/0 for cue and 0/1 for lure, cue output minus lure output is the output of one regression on +1/-1."""
    K = X @ X.T
    K[np.diag_indices_from(K)] += lam
    return X.T @ np.linalg.solve(K, y)


def scale(X, how):
    if how == "mean kept":
        return X
    X = X - X.mean(0)
    return X if how == "mean removed" else X / X.std(0, ddof=1)


def folds_in_order(kind):
    """Fold of each trial: its rank among the trials of its type, in order of presentation (criterion)."""
    return pd.Series(kind).groupby(kind).cumcount().to_numpy()


def cross_validate(X, start, y, fold, span=None):
    """Held-out evidence for associative recall. Returns trials x 9 volumes and, with `span`, the held-out
    timecourse of each trial around the word's onset."""
    vols = start[:, None] + SHIFT + np.arange(ON_SCREEN)
    ok = (vols >= 0) & (vols < len(X))
    G = X @ X.T                                     # one kernel serves every fold
    out = np.full(vols.shape, np.nan)
    tc = None if span is None else np.full((len(start), span[1] - span[0]), np.nan)
    for f in np.unique(fold):
        tr, te = fold != f, np.where(fold == f)[0]
        v = vols[tr][ok[tr]]
        t = np.repeat(y[tr], ON_SCREEN).reshape(-1, ON_SCREEN)[ok[tr]]
        a = np.linalg.solve(G[np.ix_(v, v)] + np.eye(len(v)), t)
        e = G[:, v] @ a
        for i in te:
            out[i, ok[i]] = e[vols[i, ok[i]]]
            if span is not None:
                w = start[i] + np.arange(*span)
                g = (w >= 0) & (w < len(X))
                tc[i, g] = e[w[g]]
    return out, tc


def classify(ser, ev, versions=("aligned", "deposited"), n_random=20):
    """All classifier readings for one participant. Returns a dict keyed (version, atlas, scaling)."""
    ev = ev[ev["sub"] == ser["sub"]]
    loc = ev[ev.task == "loc"].sort_values("trial")
    y = np.where(loc.cue, 1.0, -1.0)
    kind = loc.cond.to_numpy()
    start = cue_volume(loc)
    fold = folds_in_order(kind)
    out = {}
    for ver in versions:
        for atlas, m in ser["masks"].items():
            for how in SCALINGS:
                L = scale(ser["runs"][ver]["loc", 1][:, m].astype(np.float64), how)
                e, tc = cross_validate(L, start, y, fold, SPAN["loc"])
                r = dict(volume=float((np.sign(e) == y[:, None]).mean()), trial=float((np.sign(e.mean(1)) == y).mean()),
                         heldout=pd.DataFrame(dict(cond=kind, evidence=e.mean(1))), heldout_tc=tc)
                rng = np.random.default_rng(seed("classifier-above-chance", int(ser["sub"])))
                rand = []
                for _ in range(n_random if ver == "aligned" else 0):
                    g = np.empty(len(kind), int)
                    for c in np.unique(kind):
                        g[kind == c] = rng.permutation(8)
                    q = cross_validate(L, start, y, g)[0]
                    rand.append([(np.sign(q) == y[:, None]).mean(), (np.sign(q.mean(1)) == y).mean()])
                r["random_folds"] = np.array(rand)
                if ver == "aligned" and atlas == "DK":
                    r["lag"] = [float(np.nanmean(np.where(np.isnan(q := cross_validate(L, start + k, y, fold)[0]), np.nan,
                                                          np.sign(q) == y[:, None]))) for k in LAGS]
                v = (start[:, None] + SHIFT + np.arange(ON_SCREEN)).ravel()
                w = ridge(L[v], np.repeat(y, ON_SCREEN))
                for (task, run), Z in ser["runs"][ver].items():
                    if task == "loc":
                        continue
                    s = scale(Z[:, m].astype(np.float64), how) @ w
                    t = ev[(ev.task == task) & (ev.run == run)].sort_values("trial")
                    lo, hi = SPAN[task]
                    ix = cue_volume(t)[:, None] + np.arange(lo, hi)
                    g = (ix >= 0) & (ix < len(s))
                    r[task, run] = (t.cond.to_numpy(), t.stim.to_numpy(), np.where(g, s[np.clip(ix, 0, len(s) - 1)], np.nan))
                out[ver, atlas, how] = r
    return out


def phase5_values(tc, onset="word", last=9):
    """Trial values for Phase 5 (paper, Classifier output as a dependent measure): the mean from 4 s after TR 0 to TR
    `last`, minus the mean of TR -2 to TR 0. TR 0 is the word's volume, or the trial's start one volume before."""
    z = -SPAN["mot"][0] - (0 if onset == "word" else 1)
    return tc[:, z + 2:z + last + 1].mean(1) - tc[:, z - 2:z + 1].mean(1)


def memory_values(tc, last=4):
    """Trial values for Phases 4 and 6: the mean from TR 2 (4 s) to TR `last`, minus TR 0."""
    z = -SPAN["postmemory"][0]
    return tc[:, z + 2:z + last + 1].mean(1) - tc[:, z]
E
cat > $TMPDIR/cl.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m, numpy as np
from concurrent.futures import ProcessPoolExecutor
T=os.environ["TMPDIR"]; EV=pickle.load(open(T+"/ev2.pkl","rb")) if os.path.exists(T+"/ev2.pkl") else None
def go(s):
    D=pickle.load(open(f"{T}/ser{s}.pkl","rb"))
    if "masks" not in D: return s,None
    return s,m.classify(D,EV)
if __name__=="__main__":
    if EV is None: EV=m.load_events(m.list_files()); pickle.dump(EV,open(T+"/ev2.pkl","wb"))
    t=time.time()
    if len(sys.argv)>1: go(sys.argv[1]); print(time.time()-t); sys.exit()
    with ProcessPoolExecutor(4) as ex: R=dict(ex.map(go,m.SUBJECTS))
    pickle.dump(R,open(T+"/cl.pkl","wb")); print(time.time()-t)
E
timeout 300 $TMPDIR/v/bin/python $TMPDIR/cl.py 05
```

```
5.999755144119263
```

**Agent calls Bash**

```bash
cat > $TMPDIR/sm.py <<'E'
import sys,os,pickle; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m, numpy as np, pandas as pd; from scipy.stats import shapiro
R={k:v for k,v in pickle.load(open(os.environ["TMPDIR"]+"/cl.pkl","rb")).items() if v}; S=list(R); print(len(S))
keys=list(R["05"]); b=lambda d:(round(m.bsr(d,1),2),round(float(np.mean(d)),4),len(d))
for k in keys:
    v=np.array([R[s][k]["volume"] for s in S]);t=np.array([R[s][k]["trial"] for s in S])
    H=pd.DataFrame({s:R[s][k]["heldout"].groupby("cond").evidence.mean() for s in S}).T
    line=[f"{k[0][:4]} {k[1][:4]} {k[2]:12s} vol {v.mean():.3f} {b(v-.5)[0]:5.2f} trial {t.mean():.3f} {b(t-.5)[0]:5.2f}",f"| lures 5: {H.lure_hard.mean():.3f} 1: {H.lure_easy.mean():.3f} BSR {b(H.lure_hard-H.lure_easy)[0]}"]
    if k[0]=="aligned": rf=np.mean([R[s][k]["random_folds"] for s in S],0); line.append(f"| rand folds vol {rf[:,0].min():.3f}-{rf[:,0].max():.3f} trial {rf[:,1].min():.3f}-{rf[:,1].max():.3f}")
    print(*line)
print("lags"); 
for how in m.SCALINGS: print(how,dict(zip(m.LAGS,np.mean([R[s]["aligned","DK",how]["lag"] for s in S],0).round(3))))
def p5(k,onset,last,norm=False):
    M={}
    for s in S:
        x=[(c,m.phase5_values(tc,onset,last)) for (key,(c,st,tc)) in ((q,R[s][k][q]) for q in R[s][k] if isinstance(q,tuple) and q[0]=="mot")]
        c=np.concatenate([a for a,_ in x]);v=np.concatenate([a for _,a in x]); M[s]=[f(v[c==n]) for n in ("targ_hard","targ_easy","lure_hard") for f in ((lambda z:shapiro(z).pvalue) if norm else np.mean,)]
    return pd.DataFrame(M,index=["h","e","l"]).T
def p6(k,last,task="postmemory"):
    M={}
    for s in S:
        if (task,1) in R[s][k]:
            c,st,tc=R[s][k][task,1]; v=m.memory_values(tc,last); M[s]=[v[c==n].mean() for n in ("hard","easy","omit")]
    return pd.DataFrame(M,index=["h","e","o"]).T
print("paper 2.05 | -3.95 -4.48 || norm .48 .37 7.53 5.93 || P6 -2.58 -1.47 -0.72")
for k in keys:
    for on in ("word","trial"):
        for la in (9,8):
            A=p5(k,on,la); N=p5(k,on,la,True); print(k[0][:4],k[1][:4],k[2],on,la,"1-5",b(A.e-A.h)[:2],"l-5",b(A.l-A.h)[0],"l-1",b(A.l-A.e)[0],"| norm",N.h.mean().round(3),N.e.mean().round(3),b(N.h-.05)[0],b(N.e-.05)[0])
    for la in (4,3):
        A=p6(k,la);B=p6(k,la,"prememory"); C=(A-B).dropna(); print("   P6",la,"5-o",b(A.h-A.o),"1-o",b(A.e-A.o)[0],"5-1",b(A.h-A.e)[0],"| pre",b(B.h-B.o)[0],b(B.e-B.o)[0],"| change",b(C.h-C.o)[0],b(C.e-C.o)[0])
E
timeout 900 $TMPDIR/v/bin/python $TMPDIR/cl.py && timeout 200 $TMPDIR/v/bin/python $TMPDIR/sm.py; date -u
```

```
59.55762577056885
21
alig DK mean kept    vol 0.646  7.34 trial 0.710  7.41 | lures 5: -0.190 1: -0.176 BSR -0.33 | rand folds vol 0.651-0.674 trial 0.707-0.746
alig DK mean removed vol 0.647  7.21 trial 0.701  7.11 | lures 5: -0.196 1: -0.185 BSR -0.26 | rand folds vol 0.656-0.677 trial 0.714-0.746
alig DK z-scored     vol 0.648  7.11 trial 0.705  7.13 | lures 5: -0.194 1: -0.167 BSR -0.61 | rand folds vol 0.658-0.684 trial 0.708-0.746
alig Dest mean kept    vol 0.654  7.34 trial 0.722  7.60 | lures 5: -0.205 1: -0.200 BSR -0.11 | rand folds vol 0.659-0.680 trial 0.722-0.753
alig Dest mean removed vol 0.653  7.35 trial 0.723  7.38 | lures 5: -0.210 1: -0.208 BSR -0.04 | rand folds vol 0.659-0.682 trial 0.717-0.763
alig Dest z-scored     vol 0.656  7.88 trial 0.728  7.27 | lures 5: -0.205 1: -0.189 BSR -0.38 | rand folds vol 0.668-0.688 trial 0.722-0.757
depo DK mean kept    vol 0.645  7.19 trial 0.699  7.16 | lures 5: -0.193 1: -0.176 BSR -0.39
depo DK mean removed vol 0.644  7.19 trial 0.698  7.18 | lures 5: -0.198 1: -0.184 BSR -0.33
depo DK z-scored     vol 0.647  7.19 trial 0.698  6.67 | lures 5: -0.195 1: -0.166 BSR -0.66
depo Dest mean kept    vol 0.652  7.53 trial 0.720  7.81 | lures 5: -0.207 1: -0.197 BSR -0.22
depo Dest mean removed vol 0.648  6.95 trial 0.723  7.57 | lures 5: -0.211 1: -0.205 BSR -0.13
depo Dest z-scored     vol 0.653  7.82 trial 0.729  8.12 | lures 5: -0.206 1: -0.185 BSR -0.49
lags
mean kept {-10: np.float64(0.513), -9: np.float64(0.513), -8: np.float64(0.518), -7: np.float64(0.529), -6: np.float64(0.545), -5: np.float64(0.567), -4: np.float64(0.587), -3: np.float64(0.599), -2: np.float64(0.607), -1: np.float64(0.63), 0: np.float64(0.646), 1: np.float64(0.64), 2: np.float64(0.615), 3: np.float64(0.6), 4: np.float64(0.579), 5: np.float64(0.576), 6: np.float64(0.56), 7: np.float64(0.55), 8: np.float64(0.546), 9: np.float64(0.547), 10: np.float64(0.549), 11: np.float64(0.55), 12: np.float64(0.542)}
mean removed {-10: np.float64(0.512), -9
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/sd.py <<'E'
import sys,os,pickle; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m, numpy as np, pandas as pd
T=os.environ["TMPDIR"]; E=pickle.load(open(T+"/ev2.pkl","rb"))
r=lambda d,c:[round(x,3) for x in m.bsr5(d,c)]
L=E[E.task=="loc"];M=E[E.task=="mot"];P=E[E.task=="postmemory"]
acc=lambda q:q.groupby("sub").acc.mean(); med=lambda q:q.groupby("sub").rt.median()
print("2b 1v5 pooled",r(acc(M[M.targets==1])-acc(M[M.targets==5]),"fig2b-phase5-one-target-more-accurate"))
print("2b 1v5 cues",r(acc(M[M.targets==1])-acc(M[(M.targets==5)&M.cue]),"fig2b-phase5-one-target-more-accurate"))
print("2a 1v5 pooled",r(acc(L[L.targets==1])-acc(L[L.targets==5]),"fig2a-localizer-one-target-more-accurate"))
q=M; print("RT cues",r(med(q[q.targets==1])-med(q[(q.targets==5)&q.cue]),"phase5-one-target-faster")); print("RT pooled",r(med(q[q.targets==1])-med(q[(q.targets==5)]),"phase5-one-target-faster"))
A=P.groupby(["sub","cond"]).rt.median().unstack(); print("4c",r(A.hard-A.omit,"fig4c-reactivated-slower"),r(A.easy-A.omit,"fig4c-reactivated-slower"))
for s in m.SUBJECTS:
    D=pickle.load(open(f"{T}/ser{s}.pkl","rb"))
    for k,v in D["checks"].items():
        exp={"loc":517,"mot":405}.get(k[0],335)
        if v["volumes"]!=exp: print(s,k,v["volumes"],exp)
# event-locked mean signal
def curve(D,ev,key,n):
    X=D["runs"]["aligned"][key][:,D["masks"]["DK"]]; g=X.mean(1); t=ev[(ev["sub"]==D["sub"])&(ev.task==key[0])&(ev.run==key[1])]
    st=m.cue_volume(t); return g,st
C={}
for s in m.SUBJECTS:
    D=pickle.load(open(f"{T}/ser{s}.pkl","rb"))
    if "masks" not in D: continue
    for k in D["runs"]["aligned"]:
        n=11 if "mem" in k[0] else 16; g,st=curve(D,E,k,n); ix=st[:,None]+np.arange(n); ok=(ix<len(g)).all(1); c=g[ix[ok]].mean(0); C[s,k]=(c-c.mean())/c.std()
for k in m.RUNS:
    subs=[s for s,q in C if q==k]; A=np.array([C[s,k] for s in subs]); print(k,"group curve",A.mean(0).round(1)); n=A.shape[1]; best=[]
    for i in range(len(A)):
        o=np.delete(A,i,0).mean(0); cc=[np.corrcoef(np.roll(A[i],-l),o)[0,1] for l in range(-n//2+1,n//2+1)]; best.append(int(np.argmax(cc))-n//2+1 if n%2==0 else int(np.argmax(cc))+(-n//2+1))
    print("   best lags",dict(zip(subs,best)))
mi=np.array([D2["unwarp_mi"] for s in m.SUBJECTS if "unwarp_mi" in (D2:=pickle.load(open(f"{T}/ser{s}.pkl","rb")))]); print("MI mean",mi.mean(0).round(4),"argmax",mi.argmax(1),len(mi)); print("paired 0 vs +-.002",(mi[:,2:3]-mi[:,[1,3]]).mean(0),((mi[:,2:3]-mi[:,[1,3]])>0).sum(0))
E
timeout 200 $TMPDIR/v/bin/python $TMPDIR/sd.py
cat > $TMPDIR/face.py <<'E'
import sys,os; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
F=m.list_files(); fig,ax=plt.subplots(1,3,figsize=(12,4))
for a,s in zip(ax,("01","05","20")):
    t,_=m.load_nii(F,f"sub-{s}/anat/sub-{s}_T1w.nii.gz"); a.imshow(t[128],cmap="gray",vmax=120)
plt.savefig(os.environ["TMPDIR"]+"/face.png",dpi=50)
E
timeout 60 $TMPDIR/v/bin/python $TMPDIR/face.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/face.png"
}
```

```
2b 1v5 pooled [np.float64(7.048), np.float64(7.005), np.float64(7.009), np.float64(7.105), np.float64(7.066)]
2b 1v5 cues [np.float64(7.163), np.float64(7.202), np.float64(7.162), np.float64(7.244), np.float64(7.219)]
2a 1v5 pooled [np.float64(3.251), np.float64(3.271), np.float64(3.265), np.float64(3.285), np.float64(3.235)]
RT cues [np.float64(-1.982), np.float64(-1.978), np.float64(-1.984), np.float64(-1.998), np.float64(-1.978)]
RT pooled [np.float64(-1.949), np.float64(-1.947), np.float64(-1.949), np.float64(-1.956), np.float64(-1.942)]
4c [np.float64(2.504), np.float64(2.491), np.float64(2.489), np.float64(2.503), np.float64(2.487)] [np.float64(2.598), np.float64(2.607), np.float64(2.625), np.float64(2.652), np.float64(2.633)]
02 ('postmemory', 1) 334 335
04 ('postmemory', 1) 334 335
('loc', 1) group curve [-0.6  0.5  0.6 -0.1 -0.1 -0.1 -0.1 -0.3 -0.4 -0.5 -0.2  1.   1.   0.4
 -0.4 -0.7]
   best lags {'01': -7, '02': 0, '03': 6, '04': 0, '05': 0, '06': 1, '07': 0, '08': -6, '09': 0, '10': 0, '11': -6, '13': -6, '14': -1, '15': 2, '16': 6, '18': 1, '19': 0, '20': -1, '21': 6, '22': 0, '23': 6}
('mot', 1) group curve [-0.8  0.2  0.4 -0.3 -0.2 -0.1  0.  -0.1 -0.1 -0.2 -0.   1.   1.   0.2
 -0.4 -0.7]
   best lags {'01': 0, '02': -7, '03': 6, '05': -1, '06': 6, '07': -6, '08': -6, '09': 0, '10': 0, '11': 0, '13': -2, '14': 0, '15': 0, '16': 6, '18': 1, '21': -1, '22': 0, '23': 7}
('mot', 2) group curve [-0.7  0.1  0.2 -0.4 -0.3 -0.3 -0.3 -0.3 -0.2  0.   0.3  1.5  1.2  0.3
 -0.4 -0.6]
   best lags {'01': -3, '02': 7, '03': 0, '04': 0, '05': -1, '06': 1, '07': 0, '08': 1, '09': -3, '10': 0, '11': -1, '13': 0, '14': 0, '15': 0, '16': 7, '18': 1, '19': 0, '20': 0, '21': -2, '22': 0, '23': 7}
('mot', 3) group curve [-0.4  0.3  0.5 -0.3 -0.3 -0.3 -0.3 -0.2 -0.3 -0.3  0.1  1.2  1.   0.2
 -0.4 -0.6]
   best lags {'01': -5, '02': 7, '03': 5, '05': 0, '06': 5, '07': 0, '08': 1, '09': 0, '10': 0, '11': -5, '13': 0, '14': 0, '15': 0, '18': 0, '19': 0, '20': 5, '21': -7, '22': 
[... 6 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
date -u; cat >> entries/poppenk-2017/motmem.py <<'E'


# ---------------------------------------------------------------- all participants

def locked_curve(ser, ev, key):
    """Mean signal of the DK mask around each trial's word or cue, averaged over trials and standardized."""
    g = ser["runs"]["aligned"][key][:, ser["masks"]["DK"]].mean(1)
    t = ev[(ev["sub"] == ser["sub"]) & (ev.task == key[0]) & (ev.run == key[1])]
    ix = cue_volume(t)[:, None] + np.arange(11 if "memory" in key[0] else 16)
    c = g[ix[(ix < len(g)).all(1)]].mean(0)
    return (c - c.mean()) / c.std()


def summarize(ser, ev):
    """What the notebook keeps of a participant: the checks and the classifier's readings."""
    out = {k: v for k, v in ser.items() if k not in ("runs", "masks")}
    if "masks" in ser:
        out["voxels"] = {a: int(m.sum()) for a, m in ser["masks"].items()}
        out["curves"] = {k: locked_curve(ser, ev, k) for k in ser["runs"]["aligned"]}
        out["readings"] = classify(ser, ev)
    return out


_SHARED = {}


def _process(sub):
    t = time.time()
    out = summarize(subject_series(sub, _SHARED["files"], _SHARED["fsavg"]), _SHARED["ev"])
    out["seconds"] = time.time() - t
    return out


def process_all(files, ev, subjects=SUBJECTS, workers=4):
    """Every participant, in four processes (about 2.3 GB each at most)."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    _SHARED.update(files=files, ev=ev, fsavg=load_fsaverage())
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        return dict(zip(subjects, ex.map(_process, subjects)))
E
cat > $TMPDIR/dev.py <<'E'
import sys,os,pickle; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m; from concurrent.futures import ProcessPoolExecutor
T=os.environ["TMPDIR"]; EV=pickle.load(open(T+"/ev2.pkl","rb"))
def go(s): return m.summarize(pickle.load(open(f"{T}/ser{s}.pkl","rb")),EV)
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: pickle.dump(dict(zip(m.SUBJECTS,ex.map(go,m.SUBJECTS))),open(T+"/img.pkl","wb"))
E
timeout 300 $TMPDIR/v/bin/python $TMPDIR/dev.py; ls -la $TMPDIR/img.pkl; date -u
printf 'antspyx\nipykernel\nmatplotlib\nnibabel\nnumpy\npandas\nrequests\nscipy\n' > entries/poppenk-2017/requirements.in
python - <<'E'
import json; nb=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"))
print(nb["metadata"],nb["nbformat"],nb["nbformat_minor"])
for c in nb["cells"][:6]: print(c["cell_type"],c["metadata"],"".join(c["source"])[:900],"\n---")
E
sed -n 182,240p tools/entry.py; sed -n 475,506p tools/entry.py; sed -n 691,731p tools/entry.py
```

```
Thu Dec 31 05:15:53 UTC 2026
-rw-r--r-- 1 runner runner 22956464 Dec 31 05:16 /tmp/claude-1001/img.pkl
Thu Dec 31 05:16:53 UTC 2026
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
markdown {} # Reproducing Fouke et al. (2025) from dandiset 001453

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

**Wh 
---
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/poppenk-2017; python - <<'E'
p="motmem.py"; s=open(p).read()
a='''                v = (start[:, None] + SHIFT + np.arange(ON_SCREEN)).ravel()
                w = ridge('''
assert s.count(a)==1
s=s.replace(a,'''                if ver == "aligned" and atlas == "DK" and how == SCALINGS[0]:   # chance level of the procedure
                    rng = np.random.default_rng(seed("classifier-above-chance", 100 + int(ser["sub"])))
                    r["null"] = []
                    for _ in range(n_random):
                        z = y.copy()
                        for five in (True, False):          # labels shuffled among trials with as many targets
                            i = np.where((loc.targets == 5).to_numpy() == five)[0]
                            z[i] = rng.permutation(z[i])
                        k2 = [f"{u}{v}" for u, v in zip(z, loc.targets)]
                        q = cross_validate(L, start, z, folds_in_order(k2))[0]
                        r["null"].append(float((np.sign(q) == z[:, None]).mean()))
'''+a)
open(p,"w").write(s)
E
cat > $TMPDIR/build.py <<'PY'
import nbformat as nbf, sys, re, yaml
dev="--dev" in sys.argv
ROOT="
C={c["id"]:c for c in yaml.safe_load(open(ROOT+"/claims/poppenk-2017.yaml"))["claims"]}
cells=[]
md=lambda s:cells.append(nbf.v4.new_markdown_cell(s.strip()))
def code(s,*tags):
    c=nbf.v4.new_code_cell(s.strip("\n")); 
    if tags: c.metadata["tags"]=list(tags)
    cells.append(c)
RES={}
exec(open(sys.argv[1]).read())     # RES: conclusions by claim, and SUMMARY
def claim(cid,title,body,pre=""):
    q=" ".join(C[cid]["quote"].split())
    md(f"### {title}\n\nClaim `{cid}`. {' '.join(C[cid]['statement'].split())}\n\n> {q}\n>\n> {C[cid]['source']}\n\n{pre}")
    code(body,f"claim:{cid}")
    md(RES.get(cid,"**Result: TODO.**"))
BLOCK=["staircase-dot-velocity","trials-to-criterion","fig3a-visualization-load","fig3a-visualization-above-null","fig3a-visualization-lures-lower","visualization-within-trial-variance","visualization-upward-drift","criterion-visualization-scores","localizer-five-targets-below-full-recall","localizer-one-target-at-full-recall","phase5-below-full-recall"]
rows="\n".join(f"| `{k}` | {'blocked: data missing' if k in BLOCK else 'tested'} |" for k in C)
md(f"""
# Reproducing Poppenk & Norman (2017) from OpenNeuro ds002311

**Paper.** Poppenk J, Norman KA (2017). Multiple-object tracking as a tool for parametrically modulating memory
reactivation. *Journal of Cognitive Neuroscience*. [doi:10.1162/jocn_a_01132](https://doi.org/10.1162/jocn_a_01132).
The claims file was written from the full text in PubMed Central (PMC5502712).

**Dataset.** [OPENNEURO:ds002311](https://openneuro.org/datasets/ds002311/versions/1.1.0), snapshot 1.1.0
(doi:10.18112/openneuro.ds002311.v1.1.0). The paper cites no dataset version. 1.1.0 is the newest of two, and the only
one with the events files; the images are the same files in both (shown below). Every file is read into memory from the
address the archive pins to the snapshot. The identifier (checksum) of each file read is printed in the first cell.

**Outside input.** FreeSurfer's average subject `fsaverage` with its two cortical parcellations (Desikan-Killiany and
Destrieux), as MNE-Python distributes it (OSF file 3bxqt, version 2, MD5 checked). The paper made its mask with
FreeSurfer v5.1, which cannot be installed from a locked Python environment, so its parcellations are carried to each
participant by registration.

**What the dataset holds.** 23 participants; T1w, fieldmap and BOLD of Phases 3 to 6; for each trial the word, the
condition, and the response to the dot probe or to the memory test. It holds no visualization ratings and nothing from
Phases 1 and 2.

| Claim | Status |
|---|---|
{rows}
""")
code('''
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import requests
from scipy import stats

import motmem as mm

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 400)
warnings.filterwarnings("ignore", category=FutureWarning)

t0 = time.time()
files = mm.list_files()
old = mm.list_files("1.0.0")
images = [n for n in files if n.endswith(".nii.gz")]
print("snapshot", mm.TAG, ":", len(files), "files;", len(images), "images, of which",
      sum(old.get(n, {}).get("id") == files[n]["id"] for n in images), "are the same files in 1.0.0;",
      "events files:", sum(n.endswith("events.tsv") for n in files), "in 1.1.0,", sum(n.endswith("events.tsv") for n in old), "in 1.0.0")
print("distinct image checksums:", len({files[n]["id"] for n in images}))
print("\\nidentifier of each file read")
for n in sorted(files):
    if n.endswith((".tsv", ".nii.gz", "bold.json")):
        print(n.split("/")[-1], files[n]["id"].split("--")[-1].split(".")[0])
''')
md("""
## Data check

First the behaviour, then the problems found in the files, each in a cell of its own that can be run after the first
one, then the images.
""")
code('''
ev = mm.load_events(files)
print("participants:", ev["sub"].nunique(), "| trials per participant and run:")
print(ev.groupby(["task", "run"]).size().div(23).rename("trials").to_string())
print("\\ntrials per participant and condition (minimum, maximum over participants)")
print(ev.groupby(["task", "cond", "sub"]).size().groupby(["task", "cond"]).agg(["min", "max"]).to_string())
print("\\nvalues by condition (rt in ms; `answered` is the number of trials with a response)")
print(ev.groupby(["task", "cond"]).agg(trials=("acc", "size"), answered=("answered", "sum"), accuracy=("acc", "mean"),
                                       rt_min=("rt", "min"), rt_median=("rt", "median"), rt_max=("rt", "max")).round(3).to_string())
print("\\n`acc` equals (resp == cresp) on", int((ev.acc == (ev.resp == ev.cresp)).sum()), "of", len(ev), "trials;",
      "trials without a response have acc", ev.acc[~ev.answered].unique().tolist())
mot = ev[ev.task == "mot"].groupby(["sub", "stim"]).cond.agg(["nunique", "size", "first"])
print("Phase 5 words: condition constant over runs for", int((mot["nunique"] == 1).sum()), "of", len(mot), "; shown 3 times:", int((mot["size"] == 3).sum()))
for t in ("prememory", "postmemory"):
    j = ev[ev.task == t].merge(mot["first"].rename("phase5").reset_index(), on=["sub", "stim"], how="left")
    print(t, "condition against Phase 5 condition:", j.groupby(["cond", j.phase5.fillna("absent")]).size().to_dict())
for t, (period, first) in {"loc": (32, 26), "mot": (32, 26), "prememory": (22, 13.6), "postmemory": (22, 13.6)}.items():
    e = ev[ev.task == t]
    r = e.onset - first - period * e.trial
    print(f"{t}: onset minus ({first} + {period} x trial) s: {r.min():.2f} to {r.max():.2f}; event duration {e.duration.min()} to {e.duration.max()} s")
''',"sanity")
md("""
The counts per condition are those of the paper (32 localizer trials, 8 of each type; 10, 10 and 5 trials per Phase 5
run; 30 cues in each memory test, 10 per condition). The onsets follow the paper's trial lengths, 32 s for tracking and
22 s for memory trials, and the events lie late in the trial: an MOT trial is 2 s of targets, 18 s of motion and then
the probe, so an onset at 26 s is the probe of a trial that began at 6 s. The word therefore appears 18 s before the
onset in the file, and the cue of a memory trial about 8 s before.
""")
md("### Files that cannot be decompressed")
code('''
from concurrent.futures import ThreadPoolExecutor
import gzip, hashlib, zlib
import motmem as mm
files = mm.list_files()
images = sorted(n for n in files if n.endswith(".nii.gz"))
with ThreadPoolExecutor(12) as ex:
    no_0x20 = [n for n, bad in zip(images, ex.map(lambda n: mm.damaged(files, n), images)) if bad]
print("gzip files whose first 200 kB hold no byte 0x20 (about 800 expected):", len(no_0x20), "of", len(images))
small = [n for n in images if "/func/" not in n]
fails = []
for n in small:                                    # T1w and fieldmap files, read whole
    b = mm.fetch(files[n]["urls"][0])
    try:
        gzip.decompress(b)
    except zlib.error as e:
        fails.append(n)
        print(f"{n}: MD5 as the archive lists it: {hashlib.md5(b).hexdigest() in files[n]['id']}; bytes 0x20: {b.count(b' ')} of {len(b)}; {e}")
print("T1w and fieldmap files that fail to decompress are the ones without 0x20:", sorted(fails) == [n for n in no_0x20 if n in small])
print("BOLD files without 0x20:", *[n.split("/")[-1] for n in no_0x20 if n not in small], sep="\\n  ")
''',"finding-damaged-gzip")
md("### What the events files hold")
code('''
import motmem as mm
files = mm.list_files()
ev = mm.load_events(files)
import io, pandas as pd
one = lambda n: pd.read_csv(io.BytesIO(mm.fetch(files[n]["urls"][0])), sep="\\t").columns.tolist()
print("columns of the events files:", {t: one(mm.func_name("01", t, 1, "events.tsv")) for t in ("loc", "mot", "prememory", "postmemory")})
print("tasks in the dataset:", sorted(ev.task.unique()))
print("files outside the participants' folders:", sorted(n for n in files if not n.startswith("sub-")))
print("files that are not BOLD, events, T1w or fieldmap in the participants' folders:",
      [n for n in files if n.startswith("sub-") and not n.endswith(("bold.nii.gz", "events.tsv", "T1w.nii.gz", "fieldmap.nii.gz"))])
''',"finding-missing-behaviour")
code('''
import motmem as mm
files = mm.list_files()
ev = mm.load_events(files)
print("sidecars that describe the events columns:", [n for n in files if n.endswith("events.json")], "| README:", [n for n in files if "README" in n])
e = ev[(ev["sub"] == "01") & (ev.task == "mot") & (ev.run == 1)]
print("first onsets, Phase 5 run 1:", e.onset.head(4).tolist(), "durations:", e.duration.head(4).tolist(), "s")
print("A trial lasts 32 s: 2 s targets, 18 s motion with the word on screen, 3 s probe, 1 s feedback, 4 s sums, 4 s fixation.")
print("run length 405 volumes x 2 s = 810 s; if the onset is the probe, the last trial ends at", round(e.onset.max() - 20 + 32, 1),
      "s; if it were the word, at", round(e.onset.max() - 2 + 32, 1), "s")
''',"finding-onset-undocumented")
code('''
import motmem as mm
ev = mm.load_events(mm.list_files())
e = ev[ev.task.str.endswith("memory") & ev.answered]
big = e.rt_raw > 10000
print("memory-test response times:", len(e), "| above 10,000:", int(big.sum()), {t: int(g.sum()) for t, g in big.groupby(e.task)})
print("range of the others:", e.rt_raw[~big].min(), "to", e.rt_raw[~big].max(), "| range of the large ones:", e.rt_raw[big].min(), "to", e.rt_raw[big].max())
print("large ones divided by 1000:", (e.rt_raw[big] / 1000).min(), "to", (e.rt_raw[big] / 1000).max(), "ms; display durations", e.duration.min(), "to", e.duration.max(), "s")
print("others above 2500:", int((e.rt_raw[~big] > 2500).sum()))
''',"finding-rt-units")
md("""
Response times up to 2.5 s are in milliseconds and later ones in microseconds. Below, `rt` divides the large ones by
1000, which puts them between 2.5 s and the paper's 3 s limit.
""")
code('''
import json
import motmem as mm
files = mm.list_files()
ev = mm.load_events(files)
for n in sorted(f for f in files if f.endswith("bold.json")):
    task = n.split("_")[0][5:]
    print(n, "RepetitionTime", json.loads(mm.fetch(files[n]["urls"][0]))["RepetitionTime"], "s | last onset in the events",
          ev.onset[ev.task == task].max(), "s | volumes", {"loc": 517, "mot": 405}.get(task, 335), "| paper: TR 2 s")
''',"finding-repetition-time")
code('''
import numpy as np
import motmem as mm
ev = mm.load_events(mm.list_files())
p = ev[ev.task == "postmemory"]
late = p.rt > 2500
print("display duration in the memory tests:", p.duration.median(), "s (the paper gives participants 3 s to choose)")
print("Phase 6 answers after 2.5 s:", int(late.sum()), "| scored correct in `acc`:", int(p.acc[late].sum()))
ratio = lambda d: round(mm.bsr(d, mm.seed("fig4b-accuracy-reactivated-not-lower")), 2)
for name, acc in (("acc as in the file", p.acc), ("answers after 2.5 s counted wrong", p.acc * ~late)):
    a = acc.groupby([p["sub"], p.cond]).mean().unstack()
    print(f"{name}: 5 targets - omitted {ratio(a.hard - a.omit)}, 1 target - omitted {ratio(a.easy - a.omit)}, 5 - 1 targets {ratio(a.hard - a.easy)}")
print("paper: -1.47, -0.95, -0.29")
''',"finding-late-responses")
md("""
## Images

For each participant: fsaverage is registered to the T1w image and its parcellations give the recall mask, limited to the
T1w image's grey matter; the mean image of the localizer run (the first functional run) is aligned to the T1w image;
every volume of the six runs is realigned to that mean image; the mask's voxels are high-pass filtered (160 s) and
despiked. The classifier is then fitted under every reading the criteria name. `motmem.py` holds each step and says
where its parameters come from. This cell takes most of the notebook's time.
""")
code("t1 = time.time()\n"+('import pickle, os\nR = pickle.load(open(os.environ["TMPDIR"] + "/img.pkl", "rb"))' if dev else "R = mm.process_all(files, ev)")+'''
print(f"{time.time() - t1:.0f} s")
used = [s for s in R if "readings" in R[s]]
rows = []
for s in R:
    r = R[s]
    c = r["checks"]
    rows.append(dict(sub=s, unreadable=", ".join(r["unreadable"]) or "-", DK=r.get("voxels", {}).get("DK"), Destrieux=r.get("voxels", {}).get("Destrieux"),
                     dropped=r.get("dropped"), volumes="/".join(str(c[k]["volumes"]) if k in c else "-" for k in mm.RUNS),
                     within=max((np.ptp(c[k]["motion"][:, 3:], axis=0).max() for k in c), default=np.nan),
                     between=max((mm.displacement(c[k]["motion"]).max() for k in c), default=np.nan),
                     slow=np.mean([c[k]["slow_share"] for k in c]) if c else np.nan,
                     overlap=r.get("dice_epi_t1", {}).get("DK")))
print(pd.DataFrame(rows).round(2).to_string(index=False))
print("\\nDK, Destrieux: voxels in the recall mask; dropped: voxels left out because they are blank in a run; volumes: loc/mot 1-3/pre/post;")
print("within: largest range of any translation inside a run (mm); between: largest displacement from the localizer's mean image (mm, rotations on 50 mm);")
print("slow: share of the deposited signal's variance below 1/160 Hz; overlap: Dice of the T1w-based mask with the one made from the EPI alone")
print("\\nparticipants with a readable localizer, used below:", len(used), "| without:", [s for s in R if s not in used])
print("participants whose mask comes from the EPI alone (T1w unreadable):", [s for s in used if "T1w" in R[s]["unreadable"]])
''',"sanity")
code('''
import nibabel as nib
r = {s: R[s]["checks"] for s in used}
low = [c["minimum"] for v in r.values() for c in v.values()]
print("minimum of the deposited BOLD values, over", len(low), "runs:", round(min(low), 1), "to", round(max(low), 1), "(magnitude images have no negative values)")
print("participants with fractional values:", [s for s in used if any(c["fractional"] for c in r[s].values())], "| stored type of the others:",
      sorted({c["dtype"] for s in used for c in r[s].values() if not c["fractional"]}))
A = R["01"]["epi_affine"]
print("EPI grid, sub-01:", R["01"]["qc"]["mean"].shape, "spacing", nib.affines.voxel_sizes(A).round(2).tolist(), "mm | paper: 34 slices, 3 mm thick, 64 x 64")
print("mean of each of the last three slices, sub-01:", R["01"]["qc"]["mean"][:, :, -3:].mean((0, 1)).round(1).tolist())
mi = pd.DataFrame({s: R[s]["unwarp_mi"] for s in used if "unwarp_mi" in R[s]}, index=mm.UNWARP).T
print("\\nmutual information of the mean EPI with the T1w after a further shift along the second axis, in voxels per rad/s of fieldmap, mean over", len(mi), "participants:")
print(mi.mean().round(4).to_dict(), "| no further shift is better than -0.002 in", int((mi[0.0] > mi[-0.002]).sum()), "and than 0.002 in", int((mi[0.0] > mi[0.002]).sum()))
fr = [R[s]["fmap_range"] for s in used if "fmap_range" in R[s]]
print("fieldmap values:", np.round(np.min(fr), 1), "to", np.round(np.max(fr), 1), "(no unit given)")
''',"finding-bold-processing")
md("""
The deposited BOLD files hold negative values, and in some participants fractional ones, which a scanner's magnitude
images do not have; so they have been resampled, which the dataset does not say. A further distortion correction does not improve their
match to the T1w image. This is consistent with images already corrected for motion and distortion; it does not prove it.
They are not high-pass filtered: much of their variance is slower than 1/160 Hz. No distortion correction is applied
here. The runs of one participant are 1 to 3 mm apart, so every volume is realigned to the localizer's mean image, as the
paper did; results without this step are shown as a variant (`deposited`).
""")
code('''
short = [(s, k[0]) for s in used for k in mm.RUNS if k in R[s]["checks"] and R[s]["checks"][k]["volumes"] != {"loc": 517, "mot": 405}.get(k[0], 335)]
print("runs with a volume count other than the paper's:", short, [R[s]["checks"][t, 1]["volumes"] for s, t in short])

# Clock: each participant's mean signal around the trials against the mean of the others, for shifts of -3 to 3 volumes.
off = {}
for k in mm.RUNS:
    have = [s for s in used if k in R[s]["curves"]]
    best = []
    for s in have:
        o = np.mean([R[q]["curves"][k] for q in have if q != s], 0)
        best.append(int(np.argmax([np.corrcoef(np.roll(R[s]["curves"][k], -l), o)[0, 1] for l in range(-3, 4)])) - 3)
    off[k] = {s: b for s, b in zip(have, best) if abs(b) > 1}
    print(f"{k[0]} {k[1]}: best shift 0 in {best.count(0)}, within 1 volume in {sum(abs(b) <= 1 for b in best)} of {len(best)}; others: {off[k]}")
lag = np.array([R[s]["readings"]["aligned", "DK", "mean kept"]["lag"] for s in used])
print("\\nlocalizer, held-out accuracy (cue or lure) with the labels shifted by k volumes from the paper's 4 s:")
print(pd.Series(lag.mean(0), index=list(mm.LAGS)).round(3).to_dict())
print("participants whose accuracy is higher at 0 than at -8:", int((lag[:, list(mm.LAGS).index(0)] > lag[:, list(mm.LAGS).index(-8)]).sum()), "of", len(lag))
''',"sanity")
md("""
Over participants, decoding of the localizer's labels is best at the paper's 4 s delay and falls towards chance when the
labels are shifted, so the events and the volumes share a clock. In single runs the check by the mean signal is weaker:
the runs listed as "others" are those where it does not place the trials within one volume.
""")
code('''
show = ["01", "05", "13", "02"]
fig, ax = plt.subplots(len(show), 6, figsize=(12, 8.4))
for i, s in enumerate(show):
    q = R[s]["qc"]
    for j, z in enumerate((9, 12, 17, 22, 26, 30)):
        ax[i, j].imshow(q["mean"][:, ::-1, z].T, cmap="gray")
        if q["mask"][:, :, z].any():
            ax[i, j].contour(q["mask"][:, ::-1, z].T, [0.5], colors="tab:orange", linewidths=0.8)
        ax[i, j].set_axis_off()
    ax[i, 0].set_title(f"sub-{s}" + (" (from the EPI alone)" if "T1w" in R[s]["unreadable"] else ""), fontsize=9, loc="left")
fig.suptitle("Recall mask (Desikan-Killiany labels) on the mean image of the localizer run", fontsize=10)
plt.tight_layout()
plt.show()
''')
md("""
## The test

The paper's bootstrap ratio (BSR) is the mean difference over participants divided by its standard deviation in 10,000
resamples of the participants. Each ratio is given under the claim's seed, with its range over the claim's five seeds.
""")
code('''
SEEDS = (0, 1000, 2000, 3000, 4000)
loc, ph5, pre, post = (ev[ev.task == t] for t in ("loc", "mot", "prememory", "postmemory"))


def table(claim, diffs, paper=None):
    """BSR of each named set of participant differences; returns the ratios under the five seeds."""
    rows, out = [], {}
    for name, d in diffs.items():
        d = pd.Series(d).dropna()
        b = mm.bsr5(d, claim)
        out[name] = b
        rows.append(dict(reading=name, n=len(d), mean=d.mean(), sd=d.std(), min=d.min(), max=d.max(), BSR=b[0], seeds=f"{min(b):.2f} to {max(b):.2f}"))
    print(pd.DataFrame(rows).round(4).round({"BSR": 2}).to_string(index=False))
    if paper is not None:
        print("paper:", paper)
    return out


def judged(rule):
    """The criterion's outcome under each of the five seeds; the first is the claim's own."""
    print("criterion:", [rule(k) for k in range(5)])


def acc(t, answered_only=False):
    return (t[t.answered] if answered_only else t).groupby("sub").acc.mean()


def rt(t, correct_only=False, how="median"):
    return (t[t.acc == 1] if correct_only else t[t.answered]).groupby("sub").rt.agg(how)


def row(name, s, digits=2):
    print(f"{name}, by participant:", " ".join(f"{v:.{digits}f}" for v in s))


def near(x, value, tol):
    return abs(x - value) <= tol
''')
md("## Dot tracking")
def goal(cid,title,var,paper,rng):
    claim(cid,title,f'''
hard = {var}[{var}.targets == 5]
two = lambda f: (f(hard[hard.cue]) + f(hard[~hard.cue])) / 2
b = table("{cid}", {{
    "main: trials pooled, no response = wrong": acc(hard) - 0.85,
    "pooled, no response left out": acc(hard, True) - 0.85,
    "mean of cue and lure accuracy": two(acc) - 0.85,
    "mean of the two, no response left out": two(lambda t: acc(t, True)) - 0.85,
    "cue trials only": acc(hard[hard.cue]) - 0.85}}, "BSR {paper}")
a = acc(hard)
print(f"accuracy with 5 targets: mean {{a.mean():.3f}}, range {{a.min():.3f}} to {{a.max():.3f}} (paper {rng}); trials without a response: {{int((~hard.answered).sum())}} of {{len(hard)}}")
row("accuracy", a)
judged(lambda k: "reproduced" if abs(b["main: trials pooled, no response = wrong"][k]) < 1.96 else "not reproduced")
''')
goal("fig2a-localizer-accuracy-at-goal","Localizer: 5-target accuracy at the 85% goal","loc","0.83","0.75 to 1.00")
goal("fig2b-phase5-accuracy-at-goal","Phase 5: 5-target accuracy at the 85% goal","ph5","1.52","0.70 to 1.00")
claim("fig2a-localizer-one-target-more-accurate","Localizer: more accurate with 1 target",'''
one, five = loc[loc.targets == 1], loc[loc.targets == 5]
b = table("fig2a-localizer-one-target-more-accurate", {
    "cues and lures, no response = wrong": acc(one) - acc(five),
    "cues and lures, no response left out": acc(one, True) - acc(five, True),
    "cues only, no response = wrong": acc(one[one.cue]) - acc(five[five.cue]),
    "cues only, no response left out": acc(one[one.cue], True) - acc(five[five.cue], True)}, "BSR 3.31 (tolerance 0.331)")
print(f"accuracy: 1 target {acc(one).mean():.3f}, 5 targets {acc(five).mean():.3f}")
row("difference", acc(one) - acc(five))
judged(lambda k: "reproduced" if any(v[k] > 1.96 and near(v[k], 3.31, 0.331) for v in b.values()) else "partially reproduced" if any(v[k] > 1.96 for v in b.values()) else "not reproduced")
''')
claim("fig2b-phase5-one-target-more-accurate","Phase 5: more accurate with 1 target",'''
one, five = ph5[ph5.targets == 1], ph5[ph5.targets == 5]
two = lambda f: (f(five[five.cue]) + f(five[~five.cue])) / 2
b = table("fig2b-phase5-one-target-more-accurate", {
    "cues and lures: trials pooled, no response = wrong": acc(one) - acc(five),
    "cues and lures: trials pooled, no response left out": acc(one, True) - acc(five, True),
    "cues and lures: mean of the two conditions, no response = wrong": acc(one) - two(acc),
    "cues and lures: mean of the two conditions, no response left out": acc(one, True) - two(lambda t: acc(t, True)),
    "cues only, no response = wrong": acc(one) - acc(five[five.cue]),
    "cues only, no response left out": acc(one, True) - acc(five[five.cue], True)}, "BSR 6.28 (tolerance 0.628)")
print(f"accuracy: 1 target {acc(one).mean():.3f}, 5 targets {acc(five).mean():.3f}")
row("difference (pooled)", acc(one) - acc(five))
rule = lambda sets: (lambda k: "reproduced" if any(b[n][k] > 1.96 and near(b[n][k], 6.28, 0.628) for n in sets) else "partially reproduced" if any(b[n][k] > 1.96 for n in sets) else "not reproduced")
print("with the 5-target trials pooled, "); judged(rule([n for n in b if "mean of" not in n]))
print("with the mean of the two conditions as well, "); judged(rule(list(b)))
''',"The criterion takes the 5-target trials as \"cues and familiar lures together\" and does not say how they are put together. The paper's test is on \"condition means\" (Methods, Significance testing), and its Figure 2 shows cues and familiar lures as separate conditions, so both ways are run: all trials pooled (30 cue and 15 lure trials), and the mean of the two conditions' accuracies.")
claim("phase5-one-target-faster","Phase 5: faster with 1 target",'''
one, five = ph5[ph5.targets == 1], ph5[ph5.targets == 5]
b = table("phase5-one-target-faster", {
    "all answered, cues and lures": rt(one) - rt(five),
    "all answered, cues only": rt(one) - rt(five[five.cue]),
    "correct only, cues and lures": rt(one, True) - rt(five, True),
    "correct only, cues only": rt(one, True) - rt(five[five.cue], True)}, "BSR -2.41 (tolerance 0.241)")
judged(lambda k: "reproduced" if any(v[k] < -1.96 and near(v[k], -2.41, 0.241) for v in b.values()) else "partially reproduced" if any(v[k] < -1.96 for v in b.values()) else "not reproduced")
print(f"median RT (ms), mean over participants: 1 target {rt(one).mean():.0f}, 5 targets {rt(five).mean():.0f}, 5 targets cues {rt(five[five.cue]).mean():.0f}")
row("difference, all answered, cues only (ms)", rt(one) - rt(five[five.cue]), 0)
print("\\nvariant, not among the criterion's readings: the median within each run, averaged over the three runs")
per_run = lambda t: t[t.answered].groupby(["sub", "run"]).rt.median().groupby("sub").mean()
_ = table("phase5-one-target-faster", {"per run, cues and lures": per_run(one) - per_run(five), "per run, cues only": per_run(one) - per_run(five[five.cue])})
''')
claim("localizer-rt-load-no-difference","Localizer: no RT difference with the number of targets",'''
one, five = loc[loc.targets == 1], loc[loc.targets == 5]
b = table("localizer-rt-load-no-difference", {
    "main: all answered, cues and lures": rt(one) - rt(five),
    "correct only, cues and lures": rt(one, True) - rt(five, True),
    "all answered, cues only": rt(one[one.cue]) - rt(five[five.cue])}, "BSR -1.03")
row("difference (ms)", rt(one) - rt(five), 0)
judged(lambda k: "reproduced" if abs(b["main: all answered, cues and lures"][k]) < 1.96 else "not reproduced")
''')
claim("fig2-cue-lure-accuracy-no-difference","Accuracy does not differ between cues and lures",'''
sets = {"localizer, 5 targets": loc[loc.targets == 5], "localizer, 1 target": loc[loc.targets == 1], "Phase 5, 5 targets": ph5[ph5.targets == 5]}
d = {f"{n}, no response = wrong": acc(t[t.cue]) - acc(t[~t.cue]) for n, t in sets.items()}
d.update({f"{n}, left out": acc(t[t.cue], True) - acc(t[~t.cue], True) for n, t in sets.items()})
b = table("fig2-cue-lure-accuracy-no-difference", d, "BSR -0.28, 1.26, -0.30")
n_ok = lambda k: sum(abs(v[k]) < 1.96 for v in list(b.values())[:3])
judged(lambda k: {3: "reproduced", 0: "not reproduced"}.get(n_ok(k), "partially reproduced"))
''')
claim("cue-lure-rt-no-difference","RT does not differ between cues and lures",'''
d = {f"{n}, all answered": rt(t[t.cue]) - rt(t[~t.cue]) for n, t in sets.items()}
d.update({f"{n}, correct only": rt(t[t.cue], True) - rt(t[~t.cue], True) for n, t in sets.items()})
b = table("cue-lure-rt-no-difference", d, "BSR 0.73, 0.78, -0.88")
n_ok = lambda k: sum(abs(v[k]) < 1.96 for v in list(b.values())[:3])
judged(lambda k: {3: "reproduced", 0: "not reproduced"}.get(n_ok(k), "partially reproduced"))
''')
md("""
## The classifier in the localizer

Readings: voxel scaling (each voxel's mean kept, removed, or z-scored within the run) and parcellation
(Desikan-Killiany, DK, or Destrieux), with each volume or each trial scored. Main results use the realigned images. A
variant uses the images as deposited, and another leaves out the participants whose mask came from the EPI alone.
""")
claim("classifier-above-chance","The classifier tells cues from lures",'''
main = [k for k in R[used[0]]["readings"] if k[0] == "aligned"]
get = lambda k, f, who=used: pd.Series({s: f(R[s]["readings"][k]) for s in who})
A = {(k[1], k[2], u): get(k, lambda r: r[u]) for k in main for u in ("volume", "trial")}
b = table("classifier-above-chance", {" / ".join(k): v - 0.5 for k, v in A.items()}, "accuracy 0.58, 95% CI 0.54 to 0.63 (tolerance 0.045), BSR 3.18 (tolerance 0.318); means above are accuracy minus 0.5")
row("accuracy, DK / mean kept / volume", A["DK", "mean kept", "volume"])
print("participants above 0.5:", int((A["DK", "mean kept", "volume"] > 0.5).sum()), "of", len(used))
rng = np.random.default_rng(mm.seed("classifier-above-chance", 1))
v = A["DK", "mean kept", "volume"].to_numpy()
print("95% interval of the mean, same reading:", np.percentile(v[rng.integers(0, len(v), (10000, len(v)))].mean(1), [2.5, 97.5]).round(3))
null = np.array([R[s]["readings"]["aligned", "DK", "mean kept"]["null"] for s in used]).mean(0)
print(f"chance level of the procedure: labels shuffled among trials, mean over participants, {len(null)} shuffles: {null.mean():.3f} ({null.min():.3f} to {null.max():.3f})")
rf = {k: np.array([R[s]["readings"][k]["random_folds"] for s in used]).mean(0) for k in main}
print("mean accuracy with 20 random assignments of trials to folds:", {" / ".join(k[1:]): {u: f"{x[:, i].min():.3f} to {x[:, i].max():.3f}" for i, u in enumerate(("volume", "trial"))} for k, x in rf.items()})
print("images as deposited:", {" / ".join(k[1:]): round(get(k, lambda r: r["volume"]).mean(), 3) for k in R[used[0]]["readings"] if k[0] == "deposited"})
own = [s for s in used if "T1w" not in R[s]["unreadable"]]
print(f"without the {len(used) - len(own)} EPI-based masks: DK / mean kept / volume {A['DK', 'mean kept', 'volume'][own].mean():.3f}, BSR {mm.bsr(A['DK', 'mean kept', 'volume'][own] - 0.5, mm.seed('classifier-above-chance')):.2f}")
ok = lambda k: [n for n, x in b.items() if x[k] > 1.96 and near(x[k], 3.18, 0.318) and near(A[tuple(n.split(" / "))].mean(), 0.58, 0.045)]
judged(lambda k: "reproduced" if ok(k) else "partially reproduced" if any(x[k] > 1.96 for x in b.values()) else "not reproduced")
best = min(A, key=lambda k: abs(A[k].mean() - 0.58))
BEST = ("aligned", best[0], best[1])
print("reading whose accuracy is nearest the paper's 0.58:", best, round(A[best].mean(), 4))
''')
claim("classifier-insensitive-to-load-on-lures","Evidence on lures does not depend on the number of targets",'''
def lures(k, onset=False, who=used):
    out = {}
    for s in who:
        r = R[s]["readings"][k]
        val = pd.Series(mm.phase5_values(r["heldout_tc"]) if onset else r["heldout"].evidence.to_numpy()).groupby(r["heldout"].cond.to_numpy()).mean()
        out[s] = val
    return pd.DataFrame(out).T
main = [k for k in R[used[0]]["readings"] if k[0] == "aligned"]
L = lures(BEST)
name = "main: " + " / ".join(BEST[1:])
d = {name: L.lure_hard - L.lure_easy}
d.update({" / ".join(k[1:]): (x := lures(k)).lure_hard - x.lure_easy for k in main if k != BEST})
d["main reading, onset-normalized 4 to 18 s"] = (x := lures(BEST, True)).lure_hard - x.lure_easy
d["main reading, images as deposited"] = (x := lures(("deposited",) + BEST[1:])).lure_hard - x.lure_easy
b = table("classifier-insensitive-to-load-on-lures", d, "BSR 1.14; mean evidence -0.04 with 5 targets, -0.08 with 1")
print("mean held-out evidence, main reading:", L.mean().round(3).to_dict())
row("5 minus 1 target", L.lure_hard - L.lure_easy)
judged(lambda k: "reproduced" if abs(b[name][k]) < 1.96 else "not reproduced")
''')
md("""
## The classifier in Phase 5

The classifier is trained on the whole localizer and applied to every volume of Phase 5. Participants with an unreadable
Phase 5 run contribute the runs they have. TR 0 is the word's volume (`word`) or the start of the trial one volume
earlier (`trial`), and the window ends at TR 9 or TR 8.
""")
code('''
def phase5(k, onset, last, stat=np.mean, who=used):
    out = {}
    for s in who:
        r = R[s]["readings"][k]
        runs = [r[q] for q in (("mot", 1), ("mot", 2), ("mot", 3)) if q in r]
        c = np.concatenate([x[0] for x in runs])
        v = np.concatenate([mm.phase5_values(x[2], onset, last) for x in runs])
        out[s] = {n: stat(v[c == t]) for n, t in (("cue5", "targ_hard"), ("cue1", "targ_easy"), ("lure5", "lure_hard"))}
    return pd.DataFrame(out).T


runs_of = {s: sum(q in R[s]["readings"][BEST] for q in (("mot", 1), ("mot", 2), ("mot", 3))) for s in used}
print("readable Phase 5 runs:", pd.Series(runs_of).value_counts().to_dict(), "| fewer than three:", {s: n for s, n in runs_of.items() if n < 3})
MAIN = [k for k in R[used[0]]["readings"] if k[0] == "aligned"]
P5 = {(k[1], k[2], onset, f"TR {last}"): phase5(k, onset, last) for k in MAIN for onset in ("word", "trial") for last in (9, 8)}
three = [s for s in used if runs_of[s] == 3]
own = [s for s in used if "T1w" not in R[s]["unreadable"]]
VARIANTS = {"images as deposited": (("deposited",) + BEST[1:], used), "only participants with three runs": (BEST, three), "without EPI-based masks": (BEST, own)}

fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
colors = {"targ_easy": "tab:blue", "targ_hard": "tab:orange", "lure_hard": "0.45", "easy": "tab:blue", "hard": "tab:orange", "omit": "tab:green"}
names = {"targ_easy": "cue, 1 target", "targ_hard": "cue, 5 targets", "lure_hard": "lure, 5 targets", "easy": "1 target in Phase 5", "hard": "5 targets in Phase 5", "omit": "omitted in Phase 5"}
span = []
for a, keys, base, task in ((ax[0], [("mot", 1), ("mot", 2), ("mot", 3)], 3, "mot"), (ax[1], [("postmemory", 1)], 1, "postmemory")):
    t = np.arange(*mm.SPAN[task])
    who = [s for s in used if any(q in R[s]["readings"][BEST] for q in keys)]
    for c in (("targ_easy", "targ_hard", "lure_hard") if task == "mot" else ("easy", "hard", "omit")):
        m = []
        for s in who:
            x = [R[s]["readings"][BEST][q] for q in keys if q in R[s]["readings"][BEST]]
            tc = np.concatenate([q[2][q[0] == c] for q in x])
            z = -mm.SPAN[task][0]
            m.append(np.nanmean(tc - tc[:, z - base + 1:z + 1].mean(1, keepdims=True), 0))
        m = np.array(m)
        se = m.std(0, ddof=1) / np.sqrt(len(m))
        a.plot(t, m.mean(0), color=colors[c], label=names[c])
        a.fill_between(t, m.mean(0) - se, m.mean(0) + se, color=colors[c], alpha=0.2, lw=0)
        span += [m.mean(0).min(), m.mean(0).max()]
    a.axvspan(2, 9 if task == "mot" else 4, color="0.93", zorder=0)
    a.axhline(0, color="0.7", lw=0.7)
    a.set(xlabel="volumes from the word's onset (2 s each)", title=("Phase 5" if task == "mot" else "Phase 6") + f", {len(who)} participants")
    a.legend(frameon=False, fontsize=8)
ax[0].set_ylabel("evidence for associative recall\\n(from baseline)")
plt.tight_layout()
plt.show()
print("reading shown:", BEST, "| bands: standard error; grey: averaging window | range of the plotted means:", np.round([min(span), max(span)], 3))
''')
claim("fig3b-classifier-load","More evidence with 1 target than with 5",'''
b = table("fig3b-classifier-load", {" / ".join(k): v.cue1 - v.cue5 for k, v in P5.items()}, "BSR 2.05 (tolerance 0.205)")
hit = lambda k: [n for n, x in b.items() if x[k] > 1.96 and near(x[k], 2.05, 0.205)]
judged(lambda k: "reproduced" if hit(k) else "partially reproduced" if any(x[k] > 1.96 for x in b.values()) else "not reproduced")
print("combinations within tolerance and above 1.96:", hit(0))
print("above 1.96:", sum(x[0] > 1.96 for x in b.values()), "of", len(b), "| positive:", sum(x[0] > 0 for x in b.values()))
m = P5[BEST[1], BEST[2], "word", "TR 9"]
print("mean evidence,", BEST[1:], "word, TR 9:", m.mean().round(3).to_dict())
row("1 minus 5 targets", m.cue1 - m.cue5)
print("\\nvariants of the reading", BEST[1:])
_ = table("fig3b-classifier-load", {f"{n}, {o}, TR {l}": (x := phase5(k, o, l, who=w)).cue1 - x.cue5 for n, (k, w) in VARIANTS.items() for o in ("word", "trial") for l in (9, 8)})
''')
claim("fig3b-classifier-lures-lower","Less evidence on lures than on cues",'''
b5 = table("fig3b-classifier-lures-lower", {" / ".join(k) + ": lure - cue 5": v.lure5 - v.cue5 for k, v in P5.items()}, "BSR -3.95 (tolerance 0.395)")
b1 = table("fig3b-classifier-lures-lower", {" / ".join(k) + ": lure - cue 1": v.lure5 - v.cue1 for k, v in P5.items()}, "BSR -4.48 (tolerance 0.448)")
pairs = list(zip(b5.values(), b1.values()))
def rule(k):
    if any(x[k] < -1.96 and y[k] < -1.96 and near(x[k], -3.95, 0.395) and near(y[k], -4.48, 0.448) for x, y in pairs):
        return "reproduced"
    return "partially reproduced" if any(x[k] < -1.96 or y[k] < -1.96 for x, y in pairs) else "not reproduced"
judged(rule)
print("both below -1.96 in", sum(x[0] < -1.96 and y[0] < -1.96 for x, y in pairs), "of", len(pairs), "combinations")
print("\\nvariants of the reading", BEST[1:], "word, TR 9")
_ = table("fig3b-classifier-lures-lower", {f"{n}: lure - {c}": (x := phase5(k, "word", 9, who=w)).lure5 - x[c] for n, (k, w) in VARIANTS.items() for c in ("cue5", "cue1")})
''')
claim("classifier-trialwise-normality","Trial-wise evidence is not far from normal",'''
W = {(k[1], k[2], onset, f"TR {last}"): phase5(k, onset, last, stat=lambda v: stats.shapiro(v).pvalue) for k in MAIN for onset in ("word", "trial") for last in (9, 8)}
rows, res = [], {}
for k, v in W.items():
    p5, p1 = mm.bsr5(v.cue5 - 0.05, "classifier-trialwise-normality"), mm.bsr5(v.cue1 - 0.05, "classifier-trialwise-normality")
    res[k] = (v.cue5.mean(), v.cue1.mean(), p5, p1)
    rows.append(dict(reading=" / ".join(k), mean_p_cue5=v.cue5.mean(), mean_p_cue1=v.cue1.mean(), BSR_cue5=p5[0], BSR_cue1=p1[0],
                     seeds5=f"{min(p5):.2f} to {max(p5):.2f}", seeds1=f"{min(p1):.2f} to {max(p1):.2f}", below_05_cue5=int((v.cue5 < 0.05).sum()), below_05_cue1=int((v.cue1 < 0.05).sum())))
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("paper: mean p 0.48 and 0.37 (tolerance 0.048, 0.037), BSR 7.53 and 5.93 (tolerance 0.753, 0.593)")
def rule(k):
    if any(p[k] > 1.96 and q[k] > 1.96 and near(a, 0.48, 0.048) and near(c, 0.37, 0.037) and near(p[k], 7.53, 0.753) and near(q[k], 5.93, 0.593) for a, c, p, q in res.values()):
        return "reproduced"
    return "partially reproduced" if any(p[k] > 1.96 or q[k] > 1.96 for _, _, p, q in res.values()) else "not reproduced"
judged(rule)
print("trials per participant and condition:", sorted({10 * n for n in runs_of.values()}))
rng = np.random.default_rng(mm.seed("classifier-trialwise-normality", 1))
print("mean p of the same test on 30 values drawn from a normal distribution (2000 draws):", round(np.mean([stats.shapiro(rng.normal(size=30)).pvalue for _ in range(2000)]), 3))
two = [stats.shapiro(np.r_[rng.normal(-d, 1, 15), rng.normal(d, 1, 15)]).pvalue for d in (1.0,) for _ in range(2000)]
print("and on an equal mixture of two normals two standard deviations apart:", round(np.mean(two), 3))
''')
md("## The memory test after reactivation (Phase 6)")
claim("fig4b-accuracy-reactivated-not-lower","Accuracy is not significantly lower after reactivation",'''
by = lambda t, v="acc", how="mean": t.groupby(["sub", "cond"])[v].agg(how).unstack()
a, c, q = by(post), by(post[post.answered]), by(pre)
late = by(post.assign(acc=post.acc * ~(post.rt > 2500)))
b = table("fig4b-accuracy-reactivated-not-lower", {
    "main: 5 targets - omitted": a.hard - a.omit, "main: 1 target - omitted": a.easy - a.omit,
    "no response left out: 5 - omitted": c.hard - c.omit, "no response left out: 1 - omitted": c.easy - c.omit,
    "change from Phase 4: 5 - omitted": (a.hard - q.hard) - (a.omit - q.omit), "change from Phase 4: 1 - omitted": (a.easy - q.easy) - (a.omit - q.omit),
    "answers after 2.5 s wrong: 5 - omitted": late.hard - late.omit, "answers after 2.5 s wrong: 1 - omitted": late.easy - late.omit}, "BSR -1.47 (5 targets), -0.95 (1 target)")
print("mean accuracy:", a.mean().round(3).to_dict(), "| Phase 4:", q.mean().round(3).to_dict(), "| no response in", int((~post.answered).sum()), "of", len(post), "trials")
row("5 targets - omitted", a.hard - a.omit)
def rule(k):
    null = [abs(b[n][k]) < 1.96 for n in ("main: 5 targets - omitted", "main: 1 target - omitted")]
    down = (a.hard - a.omit).mean() < 0 and (a.easy - a.omit).mean() < 0
    return "reproduced" if all(null) and down else "partially reproduced" if any(null) else "not reproduced"
judged(rule)
''')
claim("fig4b-accuracy-load-no-difference","Accuracy does not differ between 5 and 1 targets",'''
b = table("fig4b-accuracy-load-no-difference", {
    "main: 5 - 1 targets": a.hard - a.easy, "no response left out": c.hard - c.easy,
    "change from Phase 4": (a.hard - q.hard) - (a.easy - q.easy), "answers after 2.5 s wrong": late.hard - late.easy}, "BSR -0.29")
row("5 - 1 targets", a.hard - a.easy)
judged(lambda k: "reproduced" if abs(b["main: 5 - 1 targets"][k]) < 1.96 else "not reproduced")
''')
claim("fig4c-reactivated-slower","Slower responses after reactivation",'''
ans, ans4 = post[post.answered], pre[pre.answered]
T = {h: by(ans, "rt", h) for h in ("median", "mean")}
T4 = {h: by(ans4, "rt", h) for h in ("median", "mean")}
ontime = by(ans[ans.rt <= 2500], "rt", "median")
right = by(ans[ans.acc == 1], "rt", "median")
d = {f"{h}: {n} - omitted": T[h][x] - T[h].omit for h in T for n, x in (("5 targets", "hard"), ("1 target", "easy"))}
d.update({f"change from Phase 4, {h}: {n} - omitted": (T[h][x] - T4[h][x]) - (T[h].omit - T4[h].omit) for h in T for n, x in (("5 targets", "hard"), ("1 target", "easy"))})
d.update({f"variant, answers within 2.5 s, median: {n} - omitted": ontime[x] - ontime.omit for n, x in (("5 targets", "hard"), ("1 target", "easy"))})
d.update({f"variant, correct answers, median: {n} - omitted": right[x] - right.omit for n, x in (("5 targets", "hard"), ("1 target", "easy"))})
b = table("fig4c-reactivated-slower", d, "BSR 2.51 (5 targets, tolerance 0.251), 2.62 (1 target, tolerance 0.262)")
print("RT (ms), mean over participants of the median:", T["median"].mean().round(0).to_dict())
row("median RT, 5 targets - omitted (ms)", T["median"].hard - T["median"].omit, 0)
row("median RT, 1 target - omitted (ms)", T["median"].easy - T["median"].omit, 0)
def rule(k):
    r = [(b[f"{h}: 5 targets - omitted"][k], b[f"{h}: 1 target - omitted"][k]) for h in T]
    if any(x > 1.96 and y > 1.96 and near(x, 2.51, 0.251) and near(y, 2.62, 0.262) for x, y in r):
        return "reproduced"
    return "partially reproduced" if any(x > 1.96 or y > 1.96 for x, y in r) else "not reproduced"
judged(rule)
''')
claim("fig4c-rt-load-no-difference","RT does not differ between 5 and 1 targets",'''
b = table("fig4c-rt-load-no-difference", {
    "main: median, 5 - 1 targets": T["median"].hard - T["median"].easy, "mean, 5 - 1 targets": T["mean"].hard - T["mean"].easy,
    "change from Phase 4, median": (T["median"].hard - T4["median"].hard) - (T["median"].easy - T4["median"].easy)}, "BSR 0.38")
row("5 - 1 targets (ms)", T["median"].hard - T["median"].easy, 0)
judged(lambda k: "reproduced" if abs(b["main: median, 5 - 1 targets"][k]) < 1.96 else "not reproduced")
''')
claim("fig4d-classifier-five-targets-reduced","Less classifier evidence after reactivation with 5 targets",'''
def memory(k, last, task="postmemory", who=used):
    out = {}
    for s in who:
        if (task, 1) in R[s]["readings"][k]:
            c, _, tc = R[s]["readings"][k][task, 1]
            v = mm.memory_values(tc, last)
            out[s] = {n: v[c == n].mean() for n in ("hard", "easy", "omit")}
    return pd.DataFrame(out).T

P6 = {(k[1], k[2], f"TR {last}"): memory(k, last) for k in MAIN for last in (4, 3)}
b = table("fig4d-classifier-five-targets-reduced", {" / ".join(k): v.hard - v.omit for k, v in P6.items()}, "BSR -2.58 (tolerance 0.258)")
judged(lambda k: "reproduced" if any(x[k] < -1.96 and near(x[k], -2.58, 0.258) for x in b.values()) else "partially reproduced" if any(x[k] < -1.96 for x in b.values()) else "not reproduced")
m = P6[BEST[1], BEST[2], "TR 4"]
print("participants:", len(m), "| without Phase 6 images here:", [s for s in mm.SUBJECTS if s not in m.index])
print("mean evidence,", BEST[1:], "TR 4:", m.mean().round(3).to_dict())
row("5 targets - omitted", m.hard - m.omit)
x = (m.hard - m.omit).to_numpy()
rng = np.random.default_rng(mm.seed("fig4d-classifier-five-targets-reduced", 1))
print("95% bootstrap interval of the mean difference:", np.percentile(x[rng.integers(0, len(x), (10000, len(x)))].mean(1), [2.5, 97.5]).round(3))
print("\\nvariants of the reading", BEST[1:])
d = {f"{n}, TR {l}": (z := memory(k, l, who=w)).hard - z.omit for n, (k, w) in VARIANTS.items() if "three" not in n for l in (4, 3)}
for l in (4, 3):
    z = memory(BEST, l) - memory(BEST, l, "prememory")
    d[f"change from Phase 4, TR {l}"] = z.hard - z.omit
_ = table("fig4d-classifier-five-targets-reduced", d)
''')
claim("fig4d-classifier-other-no-difference","No other difference in classifier evidence",'''
main6 = " / ".join(BEST[1:]) + " / TR 4"
b1 = table("fig4d-classifier-other-no-difference", {" / ".join(k) + ": 1 target - omitted": v.easy - v.omit for k, v in P6.items()}, "BSR -1.47")
b2 = table("fig4d-classifier-other-no-difference", {" / ".join(k) + ": 5 - 1 targets": v.hard - v.easy for k, v in P6.items()}, "BSR -0.72")
def rule(k):
    n = (abs(b1[main6 + ": 1 target - omitted"][k]) < 1.96) + (abs(b2[main6 + ": 5 - 1 targets"][k]) < 1.96)
    return {2: "reproduced", 1: "partially reproduced", 0: "not reproduced"}[n]
print("main reading:", main6)
judged(rule)
''')
claim("fig4-weakening-greatest-five-targets","Weakening is numerically greatest after 5 targets",'''
greatest = lambda t, sign: bool(sign * (t.hard - t.omit).mean() > 0 and sign * (t.hard - t.omit).mean() > sign * (t.easy - t.omit).mean())
show = lambda n, t, sign: print(f"{n:52s} 5 targets {(t.hard - t.omit).mean():9.4f}  1 target {(t.easy - t.omit).mean():9.4f}  greatest after 5 targets: {greatest(t, sign)}")
print("differences from omitted cues (weakening: lower accuracy, longer RT, lower evidence)")
sets = {"accuracy": ({"no response = wrong": a, "no response left out": c}, -1), "RT (ms)": (T, 1), "evidence": ({" / ".join(k): v for k, v in P6.items()}, -1)}
count = 0
for measure, (readings, sign) in sets.items():
    for n, t in readings.items():
        show(f"{measure}, {n}", t, sign)
    count += any(greatest(t, sign) for t in readings.values())
print("measures on which weakening is greatest after 5 targets under some reading:", count, "of 3")
print("criterion:", {3: "reproduced", 0: "not reproduced"}.get(count, "partially reproduced"))
show("variant: accuracy, answers after 2.5 s wrong", late, -1)
''')
md(SUMMARY)
code('print(f"notebook time: {(time.time() - t0) / 60:.0f} min")')
nb=nbf.v4.new_notebook(cells=cells,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}})
for i,c in enumerate(nb.cells): c["id"]=f"c{i:03d}"
nbf.write(nb,sys.argv[2])
PY
echo 'SUMMARY="## Summary"' > $TMPDIR/res.py
cat > $TMPDIR/devrun.sh <<'E'
set -e; cd $TMPDIR; mkdir -p devnb; cp ~/work/encore-registry/encore-registry/entries/poppenk-2017/motmem.py devnb/
v/bin/python build.py res.py devnb/dev.ipynb --dev
uv pip install -q --python v/bin/python nbconvert nbclient pyyaml
cd devnb; timeout 900 ../v/bin/python -m nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 dev.ipynb --output out.ipynb 2>&1 | tail -30
E
(timeout 300 $TMPDIR/v/bin/python $TMPDIR/dev.py); $TMPDIR/v/bin/python -c "import yaml" 2>/dev/null || uv pip install -q --python $TMPDIR/v/bin/python pyyaml; bash $TMPDIR/devrun.sh; date -u
```

```
[NbConvertApp] Converting notebook dev.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 1030635 bytes to out.ipynb
Thu Dec 31 05:21:32 UTC 2026
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat > $TMPDIR/out.py <<'E'
import nbformat,sys,os,base64
nb=nbformat.read(sys.argv[1],4); o=[]
k=0
for c in nb.cells:
    if c.cell_type!="code": continue
    t="".join(x.get("text","") if x.output_type=="stream" else ("ERR "+x.get("evalue","") if x.output_type=="error" else "") for x in c.outputs)
    for x in c.outputs:
        if "data" in x and "image/png" in x["data"]:
            open(f"{os.environ['TMPDIR']}/fig{k}.png","wb").write(base64.b64decode(x["data"]["image/png"]));k+=1
    o.append(f"##### {c.metadata.get('tags')}\n{t}")
s="\n".join(o); i=s.find("identifier of each"); 
print(s)
E
$TMPDIR/v/bin/python $TMPDIR/out.py $TMPDIR/devnb/out.ipynb > $TMPDIR/out.txt; wc $TMPDIR/out.txt; grep -v "^sub-.*_[a-z]*.* [0-9a-f]\{32,\}$" $TMPDIR/out.txt > $TMPDIR/out2.txt; wc -c $TMPDIR/out2.txt; head -c 28000 $TMPDIR/out2.txt
```

```
933  8536 73999 /tmp/claude-1001/out.txt
52172 /tmp/claude-1001/out2.txt
##### None
snapshot 1.1.0 : 332 files; 184 images, of which 184 are the same files in 1.0.0; events files: 138 in 1.1.0, 0 in 1.0.0
distinct image checksums: 184

identifier of each file read
task-loc_bold.json a0f85b30be1e911a8bc616b9456b70057ae493bc
task-mot_bold.json 9eca91905d67ba2d99b44d621e5859360e53210f
task-postmemory_bold.json c43df6c6cdab312816445dfd540211baa4fe6ba6
task-prememory_bold.json 50e521521f36e6fa532f227ea46d3c68fce3db32

##### ['sanity']
participants: 23 | trials per participant and run:
task        run
loc         1      32.0
mot         1      25.0
            2      25.0
            3      25.0
postmemory  1      30.0
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/out2.txt | head -c 29000
```

```
reading  n   mean     sd     min    max  BSR        seeds
               images as deposited, word, TR 9 21 0.0608 0.1311 -0.2542 0.3037 2.20 2.16 to 2.20
               images as deposited, word, TR 8 21 0.0616 0.1282 -0.2316 0.2886 2.27 2.23 to 2.27
              images as deposited, trial, TR 9 21 0.0476 0.1199 -0.2218 0.2597 1.89 1.85 to 1.89
              images as deposited, trial, TR 8 21 0.0478 0.1122 -0.1926 0.2316 2.02 1.98 to 2.02
 only participants with three runs, word, TR 9 17 0.0434 0.1142 -0.1474 0.2500 1.61 1.59 to 1.62
 only participants with three runs, word, TR 8 17 0.0453 0.1128 -0.1308 0.2540 1.70 1.68 to 1.71
only participants with three runs, trial, TR 9 17 0.0404 0.1140 -0.1850 0.1844 1.51 1.49 to 1.51
only participants with three runs, trial, TR 8 17 0.0443 0.1120 -0.1892 0.1989 1.68 1.66 to 1.69
           without EPI-based masks, word, TR 9 19 0.0535 0.1136 -0.1474 0.2500 2.10 2.10 to 2.13
           without EPI-based masks, word, TR 8 19 0.0544 0.1126 -0.1308 0.2540 2.16 2.15 to 2.18
          without EPI-based masks, trial, TR 9 19 0.0426 0.1103 -0.1850 0.1844 1.73 1.71 to 1.73
          without EPI-based masks, trial, TR 8 19 0.0430 0.1070 -0.1892 0.1989 1.80 1.77 to 1.80

##### ['claim:fig3b-classifier-lures-lower']
                                              reading  n    mean     sd     min    max   BSR          seeds
           DK / mean kept / word / TR 9: lure - cue 5 21 -0.1889 0.1884 -0.7107 0.1022 -4.69 -4.69 to -4.63
           DK / mean kept / word / TR 8: lure - cue 5 21 -0.1961 0.1862 -0.6794 0.1008 -4.93 -4.93 to -4.86
          DK / mean kept / trial / TR 9: lure - cue 5 21 -0.1865 0.1728 -0.6110 0.0755 -5.03 -5.05 to -4.98
          DK / mean kept / trial / TR 8: lure - cue 5 21 -0.1968 0.1704 -0.5798 0.0839 -5.39 -5.40 to -5.32
[... 231 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.png"
}
```

Result: no output.

**Agent**

Found one bug: summing two numpy booleans gives 1, so the "other differences" criterion printed the wrong outcome. I'll fix that, strengthen the damaged-file cell, and write the conclusions.

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ["TMPDIR"]+"/build.py"; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''n = (abs(b1[main6 + ": 1 target - omitted"][k]) < 1.96) + (abs(b2[main6 + ": 5 - 1 targets"][k]) < 1.96)''','''n = int(abs(b1[main6 + ": 1 target - omitted"][k]) < 1.96) + int(abs(b2[main6 + ": 5 - 1 targets"][k]) < 1.96)''')
rep('''print("BOLD files without 0x20:", *[n.split("/")[-1] for n in no_0x20 if n not in small], sep="\\n  ")''','''def start(n):                                      # BOLD files: decompress the first megabyte
    r = requests.get(files[n]["urls"][0], headers={"Range": "bytes=0-999999"}, timeout=120)
    try:
        return f"{len(zlib.decompressobj(31).decompress(r.content))} bytes decompressed"
    except zlib.error as e:
        return str(e)
print("BOLD files without 0x20, and what decompressing their first megabyte gives:")
for n in [n for n in no_0x20 if n not in small]:
    print("  ", n.split("/")[-1], ":", start(n))
print("a BOLD file with 0x20, for comparison:", start("sub-05/func/sub-05_task-loc_bold.nii.gz"))''')
rep("import gzip, hashlib, zlib\n","import gzip, hashlib, requests, zlib\n")
rep('''row("accuracy", a)
judged''','''q = two(acc)
print(f"range of the mean of cue and lure accuracy: {{q.min():.3f}} to {{q.max():.3f}}")
row("accuracy", a)
judged''')
open(p,"w").write(s)
E
cat > $TMPDIR/res.py <<'E'
RES={
"fig2a-localizer-accuracy-at-goal":"""**Result: reproduced.** Mean accuracy with 5 targets is 0.864 against the goal of 0.85, BSR 0.83, the paper's value, and the range over participants is 0.75 to 1.00, as in the paper. No variant reaches 1.96.""",
"fig2b-phase5-accuracy-at-goal":"""**Result: reproduced.** Mean accuracy is 0.871, BSR 1.64 with the trials pooled (paper 1.52). The mean of the two conditions' accuracies gives 1.51 and a range of 0.70 to 1.00, the paper's values, so the paper probably averaged the conditions. The result is close to the threshold: leaving out the 7 trials without a response gives 2.27 (pooled) and 2.11 (mean of the two).""",
"fig2a-localizer-one-target-more-accurate":"""**Result: reproduced.** Accuracy is 0.924 with 1 target and 0.864 with 5. BSR 3.25 with cues and lures together and no response counted as wrong (paper 3.31). Every reading is above 1.96.""",
"fig2b-phase5-one-target-more-accurate":"""**Result: reproduced, on an assumption about how the 5-target trials are combined.** Accuracy is 0.957 with 1 target and 0.871 with 5, and every reading is far above 1.96. With the mean of the two 5-target conditions BSR is 6.35, within tolerance of the paper's 6.28. With all 5-target trials pooled it is 7.05, and with cues only 7.16, both above the tolerance (6.91), and the outcome would be partially reproduced. The mean of the conditions is adopted because the paper tests "condition means" and because it also gives the paper's BSR and range for 5-target accuracy (section above).""",
"phase5-one-target-faster":"""**Result: partially reproduced.** Responses are faster with 1 target (by 43 ms), but the criterion's readings give a weaker ratio than the paper's -2.41: -1.98 at most (all answered trials, cues only), just beyond the threshold, and -1.95 with lures included. A reading the criterion does not list, the median within each run averaged over the three runs, gives -2.41 for cue trials, the paper's value.""",
"localizer-rt-load-no-difference":"""**Result: reproduced.** The difference is -41 ms, BSR -1.48, not significant (paper -1.03). With cue trials only the ratio is -1.03.""",
"fig2-cue-lure-accuracy-no-difference":"""**Result: reproduced.** The three ratios are -0.29, 1.27 and -0.30 (paper -0.28, 1.26 and -0.30), and the mean differences -0.011, 0.033 and -0.006.""",
"cue-lure-rt-no-difference":"""**Result: reproduced.** The three ratios are 0.41, 0.67 and -0.38 (paper 0.73, 0.78 and -0.88), with mean differences of 9, 12 and -8 ms. With correct trials only they are -1.64, 0.72 and 0.25.""",
"classifier-above-chance":"""**Result: partially reproduced; the classifier is above chance, and more accurate than the paper reports.** Mean accuracy is 0.65 per volume and 0.70 to 0.73 per trial, with ratios of 7.1 to 7.9, against the paper's 0.58 and 3.18, so no reading is within tolerance. Shuffled labels give 0.485 on average, so the procedure is not biased upwards. Accuracy is above 0.5 in 20 of 21 participants. Realignment, the assignment of trials to folds and the two EPI-based masks change it little.""",
"classifier-insensitive-to-load-on-lures":"""**Result: reproduced.** On lure trials held-out evidence is -0.190 with 5 targets and -0.176 with 1, BSR -0.33. No reading of scaling or labels exceeds 0.61 in size. Both means are further from zero than the paper's -0.04 and -0.08, as expected from a more accurate classifier. With evidence normalized to the word's onset the ratio is 1.84, in the direction of more evidence with 5 targets, still below the threshold.""",
"fig3b-classifier-load":"""**Result: reproduced, on assumptions about the mask's labels and the scaling.** Evidence is higher with 1 target than with 5 in all 24 combinations, but above 1.96 in only 5. Three of these are within tolerance of the paper's 2.05: DK labels, mean kept, TR 0 at the trial's start (2.08 and 2.18), and DK labels, mean removed, TR 0 at the word, window to TR 8 (2.03). With the Destrieux labels no combination exceeds 1.66. The effect is fragile in other ways: with only the 17 participants who have three readable runs it is 1.51 to 1.70.""",
"fig3b-classifier-lures-lower":"""**Result: partially reproduced; the effect is present and stronger than the paper reports for one of the two comparisons.** Evidence on lures is lower than on cues in all 24 combinations, with ratios of -4.56 to -5.84 against cues with 5 targets (paper -3.95) and -4.20 to -5.13 against cues with 1 target (paper -4.48). The second is within tolerance in many combinations, the first in none.""",
"classifier-trialwise-normality":"""**Result: partially reproduced.** Mean Shapiro-Wilk p-values are 0.41 to 0.59 with 5 targets (paper 0.48) and 0.42 to 0.59 with 1 target (paper 0.37), and every ratio against 0.05 is above 5.2. So the values do not depart from normality, but no combination matches the four numbers, mainly because the 1-target p-value is higher here. The test says little about a mixture: values drawn from a normal distribution give a mean p of 0.494, and an equal mixture of two normals two standard deviations apart gives 0.472.""",
"fig4b-accuracy-reactivated-not-lower":"""**Result: reproduced.** Accuracy is 0.761 after 5 targets, 0.752 after 1 target and 0.774 for omitted cues; both differences are negative and not significant (BSR -0.42 and -0.67; paper -1.47 and -0.95). Counting the answers given after 2.5 s as wrong gives -1.45 and -0.94, which match the paper's.""",
"fig4b-accuracy-load-no-difference":"""**Result: reproduced.** The mean difference is 0.009, BSR 0.35 (paper -0.29). Counting the answers given after 2.5 s as wrong gives -0.30.""",
"fig4c-reactivated-slower":"""**Result: reproduced.** With the median RT, cues reactivated with 5 targets are answered 157 ms later than omitted cues (BSR 2.50, paper 2.51) and cues reactivated with 1 target 137 ms later (BSR 2.60, paper 2.62). With the mean RT the ratios are 2.24 and 2.10. The result depends on late and wrong answers: it is 1.84 and 2.28 without the answers after 2.5 s, and 1.93 and 1.80 with correct answers only. The change from Phase 4 is not significant (1.88 and 1.29).""",
"fig4c-rt-load-no-difference":"""**Result: reproduced.** The mean difference in median RT is 20 ms, BSR 0.37 (paper 0.38).""",
"fig4d-classifier-five-targets-reduced":"""**Result: not reproduced.** With the DK labels evidence is lower after 5 targets than for omitted cues, but not significantly: the largest ratio is -1.44 (paper -2.58). With the Destrieux labels it is between -0.70 and 0.29. The main reading's difference is -0.058, with a 95% interval of -0.151 to 0.038. Three participants are missing, because their localizer or Phase 6 file cannot be read, so the test has less power than the paper's.""",
"fig4d-classifier-other-no-difference":"""**Result: reproduced.** The ratios are -0.95 for 1 target against omitted cues (paper -1.47) and -0.25 for 5 against 1 target (paper -0.72). No reading exceeds 1.24 in size. As the 5-target difference is not significant here either, this absence says little about a difference between the conditions.""",
"fig4-weakening-greatest-five-targets":"""**Result: partially reproduced.** Weakening is greatest after 5 targets for RT (157 against 137 ms) and, in 6 of 12 readings, for classifier evidence, but not for accuracy, where the drop is 0.013 after 5 targets and 0.022 after 1. When the answers given after 2.5 s are counted as wrong, the reading that gives the paper's accuracy ratios, the drops are 0.043 and 0.035, and all three measures agree with the paper.""",
}
SUMMARY="""
## Summary

| Claim | Outcome |
|---|---|
| Localizer and Phase 5: 5-target accuracy at the 85% goal (two claims) | Reproduced |
| Localizer: more accurate with 1 target | Reproduced |
| Phase 5: more accurate with 1 target | Reproduced, on an assumption |
| Phase 5: faster with 1 target | Partially reproduced |
| Localizer: no RT difference with the number of targets | Reproduced |
| Accuracy and RT do not differ between cues and lures (two claims) | Reproduced |
| The classifier tells cues from lures above chance | Partially reproduced (more accurate than reported) |
| Evidence on lures does not depend on the number of targets | Reproduced |
| Phase 5: more evidence with 1 target than with 5 | Reproduced, on assumptions |
| Phase 5: less evidence on lures than on cues | Partially reproduced (one ratio stronger than reported) |
| Trial-wise evidence is not far from normal | Partially reproduced |
| Phase 6 accuracy: no significant differences (two claims) | Reproduced |
| Phase 6: slower after reactivation; no difference between 5 and 1 targets (two claims) | Reproduced |
| Phase 6: less classifier evidence after 5 targets | Not reproduced |
| Phase 6: no other difference in classifier evidence | Reproduced |
| Weakening numerically greatest after 5 targets | Partially reproduced |
| Dot speed, trials to criterion, and every claim on visualization ratings (11 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

**How the analysis differs from the paper's.**

- The classifier covers 21 of 23 participants (20 in Phase 6), and four participants lack one or two Phase 5 runs,
  because 23 image files cannot be decompressed.
- The recall mask comes from fsaverage's parcellations carried to each participant by registration, not from FreeSurfer
  v5.1. For two participants with an unreadable T1w file it was made from the EPI alone.
- The deposited images appear to be motion and distortion corrected already. They were realigned once more to the
  localizer's mean image, and no distortion correction was applied. Despiking follows AFNI's rule in Python.
- The paper does not state the scaling of voxels, the labels behind the named gyri, the volume called TR 0 or how the
  5-target conditions are combined. Each was run under the readings shown.

**What was found about the dataset.**

- 23 of 184 image files are damaged: every byte 0x20 is gone and they cannot be decompressed.
- There are no visualization ratings, no data from Phases 1 and 2, no README and no participants table.
- Response times in the memory tests change unit, from milliseconds to microseconds, above 2.5 s.
- The sidecars of four of the six runs give a repetition time of 1 s; it is 2 s.
- The onsets in the events files are those of the probe or the choice display, not of the trial or the word, and no file says so.
- Answers after 2.5 s are scored in `acc`; the paper's accuracy ratios are obtained when they are counted as wrong.
- The BOLD files have been resampled, which the dataset does not say, and hold 36 slices 3.9 mm apart where the paper gives 34 slices of 3 mm.
- Two Phase 6 runs hold 334 volumes in place of 335.
"""
E
bash $TMPDIR/devrun.sh; $TMPDIR/v/bin/python $TMPDIR/out.py $TMPDIR/devnb/out.ipynb > $TMPDIR/out.txt; grep -A14 "BOLD files without" $TMPDIR/out.txt; grep "range of the mean of cue" $TMPDIR/out.txt; grep -A3 "main reading: DK" $TMPDIR/out.txt; date -u
```

```
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
  File "<stdin>", line 5, in rep
AssertionError: (0, 'print("BOLD files without 0x20:", *[n.split("/")[-1] for n in no_0x20 if n not in small], sep="\\n  ")')
[NbConvertApp] Converting notebook dev.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 1040583 bytes to out.ipynb
BOLD files without 0x20:
  sub-02_task-prememory_bold.nii.gz
  sub-04_task-mot_run-01_bold.nii.gz
  sub-04_task-mot_run-03_bold.nii.gz
  sub-11_task-postmemory_bold.nii.gz
  sub-12_task-loc_bold.nii.gz
  sub-12_task-postmemory_bold.nii.gz
  sub-16_task-mot_run-03_bold.nii.gz
  sub-17_task-loc_bold.nii.gz
  sub-19_task-mot_run-01_bold.nii.gz
  sub-19_task-prememory_bold.nii.gz
  sub-20_task-mot_run-01_bold.nii.gz
  sub-20_task-prememory_bold.nii.gz
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import os
p=os.environ["TMPDIR"]+"/build.py"; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep(r'''n = (abs(b1[main6 + ": 1 target - omitted"][k]) < 1.96) + (abs(b2[main6 + ": 5 - 1 targets"][k]) < 1.96)''',r'''n = int(abs(b1[main6 + ": 1 target - omitted"][k]) < 1.96) + int(abs(b2[main6 + ": 5 - 1 targets"][k]) < 1.96)''')
rep(r'''print("BOLD files without 0x20:", *[n.split("/")[-1] for n in no_0x20 if n not in small], sep="\\n  ")''',r'''def start(n):                                      # BOLD files: decompress the first megabyte
    r = requests.get(files[n]["urls"][0], headers={"Range": "bytes=0-999999"}, timeout=120)
    try:
        return f"{len(zlib.decompressobj(31).decompress(r.content))} bytes decompressed"
    except zlib.error as e:
        return str(e)
print("BOLD files without 0x20, and what decompressing their first megabyte gives:")
for n in [n for n in no_0x20 if n not in small]:
    print("  ", n.split("/")[-1], ":", start(n))
print("a BOLD file with 0x20, for comparison:", start("sub-05/func/sub-05_task-loc_bold.nii.gz"))''')
rep("import gzip, hashlib, zlib\n","import gzip, hashlib, requests, zlib\n")
rep('''row("accuracy", a)
judged''','''q = two(acc)
print(f"range of the mean of cue and lure accuracy: {{q.min():.3f}} to {{q.max():.3f}}")
row("accuracy", a)
judged''')
open(p,"w").write(s)
E
python $TMPDIR/fix.py && bash $TMPDIR/devrun.sh; $TMPDIR/v/bin/python $TMPDIR/out.py $TMPDIR/devnb/out.ipynb > $TMPDIR/out.txt; grep -A14 "BOLD files without" $TMPDIR/out.txt; grep "range of the mean of cue" $TMPDIR/out.txt; grep -A3 "main reading: DK" $TMPDIR/out.txt; grep ERR $TMPDIR/out.txt; date -u
cat > entries/poppenk-2017/entry.yaml <<'E'
schema_version: 1
name: poppenk-2017
type: reproduction
title: Memory reactivation during multiple-object tracking (Poppenk and Norman 2017)
description: Tests the findings of Poppenk and Norman (2017) on OpenNeuro dataset ds002311, which holds
  fMRI and behaviour of 23 participants who recalled scenes from word cues while tracking moving dots.
  It tests dot-tracking accuracy and response times, a ridge classifier that tells associative cues from
  familiar lures, the effect of tracking load on the classifier's evidence, and memory after reactivation.
  The visualization ratings and the sessions outside the scanner are not in the dataset, and 23 image
  files cannot be decompressed.
license: Apache-2.0
notebooks:
- path: reproduce_poppenk_2017.ipynb
  title: Reproducing Poppenk and Norman (2017) from OpenNeuro ds002311
  runtime_minutes: 35
helpers:
- motmem.py
related:
- id: openneuro:ds002311/1.1.0
  relation: uses_data
- id: doi:10.1162/jocn_a_01132
  relation: reproduces
E
$TMPDIR/v/bin/python $TMPDIR/build.py $TMPDIR/res.py entries/poppenk-2017/reproduce_poppenk_2017.ipynb
python -c "import yaml,jsonschema,nbformat" && python tools/entry.py lock entries/poppenk-2017 && python tools/entry.py check entries/poppenk-2017
```

```
[NbConvertApp] Converting notebook dev.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 1043608 bytes to out.ipynb
BOLD files without 0x20, and what decompressing their first megabyte gives:
   sub-02_task-prememory_bold.nii.gz : Error -3 while decompressing data: invalid distance too far back
   sub-04_task-mot_run-01_bold.nii.gz : Error -3 while decompressing data: invalid distance too far back
   sub-04_task-mot_run-03_bold.nii.gz : Error -3 while decompressing data: invalid distance too far back
   sub-11_task-postmemory_bold.nii.gz : Error -3 while decompressing data: invalid distance too far back
   sub-12_task-loc_bold.nii.gz : Error -3 while decompressing data: invalid distance too far back
   sub-12_task-postmemory_bold.nii.gz : Error -3 while decompressing data: invalid distance too far back
   sub-16_task-mot_run-03_bold.nii.gz : Error -3 while decompressing data: invalid distance too far back
   sub-17_task-loc_bold.nii.gz : Error -3 while decompressing data: invalid distance too far back
   sub-19_task-mot_run-01_bold.nii.gz : Error -3 while decompressing data: invalid distance too far back
   sub-19_task-prememory_bold.nii.gz : Error -3 while decompressing data: invalid distance too far back
   sub-20_task-mot_run-01_bold.nii.gz : Error -3 while decompressing data: invalid distance too far back
   sub-20_task-prememory_bold.nii.gz : Error -3 while decompressing data: invalid distance too far back
a BOLD file with 0x20, for comparison: 1678516 bytes decompressed

range of the mean of cue and lure accuracy: 0.750 to 1.000
range of the mean of cue and lure accuracy: 0.700 to 1.000
[... 7 more lines not kept]
```

**Agent**

One wording error: the wrong repetition time is in three of the four tasks, not "four of six runs". I'll fix that, write the README and attempt record, then do the full clean run.

**Agent calls Bash**

```bash
sed -i 's/- The sidecars of four of the six runs give a repetition time of 1 s; it is 2 s\./- The sidecars of three of the four tasks give a repetition time of 1 s; it is 2 s./' $TMPDIR/res.py
sed -i 's/(the JSON of four runs says 1)/(the JSON of three of the four tasks says 1)/' entries/poppenk-2017/motmem.py
$TMPDIR/v/bin/python $TMPDIR/build.py $TMPDIR/res.py entries/poppenk-2017/reproduce_poppenk_2017.ipynb
cat > $TMPDIR/rec.py <<'E'
import yaml, os
NB="reproduce_poppenk_2017.ipynb"
MISS="The dataset holds no visualization ratings; the events files have only the response to the dot probe or to the memory choice. The paper names no other deposit of its data."
P12="The dataset holds nothing from Phases 1 and 2, which took place outside the scanner. The paper names no other deposit of its data."
IMG=["21 of 23 participants. The localizer files of sub-12 and sub-17 cannot be decompressed.",
 "The recall mask comes from fsaverage's Desikan-Killiany and Destrieux parcellations, registered to each participant's T1w image and limited to its grey matter, in place of a FreeSurfer v5.1 segmentation with manual checks. For sub-02 and sub-16, whose T1w files cannot be decompressed, the mask was made from the mean EPI alone and is larger and coarser.",
 "The deposited images appear to be motion and distortion corrected already. Every volume was realigned once more to the localizer's mean image, and no distortion correction was applied. The high-pass filter and AFNI's despiking rule were applied in Python.",
 "The localizer is taken as the paper's \"first functional run\" (Methods, fMRI pre-processing), because it is the first of the six runs deposited."]
P5=["Four participants have fewer than three readable Phase 5 runs (sub-04 one; sub-16, sub-19 and sub-20 two) and contribute the runs they have."]
P6=["20 participants. The Phase 6 file of sub-11 cannot be decompressed either."]
READ="The paper does not state the voxel scaling, the labels behind the named gyri, the volume called TR 0 or the end of the window; all 24 combinations of the readings the criterion names were run."
O=[]
def o(claim,outcome,notes,dev=None,measured=None,assumed=None,by=None):
    d=dict(claim=claim,outcome=outcome)
    if by: d["blocked_by"]=by
    else: d.update(notebook=NB,output="claim:"+claim)
    if measured is not None: d["measured"]=measured
    d["notes"]=notes
    if dev: d["deviations"]=dev
    if assumed: d["assumed"]=True
    O.append(d)
b=lambda c,n:o(c,"blocked",n,by="data_missing")
NR="The paper does not say how a trial without a response is scored; it counts as not correct here, as the criterion's main reading has it, and leaving it out is shown."
b("staircase-dot-velocity",P12+" The calibrated dot speeds are in no file.")
b("trials-to-criterion",P12)
o("fig2a-localizer-accuracy-at-goal","reproduced","BSR 0.83 (paper 0.83), mean accuracy 0.864, range 0.75 to 1.00 as in the paper, 23 participants. Variants give 0.35 to 1.15. Over five seeds 0.82 to 0.84.",[NR])
o("fig2b-phase5-accuracy-at-goal","reproduced","BSR 1.64 with trials pooled, the criterion's main reading (paper 1.52); mean accuracy 0.871, range 0.733 to 1.00. The mean of the cue and lure accuracies gives BSR 1.51 and a range of 0.70 to 1.00, the paper's values. The result is near the threshold. Leaving out the 7 trials without a response gives 2.27 pooled and 2.11 for the mean of the two. Over five seeds 1.63 to 1.65.",[NR])
o("fig2a-localizer-one-target-more-accurate","reproduced","BSR 3.25 with cues and lures together and no response counted as not correct (paper 3.31); the other readings give 3.11 to 3.75. Accuracy 0.924 with 1 target and 0.864 with 5. Over five seeds 3.23 to 3.28.",None,3.25)
o("fig2b-phase5-one-target-more-accurate","reproduced","Accuracy 0.957 with 1 target and 0.871 with 5. BSR 6.35 with the mean of the two 5-target conditions (paper 6.28, tolerance 0.628), 7.05 with all 5-target trials pooled and 7.16 with cues only. With the last two alone the outcome would be partially reproduced, as the effect is stronger than the tolerance allows. Question for the paper's authors: is 5-target accuracy the mean of the cue and lure conditions or the accuracy over all trials? Over five seeds 6.28 to 6.38 (pooled 7.00 to 7.10).",
 ["Assumed that 5-target accuracy is the mean of the cue and the familiar lure conditions. The criterion says \"together\" without saying how. The Methods (Significance testing) compare \"condition means\", the Figure 2 legend treats cue and familiar lure trials as separate conditions, and this reading also gives the paper's BSR and range for 5-target accuracy in Phase 5. It was adopted after the pooled result had been seen."],6.35,True)
o("phase5-one-target-faster","partially_reproduced","Participants are 43 ms faster with 1 target. The criterion's readings give BSR -1.95 (all answered, cues and lures), -1.98 (all answered, cues only), -1.38 and -1.77 (correct only), against -2.41 (tolerance 0.241), so one reading is just beyond -1.96 and none within tolerance. A reading the criterion does not list, the median within each run averaged over the three runs, gives -2.41 for cue trials. Question for the paper's authors: was the median taken within each run? Over five seeds the cues-only ratio is -2.00 to -1.98.",
 ["The paper says \"median reaction time\" and does not say whether it is taken over the three runs together; the criterion takes it over the three runs, and the median per run is shown as a variant."],-1.98)
o("localizer-rt-load-no-difference","reproduced","BSR -1.48, mean difference -41 ms (paper -1.03); cues only -1.03, correct trials only -1.52. Over five seeds -1.49 to -1.47.")
o("fig2-cue-lure-accuracy-no-difference","reproduced","BSR -0.29 and 1.27 in the localizer (5 and 1 targets) and -0.30 in Phase 5 (paper -0.28, 1.26, -0.30); mean differences -0.011, 0.033 and -0.006. Leaving out trials without a response gives -0.52, 1.07 and -0.41.",[NR])
o("cue-lure-rt-no-difference","reproduced","BSR 0.41 and 0.67 in the localizer (5 and 1 targets) and -0.38 in Phase 5 (paper 0.73, 0.78, -0.88); mean differences 9, 12 and -8 ms. Correct trials only give -1.64, 0.72 and 0.25.")
o("classifier-above-chance","partially_reproduced","The classifier is above chance and more accurate than the paper reports, so no reading is within tolerance of 0.58 and 3.18. With DK labels, voxel means kept and each volume scored, mean accuracy is 0.646 (95% interval 0.609 to 0.686) and BSR 7.35; the 12 readings give 0.65 to 0.66 per volume and 0.70 to 0.73 per trial, with BSR 7.1 to 7.9. 20 of 21 participants are above 0.5. Shuffled labels give 0.485. Random assignment of trials to folds gives 0.65 to 0.69 per volume. Without the two masks made from the EPI, 0.654 and BSR 7.56. The outputs do not show why the accuracy is higher than the paper's.",
 IMG+["The paper names neither the voxel scaling nor the labels behind the named gyri; the readings the criterion names were all run, and all give this outcome."],[0.646,7.35])
o("classifier-insensitive-to-load-on-lures","reproduced","BSR -0.33 for 5 minus 1 target (paper 1.14), mean held-out evidence -0.190 with 5 targets and -0.176 with 1 (paper -0.04 and -0.08). The other readings of scaling and labels give -0.61 to -0.04. Evidence normalized to the word's onset, 4 to 18 s, gives 1.84.",
 IMG+["The classifier reading is the one whose accuracy is nearest the paper's (DK labels, voxel means kept), as the criterion says."])
b("fig3a-visualization-load",MISS); b("fig3a-visualization-above-null",MISS); b("fig3a-visualization-lures-lower",MISS)
b("visualization-within-trial-variance",MISS); b("visualization-upward-drift",MISS)
b("criterion-visualization-scores",MISS+" The train-to-criterion tests are not in the dataset either.")
for c in ("localizer-five-targets-below-full-recall","localizer-one-target-at-full-recall","phase5-below-full-recall"): b(c,"Depends on criterion-visualization-scores. "+MISS)
o("fig3b-classifier-load","reproduced","Evidence is higher with 1 target than with 5 in all 24 combinations of readings; BSR is above 1.96 in 5, all with DK labels, and within tolerance of 2.05 in 3: voxel means kept with TR 0 at the trial's start (2.08 with the window to TR 9, given as measured, and 2.18 to TR 8), and means removed with TR 0 at the word and the window to TR 8 (2.03). DK labels, means kept and TR 0 at the word give 2.48 and 2.58. No combination with Destrieux labels exceeds 1.66. With only the 17 participants with three readable runs, BSR is 1.51 to 1.70 (DK, means kept). Questions for the paper's authors: how were voxels scaled, which FreeSurfer labels made the recall mask, and which volume is TR 0? Over five seeds the measured ratio is 2.03 to 2.08.",
 IMG+P5+[READ,"Assumed that the mask uses the Desikan-Killiany labels and that voxels were not z-scored. The paper's gyri (precuneus, fusiform, parahippocampal, inferior parietal, superior parietal) are label names of that atlas, FreeSurfer's default parcellation, and the paper mentions no scaling. With Destrieux labels the claim would not be reproduced."],2.08,True)
o("fig3b-classifier-lures-lower","partially_reproduced","Evidence on lures is lower than on cues in all 24 combinations, with both BSRs below -1.96. Against cues with 5 targets it is -4.56 to -5.84, stronger than the paper's -3.95 (tolerance 0.395) in every combination; against cues with 1 target it is -4.20 to -5.13 (paper -4.48, tolerance 0.448). The measured values are for DK labels, voxel means kept, TR 0 at the word, window to TR 9. With the 17 participants with three readable runs they are -3.88 and -3.50.",IMG+P5+[READ],[-4.69,-4.48])
o("classifier-trialwise-normality","partially_reproduced","Mean Shapiro-Wilk p-values are 0.41 to 0.59 (cue, 5 targets) and 0.42 to 0.59 (cue, 1 target) over the 24 combinations, and all BSRs against 0.05 are above 5.2, so both are well above the cutoff; no combination has all four values within tolerance, mainly because the 1-target p-value is above the paper's 0.37. Measured values are for DK labels, voxel means kept, TR 0 at the word, window to TR 9. In a simulation, 30 normal values give a mean p of 0.494 and an equal mixture of two normals two standard deviations apart 0.472, so the test has little power against such a mixture.",
 IMG+P5+[READ,"Participants with unreadable Phase 5 runs have 10 or 20 trials per condition in place of 30."],[0.446,0.532,6.40,7.99])
o("fig4b-accuracy-reactivated-not-lower","reproduced","BSR -0.42 for 5 targets and -0.67 for 1 target against omitted cues (paper -1.47 and -0.95); mean accuracy 0.761, 0.752 and 0.774. Counting the 31 answers given after 2.5 s as wrong gives -1.45 and -0.94. The change from Phase 4 gives 1.42 and 0.79.",[NR])
o("fig4b-accuracy-load-no-difference","reproduced","BSR 0.35, mean difference 0.009 (paper -0.29). Counting the answers given after 2.5 s as wrong gives -0.30.",[NR])
o("fig4c-reactivated-slower","reproduced","With the median RT over all answered trials, BSR 2.50 for 5 targets (157 ms) and 2.60 for 1 target (137 ms) against omitted cues (paper 2.51 and 2.62). With the mean RT 2.24 and 2.10. Without the answers after 2.5 s 1.84 and 2.28; correct answers only 1.93 and 1.80; change from Phase 4 1.88 and 1.29. Over five seeds 2.49 to 2.50 and 2.60 to 2.65.",
 ["Response times above 2.5 s are in microseconds in the files and were converted to milliseconds."],[2.50,2.60])
o("fig4c-rt-load-no-difference","reproduced","BSR 0.37, mean difference 20 ms (paper 0.38); with the mean RT 0.95.",["Response times above 2.5 s are in microseconds in the files and were converted to milliseconds."])
o("fig4d-classifier-five-targets-reduced","not_reproduced","No combination of readings is below -1.96. With DK labels BSR is -1.44 to -1.05 (paper -2.58); with Destrieux labels -0.70 to 0.29. Measured value for DK labels, voxel means kept, window to TR 4: mean difference -0.058, 95% interval -0.151 to 0.038. The direction agrees with the paper with DK labels. The change from Phase 4 gives -0.27 (17 participants). With 20 participants in place of 23 the test has less power than the paper's.",
 IMG+P6+["The paper does not state the voxel scaling, the labels behind the named gyri or the end of the window; all 12 combinations were run and give the same outcome."],-1.22)
o("fig4d-classifier-other-no-difference","reproduced","BSR -0.95 for 1 target against omitted cues (paper -1.47) and -0.25 for 5 against 1 target (paper -0.72); mean differences -0.050 and -0.008. No other reading exceeds 1.24 in size. The 5-target difference is not significant here either, so the absence carries little weight.",
 IMG+P6+["The classifier reading is the one whose accuracy is nearest the paper's (DK labels, voxel means kept), as the criterion says."])
o("fig4-weakening-greatest-five-targets","partially_reproduced","Weakening is greatest after 5 targets for RT (157 against 137 ms, median) and for classifier evidence in 6 of 12 readings, but not for accuracy (a drop of 0.013 after 5 targets and 0.022 after 1). Counting the answers given after 2.5 s as wrong, the drops in accuracy are 0.043 and 0.035, and all three measures agree with the paper.",
 IMG+P6)
F=[]
def f(kind,about,st,sev=None,out=None,ver=None):
    d=dict(kind=kind,about=about,statement=st)
    if sev: d["severity"]=sev
    if out: d.update(notebook=NB,output=out)
    if ver: d["versions"]=ver
    F.append(d)
V=["1.0.0","1.1.0"]
f("format_error","data","23 of the 184 image files cannot be decompressed. The byte 0x20 does not occur in them, where about 1 in 256 to 1 in 340 bytes should have that value, so bytes have been lost and the files cannot be repaired. Their checksums are those the archive lists, so the files were damaged before the archive computed them. They are the localizer runs of sub-12 and sub-17; Phase 5 run 1 of sub-04, sub-19 and sub-20 and run 3 of sub-04 and sub-16; the pre-reactivation test of sub-02, sub-19 and sub-20; the post-reactivation test of sub-11 and sub-12; the T1w images of sub-02 and sub-16; and the fieldmaps of sub-02, 03, 04, 11, 12, 16, 17, 19 and 20.","major","finding-damaged-gzip",V)
f("data_missing","data","The visualization ratings (1 to 4) that participants gave during tracking and in the train-to-criterion tests are not in the dataset, nor are the data of Phases 1 and 2 (dot speed calibration, learning). Eleven of the paper's findings cannot be tested without them.","major","finding-missing-behaviour")
f("metadata_error","data","In the memory-test events files, `rt` is in milliseconds up to 2.5 s and in microseconds above it (74 of 1,245 response times, 2,535,566 to 2,897,008). A mean over trials taken from the column as it is comes out wrong by orders of magnitude.","major","finding-rt-units",["1.1.0"])
f("metadata_error","data","The sidecars of three of the four tasks (mot, prememory, postmemory) give a RepetitionTime of 1 s, and so do the headers of those runs. The paper gives 2 s, and the onsets in the events files run to 794 s in runs of 405 volumes.","major","finding-repetition-time",V)
f("metadata_insufficient","data","No file describes the columns of the events files, and there is no README. The onset is that of the dot probe in the tracking runs, 18 s after the word appeared, and that of the picture choice in the memory tests, about 8 s after the cue. A user who takes it as the start of the trial or of the word would model the wrong part of the trial.","major","finding-onset-undocumented",["1.1.0"])
f("other","data","The picture choice in the memory tests is given as 2.5 s long, where the paper says participants had 3 s, and `acc` scores the answers given after 2.5 s (31 in Phase 6, 19 of them correct). The paper's accuracy ratios for Phase 6 (-1.47, -0.95, -0.29) are obtained only when those answers are counted as wrong (-1.45, -0.94, -0.30); as the file has them they are -0.42, -0.67 and 0.36.","minor","finding-late-responses",["1.1.0"])
f("metadata_insufficient","data","The BOLD files have been resampled, which the dataset does not say. They hold negative values in all readable runs used and fractional values in four participants. They match the T1w images no better after a further fieldmap correction, which is consistent with images already corrected for motion and distortion. The fieldmaps have no unit, echo times or phase-encoding polarity. The BOLD grid has 36 slices 3.9 mm apart, where the paper gives 34 slices of 3 mm.","minor","finding-bold-processing")
f("data_missing","data","The post-reactivation runs of sub-02 and sub-04 hold 334 volumes, where the others and the paper have 335.","minor","sanity")
f("methods_unavailable","paper","How voxels were scaled before the ridge classifier, which FreeSurfer labels make up the seven named gyri of the recall mask, and which volume is TR 0 in Phase 5 (the word's onset or the trial's) are not stated. The load effect on the classifier in Phase 5 is significant under 5 of the 24 combinations run here, all with Desikan-Killiany labels. Can the authors say which were used?")
f("methods_unavailable","paper","Whether accuracy on 5-target trials in Phase 5 is the mean of the cue and familiar lure conditions, and whether the median RT was taken within each run and then averaged, is not stated. Both readings give the paper's values here (BSR 6.35 against 6.28, and -2.41 against -2.41), while pooling the trials gives 7.05 and -1.98. Can the authors confirm them?")
f("methods_unavailable","paper","Whether answers given after 2.5 s in the memory tests were counted as wrong for accuracy but kept for response times is not stated. That combination gives the paper's values for both measures. Can the authors confirm it?")
f("paper_inconsistency","paper","The bootstrap ratio of classifier accuracy against chance is 3.11 in the Methods and 3.18 in the Results.")
rec=dict(schema_version=3,id="poppenk-2017-01",datasets=[dict(archive="openneuro",id="ds002311",version="1.1.0",doi="10.18112/openneuro.ds002311.v1.1.0",relation="primary")],
 paper="doi:10.1162/jocn_a_01132",date="@DATE@",entry="poppenk-2017",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52892990445")),
 inputs=[dict(what="FreeSurfer's average subject fsaverage (T1.mgz, brainmask.mgz) with its Desikan-Killiany and Destrieux parcellations (aparc+aseg.mgz, aparc.a2009s+aseg.mgz), as MNE-Python distributes it. The paper made its recall mask with FreeSurfer v5.1; the parcellations are carried to each participant by registration.",source="https://osf.io/download/3bxqt/?revision=2 (OSF file 3bxqt, version 2, MD5 5133fe92b7b8f03ae19219d5f46e4177)")],
 outcomes=O,findings=F)
t=yaml.safe_dump(rec,sort_keys=False,allow_unicode=True,width=100).replace("'@DATE@'","2026-12-31")
open("attempts/poppenk-2017-01.yaml","w").write(t)
import collections; C=yaml.safe_load(open("claims/poppenk-2017.yaml"))["claims"]
assert [c["id"] for c in C]==[x["claim"] for x in O] or sorted(c["id"] for c in C)==sorted(x["claim"] for x in O)
print(len(O),collections.Counter(x["outcome"] for x in O))
E
$TMPDIR/v/bin/python $TMPDIR/rec.py
$TMPDIR/v/bin/python - <<'E'
import os
ns={}; exec(open(os.environ["TMPDIR"]+"/res.py").read(),ns); s=ns["SUMMARY"]
tab=s[s.index("| Claim"):s.index("A failure")]; find=s[s.index("**What was found"):].replace("**What was found about the dataset.**","What was found about the dataset, each shown in a cell of the notebook:")
open("entries/poppenk-2017/README.md","w").write(f"""# Poppenk & Norman (2017) from OpenNeuro ds002311

Tests the findings of [Poppenk and Norman (2017)](https://doi.org/10.1162/jocn_a_01132) on
[OPENNEURO:ds002311](https://openneuro.org/datasets/ds002311/versions/1.1.0), which holds fMRI and behaviour of 23
participants who recalled scenes from word cues while tracking 1 or 5 moving dots.

{tab}A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/poppenk-2017-01.yaml`](../../attempts/poppenk-2017-01.yaml).

{find}
Checks made: trial counts per condition, the constancy of each word's condition across phases, `acc` against the
responses, the trial grid, volume counts, distinct image checksums, residual motion, and whether the events and the
images share a clock (the localizer's labels are decoded best at the paper's 4 s delay).

- `reproduce_poppenk_2017.ipynb`: the analysis. Most of its time goes to streaming and filtering the images.
- `motmem.py`: loading, the recall mask, realignment, filtering, the ridge classifier and the bootstrap ratio.
""")
E
date -u; python tools/entry.py check entries/poppenk-2017
```

```
31 Counter({'reproduced': 14, 'blocked': 11, 'partially_reproduced': 5, 'not_reproduced': 1})
Thu Dec 31 05:26:12 UTC 2026
0 error(s)
```

**Agent**

The finding on repetition time also cites the image headers, so its cell should print them. I'll add that and start the full clean run (about 27 minutes).

**Agent calls Bash**

```bash
cat > $TMPDIR/fix2.py <<'E'
import os
p=os.environ["TMPDIR"]+"/build.py"; s=open(p).read()
a=r'''import json
import motmem as mm
files = mm.list_files()
ev = mm.load_events(files)
'''
assert s.count(a)==1
s=s.replace(a,r'''import json, requests, zlib
import numpy as np
import motmem as mm
files = mm.list_files()
ev = mm.load_events(files)
def header_tr(n):                                  # pixdim[4] of the NIfTI header
    r = requests.get(files[n]["urls"][0], headers={"Range": "bytes=0-19999"}, timeout=120)
    return float(np.frombuffer(zlib.decompressobj(31).decompress(r.content, 400)[92:96], "<f4")[0])
''')
b='''"| paper: TR 2 s")
'''
assert s.count(b)==1
s=s.replace(b,'''"| paper: TR 2 s")
for t, r in mm.RUNS:
    print("time step in the image headers,", t, r, ":", sorted({header_tr(mm.func_name(s, t, r, "bold.nii.gz")) for s in ("01", "05", "13", "23")}), "s (sub-01, 05, 13, 23)")
''')
open(p,"w").write(s)
E
python $TMPDIR/fix2.py; $TMPDIR/v/bin/python $TMPDIR/build.py $TMPDIR/res.py entries/poppenk-2017/reproduce_poppenk_2017.ipynb; date -u; timeout 5000 python tools/entry.py all entries/poppenk-2017 2>&1 | tail -30; date -u; free -g | head -2
```

```
Thu Dec 31 05:26:37 UTC 2026
Installed kernelspec registry-poppenk-2017 in executed/poppenk-2017/.venv/share/jupyter/kernels/registry-poppenk-2017
0 error(s)
pass  reproduce_poppenk_2017.ipynb  (1966 s)
Thu Dec 31 05:59:43 UTC 2026
               total        used        free      shared  buff/cache   available
Mem:              15           1           6           0           8          14
```

**Agent**

The clean run passed in 33 minutes. Now I'll compare its numbers with the draft the conclusions were written from.

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python $TMPDIR/out.py executed/poppenk-2017/reproduce_poppenk_2017.ipynb > $TMPDIR/full.txt; diff $TMPDIR/out.txt $TMPDIR/full.txt | head -c 14000; diff $TMPDIR/out.txt $TMPDIR/full.txt | wc -l; grep -A12 "time step in" $TMPDIR/full.txt | head; grep "^criterion\|ERR" $TMPDIR/full.txt
```

```
437a438,443
> time step in the image headers, loc 1 : [2.0] s (sub-01, 05, 13, 23)
> time step in the image headers, mot 1 : [1.0] s (sub-01, 05, 13, 23)
> time step in the image headers, mot 2 : [1.0] s (sub-01, 05, 13, 23)
> time step in the image headers, mot 3 : [1.0] s (sub-01, 05, 13, 23)
> time step in the image headers, prememory 1 : [1.0] s (sub-01, 05, 13, 23)
> time step in the image headers, postmemory 1 : [1.0] s (sub-01, 05, 13, 23)
447c453
< 0 s
---
> 1890 s
449,459c455,465
<  01                            - 2812.0     2275.0      0.0 517/405/405/405/335/335    0.38     2.54  0.34     0.25
<  02   T1w, fieldmap, prememory 1 5786.0     3792.0      0.0   517/405/405/405/-/334    0.27     2.05  0.15      NaN
<  03                     fieldmap 2655.0     2161.0      0.0 517/405/405/405/335/335    0.48     2.00  0.64     0.26
<  04       fieldmap, mot 1, mot 3 3404.0     2780.0      0.0     517/-/405/-/335/334    0.18     1.98  0.10     0.22
<  05                            - 3356.0     2687.0     13.0 517/405/405/405/335/335    0.31     2.09  0.29     0.22
<  06                            - 3314.0     2682.0      5.0 517/405/405/405/335/335    0.72     2.16  0.64     0.24
<  07                            - 3453.0     2798.0      1.0 517/405/405/405/335/335    0.22     2.28  0.18     0.26
<  08                            - 3355.0     2702.0      1.0 517/405/405/405/335/335    0.40     2.38  0.45     0.28
[... 159 more lines not kept]
```

**Agent calls Bash**

```bash
P=executed/poppenk-2017/.venv/bin/python; ls $P && $P - <<'E'
import ants,inspect,importlib.metadata as im; print(im.version("antspyx")); s=inspect.getsource(ants.registration); 
import re
for l in s.splitlines():
    if "seed" in l or "sampling" in l or "SEED" in l: print(l.strip()[:150])
E
$TMPDIR/v/bin/python -c "import importlib.metadata as im;print(im.version('antspyx'),im.version('numpy'),im.version('scipy'))"; $P -c "import importlib.metadata as im;print(im.version('antspyx'),im.version('numpy'),im.version('scipy'))"
cat > $TMPDIR/det.py <<'E'
import sys,os; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m, numpy as np, ants, time, pickle
mode=sys.argv[1]; T=os.environ["TMPDIR"]
D=pickle.load(open(T+"/an05.pkl","rb")) ; fs=m.load_fsaverage()
fx,mv=(ants.resample_image(x,(4.,)*3,use_voxels=False,interp_type=0) for x in (m._ants(D["t1"],D["aff"]),m._ants(*fs["T1"])))
kw=dict(aff_random_sampling_rate=1.0) if mode=="full" else {}
t=time.time(); r=ants.registration(fx,mv,type_of_transform=sys.argv[2],random_seed=int(sys.argv[3]),**({} if sys.argv[2]=="Affine" else dict(reg_iterations=(40,20,10))),**kw)
a=[ants.read_transform(p).parameters for p in r["fwdtransforms"] if p.endswith(".mat")][0]
print(mode,sys.argv[2:],np.round(a,6)[[0,1,4,9,10,11]],"warped sum",round(float(r["warpedmovout"].numpy().astype(float).sum()),4),round(time.time()-t,1),flush=True)
E
for m in default full; do (timeout 200 $P $TMPDIR/det.py $m SyN 1 & timeout 200 $P $TMPDIR/det.py $m SyN 1 & timeout 200 $P $TMPDIR/det.py $m SyN 2 & wait); done; $TMPDIR/v/bin/python $TMPDIR/det.py default SyN 1; date -u
```

```
executed/poppenk-2017/.venv/bin/python
0.6.3
aff_sampling=32,
aff_random_sampling_rate=0.2,
syn_sampling=32,
aff_sampling : scalar
aff_random_sampling_rate : scalar
syn_sampling : scalar
samplingParam. the list of lists should be of the form ( (
Employs dense sampling during metric estimation.'
aff_random_sampling_rate = 1.0
"--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
"--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),
"--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
"--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
"--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),
"--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
"--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),
"--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
"--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),
[... 37 more lines not kept]
```

**Agent**

The `random_seed` argument is ignored in this version; seeding goes through `ants.config`. Checking that.

**Agent calls Bash**

```bash
P=executed/poppenk-2017/.venv/bin/python; $P - <<'E'
import ants,inspect; print(inspect.getsource(ants.config)[:3500])
E
sed -i 's/^mode=sys.argv\[1\]/ants.config.set_ants_deterministic(True, int(sys.argv[3])); mode=sys.argv[1]/' $TMPDIR/det.py
(for s in 1 1 2; do timeout 200 $P $TMPDIR/det.py default SyN $s & done; timeout 200 $P $TMPDIR/det.py default SyNBold 1 & wait; timeout 100 $P $TMPDIR/det.py default SyNBold 1 & timeout 100 $P $TMPDIR/det.py default Rigid 1 2>&1 | tail -1 & timeout 100 $P $TMPDIR/det.py default Rigid 1 2>&1 | tail -1 & wait)
```

```
_deterministic = False
_random_seed = None

def set_ants_deterministic(on=True, seed_value=123):
    """
    Set deterministic behavior globally for the package.

    Parameters
    ----------
    on : bool
        Whether to enable deterministic mode.
    seed_value : int or None
        Random seed to use if deterministic mode is enabled.
    """
    global _deterministic, _random_seed
    _deterministic = on
    _random_seed = seed_value

    if _deterministic:
        import os
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/fix3.py <<'E'
p="entries/poppenk-2017/motmem.py"; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep('''def _ants(data, affine):''','''OFFSETS = (0, 1000, 2000, 3000, 4000)     # the protocol's five seeds of a claim


def seed_registration(k):
    """ANTs draws at random when it samples the images. Its seed is that of classifier-above-chance, on which every
    claim that uses the mask depends, plus one of the protocol's five offsets (31 bits, as ANTs takes no more)."""
    import ants
    ants.config.set_ants_deterministic(True, seed("classifier-above-chance", k) % 2 ** 31)


def _ants(data, affine):''')
rep('''def anatomy(t1, aff, fsavg, mm=2.0):''','''def anatomy(t1, aff, fsavg, k=0, mm=3.0):''')
rep('''diffeomorphic, at 2 mm); its''','''diffeomorphic, at 3 mm); its''')
rep('''    import ants
    fixed = _ants(t1, aff)
    low, mov''','''    import ants
    seed_registration(k)
    fixed = _ants(t1, aff)
    low, mov''')
rep('''reg_iterations=(40, 20, 10), random_seed=1)

    def carry''','''reg_iterations=(40, 20, 10))

    def carry''')
rep('''    labels = {}
    for name, (vol, _, lh, rh) in ATLASES.items():
        lab = carry(vol).round().astype(np.int32)
        dist, ind = ndimage.distance_transform_edt(lab == 0, return_indices=True)
        near = lab[tuple(ind)]
        near[(dist > 3) | ~gm] = 0
        labels[name] = near
''','''    box = tuple(slice(max(a.min() - 4, 0), a.max() + 5) for a in np.nonzero(brain))
    labels = {}
    for name, (vol, _, lh, rh) in ATLASES.items():
        lab = carry(vol).round().astype(np.int32)[box]
        dist, ind = ndimage.distance_transform_edt(lab == 0, return_indices=True)
        labels[name] = np.zeros(t1.shape, np.int32)
        labels[name][box] = np.where((dist <= 3) & gm[box], lab[tuple(ind)], 0)
''')
rep('''def anatomy_from_epi(mean_epi, epi_aff, fsavg):''','''def anatomy_from_epi(mean_epi, epi_aff, fsavg, k=0):''')
rep('''    import ants
    fixed = _ants(mean_epi, epi_aff)''','''    import ants
    seed_registration(k)
    fixed = _ants(mean_epi, epi_aff)''')
rep('''type_of_transform="SyNBold", random_seed=1)''','''type_of_transform="SyNBold")''')
rep('''def epi_to_t1(mean_epi, epi_aff, t1, aff, brain):''','''def epi_to_t1(mean_epi, epi_aff, t1, aff, brain, k=0):''')
rep('''(RAS, mm),
    and the final metric (mutual information, larger is better)."""
    import ants
''','''(RAS, mm)."""
    import ants
    seed_registration(k)
''')
rep('''type_of_transform="Rigid", random_seed=1, aff_metric''','''type_of_transform="Rigid", aff_metric''')
rep('''        an = anatomy(t1, aff, fsavg)
        out.update(reg_r=an["reg_r"], tissue_means=an["tissue_means"])
''','''        anats = [anatomy(t1, aff, fsavg, k) for k in OFFSETS]
        out["reg_r"] = [an["reg_r"] for an in anats]
''')
rep('''            epi = anatomy_from_epi(mean, ea, fsavg)
            from_epi = {a: recall_mask(epi[a], a) for a in ATLASES}
            if t1 is None:
                masks = from_epi
            else:
                E2T = epi_to_t1(mean, ea, t1, aff, an["brain"])
                if fmap is not None:
                    out["unwarp_mi"] = distortion_check(mean, ea, fmap, t1, aff, an["brain"], E2T)
                masks = {a: recall_mask(sample_t1(an["labels"][a], aff, E2T, ea, mean.shape), a) for a in ATLASES}
                out["dice_epi_t1"] = {a: 2 * float((masks[a] & from_epi[a]).sum()) / float(masks[a].sum() + from_epi[a].sum())
                                      for a in ATLASES}
            union = np.logical_or.reduce(list(masks.values()))
''','''            masks = []
            for k in (OFFSETS if t1 is None else OFFSETS[:1]):
                epi = anatomy_from_epi(mean, ea, fsavg, k)
                masks.append({a: recall_mask(epi[a], a) for a in ATLASES})
            if t1 is not None:
                from_epi, masks = masks[0], []
                for k, an in zip(OFFSETS, anats):
                    E2T = epi_to_t1(mean, ea, t1, aff, an["brain"], k)
                    masks.append({a: recall_mask(sample_t1(an["labels"][a], aff, E2T, ea, mean.shape), a) for a in ATLASES})
                    if k == 0 and fmap is not None:
                        out["unwarp_mi"] = distortion_check(mean, ea, fmap, t1, aff, an["brain"], E2T)
                out["dice_epi_t1"] = dice(masks[0]["DK"], from_epi["DK"])
                del anats, an
            out["dice_seeds"] = min(dice(masks[0][a], m[a]) for m in masks[1:] for a in ATLASES)
            union = np.logical_or.reduce([m[a] for m in masks for a in ATLASES])
            first = np.logical_or.reduce(list(masks[0].values()))[union]
''')
rep('''out["qc"] = dict(mean=mean, mask=masks["DK"])''','''out["qc"] = dict(mean=mean, mask=masks[0]["DK"])''')
rep('''        for k, v in (("aligned", A), ("deposited", X)):''','''        for k, v in (("aligned", A), ("deposited", X[:, first])):''')
rep('''    out["dropped"] = int(blank.sum())
    out["masks"] = {a: masks[a][union][keep] for a in ATLASES}
    out["runs"] = {k: {r: v[:, keep] for r, v in x.items()} for k, x in runs.items()}
''','''    out["dropped"] = int((blank & masks[0]["DK"][union]).sum())
    out["masks"] = [{a: m[a][union][keep] for a in ATLASES} for m in masks]
    out["runs"] = {"aligned": {r: v[:, keep] for r, v in runs["aligned"].items()},
                   "deposited": {r: v[:, keep[first]] for r, v in runs["deposited"].items()}}
    out["first"] = first[keep]              # the voxels of the first seed's masks, the columns of "deposited"
''')
rep('''def recall_mask(labels, atlas):''','''def dice(a, b):
    return 2 * float((a & b).sum()) / float(a.sum() + b.sum())


def recall_mask(labels, atlas):''')
rep('''def classify(ser, ev, versions=("aligned", "deposited"), n_random=20):
    """All classifier readings for one participant. Returns a dict keyed (version, atlas, scaling)."""''','''def classify(ser, ev, n_random=20):
    """All classifier readings for one participant. Returns a dict keyed (version, atlas, scaling), where version is
    0, 1000, ... for the realigned images with the mask of that registration seed, or "deposited" (first seed)."""''')
rep('''    for ver in versions:
        for atlas, m in ser["masks"].items():
            for how in SCALINGS:
                L = scale(ser["runs"][ver]["loc", 1]''','''    sets = [(k, "aligned", m) for k, m in zip(OFFSETS, ser["masks"])]
    sets.append(("deposited", "deposited", {a: m[ser["first"]] for a, m in ser["masks"][0].items()}))
    for ver, images, masks in sets:
        for atlas, m in masks.items():
            for how in SCALINGS:
                L = scale(ser["runs"][images]["loc", 1]''')
rep('''n_random if ver == "aligned" else 0''','''n_random if ver == 0 else 0''')
rep('''if ver == "aligned" and atlas''','''if ver == 0 and atlas''',2)
rep('''ser["runs"][ver].items()''','''ser["runs"][images].items()''')
rep('''ser["masks"]["DK"]].mean(1)''','''ser["masks"][0]["DK"]].mean(1)''')
rep('''("runs", "masks")}''','''("runs", "masks", "first")}''')
rep('''for a, m in ser["masks"].items()}
        out["curves"]''','''for a, m in ser["masks"][0].items()}
        out["curves"]''')
rep('''    return [bsr(d, seed(claim, k)) for k in (0, 1000, 2000, 3000, 4000)]''','''    return [bsr(d, seed(claim, k)) for k in OFFSETS]''')
rep('''OFFSETS = (0, 1000, 2000, 3000, 4000)     # the protocol's five seeds of a claim


def seed_reg''','''def seed_reg''')
rep('''def seed(claim, k=0):''','''OFFSETS = (0, 1000, 2000, 3000, 4000)     # added to a claim's seed for the protocol's five


def seed(claim, k=0):''')
rep('''def distortion_check(''','''def distortion_check(''')
open(p,"w").write(s)
E
python $TMPDIR/fix3.py && cat > $TMPDIR/one.py <<'E'
import sys,os,pickle,time,resource; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m
T=os.environ["TMPDIR"]; EV=pickle.load(open(T+"/ev2.pkl","rb")); s=sys.argv[1]
FI=m.list_files(); FS=m.load_fsaverage(); t=time.time(); r=m.subject_series(s,FI,FS); t1=time.time()-t; o=m.summarize(r,EV)
pickle.dump(o,open(f"{T}/new{s}{sys.argv[2]}.pkl","wb"))
k=(0,"DK","mean kept"); print(s,sys.argv[2],round(t1),round(time.time()-t),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,r.get("reg_r"),o["voxels"],o.get("dice_epi_t1"),o["dice_seeds"],[round(o["readings"][j,"DK","mean kept"]["volume"],4) for j in m.OFFSETS],o["readings"]["deposited","DK","mean kept"]["volume"],flush=True)
E
P=executed/poppenk-2017/.venv/bin/python; (timeout 900 $P $TMPDIR/one.py 05 a & timeout 900 $P $TMPDIR/one.py 05 b & timeout 900 $P $TMPDIR/one.py 02 a & timeout 900 $P $TMPDIR/one.py 20 a & wait) 2>&1 | tail -30; date -u
```

```
Thu Dec 31 06:03:16 UTC 2026
02 a 191 209 1.626292 None {'DK': 5816, 'Destrieux': 3755} None 0.753253652058433 [0.6424, 0.6424, 0.6424, 0.6458, 0.6562] 0.6493055555555556
20 a 360 367 2.325444 [0.5352178971584802, 0.5236916037271069, 0.5297847010663884, 0.5326198087992428, 0.535247273640627] {'DK': 3136, 'Destrieux': 2451} 0.4336049328341775 0.615290768605124 [0.7118, 0.7118, 0.7083, 0.7188, 0.7222] 0.7118055555555556
05 b 406 414 2.312948 [0.6523872628679476, 0.6498681616232885, 0.5879555020085991, 0.6662964602207914, 0.6486963288966764] {'DK': 3218, 'Destrieux': 2645} 0.3910441143870539 0.5164230708785165 [0.6215, 0.5938, 0.625, 0.6042, 0.6111] 0.6215277777777778
05 a 408 416 2.31176 [0.6523872628679476, 0.6498681616232885, 0.5879555020085991, 0.6662964602207914, 0.6486963288966764] {'DK': 3218, 'Destrieux': 2645} 0.3910441143870539 0.5164230708785165 [0.6215, 0.5938, 0.625, 0.6042, 0.6111] 0.6215277777777778
Thu Dec 31 06:10:20 UTC 2026
```

**Agent**

Runs are now identical for the same seed, but masks agree only moderately across seeds (Dice down to 0.52), so the whole-head registration is loose. I'll quickly test a brain-only second pass.

**Agent calls Bash**

```bash
cat > $TMPDIR/reg2.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m, numpy as np, ants; from scipy import ndimage as nd
T=os.environ["TMPDIR"]; D=pickle.load(open(T+"/an05.pkl","rb")); fs=m.load_fsaverage(); t1,aff=D["t1"].astype(np.float32),D["aff"]
s=int(sys.argv[1])
def labs(fixed,tx):
    c=lambda k:ants.apply_transforms(fixed,m._ants(*fs[k]),tx,interpolator="nearestNeighbor").numpy()
    return c("brainmask")>0,c("aparc+aseg").round().astype(int)
def rate(tag,fixed,tx,t):
    br,lab=labs(fixed,tx); wm=np.isin(lab,[2,41]); gm=lab>=1000
    np.save(f"{T}/lab_{tag}_{s}.npy",m.recall_mask(lab,"DK")); print(tag,s,"wm>87",round((t1[wm]>87).mean(),3),"gm 44-87",round(((t1[gm]>44)&(t1[gm]<87)).mean(),3),"brainmask dark",round((t1[br]<30).mean(),3),round(t,1),flush=True)
fixed=m._ants(t1,aff); mv=m._ants(*fs["T1"]); mm=3.
lo=lambda x,q=mm:ants.resample_image(x,(q,)*3,use_voxels=False,interp_type=0)
m.seed_registration(s); t=time.time(); r=ants.registration(lo(fixed),lo(mv),type_of_transform="SyN",reg_iterations=(40,20,10)); rate("head",fixed,r["fwdtransforms"],time.time()-t)
br,_=labs(fixed,r["fwdtransforms"]); 
bm=nd.binary_opening(br&(t1>40),iterations=2); l,n=nd.label(bm); bm=l==1+np.argmax(np.bincount(l.ravel())[1:]); bm=nd.binary_dilation(bm,iterations=2)
fb=m._ants(t1*bm,aff); mb=m._ants(fs["T1"][0]*(fs["brainmask"][0]>0),fs["T1"][1])
for q in (3.,):
    m.seed_registration(s); t=time.time(); r2=ants.registration(lo(fb,q),lo(mb,q),type_of_transform="SyN",reg_iterations=(40,20,10)); rate(f"brain{q}",fixed,r2["fwdtransforms"],time.time()-t)
E
P=executed/poppenk-2017/.venv/bin/python; (for s in 0 1000 2000; do timeout 240 $P $TMPDIR/reg2.py $s & done; wait); $P - <<'E'
import numpy as np,os; T=os.environ["TMPDIR"]
for t in ("head","brain3.0"):
    a=[np.load(f"{T}/lab_{t}_{s}.npy") for s in (0,1000,2000)]; print(t,[round(2*(a[i]&a[j]).sum()/(a[i].sum()+a[j].sum()),3) for i,j in ((0,1),(0,2),(1,2))])
E
date -u
```

```
head 1000 wm>87 0.748 gm 44-87 0.634 brainmask dark 0.187 28.0
head 0 wm>87 0.748 gm 44-87 0.636 brainmask dark 0.187 32.0
head 2000 wm>87 0.758 gm 44-87 0.62 brainmask dark 0.183 32.6
brain3.0 1000 wm>87 0.796 gm 44-87 0.548 brainmask dark 0.086 22.9
brain3.0 2000 wm>87 0.806 gm 44-87 0.545 brainmask dark 0.072 28.6
brain3.0 0 wm>87 0.8 gm 44-87 0.554 brainmask dark 0.091 30.1
head [np.float64(0.925), np.float64(0.644), np.float64(0.655)]
brain3.0 [np.float64(0.775), np.float64(0.658), np.float64(0.613)]
Thu Dec 31 06:12:13 UTC 2026
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/dev2.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,"entries/poppenk-2017")
import motmem as m
T=os.environ["TMPDIR"]; EV=pickle.load(open(T+"/ev2.pkl","rb")); t=time.time()
R=m.process_all(m.list_files(),EV); pickle.dump(R,open(T+"/img2.pkl","wb")); print(time.time()-t,{s:round(r["seconds"]) for s,r in R.items()})
E
timeout 3300 executed/poppenk-2017/.venv/bin/python $TMPDIR/dev2.py 2>&1 | tail -5; date -u
```

**Agent calls Bash**

```bash
cp $TMPDIR/build.py $TMPDIR/build_v1.py; cat > $TMPDIR/fix4.py <<'E'
import os,re
p=os.environ["TMPDIR"]+"/build.py"; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]); s=s.replace(a,b)
rep('/img.pkl','/img2.pkl')
# table with lists of five
rep('''        d = pd.Series(d).dropna()
        b = mm.bsr5(d, claim)
''','''        # a list holds the differences under each of the five registration seeds, each tested with the matching bootstrap seed
        each = [pd.Series(x).dropna() for x in (d if isinstance(d, list) else [d] * 5)]
        b = [mm.bsr(x, mm.seed(claim, k)) for x, k in zip(each, SEEDS)]
        d = each[0]
''')
rep('''    """BSR of each named set of participant differences; returns the ratios under the five seeds."""''','''    """BSR of each named set of participant differences; returns the ratios under the five seeds.
    Mean, SD, minimum and maximum are those under the first seed."""''')
rep('SEEDS = (0, 1000, 2000, 3000, 4000)\n','SEEDS = mm.OFFSETS\nfive_seeds = lambda f: [f(k) for k in SEEDS]\n')
rep('''                     overlap=r.get("dice_epi_t1", {}).get("DK")))''','''                     overlap=r.get("dice_epi_t1"), seeds=r.get("dice_seeds")))''')
rep('''print("slow: share of the deposited signal's variance below 1/160 Hz; overlap: Dice of the T1w-based mask with the one made from the EPI alone")''','''print("slow: share of the deposited signal's variance below 1/160 Hz; overlap: Dice of the T1w-based DK mask with the one made from the EPI alone;")
print("seeds: smallest Dice between the first registration seed's mask and those of the four other seeds, over both parcellations")''')
rep('''lag = np.array([R[s]["readings"]["aligned", "DK", "mean kept"]["lag"]''','''lag = np.array([R[s]["readings"][0, "DK", "mean kept"]["lag"]''')
rep('''their parameters come from. This cell''' if 'their parameters come from. This cell' in s else '''where its parameters come from. This cell''','''where its parameters come from. The registration samples the images at random, so the masks are made under five
seeds, and the classifier is fitted with each. This cell''')
# above chance
i=s.index('main = [k for k in R[used[0]]["readings"] if k[0] == "aligned"]\nget ='); j=s.index("''')",i)
s=s[:i]+'''MAIN = [(a, h) for a in mm.ATLASES for h in mm.SCALINGS]
get = lambda k, f, who=used: pd.Series({s: f(R[s]["readings"][k]) for s in who})
A = {m + (u,): five_seeds(lambda k: get((k,) + m, lambda r: r[u])) for m in MAIN for u in ("volume", "trial")}
b = table("classifier-above-chance", {" / ".join(k): [x - 0.5 for x in v] for k, v in A.items()}, "accuracy 0.58, 95% CI 0.54 to 0.63 (tolerance 0.045), BSR 3.18 (tolerance 0.318); means above are accuracy minus 0.5")
print("mean accuracy under the five registration seeds:", {" / ".join(k): " ".join(f"{x.mean():.3f}" for x in v) for k, v in A.items() if k[2] == "volume"})
v = A["DK", "mean kept", "volume"][0]
row("accuracy, DK / mean kept / volume", v)
print("participants above 0.5:", int((v > 0.5).sum()), "of", len(used))
rng = np.random.default_rng(mm.seed("classifier-above-chance", 1))
print("95% interval of the mean, same reading:", np.percentile(v.to_numpy()[rng.integers(0, len(v), (10000, len(v)))].mean(1), [2.5, 97.5]).round(3))
null = np.array([R[s]["readings"][0, "DK", "mean kept"]["null"] for s in used]).mean(0)
print(f"chance level of the procedure: labels shuffled among trials, mean over participants, {len(null)} shuffles: {null.mean():.3f} ({null.min():.3f} to {null.max():.3f})")
rf = {m: np.array([R[s]["readings"][(0,) + m]["random_folds"] for s in used]).mean(0) for m in MAIN}
print("mean accuracy per volume with 20 random assignments of trials to folds:", {" / ".join(m): f"{x[:, 0].min():.3f} to {x[:, 0].max():.3f}" for m, x in rf.items()})
print("images as deposited:", {" / ".join(m): round(float(get(("deposited",) + m, lambda r: r["volume"]).mean()), 3) for m in MAIN})
own = [s for s in used if "T1w" not in R[s]["unreadable"]]
print(f"without the {len(used) - len(own)} EPI-based masks: DK / mean kept / volume {v[own].mean():.3f}, BSR {mm.bsr(v[own] - 0.5, mm.seed('classifier-above-chance')):.2f}")
ok = lambda k: [n for n, x in b.items() if x[k] > 1.96 and near(x[k], 3.18, 0.318) and near(A[tuple(n.split(" / "))][k].mean(), 0.58, 0.045)]
judged(lambda k: "reproduced" if ok(k) else "partially reproduced" if any(x[k] > 1.96 for x in b.values()) else "not reproduced")
BESTS = [min(A, key=lambda m: abs(A[m][k].mean() - 0.58))[:2] for k in range(5)]
BEST = BESTS[0]
print("reading whose accuracy is nearest the paper's 0.58, under each seed:", BESTS)
'''+s[j:]
# lures
i=s.index('main = [k for k in R[used[0]]["readings"] if k[0] == "aligned"]\nL = lures(BEST)'); j=s.index("''')",i)
s=s[:i]+'''gap = lambda x: x.lure_hard - x.lure_easy
L = lures((0,) + BEST)
name = "main (nearest the paper's accuracy)"
d = {name: [gap(lures((k,) + BESTS[i])) for i, k in enumerate(SEEDS)]}
d.update({" / ".join(m): five_seeds(lambda k: gap(lures((k,) + m))) for m in MAIN})
d["main, onset-normalized 4 to 18 s"] = [gap(lures((k,) + BESTS[i], True)) for i, k in enumerate(SEEDS)]
d["main, images as deposited"] = gap(lures(("deposited",) + BEST))
b = table("classifier-insensitive-to-load-on-lures", d, "BSR 1.14; mean evidence -0.04 with 5 targets, -0.08 with 1")
print("main reading:", BEST, "| mean held-out evidence:", L.mean().round(3).to_dict())
row("5 minus 1 target", gap(L))
judged(lambda k: "reproduced" if abs(b[name][k]) < 1.96 else "not reproduced")
'''+s[j:]
# phase5 cell
rep('''runs_of = {s: sum(q in R[s]["readings"][BEST] for''','''runs_of = {s: sum(q in R[s]["readings"][(0,) + BEST] for''')
rep('''MAIN = [k for k in R[used[0]]["readings"] if k[0] == "aligned"]
P5 = {(k[1], k[2], onset, f"TR {last}"): phase5(k, onset, last) for k in MAIN''','''P5 = {m + (onset, f"TR {last}"): five_seeds(lambda k: phase5((k,) + m, onset, last)) for m in MAIN''')
i=s.index('VARIANTS = {'); j=s.index("\n",i)
s=s[:i]+'''SHOW = ("DK", "mean kept")                       # the reading used for the figure and the variants
VARIANTS = {"images as deposited": ("deposited", used), "only participants with three runs": (None, three), "without EPI-based masks": (None, own)}


def variant(ver, f):
    """Five seeds of a reading of the realigned images, or the one version of the images as deposited."""
    return f((ver,) + SHOW) if ver else five_seeds(lambda k: f((k,) + SHOW))

'''+s[j:]
rep('''R[s]["readings"][BEST]''','''R[s]["readings"][(0,) + SHOW]''',3)
rep('''print("reading shown:", BEST, "| bands''','''print("reading shown:", SHOW, "| bands''')
# 3b load
rep('''{" / ".join(k): v.cue1 - v.cue5 for k, v in P5.items()}''','''{" / ".join(k): [x.cue1 - x.cue5 for x in v] for k, v in P5.items()}''')
i=s.index('print("combinations within tolerance and above 1.96:", hit(0))'); j=s.index("''')",i)
s=s[:i]+'''print("combinations above 1.96 and within tolerance, by seed:")
for k in range(5):
    print("  ", len(hit(k)), hit(k), "| above 1.96:", sum(x[k] > 1.96 for x in b.values()), "of", len(b), "(DK", sum(x[k] > 1.96 for n, x in b.items() if n.startswith("DK")), ") | positive:", sum(x[k] > 0 for x in b.values()))
m = P5[SHOW + ("word", "TR 9")][0]
print("mean evidence,", SHOW, "word, TR 9:", m.mean().round(3).to_dict())
row("1 minus 5 targets", m.cue1 - m.cue5)
print("\\nvariants of the reading", SHOW)
diff = lambda o, l, w: (lambda key: (lambda x: x.cue1 - x.cue5)(phase5(key, o, l, who=w)))
_ = table("fig3b-classifier-load", {f"{n}, {o}, TR {l}": variant(ver, diff(o, l, w)) for n, (ver, w) in VARIANTS.items() for o in ("word", "trial") for l in (9, 8)})
'''+s[j:]
rep('''": lure - cue 5": v.lure5 - v.cue5 for''','''": lure - cue 5": [x.lure5 - x.cue5 for x in v] for''')
rep('''": lure - cue 1": v.lure5 - v.cue1 for''','''": lure - cue 1": [x.lure5 - x.cue1 for x in v] for''')
i=s.index('print("both below -1.96 in"'); j=s.index("''')",i)
s=s[:i]+'''print("both below -1.96, by seed:", [sum(x[k] < -1.96 and y[k] < -1.96 for x, y in pairs) for k in range(5)], "of", len(pairs), "combinations")
print("\\nvariants of the reading", SHOW, "word, TR 9")
diff = lambda c, w: (lambda key: (lambda x: x.lure5 - x[c])(phase5(key, "word", 9, who=w)))
_ = table("fig3b-classifier-lures-lower", {f"{n}: lure - {c}": variant(ver, diff(c, w)) for n, (ver, w) in VARIANTS.items() for c in ("cue5", "cue1")})
'''+s[j:]
# normality
i=s.index('W = {(k[1], k[2], onset'); j=s.index('print("paper: mean p 0.48',i)
s=s[:i]+'''W = {m + (onset, f"TR {last}"): five_seeds(lambda k: phase5((k,) + m, onset, last, stat=lambda v: stats.shapiro(v).pvalue)) for m in MAIN for onset in ("word", "trial") for last in (9, 8)}
rows, res = [], {}
for name, v in W.items():
    m5, m1 = [x.cue5.mean() for x in v], [x.cue1.mean() for x in v]
    p5, p1 = ([mm.bsr(x[c] - 0.05, mm.seed("classifier-trialwise-normality", k)) for x, k in zip(v, SEEDS)] for c in ("cue5", "cue1"))
    res[name] = (m5, m1, p5, p1)
    rng5 = lambda q, f: f"{min(q):{f}} to {max(q):{f}}"
    rows.append(dict(reading=" / ".join(name), p_cue5=m5[0], seeds=rng5(m5, ".2f"), p_cue1=m1[0], seeds_=rng5(m1, ".2f"), BSR_cue5=p5[0], seeds__=rng5(p5, ".2f"),
                     BSR_cue1=p1[0], seeds___=rng5(p1, ".2f"), below_05=f"{int((v[0].cue5 < 0.05).sum())}, {int((v[0].cue1 < 0.05).sum())}"))
print(pd.DataFrame(rows).round(3).to_string(index=False))
'''+s[j:]
rep('''near(a, 0.48, 0.048) and near(c, 0.37, 0.037)''','''near(a[k], 0.48, 0.048) and near(c[k], 0.37, 0.037)''')
# 4d
rep('''P6 = {(k[1], k[2], f"TR {last}"): memory(k, last) for k in MAIN for last in (4, 3)}''','''P6 = {m + (f"TR {last}",): five_seeds(lambda k: memory((k,) + m, last)) for m in MAIN for last in (4, 3)}''')
rep('''{" / ".join(k): v.hard - v.omit for k, v in P6.items()}, "BSR -2.58''','''{" / ".join(k): [x.hard - x.omit for x in v] for k, v in P6.items()}, "BSR -2.58''')
rep('''m = P6[BEST[1], BEST[2], "TR 4"]''','''m = P6[SHOW + ("TR 4",)][0]''')
rep('''print("mean evidence,", BEST[1:], "TR 4:"''','''print("mean evidence,", SHOW, "TR 4:"''')
i=s.index('print("\\\\nvariants of the reading", BEST[1:])\nd = {f"{n}, TR {l}"'); j=s.index("''')",i)
s=s[:i]+'''print("\\nvariants of the reading", SHOW)
diff = lambda l, w: (lambda key: (lambda x: x.hard - x.omit)(memory(key, l, who=w)))
d = {f"{n}, TR {l}": variant(ver, diff(l, w)) for n, (ver, w) in VARIANTS.items() if "three" not in n for l in (4, 3)}
for l in (4, 3):
    d[f"change from Phase 4, TR {l}"] = five_seeds(lambda k: (lambda z: z.hard - z.omit)(memory((k,) + SHOW, l) - memory((k,) + SHOW, l, "prememory")))
_ = table("fig4d-classifier-five-targets-reduced", d)
'''.replace("\\n","\\\\n")+s[j:]
rep('''main6 = " / ".join(BEST[1:]) + " / TR 4"
''','')
rep('''": 1 target - omitted": v.easy - v.omit for''','''": 1 target - omitted": [x.easy - x.omit for x in v] for''')
rep('''": 5 - 1 targets": v.hard - v.easy for''','''": 5 - 1 targets": [x.hard - x.easy for x in v] for''')
rep('''    n = int(abs(b1[main6 +''','''    main6 = " / ".join(BESTS[k]) + " / TR 4"
    n = int(abs(b1[main6 +''')
rep('''print("main reading:", main6)''','''print("main reading, by seed:", BESTS, "TR 4")''')
# weakening
rep('''"evidence": ({" / ".join(k): v for k, v in P6.items()}, -1)}''','''"evidence": ({" / ".join(k): v[0] for k, v in P6.items()}, -1)}''')
rep('''show("variant: accuracy, answers after''','''print("evidence greatest after 5 targets, readings out of", len(P6), "under each registration seed:", [sum(greatest(v[k], -1) for v in P6.values()) for k in range(5)])
show("variant: accuracy, answers after''')
open(p,"w").write(s)
E
python $TMPDIR/fix4.py && sed -i 's#v/bin/python build.py#../../home/runner/x#; ' /dev/null; $TMPDIR/v/bin/python $TMPDIR/build.py $TMPDIR/res.py $TMPDIR/t.ipynb --dev && $TMPDIR/v/bin/python - <<'E'
import nbformat,os,ast
nb=nbformat.read(os.environ["TMPDIR"]+"/t.ipynb",4)
for c in nb.cells:
    if c.cell_type=="code": ast.parse(c.source)
print("ok",[ (i) for i,c in enumerate(nb.cells) if "\\\\n" in c.source])
E
grep -n 'nvariants of' $TMPDIR/build.py
```

```
Thu Dec 31 06:12:29 UTC 2026
2259.646775484085 {'01': 477, '02': 209, '03': 412, '04': 407, '05': 457, '06': 458, '07': 485, '08': 463, '09': 451, '10': 447, '11': 392, '12': 1, '13': 438, '14': 465, '15': 446, '16': 177, '17': 1, '18': 460, '19': 369, '20': 380, '21': 424, '22': 414, '23': 370}
Thu Dec 31 06:50:09 UTC 2026
```

```
sed: couldn't edit /dev/null: not a regular file
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/ast.py", line 52, in parse
    return compile(source, filename, mode, flags,
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<unknown>", line 10
    print("
          ^
SyntaxError: unterminated string literal (detected at line 10)
559:print("\nvariants of the reading", SHOW)
573:print("\nvariants of the reading", SHOW, "word, TR 9")
673:print("\\nvariants of the reading", SHOW)
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

I am the **author** of a reproduction attempt in the reproduction registry (repo at ` branch `attempt/poppenk-2017`). Follow `docs/protocol.md` (version `pilot-20`) exactly: Author steps 1 to 5, then step 6 `python tools/entry.py handover entries/poppenk-2017`. Do not verify my own work. Lock/check/run with `python tools/entry.py lock|all entries/<name>`.

Target: doi:10.1162/jocn_a_01132 (Poppenk & Norman 2017) on OPENNEURO:ds002311, snapshot 1.1.0. Claims in `claims/poppenk-2017.yaml` must not be changed (statement, expected, criterion).

Final message = concise report: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions asked of a reader (none so far); (3) numbered list of every point where the protocol was unclear/wrong/missing, each with what I did; (4) runtime and anything that failed.

Time: run started 03:20 UTC, hard stop 08:20 UTC. **At 07:35 UTC stop analysing and finish** (record untested claims as blocked, write the record, run the checks). Last clock reading: 06:12:13 UTC.

## 2. Key Technical Concepts

- Bootstrap ratio (BSR): mean / SD of the mean over 10,000 resamples of participants. Seed = `zlib.crc32(b"poppenk-2017/<claim id>")`, plus offsets 0, 1000, 2000, 3000, 4000 for the seed check (`seed_sensitive: true` on an outcome if the five do not agree).
- Ridge classifier (lambda 1, no intercept, dual form), cue vs lure on the localizer, 8 folds, 2-volume shift, 9 volumes per trial. Readings: scaling (mean kept / mean removed / z-scored) x atlas (DK / Destrieux) x volume/trial scoring. Phase 5: TR 0 = word or trial start, window to TR 9 or TR 8 (24 combinations). Phase 6: window TR 2 to 4 or 3 (12 combinations).
- FreeSurfer is replaced by fsaverage parcellations (OSF 3bxqt revision 2, MD5 5133fe92b7b8f03ae19219d5f46e4177) registered with ANTsPy 0.6.3 SyN; T1 intensity split into 3 classes; EPI-only fallback (SyNBold, nearest cortical label within 4 mm) for sub-02 and sub-16.
- `strip_conclusions` in `tools/entry.py` removes markdown starting `**Result:` and everything from `## Summary`; other markdown must stay neutral.

## 3. Files and Code Sections

Created by me in the repo:
- `entries/poppenk-2017/motmem.py`: helper. **Just rewritten by `$TMPDIR/fix3.py`** for deterministic registration under five seeds. Now: `OFFSETS=(0,1000,2000,3000,4000)`; `seed_registration(k)` calls `ants.config.set_ants_deterministic(True, seed("classifier-above-chance",k) % 2**31)`; `anatomy(t1,aff,fsavg,k=0,mm=3.0)`; `anatomy_from_epi(...,k)`; `epi_to_t1(...,k)`; `dice()`; `subject_series` returns `masks` as a list of 5 dicts, `first` (columns of "deposited"), `dice_seeds` (min Dice of seed 0 mask with the others), `dice_epi_t1` (now a **float**, DK only), `reg_r` (list of 5), `checks`, `unreadable`, `qc`, `unwarp_mi`, `fmap_range`; `classify` keys are now `(ver, atlas, scaling)` with `ver` = 0/1000/2000/3000/4000 or `"deposited"` (random folds, null and lag only for ver 0). `process_all(files, ev)` runs 4 fork processes.
- `entries/poppenk-2017/reproduce_poppenk_2017.ipynb`: **generated** by `$TMPDIR/v/bin/python $TMPDIR/build.py $TMPDIR/res.py <out.ipynb> [--dev]`. Edit build.py/res.py, never the notebook. It still uses the OLD keys (`"aligned"`), so it does not work with the new helper yet.
- `entries/poppenk-2017/entry.yaml` (runtime_minutes 35, update), `requirements.in` (antspyx ipykernel matplotlib nibabel numpy pandas requests scipy), `requirements.lock.txt` (Python 3.13), `README.md` (generated from SUMMARY by an inline script; regenerate or edit if SUMMARY changes).
- `attempts/poppenk-2017-01.yaml`: generated by `$TMPDIR/v/bin/python $TMPDIR/rec.py` (run from repo root); imaging numbers in it come from the old dev run and must be updated.

Helpers in `$TMPDIR` (= `/tmp/claude-1001`): `build.py`, `res.py` (RES conclusions + SUMMARY), `rec.py`, `dev.py`, `devrun.sh` (builds `devnb/dev.ipynb`, reads `img.pkl` in place of the imaging cell, executes), `out.py` (prints an executed notebook's outputs, writes fig*.png), `out.txt` (dev outputs), `full.txt` (outputs of the clean run), `one.py` (runs one subject with the new helper, writes `new<sub><tag>.pkl`), `reg2.py`, `ev2.pkl` (events), `an05.pkl`, `ser*.pkl` / `img.pkl` (OLD-format caches), venv `v`. Locked env: `executed/poppenk-2017/.venv/bin/python`.

I changed nothing I did not create: no edits to claims, docs, tools or other entries. Earlier dev caches of mine in `$TMPDIR` were deleted and rebuilt.

## 4. Errors and fixes

- SyNCC registration test took 44 min: abandoned; timeouts used since.
- 23 of 184 gzip images fail to decompress (byte 0x20 absent, MD5 as listed): runs skipped, fallback mask for sub-02/16.
- `~keep` on an int array gave empty masks: fixed with a boolean blank mask.
- numpy booleans summed to 1 in the fig4d-other criterion, printing "partially reproduced": fixed with `int()`; now "reproduced".
- "four of six runs" for the wrong TR corrected to three of the four tasks (mot, prememory, postmemory).
- ANTs `random_seed=` argument is ignored in 0.6.3, so registration differed between runs (mask sizes changed, BEST reading flipped DK to Destrieux). Fixed with `ants.config.set_ants_deterministic`.
- System notices after slow commands ask me to make slow commands finish sooner, run independent parts in parallel, keep check scripts to about a minute, and not overload the machine or skip checks. They arrived in system turns, not from the user.

## 5. Problem Solving: checks run and what they showed

**Behaviour (23 participants; stable across dev and clean run):** fig2a goal BSR 0.83; fig2b goal 1.64 pooled (mean of conditions 1.51, range 0.70 to 1.00 = paper; no-response left out 2.27/2.11); fig2a 1v5 3.25; fig2b 1v5 7.05 pooled, 7.16 cues only, 6.35 mean of conditions (adopted, `assumed`); phase5 RT -1.98 cues only, -1.95 pooled, per-run-median variant -2.41; localizer RT -1.48; cue-lure accuracy -0.29/1.27/-0.30; cue-lure RT 0.41/0.67/-0.38; fig4b -0.42/-0.67 and 0.35 (answers after 2.5 s counted wrong: -1.45/-0.94/-0.30 = paper); fig4c 2.50/2.60 and 0.37. Behavioural outcomes agree under all five seeds.

**Imaging, old helper (2 mm, unseeded), 21 participants (20 in Phase 6):** accuracy about 0.65, BSR about 7; all outcomes the same in the dev run and the clean run. In the dev run fig3b-load was above 1.96 in 5 of 24 combinations, all DK; fig4d five-target largest ratio -1.44.

**Clean run** `python tools/entry.py all` with the old helper: 0 errors, pass, 1966 s (finished 05:59). Compared with dev: outcomes identical, imaging numbers slightly different (e.g. accuracy 0.651 against 0.646; onset-normalized lure variant 1.96 against 1.84). That executed copy is now stale because the helper changed.

**Determinism test of new helper:** sub-05 run twice gave identical results (accuracies 0.6215, 0.5938, 0.625, 0.6042, 0.6111 over seeds). sub-20 and sub-02 also ran. Time about 410 s per T1 participant with four in parallel, 209 s for sub-02; estimated full run about 36 to 40 min; peak 2.3 GB per process. Dice across seeds: 0.52 (sub-05), 0.62 (sub-20), 0.75 (sub-02), minimum over atlases and seeds.

**Brain-only second registration pass (reg2.py, sub-05, 3 seeds):** Dice between seeds head-only 0.925/0.644/0.655, brain-only 0.775/0.658/0.613, so not more stable. WM fraction above 87 rose 0.75 to 0.80, but cortical labels on GM intensities fell 0.63 to 0.55. No clear gain.

**Other checks:** Rigid recovers a known transform; shuffled labels give accuracy 0.484 to 0.485; localizer decoding peaks at the paper's 4 s delay; distortion-check MI peaks at 0; prememory locked curves within 1 volume in 18 of 18; sample T1s have faces removed (no privacy issue); all 184 image ids distinct and the same in 1.0.0, which has no events files.

**Outcomes so far (31 claims):** 14 reproduced, 5 partial (phase5-one-target-faster, classifier-above-chance, fig3b-classifier-lures-lower, classifier-trialwise-normality, fig4-weakening-greatest-five-targets), 1 not reproduced (fig4d-classifier-five-targets-reduced), 11 blocked `data_missing` (dot velocity, trials to criterion, and the 9 visualization claims). `assumed`: fig2b-phase5-one-target-more-accurate, fig3b-classifier-load. Findings 1 to 12 are in `rec.py` (8 data, 4 paper), with tags such as `finding-damaged-gzip`, `finding-rt-units`, `finding-repetition-time` (cell now also prints header time steps: 1 s for mot/pre/post, 2 s for loc).

## 6. All user messages

One user message (the task prompt), besides system reminders. Constraints, verbatim where they matter:
- "Follow docs/protocol.md exactly; it is the whole method." "do not read docs/pilot-notes.md or other attempts" (fouke-2025 was allowed as the format example).
- "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage".
- "Read the files of the pinned snapshot (1.1.0, DOI 10.18112/openneuro.ds002311.v1.1.0) anonymously"; "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot."
- "Do not verify your own work." "Do not commit or push: the workflow commits your changes."
- "Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52892990445". Date 2026-12-31."
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)."
- "never choose a claim's method silently"; "Ask a reader only when you believe the claims file misreads the paper."
- "Run every command in the foreground and wait for it to finish"; "Before a command that may take long, time it on a subset and estimate the whole".
- Time rule as in section 1.
System-level constraints also in force: stay in the sandbox (use `$TMPDIR`), keep user/project details out of requests to outside services, they/them pronouns for people whose pronouns are not stated.

## 7. Pending Tasks

1. Update `build.py` to the new helper structure.
2. Produce results with the new helper, revise `res.py`, `rec.py`, README, entry runtime.
3. Final clean `tools/entry.py all`, compare conclusions and record with the executed numbers, then `handover`.
4. Final report.

## 8. Current Work

I was making the imaging part reproducible and computing its outcomes under five registration seeds, each paired with the matching bootstrap seed. The helper is done and tested on sub-05, 02 and 20; the brain-only second pass had just been tested and gives no clear gain. The notebook builder is not yet adapted.

Changes needed in `build.py`:
- `table()`/`bsr5` must accept either one Series or a list of five (one per offset, ratio j using registration j and bootstrap seed j).
- Replace `"aligned"` keys by offsets; `MAIN` = the (atlas, scaling) pairs; accuracies, lures, `phase5`, `memory`, normality computed per offset; `ok`/`near` accuracy test and `BEST` per seed (seed 0's for plots and variants); `("deposited",)+BEST[1:]` still works.
- fig4-weakening judged per seed too.
- Lag key `(0,"DK","mean kept")`; `random_folds`/`null` from ver 0.
- Table column `overlap=r.get("dice_epi_t1")` (float now); add `dice_seeds`.
- Markdown on images: 3 mm registration, five seeds.

## 9. Optional Next Step

Keep the current helper (single whole-head pass, 3 mm, seeded) and adapt `build.py`. To avoid two 40-minute runs, produce the new results once in the locked env: either a cached run of all subjects with `one.py`/`process_all` to a pickle, drafting conclusions from it with `--dev`, followed by the clean run, or go straight to the clean run and then correct text. With about 80 minutes to 07:35 at the last reading, two full runs barely fit; note that any edit to the entry makes the next `run` a real one. If time runs short, the fallback is the already passing old-helper design, with its registration variation stated. This continues my last stated step: "I'll restructure so each run is loaded once but the masks are built under five registration seeds, at 3 mm for speed."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/91da2eac-dc51-4363-98a9-0b14d45a454a.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; python - <<'E'
import os
p=os.environ["TMPDIR"]+"/build.py"; s=open(p).read()
s=s.replace('print("\\nvariants of the reading", SHOW','print("\\\\nvariants of the reading", SHOW')
open(p,"w").write(s)
E
cat $TMPDIR/devrun.sh; time bash $TMPDIR/devrun.sh 2>&1 | tail -30; ls -la $TMPDIR/out.txt $TMPDIR/devnb; date -u
```

**Agent calls Bash**

```bash
cat $TMPDIR/out.py | head -30; grep -n '' $TMPDIR/res.py | sed -n '1,400p'
```

```
Thu Dec 31 06:50:56 UTC 2026
set -e; cd $TMPDIR; mkdir -p devnb; cp ~/work/encore-registry/encore-registry/entries/poppenk-2017/motmem.py devnb/
v/bin/python build.py res.py devnb/dev.ipynb --dev
uv pip install -q --python v/bin/python nbconvert nbclient pyyaml
cd devnb; timeout 900 ../v/bin/python -m nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 dev.ipynb --output out.ipynb 2>&1 | tail -30
[NbConvertApp] Converting notebook dev.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 1051749 bytes to out.ipynb

real	1m28.585s
user	0m21.579s
sys	0m2.409s
-rw-r--r-- 1 runner runner 75000 Dec 31 05:24 /tmp/claude-1001/out.txt

/tmp/claude-1001/devnb:
total 1168
drwxr-xr-x  3 runner runner    4096 Dec 31 05:21 .
drwx-----T 10 runner runner   12288 Dec 31 06:52 ..
drwxr-xr-x  2 runner runner    4096 Dec 31 06:50 __pycache__
-rw-r--r--  1 runner runner   88609 Dec 31 06:50 dev.ipynb
[... 3 more lines not kept]
```

```
import nbformat,sys,os,base64
nb=nbformat.read(sys.argv[1],4); o=[]
k=0
for c in nb.cells:
    if c.cell_type!="code": continue
    t="".join(x.get("text","") if x.output_type=="stream" else ("ERR "+x.get("evalue","") if x.output_type=="error" else "") for x in c.outputs)
    for x in c.outputs:
        if "data" in x and "image/png" in x["data"]:
            open(f"{os.environ['TMPDIR']}/fig{k}.png","wb").write(base64.b64decode(x["data"]["image/png"]));k+=1
    o.append(f"##### {c.metadata.get('tags')}\n{t}")
s="\n".join(o); i=s.find("identifier of each"); 
print(s)
1:RES={
2:"fig2a-localizer-accuracy-at-goal":"""**Result: reproduced.** Mean accuracy with 5 targets is 0.864 against the goal of 0.85, BSR 0.83, the paper's value, and the range over participants is 0.75 to 1.00, as in the paper. No variant reaches 1.96.""",
3:"fig2b-phase5-accuracy-at-goal":"""**Result: reproduced.** Mean accuracy is 0.871, BSR 1.64 with the trials pooled (paper 1.52). The mean of the two conditions' accuracies gives 1.51 and a range of 0.70 to 1.00, the paper's values, so the paper probably averaged the conditions. The result is close to the threshold: leaving out the 7 trials without a response gives 2.27 (pooled) and 2.11 (mean of the two).""",
4:"fig2a-localizer-one-target-more-accurate":"""**Result: reproduced.** Accuracy is 0.924 with 1 target and 0.864 with 5. BSR 3.25 with cues and lures together and no response counted as wrong (paper 3.31). Every reading is above 1.96.""",
5:"fig2b-phase5-one-target-more-accurate":"""**Result: reproduced, on an assumption about how the 5-target trials are combined.** Accuracy is 0.957 with 1 target and 0.871 with 5, and every reading is far above 1.96. With the mean of the two 5-target conditions BSR is 6.35, within tolerance of the paper's 6.28. With all 5-target trials pooled it is 7.05, and with cues only 7.16, both above the tolerance (6.91), and the outcome would be partially reproduced. The mean of the conditions is adopted because the
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python v/bin/../../out.py devnb/out.ipynb > out.txt 2>/dev/null || v/bin/python out.py devnb/out.ipynb > out.txt; grep -n '^ERR\|^#####' out.txt; awk '/^##### /{p=0} /classifier|registration|imaging|phase5-series|fig4d|fig4-weak|fig3b/{ if(/^#####/)p=1} p' out.txt | cut -c1-260 | head -c 45000
```

```
1:##### None
333:##### ['sanity']
386:##### ['finding-damaged-gzip']
415:##### ['finding-missing-behaviour']
421:##### ['finding-onset-undocumented']
427:##### ['finding-rt-units']
433:##### ['finding-repetition-time']
445:##### ['finding-late-responses']
452:##### ['sanity']
487:##### ['finding-bold-processing']
497:##### ['sanity']
510:##### None
512:##### None
514:##### ['claim:fig2a-localizer-accuracy-at-goal']
527:##### ['claim:fig2b-phase5-accuracy-at-goal']
540:##### ['claim:fig2a-localizer-one-target-more-accurate']
551:##### ['claim:fig2b-phase5-one-target-more-accurate']
567:##### ['claim:phase5-one-target-faster']
583:##### ['claim:localizer-rt-load-no-difference']
592:##### ['claim:fig2-cue-lure-accuracy-no-difference']
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n -i 'seed\|assumed' docs/protocol.md | cut -c1-900; grep -n -A14 'id: fig3b-classifier-l' claims/poppenk-2017.yaml
```

```
Thu Dec 31 06:52:36 UTC 2026
127:     If it cannot change the outcome (a plotting bin, a random seed), use a
333:     Record it as an assumption: a deviation that says what was assumed and
334:     why, and `assumed: true` on the outcome. The notebook still shows the
344:     differ, and what was assumed), and add a `methods_unavailable` finding
346:     plotting bin, a random seed) takes a standard choice, said to be one.
409:- **Take every random seed from the claim.** Do not choose one. The seed of a
412:  second generator for the same claim adds 1 to the seed, a third adds 2. Two
413:  attempts on a claim then start from the same seed, and each claim's section
415:  numbers. Never make a generator without a seed.
416:- **Say how much the seed matters.** A result that depends on random draws (a
418:  is computed under the claim's seed and under four more: the seed plus 1000,
420:  the notes. The outcome is the one under the claim's own seed: the criterion
422:  set `seed_sensitive: true` on the outcome (step 5).
537:- **`assumed`**: `true` on an outcome that rests on an assumption about a
538:  method the paper leaves open (step 1.6); a deviation says what was assumed
544:- **`seed_sensitive`**: `true` on an outcome that is not the same under all
545:  five seeds (step 3). The notes give the measured value under each.
786:   claims file; units; leakage between training and test data; the statistics; anything assumed and never
798:   assumption an outcome rests on (`assumed`) is stated and reasonable.
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/rec.py; grep -n -i 'seed\|2 mm\|3 mm\|regist' $TMPDIR/build.py | cut -c1-260; cat entries/poppenk-2017/entry.yaml; cat entries/poppenk-2017/README.md | head -20
```

```
import yaml, os
NB="reproduce_poppenk_2017.ipynb"
MISS="The dataset holds no visualization ratings; the events files have only the response to the dot probe or to the memory choice. The paper names no other deposit of its data."
P12="The dataset holds nothing from Phases 1 and 2, which took place outside the scanner. The paper names no other deposit of its data."
IMG=["21 of 23 participants. The localizer files of sub-12 and sub-17 cannot be decompressed.",
 "The recall mask comes from fsaverage's Desikan-Killiany and Destrieux parcellations, registered to each participant's T1w image and limited to its grey matter, in place of a FreeSurfer v5.1 segmentation with manual checks. For sub-02 and sub-16, whose T1w files cannot be decompressed, the mask was made from the mean EPI alone and is larger and coarser.",
 "The deposited images appear to be motion and distortion corrected already. Every volume was realigned once more to the localizer's mean image, and no distortion correction was applied. The high-pass filter and AFNI's despiking rule were applied in Python.",
 "The localizer is taken as the paper's \"first functional run\" (Methods, fMRI pre-processing), because it is the first of the six runs deposited."]
P5=["Four participants have fewer than three readable Phase 5 runs (sub-04 one; sub-16, sub-19 and sub-20 two) and contribute the runs they have."]
P6=["20 participants. The Phase 6 file of sub-11 cannot be decompressed either."]
READ="The paper does not state the voxel scaling, the labels behind the named gyri, the volume called TR 0 or the end of the window; all 24 combinations of the readings the criterion names were run."
O=[]
def o(claim,outcome,notes,dev=None,measured=None,assumed=None,by=None):
    d=dict(claim=claim,outcome=outcome)
    if by: d["blocked_by"]=by
    else: d.update(notebook=NB,output="claim:"+claim)
    if measured is not None: d["measured"]=measured
    d["notes"]=notes
    if dev: d["deviations"]=dev
    if assumed: d["assumed"]=True
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '386,512p;656,660p' out.txt | cut -c1-330; sed -n '614,640p' out.txt | grep -n 'mean accuracy\|EPI-b'; sed -n '330,345p;440,445p;466,500p;518,556p;575,600p;690,720p' build.py; ls fig*.png; ls ~/work/encore-registry/encore-registry/executed/poppenk-2017; grep -n -i 'main reading\|nearest\|BEST' build.py | cut -c1-200
```

```
##### ['finding-damaged-gzip']
gzip files whose first 200 kB hold no byte 0x20 (about 800 expected): 23 of 184
sub-02/anat/sub-02_T1w.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 4101087; Error -3 while decompressing data: invalid stored block lengths
sub-02/fmap/sub-02_fieldmap.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 310685; Error -3 while decompressing data: invalid distance too far back
sub-03/fmap/sub-03_fieldmap.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 315287; Error -3 while decompressing data: invalid bit length repeat
sub-04/fmap/sub-04_fieldmap.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 309486; Error -3 while decompressing data: invalid bit length repeat
sub-11/fmap/sub-11_fieldmap.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 314456; Error -3 while decompressing data: invalid distance too far back
sub-12/fmap/sub-12_fieldmap.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 313037; Error -3 while decompressing data: invalid distance too far back
sub-16/anat/sub-16_T1w.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 3066058; Error -3 while decompressing data: invalid distance code
sub-16/fmap/sub-16_fieldmap.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 314072; Error -3 while decompressing data: invalid distance too far back
sub-17/fmap/sub-17_fieldmap.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 310678; Error -3 while decompressing data: invalid bit length repeat
sub-19/fmap/sub-19_fieldmap.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 314260; Error -3 while decompressing data: invalid distance too far back
sub-20/fmap/sub-20_fieldmap.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 309426; Error -3 while decompressing data: invalid distance too far back
T1w and fieldmap files that fail to decompress are the ones without 0x20: True
BOLD files without 0x20, and what decompressing their first megabyte
[... 284 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import pickle,sys,os
sys.path.insert(0,"devnb")
# check determinism: compare the earlier single-subject caches with the full run
R=pickle.load(open("img2.pkl","rb"))
import glob
for f in sorted(glob.glob("new*.pkl")):
    x=pickle.load(open(f,"rb")); x=x if "readings" in x else list(x.values())[0]
    s=[k for k in R if k in f][0]
    try: print(f,s,max(abs(x["readings"][k]["volume"]-R[s]["readings"][k]["volume"]) for k in x["readings"]))
    except Exception as e: print(f,repr(e))
E
sed -n '205,235p;500,507p;525,550p' build.py
```

```
new02a.pkl 02 0.0
new05a.pkl 05 0.0
new05b.pkl 05 0.0
new20a.pkl 20 0.0
    print(f"{name}: 5 targets - omitted {ratio(a.hard - a.omit)}, 1 target - omitted {ratio(a.easy - a.omit)}, 5 - 1 targets {ratio(a.hard - a.easy)}")
print("paper: -1.47, -0.95, -0.29")
''',"finding-late-responses")
md("""
## Images

For each participant: fsaverage is registered to the T1w image and its parcellations give the recall mask, limited to the
T1w image's grey matter; the mean image of the localizer run (the first functional run) is aligned to the T1w image;
every volume of the six runs is realigned to that mean image; the mask's voxels are high-pass filtered (160 s) and
despiked. The classifier is then fitted under every reading the criteria name. `motmem.py` holds each step and says
where its parameters come from. The registration samples the images at random, so the masks are made under five
seeds, and the classifier is fitted with each. This cell takes most of the notebook's time.
""")
code("t1 = time.time()\n"+('import pickle, os\nR = pickle.load(open(os.environ["TMPDIR"] + "/img2.pkl", "rb"))' if dev else "R = mm.process_all(files, ev)")+'''
print(f"{time.time() - t1:.0f} s")
used = [s for s in R if "readings" in R[s]]
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import re
s=open("claims/poppenk-2017.yaml").read()
for i in ("classifier-above-chance","classifier-insensitive-to-load-on-lures","fig3b-classifier-load","fig3b-classifier-lures-lower","classifier-trialwise-normality","fig4d-classifier-five-targets-reduced","fig4d-classifier-other-no-difference","fig4-weakening-greatest-five-targets"):
    b=s.split("- id: "+i+"\n")[1].split("\n- id:")[0]; print("##",i,b[b.index("criterion"):])
E
sed -n '250,300p' $TMPDIR/build.py; sed -n '425,440p' $TMPDIR/build.py; sed -n '414,424p' docs/protocol.md; sed -n '536,550p' docs/protocol.md; grep -n '3.0\|mm=' $TMPDIR/devnb/motmem.py | head
```

```
Thu Dec 31 06:53:06 UTC 2026
## classifier-above-chance criterion: >-
    The accuracy tolerance is half the width of the paper's 95% interval.
    Preprocessing (Methods, fMRI pre-processing). Functional images are motion corrected to the mean
    image of the first functional run and corrected for distortion with the fieldmap in one
    resampling, high-pass filtered (full-width half maximum 160 s) and despiked (AFNI 3dDespike). No
    smoothing is mentioned, so none is used.
    Mask. FreeSurfer (v5.1) segmentation resampled to functional space; the grey-matter voxels of
    precuneus, fusiform, parahippocampal, inferior frontal, cingulate, inferior parietal and
    superior parietal gyri, both hemispheres.
    Classifier (Methods, Classifier training). Per participant, ridge regression with penalty 1, one
    regression for cue and one for familiar lure, on the volumes in which the word was on screen (18
    s, 9 volumes per trial) with the regressor shifted by 4 s (2 volumes), collapsing over the
    number of targets. The toolbox's train_ridge.m fits without an intercept by default, and at a
    penalty of 1 its form equals the usual ridge solution. Volumes outside both conditions are left
    out, as the Methods say the two targets are perfectly anti-correlated.
    Eight folds, each holding out one trial of each of the four types (cue or lure, 1 or 5 targets).
    Test. BSR of the participants' mean accuracy over folds minus 0.5, from 10,000 resamples
    (Methods, Significance testing).
    Open in the paper, with the readings to run. (1) The unit scored, either (a) each volume, right
[... 198 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/fix5.py <<'E'
import os
p=os.environ["TMPDIR"]+"/build.py"; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]); s=s.replace(a,b)
rep('''print("both below -1.96, by seed:", [sum(''','''for n in ("DK / mean kept / word / TR 9",):
    print(n, "| ratios under each seed: lure - cue 5", np.round(b5[n + ": lure - cue 5"], 2), "lure - cue 1", np.round(b1[n + ": lure - cue 1"], 2))
print("both below -1.96, by seed:", [int(sum(''')
rep('''for x, y in pairs) for k in range(5)], "of", len(pairs)''','''for x, y in pairs)) for k in range(5)], "of", len(pairs)''')
rep('''m = P5[SHOW + ("word", "TR 9")][0]
''','''print("DK / mean kept / word / TR 9, ratio under each seed:", np.round(b["DK / mean kept / word / TR 9"], 2))
m = P5[SHOW + ("word", "TR 9")][0]
''')
rep('''sum(x[k] > 1.96 for x in b.values()), "of", len(b), "(DK", sum(x[k] > 1.96 for n, x in b.items() if n.startswith("DK")), ") | positive:"''','''sum(x[k] > 1.96 for x in b.values()), "of", len(b), "| above 1.96 with DK labels:", sum(x[k] > 1.96 for n, x in b.items() if n.startswith("DK")), "| positive:"''')
rep('''"evidence": ({" / ".join(k): v[0] for k, v in P6.items()}, -1)}
count = 0
for measure, (readings, sign) in sets.items():
    for n, t in readings.items():
        show(f"{measure}, {n}", t, sign)
    count += any(greatest(t, sign) for t in readings.values())
print("measures on which weakening is greatest after 5 targets under some reading:", count, "of 3")
print("criterion:", {3: "reproduced", 0: "not reproduced"}.get(count, "partially reproduced"))
''','''"evidence": ({" / ".join(k): v[0] for k, v in P6.items()}, -1)}
for measure, (readings, sign) in sets.items():
    for n, t in readings.items():
        show(f"{measure}, {n}", t, sign)
count = [sum(any(greatest(t, sign) for t in x) for x, sign in ((sets["accuracy"][0].values(), -1), (T.values(), 1), ([v[k] for v in P6.values()], -1))) for k in range(5)]
print("measures, of 3, on which weakening is greatest after 5 targets under some reading, by registration seed:", count)
judged(lambda k: {3: "reproduced", 0: "not reproduced"}.get(count[k], "partially reproduced"))
''')
open(p,"w").write(s)
E
python $TMPDIR/fix5.py; grep -n 'b1 = \|b5 = \|pairs = ' $TMPDIR/build.py; bash $TMPDIR/devrun.sh >/dev/null 2>&1; cd $TMPDIR; v/bin/python out.py devnb/out.ipynb > out.txt; grep -n 'ERR\|each seed\|by registration\|by seed\|^criterion' out.txt; date -u
```

```
565:b5 = table("fig3b-classifier-lures-lower", {" / ".join(k) + ": lure - cue 5": [x.lure5 - x.cue5 for x in v] for k, v in P5.items()}, "BSR -3.95 (tolerance 0.395)")
566:b1 = table("fig3b-classifier-lures-lower", {" / ".join(k) + ": lure - cue 1": [x.lure5 - x.cue1 for x in v] for k, v in P5.items()}, "BSR -4.48 (tolerance 0.448)")
567:pairs = list(zip(b5.values(), b1.values()))
684:b1 = table("fig4d-classifier-other-no-difference", {" / ".join(k) + ": 1 target - omitted": [x.easy - x.omit for x in v] for k, v in P6.items()}, "BSR -1.47")
525:criterion: ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
538:criterion: ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
549:criterion: ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
563:criterion: ['partially reproduced', 'partially reproduced', 'partially reproduced', 'partially reproduced', 'partially reproduced']
565:criterion: ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
574:criterion: ['partially reproduced', 'partially reproduced', 'partially reproduced', 'partially reproduced', 'partially reproduced']
590:criterion: ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
601:criterion: ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
612:criterion: ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
637:criterion: ['partially reproduced', 'partially reproduced', 'partially reproduced', 'partially reproduced', 'partially reproduced']
638:reading whose accuracy is nearest the paper's 0.58, under each seed: [('Destrieux', 'mean kept'), ('Destrieux', 'mean removed'), ('Destrieux', 'mean kept'), ('Destrieux', 'mean removed'), ('Destrieux', 'mean kept')]
654:criterion: ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
687:criterion: ['not reproduced', 'not reproduced', 'reproduced', 'not reproduced', 'not reproduced']
688:combinations above 1.96 and wit
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/fix6.py <<'E'
import os,re
T=os.environ["TMPDIR"]
ns={}; src=open(T+"/res.py").read(); exec(src,ns); R=ns["RES"]; S=ns["SUMMARY"]
R["classifier-above-chance"]="""**Result: partially reproduced; the classifier is above chance, and more accurate than the paper reports.** Mean accuracy is 0.65 per volume and 0.70 to 0.73 per trial, with ratios of 7.0 to 9.1, against the paper's 0.58 and 3.18, so no reading is within tolerance. Shuffled labels give 0.485 on average, so the procedure is not biased upwards. Accuracy is above 0.5 in 20 of 21 participants. The registration seed, realignment, the assignment of trials to folds and the two EPI-based masks change accuracy by 0.03 at most."""
R["classifier-insensitive-to-load-on-lures"]="""**Result: reproduced.** On lure trials held-out evidence is -0.195 with 5 targets and -0.197 with 1, BSR 0.05. No reading of scaling or labels exceeds 0.59 in size under any seed. Both means are further from zero than the paper's -0.04 and -0.08, as expected from a more accurate classifier. The variant with evidence normalized to the word's onset gives 2.15 (1.32 to 2.46 over the seeds), more evidence with 5 targets, so on that measure the absence does not hold."""
R["fig3b-classifier-load"]="""**Result: not reproduced, and the outcome depends on the registration seed.** Evidence is higher with 1 target than with 5 in all 24 combinations, as in the paper, but no ratio reaches 1.96: the largest is 1.72 (paper 2.05). Under one of the four other seeds five combinations exceed 1.96, all with DK labels, and one of them is within tolerance, which would make the claim reproduced; under the remaining three seeds none does. The seeds differ only in how fsaverage's labels fall on each participant's cortex, so the effect here is too weak for an approximate mask to settle. A failure to find it is not evidence that the paper's effect is absent: the direction agrees, the mask is not FreeSurfer's, and data of two participants and seven runs of others are missing."""
R["fig3b-classifier-lures-lower"]="""**Result: partially reproduced; both effects are present, and one is stronger than the paper reports. The outcome depends on the registration seed.** Evidence on lures is lower than on cues in all 24 combinations and under every seed, with ratios of -4.58 to -5.55 against cues with 5 targets (paper -3.95) and -3.78 to -5.41 against cues with 1 target (paper -4.48). The first is never within tolerance under the claim's seed. Under three of the four other seeds one or more combinations put both ratios within tolerance, which would make the claim reproduced."""
R["classifier-trialwise-normality"]="""**Result: partially reproduced.** Mean Shapiro-Wilk p-values are 0.29 to 0.49 with 5 targets (paper 0.48) and 0.39 to 0.58 with 1 target (paper 0.37), and every ratio against 0.05 is above 3.8. So on average the values do not depart from normality, but no combination matches the four numbers, under any seed. The test says little about a mixture: values drawn from a normal distribution give a mean p of 0.494, and an equal mixture of two normals two standard deviations apart gives 0.472."""
R["fig4d-classifier-five-targets-reduced"]="""**Result: not reproduced.** With the DK labels evidence is lower after 5 targets than for omitted cues, but not significantly: the largest ratio is -1.39 (paper -2.58), and -1.49 over all seeds. With the Destrieux labels it is between -0.26 and 0.33. With DK labels and voxel means kept the difference is -0.048, with a 95% interval of -0.147 to 0.052, and its sign changes under some seeds. Three participants are missing, because their localizer or Phase 6 file cannot be read, so the test has less power than the paper's."""
R["fig4d-classifier-other-no-difference"]="""**Result: reproduced.** The ratios are 0.44 for 1 target against omitted cues (paper -1.47) and -0.25 for 5 against 1 target (paper -0.72). No reading exceeds 1.25 in size under any seed. As the 5-target difference is not significant here either, this absence says little about a difference between the conditions."""
R["fig4-weakening-greatest-five-targets"]="""**Result: partially reproduced.** Weakening is greatest after 5 targets for RT (157 against 137 ms) and, in 8 of 12 readings, for classifier evidence, but not for accuracy, where the drop is 0.013 after 5 targets and 0.022 after 1. The evidence part is unstable: under the other registration seeds it holds in 1, 6, 2 and 0 of 12 readings. When the answers given after 2.5 s are counted as wrong, the reading that gives the paper's accuracy ratios, the drops are 0.043 and 0.035, and all three measures agree with the paper under the claim's seed."""
def rep(a,b):
    global S
    assert S.count(a)==1,a; S=S.replace(a,b)
rep("| Phase 5: more evidence with 1 target than with 5 | Reproduced, on assumptions |","| Phase 5: more evidence with 1 target than with 5 | Not reproduced (right direction, not significant; depends on the seed) |")
rep("Partially reproduced (one ratio stronger than reported) |","Partially reproduced (one ratio stronger than reported; depends on the seed) |")
rep("  v5.1. For two participants with an unreadable T1w file it was made from the EPI alone.","""  v5.1. For two participants with an unreadable T1w file it was made from the EPI alone. The registration draws samples at
  random, and masks made with different seeds overlap only in part (Dice down to 0.36), so every classifier result is
  given under five seeds.""")
open(T+"/res.py","w").write("RES={\n"+"".join(f'"{k}":"""{v}""",\n' for k,v in R.items())+'}\nSUMMARY="""'+S+'"""\n')
E
python $TMPDIR/fix6.py
cd $TMPDIR; grep -n 'T1w image.s grey matter; the mean\|made under five' build.py
# numeric checks of the prose
awk '/claim:fig3b-classifier-load/{p=1} /^variants/{p=0} p' out.txt | grep '/ TR' | awk '{print $(NF-3)}' | sort -n | sed -n '1p;$p'
cd ~/work/encore-registry/encore-registry; grep -n "Summary" -A3 $TMPDIR/res.py | head; python - <<'E'
import os
p="entries/poppenk-2017/README.md"; r=open(p).read(); ns={}; exec(open(os.environ["TMPDIR"]+"/res.py").read(),ns)
i=r.index("| Claim | Outcome |"); S=ns["SUMMARY"]; t=S[S.index("| Claim | Outcome |"):]
tail=t.rstrip().splitlines()[-1]
print("tail in README:", tail in r); print(r[i+len(t)-700:])
E
```

```
Thu Dec 31 06:54:53 UTC 2026
212:T1w image's grey matter; the mean image of the localizer run (the first functional run) is aligned to the T1w image;
215:where its parameters come from. The registration samples the images at random, so the masks are made under five
0.19
5
24:## Summary
25-
26-| Claim | Outcome |
27-|---|---|
tail in README: True
l motion, and whether the events and the
images share a clock (the localizer's labels are decoded best at the paper's 4 s delay).

- `reproduce_poppenk_2017.ipynb`: the analysis. Most of its time goes to streaming and filtering the images.
- `motmem.py`: loading, the recall mask, realignment, filtering, the ridge classifier and the bootstrap ratio.
```

**Agent calls Bash**

```bash
python - <<'E'
import os,re
T=os.environ["TMPDIR"]; p=T+"/res.py"; s=open(p).read()
for a,b in (("change accuracy by 0.03 at most","change mean accuracy by less than 0.04"),("data of two participants and seven runs of others are missing","two participants and five Phase 5 runs of others are missing"),("The seeds differ only in how","The seeds differ mainly in how")):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,"w").write(s)
ns={}; exec(s,ns); S=ns["SUMMARY"]; t=S[S.index("| Claim | Outcome |"):].rstrip()
q="entries/poppenk-2017/README.md"; r=open(q).read(); open(T+"/README.old","w").write(r)
tail=t.splitlines()[-1]; i=r.index("| Claim | Outcome |"); j=r.index(tail)+len(tail)
r=(r[:i]+t+r[j:]).replace("streaming and filtering the images","registration and realignment of the images"); open(q,"w").write(r)
e="entries/poppenk-2017/entry.yaml"; x=open(e).read().replace("runtime_minutes: 35","runtime_minutes: 42"); open(e,"w").write(x)
E
diff $TMPDIR/README.old entries/poppenk-2017/README.md
$TMPDIR/v/bin/python $TMPDIR/build.py $TMPDIR/res.py entries/poppenk-2017/reproduce_poppenk_2017.ipynb
grep -c -i 'rather\|—' entries/poppenk-2017/* ; grep -c 'img2\|TMPDIR' entries/poppenk-2017/reproduce_poppenk_2017.ipynb; cmp entries/poppenk-2017/motmem.py $TMPDIR/devnb/motmem.py && ls -la entries/poppenk-2017; date -u
```

```
17,18c17,18
< | Phase 5: more evidence with 1 target than with 5 | Reproduced, on assumptions |
< | Phase 5: less evidence on lures than on cues | Partially reproduced (one ratio stronger than reported) |
---
> | Phase 5: more evidence with 1 target than with 5 | Not reproduced (right direction, not significant; depends on the seed) |
> | Phase 5: less evidence on lures than on cues | Partially reproduced (one ratio stronger than reported; depends on the seed) |
27,28c27,28
< A failure to reproduce here may be a failure of this attempt, not of the paper: see the
< reasoning and the differences from the paper's method.
---
> A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
> from the paper's method.
30,31c30
< The attempt record, with the reasons and the differences from the paper's method, is
< [`attempts/poppenk-2017-01.yaml`](../../attempts/poppenk-2017-01.yaml).
---
> **How the analysis differs from the paper's.**
33c32,43
< What was found about the dataset, each shown in a cell of the notebook:
---
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os
T=os.environ["TMPDIR"]
p=T+"/res.py"; s=open(p).read()
s=s.replace("**How the analysis differs from the paper's.**","### How the analysis differs from the paper's").replace("**What was found about the dataset.**","### What was found about the dataset"); open(p,"w").write(s)
q="entries/poppenk-2017/README.md"; r=open(q).read()
r=r.replace("**How the analysis differs from the paper's.**","""The attempt record, with the reasons and all the differences from the paper's method, is
[`attempts/poppenk-2017-01.yaml`](../../attempts/poppenk-2017-01.yaml).

## How the analysis differs from the paper's""").replace("**What was found about the dataset.**","## What was found about the dataset"); open(q,"w").write(r)
E
$TMPDIR/v/bin/python $TMPDIR/build.py $TMPDIR/res.py entries/poppenk-2017/reproduce_poppenk_2017.ipynb
grep -n '\*\*' $TMPDIR/build.py | grep -v '\*\*Result\|\*\* ' | head; grep -n '\*\*' entries/poppenk-2017/README.md
rm -r entries/poppenk-2017/__pycache__; find entries/poppenk-2017/.claude | head; git status --short
sed -n 1,60p $TMPDIR/build.py | cut -c1-200; date -u
```

```
entries/poppenk-2017/.claude
entries/poppenk-2017/.claude/.cc-writes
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
?? attempts/poppenk-2017-01.yaml
?? entries/poppenk-2017/
?? scripts
import nbformat as nbf, sys, re, yaml
dev="--dev" in sys.argv
ROOT="
C={c["id"]:c for c in yaml.safe_load(open(ROOT+"/claims/poppenk-2017.yaml"))["claims"]}
cells=[]
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i -E 's/^\*\*(Paper|Dataset|Outside input|What the dataset holds)\.\*\*/\1:/' $TMPDIR/build.py && $TMPDIR/v/bin/python $TMPDIR/build.py $TMPDIR/res.py entries/poppenk-2017/reproduce_poppenk_2017.ipynb && python - <<'E'
import json
for c in json.load(open("entries/poppenk-2017/reproduce_poppenk_2017.ipynb"))["cells"]:
    s="".join(c["source"])
    if c["cell_type"]=="markdown":
        for l in s.splitlines():
            if "**" in l and not l.startswith("**Result:"): print(l[:100])
E
cp -r executed/poppenk-2017/reproduce_poppenk_2017.ipynb $TMPDIR/executed_old.ipynb
sha256sum entries/poppenk-2017/* 2>/dev/null; (time timeout 6000 python tools/entry.py all entries/poppenk-2017) 2>&1 | tail -30; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix7.py <<'E'
import os
p=os.environ["TMPDIR"]+"/rec.py"; s=open(p).read()
L=s.split("\n")
def setline(start,new):
    global L
    i=[n for n,l in enumerate(L) if l.startswith(start)]; assert len(i)==1,(start,len(i))
    i=i[0]; j=i+1
    while not (L[j].startswith(("o(","b(","F=[]","for "))): j+=1
    L[i:j]=new.strip("\n").split("\n")
s0=s
s=s.replace("def o(claim,outcome,notes,dev=None,measured=None,assumed=None,by=None):","def o(claim,outcome,notes,dev=None,measured=None,assumed=None,by=None,seed=None):")
s=s.replace('''    if assumed: d["assumed"]=True
''','''    if assumed: d["assumed"]=True
    if seed: d["seed_sensitive"]=True
''')
s=s.replace(''' "The localizer is taken as''',''' "The registration draws image samples at random, so the masks were made under five seeds (the seed of classifier-above-chance plus 0, 1000, 2000, 3000 and 4000), at 3 mm, and each was paired with the bootstrap seed of the same offset. The masks of the first seed overlap those of the others by a Dice of 0.36 to 0.75 at the least.",
 "The localizer is taken as''')
assert s.count("at the least")==1 and s.count("seed_sensitive")==1
L=s.split("\n")
setline('o("classifier-above-chance"','''o("classifier-above-chance","partially_reproduced","The classifier is above chance and more accurate than the paper reports, so no reading is within tolerance of 0.58 and 3.18. With DK labels, voxel means kept and each volume scored, mean accuracy is 0.650 (95% interval 0.609 to 0.691) and BSR 7.10; the 12 readings give 0.65 per volume and 0.70 to 0.73 per trial, with BSR 7.0 to 9.1. 20 of 21 participants are above 0.5. Shuffled labels give 0.485. Random assignment of trials to folds gives 0.66 to 0.69 per volume. Without the two masks made from the EPI, 0.659 and BSR 7.38. The outputs do not show why the accuracy is higher than the paper's. Over five seeds the measured accuracy is 0.644 to 0.652 and the ratio 6.42 to 7.32.",
 IMG+["The paper names neither the voxel scaling nor the labels behind the named gyri; the readings the criterion names were all run, and all give this outcome."],[0.65,7.10])''')
setline('o("classifier-insensitive','''o("classifier-insensitive-to-load-on-lures","reproduced","BSR 0.05 for 5 minus 1 target (paper 1.14), mean held-out evidence -0.195 with 5 targets and -0.197 with 1 (paper -0.04 and -0.08). The other readings of scaling and labels give -0.16 to 0.09. Evidence normalized to the word's onset, 4 to 18 s, a variant the criterion names, gives 2.15, significantly more evidence with 5 targets (1.32 to 2.46 over the seeds). Over five seeds the main ratio is -0.44 to 0.07.",
 IMG+["The classifier reading is the one whose accuracy is nearest the paper's, as the criterion says. It is Destrieux labels with voxel means kept under the claim's seed, and Destrieux labels with means removed under two of the other four."],0.05)''')
setline('o("fig3b-classifier-load"','''o("fig3b-classifier-load","not_reproduced","Evidence is higher with 1 target than with 5 in all 24 combinations of readings, the paper's direction, but no BSR is above 1.96; they are 0.19 to 1.72 (paper 2.05). The measured value is for the first reading listed (DK labels, voxel means kept, TR 0 at the word, window to TR 9). Under the five seeds it is 1.17, 1.68, 2.26, 1.65 and 1.46. Under the third seed 5 combinations, all with DK labels, are above 1.96, and one of them (means removed, TR 0 at the word, window to TR 8, 2.05) is within tolerance, which would give reproduced; under the other four none is above 1.96. The result therefore depends on small differences in the mask and does not show that the paper's effect is absent. With only the 17 participants with three readable runs, BSR is 1.16 to 1.48 (DK, means kept). Questions for the paper's authors: how were voxels scaled, which FreeSurfer labels made the recall mask, and which volume is TR 0?",
 IMG+P5+[READ,"Two earlier full runs of this analysis, with the registration at 2 mm and its seed not fixed, gave reproduced for this claim, under Desikan-Killiany labels only. The registration was then seeded so that the results repeat, and made at 3 mm so that five seeds fit the running time. Both changes were decided before their results were seen."],1.17,None,None,True)''')
setline('o("fig3b-classifier-lures-lower"','''o("fig3b-classifier-lures-lower","partially_reproduced","Evidence on lures is lower than on cues in all 24 combinations and under all five seeds, with both BSRs below -1.96. Against cues with 5 targets the ratio is -4.58 to -5.55, stronger than the paper's -3.95 (tolerance 0.395) in every combination; against cues with 1 target it is -3.78 to -5.41 (paper -4.48, tolerance 0.448). The measured values are for DK labels, voxel means kept, TR 0 at the word, window to TR 9. Under the five seeds they are -4.72, -4.36, -4.12, -4.58 and -4.86 against 5 targets, and -4.14, -4.21, -4.17, -4.36 and -4.43 against 1 target. Under the second, third and fourth seeds at least one combination has both ratios within tolerance, which would give reproduced. With the 17 participants with three readable runs they are -3.62 and -3.25.",IMG+P5+[READ],[-4.72,-4.14],None,None,True)''')
setline('o("classifier-trialwise-normality"','''o("classifier-trialwise-normality","partially_reproduced","Mean Shapiro-Wilk p-values are 0.29 to 0.49 (cue, 5 targets) and 0.39 to 0.58 (cue, 1 target) over the 24 combinations, and all BSRs against 0.05 are above 3.8, so both are well above the cutoff; no combination has all four values within tolerance, under any seed. Measured values are for DK labels, voxel means kept, TR 0 at the word, window to TR 9. Over five seeds they are 0.41 to 0.52, 0.50 to 0.63, 6.20 to 8.79 and 6.69 to 9.88. In a simulation, 30 normal values give a mean p of 0.494 and an equal mixture of two normals two standard deviations apart 0.472, so the test has little power against such a mixture.",
 IMG+P5+[READ,"Participants with unreadable Phase 5 runs have 10 or 20 trials per condition in place of 30."],[0.444,0.516,7.05,7.70])''')
setline('o("fig4d-classifier-five','''o("fig4d-classifier-five-targets-reduced","not_reproduced","No combination of readings is below -1.96, under any seed. With DK labels BSR is -1.39 to -0.95 (paper -2.58); with Destrieux labels -0.26 to 0.33. Measured value for DK labels, voxel means kept, window to TR 4: mean difference -0.048, 95% interval -0.147 to 0.052. The direction agrees with the paper with DK labels under the claim's seed. The change from Phase 4 gives -0.14 (17 participants). With 20 participants in place of 23 the test has less power than the paper's. Over five seeds the measured ratio is -0.95 to 0.24.",
 IMG+P6+["The paper does not state the voxel scaling, the labels behind the named gyri or the end of the window; all 12 combinations were run and give the same outcome."],-0.95)''')
setline('o("fig4d-classifier-other','''o("fig4d-classifier-other-no-difference","reproduced","BSR 0.44 for 1 target against omitted cues (paper -1.47) and -0.25 for 5 against 1 target (paper -0.72); mean differences 0.022 and -0.009. No other reading exceeds 1.25 in size under any seed. The 5-target difference is not significant here either, so the absence carries little weight.",
 IMG+P6+["The classifier reading is the one whose accuracy is nearest the paper's (Destrieux labels, voxel means kept under the claim's seed), as the criterion says."],[0.44,-0.25])''')
setline('o("fig4-weakening','''o("fig4-weakening-greatest-five-targets","partially_reproduced","Weakening is greatest after 5 targets for RT (157 against 137 ms, median) and for classifier evidence in 8 of 12 readings, but not for accuracy (a drop of 0.013 after 5 targets and 0.022 after 1). Counting the answers given after 2.5 s as wrong, the drops in accuracy are 0.043 and 0.035, and all three measures agree with the paper. Under the five seeds the evidence part holds in 8, 1, 6, 2 and 0 of the 12 readings, and the outcome is the same.",
 IMG+P6)''')
s="\n".join(L)
a="The load effect on the classifier in Phase 5 is significant under 5 of the 24 combinations run here, all with Desikan-Killiany labels."
assert s.count(a)==1
s=s.replace(a,"The load effect on the classifier in Phase 5 has the paper's direction in all 24 combinations run here but is significant only for one of five registration seeds, and then only with Desikan-Killiany labels, so the exact mask matters.")
open(p,"w").write(s)
E
python - <<'E'
import yaml
C=yaml.safe_load(open("claims/poppenk-2017.yaml"))["claims"]
for c in C:
    if "classif" in c["id"] or "fig4-" in c["id"]: print(c["id"],[ (e["quantity"][:60],e["value"]) for e in c.get("expected",[])])
E
python $TMPDIR/fix7.py && $TMPDIR/v/bin/python $TMPDIR/rec.py && git status --short attempts; date -u
```

```
734e1727f4769a7e58c34c1905800152c6ae774b8046b56816298fc0cdc7fc8e  entries/poppenk-2017/README.md
d10c1464828ea3e01b5b9d34583fe446a286f44bec2f4b70f9ca0629b1228d2b  entries/poppenk-2017/entry.yaml
700ed17627dfb57476a0196f0512501add284daa7e66e2a4dbe7d5e06a6635db  entries/poppenk-2017/motmem.py
35d546d1e0081f6ba14e2e61ee5f171d1edf777b65d46b9c4f0fac37c51df48d  entries/poppenk-2017/reproduce_poppenk_2017.ipynb
d9f13b7a672f452204050c8236854a635b7c1f25f6cc3d073aa7d67655489cc3  entries/poppenk-2017/requirements.in
eb9fd2409c389869a0e53cec4246e59a4ac0cee58c7860f435b6ed204332f57e  entries/poppenk-2017/requirements.lock.txt
Installed kernelspec registry-poppenk-2017 in executed/poppenk-2017/.venv/share/jupyter/kernels/registry-poppenk-2017
0 error(s)
pass  reproduce_poppenk_2017.ipynb  (2799 s)

real	46m59.423s
user	162m8.684s
sys	6m44.340s
Thu Dec 31 07:42:19 UTC 2026
```

```
classifier-above-chance [('mean cross-validated accuracy, cue against familiar lure', 0.58), ('BSR of accuracy against 0.5', 3.18)]
classifier-insensitive-to-load-on-lures []
fig3b-classifier-load [('BSR, classifier evidence, cue 1 target minus cue 5 targets', 2.05)]
fig3b-classifier-lures-lower [('BSR, classifier evidence, familiar lure minus cue 5 targets', -3.95), ('BSR, classifier evidence, familiar lure minus cue 1 target', -4.48)]
classifier-trialwise-normality [('mean over participants of the Shapiro-Wilk p-value, cue 5 ta', 0.48), ('mean over participants of the Shapiro-Wilk p-value, cue 1 ta', 0.37), ('BSR of the p-values against 0.05, cue 5 targets', 7.53), ('BSR of the p-values against 0.05, cue 1 target', 5.93)]
fig4d-classifier-five-targets-reduced [('BSR, Phase 6 classifier evidence, cue 5 targets minus omitte', -2.58)]
fig4d-classifier-other-no-difference []
fig4-weakening-greatest-five-targets []
31 Counter({'reproduced': 13, 'blocked': 11, 'partially_reproduced': 5, 'not_reproduced': 2})
?? attempts/poppenk-2017-01.yaml
Thu Dec 31 07:42:20 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python out.py ~/work/encore-registry/encore-registry/executed/poppenk-2017/reproduce_poppenk_2017.ipynb > full2.txt; diff out.txt full2.txt | head -40; cd ~/work/encore-registry/encore-registry
python - <<'E'
import os
p=os.environ["TMPDIR"]+"/rec.py"; s=open(p).read()
for a,b in (("under two of the other four.\"],0.05)","under two of the other four.\"])"),("as the criterion says.\"],[0.44,-0.25])","as the criterion says.\"])")):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,"w").write(s)
E
$TMPDIR/v/bin/python $TMPDIR/rec.py; grep -n 'runtime_minutes\|sha256\|digest\|def \(handover\|fresh\|stale\|all\)' tools/entry.py | head -30; ls tools; grep -n 'handover' docs/protocol.md | head; cat executed/poppenk-2017/result.json | head -40; date -u
```

```
453c453
< 0 s
---
> 2722 s
951c951
< notebook time: 1 min
---
> notebook time: 47 min
31 Counter({'reproduced': 13, 'blocked': 11, 'partially_reproduced': 5, 'not_reproduced': 2})
598:    return hashlib.sha256(path.read_bytes()).hexdigest()
606:    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
612:    return h.hexdigest()
626:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
685:                         "sha256": file_hash(output_dir / r["notebook"])} for r in results]}, indent=1) + "\n")
705:def handover(entry_dir: Path, output_dir: Path) -> int:
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
[... 65 more lines not kept]
```

**Agent**

The clean run passed, and every number matches the draft the conclusions were written from. Next I check which files the run's hash covers, then finish the record and do the handover.

**Agent calls Bash**

```bash
sed -n 595,640p tools/entry.py; sed -n 700,790p tools/entry.py; grep -n 'validate\|registry validate\|check ' docs/protocol.md | head -20; sed -n 575,662p docs/protocol.md; python - <<'E'
import yaml
d=yaml.safe_load(open("attempts/poppenk-2017-01.yaml")); t=open("attempts/poppenk-2017-01.yaml").read()
print("—" in t, "rather" in t.lower(), list(d))
E
```

```
def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
[... 222 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/poppenk-2017; python tools/entry.py run entries/poppenk-2017 | tail -3; python tools/entry.py handover entries/poppenk-2017; ls executed/poppenk-2017/handover; rm -rf entries/poppenk-2017/__pycache__
python - <<'E'
import json
s=open("executed/poppenk-2017/handover/reproduce_poppenk_2017.ipynb").read()
print("conclusions left:", s.count("**Result:"), s.count("## Summary"))
import yaml,subprocess
t=open("executed/poppenk-2017/reproduce_poppenk_2017.ipynb").read(); R=yaml.safe_load(open("attempts/poppenk-2017-01.yaml"))
nb=json.loads(t); con={}
for a,b in zip(nb["cells"],nb["cells"][1:]):
    for g in a["metadata"].get("tags",[]):
        if g.startswith("claim:"): con[g[6:]]="".join(b["source"])[:45]
for o in R["outcomes"]:
    if o["outcome"]!="blocked": print(o["claim"],o["outcome"],o.get("measured"),o.get("assumed"),o.get("seed_sensitive"),"|",con[o["claim"]])
E
git status --short | grep -v '^?? \.'; git diff --stat; date -u
```

```
0 error(s)
pass  reproduce_poppenk_2017.ipynb  (2799 s, reused)
reused the executed copies of 2026-12-31 07:42 UTC: nothing the run reads has changed since (hash 4b28046fae2d). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/poppenk-2017/handover
motmem.py
poppenk-2017.yaml
reproduce_poppenk_2017.ipynb
conclusions left: 0 0
fig2a-localizer-accuracy-at-goal reproduced None None None | **Result: reproduced.** Mean accuracy with 5 
fig2b-phase5-accuracy-at-goal reproduced None None None | **Result: reproduced.** Mean accuracy is 0.87
fig2a-localizer-one-target-more-accurate reproduced 3.25 None None | **Result: reproduced.** Accuracy is 0.924 wit
fig2b-phase5-one-target-more-accurate reproduced 6.35 True None | **Result: reproduced, on an assumption about 
phase5-one-target-faster partially_reproduced -1.98 None None | **Result: partially reproduced.** Responses a
localizer-rt-load-no-difference reproduced None None None | **Result: reproduced.** The difference is -41
fig2-cue-lure-accuracy-no-difference reproduced None None None | **Result: reproduced.** The three ratios are 
cue-lure-rt-no-difference reproduced None None None | **Result: reproduced.** The three ratios are 
classifier-above-chance partially_reproduced [0.65, 7.1] None None | **Result: partially reproduced; the classifie
classifier-insensitive-to-load-on-lures reproduced None None None | **Result: reproduced.** On lure trials held-o
fig3b-classifier-load not_reproduced 1.17 None True | **Result: not reproduced, and the outcome dep
fig3b-classifier-lures-lower partially_reproduced [-4.72, -4.14] None True | **Result: partially reproduced; both effects 
[... 12 more lines not kept]
```

**Agent**

The reproduction attempt on Poppenk & Norman (2017) is finished: of 31 claims, 13 are reproduced, 5 partially reproduced, 2 not reproduced and 11 blocked. The final clean run passed with 0 errors. The record, entry and handover folder are written, and nothing is committed.

## 1. Outcome per claim

BSR is the paper's bootstrap ratio; above 1.96 in size counts as significant.

| Claim | Outcome | Here (paper) |
|---|---|---|
| fig2a-localizer-accuracy-at-goal | reproduced | BSR 0.83 (0.83) |
| fig2b-phase5-accuracy-at-goal | reproduced | 1.64 (1.52); 2.27 if trials without a response are left out |
| fig2a-localizer-one-target-more-accurate | reproduced | 3.25 (3.31) |
| fig2b-phase5-one-target-more-accurate | reproduced, `assumed` | 6.35 (6.28); 7.05 with trials pooled |
| phase5-one-target-faster | partially reproduced | -1.98 (-2.41) |
| localizer-rt-load-no-difference | reproduced | -1.48 (-1.03) |
| fig2-cue-lure-accuracy-no-difference | reproduced | -0.29, 1.27, -0.30 (-0.28, 1.26, -0.30) |
| cue-lure-rt-no-difference | reproduced | 0.41, 0.67, -0.38 (0.73, 0.78, -0.88) |
| classifier-above-chance | partially reproduced | accuracy 0.65, BSR 7.10 (0.58, 3.18) |
| classifier-insensitive-to-load-on-lures | reproduced | 0.05 (1.14); 2.15 in the onset-normalized variant |
| fig3b-classifier-load | not reproduced, `seed_sensitive` | 1.17 (2.05); at most 1.72 over 24 readings |
| fig3b-classifier-lures-lower | partially reproduced, `seed_sensitive` | -4.72, -4.14 (-3.95, -4.48) |
| classifier-trialwise-normality | partially reproduced | mean p 0.44, 0.52 (0.48, 0.37) |
| fig4b-accuracy-reactivated-not-lower | reproduced | -0.42, -0.67 (-1.47, -0.95) |
| fig4b-accuracy-load-no-difference | reproduced | 0.35 (-0.29) |
| fig4c-reactivated-slower | reproduced | 2.50, 2.60 (2.51, 2.62) |
| fig4c-rt-load-no-difference | reproduced | 0.37 (0.38) |
| fig4d-classifier-five-targets-reduced | not reproduced | -0.95 (-2.58) |
| fig4d-classifier-other-no-difference | reproduced | 0.44, -0.25 (-1.47, -0.72) |
| fig4-weakening-greatest-five-targets | partially reproduced | response time and classifier evidence agree, accuracy does not |
| staircase-dot-velocity, trials-to-criterion | blocked, data missing | no data from Phases 1 and 2 |
| 9 visualization claims | blocked, data missing | no ratings in the dataset |

**The Phase 5 load result (`fig3b-classifier-load`) is fragile, and its outcome changed during this attempt.**
- Two earlier full runs, with registration at 2 mm and no fixed seed, gave "reproduced".
- I then fixed the registration seeds so results repeat, and moved to 3 mm so that five seeds fit the time. I decided both before seeing their full results.
- Under the claim's own seed the claim is not reproduced. One of the four other seeds would give "reproduced".
- The direction agrees with the paper in all 24 readings. The record says all of this.

## 2. Dataset, assumptions and questions

**Dataset**
- 23 of the 184 image files cannot be decompressed, because every byte 0x20 is missing. This leaves 21 participants for the classifier and 20 in Phase 6.
- There are no visualization ratings, no data from Phases 1 and 2, no README and no description of the events columns.
- Memory-test response times switch from milliseconds to microseconds above 2.5 s (74 of 1,245).
- The sidecars and headers of three of the four tasks give a repetition time of 1 s; it is 2 s.
- Event onsets mark the dot probe or the picture choice, not the word or the trial.
- Answers after 2.5 s are scored in `acc`. The paper's Phase 6 accuracy ratios appear only when those answers count as wrong.
- The BOLD files have been resampled without saying so, and two Phase 6 runs hold 334 volumes in place of 335.
- The paper prints two values for the same accuracy test, 3.11 and 3.18.

**Assumptions**
- Phase 5 accuracy with 5 targets is the mean of the cue and lure conditions. I adopted this after seeing the pooled result, and the record says so.
- The recall mask uses fsaverage labels registered to each participant, not FreeSurfer v5.1. For two participants it comes from the EPI alone. Masks from different seeds overlap only in part (Dice as low as 0.36).

**Questions for the paper's authors**
- How were voxels scaled, which labels made the recall mask, and which volume is TR 0?
- Is 5-target accuracy the mean of the two conditions?
- Was the median response time taken within each run?
- Were answers after 2.5 s counted as wrong for accuracy but kept for response times?

**Questions for a reader:** none.

## 3. Where the protocol was unclear, wrong or missing

1. **Randomness outside a claim's test.** The seed rule is per claim, but one registration serves eight claims. I used the seed of `classifier-above-chance` with the five offsets, each paired with the matching bootstrap seed.
2. **Libraries that ignore their seed.** The protocol does not ask for a repeat-run check. ANTsPy 0.6.3 ignores its `random_seed` argument, so I used its deterministic setting and confirmed that repeats are identical.
3. **`measured` when no reading matches.** The rule covers only several matches. I recorded the first reading listed for the load, lure, normality and Phase 6 classifier claims, and the closest one for `phase5-one-target-faster`.
4. **`measured` for claims of absence.** They have no expected value, so I left it out and put the numbers in the notes.
5. **"The reading that best matches the paper's accuracy".** This choice, set by the claims file, changes with the seed because the readings are nearly tied. I chose it separately under each seed.
6. **An assumption adopted after seeing results.** The protocol does not address this. I set `assumed: true` and stated the order of events.
7. **Damaged files.** No rule says how to treat participants whose files cannot be read. I kept every participant with a readable localizer and recorded the damage as `format_error`.
8. **Runtime and conclusions live in the hashed entry.** Correcting `runtime_minutes` or a sentence forces a full rerun. I wrote the conclusions from a cached run and confirmed that the clean run gave the same numbers.

## 4. Runtime and failures

- **Final run:** 2,799 s (47 minutes). `entry.yaml` says 42, because correcting it would have needed another full run, past the hard stop.
- **Failed or dropped:** one registration method was abandoned after 44 minutes on a test. A second, brain-only registration pass gave no clear gain and was not used.
- **Time:** analysis ended before 07:35 UTC, but the clean run finished at 07:42, and the record and handover at 07:43.

## End of run

89 turns, 242 minutes, $8.75 at API prices, result: success.
