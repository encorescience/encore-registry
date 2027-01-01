# stephan-otto-2017 · author · run 52821951747

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper docs entries entries/fouke-2025 tools; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/stephan-otto-2017.yaml; cat docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (52.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cca7b5f-8c1f-416d-b81c-2db0dc7f7bf5/tool-results/bigxiyq1r.txt

Preview (first 2KB):
# Claims for Stephan-Otto et al. (2017), PLoS ONE, "Visual Imagery and False Memory for Pictures:
# A Functional Magnetic Resonance Imaging Study in Healthy Participants",
# doi:10.1371/journal.pone.0169551. Its data are in OpenNeuro ds000203.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the full text as served by PubMed Central (PMC5207728, JATS XML flattened to text under
# paper/), main text, Methods, Tables 1 to 5 and the legends. No PDF was supplied. The supplement is
# two figures (S1 Fig and S2 Fig, activity for each trial type at encoding and at recall). Their
# images were not supplied, only their legends, which state no finding, so no claim is made from
# them. The text gives only the title of the Figure 1 legend; the numbers of Figure 1 are in Table 2.
# The bold type the tables use for peak-level significance is lost in the text and is not used.
#
# Code: the paper links none. It names SPM8 under MATLAB 2009a, and Presentation for the stimuli.
# The text supplied has no data availability statement and names no dataset version.
# Of the dataset, only its record in targets/openneuro.json was read (title, and the counts and
[... 12 more lines not kept]
```

```
<persisted-output>
Output too large (60.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cca7b5f-8c1f-416d-b81c-2db0dc7f7bf5/tool-results/b4zupmmll.txt

Preview (first 2KB):
Wed Dec 30 19:34:09 UTC 2026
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
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/design.md; nproc; free -g; df -h .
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
[... 444 more lines not kept]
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
 "file_path": "claims/stephan-otto-2017.yaml",
 "allow_large": true
}
```

```
1	# Claims for Stephan-Otto et al. (2017), PLoS ONE, "Visual Imagery and False Memory for Pictures:
2	# A Functional Magnetic Resonance Imaging Study in Healthy Participants",
3	# doi:10.1371/journal.pone.0169551. Its data are in OpenNeuro ds000203.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the full text as served by PubMed Central (PMC5207728, JATS XML flattened to text under
8	# paper/), main text, Methods, Tables 1 to 5 and the legends. No PDF was supplied. The supplement is
9	# two figures (S1 Fig and S2 Fig, activity for each trial type at encoding and at recall). Their
10	# images were not supplied, only their legends, which state no finding, so no claim is made from
11	# them. The text gives only the title of the Figure 1 legend; the numbers of Figure 1 are in Table 2.
12	# The bold type the tables use for peak-level significance is lost in the text and is not used.
13	#
14	# Code: the paper links none. It names SPM8 under MATLAB 2009a, and Presentation for the stimuli.
15	# The text supplied has no data availability statement and names no dataset version.
16	# Of the dataset, only its record in targets/openneuro.json was read (title, and the counts and
17	# names of files: 26 subjects, two functional runs each). No data file was opened.
18	#
19	# DATA THE PAPER USED (Methods)
20	# - 26 healthy participants (10 female, age mean 37.3, sd 9.1), with education level and verbal IQ
[... 772 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls -R paper | head; ls entries/fouke-2025 tools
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
[... 121 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0169551.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request
q='{ snapshot(datasetId: "ds000203", tag: "00001") { description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
s=json.load(urllib.request.urlopen(r))["data"]["snapshot"]
print(s["description"],len(s["files"]))
fs=[f for f in s["files"] if f["urls"]]
for f in fs:
    if "/" not in f["filename"] or "sub-01/" in f["filename"] or "sub-02/" in f["filename"]: print(f["filename"],f["size"],f["annexed"],f["id"],f["urls"][0])
for f in fs:
    if "/" not in f["filename"]:
        print("=====",f["filename"]); print(urllib.request.urlopen(f["urls"][0]).read().decode()[:5000])
q='{ dataset(id: "ds000203") { snapshots { tag created } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
print(urllib.request.urlopen(r).read().decode())
E
python3 $TMPDIR/ls.py; cat papers/datasets/stephan-otto-2017.yaml; ls questions | grep steph; ls attempts | grep steph; python3 -V; which uv
```

```
{'Name': 'Visual imagery and false memory for pictures', 'ReferencesAndLinks': ['https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5207728/'], 'HowToAcknowledge': 'This data was obtained from the OpenfMRI database. Its accession number is ds000203'} 301
CHANGES 274 False c4878722e18f8eb90cefd91c09f8c14fd31adfb2 https://openneuro.org/crn/datasets/ds000203/objects/c4878722e18f8eb90cefd91c09f8c14fd31adfb2?filename=CHANGES
README 1881 False a07ba9c9d927467faa437033fe3bfd25bd46371f https://openneuro.org/crn/datasets/ds000203/objects/a07ba9c9d927467faa437033fe3bfd25bd46371f?filename=README
dataset_description.json 1022 False dbd4e84a7704fc9269ba4d7228b90a463b8e1265 https://openneuro.org/crn/datasets/ds000203/objects/dbd4e84a7704fc9269ba4d7228b90a463b8e1265?filename=dataset_description.json
.gitattributes 284 False 9033cfb3fffc6cd7fc6678ff17eddba7acb2fcd0 https://openneuro.org/crn/datasets/ds000203/objects/9033cfb3fffc6cd7fc6678ff17eddba7acb2fcd0?filename=.gitattributes
T1w_group.html 283673 True MD5E-s283673--214d7d9ddce918ee517c8a4451b131b6.html https://s3.amazonaws.com/openneuro.org/ds000203/derivatives/mriqc/reports/T1w_group.html?versionId=ZHMPv3SBcnI4QZlFRov9Ee.2ku1DBXL0
bold_group.html 338156 True MD5E-s338156--703cba486eef84e915b28f42b3230c9a.html https://s3.amazonaws.com/openneuro.org/ds000203/derivatives/mriqc/reports/bold_group.html?versionId=jDdcHym2qqbwU6wwoD.DKa7Q1tDw.uyb
participants.json 4050 False 16b4d02761e8d0a03a5379c6a6fbe9e0372ca822 https://openneuro.org/crn/datasets/ds000203/objects/16b4d02761e8d0a03a5379c6a6fbe9e0372ca822?filename=participants.json
participants.tsv 2622 False 5b08923945d24e91652f41138cfdfc2a6e8fe30a https://openneuro.org/crn/datasets/ds000203/objects/5b08923945d24e91652f41138cfdfc2a6e8fe30a?filename=participants.tsv
task-visualimageryfalsememory_bold.json 659 False 12a84dd7b7247c56dd0746ca39e02d1ec2c2aec5 https://openneuro.org/crn/datasets/ds000203/objects/12a84dd7b7247c56dd0746ca39e02d1ec2c2aec5?filename=task-visualimageryfalsememory_bo
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md attempts/fouke-2025-01.yaml; sed -n 1,60p entries/fouke-2025/omr.py; python3 - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'])
for c in nb['cells'][:12]: print('##',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:2500])
E
```

```
<persisted-output>
Output too large (56.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cca7b5f-8c1f-416d-b81c-2db0dc7f7bf5/tool-results/bg98fcd4t.txt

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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cca7b5f-8c1f-416d-b81c-2db0dc7f7bf5/tool-results/bg98fcd4t.txt",
 "allow_large": true
}
```

```
1	schema_version: 1
2	name: fouke-2025
3	type: reproduction
4	title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
5	description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
6	  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
7	  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
8	  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
9	  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
10	license: Apache-2.0
11	notebooks:
12	- path: reproduce_fouke_2025.ipynb
13	  title: Reproducing Fouke et al. (2025) from dandiset 001453
14	  runtime_minutes: 6
15	helpers:
16	- omr.py
17	related:
18	- id: dandi:001453/0.250518.1950
19	  relation: uses_data
20	- id: doi:10.1016/j.cub.2025.04.027
[... 980 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/sv.py <<'E'
import json,urllib.request,time
def get(u,n=8):
    for i in range(n):
        try: return urllib.request.urlopen(u,timeout=60).read()
        except Exception as e:
            print('retry',e); time.sleep(3*i+1)
q='{ snapshot(datasetId: "ds000203", tag: "00001") { files(recursive: true) { filename size annexed id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
fs=json.loads(get(r))["data"]["snapshot"]["files"]
F={f["filename"]:f for f in fs if f["urls"]}
for n in F:
    if "/" not in n and not n.endswith("html"): print("=====",n); print((get(F[n]["urls"][0]) or b'FAIL').decode())
from collections import Counter
print(Counter(n.split('_',1)[-1] if n.startswith('sub') else n for n in F))
for n in ["sub-02/func/sub-02_task-visualimageryfalsememory_run-01_events.tsv","sub-02/func/sub-02_task-visualimageryfalsememory_run-02_events.tsv"]:
    print((get(F[n]["urls"][0]) or b'').decode())
print([ (f["filename"],f["size"]) for f in fs if 'bold.nii' in f["filename"]])
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":'{ dataset(id: "ds000203") { snapshots { tag created } } }'}).encode(),{"Content-Type":"application/json"})
print(get(r))
E
python3 $TMPDIR/sv.py
```

```
<persisted-output>
Output too large (29.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cca7b5f-8c1f-416d-b81c-2db0dc7f7bf5/tool-results/bvt1im91t.txt

Preview (first 2KB):
===== CHANGES
Revision history for ds000203

1.0.2 2017-08-27

  - Added anatomical data
  - Reran mriqc
  - Fixed bugs in several top-level metadata files

1.0.1 2016-10-17

  - Fixed events files, which were all identical to one another in R1.0.0

1.0.0 2016-07-17

  - Initial release
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/.gitattributes/,$p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cca7b5f-8c1f-416d-b81c-2db0dc7f7bf5/tool-results/bvt1im91t.txt | head -c 28000
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: This Bash command contains multiple operations. The following part requires approval: sed -n '/.gitattributes/,$p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cca7b5f-8c1f-416d-b81c-2db0dc7f7bf5/tool-results/bvt1im91t.txt
```

**Agent calls Bash**

```bash
date -u; for u in https://raw.githubusercontent.com/OpenNeuroDatasets/ds000203/00001/README "https://openneuro.org/crn/datasets/ds000203/snapshots/00001/files/README" "https://openneuro.org/crn/datasets/ds000203/objects/a07ba9c9d927467faa437033fe3bfd25bd46371f"; do echo "== $u"; curl -sL -m 30 "$u" | tee $TMPDIR/readme.txt | head -c 2500; git hash-object $TMPDIR/readme.txt; done; python3 -c "import nibabel, numpy, scipy" ; ls ~/.cache/uv 2>/dev/null | head; sed -n 1,80p tools/entry.py
```

```
Wed Dec 30 19:36:10 UTC 2026
== https://raw.githubusercontent.com/OpenNeuroDatasets/ds000203/00001/README
This dataset was obtained from the OpenfMRI project (http://www.openfmri.org).
Accession #: ds000203
Description: Visual Imagery and False Memory task

Please cite the following references if you use these data:

Stephan-Otto C, Siddi S, Senior C, Mu�oz-Samons D, Ochoa S, S�nchez Laforga AM, Br�bion G (Visual imagery and false memory for pictures: a Functional Magnetic Resonance Imaging study in healthy participants. doi: 10.1371/journal.pone.0169551


Release history:
6/2/2016: initial release

This dataset is made available under the Public Domain Dedication and License 
v1.0, whose full text can be found at http://www.opendatacommons.org/licenses/pddl/1.0/. 
We hope that all users will follow the ODC Attribution/Share-Alike 
Community Norms (http://www.opendatacommons.org/norms/odc-by-sa/); 
in particular, while not legally required, we hope that all users 
of the data will acknowledge the OpenfMRI project and NSF Grant 
[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/meta.py <<'E'
import json,urllib.request,time,io,sys
from concurrent.futures import ThreadPoolExecutor
def get(u,n=6):
    for i in range(n):
        try: return urllib.request.urlopen(u,timeout=60).read()
        except Exception as e: time.sleep(i+1)
q='{ snapshot(datasetId: "ds000203", tag: "00001") { files(recursive: true) { filename size annexed id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
fs=json.loads(get(r))["data"]["snapshot"]["files"]
F={f["filename"]:f for f in fs if f["urls"]}
for n in ["participants.json","participants.tsv","task-visualimageryfalsememory_bold.json"]:
    print("=====",n); print((get(F[n]["urls"][0]) or b'FAIL').decode())
ev=[n for n in F if n.endswith("events.tsv")]
with ThreadPoolExecutor(12) as ex: T=dict(zip(ev,ex.map(lambda n:get(F[n]["urls"][0]),ev)))
json.dump({k:(v or b'').decode() for k,v in T.items()},open(sys.argv[1],'w'))
print("missing",[k for k,v in T.items() if not v], len(ev))
print([n for n in F if n not in T and 'mriqc' not in n and not n.startswith('sub')])
print("subs without files",[ (s,[k for k in ('run-01_bold','run-02_bold','run-01_events','run-02_events','T1w') if not any(s+'/' in n and k in n and 'deriv' not in n for n in F)]) for s in sorted({n.split('/')[0] for n in F if n.startswith('sub')})])
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":'{ dataset(id: "ds000203") { snapshots { tag created } } }'}).encode(),{"Content-Type":"application/json"})
print(get(r))
E
python3 $TMPDIR/dev/meta.py $TMPDIR/dev/ev.json
python3 - <<E
import json
T=json.load(open("$TMPDIR/dev/ev.json"))
for n in sorted(T)[2:4]: print(n); print(T[n][:900])
for n in sorted(T): 
    L=T[n].strip().split('\n'); print(n[-60:],len(L)-1,L[0].split('\t'),L[1].split('\t'),L[-1].split('\t'))
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && uv venv -q v --python 3.13 && uv pip install -q --python v/bin/python numpy scipy pandas nibabel matplotlib statsmodels nilearn fsspec aiohttp requests 2>&1 | tail -3; v/bin/python -c "import nilearn;print(nilearn.__version__)"; uv pip download antspyx 2>&1 | tail -1; v/bin/python - <<'E'
import urllib.request,re
for u in ["https://pypi.org/pypi/antspyx/json","https://pypi.org/pypi/dipy/json","https://pypi.org/pypi/spm-python/json","https://pypi.org/pypi/templateflow/json","https://pypi.org/pypi/SimpleITK/json"]:
    try:
        import json; d=json.load(urllib.request.urlopen(u)); print(u,d['info']['version'],[x['filename'] for x in d['urls'] if 'manylinux' in x['filename'] and 'x86_64' in x['filename']][-3:])
    except Exception as e: print(u,e)
E
```

```
===== participants.json
{
    "Age":{
        "LongName":"Age"
    },
    "Sex":{
        "LongName":"Sex",
        "Description":"Sex of participants",
        "Levels":{
            "1": "male",
            "2": "female"
        }
    },
    "Education":{
        "LongName":"Education level",
        "Description":"Education level, self­rated by participant",
        "Levels":{
            "1": "no studies",
            "2": "uncompleted primary studies",
            "3": "completed primary studies",
[... 284 more lines not kept]
```

```
0.14.1
For more information, try '--help'.
https://pypi.org/pypi/antspyx/json 0.6.3 ['antspyx-0.6.3-cp313-cp313-manylinux_2_17_x86_64.manylinux2014_x86_64.whl', 'antspyx-0.6.3-cp38-cp38-manylinux_2_17_x86_64.manylinux2014_x86_64.whl', 'antspyx-0.6.3-cp39-cp39-manylinux_2_17_x86_64.manylinux2014_x86_64.whl']
https://pypi.org/pypi/dipy/json 1.12.1 ['dipy-1.12.1-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl', 'dipy-1.12.1-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl', 'dipy-1.12.1-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl']
https://pypi.org/pypi/spm-python/json 26.10.1 []
https://pypi.org/pypi/templateflow/json 26.0.0 []
https://pypi.org/pypi/SimpleITK/json 2.6.0 ['simpleitk-2.6.0-cp311-abi3-manylinux_2_28_x86_64.whl', 'simpleitk-2.6.0-cp314-cp314t-manylinux_2_28_x86_64.whl', 'simpleitk-2.6.0-cp315-cp315t-manylinux_2_28_x86_64.whl']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > hdr.py <<'E'
import json,urllib.request,time,io,sys,zlib,re
from concurrent.futures import ThreadPoolExecutor
import nibabel as nib, numpy as np, pandas as pd
sys.path.insert(0,'.')
q='{ snapshot(datasetId: "ds000203", tag: "00001") { files(recursive: true) { filename size annexed id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
F={f["filename"]:f for f in json.loads(urllib.request.urlopen(r).read())["data"]["snapshot"]["files"] if f["urls"]}
json.dump(F,open('F.json','w'))
def hdr(n):
    rq=urllib.request.Request(F[n]["urls"][0],headers={"Range":"bytes=0-3000"})
    b=zlib.decompressobj(31).decompress(urllib.request.urlopen(rq,timeout=60).read())
    return nib.Nifti1Header.from_fileobj(io.BytesIO(b[:348]),check=False)
N=sorted(n for n in F if n.endswith('.nii.gz'))
with ThreadPoolExecutor(12) as ex: H=dict(zip(N,ex.map(hdr,N)))
for n in N:
    h=H[n]; a=h.get_best_affine()
    print(n.split('/')[-1][:6],n.split('_')[-1][:4],re.findall('run-..',n),h.get_data_shape(),h.get_data_dtype(),np.round(h['pixdim'][1:5],3),int(h['qform_code']),int(h['sform_code']),nib.aff2axcodes(a),np.round(a[:3,3],1),F[n]['size'],h['descrip'].tobytes()[:30])
ids=[F[n]['id'] for n in N]; print('dup ids',len(ids)-len(set(ids)))
E
v/bin/python hdr.py; cat > beh.py <<'E'
import json,io,pandas as pd,numpy as np,itertools
T=json.load(open('ev.json')); E={}
for k,v in T.items(): E[k.split('/')[0],k.split('run-')[1][:2]]=pd.read_csv(io.StringIO(v),sep='\t')
subs=sorted({k[0] for k in E})
print(pd.DataFrame({k:e.event_type.value_counts() for k,e in E.items()}).fillna(0).astype(int).T.sort_index().to_string())
for r in ('01','02'):
    for a,b in itertools.combinations(subs,2):
        if (E[a,r].event_type==E[b,r].event_type).all(): print('same labels',r,a,b)
for s in subs:
    if (E[s,'01'].event_type==E[s,'02'].event_type).mean()>.6: print('runs alike',s,(E[s,'01'].event_type==E[s,'02'].event_type).mean())
on=np.array([E[s,r].onset for s in subs for r in ('01','02')]); print('onset spread',np.ptp(on,0).max(), np.diff(on.mean(0)).min(),np.diff(on.mean(0)).max(),np.diff(on.mean(0)).mean())
E
v/bin/python beh.py
```

```
sub-01 T1w. [] (359, 448, 100) int16 [0.469 0.469 2.    0.012] 1 1 ('R', 'A', 'S') [ -90.6  -43.9 -103.2] 23111021 b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
sub-01 bold ['run-01'] (64, 64, 26, 267) int16 [3.75 3.75 5.   2.  ] 1 2 ('L', 'A', 'S') [103.3 -86.8 -71.7] 32604277 b'FSL5.0\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
sub-01 bold ['run-02'] (64, 64, 26, 267) int16 [3.75 3.75 5.   2.  ] 1 2 ('L', 'A', 'S') [103.3 -86.8 -71.7] 32675809 b'FSL5.0\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
sub-02 T1w. [] (357, 431, 100) int16 [0.469 0.469 2.    0.012] 1 1 ('R', 'A', 'S') [-87.8 -72.  -83.9] 21282573 b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
sub-02 bold ['run-01'] (64, 64, 26, 267) int16 [3.75 3.75 5.   2.  ] 1 2 ('L', 'A', 'S') [116.8 -69.4 -64.1] 32111697 b'FSL5.0\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
sub-02 bold ['run-02'] (64, 64, 26, 242) int16 [3.75 3.75 5.   2.  ] 1 2 ('L', 'A', 'S') [116.8 -69.6 -64.2] 29105835 b'FSL5.0\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
sub-03 T1w. [] (360, 469, 93) int16 [0.469 0.469 2.    0.012] 1 1 ('R', 'A', 'S') [ -84.1  -75.7 -107.3] 22366141 b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
sub-03 bold ['run-01'] (64, 64, 26, 265) int16 [3.75 3.75 5.   2.  ] 1 2 ('L', 'A', 'S') [121.  -92.  -87.1] 32266823 b'FSL5.0\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
sub-03 bold ['run-02'] (64, 64, 26, 265) int16 [3.75 3.75 5.   2.  ] 1 2 ('L', 'A', 'S') [121.  -92.  -87.2] 32321794 b'FSL5.0\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; for u in "https://www.nitrc.org/frs/?group_id=214" "https://www.nitrc.org/frs/download.php/4841/sri24_spm8.zip" "https://api.github.com/repos/spm/spm8/contents/templates" "https://api.github.com/repos/spm/spm12/contents/toolbox/OldNorm" "https://api.github.com/search/repositories?q=sri24"; do echo "== $u"; curl -sL -m 40 -o o.bin -w "%{http_code} %{size_download} %{content_type}\n" "$u"; head -c 300 o.bin | strings | head -5; done; curl -sL -m 40 "https://www.nitrc.org/frs/?group_id=214" | grep -oE 'download.php/[^"]+' | sort -u | head -40; curl -sL "https://api.github.com/repos/spm/spm12/contents/toolbox/OldNorm" | grep -E '"(name|size|sha)"' | paste - - - ; curl -sL "https://api.github.com/repos/spm/spm8/contents/templates" | grep '"name"'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > qc.py <<'E'
import json,urllib.request,gzip,io,os
os.environ['OMP_NUM_THREADS']='1'
import nibabel as nib,numpy as np
from multiprocessing import Pool
F=json.load(open('F.json'))
def f(a):
    s,r=a; n=f"{s}/func/{s}_task-visualimageryfalsememory_run-{r}_bold.nii.gz"
    im=nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(F[n]['urls'][0],timeout=120).read()))
    d=np.asanyarray(im.dataobj).astype('f4'); m=d.mean(3); mk=m>0.8*m[m>m.mean()/8].mean()
    X=d[mk]; g=X.mean(0); dv=np.sqrt((np.diff(X,axis=1)**2).mean(0))/g.mean()*100
    tsnr=np.median(X[:,10:].mean(1)/X[:,10:].std(1))
    # slice-wise outliers
    return s,r,d.shape[3],int(mk.sum()),round(float(g[10:].mean()),1),np.round(g[:9]/g[10:].mean(),3),round(float(tsnr),1),round(float(np.median(dv)),2),round(float(dv[8:].max()),2),int((dv[8:]>2*np.median(dv)).sum()),round(float(100*g[10:].std()/g[10:].mean()),2)
if __name__=='__main__':
    with Pool(4) as p:
        for x in p.imap(f,[(f'sub-{i:02d}',r) for i in range(1,27) for r in('01','02')]): print(*x)
E
time v/bin/python qc.py; date -u
```

```
sub-01 01 267 22981 1263.3 [1.002 1.002 1.003 1.002 1.002 1.001 1.001 1.002 1.002] 69.7 1.26 2.32 0 0.26
sub-01 02 267 23218 1253.5 [0.999 1.    1.002 1.003 1.004 1.003 1.004 1.004 1.005] 105.7 1.37 2.1 0 0.33
sub-02 01 267 19134 1463.3 [1.001 1.    1.001 1.001 1.    0.999 1.001 1.    0.998] 110.5 1.72 4.0 1 0.16
sub-02 02 242 18937 1432.7 [1.01  1.012 1.011 1.01  1.006 1.007 1.008 1.007 1.009] 81.4 1.9 2.88 0 0.31
sub-03 01 265 21172 1207.3 [0.998 0.998 0.997 0.995 0.996 0.996 0.996 0.998 0.999] 72.8 1.63 2.58 0 0.19
sub-03 02 265 21360 1200.7 [0.997 0.999 1.002 1.001 1.    1.001 0.999 1.002 1.004] 107.2 1.71 4.05 2 0.24
sub-04 01 267 16839 1430.3 [1.003 1.007 1.007 1.005 1.003 1.003 1.003 1.003 1.002] 117.9 1.49 2.03 0 0.23
sub-04 02 265 16690 1412.1 [1.001 0.999 1.001 1.002 1.    1.    1.001 1.002 1.002] 107.2 1.43 2.39 0 0.25
sub-05 01 267 20847 1251.2 [1.001 1.001 1.002 1.003 1.002 1.002 1.003 1.004 1.004] 98.0 1.4 5.6 7 0.24
sub-05 02 265 20377 1261.0 [1.001 0.999 0.999 1.    1.    1.    0.999 0.999 0.999] 76.7 1.41 7.42 8 0.2
sub-06 01 267 22282 1080.7 [1.009 1.006 1.008 1.005 1.003 1.004 1.005 1.004 1.004] 54.4 2.06 4.22 1 0.47
sub-06 02 265 22687 1069.6 [1.011 1.004 0.99  0.945 0.974 0.981 1.    1.007 1.009] 47.1 2.33 5.47 2 1.12
sub-07 01 267 21304 1249.7 [0.997 0.998 0.998 0.996 0.996 0.997 0.996 0.996 0.999] 91.0 1.64 2.25 0 0.2
sub-07 02 265 21105 1240.2 [0.996 0.991 0.989 0.99  0.991 0.992 0.993 0.995 0.997] 56.2 1.76 3.07 0 0.18
sub-08 01 267 18489 1490.2 [1.003 1.005 1.006 1.004 1.005 1.005 1.002 1.003 1.004] 135.0 1.13 2.92 4 0.19
sub-08 02 265 18685 1458.4 [0.996 0.992 0.994 0.994 0.994 0.997 0.998 1.    1.002] 123.7 1.26 3.39 7 0.28
sub-09 01 265 20895 1217.8 [0.999 1.003 1.001 1.003 1.001 1.    1.    1.003 1.   ] 93.0 1.79 3.12 0 0.33
sub-09 02 265 20378 1174.3 [1.039 1.04  1.039 1.044 1.041 1.041 1.041 1.037 1.042] 85.3 1.74 3.15 0 0.73
sub-10 01 267 23570 1192.4 [1.01  1.01  1.011 1.009 1.008 1.009 1.006 1.005 1.006] 86.8 1.84 2.56 0 0.35
sub-1
[... 38 more lines not kept]
```

**Agent**

The first volumes show no saturation, so the dummy scans were already removed. NITRC, which hosts SRI24, serves a bot check that I won't work around, so I'm looking for a public mirror of the atlas.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; curl -sL "https://api.github.com/search/repositories?q=sri24&per_page=50" | grep '"full_name"'; curl -sL "https://api.github.com/orgs/templateflow/repos?per_page=100" | grep -oE '"full_name": "[^"]+"' ; curl -sL "https://api.github.com/orgs/templateflow/repos?per_page=100&page=2" | grep -oE '"full_name": "[^"]+"'; for u in "https://sri24.s3.amazonaws.com/" "https://zenodo.org/api/records?q=sri24&size=20" "https://api.osf.io/v2/nodes/?filter[title]=sri24" "https://api.figshare.com/v2/articles?search_for=sri24" "https://api.datacite.org/dois?query=sri24&page[size]=20"; do echo "== $u"; curl -sgL -m 30 "$u" | grep -oE '"title": ?"[^"]{0,120}"|"key": ?"[^"]{0,100}"|"doi": ?"[^"]+"' | sort -u | head -40; done
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; B=https://raw.githubusercontent.com/spm/spm12/main; for f in toolbox/OldNorm/spm_normalise.m toolbox/OldNorm/spm_affreg.m; do curl -sL $B/$f; done | grep -v '^%' | head -520; curl -sL "https://api.github.com/repos/spm/spm8/commits/main" | grep -m1 '"sha"'; curl -sL "https://api.github.com/repos/spm/spm12/commits/main" | grep -m1 '"sha"'; curl -sL "https://api.github.com/repos/spm/spm8/contents/src" | grep '"name"' | grep -E 'warp|Resels|bwlab|reml'
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent**

The SPM templates are on GitHub and can be pinned to a commit. There is also an R package mirroring SRI24, so I'm checking what it holds.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; for r in muschellij2/sri24 neuroconductor/sri24; do echo "== $r"; curl -sL "https://api.github.com/repos/$r/commits?per_page=1" | grep -m1 '"sha"'; curl -sL "https://api.github.com/repos/$r/git/trees/HEAD?recursive=1" | grep -E '"(path|size)"' ; curl -sL "https://raw.githubusercontent.com/$r/HEAD/DESCRIPTION"; curl -sL "https://raw.githubusercontent.com/$r/HEAD/README.md" | head -60; done; curl -sL "https://api.github.com/repos/neuroconductor/sri24/releases" | grep -E 'browser_download_url|tag_name'| head
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; B=https://raw.githubusercontent.com/spm/spm12/main; curl -sL https://raw.githubusercontent.com/spm/spm8/main/src/spm_brainwarp.c | sed -n '/mrqcof/,$p' | head -330; for f in spm_smoothto8bit.m spm_affine_priors.m; do echo "%%%% $f"; curl -sL $B/$f | grep -v '^%'; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; B=https://raw.githubusercontent.com/spm/spm8/main; for f in spm_est_smoothness.m spm_P_RF.m spm_uc_RF.m spm_reml.m spm_hrf.m spm_Ce.m; do echo "%%%% $f"; curl -sL $B/$f | grep -vE '^ *%' | grep -v '^\s*$'; done; curl -sL $B/spm_spm.m | sed -n '/Hsqr/,/Proportion/p' | grep -vE '^ *%[-_=]*$' | head -150
```

Result: the fetched text is not kept.

```
%%%% spm_est_smoothness.m
function [FWHM,VRpv,R] = spm_est_smoothness(V,VM,ndf)
if nargin > 3
    spm('alert!', 'spm_est_smoothness: Wrong number of arguments');
    return;
end
if nargin < 1
    V   = spm_select(inf, '^ResI.*\.img$', 'Select residual images');
end
if nargin < 2
    VM  = spm_select(1, '^mask\.img$', 'Select mask image');
end
if nargin < 3, ndf = [NaN NaN]; end
if length(ndf) ~= 2
    error('ndf argument must be of length 2 ([n df])')
end
if ~isstruct(V)
    V  = spm_vol(V);
end
if ~isstruct(VM)
[... 489 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/stephan-otto-2017; cat > entries/stephan-otto-2017/spmlike.py <<'E'
"""A NumPy port of the parts of SPM8 that Stephan-Otto et al. (2017) name in their Methods.

The paper analysed its images with SPM8 under MATLAB 2009a, which cannot be installed from a Python
lock file. The functions here follow the published SPM source (GitHub spm/spm8 at commit
SPM8_COMMIT, and spm/spm12, folder toolbox/OldNorm, at commit SPM12_COMMIT for the "old" normalise
that SPM8 used). Each docstring names the SPM function it follows and says where it differs.
Parameters are SPM8's defaults unless the paper gives another value.

Coordinates: voxel indices are 0-based here, affines are NIfTI affines (voxel to mm).
"""

from __future__ import annotations

import numpy as np
from scipy import linalg, ndimage, special, stats

SPM8_COMMIT = "29d67c03ecd49bac7daca905c734aacc15dadc78"
SPM12_COMMIT = "03ac9473cad402407b6472228377c0167fdc54b8"
FWHM = np.sqrt(8 * np.log(2))


# ---------------------------------------------------------------------------------------------
# Images
# ---------------------------------------------------------------------------------------------
def voxel_sizes(affine):
    return np.sqrt((affine[:3, :3] ** 2).sum(0))


def spm_global(volume):
    """spm_global: mean of the voxels above one eighth of the image mean."""
    return volume[volume > volume.mean() / 8].mean()


def smooth(volume, fwhm_mm, affine):
    """Gaussian smoothing with zeros outside the image, as spm_smooth."""
    sigma = fwhm_mm / FWHM / voxel_sizes(affine)
    return ndimage.gaussian_filter(volume, sigma, mode="constant", truncate=3.5)


def apply(affine, points):
    """points: 3 x N."""
    return affine[:3, :3] @ points + affine[:3, 3:4]


def sample(volume, points, gradient=False):
    """Trilinear interpolation at 3 x N voxel positions, with the exact derivatives of the
    interpolant when asked (spm_sample_vol, hold 1). Positions must lie inside the image."""
    dims = np.array(volume.shape)
    base = np.clip(np.floor(points).astype(np.int64), 0, (dims - 2)[:, None])
    fx, fy, fz = points - base
    stride = np.array([dims[1] * dims[2], dims[2], 1])
    index = stride @ base
    flat = volume.ravel()
    v = {(i, j, k): flat[index + i * stride[0] + j * stride[1] + k * stride[2]]
         for i in (0, 1) for j in (0, 1) for k in (0, 1)}
    x = {(j, k): v[0, j, k] + fx * (v[1, j, k] - v[0, j, k]) for j in (0, 1) for k in (0, 1)}
    y0, y1 = x[0, 0] + fy * (x[1, 0] - x[0, 0]), x[0, 1] + fy * (x[1, 1] - x[0, 1])
    value = y0 + fz * (y1 - y0)
    if not gradient:
        return value
    dx = {(j, k): v[1, j, k] - v[0, j, k] for j in (0, 1) for k in (0, 1)}
    gx0, gx1 = dx[0, 0] + fy * (dx[1, 0] - dx[0, 0]), dx[0, 1] + fy * (dx[1, 1] - dx[0, 1])
    gy0, gy1 = x[1, 0] - x[0, 0], x[1, 1] - x[0, 1]
    return value, np.stack([gx0 + fz * (gx1 - gx0), gy0 + fz * (gy1 - gy0), y1 - y0])


def inside(points, shape):
    top = np.array(shape)[:, None] - 1
    return ((points >= 0) & (points <= top)).all(0)


def spm_matrix(p):
    """spm_matrix: translations, rotations (pitch, roll, yaw), zooms, shears."""
    p = np.concatenate([p, [0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0][len(p):]])
    t = np.eye(4); t[:3, 3] = p[:3]
    c, s = np.cos(p[3:6]), np.sin(p[3:6])
    r1 = np.array([[1, 0, 0, 0], [0, c[0], s[0], 0], [0, -s[0], c[0], 0], [0, 0, 0, 1.0]])
    r2 = np.array([[c[1], 0, s[1], 0], [0, 1, 0, 0], [-s[1], 0, c[1], 0], [0, 0, 0, 1.0]])
    r3 = np.array([[c[2], s[2], 0, 0], [-s[2], c[2], 0, 0], [0, 0, 1, 0], [0, 0, 0, 1.0]])
    z = np.diag([*p[6:9], 1.0])
    h = np.eye(4); h[0, 1], h[0, 2], h[1, 2] = p[9:12]
    return t @ r1 @ r2 @ r3 @ z @ h


# ---------------------------------------------------------------------------------------------
# Realignment (spm_realign, registering every volume to the first)
# ---------------------------------------------------------------------------------------------
def realign(data, affine, sep=4.0, fwhm=5.0, max_iter=64):
    """Six rigid-body parameters per volume (mm, radians), and the volume-to-first transforms.

    Follows spm_realign without the second pass to the mean, as the paper aligned to the first
    image: 5 mm smoothing, points every 4 mm, Gauss-Newton with an intensity scale. Differences:
    linear interpolation in place of quadratic B-splines, points limited to the head (above one
    eighth-mean threshold) in place of SPM's pruning to 90% quality, and each volume starts from the
    estimate of the one before it."""
    shape = data.shape[:3]
    first = smooth(data[..., 0].astype(np.float32), fwhm, affine)
    step = sep / voxel_sizes(affine)
    axes = [np.arange(0.5, n - 1.5, s) for n, s in zip(shape, step)]
    grid = np.stack(np.meshgrid(*axes, indexing="ij")).reshape(3, -1)
    value, grad = sample(first, grid, gradient=True)
    keep = value > 0.8 * spm_global(first) * 0.5
    grid, value, grad = grid[:, keep], value[keep], grad[:, keep]
    inverse = np.linalg.inv(affine)
    mm = apply(affine, grid)

    def moved(p, m=mm):
        return apply(inverse, apply(spm_matrix(p), m))

    eps, design = 1e-4, np.empty((grid.shape[1], 7))
    base = moved(np.zeros(6))
    for i in range(6):
        p = np.zeros(6); p[i] = eps
        design[:, i] = -(((moved(p) - base) / eps) * grad).sum(0)
    design[:, 6] = value
    params, current = np.zeros((data.shape[3], 6)), np.eye(4)
    for t in range(1, data.shape[3]):
        vol = smooth(data[..., t].astype(np.float32), fwhm, affine)
        previous, scale = np.inf, 1.0
        for _ in range(max_iter):
            points = apply(inverse, apply(current, mm))
            ok = inside(points, shape)
            f = sample(vol, points[:, ok])
            a, b = design[ok], value[ok] * scale - f
            # f(current o d) ~ scale * first(d^-1): solve for the small motion d and the scale
            solution = np.linalg.solve(a.T @ a, a.T @ (f - 0 * b))
            scale = solution[6]
            d = solution[:6] / scale
            residual = ((f - a @ solution) ** 2).mean() / scale ** 2
            current = current @ np.linalg.inv(spm_matrix(-d)) if False else current @ spm_matrix(d)
            if abs(previous - residual) < 1e-6 * previous and np.abs(d).max() < 1e-3:
                break
            previous = residual
        params[t] = rigid_parameters(current)
    return params


def rigid_parameters(m):
    """spm_imatrix for a rigid-body matrix."""
    r = m[:3, :3]
    ry = np.arcsin(np.clip(r[0, 2], -1, 1))
    c = np.cos(ry)
    rx = np.arctan2(r[1, 2] / c, r[2, 2] / c)
    rz = np.arctan2(r[0, 1] / c, r[0, 0] / c)
    return np.array([*m[:3, 3], rx, ry, rz])


# ---------------------------------------------------------------------------------------------
# Spatial normalisation (spm_normalise: spm_affreg, then the DCT warps of spm_brainwarp)
# ---------------------------------------------------------------------------------------------
_MNI_MU = np.array([0.0667, 0.0039, 0.0008, 0.0333, 0.0071, 0.1071])   # spm_affine_priors, 'mni'
_MNI_ISIG = 1e4 * np.array([
    [0.0902, -0.0345, -0.0106, -0.0025, -0.0005, -0.0163],
    [-0.0345, 0.7901, 0.3883, 0.0041, -0.0103, -0.0116],
    [-0.0106, 0.3883, 2.2599, 0.0113, 0.0396, -0.0060],
    [-0.0025, 0.0041, 0.0113, 0.0925, 0.0471, -0.0440],
    [-0.0005, -0.0103, 0.0396, 0.0471, 0.2964, -0.0062],
    [-0.0163, -0.0116, -0.0060, -0.0440, -0.0062, 0.1144]])


def _penalty_terms(m):
    """Value-free first and second derivatives of the affine prior (spm_affreg, reg)."""
    def log_strain(q):
        t = (spm_matrix(np.concatenate([np.zeros(6), q])) @ m)[:3, :3]
        w, v = np.linalg.eigh(t.T @ t)
        s = 0.5 * (v * np.log(w)) @ v.T
        return np.array([s[0, 0], s[1, 0], s[2, 0], s[1, 1], s[2, 1], s[2, 2]]) - _MNI_MU
    q0, eps = np.array([1, 1, 1, 0, 0, 0.0]), 1e-5
    e = log_strain(q0)
    jac = np.stack([(log_strain(q0 + eps * np.eye(6)[i]) - e) / eps for i in range(6)], 1)
    return 2 * jac.T @ _MNI_ISIG @ e, 2 * jac.T @ _MNI_ISIG @ jac


def affine_register(template, t_aff, source, s_aff, m, scale=1.0, sep=8.0, seed=0):
    """spm_affreg for one template: M maps source mm to template mm. The symmetric least-squares
    cost (template to source and back), the smoothness-corrected variance, and the 'mni' prior are
    SPM's; the prior's second derivative uses the Gauss-Newton approximation."""
    rng = np.random.default_rng(seed)

    def grid(shape, affine):
        step = sep / voxel_sizes(affine)
        g = np.stack(np.meshgrid(*[np.arange(0, n - 1.5, s) for n, s in zip(shape, step)], indexing="ij")).reshape(3, -1)
        return g + rng.random(g.shape) * 0.5        # SPM jitters the points in the same way

    x, y = grid(template.shape, t_aff), grid(source.shape, s_aff)
    g, dg = sample(template, x, True)
    f, df = sample(source, y, True)
    p0 = np.array([0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0.0])

    def derivative(affine_a, inverse):
        """d(voxel position)/d(parameters), as R in spm_affreg."""
        out = []
        for i in range(12):
            p = p0.copy(); p[i] += 1e-4
            step = np.linalg.inv(spm_matrix(p)) if inverse else spm_matrix(p)
            out.append((np.linalg.inv(affine_a) @ step @ affine_a - np.eye(4))[:3] / 1e-4)
        return out

    def rows(points, grad, last, terms):
        cols = [((term[:, :3] @ points + term[:, 3:4]) * grad).sum(0) for term in terms]
        return np.stack([*cols, last], 1)

    width, previous, rounds, estimate = np.full(3, np.inf), np.inf, 0, True
    terms_t = derivative(t_aff, True)
    for _ in range(256):
        full = m @ s_aff
        pos = apply(np.linalg.inv(full) @ t_aff, x)
        ok = inside(pos, source.shape)
        t = sample(source, pos[:, ok])
        a1 = rows(x[:, ok], dg[:, ok], t / scale ** 2, terms_t)
        b1 = g[ok] - t / scale
        back = np.linalg.inv(t_aff) @ full
        pos = apply(back, y)
        ok = inside(pos, template.shape)
        t, dt = sample(template, pos[:, ok], True)
        a2 = rows(y[:, ok], df[:, ok], -t, derivative(full, False))
        b2 = f[ok] - t * scale
        if estimate:
            ds = np.linalg.inv(back[:3, :3]).T @ df[:, ok] - dt * scale
            dss = (ds ** 2).sum(1)
            width = np.minimum(width, (2 * dss / (b2 ** 2).sum()) ** -0.5 * voxel_sizes(t_aff))
            smo = np.prod(np.minimum(2 * sep / np.sqrt(2 * np.pi) / width, 1))
            estimate, rounds = False, rounds + 1
        alpha, beta = a1.T @ a1 + a2.T @ a2, a1.T @ b1 + a2.T @ b2
        n = len(b1) + len(b2)
        ss = (b1 ** 2).sum() + (b2 ** 2).sum()
        sig2 = ss / (n * smo)
        d1, d2 = np.zeros(13), np.zeros((13, 13))
        d1[6:12], d2[6:12, 6:12] = _penalty_terms(m)
        step = np.linalg.solve(alpha / sig2 + d2, beta / sig2 - d1)
        scale -= step[12]
        m = spm_matrix(p0 + step[:12]) @ m
        ss /= n
        if (previous - ss) / previous < 1e-6:
            estimate = True
        previous = ss
        if rounds > 3:
            break
    return m, scale


def dct_basis(n, k, derivative=False):
    """spm_dctmtx."""
    x = np.arange(n)[:, None]
    j = np.arange(k)[None]
    if derivative:
        return -np.sqrt(2 / n) * np.sin(np.pi * (2 * x + 1) * j / (2 * n)) * np.pi * j / n
    c = np.sqrt(2 / n) * np.cos(np.pi * (2 * x + 1) * j / (2 * n))
    c[:, 0] = 1 / np.sqrt(n)
    return c


def normalise(source, s_aff, template, t_aff, fwhm_source=8.0, fwhm_template=0.0, cutoff=25.0, iterations=16, reg=1.0):
    """spm_normalise: returns {Affine, Tr, ...}. Source smoothed by 8 mm, 25 mm DCT cut-off, 16
    iterations, regularisation 1, 'mni' affine prior (SPM8's defaults). The start is a translation
    that matches the centres of mass, in place of setting the origin by hand."""
    f = smooth(source.astype(np.float64), fwhm_source, s_aff)
    f /= spm_global(f)
    g = smooth(template.astype(np.float64), fwhm_template, t_aff) if fwhm_template else template.astype(np.float64)
    g = g / spm_global(g)

    def centre(v, affine):
        w = np.where(v > 0.5, v, 0)
        return apply(affine, np.array(ndimage.center_of_mass(w))[:, None])[:, 0]

    m = np.eye(4)
    m[:3, 3] = centre(g, t_aff) - centre(f, s_aff)
    sep = max(fwhm_source, fwhm_template, voxel_sizes(s_aff).max(), voxel_sizes(t_aff).max())
    m, scale = affine_register(g, t_aff, f, s_aff, m, sep=sep)
    m, scale = affine_register(g, t_aff, f, s_aff, m, scale, sep=sep / 2)
    affine = np.linalg.inv(np.linalg.inv(t_aff) @ m @ s_aff)      # template voxel to source voxel

    vx, dims = voxel_sizes(t_aff), np.array(g.shape)
    k = np.maximum(np.round(dims * vx / cutoff).astype(int), 1)
    step = np.maximum(np.round(sep / vx).astype(int), 1)
    axes = [np.arange(0, n - 1, s) for n, s in zip(dims, step)]
    x = np.stack(np.meshgrid(*axes, indexing="ij")).reshape(3, -1).astype(float)
    gx, dgx = sample(g, x, True)
    basis = [dct_basis(n, kk)[a] for n, kk, a in zip(dims, k, axes)]
    dbasis = [dct_basis(n, kk, True)[a] for n, kk, a in zip(dims, k, axes)]

    def product(bx, by, bz):
        return np.einsum("ia,jb,kc->ijkabc", bx, by, bz).reshape(x.shape[1], -1).astype(np.float32)

    b = product(*basis)
    grads = [product(*[dbasis[j] if j == i else basis[j] for j in range(3)]) for i in range(3)]
    kx, ky, kz = [(np.pi * np.arange(kk) / n / v) ** 2 for kk, n, v in zip(k, dims, vx)]
    kx, ky, kz = np.meshgrid(kx, ky, kz, indexing="ij")
    bend = (kz ** 2 + ky ** 2 + kx ** 2 + 2 * kz * ky + 2 * kz * kx + 2 * ky * kx).ravel() * reg
    nb = b.shape[1]
    prior = np.concatenate([bend * v ** 4 for v in vx] + [np.zeros(4)])
    coef = np.zeros(3 * nb + 4); coef[3 * nb] = 1
    width, variance = 30.0, np.inf
    linear = affine[:3, :3]
    for _ in range(iterations):
        tr = coef[:3 * nb].reshape(3, nb)
        warped = x + tr @ b.T
        pos = apply(affine, warped)
        ok = inside(pos, f.shape) & (pos < np.array(f.shape)[:, None] - 1).all(0)
        fx, dfx = sample(f, pos[:, ok], True)
        dfx = linear.T @ dfx
        p = pos[:, ok]
        gain = coef[3 * nb] + coef[3 * nb + 1:] @ p
        dv = fx - gain * gx[ok]
        # smoothness of the residual, for the effective number of samples (spm_brainwarp.c)
        jac = np.stack([[(i == j) + grads[i][ok] @ tr[j] for j in range(3)] for i in range(3)])
        dr = np.einsum("ijn,jn->in", jac, dfx) - gain * dgx[:, ok]
        ss, n = (dv ** 2).sum(), ok.sum()
        fw = (1 / np.sqrt(2 * (dr ** 2).sum(1) / ss)) * FWHM * vx / np.sqrt(1)
        width = min(width, float(np.mean(fw)))
        factor = np.prod(np.minimum(step * vx / (width * 1.0645), 1))
        var = ss / max(factor * n, 1)
        ratio = variance / var if var > variance else 1.0
        var = variance = min(var, variance)
        a = np.empty((n, 3 * nb + 4), np.float32)
        for i in range(3):
            a[:, i * nb:(i + 1) * nb] = -dfx[i][:, None] * b[ok]
        a[:, 3 * nb] = gx[ok]
        a[:, 3 * nb + 1:] = (gx[ok] * p).T
        alpha = (a.T @ a).astype(np.float64) / var
        beta = (a.T @ dv.astype(np.float32)).astype(np.float64) / var
        coef = linalg.solve(alpha + np.diag(prior * ratio), alpha @ coef + beta, assume_a="pos")
    tr = coef[:3 * nb].reshape(3, *k)
    final = float(np.corrcoef(fx, gain * gx[ok])[0, 1])
    return {"affine": affine, "tr": tr, "k": k, "dims": dims, "t_aff": t_aff, "correlation": final}


def _dct_at(position, n, k):
    """The DCT basis at any voxel position, so the warp can be read between template voxels."""
    j = np.arange(k)[None]
    c = np.sqrt(2 / n) * np.cos(np.pi * (2 * position[:, None] + 1) * j / (2 * n))
    c[:, 0] = 1 / np.sqrt(n)
    return c


def warp_grid(sn, axes_mm):
    """Source voxel positions (3 x nx x ny x nz) of a grid in template mm (spm_write_sn)."""
    inverse = np.linalg.inv(sn["t_aff"])
    if not np.allclose(inverse[:3, :3], np.diag(np.diag(inverse[:3, :3]))):
        raise ValueError("the template's axes must be parallel to the mm axes")
    vox = [inverse[i, i] * np.asarray(a) + inverse[i, 3] for i, a in enumerate(axes_mm)]
    bases = [_dct_at(v, n, k) for v, n, k in zip(vox, sn["dims"], sn["k"])]
    moved = np.einsum("mabc,ia,jb,kc->mijk", sn["tr"], *bases, optimize=True)
    moved += np.stack(np.meshgrid(*vox, indexing="ij"))
    return apply(sn["affine"], moved.reshape(3, -1)).reshape(moved.shape)


# ---------------------------------------------------------------------------------------------
# First level (spm_fMRI_design, spm_spm)
# ---------------------------------------------------------------------------------------------
MICROTIME = 16


def hrf_basis(tr):
    """spm_get_bf, 'hrf (with time derivative)': the canonical HRF and its derivative,
    orthogonalised, at tr / 16."""
    dt = tr / MICROTIME

    def hrf(shift):
        u = np.arange(0, int(32 / dt) + 1) - shift / dt
        h = stats.gamma.pdf(u, 6, scale=1 / dt) - stats.gamma.pdf(u, 16, scale=1 / dt) / 6
        return h / h.sum()

    canonical = hrf(0.0)
    derivative = canonical - hrf(1.0)
    derivative = derivative - canonical * (canonical @ derivative) / (canonical @ canonical)
    return np.stack([canonical, derivative], 1)


def event_regressors(onsets, duration, n_scans, tr):
    """Canonical and derivative columns for one event type, sampled at the start of each scan
    (SPM8's default reference bin, T0 = 1). A zero duration is a one-bin event of height 1/dt, as
    in spm_get_ons."""
    dt = tr / MICROTIME
    pre = 32
    u = np.zeros(n_scans * MICROTIME + pre + 1)
    for onset in np.asarray(onsets, float):
        start = int(round(onset / dt)) + pre
        stop = start + max(int(round(duration / dt)), 1)
        u[max(start, 0):min(stop, len(u))] += 1.0 if duration > 0 else 1 / dt
    basis = hrf_basis(tr)
    return np.stack([np.convolve(u, basis[:, i])[pre:pre + n_scans * MICROTIME:MICROTIME] for i in range(2)], 1)


def highpass_basis(n_scans, tr, cutoff):
    """spm_filter: the discrete cosine set below 1/cutoff, without the constant."""
    order = int(np.fix(2 * n_scans * tr / cutoff + 1))
    return dct_basis(n_scans, order)[:, 1:]


def ar_components(n, a=0.2):
    """spm_Ce for one session: AR(1) with a = 0.2, linearised in a."""
    lag = np.abs(np.subtract.outer(np.arange(n), np.arange(n)))
    def q(v):
        return v ** lag / (1 - v ** 2)
    slope = (q(a + 1e-6) - q(a)) / 1e-6
    return [q(a) - slope * a, q(a) + slope * a]


def reml(yy, x, components, n_samples, iterations=32):
    """spm_reml: covariance components by Fisher scoring. yy is the sample covariance (n x n)
    averaged over n_samples voxels."""
    n = len(yy)
    x = np.linalg.svd(x, full_matrices=False)[0][:, :np.linalg.matrix_rank(x)]
    h = np.array([float(np.any(np.diag(q))) for q in components])
    change = np.inf
    for _ in range(iterations):
        c = sum(hi * q for hi, q in zip(h, components))
        ic = np.linalg.inv(c)
        icx = ic @ x
        p = ic - icx @ np.linalg.inv(x.T @ icx) @ icx.T
        u = np.eye(n) - p @ yy
        pq = [p @ q for q in components]
        grad = np.array([-(a.T * u).sum() * n_samples / 2 for a in pq])
        hess = np.array([[-(a.T * b).sum() * n_samples / 2 for b in pq] for a in pq])
        step = -np.linalg.solve(hess - np.eye(len(h)) * 1e-12, grad)
        while True:                       # keep the covariance positive definite
            trial = sum((hi + s) * q for hi, s, q in zip(h, step, components))
            if np.linalg.eigvalsh(trial)[0] > 0:
                break
            step = step / 2
        h = h + step
        new = float(grad @ step)
        if abs(new) < 1e-1 or abs(change - new) < 1e-9:
            break
        change = new
    v = sum(hi * q for hi, q in zip(h, components))
    return v * n / np.trace(v), h


def whitener(v):
    w, u = np.linalg.eigh(v)
    return (u / np.sqrt(np.maximum(w, 1e-12))) @ u.T


def f_statistic(y, x, null):
    """F over voxels for the columns of x beyond the column space of null; also returns df."""
    def rss(d):
        q = np.linalg.svd(d, full_matrices=False)
        q = q[0][:, q[1] > 1e-10 * q[1][0]]
        return (y ** 2).sum(0) - ((q.T @ y) ** 2).sum(0), q.shape[1]
    full, rank = rss(x)
    reduced, rank0 = rss(null)
    df1, df2 = rank - rank0, len(y) - rank
    return (reduced - full) / df1 / np.maximum(full / df2, 1e-12), df1, df2


def fit_first_level(y, events, confounds, tr, highpass=200.0):
    """y: scans x voxels. events: list of (name, two columns). Returns the canonical beta of each
    event type, after the 200 s filter and pre-whitening with one AR(1) + white noise model per
    run, estimated from the voxels that respond (F for the event regressors, p < 0.001), as
    spm_spm. Also returns the residual variance and the lag-1 correlation of the noise model."""
    n = len(y)
    x_events = np.hstack([c for _, c in events])
    x = np.hstack([x_events, confounds, np.ones((n, 1))])
    k = highpass_basis(n, tr, highpass)
    def filt(a):
        return a - k @ (k.T @ a)
    yf, xf = filt(y), filt(x)
    f, df1, df2 = f_statistic(yf, xf, xf[:, x_events.shape[1]:])
    active = f > stats.f.isf(0.001, df1, df2 - k.shape[1])
    if active.sum() < 100:
        active = np.ones(y.shape[1], bool)
    ya = y[:, active] / np.sqrt(np.maximum((yf[:, active] ** 2).mean(0), 1e-12))
    yy = (ya @ ya.T) / ya.shape[1]
    v, h = reml(yy, np.hstack([x, k]), ar_components(n), ya.shape[1])
    w = whitener(v)
    yw, xw = filt(w @ y), filt(w @ x)
    beta = np.linalg.pinv(xw) @ yw
    residual = yw - xw @ beta
    df = n - np.linalg.matrix_rank(xw) - k.shape[1]
    return ({name: beta[2 * i].astype(np.float32) for i, (name, _) in enumerate(events)},
            (residual ** 2).sum(0) / df, float(v[0, 1] / v[0, 0]), int(active.sum()))


# ---------------------------------------------------------------------------------------------
# Second level and random field theory (spm_spm, spm_est_smoothness, spm_P_RF, spm_uc)
# ---------------------------------------------------------------------------------------------
def ec_density_t(t, df):
    """spm_P_RF: Euler characteristic densities of a T field, dimensions 0 to 3."""
    a = 4 * np.log(2)
    b = np.exp(special.gammaln((df + 1) / 2) - special.gammaln(df / 2))
    c = (1 + t ** 2 / df) ** ((1 - df) / 2)
    return np.array([stats.t.sf(t, df), a ** 0.5 / (2 * np.pi) * c,
                     a / (2 * np.pi) ** 1.5 * c * t / (df / 2) ** 0.5 * b,
                     a ** 1.5 / (2 * np.pi) ** 2 * c * ((df - 1) * t ** 2 / df - 1)])


def p_rf(c, k, t, df, resels):
    """spm_P_RF for one T field: corrected p of c or more clusters of k or more resels above t."""
    d = 4
    g = np.sqrt(np.pi) / special.gamma(np.arange(1, d + 1) / 2)
    ec = np.maximum(ec_density_t(t, df), np.finfo(float).eps)
    em = resels / g * (ec * g)
    ek = ec[0] * resels[3] / em[3]
    p = 1.0 if not k else np.exp(-(special.gamma(2.5) / ek) ** (2 / 3) * k ** (2 / 3))
    return float(stats.poisson.sf(c - 1, (em.sum() + np.finfo(float).eps) * p))


def voxel_threshold(alpha, df, resels, n_voxels):
    """spm_uc: the lower of the random field and the Bonferroni threshold."""
    low, high = 2.0, 100.0
    for _ in range(100):
        mid = (low + high) / 2
        low, high = (mid, high) if p_rf(1, 0, mid, df, resels) > alpha else (low, mid)
    return min(high, stats.t.isf(alpha / n_voxels, df))


def resel_counts(mask, fwhm_vox):
    """spm_resels_vol."""
    m = mask.astype(int)
    x, y, z = m[:-1] * m[1:], m[:, :-1] * m[:, 1:], m[:, :, :-1] * m[:, :, 1:]
    xy, xz, yz = x[:, :-1] * x[:, 1:], x[:, :, :-1] * x[:, :, 1:], y[:, :, :-1] * y[:, :, 1:]
    xyz = xy[:, :, :-1] * xy[:, :, 1:]
    p, ex, ey, ez, fxy, fxz, fyz, c = [int(a.sum()) for a in (m, x, y, z, xy, xz, yz, xyz)]
    r = 1 / np.asarray(fwhm_vox)
    return np.array([p - (ex + ey + ez) + (fyz + fxz + fxy) - c,
                     (ex - fxy - fxz + c) * r[0] + (ey - fxy - fyz + c) * r[1] + (ez - fxz - fyz + c) * r[2],
                     (fxy - c) * r[0] * r[1] + (fxz - c) * r[0] * r[2] + (fyz - c) * r[1] * r[2],
                     c * r[0] * r[1] * r[2]], float)


def smoothness(residual, mask, df):
    """spm_est_smoothness: FWHM in voxels from the standardised residuals (scans x voxels in mask)."""
    index = np.full(mask.shape, -1)
    index[mask] = np.arange(mask.sum())
    nb = []
    for axis in range(3):
        shifted = np.full(mask.shape, -1)
        s, d = [slice(None)] * 3, [slice(None)] * 3
        s[axis], d[axis] = slice(1, None), slice(None, -1)
        shifted[tuple(d)] = index[tuple(s)]
        nb.append(shifted[mask])
    ok = (nb[0] >= 0) & (nb[1] >= 0) & (nb[2] >= 0)
    r = residual / np.sqrt((residual ** 2).sum(0) / df)
    d = [r[:, n[ok]] - r[:, ok] for n in nb]
    l = np.array([[(a * b).sum(0) for b in d] for a in d]) / df
    det = np.linalg.det(np.moveaxis(l, 2, 0))
    img = np.sqrt(np.maximum(det, 0) / (4 * np.log(2)) ** 3).mean()
    xyz = np.sqrt(np.stack([l[i, i] for i in range(3)]) / (4 * np.log(2))).mean(1)
    return 1 / (img ** (1 / 3) * xyz / np.prod(xyz) ** (1 / 3))


NEIGHBOURS = ndimage.generate_binary_structure(3, 2)      # 18 neighbours, as spm_clusters


def group_test(y, x, contrast, mask, groups=None):
    """A second-level t-test. y: participants x voxels of `mask`. With `groups`, the two groups
    have their own variances, estimated by ReML over the voxels where the effects of interest pass
    F at p < 0.001 (all voxels when fewer than 10 do), and the model is whitened by them, as SPM8's
    two-sample test with unequal variance. Returns the T map and what the inference needs."""
    n_active, ratio = None, 1.0
    if groups is not None:
        interest = np.stack([groups == g for g in np.unique(groups)], 1).astype(float)
        rest = x - interest @ np.linalg.lstsq(interest, x, rcond=None)[0]
        f, df1, df2 = f_statistic(y, x, rest if np.abs(rest).max() > 1e-8 else np.zeros((len(y), 1)))
        active = f > stats.f.isf(0.001, df1, df2)
        n_active = int(active.sum())
        use = active if n_active >= 10 else np.ones(len(active), bool)
        ya = y[:, use]
        ya = ya / np.sqrt((ya ** 2).mean(0))
        v, h = reml(ya @ ya.T / use.sum(), x, [np.diag((groups == g).astype(float)) for g in np.unique(groups)], int(use.sum()))
        w = whitener(v)
        y, x, ratio = w @ y, w @ x, float(h[1] / h[0])
    pinv = np.linalg.pinv(x)
    beta = pinv @ y
    residual = y - x @ beta
    df = len(y) - np.linalg.matrix_rank(x)
    variance = (residual ** 2).sum(0) / df
    t = (contrast @ beta) / np.sqrt(variance * (contrast @ pinv @ pinv.T @ contrast))
    width = smoothness(residual, mask, df)
    return {"t": t, "mask": mask, "df": df, "fwhm": width, "resels": resel_counts(mask, width),
            "n": len(y), "n_active": n_active, "variance_ratio": ratio}


def clusters(result, threshold, affine, sign=1, n_peaks=3, distance=8.0):
    """Clusters above `threshold` with their size, cluster-level FWE p, and up to three local
    maxima at least 8 mm apart (spm_list's defaults)."""
    volume = np.full(result["mask"].shape, -np.inf)
    volume[result["mask"]] = sign * result["t"]
    labels, n = ndimage.label(volume > threshold, NEIGHBOURS)
    if n == 0:
        return []
    maxima = (volume == ndimage.maximum_filter(volume, footprint=NEIGHBOURS, mode="constant", cval=-np.inf)) & (labels > 0)
    out = []
    boxes = ndimage.find_objects(labels)
    for i in range(1, n + 1):
        box = boxes[i - 1]
        corner = np.array([s.start for s in box])
        vox = np.argwhere(labels[box] == i) + corner
        size = len(vox)
        peaks = np.argwhere(maxima[box] & (labels[box] == i)) + corner
        peaks = peaks[np.argsort(-volume[tuple(peaks.T)], kind="stable")]
        kept = []
        for p in peaks:
            mm = affine[:3, :3] @ p + affine[:3, 3]
            if all(np.linalg.norm(mm - q["mm"]) > distance for q in kept):
                kept.append({"mm": mm, "t": float(volume[tuple(p)])})
            if len(kept) == n_peaks:
                break
        p = p_rf(1, size / np.prod(result["fwhm"]), threshold, result["df"], result["resels"])
        out.append({"size": size, "p": p, "peaks": kept, "mm": (affine[:3, :3] @ vox.T).T + affine[:3, 3]})
    return sorted(out, key=lambda c: -c["size"])
E
date -u
```

```
Wed Dec 30 19:40:56 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/stephan-otto-2017; python3 - <<'E'
s=open('spmlike.py').read()
a=s.index("        previous, scale = np.inf, 1.0\n"); b=s.index("        params[t] = rigid_parameters(current)")
s=s[:a]+'''        previous = np.inf
        for _ in range(max_iter):
            points = apply(inverse, apply(current, mm))
            ok = inside(points, shape)
            f, a = sample(vol, points[:, ok]), design[ok]
            # vol(current x) = scale * (first(x) - gradient * d), solved for the motion d and the scale
            solution = np.linalg.solve(a.T @ a, a.T @ f)
            residual = ((f - a @ solution) ** 2).mean() / solution[6] ** 2
            current = current @ spm_matrix(solution[:6] / solution[6])
            if abs(previous - residual) < 1e-6 * previous:
                break
            previous = residual
'''+s[b:]
s=s.replace("keep = value > 0.8 * spm_global(first) * 0.5","keep = value > 0.4 * spm_global(first)")
s=s.replace("points limited to the head (above one\n    eighth-mean threshold) in place","points limited to the head (above 0.4\n    of the image's global mean) in place")
open('spmlike.py','w').write(s)
E
cat > $TMPDIR/dev/t1.py <<'E'
import os,sys,json,gzip,time,urllib.request
os.environ['OMP_NUM_THREADS']='1'
sys.path.insert(0,sys.argv[1])
import numpy as np,nibabel as nib,spmlike as S
F=json.load(open(sys.argv[2]+'/F.json'))
def raw(u): return urllib.request.urlopen(u,timeout=120).read()
def nii(b): return nib.Nifti1Image.from_bytes(gzip.decompress(b) if b[:2]==b'\x1f\x8b' else b)
im=nii(raw(F["sub-01/func/sub-01_task-visualimageryfalsememory_run-01_bold.nii.gz"]['urls'][0]))
d=np.asanyarray(im.dataobj).astype('f4'); A=im.affine
# synthetic motion test
from scipy import ndimage
v0=d[...,0]; true=np.array([1.2,-.8,.6,.01,-.02,.015])
g=np.stack(np.meshgrid(*[np.arange(n) for n in v0.shape],indexing='ij')).reshape(3,-1)
p=S.apply(np.linalg.inv(A)@np.linalg.inv(S.spm_matrix(true))@A,g)
v1=ndimage.map_coordinates(v0,p,order=3,mode='nearest').reshape(v0.shape)
print('realign true',true,'est',S.realign(np.stack([v0,v1],3),A)[1].round(4))
print('imatrix',S.rigid_parameters(S.spm_matrix(true)))
t=time.time(); P=S.realign(d[...,:40],A); print('40 vols',time.time()-t,'range',np.ptp(P,0).round(3))
E8='https://raw.githubusercontent.com/spm/spm8/29d67c03ecd49bac7daca905c734aacc15dadc78/templates/'
SR='https://raw.githubusercontent.com/muschellij2/sri24/1910b84536976ba5c72498ac19a6ebca40d8d943/inst/extdata/'
epi=nii(raw(E8+'EPI.nii')); t1=nii(raw(E8+'T1.nii')); sr=nii(raw(SR+'spgr_unstrip.nii.gz')); tz=nii(raw(SR+'tzo116plus.nii.gz')); lt=nii(raw(SR+'late_unstrip.nii.gz'))
for n,i in dict(epi=epi,t1=t1,sr=sr,tz=tz,lt=lt).items(): print(n,i.shape,i.affine.round(2).tolist(),float(np.asanyarray(i.dataobj).max()))
print(raw(SR+'SRI24-tzo116plus.txt').decode()[:1500])
t=time.time(); m=d.mean(3); sn=S.normalise(m,A,np.asanyarray(epi.dataobj).astype(float),epi.affine); print('norm EPI',time.time()-t,sn['correlation'],np.abs(sn['tr']).max())
E
$TMPDIR/dev/v/bin/python $TMPDIR/dev/t1.py $PWD $TMPDIR/dev
```

```
entries/stephan-otto-2017/spmlike.py:231: RuntimeWarning: invalid value encountered in scalar divide
  if (previous - ss) / previous < 1e-6:
realign true [ 1.2   -0.8    0.6    0.01  -0.02   0.015] est [ 1.1026 -0.7297  0.5625  0.0086 -0.018   0.0134]
imatrix [ 1.2   -0.8    0.6    0.01  -0.02   0.015]
40 vols 0.43345212936401367 range [0.055 0.109 0.391 0.002 0.001 0.001]
epi (91, 109, 91) [[-2.0, 0.0, 0.0, 90.0], [0.0, 2.0, 0.0, -126.0], [0.0, 0.0, 2.0, -72.0], [0.0, 0.0, 0.0, 1.0]] 0.8313725295010954
t1 (91, 109, 91) [[-2.0, 0.0, 0.0, 90.0], [0.0, 2.0, 0.0, -126.0], [0.0, 0.0, 2.0, -72.0], [0.0, 0.0, 0.0, 1.0]] 0.8745098335202783
sr (240, 240, 155, 1) [[1.0, 0.0, 0.0, -239.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]] 3795.0
tz (240, 240, 155, 1) [[-1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]] 607.0
lt (240, 240, 155, 1) [[1.0, 0.0, 0.0, -239.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]] 1507.0
0	Background		000	000	000	0
1	Precentral_L		255	128	255	255
2	Precentral_R		177	18	255	255
3	Frontal_Sup_L		45	255	47	255
4	Frontal_Sup_R		106	209	255	255
5	Frontal_Sup_Orb_L	122	255	158	255
6	Frontal_Sup_Orb_R	255	87	186	255
7	Frontal_Mid_L		183	150	54	255	
8	Frontal_Mid_R		216	255	159	255
9	Frontal_Mid_Orb_L	181	169	80	255
[... 36 more lines not kept]
```

**Agent**

The synthetic realignment test recovers about 92% of the motion, which isn't good enough. I'm checking convergence, and working out the SRI24 origin from the paper's own SRI24/MNI coordinate pairs.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/t2.py <<'E'
import os,sys,json,gzip,time,urllib.request,re
os.environ['OMP_NUM_THREADS']='4'
sys.path.insert(0,sys.argv[1]); D=sys.argv[2]
import numpy as np,nibabel as nib,spmlike as S
from scipy import ndimage
F=json.load(open(D+'/F.json'))
def raw(u): return urllib.request.urlopen(u,timeout=120).read()
def nii(b): return nib.Nifti1Image.from_bytes(gzip.decompress(b) if b[:2]==b'\x1f\x8b' else b)
E8='https://raw.githubusercontent.com/spm/spm8/29d67c03ecd49bac7daca905c734aacc15dadc78/templates/'
SR='https://raw.githubusercontent.com/muschellij2/sri24/1910b84536976ba5c72498ac19a6ebca40d8d943/inst/extdata/'
im=nii(raw(F["sub-01/func/sub-01_task-visualimageryfalsememory_run-01_bold.nii.gz"]['urls'][0])); A=im.affine
v0=np.asanyarray(im.dataobj)[...,0].astype('f8')
g=np.stack(np.meshgrid(*[np.arange(n) for n in v0.shape],indexing='ij')).reshape(3,-1)
import inspect; src=inspect.getsource(S.realign)
for true in ([1.2,-.8,.6,.01,-.02,.015],[.3,.2,-.4,.004,.003,-.005]):
  p=S.apply(np.linalg.inv(A)@np.linalg.inv(S.spm_matrix(np.array(true)))@A,g)
  for o in (1,3):
    v1=ndimage.map_coordinates(v0,p,order=o,mode='nearest').reshape(v0.shape)
    for tol in ('1e-6','1e-10'):
        ns=dict(S.__dict__); exec(src.replace('< 1e-6 *','< %s *'%tol),ns); print(true,o,tol,ns['realign'](np.stack([v0,v1],3),A)[1].round(4))
# SRI24 origin
sr=nii(raw(SR+'spgr_unstrip.nii.gz')); tz=nii(raw(SR+'tzo116plus.nii.gz')); br=nii(raw(SR+'spgr.nii.gz')); T1=nii(raw(E8+'T1.nii'))
s=np.asanyarray(sr.dataobj)[...,0].astype(float); L=np.asanyarray(tz.dataobj)[...,0].astype(int); b=np.asanyarray(br.dataobj)[...,0]
Lf=L[::-1] ; print('label/brain overlap as given',(b[Lf>0]>0).mean(),' unflipped',(b[L>0]>0).mean())
i=np.argwhere(L==1).mean(0); j=np.argwhere(L==2).mean(0); print('Precentral_L world x',(tz.affine@[*i,1])[:3],'R',(tz.affine@[*j,1])[:3])
t=time.time(); sn=S.normalise(s[::1],sr.affine,np.asanyarray(T1.dataobj).astype(float),T1.affine); print('T1 norm',time.time()-t,sn['correlation'])
txt=open(D+'/../../..'+'/dev/null').read() if 0 else open(sys.argv[3]).read()
c=[tuple(map(int,m)) for m in re.findall(r'^(-?\d+), (-?\d+), (-?\d+)$',txt,re.M)]
sri=np.array(c[0::2]).T; mni=np.array(c[1::2]).T; print(sri.shape, sri[:,:2].T, mni[:,:2].T)
vox=np.linalg.inv(sn['t_aff'])[:3,:3]@mni+np.linalg.inv(sn['t_aff'])[:3,3:]
B=[S._dct_at(vox[a],sn['dims'][a],sn['k'][a]) for a in range(3)]
mv=np.einsum('mabc,na,nb,nc->mn',sn['tr'],*B)+vox
w=S.apply(sr.affine@sn['affine'],mv)
o=np.median(w-sri,1); print('offset',o,(w-sri).mean(1)); r=np.linalg.norm(w-sri-o[:,None],axis=0); print('residual mm',np.median(r),r.max()); print((w-sri-o[:,None]).round(0).astype(int).T.tolist())
np.save(D+'/sri.npy',sri)
names={}
for ln in raw(SR+'SRI24-tzo116plus.txt').decode().splitlines():
    q=ln.split()
    if q and q[0].isdigit(): names[int(q[0])]=q[1]
def lab(o):
    ix=np.round(sri+np.asarray(o)[:,None]).astype(int); return [names.get(L[-x,y,z],'?') for x,y,z in ix.T]
print(o.round()); [print(tuple(a),l) for a,l in zip(sri.T,lab(o))]
E
$TMPDIR/dev/v/bin/python $TMPDIR/dev/t2.py $PWD $TMPDIR/dev $PWD/../../paper/10.1371-journal.pone.0169551.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/t3.py <<'E'
import os,sys,json,gzip,urllib.request,inspect,time
os.environ['OMP_NUM_THREADS']='4'
sys.path.insert(0,sys.argv[1]); D=sys.argv[2]
import numpy as np,nibabel as nib,spmlike as S
from scipy import ndimage
F=json.load(open(D+'/F.json'))
im=nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(F["sub-01/func/sub-01_task-visualimageryfalsememory_run-01_bold.nii.gz"]['urls'][0]).read())); A=im.affine
d=np.asanyarray(im.dataobj).astype('f8'); v0=d[...,0]; m=d.mean(3)
g=np.stack(np.meshgrid(*[np.arange(n) for n in v0.shape],indexing='ij')).reshape(3,-1)
src=inspect.getsource(S.realign)
def near(v,f,a): return ndimage.gaussian_filter(v,f/S.FWHM/S.voxel_sizes(a),mode='nearest',truncate=3.5)
def trim(v): return v[:,:,2:-2]
for true in ([1.2,-.8,.6,.01,-.02,.015],[.3,.2,-.4,.004,.003,-.005]):
  p=S.apply(np.linalg.inv(A)@np.linalg.inv(S.spm_matrix(np.array(true)))@A,g)
  v1=ndimage.map_coordinates(v0,p,order=3,mode='nearest').reshape(v0.shape)
  A2=A.copy(); A2[:3,3]=(A@[0,0,2,1])[:3]
  for name,sm in (('zero',S.smooth),('nearest',near)):
    ns=dict(S.__dict__); ns['smooth']=sm; exec(src,ns)
    print(true,name,ns['realign'](np.stack([v0,v1],3),A)[1].round(3),'inner slices',ns['realign'](np.stack([trim(v0),trim(v1)],3),A2)[1].round(3))
    # reverse: use analytic phantom, exact motion
def ph(c): 
    q=S.apply(A,c) if c.shape[0]==3 else c
    cen=S.apply(A,np.array(v0.shape)[:,None]/2.); r=(q-cen)
    return 1000*np.exp(-((r[0]/45)**4+(r[1]/60)**4+(r[2]/38)**4))*(1+.4*np.sin(r[0]/9)*np.cos(r[1]/11)*np.cos(r[2]/10))
true=np.array([1.2,-.8,.6,.01,-.02,.015])
a=ph(g).reshape(v0.shape); b=ph(S.apply(np.linalg.inv(A)@np.linalg.inv(S.spm_matrix(true))@A,g)).reshape(v0.shape)
print('phantom',S.realign(np.stack([a,b],3),A)[1].round(3))
E
$TMPDIR/dev/v/bin/python $TMPDIR/dev/t3.py $PWD $TMPDIR/dev
```

```
[1.2, -0.8, 0.6, 0.01, -0.02, 0.015] zero [ 1.103 -0.73   0.562  0.009 -0.018  0.013] inner slices [ 1.11  -0.745  0.566  0.009 -0.018  0.013]
[1.2, -0.8, 0.6, 0.01, -0.02, 0.015] nearest [ 1.105 -0.736  0.569  0.009 -0.018  0.013] inner slices [ 1.113 -0.754  0.575  0.009 -0.018  0.013]
[0.3, 0.2, -0.4, 0.004, 0.003, -0.005] zero [ 0.297  0.183 -0.345  0.004  0.002 -0.004] inner slices [ 0.298  0.182 -0.347  0.004  0.002 -0.004]
[0.3, 0.2, -0.4, 0.004, 0.003, -0.005] nearest [ 0.296  0.186 -0.348  0.003  0.002 -0.004] inner slices [ 0.297  0.186 -0.352  0.004  0.002 -0.004]
phantom [ 1.185 -0.779  0.597  0.01  -0.02   0.015]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/t4.py <<'E'
import os,sys,json,gzip,urllib.request,io
os.environ['OMP_NUM_THREADS']='1'
sys.path.insert(0,sys.argv[1]); D=sys.argv[2]
import numpy as np,nibabel as nib,pandas as pd,spmlike as S
from multiprocessing import Pool
F=json.load(open(D+'/F.json')); T=json.load(open(D+'/ev.json'))
SH=np.arange(-14,15,1.0)
def f(a):
    s,r=a; k=f"{s}/func/{s}_task-visualimageryfalsememory_run-{r}_"
    im=nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(F[k+"bold.nii.gz"]['urls'][0],timeout=120).read())); A=im.affine
    d=np.asanyarray(im.dataobj).astype('f4'); mot=S.realign(d,A); m=d.mean(3); mk=m>.8*S.spm_global(m)
    y=np.stack([S.smooth(d[...,t],6,A)[mk] for t in range(d.shape[3])]); n=len(y)
    e=pd.read_csv(io.StringIO(T[k+'events.tsv']),sep='\t'); K=S.highpass_basis(n,2.0,128)
    C=np.hstack([mot,K,np.ones((n,1))]); q=np.linalg.qr(C)[0]; y=y-q@(q.T@y); ss=(y**2).sum(0)
    o=[]
    for sh in SH:
        x=S.event_regressors(e.onset+sh,3.5,n,2.0)[:,:1]; x=x-q@(q.T@x); x/=np.linalg.norm(x); r2=(x.T@y)[0]; o.append(np.sort(np.where(r2>0,r2**2/ss,0))[-200:].mean())
    pw=e.event_type.isin(['hit','omiss']).values; x=np.stack([S.event_regressors(e.onset[g],3.5,n,2.0)[:,0] for g in (pw,~pw)],1); x=x-q@(q.T@x)
    b=np.linalg.pinv(x)@y; res=((y-x@b)**2).sum(0)/(n-q.shape[1]-2); c=np.array([1,-1.]); t=c@b/np.sqrt(res*(c@np.linalg.inv(x.T@x)@c))
    fd=np.abs(np.diff(mot*[1,1,1,50,50,50],axis=0)).sum(1)
    return s,r,n,SH[int(np.argmax(o))],round(max(o),3),round(o[14],3),'P>W top200 t',round(float(np.sort(t)[-200:].mean()),2),'W>P',round(float(-np.sort(t)[:200].mean()),2),'motion range',np.ptp(mot*[1,1,1,57,57,57],0).max().round(2),'maxFD',fd.max().round(2),o
if __name__=='__main__':
    R=[]
    with Pool(4) as p:
        for x in p.imap(f,[(f'sub-{i:02d}',r) for r in('01','02') for i in range(1,27)]): print(*x[:-1],flush=True); R.append(x)
    for r in ('01','02'): print(r,dict(zip(SH.astype(int).tolist(),np.mean([x[-1] for x in R if x[1]==r],0).round(3).tolist())))
    for nn in (265,267): print(nn,SH[int(np.argmax(np.mean([x[-1] for x in R if x[2]==nn],0)))])
E
time $TMPDIR/dev/v/bin/python $TMPDIR/dev/t4.py $PWD $TMPDIR/dev
```

**Agent calls Bash**

```bash
curl -sIL -m 40 "https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz" | grep -iE "HTTP|length|type"; curl -sL "https://api.github.com/search/repositories?q=AAL+atlas+nifti&per_page=20" | grep '"full_name"'; for p in "spm/spm8" "neurolabusc/MRIcron" "neurodata/neuroparc" "jcreinhold/aal" "muschellij2/aal" "neuroconductor/aal" "Jfortin1/MNITemplate" "rordenlab/MRIcroGL"; do echo "== $p"; curl -sL "https://api.github.com/repos/$p/git/trees/HEAD?recursive=1" | grep -iE '"path".*aal' | head -5; done
```

```
sub-01 01 267 2.0 0.073 0.056 P>W top200 t 3.94 W>P 2.66 motion range 2.15 maxFD 0.47
sub-02 01 267 -4.0 0.068 0.038 P>W top200 t 2.66 W>P 3.01 motion range 1.17 maxFD 1.56
sub-03 01 265 -4.0 0.107 0.023 P>W top200 t 2.93 W>P 2.68 motion range 1.68 maxFD 0.36
sub-04 01 267 -3.0 0.062 0.036 P>W top200 t 4.18 W>P 2.6 motion range 0.36 maxFD 0.35
sub-05 01 267 -4.0 0.115 0.025 P>W top200 t 3.51 W>P 2.64 motion range 1.37 maxFD 1.71
sub-06 01 267 -4.0 0.079 0.043 P>W top200 t 3.84 W>P 2.37 motion range 3.14 maxFD 1.0
sub-07 01 267 9.0 0.057 0.026 P>W top200 t 3.24 W>P 2.55 motion range 1.67 maxFD 0.38
sub-08 01 267 -5.0 0.141 0.034 P>W top200 t 3.01 W>P 2.79 motion range 0.48 maxFD 0.45
sub-09 01 265 -9.0 0.116 0.034 P>W top200 t 2.71 W>P 4.31 motion range 0.89 maxFD 0.8
sub-10 01 267 6.0 0.073 0.051 P>W top200 t 3.5 W>P 3.44 motion range 0.83 maxFD 0.46
sub-11 01 267 14.0 0.098 0.029 P>W top200 t 2.84 W>P 2.8 motion range 1.06 maxFD 0.39
sub-12 01 267 14.0 0.091 0.058 P>W top200 t 2.38 W>P 3.17 motion range 0.68 maxFD 0.56
sub-13 01 267 11.0 0.099 0.047 P>W top200 t 3.22 W>P 2.69 motion range 0.53 maxFD 0.22
sub-14 01 267 -3.0 0.121 0.067 P>W top200 t 2.46 W>P 2.84 motion range 6.76 maxFD 2.67
sub-15 01 267 14.0 0.096 0.035 P>W top200 t 2.56 W>P 2.43 motion range 2.21 maxFD 0.95
sub-16 01 267 -4.0 0.096 0.036 P>W top200 t 2.75 W>P 2.76 motion range 1.07 maxFD 1.77
sub-17 01 267 -3.0 0.129 0.033 P>W top200 t 4.79 W>P 2.92 motion range 0.38 maxFD 0.36
sub-18 01 267 13.0 0.11 0.036 P>W top200 t 3.04 W>P 2.44 motion range 1.61 maxFD 0.64
sub-19 01 267 -13.0 0.115 0.048 P>W top200 t 4.42 W>P 4.68 motion range 1.99 maxFD 2.55
sub-20 01 267 -5.0 0.064 0.032 P>W top200 t 2.94 W>P 3.83 motion range 0.66 maxFD 0.19
[... 40 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/t5.py <<'E'
import os,sys,json,gzip,urllib.request,io
os.environ['OMP_NUM_THREADS']='1'
sys.path.insert(0,sys.argv[1]); D=sys.argv[2]
import numpy as np,nibabel as nib,pandas as pd,spmlike as S
from multiprocessing import Pool
F=json.load(open(D+'/F.json')); T=json.load(open(D+'/ev.json'))
SH=np.arange(-16,17,1.0); LAG=np.arange(-12,22,2.0)
def f(a):
    s,r=a; k=f"{s}/func/{s}_task-visualimageryfalsememory_run-{r}_"
    im=nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(F[k+"bold.nii.gz"]['urls'][0],timeout=120).read())); A=im.affine
    d=np.asanyarray(im.dataobj).astype('f4'); mot=S.realign(d,A); m=d.mean(3); mk=m>.8*S.spm_global(m)
    xyz=S.apply(A,np.argwhere(mk).T.astype(float)); post=xyz[1]<np.percentile(xyz[1],30)
    y=np.stack([S.smooth(d[...,t],8,A)[mk][post] for t in range(d.shape[3])]); n=len(y)
    e=pd.read_csv(io.StringIO(T[k+'events.tsv']),sep='\t'); K=S.highpass_basis(n,2.0,128)
    C=np.hstack([mot,K,np.ones((n,1))]); q=np.linalg.qr(C)[0]; y=y-q@(q.T@y); y/=y.std(0)
    pw=e.event_type.isin(['hit','omiss']).values; pc=[]
    for sh in SH:
        x=np.stack([S.event_regressors(e.onset[g]+sh,3.5,n,2.0)[:,0] for g in (pw,~pw)],1); x=x-q@(q.T@x)
        b=np.linalg.pinv(x)@y; res=((y-x@b)**2).sum(0)/(n-q.shape[1]-2); c=np.array([1,-1.]); t=c@b/np.sqrt(res*(c@np.linalg.inv(x.T@x)@c)); pc.append(np.sort(t)[-100:].mean())
    # tent FIR, all events, and P-W
    tt=np.arange(n)*2.0
    def tent(on): return np.stack([np.maximum(0,1-np.abs(tt[:,None]-on.values[None]-l)/2).sum(1) for l in LAG],1)
    X=np.hstack([tent(e.onset[pw]),tent(e.onset[~pw])]); X=X-q@(q.T@X); X1=tent(e.onset); X1=X1-q@(q.T@X1)
    b1=np.linalg.pinv(X1)@y; r2=1-((y-X1@b1)**2).sum(0)/(y**2).sum(0); top=np.argsort(-r2)[:150]
    b=np.linalg.pinv(X)@y; dif=b[:len(LAG)]-b[len(LAG):]; 
    return s,r,pc,b1[:,top].mean(1),r2[top].mean()
if __name__=='__main__':
    with Pool(4) as p: R=p.map(f,[(f'sub-{i:02d}',r) for r in sys.argv[3].split(',') for i in range(1,27)],chunksize=1)
    np.set_printoptions(linewidth=220,precision=2,suppress=True)
    for r in sys.argv[3].split(','):
        Q=np.array([x[2] for x in R if x[1]==r]); print('P>W t by shift',r); print(np.stack([SH,Q.mean(0)]))
        print('best shift per sub',SH[Q.argmax(1)].astype(int).tolist())
        print('FIR lag',LAG.astype(int)); 
        for x in R:
            if x[1]==r: print(x[0],x[3],round(float(x[4]),2))
        print('mean',np.mean([x[3] for x in R if x[1]==r],0))
E
time $TMPDIR/dev/v/bin/python $TMPDIR/dev/t5.py $PWD $TMPDIR/dev 01
```

```
P>W t by shift 01
[[-16.   -15.   -14.   -13.   -12.   -11.   -10.    -9.    -8.    -7.    -6.    -5.    -4.    -3.    -2.    -1.     0.     1.     2.     3.     4.     5.     6.     7.     8.     9.    10.    11.    12.    13.    14.
   15.    16.  ]
 [  2.87   2.91   2.91   2.88   2.85   2.83   2.79   2.78   2.95   3.8    5.21   6.39   6.64   5.83   4.64   3.74   3.31   3.04   2.84   2.68   2.54   2.38   2.3    2.3    2.37   2.46   2.55   2.6    2.63   2.66   2.69
    2.7    2.69]]
best shift per sub [-4, -4, -4, -3, -4, -4, -4, -5, -5, -5, -4, -4, -5, 12, -5, -5, -4, -4, -4, -5, -4, -4, -4, -4, 14, -5]
FIR lag [-12 -10  -8  -6  -4  -2   0   2   4   6   8  10  12  14  16  18  20]
sub-01 [-0.84 -1.54 -2.05 -1.49 -0.56  0.37  0.81  0.57  0.03 -0.41 -0.31 -0.17 -0.19 -0.46 -0.69 -0.49 -0.33] 0.17
sub-02 [ 0.25  0.33  0.63  0.88  1.05  0.52  0.28  0.36 -0.11 -0.93 -1.02 -0.92 -0.15  0.44  0.87  0.72  0.43] 0.16
sub-03 [-0.33 -0.46 -0.11 -0.07 -0.02 -0.51  0.18  1.62  0.84 -0.61 -0.85 -0.17  0.33  0.37  0.46  0.22  0.23] 0.25
sub-04 [-0.44 -0.94 -1.12 -0.29  0.88  1.65  1.74  1.54  0.76 -0.42 -1.15 -0.77 -0.39  0.28  0.61  0.59  0.39] 0.16
sub-05 [ 0.86  1.49  1.71  1.05  0.58 -0.02  0.11  1.05  1.32  0.41  0.05  0.16  0.56  0.37 -0.2  -0.41 -0.26] 0.27
sub-06 [-0.7  -1.53 -1.57 -0.72  0.56  1.16  0.73  0.18 -0.26 -1.19 -1.47 -1.42 -1.04 -0.73 -0.53 -0.16 -0.25] 0.24
sub-07 [ 0.53  1.18  1.22  0.57 -0.53 -1.09 -1.13 -0.89 -0.61 -0.26 -0.03 -0.06 -0.13  0.01  0.23  0.2   0.19] 0.18
sub-08 [-0.45 -0.6  -0.55 -0.51  0.29  0.98  2.16  2.45  1.15 -0.5  -1.07 -1.07 -0.87 -0.7  -0.48 -0.19 -0.13] 0.25
sub-09 [ 0.95  1.86  2.62  2.51  1.95  0.95  0.22 -0.05  0.01  0.    0.12  0.34  0.75  0.83  1.04  0.83  0.6 ] 0.32
sub-10 [-0.63 -1.27 -1.46 -1.09 -0.39  0.21  0.47  0.13 -0.12 -0.43 -0.51 -0.64 -0.31 -0.23 -0.21 -0.39 -0.39] 0.22
sub-11 [-0.33 -0.54 -0.28 -0.2   0.25  0.32  0.6   0.68 -0.52 -1.16 -1.11 -0.21 -0.09 -0.34 -0.28 -0.26 -0.04] 0.21
sub-12 [ 0.07 -0.24 -0.28 -0.33 -
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed "s/isin(\['hit','omiss'\])/isin(['hit','false_alarm'])/" t5.py > t5b.py; (v/bin/python t5b.py $OLDPWD $PWD 02 | sed -n '1,4p;/mean/p') & cat > t6.py <<'E'
import os,sys,json,gzip,urllib.request
os.environ['OMP_NUM_THREADS']='1'
import numpy as np,nibabel as nib
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
F=json.load(open('F.json'))
L=[('sub-20','01'),('sub-23','01'),('sub-21','02'),('sub-24','02'),('sub-02','02'),('sub-11','02')]
fig,ax=plt.subplots(len(L),4,figsize=(20,3.2*len(L)))
for i,(s,r) in enumerate(L):
    d=np.asanyarray(nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(F[f"{s}/func/{s}_task-visualimageryfalsememory_run-{r}_bold.nii.gz"]['urls'][0]).read())).dataobj).astype('f4')
    m=d.mean(3); mk=m>.5*m[m>m.mean()/8].mean()
    sl=np.stack([d[:,:,z][mk[:,:,z]].mean(0) for z in range(26)]); sl=100*(sl/sl.mean(1,keepdims=True)-1)
    bg=np.stack([d[2:62,z0:z0+4].mean((0,1,2)) for z0 in (0,60)]); 
    ax[i,0].imshow(m[:,:,13].T,origin='lower',cmap='gray'); ax[i,0].set_title(s+' '+r+' mean')
    ax[i,1].imshow((m/np.maximum(d.std(3),1))[:,:,13].T,origin='lower',vmin=0,vmax=150); ax[i,1].set_title('tSNR')
    ax[i,2].imshow(sl,aspect='auto',vmin=-3,vmax=3,cmap='RdBu_r'); ax[i,2].set_title('slice % signal')
    ax[i,3].plot(d[mk].mean(0)/d[mk].mean()); ax[i,3].twinx().plot(d[~mk].mean(0),'r',lw=.6)
    dd=np.diff(sl,axis=1); print(s,r,'slice spikes >1%',int((abs(dd)>1).sum()),'bg mean',d[~mk].mean().round(1),'bg/brain',(d[~mk].mean()/d[mk].mean()).round(4),'bg max jump',np.abs(np.diff(d[~mk].mean(0))).max().round(2),'zero vols',int((d.reshape(-1,d.shape[3]).max(0)==0).sum()),'dup vols',sum(np.array_equal(d[...,t],d[...,t+1]) for t in range(d.shape[3]-1)))
plt.tight_layout(); plt.savefig('qc.png',dpi=45)
E
v/bin/python t6.py; wait
```

```
sub-20 01 slice spikes >1% 595 bg mean 35.5 bg/brain 0.0293 bg max jump 0.53 zero vols 0 dup vols 0
sub-23 01 slice spikes >1% 403 bg mean 33.6 bg/brain 0.0279 bg max jump 0.22 zero vols 0 dup vols 0
sub-21 02 slice spikes >1% 1326 bg mean 28.3 bg/brain 0.024 bg max jump 0.57 zero vols 0 dup vols 0
sub-24 02 slice spikes >1% 1220 bg mean 31.8 bg/brain 0.025 bg max jump 2.09 zero vols 0 dup vols 0
sub-02 02 slice spikes >1% 406 bg mean 34.2 bg/brain 0.0251 bg max jump 0.32 zero vols 0 dup vols 0
sub-11 02 slice spikes >1% 2501 bg mean 31.7 bg/brain 0.0302 bg max jump 2.17 zero vols 0 dup vols 0
P>W t by shift 02
[[-16.   -15.   -14.   -13.   -12.   -11.   -10.    -9.    -8.    -7.    -6.    -5.    -4.    -3.    -2.    -1.     0.     1.     2.     3.     4.     5.     6.     7.     8.     9.    10.    11.    12.    13.    14.
   15.    16.  ]
 [  2.64   2.54   2.47   2.44   2.45   2.51   2.59   2.68   2.79   2.94   3.12   3.28   3.4    3.44   3.38   3.24   3.06   2.89   2.74   2.62   2.6    2.62   2.65   2.67   2.68   2.69   2.71   2.76   2.86   2.97   3.06
mean [-0.1  -0.09  0.03  0.12  0.27  0.19  0.22  0.35  0.15 -0.34 -0.42 -0.22  0.05  0.06 -0.02 -0.12 -0.09]
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/qc.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
ls $TMPDIR/dev/qc.png; cat > $TMPDIR/dev/beh2.py <<'E'
import json,urllib.request,io,sys,pandas as pd,numpy as np,statsmodels.api as sm
from scipy import stats
F=json.load(open(sys.argv[1]+'/F.json')); d=pd.read_csv(io.BytesIO(urllib.request.urlopen(F['participants.tsv']['urls'][0]).read()),sep='\t',na_values=' ').set_index('participant_id')
z=lambda x:(x-x.mean())/x.std()
print(d.describe().T[['mean','std','min','max']].round(2)); print('female',(d.Sex==2).sum())
print(stats.ttest_rel(d.TRfalseAlarm,d.TRhit)); e=d.drop('sub-13'); print('no 13',e.TRfalseAlarm.mean(),stats.ttest_rel(e.TRfalseAlarm,e.TRhit))
h,l=d[d.VisScore_high==1],d[d.VisScore_high==0]; print(len(h),len(l),h.VisualScore.mean(),l.VisualScore.mean(),stats.ttest_ind(h.VisualScore,l.VisualScore))
d['aud']=d.LSHSvoice_items4910+d.LSHSaudit_items57
for n,g in (('26',d),('no20',d.drop('sub-20')),('no23',d.drop('sub-23'))):
    for c in ('aud','LSHSvoice_items4910','LSHSaudit_items57'): print(n,c,stats.pearsonr(g.VisualScore,g[c]))
    print(n,'delu',stats.spearmanr(g.VisualScore,g.DELUproneness))
g=d[d.VisScore_high.notna()].copy(); g['grp']=g.VisScore_high
for c in ('aud','LSHSvoice_items4910','LSHSaudit_items57'):
    print('==',c)
    for y in ('Hits','Omissions','FalseAlarms','CorrectRejections'):
        X=sm.add_constant(g[['grp',c,'DELUproneness','Sex','IQverbal']].astype(float)); m=sm.OLS(g[y].astype(float),X).fit(); print(y,round(m.params['grp'],2),round(m.pvalues['grp'],3))
    for y in ('TRhit','TRomission','TRfalseAlarm','TRcorrectRej'):
        P=['grp',c,'DELUproneness','Age','IQverbal']; X=sm.add_constant(g[P].astype(float)); m=sm.OLS(g[y].astype(float),X).fit()
        b=[m.params[p]*g[p].std()/g[y].std() for p in P]; mu=m.predict(X.mean().to_frame().T.assign(grp=1))[0] if 0 else None
        base=m.params['const']+sum(m.params[p]*g[p].mean() for p in P[1:])
        print(y,'beta',np.round(b,2),'p',m.pvalues[P].round(3).tolist(),'R2',round(m.rsquared,2),'F',round(m.fvalue,2),round(m.f_pvalue,3),'EMM',round(base+m.params['grp']),round(base))
E
$TMPDIR/dev/v/bin/python $TMPDIR/dev/beh2.py $TMPDIR/dev
```

```
/tmp/claude-1001/dev/qc.png
                        mean     std      min      max
Age                    37.31    9.09    24.00    60.00
Sex                     1.38    0.50     1.00     2.00
Education               5.92    1.67     2.00     8.00
IQverbal               24.23    4.96     6.00    30.00
LSHS_14                 4.54    3.15     0.00    11.00
LSHSvoice_items4910     0.38    0.75     0.00     3.00
LSHSaudit_items57       1.15    0.92     0.00     3.00
VisualScore             1.77    0.95     0.00     3.00
VisScore_high           0.44    0.51     0.00     1.00
DELUproneness           4.65    4.51     0.00    21.00
Hits                   25.38    7.40    10.00    39.00
Omissions              19.50    7.45     6.00    35.00
FalseAlarms             9.54    6.72     0.00    24.00
CorrectRejections      35.31    6.80    21.00    45.00
TRhit                1575.92  377.02  1115.00  2627.00
TRomission           1772.58  357.63  1128.00  2812.00
TRfalseAlarm         1860.00  477.77  1094.00  2779.00
TRcorrectRej         1607.65  389.68  1128.00  2820.00
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/stephan-otto-2017/falsememory.py <<'E'
"""Loading and first-level analysis for OpenNeuro ds000203 (Stephan-Otto et al. 2017, PLoS ONE,
doi:10.1371/journal.pone.0169551): encoding (run-01) and recall (run-02) fMRI of 26 participants.

Everything is read into memory from the pinned snapshot 00001; nothing is written to disk.

Where the parameters come from:

- Methods, "fMRI data preprocessing": realignment to the first image, transformation to SRI24 space
  with an EPI template as target, 8 mm smoothing, no slice-timing correction.
- Methods, "fMRI data analysis": four event types set by the response at recall, canonical HRF with
  its time derivative, six motion parameters, 200 s high-pass filter, AR(1).
- Results, paragraph 2: missed responses are not modelled.
- Methods, "fMRI data acquisition": the first seven volumes of each run were discarded. See
  DROP_VOLUMES.
- The claims file: the 3 mm grid, the readings O1 (event duration 0 or 3.5 s) and O2 (SRI24 or MNI
  template).
- Assumption, EVENT_SHIFT: the event times are used 4 s earlier than the files give them, because
  the images respond as if two volumes were missing before the first stored one (the notebook's
  cell `finding-event-clock`). The analysis with the times as given is run as well.
- Standard choices that cannot change a result: SPM8's defaults, named in spmlike.py.
"""

from __future__ import annotations

import os

os.environ.setdefault("OMP_NUM_THREADS", "1")       # one thread per process: runs go in parallel
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import gzip
import io
import json
import tarfile
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import get_context

import nibabel as nib
import numpy as np
import pandas as pd

import spmlike as spm

DATASET, SNAPSHOT = "ds000203", "00001"             # openneuro:ds000203/00001
TASK = "visualimageryfalsememory"
SUBJECTS = [f"sub-{i:02d}" for i in range(1, 27)]
TR = 2.0
STIMULUS_S = 3.5                                    # Methods, Encoding and Recall
SMOOTHING_MM = 8.0
HIGHPASS_S = 200.0
EVENT_SHIFT = -4.0                                  # seconds added to the files' onsets (assumption)
DROP_VOLUMES = 5                                    # with the two missing ones, the seven of the Methods
CONDITIONS = {"hit": "PP", "omiss": "PW", "cor_rejec": "WW", "false_alarm": "WP"}
DESIGNS = {"impulse": (EVENT_SHIFT, 0.0), "3.5 s": (EVENT_SHIFT, STIMULUS_S),
           "impulse, times as given": (0.0, 0.0), "3.5 s, times as given": (0.0, STIMULUS_S)}

# The grid of the paper's printed SRI24 coordinates: x = 3k, y = 3k + 2, z = 3k + 2 mm.
GRID = [np.arange(-78, 79, 3.0), np.arange(-112, 78, 3.0), np.arange(-70, 87, 3.0)]
GRID_AFFINE = np.array([[3, 0, 0, -78], [0, 3, 0, -112], [0, 0, 3, -70], [0, 0, 0, 1.0]])
GRID_SHAPE = tuple(len(a) for a in GRID)

SPM_TEMPLATES = f"https://raw.githubusercontent.com/spm/spm8/{spm.SPM8_COMMIT}/templates/"
SRI24_COMMIT = "1910b84536976ba5c72498ac19a6ebca40d8d943"
SRI24_FILES = f"https://raw.githubusercontent.com/muschellij2/sri24/{SRI24_COMMIT}/inst/extdata/"
AAL_ARCHIVE = "https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz"
# The atlas files put 0 at the image corner; the paper's coordinates have an origin inside the
# brain. This offset (mm) comes from the paper's own 42 pairs of SRI24 and MNI coordinates (the
# notebook's cell on the templates shows the fit).
SRI24_ORIGIN = np.array([-119.0, 129.0, 69.0])


# ---------------------------------------------------------------------------------------------
# Reading
# ---------------------------------------------------------------------------------------------
def fetch(url, tries=6):
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as response:
                return response.read()
        except Exception:
            if attempt == tries - 1:
                raise
            time.sleep(2 * (attempt + 1))


def list_files():
    """filename -> {size, id, urls} for the pinned snapshot."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed id urls } } }' % (DATASET, SNAPSHOT))
    request = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode(),
                                     {"Content-Type": "application/json"})
    listing = json.loads(fetch(request))["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in listing if f["urls"]}


def run_name(subject, run, kind):
    return f"{subject}/func/{subject}_task-{TASK}_run-{run}_{kind}"


def read_participants(files):
    table = pd.read_csv(io.BytesIO(fetch(files["participants.tsv"]["urls"][0])), sep="\t", na_values=[" "])
    return table.set_index("participant_id")


def read_events(files):
    """(subject, run) -> events table."""
    keys = [(s, r) for s in SUBJECTS for r in ("01", "02")]
    with ThreadPoolExecutor(8) as pool:
        raw = list(pool.map(lambda k: fetch(files[run_name(*k, "events.tsv")]["urls"][0]), keys))
    return {k: pd.read_csv(io.BytesIO(b), sep="\t") for k, b in zip(keys, raw)}


def nifti(raw):
    return nib.Nifti1Image.from_bytes(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)


def read_bold(files, subject, run):
    image = nifti(fetch(files[run_name(subject, run, "bold.nii.gz")]["urls"][0]))
    return np.asanyarray(image.dataobj).astype(np.float32), image.affine


# ---------------------------------------------------------------------------------------------
# Templates and atlases
# ---------------------------------------------------------------------------------------------
def load_templates():
    """The two normalisation targets (O2) and their label maps on the 3 mm grid.

    MNI: SPM8's EPI template and the AAL labels of Tzourio-Mazoyer et al. SRI24: the SRI24 atlas has
    no EPI image, so SPM8's EPI template is moved into SRI24 space by normalising SPM8's T1 template
    to the SRI24 T1 image (`sn` maps SRI24 positions to MNI). Labels are the TZO parcellation."""
    epi, t1 = nifti(fetch(SPM_TEMPLATES + "EPI.nii")), nifti(fetch(SPM_TEMPLATES + "T1.nii"))
    spgr = nifti(fetch(SRI24_FILES + "spgr_unstrip.nii.gz"))
    tzo = nifti(fetch(SRI24_FILES + "tzo116plus.nii.gz"))
    names = {}
    for line in fetch(SRI24_FILES + "SRI24-tzo116plus.txt").decode().splitlines():
        part = line.split()
        if len(part) > 1 and part[0].isdigit():
            names[int(part[0])] = part[1]
    data = lambda image: np.asanyarray(image.dataobj).astype(float).reshape(image.shape[:3])

    axes = [np.arange(-90, 91, 2.0), np.arange(-126, 91, 2.0), np.arange(-68, 85, 2.0)]
    affine = np.diag([2.0, 2.0, 2.0, 1.0]); affine[:3, 3] = [a[0] for a in axes]
    grid = np.stack(np.meshgrid(*axes, indexing="ij")).reshape(3, -1)
    target = _read_at(spm.smooth(data(spgr), 8.0, spgr.affine), spgr.affine, grid + SRI24_ORIGIN[:, None])
    target = target.reshape([len(a) for a in axes])
    sn = spm.normalise(data(t1), t1.affine, target, affine, fwhm_source=0.0, sep=8.0)
    epi_sri = _read_at(data(epi), None, spm.warp_grid(sn, axes).reshape(3, -1)).reshape(target.shape)

    fine = np.stack(np.meshgrid(*GRID, indexing="ij")).reshape(3, -1)
    sri_labels = _labels_at(data(tzo), tzo.affine, fine + SRI24_ORIGIN[:, None])
    with tarfile.open(fileobj=io.BytesIO(fetch(AAL_ARCHIVE)), mode="r:gz") as archive:
        member = {m.name.split("/")[-1]: m for m in archive.getmembers()}
        aal = nib.Nifti1Image.from_bytes(archive.extractfile(member["ROI_MNI_V4.nii"]).read())
        aal_names = {}
        for line in archive.extractfile(member["ROI_MNI_V4.txt"]).read().decode("latin-1").splitlines():
            part = line.split()
            if len(part) >= 3:
                aal_names[int(part[2])] = part[1]
    return {"SRI24": {"template": epi_sri, "affine": affine, "labels": sri_labels.reshape(GRID_SHAPE), "names": names, "sn": sn},
            "MNI": {"template": data(epi), "affine": epi.affine, "names": aal_names,
                    "labels": _labels_at(data(aal), aal.affine, fine).reshape(GRID_SHAPE)}}


def _read_at(volume, affine, mm):
    vox = mm if affine is None else spm.apply(np.linalg.inv(affine), mm)
    ok = spm.inside(vox, volume.shape)
    out = np.zeros(mm.shape[1])
    out[ok] = spm.sample(volume, vox[:, ok])
    return out


def _labels_at(volume, affine, mm):
    vox = np.round(spm.apply(np.linalg.inv(affine), mm)).astype(int)
    ok = spm.inside(vox, volume.shape)
    out = np.zeros(mm.shape[1], int)
    out[ok] = volume[tuple(vox[:, ok])]
    return out


def sri24_to_mni(templates, mm):
    """MNI positions (mm) of 3 x N SRI24 positions, through the template warp."""
    sn = templates["SRI24"]["sn"]
    t1_affine = templates["MNI"]["affine"]           # SPM's T1 and EPI templates share a grid
    return np.concatenate([spm.apply(t1_affine, spm.warp_grid(sn, [[p] for p in point]).reshape(3, 1))
                           for point in np.asarray(mm, float).T], 1)


# ---------------------------------------------------------------------------------------------
# One run, from the archive to condition estimates
# ---------------------------------------------------------------------------------------------
def design(events, shift, duration, n_scans, drop):
    """[(event type, canonical and derivative columns)] for the scans kept, and the trial counts.
    Missed responses are not modelled."""
    out, counts = [], {}
    for label, name in CONDITIONS.items():
        onsets = events.onset[events.event_type == label].values
        counts[name] = len(onsets)
        if len(onsets):
            out.append((name, spm.event_regressors(onsets + shift, duration, n_scans, TR)[drop:]))
    return out, counts


def process_run(files, events, templates, subject, run, designs=DESIGNS, drop=DROP_VOLUMES):
    """Realign, normalise to each template, smooth and fit each design. Returns, per template, the
    voxels analysed (SPM's implicit mask: above 0.8 of the global mean in every volume) and the
    canonical estimates of each event type in percent of the global mean."""
    data, affine = read_bold(files, subject, run)
    n_all = data.shape[3]
    data = data[..., drop:]
    motion = spm.realign(data, affine)
    inverse = np.linalg.inv(affine)
    transforms = [inverse @ spm.spm_matrix(p) @ affine for p in motion]
    mean = np.zeros(data.shape[:3])
    grid = np.stack(np.meshgrid(*[np.arange(n) for n in data.shape[:3]], indexing="ij")).reshape(3, -1).astype(float)
    for t in range(0, data.shape[3], 4):             # mean of the realigned series, every fourth volume
        mean += _read_at(data[..., t], None, spm.apply(transforms[t], grid)).reshape(mean.shape)
    confounds = motion - motion.mean(0)
    result = {"subject": subject, "run": run, "n_volumes": n_all, "motion_mm": float(np.ptp(motion[:, :3], axis=0).max()),
              "spaces": {}}
    fits = {name: design(events[subject, run], *spec, n_all, drop) for name, spec in designs.items()}
    result["trials"] = next(iter(fits.values()))[1]
    for space, target in templates.items():
        sn = spm.normalise(mean, affine, target["template"], target["affine"])
        positions = spm.warp_grid(sn, GRID).reshape(3, -1)
        series = np.empty((data.shape[3], positions.shape[1]), np.float32)
        level = np.empty(data.shape[3])
        for t in range(data.shape[3]):
            vol = _read_at(data[..., t], None, spm.apply(transforms[t], positions)).reshape(GRID_SHAPE)
            vol = spm.smooth(vol.astype(np.float32), SMOOTHING_MM, GRID_AFFINE)
            level[t] = spm.spm_global(vol)
            series[t] = vol.ravel()
        mask = (series > 0.8 * level[:, None]).all(0)
        y = series[:, mask] * (100 / level.mean())
        entry = {"voxels": np.flatnonzero(mask), "fit": sn["correlation"], "betas": {}, "ar": {},
                 "mean": (series.mean(0) / level.mean()).astype(np.float16)}
        for name, (columns, _) in fits.items():
            beta, _, ar, _ = spm.fit_first_level(y.astype(float), columns, confounds, TR, HIGHPASS_S)
            entry["betas"][name], entry["ar"][name] = beta, ar
        result["spaces"][space] = entry
    return result


_shared = {}


def _worker(key):
    return process_run(_shared["files"], _shared["events"], _shared["templates"], *key)


def process_all(files, events, templates, keys, processes=4):
    """process_run over (subject, run) keys in parallel processes."""
    _shared.update(files=files, events=events, templates={
        s: {k: t[k] for k in ("template", "affine")} for s, t in templates.items()})
    with get_context("fork").Pool(processes) as pool:
        return {(r["subject"], r["run"]): r for r in pool.imap_unordered(_worker, keys)}
E
cd entries/stephan-otto-2017; python3 - <<'E'
s=open('spmlike.py').read()
s=s.replace("cutoff=25.0, iterations=16, reg=1.0):","cutoff=25.0, iterations=16, reg=1.0, sep=None):")
s=s.replace("""    that matches the centres of mass, in place of setting the origin by hand.\"\"\"""","""    that matches the centres of mass, in place of setting the origin by hand. `sep` is the spacing
    of the points compared (mm), by default the larger of the two smoothings, as in SPM.\"\"\"""")
s=s.replace("    f = smooth(source.astype(np.float64), fwhm_source, s_aff)\n","    f = smooth(source.astype(np.float64), fwhm_source, s_aff) if fwhm_source else source.astype(np.float64)\n")
s=s.replace("    f /= spm_global(f)\n","    f = f / spm_global(f)\n")
s=s.replace("    sep = max(fwhm_source, fwhm_template, voxel","    sep = sep or max(fwhm_source, fwhm_template, voxel")
s=s.replace("        if (previous - ss) / previous < 1e-6:\n","        if np.isfinite(previous) and (previous - ss) / previous < 1e-6:\n")
open('spmlike.py','w').write(s)
E
cat > $TMPDIR/dev/t7.py <<'E'
import sys,time,resource,re; sys.path.insert(0,sys.argv[1])
import falsememory as fm,numpy as np,spmlike as S,pickle
t=time.time(); F=fm.list_files(); E=fm.read_events(F); T=fm.load_templates(); print('load',time.time()-t,'T1->SRI24 fit',T['SRI24']['sn']['correlation'])
c=[tuple(map(int,m)) for m in re.findall(r'^(-?\d+), (-?\d+), (-?\d+)$',open(sys.argv[2]).read(),re.M)]
sri=np.array(c[0::2]).T; mni=np.array(c[1::2]).T
p=fm.sri24_to_mni(T,sri); d=p-mni; print('pairs mm median',np.median(np.linalg.norm(d,axis=0)),'mean diff',d.mean(1).round(1),'max',np.linalg.norm(d,axis=0).max())
for sp in T: 
    L=T[sp]['labels']; print(sp,(L>0).sum(),[ (T[sp]['names'][v],np.round(fm.GRID_AFFINE[:3,:3]@np.argwhere(L==v).mean(0)+fm.GRID_AFFINE[:3,3]).tolist()) for v in np.unique(L[L>0])[[0,1,40,41]]])
pickle.dump((F,E,T),open(sys.argv[3]+'/base.pkl','wb'))
t=time.time(); r=fm.process_run(F,E,T,'sub-01','01'); print('run',time.time()-t,'maxrss GB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
for sp,e in r['spaces'].items():
    print(sp,'fit',e['fit'],'vox',len(e['voxels']),'ar',e['ar'])
    for n,b in e['betas'].items():
        q=.5*(b['PP']+b['PW']-b['WW']-b['WP']); k=np.argsort(-q)[:3]; xyz=np.array(np.unravel_index(e['voxels'][k],fm.GRID_SHAPE)).T@fm.GRID_AFFINE[:3,:3]+fm.GRID_AFFINE[:3,3]; print(n,q[k].round(2),xyz.tolist())
E
$TMPDIR/dev/v/bin/python $TMPDIR/dev/t7.py $PWD $PWD/../../paper/10.1371-journal.pone.0169551.txt $TMPDIR/dev; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
s=open('spmlike.py').read()
s=s.replace("_MNI_MU = np.array([0.0667, 0.0039, 0.0008, 0.0333, 0.0071, 0.1071])   # spm_affine_priors, 'mni'\n_MNI_ISIG = 1e4 * np.array([","""_MNI_MU = np.array([0.0667, 0.0039, 0.0008, 0.0333, 0.0071, 0.1071])
_MNI_ISIG = 1e4 * np.array([""")
s=s.replace("""    [-0.0163, -0.0116, -0.0060, -0.0440, -0.0062, 0.1144]])
""","""    [-0.0163, -0.0116, -0.0060, -0.0440, -0.0062, 0.1144]])
_a, _b, _c, _d, _e = 0.8876, 0.0784, -0.1749, 5.3894, 0.2655
# spm_affine_priors: a brain to MNI, MNI to a brain, and one brain to another
AFFINE_PRIORS = {"mni": (_MNI_MU, _MNI_ISIG), "imni": (-_MNI_MU, _MNI_ISIG),
                 "subj": (np.zeros(6), 1e3 * np.array([
                     [_a, _b, _b, _c, _b, _c], [_b, _d, _e, _b, _e, _b], [_b, _e, _d, _b, _e, _b],
                     [_c, _b, _b, _a, _b, _c], [_b, _e, _e, _b, _d, _b], [_c, _b, _b, _c, _b, _a]]))}
""")
s=s.replace("def _penalty_terms(m):","def _penalty_terms(m, prior):").replace("""    def log_strain(q):
        t = ""","""    mu, isig = AFFINE_PRIORS[prior]

    def log_strain(q):
        t = """).replace("s[2, 2]]) - _MNI_MU","s[2, 2]]) - mu").replace("return 2 * jac.T @ _MNI_ISIG @ e, 2 * jac.T @ _MNI_ISIG @ jac","return 2 * jac.T @ isig @ e, 2 * jac.T @ isig @ jac")
s=s.replace("scale=1.0, sep=8.0, seed=0):","scale=1.0, sep=8.0, prior=\"mni\", seed=0):").replace("_penalty_terms(m)\n","_penalty_terms(m, prior)\n").replace("and the 'mni' prior are\n","and the prior on zooms and shears are\n")
s=s.replace("reg=1.0, sep=None):","reg=1.0, sep=None, prior=\"mni\"):").replace("f, s_aff, m, sep=sep)","f, s_aff, m, sep=sep, prior=prior)").replace("m, scale, sep=sep / 2)","m, scale, sep=sep / 2, prior=prior)")
s=s.replace("bend * v ** 4 for v in vx] + [np.zeros(4)])","bend * v ** 4 for v in vx] + [np.zeros(4)])").replace("    prior = np.concatenate(","    penalty = np.concatenate(").replace("np.diag(prior * ratio)","np.diag(penalty * ratio)")
s=s.replace("iterations, regularisation 1, 'mni' affine prior (SPM8's defaults).","iterations, regularisation 1 (SPM8's defaults).")
open('spmlike.py','w').write(s)
E
cat > $TMPDIR/dev/t8.py <<'E'
import sys,time,re,pickle; sys.path.insert(0,sys.argv[1])
import falsememory as fm,numpy as np,spmlike as S
from multiprocessing import Pool
c=[tuple(map(int,m)) for m in re.findall(r'^(-?\d+), (-?\d+), (-?\d+)$',open(sys.argv[2]).read(),re.M)]
sri=np.array(c[0::2]).T; mni=np.array(c[1::2]).T
t1=fm.nifti(fm.fetch(fm.SPM_TEMPLATES+'T1.nii')); sp={k:fm.nifti(fm.fetch(fm.SRI24_FILES+k)) for k in('spgr_unstrip.nii.gz',)}
D=lambda i:np.asanyarray(i.dataobj).astype(float).reshape(i.shape[:3])
def f(a):
    prior,sep,o=a; im=sp['spgr_unstrip.nii.gz']; O=fm.SRI24_ORIGIN
    axes=[np.arange(-90,91,2.),np.arange(-126,91,2.),np.arange(-68,85,2.)]; A=np.diag([2.,2,2,1]); A[:3,3]=[x[0] for x in axes]
    g=np.stack(np.meshgrid(*axes,indexing='ij')).reshape(3,-1)
    t=fm._read_at(S.smooth(D(im),8.,im.affine),im.affine,g+O[:,None]).reshape([len(x) for x in axes])
    sn=S.normalise(D(t1),t1.affine,t,A,fwhm_source=0.,sep=sep,prior=prior)
    T={'SRI24':{'sn':sn},'MNI':{'affine':t1.affine}}; d=fm.sri24_to_mni(T,sri)-mni; r=np.linalg.norm(d,axis=0)
    # affine fit between the paper's pairs, for reference
    return a,round(sn['correlation'],3),'median',np.median(r).round(2),'mean diff',d.mean(1).round(1),'after shift',np.median(np.linalg.norm(d-np.median(d,1)[:,None],axis=0)).round(2),'zoom',np.round(np.linalg.svd((t1.affine@sn['affine']@np.linalg.inv(A))[:3,:3])[1],2)
with Pool(4) as p:
    for x in p.imap(f,[(a,s,0) for a in('mni','imni','subj') for s in (8.,4.)]): print(*x)
X=np.vstack([sri,np.ones(sri.shape[1])]); B=np.linalg.lstsq(X.T,mni.T,rcond=None)[0].T; r=np.linalg.norm(B@X-mni,axis=0); print('affine of pairs',B.round(3).tolist(),'resid',np.median(r).round(2),r.max().round(1))
E
$TMPDIR/dev/v/bin/python $TMPDIR/dev/t8.py $PWD $PWD/../../paper/10.1371-journal.pone.0169551.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/t9.py <<'E'
import sys,re; sys.path.insert(0,sys.argv[1])
import falsememory as fm,numpy as np,itertools
tz=fm.nifti(fm.fetch(fm.SRI24_FILES+'tzo116plus.nii.gz')); L=np.asanyarray(tz.dataobj).reshape(tz.shape[:3]).astype(int)
nm={int(l.split()[0]):l.split()[1] for l in fm.fetch(fm.SRI24_FILES+'SRI24-tzo116plus.txt').decode().splitlines() if l.split() and l.split()[0].isdigit() and len(l.split())>1}
# paper's table rows: SRI24 peak and region, parsed from the text
txt=[l.strip() for l in open(sys.argv[2]) if l.strip()]
rx=re.compile(r'^(-?\d+), (-?\d+), (-?\d+)$'); rows=[]
for i,l in enumerate(txt):
    if rx.match(l) and rx.match(txt[i+1]) : rows.append((tuple(map(int,rx.match(l).groups())),txt[i+2]))
KEY={'Fusiform':'Fusiform','Lingual':'Lingual|Calcarine','Middle occ':'Occipital_Mid','Supramarg':'SupraMarg','nferior par':'Parietal_Inf','Inf. par':'Parietal_Inf','Anterior cing':'Cingulum_Ant','front. gyrus':'Frontal_Sup_Medial','Precuneus':'Precuneus','Middle temp':'Temporal_Mid','ngular':'Angular','uperior par':'Parietal_Sup','sup. par':'Parietal_Sup','Amyg':'Amygdala','Inferior occ':'Occipital_Inf','Insula':'Insula','Calcarine':'Calcarine|Lingual','audate':'Caudate','Precentral':'Precentral|Postcentral','Middle front':'Frontal_Mid'}
R=[]
for p,t in rows:
    k=next((v for a,v in KEY.items() if a in t),None)
    if k: R.append((p,t,re.compile('^('+k+')')))
print(len(rows),len(R),[t for p,t in rows if not any(a in t for a in KEY)])
P=np.array([r[0] for r in R]).T; I=np.linalg.inv(tz.affine)
def sc(o):
    v=np.round(I[:3,:3]@(P+np.array(o)[:,None])+I[:3,3:]).astype(int); return [bool(r[2].match(nm.get(L[tuple(q)],'')) and (('_R' in nm[L[tuple(q)]]) == (r[0][0]>0))) for r,q in zip(R,v.T)]
S={o:sum(sc(o)) for o in itertools.product(range(-124,-114),range(120,138),range(60,80))}
m=max(S.values()); b=[o for o,v in S.items() if v==m]; print('best',m,'of',len(R),'n',len(b),'mean',np.mean(b,0).round(1),'range',np.min(b,0),np.max(b,0)); b=np.array([o for o,v in S.items() if v>=m-1]); print('within 1',b.mean(0).round(1),b.min(0),b.max(0))
for o in ((-119,129,69),(-119,129,70),(-119,130,70),(-119,129,72),(-120,129,69)): print(o,S[o],[ (R[i][0],R[i][1]) for i,x in enumerate(sc(o)) if not x])
E
$TMPDIR/dev/v/bin/python $TMPDIR/dev/t9.py $PWD $PWD/../../paper/10.1371-journal.pone.0169551.txt; ls -la $TMPDIR/dev | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/^SRI24_ORIGIN = .*/SRI24_ORIGIN = np.array([-120.0, 130.0, 68.0])/' falsememory.py
cat > $TMPDIR/dev/t10.py <<'E'
import sys,re; sys.path.insert(0,sys.argv[1])
import falsememory as fm,numpy as np,spmlike as S,pickle
from multiprocessing import Pool
c=[tuple(map(int,m)) for m in re.findall(r'^(-?\d+), (-?\d+), (-?\d+)$',open(sys.argv[2]).read(),re.M)]
sri=np.array(c[0::2]).T; mni=np.array(c[1::2]).T; X=np.vstack([sri,np.ones(sri.shape[1])]); B=np.linalg.lstsq(X.T,mni.T,rcond=None)[0].T
F,E,_=pickle.load(open(sys.argv[3]+'/base.pkl','rb')); T=fm.load_templates(); pickle.dump((F,E,T),open(sys.argv[3]+'/base.pkl','wb'))
g=np.stack(np.meshgrid(*fm.GRID,indexing='ij')).reshape(3,-1); L=T['SRI24']['labels'].ravel()
import tarfile,io,nibabel as nib
a=tarfile.open(fileobj=io.BytesIO(fm.fetch(fm.AAL_ARCHIVE)),mode='r:gz'); m=[x for x in a.getmembers() if x.name.endswith('ROI_MNI_V4.nii')][0]; aal=nib.Nifti1Image.from_bytes(a.extractfile(m).read()); A=np.asanyarray(aal.dataobj)
sn=T['SRI24']['sn']; mine=S.apply(T['MNI']['affine'],S.warp_grid(sn,fm.GRID).reshape(3,-1)); pap=B[:,:3]@g+B[:,3:]
inv={v:k for k,v in T['MNI']['names'].items()}
def dice(mm):
    q=fm._labels_at(A,aal.affine,mm); o={}
    for k,n in T['SRI24']['names'].items():
        if n in inv: u,v=L==k,q==inv[n]; o[n]=2*(u&v).sum()/max(1,u.sum()+v.sum())
    return o
d1,d2=dice(mine),dice(pap); print('n',len(d1),'mean dice mine',np.mean(list(d1.values())).round(3),'paper affine',np.mean(list(d2.values())).round(3))
for n in ('Amygdala_L','Amygdala_R','Fusiform_L','Occipital_Inf_L','Parietal_Sup_L','Frontal_Mid_L','Insula_R','Caudate_L','Calcarine_L'): print(n,round(d1[n],2),round(d2[n],2))
d=mine.reshape(3,-1); p=fm.sri24_to_mni(T,sri)-mni; print('to pairs',np.median(np.linalg.norm(p,axis=0)).round(1),p.mean(1).round(1))
keys=[('sub-01','01'),('sub-06','01'),('sub-17','02'),('sub-24','02')]
r=fm.process_all(F,E,T,keys); print({k:{s:(round(e['fit'],3),len(e['voxels'])) for s,e in v['spaces'].items()} for k,v in r.items()})
E
time $TMPDIR/dev/v/bin/python $TMPDIR/dev/t10.py $PWD $PWD/../../paper/10.1371-journal.pone.0169551.txt $TMPDIR/dev
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sL "https://api.github.com/repos/spm/spm8/contents/apriori" | grep '"name"'; cat > $TMPDIR/dev/t11.py <<'E'
import sys,re,io,tarfile; sys.path.insert(0,sys.argv[1])
import falsememory as fm,numpy as np,spmlike as S,nibabel as nib
from multiprocessing import Pool
c=[tuple(map(int,m)) for m in re.findall(r'^(-?\d+), (-?\d+), (-?\d+)$',open(sys.argv[2]).read(),re.M)]
sri=np.array(c[0::2]).T; mni=np.array(c[1::2]).T
R=fm.SPM_TEMPLATES.replace('templates/','apriori/'); O=fm.SRI24_ORIGIN
g=lambda u: fm.nifti(fm.fetch(u))
IM=dict(grey=g(R+'grey.nii'),white=g(R+'white.nii'),bm=g(R+'brainmask.nii'),t1=g(fm.SPM_TEMPLATES+'T1.nii'),gm=g(fm.SRI24_FILES+'pbmap_GM.nii.gz'),wm=g(fm.SRI24_FILES+'pbmap_WM.nii.gz'),br=g(fm.SRI24_FILES+'spgr.nii.gz'),tz=g(fm.SRI24_FILES+'tzo116plus.nii.gz'))
D=lambda i:np.asanyarray(i.dataobj).astype(float).reshape(i.shape[:3])
for k,i in IM.items(): print(k,i.shape,i.affine[:3,3],np.diag(i.affine)[:3],D(i).max())
NM={int(l.split()[0]):l.split()[1] for l in fm.fetch(fm.SRI24_FILES+'SRI24-tzo116plus.txt').decode().splitlines() if len(l.split())>1 and l.split()[0].isdigit()}
a=tarfile.open(fileobj=io.BytesIO(fm.fetch(fm.AAL_ARCHIVE)),mode='r:gz'); M={x.name.split('/')[-1]:x for x in a.getmembers()}; aal=nib.Nifti1Image.from_bytes(a.extractfile(M['ROI_MNI_V4.nii']).read()); A=np.asanyarray(aal.dataobj)
inv={l.split()[1]:int(l.split()[2]) for l in a.extractfile(M['ROI_MNI_V4.txt']).read().decode('latin-1').splitlines() if len(l.split())>=3}
G=np.stack(np.meshgrid(*fm.GRID,indexing='ij')).reshape(3,-1); L=fm._labels_at(D(IM['tz']),IM['tz'].affine,G+O[:,None])
axes=[np.arange(-90,91,2.),np.arange(-126,91,2.),np.arange(-68,85,2.)]; AF=np.diag([2.,2,2,1]); AF[:3,3]=[x[0] for x in axes]
gg=np.stack(np.meshgrid(*axes,indexing='ij')).reshape(3,-1)
def f(x):
    src,tgt,fs,ft,sep,reg=x
    s=IM[src]; sd=D(s)
    if src=='t1': b=IM['bm']; sd=sd*(fm._read_at(D(b),b.affine,S.apply(s.affine,np.stack(np.meshgrid(*[np.arange(n) for n in sd.shape],indexing='ij')).reshape(3,-1))).reshape(sd.shape)/D(b).max())
    t=IM[tgt]; T=fm._read_at(S.smooth(D(t),ft,t.affine),t.affine,gg+O[:,None]).reshape([len(q) for q in axes])
    sn=S.normalise(sd,s.affine,T,AF,fwhm_source=fs,sep=sep,prior='imni',reg=reg)
    mm=S.apply(s.affine,S.warp_grid(sn,fm.GRID).reshape(3,-1)); q=fm._labels_at(A,aal.affine,mm); d={n:2*((L==k)&(q==inv[n])).sum()/max(1,(L==k).sum()+(q==inv[n]).sum()) for k,n in NM.items() if n in inv}
    p=np.concatenate([S.apply(s.affine,S.warp_grid(sn,[[v] for v in pt]).reshape(3,1)) for pt in sri.T.astype(float)],1)-mni
    return x,'corr',round(sn['correlation'],3),'dice',round(np.mean(list(d.values())),3),[round(d[n],2) for n in ('Amygdala_L','Fusiform_L','Caudate_L','Occipital_Inf_L')],'pairs',np.median(np.linalg.norm(p,axis=0)).round(1),p.mean(1).round(1)
with Pool(4) as P:
    for r in P.imap(f,[('grey','gm',0.,8.,8.,1.),('grey','gm',0.,8.,4.,1.),('grey','gm',4.,6.,4.,1.),('t1','br',0.,8.,8.,1.),('grey','gm',8.,8.,8.,1.),('grey','gm',0.,8.,8.,10.),('t1','br',0.,8.,8.,10.),('white','wm',0.,8.,8.,1.)]): print(*r)
E
time $TMPDIR/dev/v/bin/python $TMPDIR/dev/t11.py $PWD $PWD/../../paper/10.1371-journal.pone.0169551.txt
```

Result: the fetched text is not kept.

**Agent**

The skull-free maps fix it: Dice is 0.58, better than the paper's affine at 0.56. I'll use the grey-matter registration. Before the full run I'm profiling one run to cut the time.

**Agent calls Bash**

```bash
python3 - <<'E'
s=open('falsememory.py').read()
s=s.replace('''    no EPI image, so SPM8's EPI template is moved into SRI24 space by normalising SPM8's T1 template
    to the SRI24 T1 image (`sn` maps SRI24 positions to MNI). Labels are the TZO parcellation."""
    epi, t1 = nifti(fetch(SPM_TEMPLATES + "EPI.nii")), nifti(fetch(SPM_TEMPLATES + "T1.nii"))
    spgr = nifti(fetch(SRI24_FILES + "spgr_unstrip.nii.gz"))''','''    no EPI image, so SPM8's EPI template is moved into SRI24 space by normalising SPM8's grey matter
    map to the SRI24 grey matter map (`sn` maps SRI24 positions to MNI). Labels are the TZO
    parcellation. The regularisation of 10 for this one warp was chosen by how well the two label
    maps then overlap, before any result was computed."""
    epi, grey = nifti(fetch(SPM_TEMPLATES + "EPI.nii")), nifti(fetch(SPM_PRIORS + "grey.nii"))
    sri_grey = nifti(fetch(SRI24_FILES + "pbmap_GM.nii.gz"))''')
s=s.replace("spm.smooth(data(spgr), 8.0, spgr.affine), spgr.affine,","spm.smooth(data(sri_grey), 8.0, sri_grey.affine), sri_grey.affine,")
s=s.replace("spm.normalise(data(t1), t1.affine, target, affine, fwhm_source=0.0, sep=8.0)","spm.normalise(data(grey), grey.affine, target, affine, fwhm_source=0.0, sep=8.0, reg=10.0, prior=\"imni\")")
s=s.replace('SRI24_COMMIT =','SPM_PRIORS = SPM_TEMPLATES.replace("templates/", "apriori/")\nSRI24_COMMIT =')
s=s.replace("# SPM's T1 and EPI templates share a grid","# SPM's templates and priors share a grid").replace("t1_affine","mni_affine")
s=s.replace('''brain. This offset (mm) comes from the paper's own 42 pairs of SRI24 and MNI coordinates (the
# notebook's cell on the templates shows the fit).''','''brain. This offset (mm) is the one at which the atlas gives the paper's printed peaks the labels
# the paper gives them (37 of 40; the notebook shows the count and its neighbours).''')
open('falsememory.py','w').write(s)
E
cat > $TMPDIR/dev/t12.py <<'E'
import sys,pickle,cProfile,pstats; sys.path.insert(0,sys.argv[1])
import falsememory as fm
F,E,_=pickle.load(open(sys.argv[2]+'/base.pkl','rb')); T=fm.load_templates(); pickle.dump((F,E,T),open(sys.argv[2]+'/base.pkl','wb')); print('dict',T['SRI24']['sn']['correlation'])
p=cProfile.Profile(); p.enable(); r=fm.process_run(F,E,T,'sub-17','01'); p.disable(); pstats.Stats(p).sort_stats('tottime').print_stats(16)
E
$TMPDIR/dev/v/bin/python $TMPDIR/dev/t12.py $PWD $TMPDIR/dev | cut -c1-120; date -u
```

```
dict 0.9680078293341123
         334407 function calls (334114 primitive calls) in 25.444 seconds

   Ordered by: internal time
   List reduced from 786 to 16 due to restriction <16>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        2    8.042    4.021   10.284    5.142 entries/stephan-otto-201
     1760    4.166    0.002    4.772    0.003 entries/stephan-otto-201
        8    2.101    0.263    4.805    0.601 entries/stephan-otto-201
       32    1.547    0.048    1.547    0.048 entries/stephan-otto-201
     2364    1.059    0.000    1.059    0.000 {built-in method scipy.ndimage._nd_image.correlate1d}
      590    1.001    0.002    5.037    0.009 entries/stephan-otto-201
       32    0.961    0.030    0.961    0.030 {built-in method scipy.linalg._batched_linalg._solve}
        1    0.804    0.804    1.995    1.995 entries/stephan-otto-201
     2240    0.707    0.000    0.707    0.000 {method 'read' of '_ssl._SSLSocket' objects}
       16    0.661    0.041    0.779    0.049 entries/stephan-otto-201
     5914    0.581    0.000    0.581    0.000 {method 'astype' of 'numpy.ndarray' objects}
     2779    0.549    0.000    0.549    0.000 entries/stephan-otto-201
     9231    0.315    0.000    0.315    0.000 {method 'reduce' of 'numpy.ufunc' objects}
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/all.py <<'E'
import sys,pickle,time; sys.path.insert(0,sys.argv[1])
import falsememory as fm
F,E,T=pickle.load(open(sys.argv[2]+'/base.pkl','rb')); t=time.time()
R=fm.process_all(F,E,T,[(s,r) for r in('01','02') for s in fm.SUBJECTS]); pickle.dump(R,open(sys.argv[2]+'/runs.pkl','wb'))
print('min',(time.time()-t)/60)
for k in sorted(R): r=R[k]; print(k,r['n_volumes'],round(r['motion_mm'],2),{s:(round(e['fit'],3),len(e['voxels']),round(e['ar']['impulse'],2)) for s,e in r['spaces'].items()})
E
$TMPDIR/dev/v/bin/python $TMPDIR/dev/all.py $PWD $TMPDIR/dev; ls -la $TMPDIR/dev/*.pkl; date -u
```

```
min 10.214910181363424
('sub-01', '01') 267 1.57 {'SRI24': (0.989, 53580, 0.34), 'MNI': (0.989, 70478, 0.35)}
('sub-01', '02') 267 0.49 {'SRI24': (0.99, 53793, 0.45), 'MNI': (0.989, 70876, 0.43)}
('sub-02', '01') 267 0.87 {'SRI24': (0.988, 54092, 0.49), 'MNI': (0.987, 70716, 0.51)}
('sub-02', '02') 242 1.36 {'SRI24': (0.989, 53372, 0.47), 'MNI': (0.989, 70132, 0.47)}
('sub-03', '01') 265 1.68 {'SRI24': (0.989, 53826, 0.36), 'MNI': (0.988, 70377, 0.39)}
('sub-03', '02') 265 0.79 {'SRI24': (0.99, 53629, 0.34), 'MNI': (0.988, 70381, 0.36)}
('sub-04', '01') 267 0.35 {'SRI24': (0.988, 54333, 0.55), 'MNI': (0.987, 71143, 0.55)}
('sub-04', '02') 265 0.39 {'SRI24': (0.988, 54442, 0.56), 'MNI': (0.986, 71372, 0.56)}
('sub-05', '01') 267 0.82 {'SRI24': (0.987, 53890, 0.51), 'MNI': (0.986, 70920, 0.5)}
('sub-05', '02') 265 1.23 {'SRI24': (0.988, 53918, 0.26), 'MNI': (0.986, 70742, 0.32)}
('sub-06', '01') 267 3.18 {'SRI24': (0.987, 53447, 0.49), 'MNI': (0.986, 70178, 0.47)}
('sub-06', '02') 265 2.83 {'SRI24': (0.987, 53275, 0.39), 'MNI': (0.986, 69900, 0.38)}
('sub-07', '01') 267 1.63 {'SRI24': (0.989, 53991, 0.49), 'MNI': (0.988, 70807, 0.48)}
('sub-07', '02') 265 3.22 {'SRI24': (0.989, 53929, 0.47), 'MNI': (0.988, 70843, 0.47)}
('sub-08', '01') 267 0.48 {'SRI24': (0.988, 53890, 0.52), 'MNI': (0.987, 70398, 0.51)}
('sub-08', '02') 265 0.49 {'SRI24': (0.988, 53954, 0.5), 'MNI': (0.987, 70518, 0.49)}
('sub-09', '01') 265 0.84 {'SRI24': (0.987, 54103, 0.35), 'MNI': (0.986, 71028, 0.41)}
('sub-09', '02') 265 0.53 {'SRI24': (0.987, 54207, 0.49), 'MNI': (0.986, 70808, 0.5)}
('sub-10', '01') 267 0.82 {'SRI24': (0.988, 53451, 0.56), 'MNI': (0.987, 70244, 0.54)}
[... 36 more lines not kept]
```

**Agent**

Full pipeline took 10 minutes, with normalisation fits of 0.98 to 0.99 everywhere. Now a first look at the group maps, and at which candidate run differs from the rest of the sample.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/g1.py <<'E'
import sys,pickle; sys.path.insert(0,sys.argv[1])
import falsememory as fm,spmlike as S,numpy as np,pandas as pd,time
R=pickle.load(open(sys.argv[2]+'/runs.pkl','rb')); F,E,T=pickle.load(open(sys.argv[2]+'/base.pkl','rb')); P=fm.read_participants(F)
V=int(np.prod(fm.GRID_SHAPE))
def img(s,r,sp,d,w):
    e=R[s,r]['spaces'][sp]; b=e['betas'][d]; w={k:v for k,v in w.items() if k in b}
    pos=sum(v for v in w.values() if v>0); neg=-sum(v for v in w.values() if v<0)
    o=np.full(V,np.nan); o[e['voxels']]=sum((v/(pos if v>0 else neg))*b[k] for k,v in w.items()); return o
def one(subs,r,sp,d,w):
    Y=np.stack([img(s,r,sp,d,w) for s in subs]); m=np.isfinite(Y).all(0); c=P.loc[subs,['Sex','IQverbal']].values.astype(float); X=np.hstack([np.ones((len(subs),1)),c-c.mean(0)])
    return S.group_test(Y[:,m],X,np.array([1.,0,0]),m.reshape(fm.GRID_SHAPE))
def show(res,u,sp,n=6,mn=1):
    L=T[sp]['labels'];N=T[sp]['names']
    for c in S.clusters(res,u,fm.GRID_AFFINE)[:n]:
        print('   ',c['size'],'p=%.3g'%c['p'],[(k['mm'].astype(int).tolist(),round(k['t'],1),N.get(L[tuple(np.round((k['mm']-fm.GRID_AFFINE[:3,3])/3).astype(int))],'-')) for k in c['peaks']])
PW={'PP':1,'PW':1,'WW':-1,'WP':-1}
enc=[s for s in fm.SUBJECTS if s!='sub-20']; rec=[s for s in fm.SUBJECTS if s not in('sub-02','sub-24')]
for d in fm.DESIGNS:
    t=time.time(); r=one(enc,'01','SRI24',d,PW); u=S.voxel_threshold(.05,r['df'],r['resels'],r['mask'].sum()); print(d,'P>W FWHM vox',r['fwhm'].round(2),'resels',r['resels'].round(0),'u',round(u,2),'max t',r['t'].max().round(1),time.time()-t); show(r,u,'SRI24')
# leave-one-out similarity
for r,cands in (('01',PW),('02',{'PP':1,'WP':1,'WW':-1,'PW':-1}),('01','all'),('02','all')):
    w=cands if cands!='all' else None
    I={}
    for s in fm.SUBJECTS:
        if w: I[s]=img(s,r,'SRI24','impulse',w)
        else:
            e=R[s,r]['spaces']['SRI24']; b=e['betas']['impulse']; o=np.full(V,np.nan); o[e['voxels']]=np.mean([b[k] for k in b],0); I[s]=o
    M=np.isfinite(np.stack(list(I.values()))).all(0); Y={s:v[M] for s,v in I.items()}
    c={s:np.corrcoef(Y[s],np.mean([Y[q]/Y[q].std() for q in Y if q!=s],0))[0,1].round(2) for s in Y}; print(r,'LOO corr',cands if cands=='all' else 'contrast',sorted(c.items(),key=lambda x:x[1])[:8],{k:c[k] for k in('sub-20','sub-23','sub-21','sub-24','sub-02','sub-11')})
E
$TMPDIR/dev/v/bin/python $TMPDIR/dev/g1.py $PWD $TMPDIR/dev
```

```
impulse P>W FWHM vox [4.88 4.99 4.52] resels [  1.  32. 220. 397.] u 6.15 max t 14.4 0.10326027870178223
    480 p=8.66e-25 [([24, -67, -13], 14.4, 'Fusiform_R'), ([30, -79, -22], 11.4, 'Occipital_Inf_R'), ([24, -49, -10], 7.8, 'Lingual_R')]
    273 p=1.2e-17 [([-21, -70, -16], 13.7, 'Fusiform_L')]
    117 p=6.67e-11 [([-3, -91, -19], 10.3, 'Lingual_L'), ([6, -88, -19], 9.3, 'Lingual_R')]
    16 p=0.000225 [([-27, -91, -4], 6.9, 'Occipital_Mid_L')]
    6 p=0.00304 [([27, -88, 5], 6.7, 'Occipital_Mid_R')]
3.5 s P>W FWHM vox [5.13 5.19 4.8 ] resels [  1.  30. 200. 342.] u 6.07 max t 18.5 0.09310317039489746
    676 p=2.64e-27 [([24, -67, -10], 18.5, 'Background'), ([30, -79, -22], 11.1, 'Occipital_Inf_R'), ([30, -91, -4], 7.8, 'Occipital_Mid_R')]
    449 p=2.87e-21 [([-24, -70, -16], 18.2, 'Fusiform_L'), ([-21, -79, -22], 11.2, 'Lingual_L'), ([-18, -49, -10], 9.5, 'Lingual_L')]
    117 p=7.18e-10 [([0, -88, -19], 10.9, 'Lingual_L')]
    64 p=2.86e-07 [([-33, -88, -4], 8.8, 'Occipital_Mid_L')]
    1 p=0.0238 [([9, -100, -1], 6.3, 'Calcarine_R')]
    1 p=0.0238 [([12, -103, -4], 6.2, 'Occipital_Sup_R')]
impulse, times as given P>W FWHM vox [5.02 5.04 4.63] resels [  1.  31. 212. 373.] u 6.12 max t 8.7 0.09382367134094238
    159 p=2.2e-12 [([9, -97, 2], 8.3, 'Cuneus_R'), ([-6, -85, -4], 7.8, 'Calcarine_L'), ([9, -79, -7], 7.2, 'Calcarine_R')]
    60 p=1.98e-07 [([24, -46, -13], 8.7, 'Lingual_R')]
    11 p=0.000918 [([-15, -100, -1], 6.6, 'Occipital_Sup_L')]
    6 p=0.00349 [([30, -91, 2], 6.7, 'Occipital_Mid_R')]
    2 p=0.014 [([-21, -52, -16], 6.5, 'Lingual_L')]
3.5 s, times as given P>W FWHM vox [5.22 5.23 4.76] resels [  1.  30. 197. 336.] u 6.07 max t 6.8 0.09067416191101074
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > grouptests.py <<'E'
"""The paper's group tests on the condition estimates of falsememory.py, one entry per fMRI claim.

Contrasts, samples, covariates, thresholds and regions are those of the claims file
(claims/stephan-otto-2017.yaml), which cites the Methods and Tables 1 to 4. Printed peaks are the
SRI24 and MNI columns of those tables. The readings O1 to O5 are the claims file's:

  O1 duration   (a) impulse, (b) 3.5 s
  O2 space      (a) SRI24, (b) MNI
  O3 variance   (a) unequal, (b) equal
  O4 matching   (a) a listed local maximum carries the region's label, (b) a cluster voxel lies
                within 8 mm of a printed peak
  O5 auditory   (a) LSHS items 4, 5, 7, 9, 10, (b) verbal items 4, 9, 10, (c) non-verbal items 5, 7

Two more choices are assumptions of this attempt, each run both ways: the event clock (4 s earlier,
or as given) and which run was left out for machine errors where the paper's subgroup sizes allow
two (EXCLUDED).
"""

from __future__ import annotations

import itertools
from multiprocessing import get_context

import numpy as np
import pandas as pd

import falsememory as fm
import spmlike as spm

# The paper leaves out one encoding run (low imagery) and two recall runs (imagery score 2). Its
# subgroup sizes for hallucination and delusion proneness leave the candidates below; sub-02's
# recall run is cut short. The first option is the assumption, the second the variant.
EXCLUDED = {"01": {"assumed": ["sub-23"], "other candidate": ["sub-20"]},
            "02": {"assumed": ["sub-02", "sub-21"], "other candidate": ["sub-02", "sub-24"]}}
AUDITORY = {"sum": ["LSHSvoice_items4910", "LSHSaudit_items57"], "verbal": ["LSHSvoice_items4910"],
            "non-verbal": ["LSHSaudit_items57"]}
CONTRASTS = {
    "P > W": {"PP": 1, "PW": 1, "WW": -1, "WP": -1}, "W > P": {"PP": -1, "PW": -1, "WW": 1, "WP": 1},
    "PP > PW": {"PP": 1, "PW": -1}, "WW > WP": {"WW": 1, "WP": -1}, "WW > PP": {"WW": 1, "PP": -1},
    "WP > WW": {"WP": 1, "WW": -1}, "WP > PP": {"WP": 1, "PP": -1}, "PP > WW": {"PP": 1, "WW": -1}}
FWE = "voxel FWE"

# claim: run, contrast, voxel threshold, and clusters of regions. A region is (name, atlas labels,
# printed SRI24 peak, printed MNI peak).
PRESENCE = {
    "table1-pictures-over-words": ("01", "P > W", FWE, None, [
        ("Fusiform L", ["Fusiform_L"], (-27, -70, -16), (-30, -73, -6)),
        ("Fusiform R", ["Fusiform_R"], (24, -64, -13), (28, -72, -6)),
        ("Lingual R/L", ["Lingual_L", "Lingual_R"], (-3, -85, -19), (-4, -89, -6)),
        ("Mid. occipital L", ["Occipital_Mid_L"], (-33, -82, -4), (-37, -82, 11))]),
    "table1-words-over-pictures": ("01", "W > P", 3.0, None, [
        ("Supramarginal R", ["SupraMarginal_R"], (57, -49, 32), (62, -40, 45)),
        ("Inf. parietal R", ["Parietal_Inf_R"], (45, -52, 44), (49, -41, 59))]),
    "table1-encoding-pictures-loc": ("01", "PP > PW", 3.0, None, [
        ("LOC L", [], (-39, -64, -13), (-43, -66, -4)),
        ("LOC R", [], (36, -64, -13), (38, -66, -3))]),
    "table1-encoding-words-over-pictures": ("01", "WW > PP", 3.0, None, [
        ("Ant. cingulate R", ["Cingulum_Ant_R"], (12, 23, 26), (13, 32, 20)),
        ("Med. sup. frontal L", ["Frontal_Sup_Medial_L"], (-6, 23, 32), (6, 33, 27)),
        ("Precuneus R/L", ["Precuneus_R", "Precuneus_L"], (3, -73, 26), (-5, -67, 43)),
        ("Mid. temporal R", ["Temporal_Mid_R"], (48, -61, 2), (52, -59, 13)),
        ("Angular R", ["Angular_R"], (48, -70, 20), (52, -65, 36)),
        ("Inf. parietal R", ["Parietal_Inf_R"], (39, -52, 35), (42, -43, 49)),
        ("Mid. temporal L", ["Temporal_Mid_L"], (-63, -34, -7), (-69, -34, -5)),
        ("Angular L (not judged)", ["Angular_L"], (-45, -67, 20), (-50, -62, 35))]),
    "table1-false-memory-over-pp": ("01", "WP > PP", 3.0, None, [
        ("Supramarginal R", ["SupraMarginal_R"], (57, -49, 29), (63, -41, 41)),
        ("Sup. parietal R", ["Parietal_Sup_R"], (36, -67, 41), (39, -57, 60))]),
    "table2-imagery-wp-ww": ("01", "WP > WW", 4.0, "imagery", [
        ("Amygdala R", ["Amygdala_R"], (30, -1, -13), (33, -1, -19)),
        ("Amygdala L", ["Amygdala_L"], (-27, -4, -13), (-29, -4, -19)),
        ("Inf. occipital L", ["Occipital_Inf_L"], (-39, -67, -22), (-43, -71, -14))]),
    "table2-imagery-wp-pp": ("01", "WP > PP", 4.0, "imagery", [
        ("Amygdala L", ["Amygdala_L"], (-30, -7, -16), (-33, -8, -21)),
        ("Insula R", ["Insula_R"], (39, -10, 11), (42, -5, 11)),
        ("Inf. occipital L", ["Occipital_Inf_L"], (-39, -70, -25), (-43, -75, -16)),
        ("Precuneus R/L", ["Precuneus_R", "Precuneus_L"], (3, -67, 5), (3, -65, 18))]),
    "table3-recall-pp-pw": ("02", "PP > PW", 3.9, None, [
        ("Calcarine/lingual L", ["Calcarine_L", "Lingual_L"], (-6, -88, -16), (-7, -91, -1)),
        ("Caudate R", ["Caudate_R"], (6, 11, 2), (7, 14, -5)),
        ("Caudate L", ["Caudate_L"], (-9, 2, 8), (-10, 6, 4)),
        ("Precuneus L", ["Precuneus_L"], (-6, -79, 23), (-7, -73, 41)),
        ("Inf. parietal L", ["Parietal_Inf_L"], (-42, -67, 35), (-46, -59, 52)),
        ("Angular L", ["Angular_L"], (-39, -67, 23), (-43, -61, 38))]),
    "table3-recall-pp-ww": ("02", "PP > WW", 4.0, None, [
        ("Caudate L", ["Caudate_L"], (-15, -4, 23), (-16, 3, 23)),
        ("Caudate R", ["Caudate_R"], (9, -4, 14), (10, 2, 13)),
        ("Calcarine/lingual L", ["Calcarine_L", "Lingual_L"], (-6, -88, -16), (-7, -91, -1))]),
    "table4-imagery-pp-ww": ("02", "PP > WW", 3.8, "imagery", [
        ("Precentral L", ["Precentral_L"], (-30, -43, 50), (-33, -31, 64)),
        ("Postcentral L", ["Postcentral_L"], (-30, -43, 50), (-33, -31, 64))]),
    "table4-imagery-wp-ww": ("02", "WP > WW", 4.0, "imagery", [
        ("Mid. frontal L", ["Frontal_Mid_L"], (-36, 17, 38), (-39, 28, 35)),
        ("Inf. parietal L", ["Parietal_Inf_L"], (-36, -64, 38), (-40, -55, 55)),
        ("Sup. parietal L", ["Parietal_Sup_L"], (-21, -70, 38), (-23, -61, 56)),
        ("Inf. parietal R", ["Parietal_Inf_R"], (30, -61, 29), (32, -53, 44)),
        ("Sup. parietal R", ["Parietal_Sup_R"], (27, -64, 41), (29, -54, 59))]),
    "table4-imagery-wp-pp": ("02", "WP > PP", 4.0, "imagery", [
        ("Inf. parietal L", ["Parietal_Inf_L"], (-36, -61, 38), (-40, -52, 54)),
        ("Sup. parietal L", ["Parietal_Sup_L"], (-24, -67, 38), (-27, -58, 56))]),
}
# Items the criteria count: several regions of one printed cluster count once, by any of them.
ITEMS = {"table1-encoding-words-over-pictures": [["Ant. cingulate R", "Med. sup. frontal L"], ["Precuneus R/L"],
                                                 ["Mid. temporal R", "Angular R", "Inf. parietal R"], ["Mid. temporal L"]],
         "table3-recall-pp-pw": [["Calcarine/lingual L"], ["Caudate R"], ["Caudate L"], ["Precuneus L"],
                                 ["Inf. parietal L", "Angular L"]]}
ABSENCE = {
    "table1-encoding-words-none": ("01", ["WW > WP"], None),
    "table1-false-memory-none-over-ww": ("01", ["WP > WW"], None),
    "table2-imagery-correct-none": ("01", ["PP > PW", "WW > WP", "WW > PP"], "imagery"),
    "encoding-hallucination-none": ("01", ["WP > WW", "WP > PP"], "hallucination"),
    "encoding-delusion-none": ("01", ["WP > WW", "WP > PP"], "delusion"),
    "table3-recall-ww-none": ("02", ["WW > WP", "WW > PP"], None),
    "table3-recall-false-none": ("02", ["WP > WW", "WP > PP"], None),
    "table4-imagery-correct-none": ("02", ["PP > PW", "WW > WP", "WW > PP"], "imagery"),
    "recall-hallucination-none": ("02", ["WP > WW", "WP > PP"], "hallucination"),
    "recall-delusion-none": ("02", ["WP > WW", "WP > PP"], "delusion"),
}


class Study:
    """The participants' scores, the first-level results and the atlas labels."""

    def __init__(self, participants, runs, templates):
        self.people, self.runs = participants, runs
        self.labels = {s: (t["labels"], t["names"]) for s, t in templates.items()}

    def sample(self, run, excluded="assumed"):
        return [s for s in fm.SUBJECTS if s not in EXCLUDED[run][excluded]]

    def groups(self, subjects, kind):
        """1 for the high and 0 for the low group, NaN for neither (Methods, Scales)."""
        p = self.people.loc[subjects]
        if kind == "imagery":
            return p.VisScore_high
        score = p.LSHS_14 if kind == "hallucination" else p.DELUproneness
        return pd.Series(np.select([score >= 6, score <= 2], [1.0, 0.0], np.nan), p.index)

    def covariates(self, subjects, kind, auditory):
        p = self.people.loc[subjects]
        columns = [p.Sex, p.IQverbal]
        if kind in ("imagery", "delusion"):
            columns.append(p[AUDITORY[auditory]].sum(axis=1))
        if kind in ("imagery", "hallucination"):
            columns.append(p.DELUproneness)
        if kind in ("hallucination", "delusion"):
            columns.append(p.VisualScore)
        c = np.stack([np.asarray(x, float) for x in columns], 1)
        return c - c.mean(0)

    def contrast_image(self, subject, run, space, design, weights, by_trials=False):
        """One participant's contrast on the full grid, NaN outside the analysed voxels. Event types
        a participant lacks are left out of their side; None when a side has none left."""
        result = self.runs[subject, run]
        entry = result["spaces"][space]
        betas = entry["betas"][design]
        out = 0
        for sign in (1, -1):
            side = [c for c, w in weights.items() if w == sign and c in betas]
            if not side:
                return None
            w = np.array([result["trials"][c] if by_trials else 1.0 for c in side], float)
            out = out + sign * sum(wi * betas[c] for wi, c in zip(w / w.sum(), side))
        image = np.full(int(np.prod(fm.GRID_SHAPE)), np.nan, np.float32)
        image[entry["voxels"]] = out
        return image

    def test(self, run, contrast, kind=None, design="impulse", space="SRI24", variance="unequal",
             auditory="sum", excluded="assumed", by_trials=False):
        """The one-sample test (kind None) or the high > low test of one subgroup pair."""
        subjects = self.sample(run, excluded)
        if kind:
            g = self.groups(subjects, kind)
            subjects = list(g[g.notna()].index)
        images = {s: self.contrast_image(s, run, space, design, CONTRASTS[contrast], by_trials) for s in subjects}
        subjects = [s for s in subjects if images[s] is not None]
        y = np.stack([images[s] for s in subjects])
        mask = np.isfinite(y).all(0)
        y = y[:, mask].astype(float)
        covariates = self.covariates(subjects, kind, auditory)
        if kind:
            g = self.groups(subjects, kind).values
            x = np.hstack([np.stack([g == 1, g == 0], 1).astype(float), covariates])
            c = np.array([1.0, -1.0] + [0.0] * covariates.shape[1])
            result = spm.group_test(y, x, c, mask.reshape(fm.GRID_SHAPE), g if variance == "unequal" else None)
            result["n_groups"] = (int((g == 1).sum()), int((g == 0).sum()))
        else:
            x = np.hstack([np.ones((len(y), 1)), covariates])
            result = spm.group_test(y, x, np.array([1.0] + [0.0] * covariates.shape[1]), mask.reshape(fm.GRID_SHAPE))
            result["n_groups"] = (len(y),)
        return result

    def label(self, space, mm):
        labels, names = self.labels[space]
        index = tuple(np.round((np.asarray(mm) - fm.GRID_AFFINE[:3, 3]) / 3).astype(int))
        return names.get(int(labels[index]), "none")

    def cluster_table(self, result, threshold, space, sign=1):
        rows = []
        for c in spm.clusters(result, threshold, fm.GRID_AFFINE, sign):
            rows.append({"voxels": c["size"], "p_FWE": c["p"], "peak_T": c["peaks"][0]["t"],
                         "peaks": "; ".join(f"({', '.join(str(int(v)) for v in k['mm'])}) {self.label(space, k['mm'])}" for k in c["peaks"])})
        return pd.DataFrame(rows, columns=["voxels", "p_FWE", "peak_T", "peaks"])


def match_regions(study, result, threshold, space, regions):
    """Whether each region is found, by O4 (a) and O4 (b), in clusters with FWE p < 0.05; and the
    lowest p of any cluster within 8 mm of the printed peak."""
    found = {}
    all_clusters = spm.clusters(result, threshold, fm.GRID_AFFINE)
    for name, labels, sri, mni in regions:
        peak = np.array(sri if space == "SRI24" else mni, float)
        near = [c for c in all_clusters if np.linalg.norm(c["mm"] - peak, axis=1).min() <= 8]
        by_label = any(c["p"] < 0.05 and any(study.label(space, k["mm"]) in labels for k in c["peaks"]) for c in all_clusters)
        found[name] = {"a": by_label, "b": any(c["p"] < 0.05 for c in near), "near_p": min([c["p"] for c in near], default=np.nan)}
    return found


def verdict(claim, found, how):
    """The criterion's outcome for one reading, and how many of its items are found."""
    regions = [r[0] for r in PRESENCE[claim][4]]
    if claim == "table1-encoding-pictures-loc":
        left, right = found["LOC L"]["b"], np.isfinite(found["LOC R"]["near_p"])
        n, total = int(left) + int(right), 2
    else:
        items = ITEMS.get(claim, [[r] for r in regions])
        n, total = sum(any(found[r][how] for r in item) for item in items), len(items)
    return ("reproduced" if n == total else "partially_reproduced" if n else "not_reproduced"), n, total


_context = {}


def _presence_job(job):
    study = _context["study"]
    claim, clock, excluded, design, space, variance, auditory, threshold = job
    run, contrast, u, kind, regions = PRESENCE[claim]
    name = design if clock == "4 s earlier" else design + ", times as given"
    result = study.test(run, contrast, kind, name, space, variance or "unequal", auditory or "sum", excluded)
    u = threshold or u
    if u == FWE:
        u = spm.voxel_threshold(0.05, result["df"], result["resels"], int(result["mask"].sum()))
    found = match_regions(study, result, u, space, regions)
    rows = []
    for how in ("a", "b"):
        if claim == "table1-encoding-pictures-loc" and how == "a":
            continue
        outcome, n, total = verdict(claim, found, how)
        rows.append({"claim": claim, "clock": clock, "excluded": excluded, "O1 duration": design, "O2 space": space,
                     "O3 variance": variance or "", "O5 auditory": auditory or "", "O4 matching": how,
                     "T": round(float(u), 2), "n": "/".join(map(str, result["n_groups"])), "df": result["df"],
                     "found": f"{n}/{total}", "outcome": outcome,
                     "regions": ", ".join(r for r in found if found[r][how]),
                     "near_p": {r: found[r]["near_p"] for r in found}})
    return rows


def _absence_job(job):
    study = _context["study"]
    claim, contrast, clock, excluded, design, space, variance, auditory, direction = job
    run, _, kind = ABSENCE[claim]
    name = design if clock == "4 s earlier" else design + ", times as given"
    result = study.test(run, contrast, kind, name, space, variance or "unequal", auditory or "sum", excluded)
    table = study.cluster_table(result, 3.0, space, 1 if direction == "stated" else -1)
    row = {"claim": claim, "contrast": contrast, "direction": direction, "clock": clock, "excluded": excluded,
           "O1 duration": design, "O2 space": space, "O3 variance": variance or "", "O5 auditory": auditory or "",
           "n": "/".join(map(str, result["n_groups"])), "significant": int((table.p_FWE < 0.05).sum())}
    if len(table):
        top = table.sort_values("p_FWE").iloc[0]
        row.update({"largest": int(top.voxels), "p_FWE": float(top.p_FWE), "peak_T": round(float(top.peak_T), 2), "peaks": top.peaks})
    return [row]


def _readings(kind, auditory=True):
    clocks, excluded = ("4 s earlier", "as given"), ("assumed", "other candidate")
    base = [clocks, excluded, ("impulse", "3.5 s"), ("SRI24", "MNI")]
    if kind:
        base += [("unequal", "equal"), tuple(AUDITORY) if auditory else (None,)]
    else:
        base += [(None,), (None,)]
    return itertools.product(*base)


def run_all(study, processes=4):
    """Every reading of every fMRI claim. Returns the presence and absence tables."""
    _context["study"] = study
    presence = [(c, *r, None) for c, spec in PRESENCE.items() for r in _readings(spec[3])]
    absence = [(c, contrast, *r, d) for c, (_, contrasts, kind) in ABSENCE.items() for contrast in contrasts
               for r in _readings(kind, kind != "hallucination") for d in ("stated", "reverse")]
    with get_context("fork").Pool(processes) as pool:
        a = [row for rows in pool.map(_presence_job, presence, chunksize=4) for row in rows]
        b = [row for rows in pool.map(_absence_job, absence, chunksize=4) for row in rows]
    return pd.DataFrame(a), pd.DataFrame(b)
E
cat > $TMPDIR/dev/g2.py <<'E'
import sys,pickle,time; sys.path.insert(0,sys.argv[1]); D=sys.argv[2]
import falsememory as fm, grouptests as gt, pandas as pd
R=pickle.load(open(D+'/runs.pkl','rb')); F,E,T=pickle.load(open(D+'/base.pkl','rb')); P=fm.read_participants(F)
st=gt.Study(P,R,T); t=time.time(); a,b=gt.run_all(st); print('min',(time.time()-t)/60,len(a),len(b)); a.to_pickle(D+'/a.pkl'); b.to_pickle(D+'/b.pkl')
E
time $TMPDIR/dev/v/bin/python $TMPDIR/dev/g2.py $PWD $TMPDIR/dev
```

```
min 1.59586763381958 1168 2368

real	1m37.181s
user	5m21.226s
sys	0m55.140s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/s1.py <<'E'
import sys,pandas as pd; D=sys.argv[1]; pd.set_option('display.width',250,'display.max_columns',40,'display.max_colwidth',120)
a=pd.read_pickle(D+'/a.pkl'); b=pd.read_pickle(D+'/b.pkl')
A=(a.clock=='4 s earlier')&(a.excluded=='assumed')
pd.set_option('display.max_rows',500)
for c,g in a[A].groupby('claim',sort=False):
    dec=g[(g['O1 duration']=='impulse')&(g['O2 space']=='SRI24')&(g['O3 variance'].isin(['','unequal']))&(g['O5 auditory'].isin(['','sum']))]
    print('##',c,'n',dec.n.iloc[0],'df',dec.df.iloc[0],'outcomes',g.outcome.value_counts().to_dict()); print(dec[['O4 matching','T','found','outcome','regions','near_p']].to_string(index=False,header=False))
    if g['O3 variance'].iloc[0]=='': print(g[['O1 duration','O2 space','O4 matching','T','found','regions']].to_string(index=False,header=False))
    else: print(g.groupby(['O1 duration','O2 space','O3 variance','O5 auditory','O4 matching']).found.first().unstack([0,1,4]).to_string())
    o=a[(a.claim==c)&~A]; print('  other clock/excluded:',o.groupby(['clock','excluded']).outcome.value_counts().to_dict())
E
$TMPDIR/dev/v/bin/python $TMPDIR/dev/s1.py $TMPDIR/dev
```

```
## table1-pictures-over-words n 25 df 22 outcomes {'reproduced': 7, 'partially_reproduced': 1}
a 6.15 4/4 reproduced Fusiform L, Fusiform R, Lingual R/L, Mid. occipital L {'Fusiform L': 2.364371534610814e-18, 'Fusiform R': 5.708020155148852e-26, 'Lingual R/L': 1.3532376618036833e-11, 'Mid. occipital L': 4.050162979151623e-06}
b 6.15 4/4 reproduced Fusiform L, Fusiform R, Lingual R/L, Mid. occipital L {'Fusiform L': 2.364371534610814e-18, 'Fusiform R': 5.708020155148852e-26, 'Lingual R/L': 1.3532376618036833e-11, 'Mid. occipital L': 4.050162979151623e-06}
impulse SRI24 a 6.15 4/4 Fusiform L, Fusiform R, Lingual R/L, Mid. occipital L
impulse SRI24 b 6.15 4/4 Fusiform L, Fusiform R, Lingual R/L, Mid. occipital L
impulse   MNI a 6.28 4/4 Fusiform L, Fusiform R, Lingual R/L, Mid. occipital L
impulse   MNI b 6.28 4/4 Fusiform L, Fusiform R, Lingual R/L, Mid. occipital L
  3.5 s SRI24 a 6.08 3/4              Fusiform L, Fusiform R, Mid. occipital L
  3.5 s SRI24 b 6.08 4/4 Fusiform L, Fusiform R, Lingual R/L, Mid. occipital L
  3.5 s   MNI a 6.22 4/4 Fusiform L, Fusiform R, Lingual R/L, Mid. occipital L
  3.5 s   MNI b 6.22 4/4 Fusiform L, Fusiform R, Lingual R/L, Mid. occipital L
  other clock/excluded: {('4 s earlier', 'other candidate', 'reproduced'): 7, ('4 s earlier', 'other candidate', 'partially_reproduced'): 1, ('as given', 'assumed', 'not_reproduced'): 5, ('as given', 'assumed', 'partially_reproduced'): 3, ('as given', 'other candidate', 'not_reproduced'): 5, ('as given', 'other candidate', 'partially_reproduced'): 3}
## table1-words-over-pictures n 25 df 22 outcomes {'not_reproduced': 4, 'partially_reproduced': 2, 'reproduced': 2}
a 3.0 0/2 not_reproduced  {'Supramarginal R': 0.4508834652496554, 'Inf. parietal R': 0.4508834652496554}
b 3.0 0/2 not_reproduced  {'Supramarginal R': 0.4508834652496554, 'Inf. parietal R': 0.4508834652496554}
impulse SRI24 a 3.0 0/2                                 
impulse SRI24 b 3.0 0/2                                 
impulse   MNI 
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/s2.py <<'E'
import sys,pandas as pd; D=sys.argv[1]; pd.set_option('display.width',250,'display.max_columns',40,'display.max_colwidth',100,'display.max_rows',500)
b=pd.read_pickle(D+'/b.pkl'); b['ok']=b.significant==0
A=(b.clock=='4 s earlier')&(b.excluded=='assumed')
for (c,d),g in b.groupby(['claim','direction'],sort=False):
    k=[x for x in ('clock','excluded','O1 duration','O2 space','O3 variance','O5 auditory')]
    al=g.groupby(k).ok.all()
    m=g[A.loc[g.index]&(g['O1 duration']=='impulse')&(g['O2 space']=='SRI24')&g['O3 variance'].isin(['','unequal'])&g['O5 auditory'].isin(['','sum'])]
    print('##',c,d,'| readings with no cluster:',int(al.sum()),'of',len(al),'| assumed clock+runs:',int(al.loc['4 s earlier','assumed'].sum()),'of',len(al.loc['4 s earlier','assumed']))
    print(m[['contrast','n','significant','largest','p_FWE','peak_T','peaks']].to_string(index=False,header=False))
E
$TMPDIR/dev/v/bin/python $TMPDIR/dev/s2.py $TMPDIR/dev
```

```
## table1-encoding-words-none stated | readings with no cluster: 16 of 16 | assumed clock+runs: 4 of 4
WW > WP 24 0 14.0 0.983519 3.69 (27, -64, -22) Fusiform_R
## table1-encoding-words-none reverse | readings with no cluster: 16 of 16 | assumed clock+runs: 4 of 4
WW > WP 24 0 25.0 0.920103 4.36 (-30, -76, 38) Parietal_Sup_L
## table1-false-memory-none-over-ww stated | readings with no cluster: 16 of 16 | assumed clock+runs: 4 of 4
WP > WW 24 0 25.0 0.920103 4.36 (-30, -76, 38) Parietal_Sup_L
## table1-false-memory-none-over-ww reverse | readings with no cluster: 16 of 16 | assumed clock+runs: 4 of 4
WP > WW 24 0 14.0 0.983519 3.69 (27, -64, -22) Fusiform_R
## table2-imagery-correct-none stated | readings with no cluster: 74 of 96 | assumed clock+runs: 14 of 24
PP > PW 7/8 2 339.0 0.001786 8.41 (15, -10, -16) ParaHippocampal_R; (27, -19, -22) ParaHippocampal_R; (9, -13, -10) Background
WW > WP 7/8 0  20.0 0.999064 4.28                                                                    (-15, -37, 26) Background
WW > PP 7/8 0  25.0 0.993596 6.18                                                                   (-24, 5, 41) Frontal_Mid_L
## table2-imagery-correct-none reverse | readings with no cluster: 60 of 96 | assumed clock+runs: 16 of 24
PP > PW 7/8 0 34.0 0.975539 6.49                                                                (0, -19, 26) Background
WW > WP 7/8 0 90.0 0.518225 5.39 (-30, -4, -16) Background; (-51, -1, -22) Temporal_Mid_L; (-36, 2, -25) Temporal_Inf_L
WW > PP 7/8 0 74.0 0.447581 5.52         (3, -46, -46) Cerebelum_9_R; (9, -28, -43) Background; (0, -25, -40) Pons_x119
## encoding-hallucination-none stated | readings with no cluster: 32 of 32 | assumed clock+runs: 8 of 8
WP > WW 8/8 0 15.0 0.999409 5.94 (15, -64, 53) Parietal_Sup_R
WP > PP 8/8 0  7.0 0.999992 5.04    (12, -64, 53) Precuneus_R
## encoding-hallucination-none reverse | readings with no cluster: 32 of 32 | assumed clock+runs: 8 of 8
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
s=open('spmlike.py').read()
s=s.replace('prior="mni", seed=0):','prior="mni"):').replace("    rng = np.random.default_rng(seed)\n\n","").replace("        return g + rng.random(g.shape) * 0.5        # SPM jitters the points in the same way\n","        return g + 0.25        # SPM jitters the points by 0 to 0.5 voxel; the mean is used here\n")
open('spmlike.py','w').write(s)
f=open('falsememory.py').read()
f=f.replace('''    n_all = data.shape[3]
''','''    n_all = data.shape[3]
    head = data.mean(3)
    head = head > 0.8 * spm.spm_global(head)
    signal = data[head].mean(0)                      # of all stored volumes, for the quality check
''').replace('''"motion_mm": float(np.ptp(motion[:, :3], axis=0).max()),
''','''"motion_mm": float(np.ptp(motion[:, :3], axis=0).max()),
              "signal": 100 * signal / np.median(signal),
''')
f+='''

# ---------------------------------------------------------------------------------------------
# Do the images share the clock of the events?
# ---------------------------------------------------------------------------------------------
SHIFTS = np.arange(-16, 17, 1.0)


def clock_curve(files, events, subject, run, more, less, shifts=SHIFTS):
    """T of a contrast between two sets of event types as a function of a shift of all event times.

    The contrast (pictures against words at encoding; "with picture" against "without picture"
    answers at recall) varies from trial to trial without a pattern, so, unlike the response to any
    event, it cannot repeat at the trial interval. Voxels: the posterior 30% of the head in native
    space, smoothed by 8 mm; the value is the mean T of the 100 highest voxels at each shift, which
    is above zero by selection, so only its peak against the other shifts means something."""
    data, affine = read_bold(files, subject, run)
    motion, mean = spm.realign(data, affine), data.mean(3)
    mask = mean > 0.8 * spm.spm_global(mean)
    y_mm = spm.apply(affine, np.argwhere(mask).T.astype(float))[1]
    back = y_mm < np.percentile(y_mm, 30)
    y = np.stack([spm.smooth(data[..., t], SMOOTHING_MM, affine)[mask][back] for t in range(data.shape[3])]).astype(float)
    n = len(y)
    q = np.linalg.qr(np.hstack([motion, spm.highpass_basis(n, TR, HIGHPASS_S), np.ones((n, 1))]))[0]
    y -= q @ (q.T @ y)
    table = events[subject, run]
    out, c = [], np.array([1.0, -1.0])
    for shift in shifts:
        x = np.stack([spm.event_regressors(table.onset[table.event_type.isin(kinds)] + shift, STIMULUS_S, n, TR)[:, 0]
                      for kinds in (more, less)], 1)
        x -= q @ (q.T @ x)
        pinv = np.linalg.pinv(x)
        beta = pinv @ y
        variance = ((y - x @ beta) ** 2).sum(0) / (n - q.shape[1] - 2)
        t = (c @ beta) / np.sqrt(variance * (c @ pinv @ pinv.T @ c))
        out.append(np.sort(t)[-100:].mean())
    return np.array(out)


def _clock_worker(key):
    return clock_curve(_shared["files"], _shared["events"], *key)


def clock_curves(files, events, run, more, less, processes=4):
    """clock_curve for every participant: participants x shifts."""
    _shared.update(files=files, events=events)
    with get_context("fork").Pool(processes) as pool:
        curves = pool.map(_clock_worker, [(s, run, more, less) for s in SUBJECTS], chunksize=1)
    return pd.DataFrame(curves, index=SUBJECTS, columns=SHIFTS)
'''
open('falsememory.py','w').write(f)
g=open('grouptests.py').read()
g=g.replace('''    def label(self, space, mm):''','''    def spheres(self, claim, design="impulse", space="SRI24", auditory="sum", radius=8.0):
        """The contrast averaged within 8 mm of each printed peak, one value per participant, tested
        with the claim's own model without any search over voxels (equal variances)."""
        run, contrast, _, kind, regions = PRESENCE[claim]
        subjects = self.sample(run)
        if kind:
            g = self.groups(subjects, kind)
            subjects = list(g[g.notna()].index)
        images = {s: self.contrast_image(s, run, space, design, CONTRASTS[contrast]) for s in subjects}
        subjects = [s for s in subjects if images[s] is not None]
        covariates = self.covariates(subjects, kind, auditory)
        mm = np.stack(np.meshgrid(*fm.GRID, indexing="ij")).reshape(3, -1)
        rows = []
        for name, _, sri, mni in regions:
            ball = np.linalg.norm(mm - np.array(sri if space == "SRI24" else mni, float)[:, None], axis=0) <= radius
            v = np.array([np.nanmean(images[s][ball]) for s in subjects], float)
            if kind:
                g = self.groups(subjects, kind).values
                x, c = np.hstack([np.stack([g == 1, g == 0], 1).astype(float), covariates]), np.array([1.0, -1.0] + [0.0] * covariates.shape[1])
                detail = f"high {v[g == 1].mean():.2f}, low {v[g == 0].mean():.2f}"
            else:
                x, c = np.hstack([np.ones((len(v), 1)), covariates]), np.array([1.0] + [0.0] * covariates.shape[1])
                detail = f"{int((v > 0).sum())} of {len(v)} participants above 0"
            pinv = np.linalg.pinv(x)
            r, df = v - x @ pinv @ v, len(v) - np.linalg.matrix_rank(x)
            t = (c @ pinv @ v) / np.sqrt((r @ r) / df * (c @ pinv @ pinv.T @ c))
            rows.append({"region": name, "O1 duration": design, "O5 auditory": auditory if kind else "", "T": round(t, 2),
                         "df": df, "p_one_sided": float(stats.t.sf(t, df)), "values": detail})
        return pd.DataFrame(rows)

    def label(self, space, mm):''').replace("import pandas as pd\n\nimport falsememory","import pandas as pd\nfrom scipy import stats\n\nimport falsememory")
open('grouptests.py','w').write(g)
E
cat > $TMPDIR/dev/syn.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import os; os.environ['OMP_NUM_THREADS']='1'
import numpy as np,spmlike as S
from scipy import ndimage,stats
r=np.random.default_rng(1); sh=(44,52,44); m=np.zeros(sh,bool); m[4:-4,4:-4,4:-4]=True; A=np.diag([3.,3,3,1]); fw=[];v=[];c3=[];c4=[];tw=[]
for i in range(60):
    y=np.stack([ndimage.gaussian_filter(r.standard_normal(sh),4.5/S.FWHM,mode='wrap')[m] for _ in range(24)]); y/=y.std()
    q=S.group_test(y,np.hstack([np.ones((24,1)),(lambda z:z-z.mean(0))(r.standard_normal((24,2)))]),np.array([1.,0,0]),m); fw.append(q['fwhm']); v.append(q['t'].max()>S.voxel_threshold(.05,q['df'],q['resels'],m.sum())); f=lambda u:any(c['p']<.05 for c in S.clusters(q,u,A)); c3.append(f(3.)); c4.append(f(4.))
    g=np.r_[np.ones(7),np.zeros(8)]; X=np.hstack([np.stack([g,1-g],1),(lambda z:z-z.mean(0))(r.standard_normal((15,4)))]); z=y[:15]*np.where(g==1,2,1)[:,None]; q=S.group_test(z,X,np.array([1.,-1,0,0,0,0]),m,g); tw.append((q['variance_ratio'],any(c['p']<.05 for c in S.clusters(q,4.,A)),q['t'].std()))
print('FWHM true 4.5 est',np.mean(fw,0).round(2),'voxel FWE',np.mean(v),'cluster FWE T3',np.mean(c3),'T4',np.mean(c4)); tw=np.array(tw); print('two-sample var ratio low/high (true .25)',tw[:,0].mean().round(2),'FWE T4',tw[:,1].mean(),'sd t',tw[:,2].mean().round(2),'expected',np.sqrt(9/7).round(2))
n=262; on=np.cumsum(r.choice([5.5,6,7,8],85)); k=r.integers(0,2,85).astype(bool); ev=[('A',S.event_regressors(on[k],3.5,n,2.)),('B',S.event_regressors(on[~k],3.5,n,2.))]
e=np.zeros((n,3000)); w=r.standard_normal((n,3000))
for t in range(1,n): e[t]=.4*e[t-1]+w[t]
b,_,ar,na=S.fit_first_level(100+3*ev[0][1][:,:1]+1*ev[1][1][:,:1]+e,ev,r.standard_normal((n,6)),2.); print('betas 3,1 ->',b['A'].mean().round(2),b['B'].mean().round(2),'ar .4 ->',round(ar,2),na)
h=S.hrf_basis(2.); print('HRF peak s',h[:,0].argmax()*.125)
E
$TMPDIR/dev/v/bin/python $TMPDIR/dev/syn.py $PWD
```

**Agent calls Bash**

```bash
cat ../../schemas/question*.json 2>/dev/null | head -80; ls ../../schemas ../../questions | head -30; python3 - <<'E'
import json,glob
s=json.load(open('../../schemas/attempt.schema.json')) if glob.glob('../../schemas/attempt.schema.json') else None
if s: print(json.dumps(s['properties'].get('findings',{}))[:3500]); print(json.dumps(s['properties'].get('outcomes',{}))[:2500]); print(json.dumps(s['properties'].get('inputs',{})))
E
sed -n '/def check/,/^def run/p' ../../tools/entry.py | grep -nE 'error\(|fail\(|report\.' | head -60
```

```
FWHM true 4.5 est [4.6 4.6 4.6] voxel FWE 0.06666666666666667 cluster FWE T3 0.016666666666666666 T4 0.08333333333333333
two-sample var ratio low/high (true .25) 1.56 FWE T4 0.13333333333333333 sd t 1.19 expected 1.13
betas 3,1 -> 3.0 1.0 ar .4 -> 0.38 3000
HRF peak s 5.0
```

```
../../questions:
README.md
adams-2017.yaml
aimon-2019.yaml
allen-2026.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
ammann-2025.yaml
arsenault-2019.yaml
asari-2009.yaml
ashworth-2025.yaml
atanas-2023.yaml
athalye-2023.yaml
azcorra-2023.yaml
baden-2016.yaml
baker-2024.yaml
bakker-2025.yaml
banjac-2025.yaml
bayles-2018.yaml
bayles-2019.yaml
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/dev/v/bin/python - $PWD <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np,spmlike as S
r=np.random.default_rng(2); g=np.r_[np.ones(7),np.zeros(8)]; o=[]
for i in range(20):
    c=r.standard_normal((15,4)); X=np.hstack([np.stack([g,1-g],1),c-c.mean(0)]); y=r.standard_normal((15,20000))*np.where(g==1,2,1)[:,None]; y/=np.sqrt((y**2).mean(0))
    v,h=S.reml(y@y.T/20000,X,[np.diag(1-g),np.diag(g)],20000); o.append(h[1]/h[0])
print('ReML over all voxels, true high/low variance 4:',np.mean(o).round(2),np.std(o).round(2))
E
$TMPDIR/dev/v/bin/python $TMPDIR/dev/all.py $PWD $TMPDIR/dev | head -3; $TMPDIR/dev/v/bin/python $TMPDIR/dev/g2.py $PWD $TMPDIR/dev; date -u
```

**Agent calls Bash**

```bash
cat ../../questions/README.md | head -60; ls -t ../../questions/*.yaml | head -1 | xargs head -40; tail -12 ../fouke-2025/requirements.lock.txt | head -5; cat ../../.gitignore | head -30; head -c 600 ../../schemas/entry.schema.json
```

```
ReML over all voxels, true high/low variance 4: 3.42 0.03
min 10.462045641740163
('sub-01', '01') 267 1.57 {'SRI24': (0.989, 53578, 0.33), 'MNI': (0.989, 70486, 0.35)}
('sub-01', '02') 267 0.49 {'SRI24': (0.99, 53786, 0.45), 'MNI': (0.989, 70890, 0.42)}
min 1.601714058717092 1168 2368
Wed Dec 30 20:20:56 UTC 2026
```

```
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
questions:
- claim: fig4a-swr-counts
  asked: 2026-11-08
  question: >-
    The opening comment's O5 reads the "envelope power" whose histogram is mirrored at its mode as
    either (a) the smoothed Hilbert envelope amplitude or (b) its square, z-scored over immobility.
    Does the paper allow another reading of that distribution, for example a histogram of the
    logarithm of the envelope or of the power, or a mode and mirror taken over the raw envelope
    before z-scoring, that the claims file should list? The same reading is used by every claim that
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
s=open('spmlike.py').read()
s=s.replace("""    return (reduced - full) / df1 / np.maximum(full / df2, 1e-12), df1, df2
""","""    return (reduced - full) / df1 / np.maximum(full / df2, 1e-12), df1, df2, full
""")
s=s.replace("""    f, df1, df2 = f_statistic(yf, xf, xf[:, x_events.shape[1]:])""","""    f, df1, df2, rss = f_statistic(yf, xf, xf[:, x_events.shape[1]:])""")
s=s.replace("ya = y[:, active] / np.sqrt(np.maximum((yf[:, active] ** 2).mean(0), 1e-12))","ya = y[:, active] / np.sqrt(np.maximum(rss[active], 1e-12) / (df2 - k.shape[1]))")
s=s.replace("""        f, df1, df2 = f_statistic(y, x, rest""","""        f, df1, df2, rss = f_statistic(y, x, rest""")
s=s.replace("""        ya = y[:, use]
        ya = ya / np.sqrt((ya ** 2).mean(0))
""","""        ya = y[:, use] / np.sqrt(rss[use] / df2)
""")
open('spmlike.py','w').write(s)
E
$TMPDIR/dev/v/bin/python - $PWD <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np,spmlike as S
r=np.random.default_rng(2); g=np.r_[np.ones(7),np.zeros(8)]
c=r.standard_normal((15,4)); X=np.hstack([np.stack([g,1-g],1),c-c.mean(0)]); y=r.standard_normal((15,20000))*np.where(g==1,2,1)[:,None]
y=y/np.sqrt(S.f_statistic(y,X,X[:,2:])[3]/9); print(S.reml(y@y.T/20000,X,[np.diag(1-g),np.diag(g)],20000)[1])
E
$TMPDIR/dev/v/bin/python $TMPDIR/dev/all.py $PWD $TMPDIR/dev | head -2; $TMPDIR/dev/v/bin/python $TMPDIR/dev/g2.py $PWD $TMPDIR/dev; $TMPDIR/dev/v/bin/python $TMPDIR/dev/s1.py $TMPDIR/dev | grep -vE "^(impulse|  3.5 s)"; date -u
```

**Agent calls Bash**

```bash
$TMPDIR/dev/v/bin/python $TMPDIR/dev/s2.py $TMPDIR/dev | cut -c1-190; date -u
```

```
[0.47635852 1.53526549]
min 10.493151116371155
('sub-01', '01') 267 1.57 {'SRI24': (0.989, 53578, 0.5), 'MNI': (0.989, 70486, 0.48)}
min 1.5840157985687255 1168 2368
## table1-pictures-over-words n 25 df 22 outcomes {'reproduced': 7, 'partially_reproduced': 1}
a 6.14 4/4 reproduced Fusiform L, Fusiform R, Lingual R/L, Mid. occipital L {'Fusiform L': 6.483235141469487e-18, 'Fusiform R': 1.884430497133721e-25, 'Lingual R/L': 2.2401983603715827e-11, 'Mid. occipital L': 3.4430196664012076e-06}
b 6.14 4/4 reproduced Fusiform L, Fusiform R, Lingual R/L, Mid. occipital L {'Fusiform L': 6.483235141469487e-18, 'Fusiform R': 1.884430497133721e-25, 'Lingual R/L': 2.2401983603715827e-11, 'Mid. occipital L': 3.4430196664012076e-06}
  other clock/excluded: {('4 s earlier', 'other candidate', 'reproduced'): 8, ('as given', 'assumed', 'not_reproduced'): 5, ('as given', 'assumed', 'partially_reproduced'): 3, ('as given', 'other candidate', 'not_reproduced'): 5, ('as given', 'other candidate', 'partially_reproduced'): 3}
## table1-words-over-pictures n 25 df 22 outcomes {'not_reproduced': 4, 'partially_reproduced': 2, 'reproduced': 2}
a 3.0 0/2 not_reproduced  {'Supramarginal R': 0.3331809451368832, 'Inf. parietal R': 0.3331809451368832}
b 3.0 0/2 not_reproduced  {'Supramarginal R': 0.3331809451368832, 'Inf. parietal R': 0.3331809451368832}
  other clock/excluded: {('4 s earlier', 'other candidate', 'not_reproduced'): 4, ('4 s earlier', 'other candidate', 'partially_reproduced'): 2, ('4 s earlier', 'other candidate', 'reproduced'): 2, ('as given', 'assumed', 'not_reproduced'): 4, ('as given', 'assumed', 'partially_reproduced'): 2, ('as given', 'assumed', 'reproduced'): 2, ('as given', 'other candidate', 'not_reproduced'): 4, ('as given', 'other candidate', 'partially_reproduced'): 2, ('as given', 'other candidate', 'reproduced'): 2}
## table1-encoding-pictures-loc n 25 df 22 outcomes {'partially_reproduced': 2, 'reproduced': 2}
b 3.0 1/2 partially_reproduced  {'LOC L': 0.112829984201
[... 88 more lines not kept]
```

```
## table1-encoding-words-none stated | readings with no cluster: 16 of 16 | assumed clock+runs: 4 of 4
WW > WP 24 0 16.0 0.975876 3.73 (30, -64, -22) Fusiform_R
## table1-encoding-words-none reverse | readings with no cluster: 16 of 16 | assumed clock+runs: 4 of 4
WW > WP 24 0 29.0 0.885096 4.53 (-30, -76, 38) Parietal_Sup_L; (-42, -67, 38) Parietal_Inf_L
## table1-false-memory-none-over-ww stated | readings with no cluster: 16 of 16 | assumed clock+runs: 4 of 4
WP > WW 24 0 29.0 0.885096 4.53 (-30, -76, 38) Parietal_Sup_L; (-42, -67, 38) Parietal_Inf_L
## table1-false-memory-none-over-ww reverse | readings with no cluster: 16 of 16 | assumed clock+runs: 4 of 4
WP > WW 24 0 16.0 0.975876 3.73 (30, -64, -22) Fusiform_R
## table2-imagery-correct-none stated | readings with no cluster: 76 of 96 | assumed clock+runs: 16 of 24
PP > PW 7/8 1 283.0 0.005941 7.63 (15, -10, -16) ParaHippocampal_R; (9, -13, -10) Background; (27, -19, -22) ParaHippocampal_R
WW > WP 7/8 0  21.0 0.998743 4.41                                                                    (-15, -37, 26) Background
WW > PP 7/8 0  32.0 0.970242 6.57                                                                   (-24, 5, 41) Frontal_Mid_L
## table2-imagery-correct-none reverse | readings with no cluster: 62 of 96 | assumed clock+runs: 16 of 24
PP > PW 7/8 0 36.0 0.968509 6.61                      (0, -19, 26) Background; (-3, -7, 23) Background
WW > WP 7/8 0 88.0 0.534102 5.75 (12, -46, 59) Paracentral_Lobule_R; (0, -55, 53) Paracentral_Lobule_L
WW > PP 7/8 0 35.0 0.951937 4.25                    (9, -28, -43) Background; (-3, -22, -40) Pons_x116
## encoding-hallucination-none stated | readings with no cluster: 32 of 32 | assumed clock+runs: 8 of 8
WP > WW 8/8 0 16.0 0.999202 6.40 (15, -64, 53) Parietal_Sup_R
WP > PP 8/8 0  6.0 0.999996 5.08    (12, -64, 53) Precuneus_R
## encoding-hallucination-none reverse | readings with no cluster: 32 of 32 | assumed clock+runs: 8 of 8
[... 41 more lines not kept]
```

**Agent**

Outcomes are stable after the fix. Before writing the notebook, I'm checking the example's formatting conventions for results and summary.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('../fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells']:
    s=''.join(c['source'])
    if '**Result' in s or s.startswith('## Summary') or 'claim:' in str(c['metadata']): print('##',c['cell_type'],c['metadata']); print(s[:700] if '## Summary' not in s else s[:5000]); print()
E
grep -n "Summary\|Result" ../../tools/entry.py | head -20; ls ../../.git/hooks >/dev/null; git -C ../.. status --short | head
```

```
## code {'tags': ['claim:stimulus-code-link']}
CODE_PRINTED_SPEED = {  # mm/s, Fig1-S1.ipynb output, codes in WHOLE_FIELD order
    "DC": [11.9, 9.7, 10.0, 10.5, 10.5, 10.4, 8.8, 9.4, 9.0],
    "ZF": [5.1, 8.8, 8.4, 6.7, 4.9, 4.3, 5.2, 6.4, 8.3]}
CODE_PRINTED_ANGVEL = {  # deg/s
    "DC": [-1.8, -2.0, 1.8, 8.7, 3.4, 5.0, -2.3, 0.3, 1.5],
    "ZF": [2.3, 0.6, 6.6, 17.2, 7.7, 0.0, -21.5, -22.3, -1.4]}

used = [0, 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 13, 20]
present = set(trial_table.code.unique())
print("Codes the analysis uses that are missing from the dandiset:", sorted(set(used) - present) or "none")
print("Fish per species here:", info.fish.str[:2].value_counts().to_dict(),
      "; in Fig1-S1.ipynb's lists: ZF 25, DC 12; in the paper: ZF 2

## code {'tags': ['claim:stimulus-code-link']}
# Codes 9 and 11: the figure code calls 9 lateral right, the protocol conversion calls 11 lateral right.
rows = []
for c in (10, 13, 9, 11, 3, 2):
    for sp in ("ZF", "DC"):
        v = angvel_fish[(angvel_fish.species == sp) & (angvel_fish.code == c)].angvel_deg_s
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
f=open('falsememory.py').read()
f=f.replace('''def read_bold(files, subject, run):''','''def read_header(files, subject, run):
    """The NIfTI header of a run, from the first bytes of the file."""
    request = urllib.request.Request(files[run_name(subject, run, "bold.nii.gz")]["urls"][0], headers={"Range": "bytes=0-4095"})
    start = zlib.decompressobj(31).decompress(fetch(request))
    return nib.Nifti1Header.from_fileobj(io.BytesIO(start[:348]), check=False)


def read_bold(files, subject, run):''').replace("import urllib.request\nfrom","import urllib.request\nimport zlib\nfrom")
open('falsememory.py','w').write(f)
g=open('grouptests.py').read()
g=g.replace('''    def label(self, space, mm):
        labels''','''    def similarity(self, run, weights, design="3.5 s", space="SRI24"):
        """Correlation of each participant's contrast map with the mean map of the others."""
        images = np.stack([self.contrast_image(s, run, space, design, weights) for s in fm.SUBJECTS])
        images = images[:, np.isfinite(images).all(0)].astype(float)
        images = images / images.std(1, keepdims=True)
        total = images.sum(0)
        return pd.Series([np.corrcoef(i, total - i)[0, 1] for i in images], fm.SUBJECTS)

    def label(self, space, mm):
        labels''')
g+='''

def by_threshold(study, claim, design, auditory, thresholds=(3.0, 3.5, 4.0), space="SRI24"):
    """How many of a claim's items are found at other voxel thresholds (unequal variances)."""
    run, contrast, own, kind, regions = PRESENCE[claim]
    result = study.test(run, contrast, kind, design, space, auditory=auditory)
    rows = []
    for u in sorted({*thresholds, *([own] if own != FWE else [])}):
        found = match_regions(study, result, u, space, regions)
        rows.append({"O1 duration": design, "O5 auditory": auditory if kind else "", "T": u, "the paper's T": u == own,
                     **{f"found, O4 ({h})": "{1}/{2}".format(*verdict(claim, found, h)) for h in ("a", "b")}})
    return pd.DataFrame(rows)
'''
open('grouptests.py','w').write(g)
E
cat > entry.yaml <<'E'
schema_version: 1
name: stephan-otto-2017
type: reproduction
title: Visual imagery and false memory for pictures (Stephan-Otto et al. 2017)
description: Tests the findings of Stephan-Otto et al. (2017) on OpenNeuro ds000203, which holds
  questionnaire scores, recall scores and fMRI of 26 healthy participants who saw words with or
  without pictures and then recalled which had a picture. It repeats the paper's SPM8 analysis with a
  Python port of the SPM code, over the readings of the methods the paper leaves open, and checks
  the clock of the events against the images.
license: Apache-2.0
notebooks:
- path: reproduce_stephan_otto_2017.ipynb
  title: Reproducing Stephan-Otto et al. (2017) from OpenNeuro ds000203
  runtime_minutes: 16
helpers:
- falsememory.py
- grouptests.py
- spmlike.py
related:
- id: openneuro:ds000203/00001
  relation: uses_data
- id: doi:10.1371/journal.pone.0169551
  relation: reproduces
E
printf 'matplotlib\nnibabel\nnumpy\npandas\nscipy\nstatsmodels\n' > requirements.in
cd ../.. && pip list 2>/dev/null | grep -iE "nbformat|jsonschema|pyyaml"; python tools/entry.py lock entries/stephan-otto-2017 | tail -3
```

```
fastjsonschema            2.22.3
jsonschema                4.26.0
jsonschema-specifications 2025.9.1
nbformat                  5.11.1
PyYAML                    6.0.5
wrote stephan-otto-2017/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent**

Environment locked. Now the notebook code cells. I'll run them once against the cached estimates to get the exact numbers, then write the conclusions from those.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/cells.py <<'PYEOF'
# (kind, tag, source); texts for results are filled from texts.py
C=[]
def md(s): C.append(('markdown',None,s.strip('\n')))
def code(tag,s): C.append(('code',tag,s.strip('\n')))
def text(k): C.append(('text',None,k))

text('header')
code(None,'''
import re
import time
from itertools import product

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

import falsememory as fm
import grouptests as gt
import spmlike as spm

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 300)
pd.set_option("display.max_colwidth", 130)

started = time.time()
files = fm.list_files()
people = fm.read_participants(files)
events = fm.read_events(files)
headers = {(s, r): fm.read_header(files, s, r) for s in fm.SUBJECTS for r in ("01", "02")}
print(f"OpenNeuro {fm.DATASET}, snapshot {fm.SNAPSHOT}: {len(files)} files listed in {time.time() - started:.0f} s")
''')
text('check')
code('sanity','''
counts = pd.DataFrame({k: e.event_type.value_counts() for k, e in events.items()}).fillna(0).astype(int).T
print("Participants:", len(people), "; runs with events:", len(events), "; runs with images:", len(headers))
print("\\nScores (mean, sd, range) and the paper's Methods and Results:")
printed = {"Age": "37.3 (9.1)", "Education": "5.9", "IQverbal": "24.2 (5.0)", "LSHS_14": "4.5 (3.2), 0-11", "VisualScore": "1.77 (.95), 0-3",
           "DELUproneness": "4.7 (4.5), 0-21", "Hits": "25.4 (7.4)", "FalseAlarms": "9.5 (6.7)", "TRhit": "1576 (377) ms", "TRfalseAlarm": "1860 (478) ms"}
print(pd.DataFrame([{"column": c, "mean": round(people[c].mean(), 2), "sd": round(people[c].std(), 2), "min": people[c].min(), "max": people[c].max(),
                     "paper": p} for c, p in printed.items()]).to_string(index=False))
print("Sex codes:", people.Sex.value_counts().to_dict(), "(participants.json: 1 male, 2 female; paper: 10 female)")
print("\\nTrials per run and event type, range over participants:")
print(counts.groupby(level=1).agg(["min", "max"]).to_string())
same = all((counts.loc[(s, "01")] == counts.loc[(s, "02")]).all() for s in fm.SUBJECTS)
table = people[["Hits", "Omissions", "FalseAlarms", "CorrectRejections"]].set_axis(["hit", "omiss", "false_alarm", "cor_rejec"], axis=1)
print("\\nBoth runs of a participant hold the same counts:", same,
      "; they equal participants.tsv for", int((counts.xs("02", level=1)[table.columns] == table).all(axis=1).sum()), "of 26")
print("Trials with no answer at recall ('miss'):", counts.xs("02", level=1)["miss"][lambda v: v > 0].to_dict())
sequences = {k: tuple(e.event_type) for k, e in events.items()}
print("Distinct label sequences:", len(set(sequences.values())), "of", len(sequences), "; distinct image files (by checksum):",
      len({files[fm.run_name(*k, "bold.nii.gz")]["id"] for k in headers}), "of", len(headers))
''')
code('sanity','''
shape = pd.DataFrame([{"subject": s, "run": r, "matrix": "x".join(map(str, h.get_data_shape()[:3])), "volumes": h.get_data_shape()[3],
                       "voxel_mm": "x".join(f"{v:g}" for v in h["pixdim"][1:4]), "TR_s": float(h["pixdim"][4])} for (s, r), h in headers.items()])
print(shape.groupby(["matrix", "voxel_mm", "TR_s"]).size().to_string())
print("(paper: 64 x 64, 26 slices of 4 mm with 1 mm gap, 24 cm field of view, TR 2 s)")
print("\\nChecksums (git-annex keys) of the image files and git blobs of the event files read:")
for s in fm.SUBJECTS:
    print(s, *[files[fm.run_name(s, r, kind)]["id"].split("--")[-1].split(".")[0] for r in ("01", "02") for kind in ("bold.nii.gz", "events.tsv")])
print("participants.tsv", files["participants.tsv"]["id"])
''')
text('clock')
code('finding-event-clock','''
# Encoding: pictures against words. Recall: "with picture" against "without picture" answers.
curves = {"encoding, picture > word": fm.clock_curves(files, events, "01", ["hit", "omiss"], ["cor_rejec", "false_alarm"]),
          "recall, 'with' > 'without' picture": fm.clock_curves(files, events, "02", ["hit", "false_alarm"], ["cor_rejec", "omiss"])}
for name, c in curves.items():
    mean, best = c.mean(), c.idxmax(axis=1)
    print(f"{name}: mean T over participants by shift of the event times (s)")
    print("  " + "  ".join(f"{int(s):+d}:{mean[s]:.2f}" for s in c.columns if -10 <= s <= 6))
    print(f"  best shift of the mean curve {mean.idxmax():+.0f} s (T {mean.max():.2f}; as given {mean[0.0]:.2f}); participants whose own best "
          f"shift is -5 to -3 s: {int(best.between(-5, -3).sum())} of {len(best)}; within 1 s of 0: {int(best.between(-1, 1).sum())}")
volumes = shape.set_index(["subject", "run"]).volumes
enc = curves["encoding, picture > word"]
for n in (265, 267):
    pick = [s for s in fm.SUBJECTS if volumes[s, "01"] == n]
    print(f"encoding runs of {n} volumes ({len(pick)}): best shift of the mean curve {enc.loc[pick].mean().idxmax():+.0f} s")
''')
code('sanity','''
fig, axes = plt.subplots(1, 2, figsize=(10, 3.2), sharey=True)
for ax, (name, c) in zip(axes, curves.items()):
    ax.plot(c.columns, c.T.values, color="0.8", lw=0.7)
    ax.plot(c.columns, c.mean(), color="k", lw=2)
    ax.axvline(0, color="0.4", lw=0.8, ls=":")
    ax.set_title(name, fontsize=10)
    ax.set_xlabel("shift of the event times (s)")
axes[0].set_ylabel("mean T of the 100 highest voxels")
plt.tight_layout()
plt.show()
print("Grey: participants; black: mean. Plotted range:", {k: (round(float(c.min().min()), 2), round(float(c.max().max()), 2)) for k, c in curves.items()})
''')
text('clock_after')
code('finding-stored-volumes','''
volumes = pd.Series({k: h.get_data_shape()[3] for k, h in headers.items()})
print("Stored volumes per run:", volumes.value_counts().to_dict(), "; paper: 270 collected, the first seven discarded (263 kept)")
short = volumes.idxmin()
end = volumes[short] * fm.TR
late = events[short]
print(f"{short[0]} run-{short[1]}: {volumes[short]} volumes = {end:.0f} s, last event at {late.onset.max():.2f} s; "
      f"trials that start after the last volume: {int((late.onset > end).sum())} of {len(late)}")
print("Other runs end at", sorted({int(v * fm.TR) for k, v in volumes.items() if k != short}), "s; last event at",
      round(min(e.onset.max() for e in events.values()), 2), "to", round(max(e.onset.max() for e in events.values()), 2), "s")
''')
code('finding-excluded-runs','''
# The paper leaves out one encoding run (low imagery) and two recall runs (imagery score 2). Which
# choices give its subgroup sizes: hallucination high/low and delusion high/low?
def sizes(left_out):
    p = people.drop(index=list(left_out))
    return tuple(int(v) for v in ((p.LSHS_14 >= 6).sum(), (p.LSHS_14 <= 2).sum(), (p.DELUproneness >= 6).sum(), (p.DELUproneness <= 2).sum()))

low = people.index[people.VisScore_high == 0]
middle = people.index[people.VisScore_high.isna()]
encoding = [s for s in low if sizes([s]) == (8, 8, 11, 9)]
recall = [(a, b) for i, a in enumerate(middle) for b in middle[i + 1:] if sizes([a, b]) == (7, 7, 10, 9)]
print("Encoding run left out, candidates that give 8/8 and 11/9:", encoding)
print("Recall runs left out, pairs that give 7/7 and 10/9:", recall)
print("With sub-02 (the run cut short):", [p for p in recall if "sub-02" in p])
''')
code('finding-no-false-alarms','''
none = people[people.FalseAlarms == 0]
print("Participants without a false memory trial:", list(none.index), "; labels in the events:", events["sub-13", "02"].event_type.value_counts().to_dict())
print(none[["FalseAlarms", "TRfalseAlarm", "TRcorrectRej"]].to_string())
rt = people[["TRhit", "TRomission", "TRfalseAlarm", "TRcorrectRej"]]
print("\\nParticipants with the same mean response time for two answer types:")
print(rt[rt.nunique(axis=1) < 4].join(people[["FalseAlarms", "Omissions"]]).to_string())
''')
code('finding-trial-interval','''
gaps = np.concatenate([np.diff(e.onset) for e in events.values()])
print(f"Interval between trial starts: mean {gaps.mean():.2f} s, range {gaps.min():.2f} to {gaps.max():.2f} s (paper: mean 6.68, 5.5 to 9)")
onsets = np.array([e.onset.values for e in events.values()])
print(f"The {len(onsets)} runs share one set of onsets to within {np.ptp(onsets, axis=0).max():.2f} s; 90 trials take {onsets[:, -1].mean() + 3.5:.0f} s; 270 volumes take 540 s")
''')
code('finding-bold-sidecar','''
import json
sidecar = json.loads(fm.fetch(files["task-visualimageryfalsememory_bold.json"]["urls"][0]))
print("EchoTime:", sidecar["EchoTime"], "s (paper: 40 ms)")
print("MultibandAccelerationFactor:", sidecar["MultibandAccelerationFactor"], "with", len(sidecar["SliceTiming"]), "slices at",
      len(set(sidecar["SliceTiming"])), "different times (a factor of 4 would give at most 7)")
print("SliceTiming:", min(sidecar["SliceTiming"]), "to", max(sidecar["SliceTiming"]), "s, TR", sidecar["RepetitionTime"], "s")
''')
code('finding-trial-responses','''
print("Columns of the event files:", sorted({c for e in events.values() for c in e.columns}))
print("Event labels:", sorted({v for e in events.values() for v in e.event_type}))
print("Files that describe the event columns:", [f for f in files if f.endswith("events.json")] or "none")
print("Encoding events with their own answer (vegetable or other):", "none; run-01 carries the labels given by the answer at recall")
''')
code('finding-signal-step','''
data, affine = fm.read_bold(files, "sub-11", "02")
mean = data.mean(3)
signal = data[mean > 0.8 * spm.spm_global(mean)].mean(0)
percent = 100 * signal / np.median(signal)
steps = np.diff(percent)
where = np.argsort(-np.abs(steps))[:4]
print("sub-11 run-02, head signal (% of median), mean of volumes 0-1, 5-130, 140-264:", *[round(float(percent[a:b].mean()), 1) for a, b in ((0, 2), (5, 131), (140, 265))])
print("largest steps between volumes:", {int(i) + 1: round(float(steps[i]), 2) for i in sorted(where)})
''')
text('templates')
code('sanity','''
templates = fm.load_templates()
study_labels = {s: (t["labels"], t["names"]) for s, t in templates.items()}
peaks = [(name, labels, sri, mni) for spec in gt.PRESENCE.values() for name, labels, sri, mni in spec[4]]


def label_at(space, mm):
    labels, names = study_labels[space]
    return names.get(int(labels[tuple(np.round((np.asarray(mm) - fm.GRID_AFFINE[:3, 3]) / 3).astype(int))]), "none")


named = [(n, l, s, m) for n, l, s, m in peaks if l]
for space, column in (("SRI24", 2), ("MNI", 3)):
    hit = [label_at(space, p[column]) in p[1] for p in named]
    print(f"{space}: the atlas gives {sum(hit)} of {len(hit)} printed peaks a label the paper gives them; others:",
          [(p[0], p[column], label_at(space, p[column])) for p, ok in zip(named, hit) if not ok])
sri, mni = np.array([p[2] for p in peaks], float).T, np.array([p[3] for p in peaks], float).T
x = np.vstack([sri, np.ones(sri.shape[1])])
fit = np.linalg.lstsq(x.T, mni.T, rcond=None)[0].T
residual = np.linalg.norm(fit @ x - mni, axis=0)
mine = np.linalg.norm(fm.sri24_to_mni(templates, sri) - mni, axis=0)
print(f"\\nPrinted SRI24 to MNI pairs: one affine transform fits them to a median of {np.median(residual):.1f} mm; worst:",
      [(p[0], p[2], p[3], round(float(r), 1)) for p, r in zip(peaks, residual) if r > 5])
print(f"This entry's template warp is a median of {np.median(mine):.1f} mm (90th percentile {np.percentile(mine, 90):.1f}) from the printed MNI coordinates")
''')
text('firstlevel')
code('sanity','''
started = time.time()
runs = fm.process_all(files, events, templates, [(s, r) for r in ("01", "02") for s in fm.SUBJECTS])
print(f"{len(runs)} runs in {(time.time() - started) / 60:.1f} min")
study = gt.Study(people, runs, templates)
print(pd.DataFrame([{"subject": s, "run": r, "volumes": v["n_volumes"], "drift_mm": round(v["motion_mm"], 1), **v["trials"],
                     **{f"{space}_{k}": val for space, e in v["spaces"].items() for k, val in (("fit", round(e["fit"], 3)), ("voxels", len(e["voxels"])))},
                     "AR1": round(v["spaces"]["SRI24"]["ar"]["3.5 s"], 2)}
                    for (s, r), v in sorted(runs.items(), key=lambda kv: kv[0][::-1])]).to_string(index=False))
''')
code('sanity','''
# Which of the candidate runs is unlike the others? Correlation of each participant's map with the mean of the others.
alike = pd.DataFrame({"encoding, P > W": study.similarity("01", gt.CONTRASTS["P > W"]),
                      "recall, 'with' > 'without' picture": study.similarity("02", {"PP": 1, "WP": 1, "WW": -1, "PW": -1})})
print(alike.loc[["sub-20", "sub-23", "sub-02", "sub-21", "sub-24"]].round(2).to_string())
print("rank from the lowest of 26:", {c: alike[c].rank().astype(int).loc[["sub-20", "sub-23", "sub-21", "sub-24"]].to_dict() for c in alike})
start = pd.Series({(s, r): v["signal"][0] - 100 for (s, r), v in runs.items()}).round(1)
print("\\nFirst stored volume against the run's median signal (%):", {k: start[k] for k in [("sub-20", "01"), ("sub-23", "01"), ("sub-21", "02"), ("sub-24", "02")]},
      "; median over runs", start.median())
''')
text('grouplevel')
code('sanity','''
started = time.time()
presence, absence = gt.run_all(study)
print(f"{len(presence)} readings of the {len(gt.PRESENCE)} findings of presence and {len(absence)} of the {len(gt.ABSENCE)} of absence in {(time.time() - started) / 60:.1f} min")
ASSUMED = {"clock": "4 s earlier", "excluded": "assumed"}
DECIDING = {**ASSUMED, "O1 duration": "impulse", "O2 space": "SRI24"}
PRINTED = {  # clusters of Tables 1 to 4: voxels and cluster-level FWE p
    "table1-pictures-over-words": "338 (0.001), 639 (0.001), 111 (0.001), 73 (0.001)", "table1-words-over-pictures": "265 (0.002)",
    "table1-encoding-pictures-loc": "203 (0.006), 101 (0.107)", "table1-encoding-words-over-pictures": "261 (0.001), 264 (0.001), 437 (0.001), 180 (0.005), 91 (0.099)",
    "table1-false-memory-over-pp": "184 (0.010)", "table2-imagery-wp-ww": "114 (0.002), 94 (0.006), 60 (0.046)", "table2-imagery-wp-pp": "61 (0.025), 76 (0.009), 94 (0.003), 53 (0.043)",
    "table3-recall-pp-pw": "91 (0.008), 94 (0.007), 89 (0.009), 57 (0.038), 69 (0.022)", "table3-recall-pp-ww": "369 (0.001), 49 (0.021)",
    "table4-imagery-pp-ww": "104 (0.007)", "table4-imagery-wp-ww": "199 (0.001), 197 (0.001), 141 (0.001)", "table4-imagery-wp-pp": "55 (0.036)"}


def pick(table, claim, **where):
    t = table[table.claim == claim]
    for k, v in where.items():
        t = t[t[k].isin(["", v])]
    return t


def readings(outcomes):
    return ", ".join(f"{k.replace('_', ' ')} {n}" for k, n in outcomes.value_counts().items())


def show_presence(claim, design="3.5 s", auditory="non-verbal"):
    run, contrast, own, kind, _ = gt.PRESENCE[claim]
    mine = pick(presence, claim, **ASSUMED)
    decide = pick(mine, claim, **DECIDING, **{"O3 variance": "unequal", "O5 auditory": "sum"})
    print(f"{contrast}, {'encoding' if run == '01' else 'recall'}{', high > low ' + kind if kind else ''}; n = {decide.n.iloc[0]}, {decide.df.iloc[0]} degrees of freedom")
    print("\\nThe (a) readings of O1, O2, O3 and O5:")
    print(decide[["O4 matching", "T", "found", "outcome", "regions"]].to_string(index=False))
    print("lowest cluster FWE p within 8 mm of each printed peak:", {k: "no voxel" if np.isnan(v) else f"{v:.2g}" for k, v in decide.near_p.iloc[-1].items()})
    for name, d, a in (("the (a) readings", "impulse", "sum"), (f"events of {design}" + (f" and the {auditory} score" if kind else ""), design, auditory)):
        result = study.test(run, contrast, kind, d, "SRI24", auditory=a)
        u = own if own != gt.FWE else spm.voxel_threshold(0.05, result["df"], result["resels"], int(result["mask"].sum()))
        table = study.cluster_table(result, u, "SRI24")
        print(f"\\nClusters in SRI24 space at T = {u:.2f}, {name} (smoothness {', '.join(f'{3 * w:.1f}' for w in result['fwhm'])} mm; {len(table)} clusters, the six largest):")
        print(table.head(6).to_string(index=False, formatters={"p_FWE": "{:.2g}".format, "peak_T": "{:.1f}".format}) if len(table) else "none")
    print("Printed clusters, voxels (FWE p):", PRINTED[claim])
    keys = ["O1 duration", "O2 space"] + (["O3 variance", "O5 auditory"] if kind else [])
    print("\\nItems found under every reading:")
    print(mine.pivot(index=keys, columns="O4 matching", values="found").to_string())
    print("Outcomes over these readings:", readings(mine.outcome))
    for clock, excluded in (("4 s earlier", "other candidate"), ("as given", "assumed"), ("as given", "other candidate")):
        print(f"  event times {clock}, runs left out: {excluded}:", readings(pick(presence, claim, clock=clock, excluded=excluded).outcome))


def show_more(claim):
    _, _, own, kind, _ = gt.PRESENCE[claim]
    settings = [("impulse", "sum"), ("3.5 s", "non-verbal")] + ([("3.5 s", "sum")] if kind else [])
    print("Mean contrast within 8 mm of each printed SRI24 peak, tested without a search:")
    print(pd.concat([study.spheres(claim, d, auditory=a) for d, a in settings]).to_string(index=False, formatters={"p_one_sided": "{:.2g}".format}))
    if own != gt.FWE:
        print("\\nItems found at other voxel thresholds:")
        print(pd.concat([gt.by_threshold(study, claim, d, a) for d, a in settings]).to_string(index=False))


def show_absence(claim):
    _, contrasts, kind = gt.ABSENCE[claim]
    decide = {**DECIDING, "O3 variance": "unequal", "O5 auditory": "sum"}
    columns = ["contrast", "n", "significant", "largest", "p_FWE", "peak_T", "peaks"]
    for direction in ("stated", "reverse"):
        t = pick(absence, claim, direction=direction)
        print(("The paper's test, (a) readings" if direction == "stated" else "\\nVariant, the reverse direction") + ": clusters with FWE p < 0.05, and the one with the lowest p, at T = 3.0")
        print(pick(t, claim, **decide)[columns].to_string(index=False, formatters={"p_FWE": "{:.2g}".format}))
        keys = ["clock", "excluded", "O1 duration", "O2 space", "O3 variance", "O5 auditory"]
        clean = t.groupby(keys).significant.sum() == 0
        mine = clean.loc["4 s earlier", "assumed"]
        print(f"readings with no significant cluster in any contrast: {int(mine.sum())} of {len(mine)}; with the other clock or run left out too: {int(clean.sum())} of {len(clean)}")
        found = pick(t, claim, **ASSUMED)
        found = found[found.significant > 0]
        if len(found) and direction == "stated":
            print(found[keys[2:] + ["contrast", "significant", "largest", "p_FWE", "peaks"]].to_string(index=False, formatters={"p_FWE": "{:.2g}".format}))
''')

md('## Scores and response times')
text('q:recall-scores')
code('claim:recall-scores','''
recall = counts.xs("02", level=1)
use = {"all 26": fm.SUBJECTS, "24 with usable recall images": study.sample("02")}
for name, subjects in use.items():
    r = recall.loc[subjects]
    print(f"{name}: PP {r.hit.mean():.2f} (sd {r.hit.std():.1f}), WP {r.false_alarm.mean():.2f} (sd {r.false_alarm.std():.1f}) of 45")
print("Paper: PP 25.4 (7.4), WP 9.5 (6.7); tolerance 2.54 and 0.95")
print("Per participant PP/WP:", " ".join(f"{s[4:]}:{r.hit}/{r.false_alarm}" for s, r in recall.iterrows()))
''')
text('r:recall-scores')
text('q:rt-false-memories-longer')
code('claim:rt-false-memories-longer','''
def compare(p):
    t = stats.ttest_rel(p.TRfalseAlarm, p.TRhit)
    return (f"WP {p.TRfalseAlarm.mean():.0f} ms (sd {p.TRfalseAlarm.std():.0f}), PP {p.TRhit.mean():.0f} ms (sd {p.TRhit.std():.0f}), "
            f"t({len(p) - 1}) = {t.statistic:.2f}, two-sided p = {t.pvalue:.2g}, one-sided {t.pvalue / 2:.2g}; slower for WP in {int((p.TRfalseAlarm > p.TRhit).sum())} of {len(p)}")
print("All 26:                      ", compare(people))
print("Without sub-13 (no WP trial):", compare(people.drop(index="sub-13")))
print("Paper: WP 1860 (478), PP 1576 (377), t(25) = 4.43, p < .0001; tolerance 186 and 157.6 ms")
''')
text('r:rt-false-memories-longer')
text('q:imagery-subgroups')
code('claim:imagery-subgroups','''
high, low = people[people.VisScore_high == 1], people[people.VisScore_high == 0]
t = stats.ttest_ind(high.VisualScore, low.VisualScore)
print("VisualScore by the file's subgroup flag:")
print(pd.crosstab(people.VisualScore, people.VisScore_high.map({1: "high", 0: "low"}).fillna("neither")).to_string())
print(f"high {len(high)}, mean {high.VisualScore.mean():.2f}; low {len(low)}, mean {low.VisualScore.mean():.2f}; t({len(high) + len(low) - 2}) = {t.statistic:.2f}, p = {t.pvalue:.2g}")
print("Paper: 7, 2.86; 9, .67; t(14) = 9.62, p < .0001")
''')
text('r:imagery-subgroups')
text('q:imagery-correlates-with-proneness')
code('claim:imagery-correlates-with-proneness','''
rows = []
for sample, p in (("all 26", people), ("25, without sub-23", people.drop(index="sub-23")), ("25, without sub-20", people.drop(index="sub-20"))):
    rho = stats.spearmanr(p.VisualScore, p.DELUproneness)
    for name, columns in gt.AUDITORY.items():
        r = stats.pearsonr(p.VisualScore, p[columns].sum(axis=1))
        rows.append({"sample": sample, "auditory score": name, "r": r.statistic, "p_r": r.pvalue, "rho, delusion": rho.statistic, "p_rho": rho.pvalue,
                     "both within .045 and p < .05": abs(r.statistic - .45) <= .045 and r.pvalue < .05 and abs(rho.statistic - .45) <= .045 and rho.pvalue < .05})
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("Paper: r = .45, rho = .45, both p < .025")
''')
text('r:imagery-correlates-with-proneness')

md('## Table 1: encoding, whole sample')
for c in ('table1-pictures-over-words','table1-words-over-pictures','table1-encoding-pictures-loc','table1-encoding-words-over-pictures','table1-false-memory-over-pp'):
    text('q:'+c); code('claim:'+c,f'show_presence("{c}")'); code('claim:'+c,f'show_more("{c}")')
    if c=='table1-pictures-over-words': code('claim:'+c,'''
# Variants: each side weighted by trial numbers; and the map at the two event clocks.
for name, kw in (("equal weights", {}), ("weighted by trials", {"by_trials": True})):
    result = study.test("01", "P > W", None, "impulse", "SRI24", **kw)
    u = spm.voxel_threshold(0.05, result["df"], result["resels"], int(result["mask"].sum()))
    found = gt.match_regions(study, result, u, "SRI24", gt.PRESENCE["table1-pictures-over-words"][4])
    print(f"{name}: T = {u:.2f}; found, O4 (a): {[r for r in found if found[r]['a']]}; O4 (b): {[r for r in found if found[r]['b']]}")
fig, axes = plt.subplots(2, 5, figsize=(12, 5.6))
background = templates["SRI24"]["labels"] > 0
for row, (name, design) in zip(axes, (("4 s earlier", "3.5 s"), ("as given", "3.5 s, times as given"))):
    result = study.test("01", "P > W", None, design, "SRI24")
    volume = np.full(fm.GRID_SHAPE, np.nan)
    volume[result["mask"]] = result["t"]
    for ax, z in zip(row, (-22, -16, -10, -4, 5)):
        k = int((z + 70) / 3)
        ax.imshow(background[:, :, k].T, origin="lower", cmap="Greys", vmin=0, vmax=3)
        im = ax.imshow(np.where(volume[:, :, k] > 3, volume[:, :, k], np.nan).T, origin="lower", cmap="viridis", vmin=3, vmax=15)
        ax.set_title(f"z = {z} mm", fontsize=9); ax.set_xticks([]); ax.set_yticks([])
    row[0].set_ylabel(f"event times {name}", fontsize=9)
    print(f"event times {name}, events of 3.5 s: T from {np.nanmin(volume):.1f} to {np.nanmax(volume):.1f}; {int((volume > 3).sum())} voxels above 3, {int((volume > 15).sum())} above the scale's 15")
fig.colorbar(im, ax=axes, label="T, pictures > words (left is left)", shrink=0.7)
plt.show()
''')
    text('r:'+c)
for c in ('table1-encoding-words-none','table1-false-memory-none-over-ww'):
    text('q:'+c); code('claim:'+c,f'show_absence("{c}")'); text('r:'+c)
md('## Table 2: encoding, high against low visual imagery')
text('q:table2-imagery-correct-none'); code('claim:table2-imagery-correct-none','show_absence("table2-imagery-correct-none")'); text('r:table2-imagery-correct-none')
for c in ('table2-imagery-wp-ww','table2-imagery-wp-pp'):
    text('q:'+c); code('claim:'+c,f'show_presence("{c}")'); code('claim:'+c,f'show_more("{c}")'); text('r:'+c)
for c in ('encoding-hallucination-none','encoding-delusion-none'):
    text('q:'+c); code('claim:'+c,f'show_absence("{c}")'); text('r:'+c)
md('## Table 3: recall, whole sample')
for c in ('table3-recall-pp-pw','table3-recall-pp-ww'):
    text('q:'+c); code('claim:'+c,f'show_presence("{c}")'); code('claim:'+c,f'show_more("{c}")'); text('r:'+c)
for c in ('table3-recall-ww-none','table3-recall-false-none'):
    text('q:'+c); code('claim:'+c,f'show_absence("{c}")'); text('r:'+c)
md('## Table 4: recall, high against low visual imagery')
for c in ('table4-imagery-pp-ww','table4-imagery-wp-ww','table4-imagery-wp-pp'):
    text('q:'+c); code('claim:'+c,f'show_presence("{c}")'); code('claim:'+c,f'show_more("{c}")'); text('r:'+c)
for c in ('table4-imagery-correct-none','recall-hallucination-none','recall-delusion-none'):
    text('q:'+c); code('claim:'+c,f'show_absence("{c}")'); text('r:'+c)
md('## Table 5: imagery, recall scores and response times')
text('q:scores-not-associated-with-imagery')
code('claim:scores-not-associated-with-imagery','''
sub = people[people.VisScore_high.notna()].copy()


def regress(outcome, others):
    """Ordinary least squares on subgroup and covariates, with standardised coefficients and marginal means."""
    x = sub[["VisScore_high", *others]].astype(float)
    fit = sm.OLS(sub[outcome].astype(float), sm.add_constant(x)).fit()
    at_mean = fit.params["const"] + (fit.params[others] * x[others].mean()).sum()
    return {"b": fit.params["VisScore_high"], "p": fit.pvalues["VisScore_high"], "beta": fit.params[x.columns] * x.std() / sub[outcome].std(),
            "pvalues": fit.pvalues[x.columns], "R2": fit.rsquared, "F": fit.fvalue, "p_F": fit.f_pvalue, "high": at_mean + fit.params["VisScore_high"], "low": at_mean}


for name, columns in gt.AUDITORY.items():
    sub["auditory"] = sub[columns].sum(axis=1)
    out = {o: regress(o, ["auditory", "DELUproneness", "Sex", "IQverbal"]) for o in ("Hits", "Omissions", "FalseAlarms", "CorrectRejections")}
    print(f"auditory score {name}: subgroup coefficient in trials (two-sided p), n = {len(sub)}:", {o: f"{v['b']:+.1f} ({v['p']:.2f})" for o, v in out.items()})
''')
text('r:scores-not-associated-with-imagery')
text('q:table5-imagery-slower-false-memories')
code('claim:table5-imagery-slower-false-memories','''
table5 = {}
for name, columns in gt.AUDITORY.items():
    sub["auditory"] = sub[columns].sum(axis=1)
    for label, o in (("PP", "TRhit"), ("PW", "TRomission"), ("WP", "TRfalseAlarm"), ("WW", "TRcorrectRej")):
        table5[name, label] = regress(o, ["auditory", "DELUproneness", "Age", "IQverbal"])
for name in gt.AUDITORY:
    v = table5[name, "WP"]
    ok = [abs(v["high"] - 2224) <= 222.4, abs(v["low"] - 1596) <= 159.6, abs(v["beta"].iloc[0] - .83) <= .083, abs(v["R2"] - .64) <= .064]
    print(f"auditory score {name:10s}: marginal means {v['high']:.0f} and {v['low']:.0f} ms, beta {v['beta'].iloc[0]:.2f}, p = {v['p']:.3f}, R2 {v['R2']:.2f}, "
          f"F = {v['F']:.1f} (p = {v['p_F']:.3f}); within tolerance: {sum(ok)} of 4")
print("Paper: 2224 and 1596 ms, beta .83 (p < .01), R2 .64, F = 3.5 (p = .05)")
raw = sub.groupby("VisScore_high").TRfalseAlarm.agg(["mean", "std", "size"]).round(0)
print("\\nUnadjusted WP response time (ms), 0 low, 1 high:"); print(raw.to_string())
''')
text('r:table5-imagery-slower-false-memories')
text('q:table5-other-response-times')
code('claim:table5-other-response-times','''
PAPER = {"PP": (.52, -.55, -.25, -.12, -.56, .52, 2.2), "PW": (.09, -.48, .13, .53, -.26, .82, 9.0), "WP": (.83, -.35, -.37, -.25, -.77, .64, 3.5), "WW": (.07, -.41, -.16, .50, -.18, .74, 5.8)}
names = ["subgroup", "auditory", "delusion", "age", "verbal IQ", "R2", "F"]
for name in gt.AUDITORY:
    print(f"\\nauditory score {name}: standardised coefficients (two-sided p)")
    for label in ("PP", "PW", "WP", "WW"):
        v = table5[name, label]
        print(f"  {label}: " + ", ".join(f"{n} {b:.2f} ({p:.3f})" for n, b, p in zip(names, v["beta"], v["pvalues"])) + f"; R2 {v['R2']:.2f}, F = {v['F']:.1f}, p = {v['p_F']:.3f}")
    gap = max(abs(a - b) for label in PAPER for a, b in zip([*table5[name, label]["beta"], table5[name, label]["R2"]], PAPER[label][:6]))
    print(f"  largest difference from the 24 printed coefficients and R2: {gap:.2f}")
print("\\nPaper:"); print(pd.DataFrame(PAPER, index=names).T.to_string())
''')
text('r:table5-other-response-times')
text('blocked')
text('summary')
PYEOF
cat > $TMPDIR/dev/dry.py <<'E'
import sys,os,pickle,io,contextlib; D,EN=sys.argv[1:3]; sys.path[:0]=[EN,D]
import matplotlib; matplotlib.use('Agg')
import falsememory as fm; from cells import C
R=pickle.load(open(D+'/runs.pkl','rb')); fm.process_all=lambda *a,**k:R
if os.path.exists(D+'/a.pkl') and len(sys.argv)>3:
    import grouptests as gt,pandas as pd; gt.run_all=lambda s:(pd.read_pickle(D+'/a.pkl'),pd.read_pickle(D+'/b.pkl'))
g={}
for k,t,s in C:
    if k=='code': print('\n#### ',t); exec(compile(s,'<cell %s>'%t,'exec'),g)
    elif k=='text' and s.startswith('r:'): print('-- result',s)
E
cd entries/stephan-otto-2017 && $TMPDIR/dev/v/bin/python $TMPDIR/dev/dry.py $TMPDIR/dev $PWD cached > $TMPDIR/dev/dry.txt 2>&1; tail -3 $TMPDIR/dev/dry.txt; wc $TMPDIR/dev/dry.txt; date -u; sed -n 1,175p $TMPDIR/dev/dry.txt | grep -vE "^sub-[0-9]+ [0-9a-f]{20}"
```

```
~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<cell finding-bold-sidecar>", line 4, in <module>
KeyError: 'MultibandAccelerationFactor'
 132  885 9791 /tmp/claude-1001/dev/dry.txt
Wed Dec 30 20:37:24 UTC 2026

####  None
OpenNeuro ds000203, snapshot 00001: 301 files listed in 13 s

####  sanity
Participants: 26 ; runs with events: 52 ; runs with images: 52

Scores (mean, sd, range) and the paper's Methods and Results:
       column    mean     sd  min  max           paper
          Age   37.31   9.09   24   60      37.3 (9.1)
    Education    5.92   1.67    2    8             5.9
     IQverbal   24.23   4.96    6   30      24.2 (5.0)
      LSHS_14    4.54   3.15    0   11 4.5 (3.2), 0-11
  VisualScore    1.77   0.95    0    3 1.77 (.95), 0-3
DELUproneness    4.65   4.51    0   21 4.7 (4.5), 0-21
[... 91 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user's (only) message: act as **author** of a reproduction attempt in the reproduction registry (repo ` Key content, constraints verbatim where they bind:

- "Follow docs/protocol.md exactly; it is the whole method." Look at the newest entry (entries/fouke-2025/, claims/fouke-2025.yaml, attempts/fouke-2025-01.yaml) for formats, "but do not read docs/pilot-notes.md or other attempts".
- Target: doi:10.1371/journal.pone.0169551 (Stephan-Otto et al. 2017, PLoS ONE) on OPENNEURO:ds000203. Claims file `claims/stephan-otto-2017.yaml` (reader-written and checked): "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6)."
- Read the pinned snapshot 00001 (DOI 10.18112/openneuro.ds000203.v00001) "anonymously" via GraphQL listing and `urls[0]`, "reading into memory". "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it." Read only the parts of large images a claim needs.
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. **Do not commit or push: the workflow commits your changes.**"
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md (`pilot-20`); runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52821951747". Date 2026-12-30.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." If the protocol is ambiguous, make a reasonable choice and record it; "never choose a claim's method silently" (cite passage from the paper; where open run every reading, adopt best-supported as stated assumption or block, and record the question for the paper's authors). "Ask a reader only when you believe the claims file misreads the paper."
- Final message is a report with: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions made and questions for the paper's authors, questions asked of a reader; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what I did; (4) runtime and anything that failed. "Be concise."
- "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost." Time a subset before long commands.
- Time: started 19:19 UTC, stopped at 00:19 UTC. "Check the clock with `date -u` between steps. At 23:34 UTC stop analysing and finish" (record untested claims as blocked, write the record, run the checks). Last clock reading: 20:33 UTC.

System-turn instructions that still apply: make slow commands finish sooner; run independent parts in parallel in one tool call; still run every check; measurement scripts about a minute unless longer is needed for reliability; do not overload the machine or damage the project; before deleting something I did not create, look at it and ask if unexpected; ask for authorization when normally needed; keep the user updated when there is something to tell. Commit attribution lines exist (Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>) but I must not commit. Privacy: never put the user's name/project/email in requests to outside services; use generic client names. Sandbox: default to sandboxed commands; temp files in `$TMPDIR` (/tmp/claude-1001); dotfiles such as `.bashrc`, `.mcp.json`, `.vscode`, `.idea`, `.gitconfig` shown as untracked in the repo root are sandbox placeholders: never stage, commit, delete, move or git-ignore them. Content safety, pronoun (they/them) and authorized-security rules from the system prompt also stand. Prefer dedicated file tools over shell where possible.

**Denied permission:** a `sed` on `/home/runner/.claude/projects/.../tool-results/bvt1im91t.txt` was auto-denied ("do not retry"; no approval surface in this session). I refetched the metadata from the archive. Mention it in the report.

## 2. Key Technical Concepts

Python port of SPM8 (realign, old normalise = affreg + DCT warps, HRF + derivative GLM, 200 s high-pass, AR(1) ReML, second-level t-tests with unequal variances, random-field cluster FWE). Readings O1 (duration impulse/3.5 s), O2 (SRI24/MNI), O3 (unequal/equal variance), O4 (label/8 mm), O5 (auditory sum/verbal/non-verbal). Claims-file rule: presence claims take the outcome all combinations give, otherwise the (a) readings decide as an assumption (impulse, SRI24, unequal, label, sum); absence claims are judged once on the (a) readings of O1, O2, O3, O5, others as variants.

## 3. Files and Code Sections

All created by me in `entries/stephan-otto-2017/` (nothing existing was modified; the only other changes are dev files in `$TMPDIR/dev`):

- **`spmlike.py`**: the SPM port. `SPM8_COMMIT=29d67c03ecd49bac7daca905c734aacc15dadc78`, `SPM12_COMMIT=03ac9473cad402407b6472228377c0167fdc54b8`. Functions: smooth, sample, spm_matrix, realign, affine_register (deterministic +0.25 voxel offset in place of SPM's jitter, so **no random numbers anywhere**), normalise(…, sep, prior "mni"/"imni"/"subj", reg), warp_grid, event_regressors, highpass_basis, reml, fit_first_level, p_rf, voxel_threshold, resel_counts, smoothness, group_test, clusters.
- **`falsememory.py`**: `list_files, read_participants, read_events, read_header, read_bold, load_templates, sri24_to_mni, design, process_run, process_all(files, events, templates, keys, processes=4), clock_curve, clock_curves(files, events, run, more, less)`. Constants EVENT_SHIFT=-4.0, DROP_VOLUMES=5, DESIGNS (impulse / 3.5 s, each also "times as given"), 3 mm GRID, SRI24_ORIGIN=[-120,130,68], SRI24 mirror github muschellij2/sri24 @ `1910b84536976ba5c72498ac19a6ebca40d8d943`, AAL from https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz (not versioned; give a checksum), SPM8 templates EPI.nii and apriori/grey.nii. process_run also returns "signal" (percent of median, all stored volumes), "trials", "motion_mm", "n_volumes", and per space "voxels","fit","betas","ar","mean".
- **`grouptests.py`**: PRESENCE, ITEMS, ABSENCE, EXCLUDED (assumed: run 01 sub-23, run 02 sub-02 + sub-21; other candidate: sub-20; sub-02 + sub-24), `Study` (sample, groups, covariates, contrast_image, test(..., by_trials), spheres(claim, design, space, auditory), similarity(run, weights), label, cluster_table), match_regions, verdict, `run_all(study)` -> (presence, absence) DataFrames, `by_threshold(study, claim, design, auditory)`.
- **`entry.yaml`** (notebook `reproduce_stephan_otto_2017.ipynb`, runtime_minutes 16, helpers listed), **`requirements.in`** (matplotlib nibabel numpy pandas scipy statsmodels), **`requirements.lock.txt`** (locked successfully).

NOT yet written: the notebook, `README.md`, `attempts/stephan-otto-2017-01.yaml`, `questions/stephan-otto-2017.yaml`.

Dev files in `$TMPDIR/dev`: venv `v` (`$TMPDIR/dev/v/bin/python`), `base.pkl` (files, events, templates), `runs.pkl` (process_all output, final code), `a.pkl`/`b.pkl` (presence/absence tables), scripts all.py, g2.py, s1.py, s2.py, beh2.py, t5.py. Usable by patching `fm.process_all` while developing the notebook. read_header, clock_curves, spheres, similarity and by_threshold have not been run yet.

Format facts: example notebook metadata kernelspec python3; cells tagged `sanity`, `finding-<name>`, `claim:<id>`; conclusions are markdown cells starting "**Result: reproduced.** ..." (also "partially reproduced", "not reproduced"); a last markdown cell starting "## Summary" with the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." (also in README.md). Notebook committed without outputs; no literal over 200 numbers; no local paths. Attempt record: schema_version 3, fields id, datasets (archive openneuro, id ds000203, version "00001", doi, relation primary), paper, date, entry, provenance, inputs (what/source), outcomes (claim, outcome, notebook, output, measured, notes, deviations, assumed, blocked_by), findings (kind, statement, about, severity, notebook, output). Attempt `harness`, `model`, `protocol` under provenance.agent; accountable.name. critical/major data findings need notebook + output. Questions file: `questions:` list with claim, asked (date), question, passage, why.

## 4. Errors and Fixes

- README's `urls[0]` returns HTTP 500 (8 tries); the same blob (git hash a07ba9c9… verified) is served at the snapshot file address and the GitHub mirror tag 00001. Report it.
- NITRC (SRI24 home, including sri24_spm8) serves an anti-bot page; not bypassed; used the public GitHub mirror.
- First T1-to-SRI24 warp was poor (label Dice 0.46 against 0.56 for the affine implied by the paper's coordinate pairs); replaced by grey-matter-map registration, reg 10, prior imni: Dice 0.581, 2.8 mm median to the paper's pairs.
- SRI24 origin first guessed (-119,129,69), then set by label agreement to (-120,130,68): 37 of 40 printed peaks get the paper's label.
- ReML voxel scaling used total variance; fixed to residual variance at both levels (true variance ratio 4: 3.42 before, 3.22 after on one synthetic draw, so still somewhat low even over all voxels; selection of active voxels biases it further, 1.56 under null, as SPM's own procedure would). Equal variances are shown as a variant.
- Random jitter removed from affine_register.

## 5. Problem Solving: checks run and results

Synthetic: realign on an exact phantom within 0.02 mm (interpolated-image test recovered about 92%, attributed to interpolation); FWHM 4.6 against true 4.5; voxel FWE 0.067, cluster FWE 0.017 (T 3) and 0.083 (T 4), two-sample T 4 0.133 (60 null simulations, before the ReML scaling fix); betas 3 and 1 recovered; AR 0.38 against 0.4; HRF peak 5 s. Full pipeline: 52 runs in 10.5 min, group tests 1.6 min, about 1.4 GB per process; normalisation fits 0.98 to 0.99. All paper subgroup sizes match (7/8, 7/9, 8/8, 7/7, 11/9, 10/9).

**Dataset facts/findings**
1. Event clock (critical, `finding-event-clock`): picture minus word T in posterior voxels by shift peaks at -4 s (mean 6.64 against 3.31 at 0; 24 of 26 participants at -3 to -5; exceptions sub-14 at 12, sub-25 at 14); recall "with picture" minus "without" peaks at -3 to -4 (3.44/3.40 against 3.06); same for 265- and 267-volume runs. So about two volumes missing before the first stored one. No T1 saturation at run start in most runs.
2. Volumes 265/267, sub-02 run-02 242 (484 s, events to about 522 s); paper 270 collected, 7 discarded; removed volumes undocumented.
3. Which runs were excluded is not stated. Constraints: encoding sub-20 or sub-23; recall sub-02 truncated + sub-21 or sub-24 (from group sizes: one of 21/24 and one of 02/25/26). Leave-one-out map correlation (earlier run, impulse): encoding sub-23 0.20, sub-20 0.71; recall sub-21 -0.12, sub-24 0.22; sub-21 run-02 starts 3.3% high. sub-24 run-02 has large motion spikes. Assumed sub-23 and sub-21; the other run as variant.
4. sub-13 has 0 false alarms but TRfalseAlarm 1328 = its TRcorrectRej (filled in); it is in the paper's t(25) and n=25, which cannot hold for WP contrasts (24 encoding, 23 recall here). sub-08 (1355) and sub-21 (1128) also have equal columns, unverifiable.
5. Trial interval in files mean 5.84 s (5.40 to 8.00), paper 6.68 (5.5 to 9).
6. bold.json: EchoTime 0.40 (paper 40 ms), MultibandAccelerationFactor 4 with 26 distinct slice times, SliceTiming 0.08 to 2.00.
7. events.tsv only onset, duration, event_type (hit/omiss/cor_rejec/false_alarm/miss); no sidecar, no trial response times, encoding responses or stimulus names. Counts agree with participants.tsv; misses sub-04 3, sub-05 1, sub-19 3.
8. sub-11 run-02: global signal steps of about 5% (at about volumes 3 and 135), not reported; sub-11 is high imagery so was in the paper's recall sample.
9. Paper: Table 1 pair SRI24 (-6,23,32) / MNI (6,33,27) inconsistent with the affine that fits the other pairs (median residual 0.75 mm, max 10.5).
Only one snapshot exists (00001, 2018-07-16). Bold files have no duplicate ids; no identical label sequences. Age 37.3/9.1, 10 female, IQ 24.2, LSHS 4.54, imagery 1.77/.95, PDI 4.65 match the paper.

**Behaviour**: PP 25.38 (sd 7.40), WP 9.54 (6.72); RT WP 1860.0, PP 1575.9, t(25)=4.425, two-sided p=.000165 (one-sided fits p<.0001), without sub-13 t(24)=4.61; medians not testable (only averages stored). Subgroups 7 and 9, 2.857 and 0.667, t(14)=9.62. Correlations n=26: r with non-verbal .451 (p .021), sum .426 (p .030), verbal .129; rho with delusion .454 (p .020). Scores regression p for subgroup (sum): .715, .734, .383, .388 (others .216 or more). Table 5 WP: non-verbal beta .83, p .010, R2 .64, F 3.49, EMM 2224 and 1596 (exact match to paper); sum beta .67 p .020 R2 .59 EMM 2157/1648. Other RTs with sum: p .351, .674, .730; non-verbal beta .52, .09, .06, p .118, .641, .776.
O5 is therefore settled by the data as (c) items 5 and 7, but the claims file's rule makes the sum decide for fMRI claims: follow the file, show all, and ask a reader.

**fMRI outcomes by the file's rule (clock -4 s, assumed exclusions), final cached run**
- table1-pictures-over-words: reproduced, 4/4 (T 6.14; 7 of 8 readings full); times as given: not/partial.
- table1-words-over-pictures: not_reproduced (cluster p .33); 3.5 s gives 2/2 by O4(b).
- table1-encoding-pictures-loc: partially (left p .113, right found at p .208); 3.5 s reproduced.
- table1-encoding-words-none: reproduced (largest 16 voxels, p .976). table1-false-memory-none-over-ww: reproduced (29, p .885).
- table1-encoding-words-over-pictures: partially, 2/4; 3.5 s 4/4.
- table1-false-memory-over-pp: not_reproduced (p .59, .99); 3.5 s SRI24 (b) 2/2.
- table2-imagery-correct-none: not_reproduced (PP > PW 283 voxels, p .0059, (15,-10,-16) parahippocampal).
- table2-imagery-wp-ww: not_reproduced 0/3 (up to 1/3 with non-verbal); table2-imagery-wp-pp: not_reproduced 0/4 (up to 2/4 with non-verbal).
- encoding-hallucination-none, encoding-delusion-none: reproduced.
- table3-recall-pp-pw: partially 1/5 (right caudate p .047); table3-recall-pp-ww: partially 2/3 (all 8 readings partial); times as given: none.
- table3-recall-ww-none, table3-recall-false-none: reproduced.
- table4-imagery-pp-ww: not_reproduced (0 of 48 readings); table4-imagery-wp-pp: not_reproduced (0 of 48).
- table4-imagery-correct-none: reproduced. table4-imagery-wp-ww: not_reproduced 0/5; with 3.5 s + non-verbal 5/5 (3/5 to 5/5).
- recall-hallucination-none, recall-delusion-none: reproduced.
- Behaviour: recall-scores, rt-false-memories-longer, imagery-subgroups, imagery-correlates-with-proneness, scores-not-associated-with-imagery, table5-imagery-slower-false-memories, table5-other-response-times: reproduced. imagery-lower-than-norm: blocked, data_missing (own mean 1.77 checked; 210 scores are a personal communication).
Earlier P > W with 3.5 s (sub-20 excluded) gave clusters 676, 449, 117, 64 voxels against the paper's 639, 338, 111, 73.

## 6. All User Messages

- One user message: the task described in section 1 (with the security/handling constraints quoted there: anonymous reads, no files to disk, no unversioned keys, no commit or push, no reading of pilot notes or other attempts).

## 7. Pending Tasks

1. Write the notebook: header (paper, version and why, text read, claims table, inputs, no random numbers); sanity cell(s) and list of file ids read; finding cells (event-clock, stored-volumes, excluded-runs, no-false-alarms, trial-interval, bold-sidecar, no-trial-responses, signal-step); template checks (labels, coordinate pairs, overlap); process_all; quality table and similarity; run_all; one section per claim with deciding reading, all readings, threshold variation, spheres, clock and exclusion variants, trial-weighted P > W, T 3.0 maps for table2-wp-ww and table4-wp-ww, absence largest clusters and reverse direction; Result cells; Summary.
2. Write README.md, attempts/stephan-otto-2017-01.yaml, questions/stephan-otto-2017.yaml (O5 deciding reading; passages Table 5, r = .45, Methods Scales).
3. Methods_unavailable findings for the authors: event duration, excluded runs, EPI template in SRI24 space, clock/volumes, which LSHS sub-score.
4. Run `python tools/entry.py all entries/stephan-otto-2017`, compare text with executed outputs, then `python tools/entry.py handover entries/stephan-otto-2017`.
5. Final report.

## 8. Current Work

I had just added `read_header` to falsememory.py and `similarity` and `by_threshold` to grouptests.py, written entry.yaml and requirements.in, and locked the environment ("wrote stephan-otto-2017/requirements.lock.txt (Python 3.13, with hashes)"), after reviewing the example notebook's conventions. The notebook was about to be written.

## 9. Optional Next Step

Build the notebook with a builder script kept in `$TMPDIR/dev` (nbformat), test its cells against the cached `runs.pkl` by patching `fm.process_all`, then run `entry.py all`. This continues the user's request: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."; my last stated step was "Before writing the notebook, I'm checking the example's formatting conventions for results and summary."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cca7b5f-8c1f-416d-b81c-2db0dc7f7bf5.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The sidecar key name differs from my notes, so I'll read the actual keys.

**Agent calls Bash**

```bash
cd $TMPDIR/dev && v/bin/python - <<E
import sys; sys.path[:0]=["$OLDPWD"]
import falsememory as fm
f=fm.list_files(); print(fm.fetch(f["task-visualimageryfalsememory_bold.json"]["urls"][0]).decode())
E
```

```
{
    "RepetitionTime": 2.0,
    "TaskName": "Visual imagery false memory",
    "EchoTime": 0.40,
    "FlipAngle": 90,
    "SliceTiming": [0.08, 1.08, 0.15, 1.15, 0.23, 1.23, 0.31, 1.31, 0.38, 1.38, 0.46, 1.46, 0.54, 1.54, 0.62, 1.62, 0.69, 1.69, 0.77, 1.77, 0.85, 1.85, 0.92, 1.92, 1.00, 2.00],
    "SliceEncodingDirection": "k-",
    "MultibandAccellerationFactor": 4,
    "ParallelReductionFactorInPlane": 2,
    "PhaseEncodingDirection": "j",
    "Manufacturer": "General Electric",
    "ManufacturersModelName": "Signa HDe",
    "MagneticFieldStrength": 1.5,
    "CogAtlasID": "http://www.cognitiveatlas.org/task/id/trm_4f240edf92865"

}
Shell cwd was reset to
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && python3 - <<'E'
p='cells.py'; s=open(p).read()
s=s.replace('print("MultibandAccelerationFactor:", sidecar["MultibandAccelerationFactor"], "with"','print("MultibandAccellerationFactor (so spelled):", sidecar["MultibandAccellerationFactor"], "with"')
s=s.replace('"x".join(f"{v:g}" for v in h["pixdim"][1:4])','"x".join(f"{v:.2f}" for v in h["pixdim"][1:4])')
open(p,'w').write(s)
E
E=entries/stephan-otto-2017
time v/bin/python dry.py $PWD $E cached > dry.txt 2>&1; tail -2 dry.txt; wc dry.txt; date -u; awk '/#### *finding-bold/{f=1} f' dry.txt | head -c 24000
```

**Agent calls Bash**

```bash
cd $HOME/work/encore-registry/encore-registry; grep -nE "id:|criterion|expected|statement" claims/stephan-otto-2017.yaml | cut -c1-420 | head -150
```

```
real	2m14.792s
user	6m43.930s
sys	0m10.681s
WW      0.07     -0.41     -0.16  0.50      -0.18  0.74  5.8
-- result r:table5-other-response-times
 1294 11394 93808 dry.txt
Wed Dec 30 20:40:44 UTC 2026
####  finding-bold-sidecar
EchoTime: 0.4 s (paper: 40 ms)
MultibandAccellerationFactor (so spelled): 4 with 26 slices at 26 different times (a factor of 4 would give at most 7)
SliceTiming: 0.08 to 2.0 s, TR 2.0 s

####  finding-trial-responses
Columns of the event files: ['duration', 'event_type', 'onset']
Event labels: ['cor_rejec', 'false_alarm', 'hit', 'miss', 'omiss']
Files that describe the event columns: none
Encoding events with their own answer (vegetable or other): none; run-01 carries the labels given by the answer at recall

####  finding-signal-step
sub-11 run-02, head signal (% of median), mean of volumes 0-1, 5-130, 140-264: 104.0 97.4 103.8
[... 310 more lines not kept]
```

```
15:# The text supplied has no data availability statement and names no dataset version.
92:# of the readings their criterion names. Absence is judged once, on the paper's test with the (a)
103:- id: recall-scores
104:  statement: Of 45 presented pictures, participants correctly remembered 25.4 as pictures on average
110:  expected:
119:  criterion: Per participant, counts of PP and WP trials from the recall responses, averaged over
124:- id: rt-false-memories-longer
125:  statement: Response times at recall were longer for false memories of pictures (1860 ms) than for
137:  expected:
146:  criterion: Per participant, the response time of WP and of PP trials in the recall run, summarized as
154:- id: imagery-subgroups
155:  statement: The visual imagery score separates a high imagery subgroup (7 participants, mean 2.86)
166:  expected:
184:  criterion: The imagery score is the sum of the two added items, each rated 0 to 3. Low is a score of 0
190:- id: imagery-correlates-with-proneness
191:  statement: The visual imagery score correlates with the auditory hallucination proneness score (r =
207:  expected:
214:  criterion: Over participants, the Pearson correlation (read from the symbol r) with auditory
221:- id: imagery-lower-than-norm
222:  statement: The sample as a whole had a lower visual imagery score (mean 1.77) than 210 participants
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; awk '/claim:table1-encoding-words-over-pictures/{f=1} f' dry.txt | cut -c1-230 | head -330
```

```
####  claim:table1-encoding-words-over-pictures
WW > PP, encoding; n = 25, 22 degrees of freedom

The (a) readings of O1, O2, O3 and O5:
O4 matching   T found              outcome                                                    regions
          a 3.0   2/4 partially_reproduced            Precuneus R/L, Mid. temporal R, Inf. parietal R
          b 3.0   2/4 partially_reproduced Precuneus R/L, Mid. temporal R, Angular R, Inf. parietal R
lowest cluster FWE p within 8 mm of each printed peak: {'Ant. cingulate R': '0.55', 'Med. sup. frontal L': '0.82', 'Precuneus R/L': '0.0016', 'Mid. temporal R': '0.0016', 'Angular R': '0.0016', 'Inf. parietal R': '0.0016', 'Mid. t

Clusters in SRI24 space at T = 3.00, the (a) readings (smoothness 14.2, 14.3, 13.2 mm; 20 clusters, the six largest):
 voxels  p_FWE peak_T                                                                                     peaks
    278 0.0016    5.2            (-3, -76, 20) Precuneus_L; (6, -73, 23) Precuneus_R; (12, -79, 20) Precuneus_R
    278 0.0016    6.5       (51, -64, 2) Temporal_Mid_R; (60, -61, -7) Background; (42, -58, 29) Parietal_Inf_R
     89   0.18    4.1                                  (-42, -67, 20) Angular_L; (-33, -73, 17) Occipital_Mid_L
     69   0.33    5.0                             (-42, -22, -4) Temporal_Sup_L; (-57, -22, -13) Temporal_Mid_L
     50   0.55    4.9 (12, 17, 29) Cingulum_Ant_R; (6, 23, 23) Cingulum_Ant_R; (9, 11, 35) Frontal_Sup_Medial_R
     39   0.71    4.2                                 (57, -43, 2) Temporal_Sup_R; (54, -43, -7) Temporal_Mid_R

Clusters in SRI24 space at T = 3.00, events of 3.5 s (smoothness 14.5, 14.5, 13.7 mm; 26 clusters, the six largest):
 voxels  p_FWE peak_T                                                                                     peaks
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; awk '/claim:table1-encoding-words-over-pictures/{f=1} f' dry.txt | cut -c1-230 | sed -n '331,640p'
```

```
Amygdala L       3.5 s  non-verbal 6.93   9     3.4e-05  high 0.03, low -0.28
        Insula R       3.5 s  non-verbal 4.71   9     0.00055  high 0.10, low -0.12
Inf. occipital L       3.5 s  non-verbal 3.27   9      0.0048 high -0.65, low -0.80
   Precuneus R/L       3.5 s  non-verbal 4.42   9     0.00083 high -0.04, low -0.31
      Amygdala L       3.5 s         sum 3.06   9      0.0068  high 0.03, low -0.28
        Insula R       3.5 s         sum 2.94   9      0.0083  high 0.10, low -0.12
Inf. occipital L       3.5 s         sum 2.83   9      0.0099 high -0.65, low -0.80
   Precuneus R/L       3.5 s         sum 2.51   9       0.017 high -0.04, low -0.31

Items found at other voxel thresholds:
O1 duration O5 auditory   T  the paper's T found, O4 (a) found, O4 (b)
    impulse         sum 3.0          False           0/4           0/4
    impulse         sum 3.5          False           0/4           0/4
    impulse         sum 4.0           True           0/4           0/4
      3.5 s  non-verbal 3.0          False           1/4           3/4
      3.5 s  non-verbal 3.5          False           2/4           3/4
      3.5 s  non-verbal 4.0           True           1/4           1/4
      3.5 s         sum 3.0          False           0/4           0/4
      3.5 s         sum 3.5          False           0/4           0/4
      3.5 s         sum 4.0           True           0/4           0/4
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; awk '/claim:table1-encoding-words-over-pictures/{f=1} f' dry.txt | cut -c1-230 | sed -n '641,1000p'
```

```
300 6.2e-05    7.2  (-9, -76, 20) Precuneus_L; (-12, -76, 35) Parietal_Sup_L; (-27, -70, 38) Parietal_Sup_L
    183  0.0016    6.8 (-9, -1, 50) Supp_Motor_Area_L; (-30, 14, 47) Frontal_Mid_L; (-42, 17, 32) Frontal_Mid_L
     91   0.037    5.8      (39, -70, 26) Angular_R; (27, -64, 50) Parietal_Sup_R; (30, -64, 38) Parietal_Sup_R
     65     0.1    8.2                     (-12, -19, 23) LateralVentricle_L_y111; (-6, -25, 29) Cingulum_Mid_L
     59    0.13    5.1       (33, 11, 44) Frontal_Mid_R; (24, 14, 47) Frontal_Mid_R; (39, -1, 44) Frontal_Mid_R
     48    0.21    5.4                                  (-48, -4, 44) Precentral_L; (-48, -16, 38) Precentral_L
Printed clusters, voxels (FWE p): 199 (0.001), 197 (0.001), 141 (0.001)

Items found under every reading:
O4 matching                                     a    b
O1 duration O2 space O3 variance O5 auditory          
3.5 s       MNI      equal       non-verbal   4/5  5/5
                                 sum          0/5  0/5
                                 verbal       0/5  0/5
                     unequal     non-verbal   5/5  5/5
                                 sum          0/5  0/5
                                 verbal       0/5  0/5
            SRI24    equal       non-verbal   3/5  5/5
                                 sum          0/5  0/5
                                 verbal       0/5  0/5
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 18,102p claims/stephan-otto-2017.yaml; sed -n 750,800p claims/stephan-otto-2017.yaml
```

```
#
# DATA THE PAPER USED (Methods)
# - 26 healthy participants (10 female, age mean 37.3, sd 9.1), with education level and verbal IQ
#   (Acentuacion de Palabras test, mean 24.2, sd 5.0).
# - Questionnaires: Launay-Slade Hallucination Scale (LSHS; global score mean 4.5, sd 3.2, range 0 to
#   11; auditory non-verbal and verbal sub-scores), two added items whose sum is the visual imagery
#   score (mean 1.77, sd .95, range 0 to 3), and the Peters Delusion Inventory (mean 4.7, sd 4.5,
#   range 0 to 21).
# - Encoding run: 90 items, 45 as words and 45 as word/picture pairs, 3.5 s each, onset asynchrony
#   5.5 to 9 s (exponential, mean 6.68 s), judged as vegetable or other. Two stimulus versions,
#   counterbalanced. A 6-minute delay with a structural scan followed.
# - Recall run: the 90 labels, 3.5 s each, similar timing, judged as seen with or without picture.
#   Responses and response times recorded. At encoding the paper names responses and misses only.
# - Trial types, set by the response at recall for both runs: PP (picture remembered as picture), PW
#   (picture remembered as word), WW (word remembered as word), WP (word remembered as picture, the
#   false memories). P is all presented pictures, W all presented words.
# - fMRI at 1.5 T, 270 volumes, TR 2 s, TE 40 ms, 26 interleaved slices of 4 mm with 1 mm gap, 64 x 64
#   matrix, 24 cm field of view. The first seven volumes of each run were discarded.
# - Excluded for machine errors: one participant of the low imagery subgroup from encoding (25 left)
#   and two participants outside both imagery subgroups from recall (24 left).
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
grep -nEi "assum|reader|question|summary|result:|partial|absence|severity|critical|methods_unavail|kind" docs/protocol.md | cut -c1-600 | head -90; ls attempts questions findings 2>/dev/null | head -20
```

```
13:- The **reader** reads the paper and writes the claims file: every finding,
14:  and how each is to be tested, taken from the paper. A second reader checks
15:  it against the paper. Readers never see the dataset's data.
19:  lacks it takes from the paper, citing the passage, and it asks a reader
26:stated as an assumption, and the outcome is marked as resting on it.
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
32:`author`, `author-answers` when a reader answered a question on the claims
43:## Reader
85:     reader check the statement against the paper without opening it. For a
133:     adopts the reading the paper best supports, as an assumption, or blocks
136:     choice the paper does not make is marked as resting on an assumption.
137:   - For a claim of absence ("no difference", "did not change"), the
141:     several readings does not apply: absence is judged on the paper's test
175:A second reader, in a separate run, checks the claims file against the paper:
186:### 6. Answer questions
188:A reader is asked only when the author or a verifier believes the claims file
192:takes it from the paper. The reader, who has not seen the data, checks each
193:question against the paper and decides whether the claims file is to change.
194:Where it is, the reader amends the claim, and the question's `answer` says
196:the claim stands. The reader marks each question answered in
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | cut -c1-900 | head -170; ls questions entries/fouke-2025; head -40 questions/*.yaml | cut -c1-500; cat entries/fouke-2025/README.md; cat entries/stephan-otto-2017/entry.yaml
```

```
<persisted-output>
Output too large (975.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cca7b5f-8c1f-416d-b81c-2db0dc7f7bf5/tool-results/byicdwioh.txt

Preview (first 2KB):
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
[... 29 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 316,
 "limit": 350
}
```

```
316	   A claim that depends on a blocked claim is blocked for the same reason.
317	
318	6. Take from the paper what the claims file does not say. When a claim needs
319	   a method detail the claims file does not give (which trials, which subset,
320	   a window, a threshold, what a measure is compared with), take it from the
321	   paper: the main text, the Methods, the legends, the supplement or the code
322	   it links. Search all of them, and where they disagree, follow the order of
323	   reader, step 2. Record each detail taken as a deviation that quotes or
324	   cites the passage, and cite it too in the notebook or the helper, so that
325	   the verifier can check it. A detail taken this way never changes the
326	   claim's statement, expected values or criterion.
327	   - When the paper allows more than one reading of a detail that could
328	     change the outcome, run every reading, as for the readings a criterion
329	     names (reader, step 3). The outcome is the one they all give.
330	   - When the readings give different outcomes, or the paper does not settle
331	     the detail, you may adopt the choice best supported by the paper, the
332	     methods it cites, the code it links and the field's standard practice.
333	     Record it as an assumption: a deviation that says what was assumed and
334	     why, and `assumed: true` on the outcome. The notebook still shows the
335	     result under every plausible reading, so that the outcome's dependence
[... 330 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/README.md; cat entries/stephan-otto-2017/entry.yaml; tail -c 3500 attempts/fouke-2025-01.yaml; ls questions | head; ls schema* tools; date -u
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
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
grep -nEi "auditory|LSHS" paper/*0169551.txt | cut -c1-420 | head -50; grep -nEi "machine|exclu|discard|template" paper/*0169551.txt | cut -c1-500; sed -n 103,240p claims/stephan-otto-2017.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open('claims/stephan-otto-2017.yaml').read()
i=t.index('- id: table1-pictures-over-words'); j=t.index('checks:\n',i)
print(t[i:j][:26000])
E
```

```
- id: table1-pictures-over-words
  statement: At encoding, word/picture pairs activated the bilateral fusiform and lingual gyri and the
    left middle occipital gyrus more than words alone (P > W).
  source: Results, Perception, paragraph 1; Table 1, upper section
  quote: The presentation of word/picture pairs activated bilateral fusiform and lingual gyri, as well
    as the left middle occipital gyrus
  statistics:
  - about: left fusiform cluster, 338 voxels, SRI24 peak -27, -70, -16
    test: one-sample t-test, cluster level
    p: 0.001
    corrected: FWE
    n: 25 participants
  - about: right fusiform cluster, 639 voxels, SRI24 peak 24, -64, -13
    test: one-sample t-test, cluster level
    p: 0.001
    corrected: FWE
    n: 25 participants
  - about: right and left lingual cluster, 111 voxels, SRI24 peak -3, -85, -19
    test: one-sample t-test, cluster level
    p: 0.001
[... 414 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && v/bin/python - <<'E'
import pandas as pd
a=pd.read_pickle('a.pkl')
d=a[a['O1 duration'].eq('impulse')&a['O2 space'].eq('SRI24')&a['O3 variance'].isin(['','unequal'])&a['O5 auditory'].isin(['','sum'])]
d=d[(d['O4 matching']=='a')|(d.claim=='table1-encoding-pictures-loc')]
d['v']=d.found+' '+d.outcome
print(d.pivot(index='claim',columns=['clock','excluded'],values='v').to_string())
e=a[a['O1 duration'].eq('impulse')&a['O2 space'].eq('SRI24')&a['O3 variance'].eq('unequal')&a['O5 auditory'].eq('non-verbal')&(a.clock=='4 s earlier')]
print(e[['claim','excluded','O4 matching','found','outcome']].to_string())
b=pd.read_pickle('b.pkl'); print(b[(b.claim=='table2-imagery-correct-none')&(b['O5 auditory']=='non-verbal')&(b.direction=='stated')].groupby(['clock','excluded','O1 duration']).significant.sum())
E
```

```
clock                                             4 s earlier                                            as given                          
excluded                                              assumed           other candidate                   assumed           other candidate
claim                                                                                                                                      
table1-encoding-pictures-loc         1/2 partially_reproduced  1/2 partially_reproduced        0/2 not_reproduced        0/2 not_reproduced
table1-encoding-words-over-pictures  2/4 partially_reproduced  2/4 partially_reproduced        0/4 not_reproduced  1/4 partially_reproduced
table1-false-memory-over-pp                0/2 not_reproduced        0/2 not_reproduced        0/2 not_reproduced        0/2 not_reproduced
table1-pictures-over-words                     4/4 reproduced            4/4 reproduced  1/4 partially_reproduced  2/4 partially_reproduced
table1-words-over-pictures                 0/2 not_reproduced        0/2 not_reproduced  1/2 partially_reproduced  1/2 partially_reproduced
table2-imagery-wp-pp                       0/4 not_reproduced        0/4 not_reproduced  1/4 partially_reproduced        0/4 not_reproduced
table2-imagery-wp-ww                       0/3 not_reproduced        0/3 not_reproduced        0/3 not_reproduced        0/3 not_reproduced
table3-recall-pp-pw                  1/5 partially_reproduced        0/5 not_reproduced        0/5 not_reproduced        0/5 not_reproduced
table3-recall-pp-ww                  2/3 partially_reproduced  2/3 partially_reproduced        0/3 not_reproduced        0/3 not_reproduced
table4-imagery-pp-ww                       0/2 not_reproduced        0/2 not_reproduced        0/2 not_reproduced        0/2 not_reproduced
table4-imagery-wp-pp                       0/2 not_reproduced        0/2 not_reproduced        0/2 not_reproduced        0/2 not_reproduced
table4-imagery-wp-ww                    
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '47p;69p;71p;75,81p;301p;711p' paper/*0169551.txt; cd $TMPDIR/dev; python3 - <<'E'
p='cells.py'; s=open(p).read()
old='''        print(f"  event times {clock}, runs left out: {excluded}:", readings(pick(presence, claim, clock=clock, excluded=excluded).outcome))'''
new='''        other = pick(presence, claim, clock=clock, excluded=excluded)
        same = pick(other, claim, **{**DECIDING, "clock": clock, "excluded": excluded}, **{"O3 variance": "unequal", "O5 auditory": "sum"})
        print(f"  event times {clock}, runs left out: {excluded}: {readings(other.outcome)}; found under the (a) readings {same.found.iloc[0]}")'''
assert old in s; s=s.replace(old,new)
s=s.replace('clusters, the six largest)','clusters; at most six shown)')
open(p,'w').write(s)
E
grep -c "at most six" cells.py; sed -n 1,60p $OLDPWD/entries/stephan-otto-2017/grouptests.py; grep -n "O5\|O1\|auditory" $OLDPWD/entries/stephan-otto-2017/*.py | cut -c1-200 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,75p entries/stephan-otto-2017/falsememory.py; sed -n 1,45p entries/stephan-otto-2017/spmlike.py; python3 - <<'E'
import json,re
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(json.dumps(n['metadata'])[:400]); c=n['cells']
print(''.join(c[0]['source'])[:3500]); print('=====',''.join(c[-1]['source'])[:3000])
E
tail -40 questions/adams-2017.yaml >/dev/null; cat questions/README.md | head -60; ls papers/datasets/*stephan* && cat papers/datasets/*stephan*
```

```
"""Loading and first-level analysis for OpenNeuro ds000203 (Stephan-Otto et al. 2017, PLoS ONE,
doi:10.1371/journal.pone.0169551): encoding (run-01) and recall (run-02) fMRI of 26 participants.

Everything is read into memory from the pinned snapshot 00001; nothing is written to disk.

Where the parameters come from:

- Methods, "fMRI data preprocessing": realignment to the first image, transformation to SRI24 space
  with an EPI template as target, 8 mm smoothing, no slice-timing correction.
- Methods, "fMRI data analysis": four event types set by the response at recall, canonical HRF with
  its time derivative, six motion parameters, 200 s high-pass filter, AR(1).
- Results, paragraph 2: missed responses are not modelled.
- Methods, "fMRI data acquisition": the first seven volumes of each run were discarded. See
  DROP_VOLUMES.
- The claims file: the 3 mm grid, the readings O1 (event duration 0 or 3.5 s) and O2 (SRI24 or MNI
  template).
- Assumption, EVENT_SHIFT: the event times are used 4 s earlier than the files give them, because
  the images respond as if two volumes were missing before the first stored one (the notebook's
  cell `finding-event-clock`). The analysis with the times as given is run as well.
- Standard choices that cannot change a result: SPM8's defaults, named in spmlike.py.
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; E=$OLDPWD/entries/stephan-otto-2017
python3 - $E <<'P'
import sys
p=sys.argv[1]+'/falsememory.py'; s=open(p).read()
old='the paper gives them (37 of 40; the notebook shows the count and its neighbours).'
assert old in s; s=s.replace(old,'the paper gives them most often (37 of 41; the notebook shows the count).'); open(p,'w').write(s)
p='cells.py'; s=open(p).read()
old='''    print(f"  best shift of the mean curve'''
new='''    print("  own best shift outside -5 to -3 s:", {s[4:]: int(b) for s, b in best.items() if not -5 <= b <= -3})
'''+old
assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
P
cat > texts.py <<'PYEOF'
import yaml,re,textwrap
ROOT=''
claims=yaml.safe_load(open(ROOT+'claims/stephan-otto-2017.yaml'))['claims']
OUT={'recall-scores':'reproduced','rt-false-memories-longer':'reproduced','imagery-subgroups':'reproduced','imagery-correlates-with-proneness':'reproduced',
'imagery-lower-than-norm':'blocked: data missing','table1-pictures-over-words':'reproduced','table1-words-over-pictures':'not reproduced','table1-encoding-pictures-loc':'partially reproduced',
'table1-encoding-words-none':'reproduced','table1-encoding-words-over-pictures':'partially reproduced','table1-false-memory-none-over-ww':'reproduced','table1-false-memory-over-pp':'not reproduced',
'table2-imagery-correct-none':'not reproduced','table2-imagery-wp-ww':'not reproduced','table2-imagery-wp-pp':'not reproduced','encoding-hallucination-none':'reproduced','encoding-delusion-none':'reproduced',
'table3-recall-pp-pw':'partially reproduced','table3-recall-pp-ww':'partially reproduced','table3-recall-ww-none':'reproduced','table3-recall-false-none':'reproduced','table4-imagery-pp-ww':'not reproduced',
'table4-imagery-correct-none':'reproduced','table4-imagery-wp-ww':'not reproduced','table4-imagery-wp-pp':'not reproduced','recall-hallucination-none':'reproduced','recall-delusion-none':'reproduced',
'scores-not-associated-with-imagery':'reproduced','table5-imagery-slower-false-memories':'reproduced','table5-other-response-times':'reproduced'}
ASSUMED={'table1-pictures-over-words','table1-words-over-pictures','table1-encoding-pictures-loc','table1-encoding-words-over-pictures','table1-false-memory-over-pp','table2-imagery-correct-none','table2-imagery-wp-ww','table2-imagery-wp-pp','encoding-delusion-none','table3-recall-pp-pw','table4-imagery-wp-ww'}
assert set(OUT)=={c['id'] for c in claims}
SENT='A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper\'s method.'
T={}
T['header']='''# Reproducing Stephan-Otto et al. (2017) from OpenNeuro ds000203

Paper. Stephan-Otto C, Siddi S, Senior C, Muñoz-Samons D, Ochoa S, Sánchez-Laforga AM, Brébion G (2017). Visual imagery and false memory for pictures: a functional magnetic resonance imaging study in healthy participants. PLoS ONE 12(1): e0169551. [doi:10.1371/journal.pone.0169551](https://doi.org/10.1371/journal.pone.0169551). The claims file was written from the full text, which is open access. This attempt used the same text.

Dataset. [OpenNeuro ds000203](https://openneuro.org/datasets/ds000203/versions/00001), snapshot 00001 (doi:10.18112/openneuro.ds000203.v00001). It is the only published snapshot, so there was no other to choose. It holds the questionnaire and recall scores, the events, and the fMRI of 26 participants for the encoding run (run-01) and the recall run (run-02). Files are listed with the archive's anonymous API at the pinned snapshot and read into memory.

Outside inputs. SPM8's EPI template and grey matter prior (GitHub `spm/spm8`), the SRI24 atlas images and SRI24/TZO labels (GitHub `muschellij2/sri24`), and the AAL labels in MNI space (GIN, `aal_for_SPM12`). `falsememory.py` gives commits and addresses.

Method. SPM8 runs under MATLAB, so `spmlike.py` ports the parts of it the Methods name: realignment, the old normalisation, smoothing, the first-level model with AR(1), the group t-tests and the random-field cluster p-values. No random numbers are drawn anywhere.

Readings. The claims file names the details the paper leaves open. For fMRI these are O1, event duration (a: impulse, b: 3.5 s); O2, template (a: SRI24, b: MNI); O3, variances in the subgroup tests (a: unequal, b: equal); O4, when a region counts as found (a: a listed peak carries its label, b: a cluster voxel within 8 mm of the printed peak); and O5, the auditory proneness score (a: sum, b: verbal, c: non-verbal). Every combination is run. Where they differ, the claims file lets the (a) readings decide.

Two more choices are assumptions of this attempt, and both are also run the other way. Event times are used 4 s earlier than the files give them (see "The clock of the events"). The runs left out for machine errors are taken to be the encoding run of sub-23 and the recall runs of sub-02 and sub-21 (see "Which runs were left out").

| Claim | Status |
|---|---|
'''+'\n'.join(f"| {c['id']} | {'blocked: the comparison scores are not available' if OUT[c['id']].startswith('blocked') else 'tested'} |" for c in claims)
T['check']='''## Data check

Scores and counts first, then the image files. Each is printed beside the paper's value where it gives one.'''
T['clock']='''The scores agree with the paper's, and the event files with `participants.tsv`. The matrix, voxel size and TR agree with the Methods.

### The clock of the events

Do the event times and the images share a clock? A picture drives visual cortex more than a word, so in each run the T value of that contrast should be highest when the event times are right. The cell below moves the event times in steps of 1 s, fits an impulse HRF model at each step, and averages the T of the 100 highest voxels in the back of the brain. For recall it contrasts "with picture" and "without picture" answers.'''
T['clock_after']='''At encoding the contrast is highest with the event times 4 s earlier than the files give them, in the mean and, to within 1 s, in 24 of 26 participants. This is an offset, not a slow response: the model already contains the haemodynamic delay. At recall the contrast is weaker. Its mean peaks at 3 s earlier, and single participants do not settle it, so for recall the offset is established for the group only.

Two volumes last 4 s. The event times are therefore used as if they count from two volumes before the first stored one, and five more volumes are dropped, which makes the seven of the Methods. This is an inference from the images. Results with the times as given are shown for every claim.

### Volumes, left-out runs and other checks

The Methods say 270 volumes were collected and the first seven discarded.'''
T['templates']='''What these checks show. One recall run stops before the task ends. The paper's subgroup sizes leave two candidates for the encoding run it dropped and, with sub-02's short run, two pairs for recall. sub-13 has no false memory trial, so it cannot enter a contrast with WP, and its false memory response time in `participants.tsv` equals its response time for correct rejections. The trial interval is shorter than the paper says. The sidecar has an echo time ten times the paper's.

## Templates and labels

The paper prints each peak in SRI24 and in MNI coordinates. This gives a check of the atlas origin, which the image files do not state in the paper's convention, and of the warp made here between the two templates. The origin was set to the offset at which the atlas gives the printed peaks the paper's labels most often. It uses the paper's peaks and labels only, and no result of this attempt.'''
T['firstlevel']='''## First level

Each run is realigned, normalised to both templates, smoothed and modelled under both event durations and both clocks. The table gives, per run, the trials, the largest head movement (mm), the correlation of the normalised image with its template, the voxels analysed and the AR(1) coefficient.'''
T['grouplevel']='''### Which runs were left out

"Due to machine errors, data from the encoding task for one participant (from the low imagery subgroup) were disregarded, as were data from the recall task for two other participants" (Methods). The files do not say which. At encoding, sub-23's map is the second least like the others and sub-20's the most like them, so sub-23 is assumed. At recall sub-02's run is cut short. Of sub-21 and sub-24, sub-21 is less like the others and its first volume is 3.2% above the run's median. That evidence is weak. The other candidates, sub-20 and sub-24, are run as a variant.

## Group tests

All readings are computed here and shown claim by claim below.'''
NOTE={
'recall-scores':'','rt-false-memories-longer':'`participants.tsv` holds one average response time per answer type and participant. No single trial times are in the files, so the median reading of O7 cannot be run.',
'imagery-subgroups':'The two items are not in the files, only their sum and a subgroup flag, which is used as given.',
'imagery-correlates-with-proneness':'',
}
for c in claims:
    q=f"### {c['id']}\n\n> {' '.join(c['statement'].split())}"
    if NOTE.get(c['id']): q+='\n\n'+NOTE[c['id']]
    T['q:'+c['id']]=q
R={
'recall-scores':('Reproduced','''Participants remembered 25.38 of 45 pictures as pictures (sd 7.4) and 9.54 of 45 words as pictures (sd 6.7), as the paper says. In the 24 participants assumed to have usable recall images the means are 25.08 and 9.50.'''),
'rt-false-memories-longer':('Reproduced','''False memories took 1860 ms and correct memories of pictures 1576 ms, t(25) = 4.43, two-sided p = 0.00017. The printed p < .0001 fits a one-sided test (8.3e-05). The 26 include sub-13, who had no false memory and whose value is that of the correct rejections. Without sub-13, t(24) = 4.61.'''),
'imagery-subgroups':('Reproduced','''The flag gives 7 high (mean 2.86) and 9 low participants (mean 0.67), t(14) = 9.62. One of the high participants has a sum of 2, which the paper's rule allows (a rating of 2 on one item), but the items are not in the files.'''),
'imagery-correlates-with-proneness':('Reproduced','''Over all 26 participants, r = 0.43 with the sum of the auditory items and 0.45 with the non-verbal ones, and rho = 0.45 with delusion proneness, all with two-sided p of 0.030 or less. The verbal score alone does not correlate (r = 0.13, p = 0.53). The paper's p < .025 fits the non-verbal score (0.021) and not the sum (0.030).'''),
'table1-pictures-over-words':('Reproduced','''All four regions are found under the deciding readings, with cluster FWE p of 3.4e-06 or less, and with trial-number weights. Seven of the eight readings give all four; the eighth gives three. The mean contrast at the left and right fusiform peaks is above zero in all 25 participants. The result depends on the clock: with the event times as given, no reading finds all four regions.'''),
'table1-words-over-pictures':('Not reproduced','''Under the deciding readings the cluster at the printed peaks has 74 voxels and FWE p = 0.33 (paper: 265 voxels, p = 0.002). The outcome rests on the event duration. With events of 3.5 s a cluster of 429 voxels (p = 0.0004) covers both printed peaks, and both regions are found under O4 (b), one under O4 (a). The effect itself is there at the supramarginal peak under both durations (T = 4.11 and 5.94, tested without a search).'''),
'table1-encoding-pictures-loc':('Partially reproduced','''Under the deciding readings the left cluster has 116 voxels and FWE p = 0.11, so it does not pass. A right cluster is present (92 voxels, p = 0.21), which counts under reading (a) of "bilateral", as in Table 1, and not under (b). With events of 3.5 s the left cluster has 245 voxels and p = 0.0092, the right 99 voxels and p = 0.21, close to the paper's 203 (0.006) and 101 (0.107), and the claim would be reproduced under (a).'''),
'table1-encoding-words-over-pictures':('Partially reproduced','''Two of the four clusters are found under the deciding readings: the precuneus (278 voxels, p = 0.0016) and the right temporal and parietal cluster (278 voxels, p = 0.0016). The anterior cingulate cluster (50 voxels, p = 0.55) and the left middle temporal one do not pass. With events of 3.5 s all four are found under both templates and both rules of O4. The left angular cluster, which does not decide, has p = 0.18 here and 0.099 in the paper.'''),
'table1-false-memory-over-pp':('Not reproduced','''Under the deciding readings the cluster at the supramarginal peak has 53 voxels and FWE p = 0.59 (paper: 184 voxels, p = 0.010). With events of 3.5 s and the SRI24 template a cluster of 239 voxels (p = 0.013) covers both printed peaks, but not with the MNI template. At the two peaks the contrast is positive without a search under both durations (T of 3.09 or more). The test has 24 participants, as sub-13 has no false memory trial.'''),
'table1-encoding-words-none':('Reproduced','''No cluster passes under any reading, clock or choice of left-out run (16 of 16). The largest under the deciding readings has 16 voxels, peak T = 3.73 and FWE p = 0.98. The test has 24 participants, not 25, as sub-13 has no false memory trial.'''),
'table1-false-memory-none-over-ww':('Reproduced','''No cluster passes under any reading, clock or choice of left-out run (16 of 16). The largest under the deciding readings has 29 voxels, peak T = 4.53 and FWE p = 0.89. The test has 24 participants.'''),
'table2-imagery-correct-none':('Not reproduced','''One cluster passes for PP > PW under the deciding readings: 283 voxels, FWE p = 0.0059, with its peak at (15, -10, -16) in the right parahippocampal gyrus. WW > WP and WW > PP give none. The outcome rests on two readings. With the non-verbal auditory score, or with events of 3.5 s, no cluster passes in any contrast (16 of 24 readings). With 7 and 8 participants and six parameters besides the group means and the contrast tested, such a result is fragile.'''),
'table2-imagery-wp-ww':('Not reproduced','''None of the three regions is found under the deciding readings; the cluster at the left amygdala has 9 voxels and FWE p = 0.95. No reading gives more than one of three. The nearest is events of 3.5 s with the non-verbal score: a cluster of 175 voxels (p = 0.00077) beside the left amygdala, and one of 45 voxels at the right amygdala that does not pass (p = 0.21). The regional means at the three printed peaks go in the paper's direction under every setting shown.'''),
'table2-imagery-wp-pp':('Not reproduced','''None of the four regions is found under the deciding readings. The best readings, with the non-verbal score, give two of four, and with the sum or the verbal score none is found. With the other candidate left out (sub-20), no reading finds any region. The regional means at the four printed peaks go in the paper's direction under events of 3.5 s (T of 2.51 or more), and less clearly under the deciding readings (T from 1.09 to 3.31).'''),
'encoding-hallucination-none':('Reproduced','''No cluster passes in either contrast under any reading, clock or choice of left-out run (32 of 32). The largest under the deciding readings has 16 voxels and FWE p above 0.99. The subgroups have 8 and 8 participants, as in the paper. A test this small can miss real effects.'''),
'encoding-delusion-none':('Reproduced','''No cluster passes in either contrast under the deciding readings; the largest has 112 voxels and FWE p = 0.21 (WP > PP). One of 24 readings, equal variances with the impulse model, the SRI24 template and the sum, gives a cluster of 191 voxels with p = 0.039. The subgroups have 11 and 9 participants, as in the paper.'''),
'table3-recall-pp-pw':('Partially reproduced','''One of five clusters is found under the deciding readings, the right caudate (56 voxels, FWE p = 0.047, paper 94 voxels, p = 0.007). The left caudate (43 voxels, p = 0.087) and the calcarine and lingual cluster (31 voxels, p = 0.16) are present and do not pass. This is fragile: with sub-24 left out in place of sub-21 none is found under the same readings, and with the event times as given none is found under any. At all six printed peaks the contrast is positive without a search (one-sided p of 0.026 or less).'''),
'table3-recall-pp-ww':('Partially reproduced','''The left caudate (163 voxels, FWE p = 0.0005) and right caudate (88 voxels, p = 0.0082) are found, and the calcarine and lingual cluster is not: no voxel within 8 mm of its peak passes T = 4.0. All eight readings give a partial result, with either choice of left-out run. With the event times as given nothing is found.'''),
'table3-recall-ww-none':('Reproduced','''No cluster passes in either contrast under any reading, clock or choice of left-out run (16 of 16). The largest under the deciding readings has 21 voxels and FWE p = 0.95 (WW > PP). The reverse of that contrast is table3-recall-pp-ww. WW > WP has 23 participants, as sub-13 has no false memory trial.'''),
'table3-recall-false-none':('Reproduced','''No cluster passes in either contrast under any reading, clock or choice of left-out run (16 of 16). The largest under the deciding readings has 102 voxels, peak T = 4.85 and FWE p = 0.31 (WP > WW). The tests have 23 participants, not 24, as sub-13 has no false memory trial.'''),
'table4-imagery-pp-ww':('Not reproduced','''Neither gyrus is found under any of the 48 readings. Under the deciding readings no voxel within 8 mm of the printed peak passes T = 3.8. The mean contrast at that peak goes in the paper's direction (T = 1.77, one-sided p = 0.054; 3.51 with events of 3.5 s and the non-verbal score).'''),
'table4-imagery-wp-ww':('Not reproduced','''None of the five regions is found under the deciding readings. The outcome rests on the event duration and the auditory score together. With events of 3.5 s and the non-verbal score, all five are found under O4 (b) with both templates and both variance readings, and three to five under O4 (a); the largest clusters have 300 voxels (p = 6.2e-05), 183 (p = 0.0016) and 91 (p = 0.037), where the paper has 197, 199 and 141. With the sum or the verbal score no reading finds any. The response time regressions below point to the non-verbal score as the one the paper used.'''),
'table4-imagery-wp-pp':('Not reproduced','''Neither region is found under any of the 48 readings, with either clock or choice of left-out run. The mean contrast at the two printed peaks is positive and small under the deciding readings (T = 1.02 and 1.03), and larger with events of 3.5 s and the non-verbal score (T = 3.00 and 2.31).'''),
'table4-imagery-correct-none':('Reproduced','''No cluster passes in any of the three contrasts under any reading, clock or choice of left-out run (96 of 96). The largest under the deciding readings has 36 voxels and FWE p = 0.97. In the reverse direction, which the paper does not mention, WW > WP has clusters that pass (199 voxels, p = 0.03).'''),
'recall-hallucination-none':('Reproduced','''No cluster passes in either contrast under any reading, clock or choice of left-out run (32 of 32). The largest under the deciding readings has 28 voxels, with FWE p above 0.99. The subgroups have 7 and 7 participants, as in the paper. A test this small can miss real effects.'''),
'recall-delusion-none':('Reproduced','''No cluster passes in either contrast under any of the 24 readings. The largest under the deciding readings has 108 voxels and FWE p = 0.26 (WP > PP). Over the other clock and left-out run too, 95 of 96 give none. The subgroups have 10 and 9 participants, as in the paper.'''),
'scores-not-associated-with-imagery':('Reproduced','''The subgroup coefficient has p of 0.38 or more for all four scores with the sum of the auditory items, and 0.22 or more with either score alone, so there is no trend at 0.10. The coefficients are 2 to 5 trials in size, in 16 participants.'''),
'table5-imagery-slower-false-memories':('Reproduced','''With the non-verbal auditory score the regression gives the paper's numbers: marginal means of 2224 and 1596 ms, beta 0.83, R2 0.64 and F = 3.5, with p = 0.010 for the subgroup. With the sum or the verbal score the subgroup effect is significant (p = 0.020 and 0.015) and three of the four values are within tolerance; beta is 0.67 and 0.69. The unadjusted means are 1983 and 1783 ms.'''),
'table5-other-response-times':('Reproduced','''The subgroup coefficient has p of 0.35 or more for PP, PW and WW with the sum, and 0.118 or more with the other scores. With the non-verbal score all 24 coefficients and R2 values of Table 5 are matched to within 0.01; with the sum the largest difference is 0.30 and with the verbal score 0.81. So the paper's "auditory hallucination proneness" is the non-verbal score, at least in Table 5.'''),
}
for k,(o,t) in R.items():
    assert o.lower()==OUT[k],k
    T['r:'+k]=f"**Result: {o.lower()}.** {t}"
T['blocked']='''## Blocked

imagery-lower-than-norm: the scores of the 210 participants of the validation study are cited as a personal communication and are in no file of the dataset, so the comparison cannot be made (data missing). The study's own mean is 1.77, printed in the data check, as the paper gives it.'''
T['summary']='''## Summary

'''+SENT+'''

| Claim | Outcome | Rests on an assumed reading |
|---|---|---|
'''+'\n'.join(f"| {k} | {v} | {'yes' if k in ASSUMED else 'no'} |" for k,v in OUT.items())+'''

The scores and response times agree with the paper almost to the digit. So do the subgroup sizes. In the images, the response to pictures is found, and so are parts of the encoding and recall results. Of the seven claims about high against low visual imagery in the images, one is reproduced, a finding of no difference.

Two open details decide much of this. With events of 3.5 s in place of impulses, most of the encoding findings of Table 1 are found in full. With events of 3.5 s and the non-verbal auditory score, the parietal and frontal finding of Table 4 (WP > WW) is found in full under O4 (b). The paper states neither detail, and the claims file lets the impulse model and the sum decide. Table 5 can be matched to within 0.01 only with the non-verbal score, so a question asks a reader whether that reading should decide.

How the analysis differs from the paper's:

- A Python port of SPM8's steps is used, not SPM8. Affine registration starts from fixed positions, where SPM adds random jitter.
- The Methods name a "standard EPI template" and SRI24 space. SPM's EPI template is warped to SRI24 here, by matching grey matter maps, as no EPI template in SRI24 space was found that could be read openly.
- Event times are used 4 s earlier than the files give them.
- The left-out runs are inferred, not known.
- Contrasts with false memories have one participant fewer than the paper's, as sub-13 has none.
- The rule for when a region counts as found is the claims file's.

What was found about the dataset:

- Event times and images do not share a clock. The events fit the images best when moved 3 to 4 s earlier.
- Runs have 267 or 265 volumes, and the recall run of sub-02 has 242 and ends before the task does. The paper has 270 collected and 7 discarded. What was removed is not described.
- Nothing marks the three runs the paper left out for machine errors.
- sub-13 has a false memory response time and no false memory.
- Trials start every 5.84 s on average; the paper says 6.68 s.
- The sidecar gives an echo time of 0.4 s (paper: 40 ms), and a multiband factor of 4 that its slice times contradict.
- The event files have no trial response times, no encoding answers and no description of their labels.
- The recall run of sub-11 has steps of about 4% in the whole-head signal.'''
PYEOF
python3 -c "
import texts,re
for k,v in texts.T.items():
    assert '\u2014' not in v and 'rather' not in v.lower(),k
print(len(texts.T))"
(time v/bin/python dry.py $PWD $E cached > dry.txt 2>&1); tail -1 dry.txt; grep -nE "runs left out:|own best shift outside" dry.txt | cut -c1-330; date -u
```

```
68

real	2m14.199s
user	6m48.621s
sys	0m10.516s
-- result r:table5-other-response-times
69:  own best shift outside -5 to -3 s: {'14': 12, '21': -14}
73:  own best shift outside -5 to -3 s: {'04': 12, '05': -2, '06': -16, '07': -6, '08': -11, '09': 0, '10': 14, '14': 15, '15': 2, '16': 0, '17': 9, '18': -1, '19': -7, '20': -2, '21': -16, '22': 16, '25': -1, '26': -16}
271:  event times 4 s earlier, runs left out: other candidate: reproduced 8; found under the (a) readings 4/4
272:  event times as given, runs left out: assumed: not reproduced 5, partially reproduced 3; found under the (a) readings 1/4
273:  event times as given, runs left out: other candidate: not reproduced 5, partially reproduced 3; found under the (a) readings 2/4
330:  event times 4 s earlier, runs left out: other candidate: not reproduced 4, partially reproduced 2, reproduced 2; found under the (a) readings 0/2
331:  event times as given, runs left out: assumed: not reproduced 4, partially reproduced 2, reproduced 2; found under the (a) readings 1/2
332:  event times as given, runs left out: other candidate: not reproduced 4, partially reproduced 2, reproduced 2; found under the (a) readings 1/2
387:  event times 4 s earlier, runs left out: other candidate: partially reproduced 3, reproduced 1; found under the (a) readings 1/2
388:  event times as given, runs left out: assumed: not reproduced 4; found under the (a) readings 0/2
389:  event times as given, runs left out: other candidate: not reproduced 4; found under the (a) readings 0/2
445:  event times 4 s earlier, runs left out: other candidate: partially reproduced 4, reproduced 4; found under the (a) readings 2/4
446:  event times as given, runs left out: assumed: not reproduced 8; found under the (a) readings 0/4
447:  event times as given, runs left out: other candidate: not reproduced 5, partially reproduced 3; found under the (a) readings 1/4
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; E=$OLDPWD/entries/stephan-otto-2017
python3 - <<'P'
p='texts.py'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r("six parameters besides the group means and the contrast tested, such a result is fragile","a model that leaves 9 degrees of freedom, such a result is fragile")
r("most of the encoding findings of Table 1 are found in full.","more of the encoding findings of Table 1 are found, WW > PP and the lateral occipital complex under every reading.")
open(p,'w').write(s)
P
cat > build.py <<'P'
import sys,json,textwrap,hashlib,re
from cells import C; from texts import T,OUT,SENT,claims,ASSUMED
E=sys.argv[1]; cells=[]
def wrap(t):
    out=[]
    for l in t.split('\n'):
        ind='> ' if l.startswith('> ') else ('  ' if l.startswith('- ') else '')
        out+= [l] if l.startswith(('|','#')) or not l else textwrap.wrap(l,100,subsequent_indent=ind,break_long_words=False,break_on_hyphens=False)
    return '\n'.join(out)
for i,(k,tag,s) in enumerate(C):
    if k=='text': k,s='markdown',wrap(T[s])
    c={'cell_type':k,'id':hashlib.sha1(f'{i}{s}'.encode()).hexdigest()[:8],'metadata':{'tags':[tag]} if tag else {},'source':s.splitlines(True)}
    if k=='code': c.update(execution_count=None,outputs=[])
    cells.append(c)
json.dump({'cells':cells,'metadata':{'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}},'nbformat':4,'nbformat_minor':5},open(E+'/reproduce_stephan_otto_2017.ipynb','w'),indent=1,ensure_ascii=False)
short={}
readme='''# Stephan-Otto et al. (2017) from OpenNeuro ds000203

'''+wrap('''Tests the findings of [Stephan-Otto et al. (2017)](https://doi.org/10.1371/journal.pone.0169551) on [OpenNeuro ds000203](https://openneuro.org/datasets/ds000203/versions/00001), snapshot 00001. The dataset holds questionnaire scores, recall scores and fMRI of 26 healthy participants who saw words with or without pictures (encoding) and then said which had a picture (recall).''')+'''

| Claim | Outcome |
|---|---|
'''+'\n'.join(f'| {k} | {v[0].upper()+v[1:]} |' for k,v in OUT.items())+'''

'''+wrap(SENT)+'''

'''+wrap('''The paper used SPM8. This entry uses a Python port of the SPM8 steps its Methods name. The paper leaves open the event duration, the exact template, and which auditory score is a covariate, among other details. The notebook shows every reading, and several outcomes rest on the ones the claims file lets decide. With events of 3.5 s and the non-verbal auditory score, the main recall finding (table4-imagery-wp-ww) would be reproduced in full under one of the two rules for matching regions.

The event times are used 4 s earlier than the files give them, since the images respond at that shift. The files do not say which runs the paper left out, so they are inferred. Both choices are also run the other way.

Checks made: scores, counts and subgroup sizes against the paper; event labels against `participants.tsv`; duplicate images and event files; matrix, voxel size and TR; the clock of the events against the images; atlas labels and template warp against the printed coordinates.

The attempt record, with the reasons and the differences from the paper's method, is [`attempts/stephan-otto-2017-01.yaml`](../../attempts/stephan-otto-2017-01.yaml).''')+'''

'''+wrap('''- `reproduce_stephan_otto_2017.ipynb`: the analysis. It takes about 16 minutes on 4 CPUs, most of it realigning and normalising the 52 runs.
- `falsememory.py`: loading the dataset and the templates, the event clock check, and the first-level analysis.
- `grouptests.py`: the paper's group tests and the rules that decide whether a region is found.
- `spmlike.py`: a NumPy port of parts of SPM8 (realignment, old normalisation, first-level model, random-field p-values). Other notebooks can import it.''')+'\n'
open(E+'/README.md','w').write(readme)
P
python3 build.py $E && cd $OLDPWD && cat > questions/stephan-otto-2017.yaml <<'Y'
questions:
- claim: table4-imagery-wp-ww
  asked: 2026-12-30
  question: Should reading (c) of O5, the non-verbal score alone, decide for "auditory hallucination
    proneness" in place of (a), the sum of the verbal and non-verbal scores? The question also
    concerns table2-imagery-correct-none, table2-imagery-wp-ww, table2-imagery-wp-pp and the other
    subgroup claims that use the score as a covariate.
  passage: 'Methods, Scales, paragraph 2: "Auditory non-verbal and verbal hallucination proneness scores
    were computed as well by adding up the sub-scores obtained on the corresponding items." No
    sentence names their sum. Results, Role of visual imagery in encoding-related brain
    activation: "It correlated significantly with the auditory hallucination proneness score (r =
    .45, p <.025) ... and therefore these two variables were controlled for in the following
    contrasts." Table 5, row "Auditory hallucination proneness": -.55, -.48, -.35 and -.41 for PP,
    PW, WP and WW.'
  why: The claims file lets the sum decide, as an assumption. On the data, the regressions of Table 5 give
    all 24 printed coefficients and R squared values to within 0.01 with the non-verbal score, and
    differ by up to 0.30 with the sum and 0.81 with the verbal score. The printed p < .025 of the
    correlation also fits the non-verbal score (r = .451, p = .021) and not the sum (r = .426, p =
    .030). With the non-verbal score deciding and the other (a) readings kept,
    table2-imagery-correct-none would be reproduced, and table2-imagery-wp-pp (1 of 4) and
    table4-imagery-wp-ww (1 of 5) partially reproduced, where all three are now not reproduced.
Y
grep -n "schema\|^questions\|^paper" questions/adams-2017.yaml | head -5
python tools/entry.py --help | tail -15; timeout 300 python tools/entry.py check entries/stephan-otto-2017 2>&1 | tail -15; cat entries/stephan-otto-2017/README.md | tail -40
```

```
5:paper: doi:10.1371/journal.pone.0188226
6:questions:
                        entries/000582-sargolini-2006; `check` takes several

options:
  -h, --help            show this help message and exit
  --output-dir OUTPUT_DIR
                        where executed notebooks go
  --timeout TIMEOUT     seconds allowed per cell
  --max-minutes MAX_MINUTES
                        a notebook that takes longer than this fails
  --fresh               run: execute even when the executed copies were made
                        from the entry as it is now
  --python PYTHON       lock: the Python version to lock for (default: the
                        entry's); upgrade-python: the version to move to
  --before BEFORE       upgrade-python: the executed notebooks to compare with
                        (default: executed/<entry>)
0 error(s)
| table3-recall-pp-ww | Partially reproduced |
| table3-recall-ww-none | Reproduced |
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
head -6 questions/adams-2017.yaml; grep -n "add_argument(\"--timeout\|add_argument(\"--max\|default=" tools/entry.py | head; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['outcomes'])[:2800]); print(json.dumps(s['properties']['findings'])[:2500]); print(json.dumps(s['properties']['provenance'])[:1800]); print(s['required'],list(s['properties']))
E
```

```
# Questions from attempt adams-2017-01 (author revision after verifier round 1, 2026-12-03) about
# the claims file claims/adams-2017.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: physionet:tappy
paper: doi:10.1371/journal.pone.0188226
questions:
261:                                                  default="")
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
{"description": "One per claim attempted.", "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": false, "required": ["claim", "outcome"], "properties": {"claim": {"description": "Claim id from the target's claims file.", "type": "string"}, "outcome": {"enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"], "description": "Describes the result, not the method: whether the effect the claim states was found. Differences in method from the paper go in `deviations`."}, "blocked_by": {"description": "Required when outcome is blocked.", "enum": ["data_missing", "metadata_insufficient", "methods_underspecified", "data_unreadable", "dataset_missing", "too_large", "not_runnable", "other"]}, "notes": {"description": "What differs, or what was missing, stated factually.", "type": "string"}, "notebook": {"description": "Path of the notebook within the entry.", "type": "string"}, "output": {"description": "Which output shows the result, e.g. a cell tag.", "type": "string"}, "measured": {"description": "The values obtained, for claims with expected values: one number, or one per expected value, in the same order.", "oneOf": [{"type": "number"}, {"type": "array", "minItems": 1, "items": {"type": "number"}}]}, "deviations": {"description": "How the test differed from the paper's method or data, e.g. one session of four, or a substituted model.",
[... 3 more lines not kept]
```

**Agent**

Now the full clean run and the attempt record, in parallel.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/stephan-otto-2017 > $TMPDIR/dev/all.txt 2>&1; echo exit $?; tail -15 $TMPDIR/dev/all.txt; ls -la executed/stephan-otto-2017; date -u
```

**Agent calls Bash**

```bash
sed -i '1i # Question from attempt stephan-otto-2017-01 (author, 2026-12-30) about claims/stephan-otto-2017.yaml,\n# asked under docs/protocol.md, "Author", step 1.6. The attempt applied the criteria as written.\npaper: doi:10.1371/journal.pone.0169551' questions/stephan-otto-2017.yaml
cat > $TMPDIR/dev/record.py <<'P'
import sys,yaml,re
from texts import R,OUT,ASSUMED,claims
NB='reproduce_stephan_otto_2017.ipynb'
PORT='SPM8 is replaced by a Python port of its steps (spmlike.py, after the SPM source at the commits listed in inputs): realignment, old normalisation, smoothing, first-level model, group t-tests and random-field cluster p-values. Affine registration starts from fixed positions in place of SPM\'s random jitter.'
SPACE='The Methods say the series were "transformed into SRI24 space [23], with a standard EPI template as deformation target". No EPI template in SRI24 space could be read openly, so SPM8\'s EPI template was warped to SRI24 by matching grey matter maps. The MNI reading of O2 uses SPM8\'s template as it is.'
CLOCK='Event times are used 4 s earlier than the files give them, and five more volumes are dropped, since the images fit the events best at that shift (finding-event-clock). This settles O6 from the files. The times as given are shown as a variant.'
EXE='Assumption, the runs left out. The Methods say only that "data from the encoding task for one participant (from the low imagery subgroup) were disregarded, as were data from the recall task for two other participants". The paper\'s subgroup sizes leave sub-20 or sub-23 at encoding; sub-23 is assumed, as its map is unlike the others\'. '
EXR='Assumption, the runs left out. The Methods name "the recall task for two other participants" without saying who. The paper\'s subgroup sizes leave few pairs; sub-02 (run cut short) and sub-21 are assumed, with sub-02 and sub-24 as the variant.'
O15={'group':'Assumption, as the claims file sets it: where the readings differ, the (a) readings of O1 to O5 decide. The Methods call the model "event-related" and give no event duration, so impulses (SPM\'s usual form) decide over 3.5 s.',
}
SUB='Assumption, as the claims file sets it: the sum of the verbal and non-verbal scores is "auditory hallucination proneness". Table 5 and the correlation of .45 fit the non-verbal score; see questions/stephan-otto-2017.yaml.'
N24='Contrasts with false memories (WP) have one participant fewer than the paper\'s, as sub-13 has no false memory trial.'
LOCN='The lateral occipital complex is judged by O4 (b) alone, as the claims file says.'
M={'recall-scores':[25.38,9.54],'rt-false-memories-longer':[1860,1576],'imagery-subgroups':[7,9,2.86,0.67,9.62],'imagery-correlates-with-proneness':[0.426,0.454],'table5-imagery-slower-false-memories':None}
exp={c['id']:c for c in claims}
print([(e['quantity'],e['value']) for e in exp['table5-imagery-slower-false-memories']['expected']],file=sys.stderr)
M['table5-imagery-slower-false-memories']=[2224,1596,0.83,0.64]
WPC={'table1-encoding-words-none','table1-false-memory-none-over-ww','table1-false-memory-over-pp','table3-recall-ww-none','table3-recall-false-none'}
CLOSE={'table4-imagery-wp-ww','table2-imagery-wp-ww','table2-imagery-wp-pp','table2-imagery-correct-none'}
OPEN_D='Question for the authors: were events modelled as impulses or with a duration of 3.5 s? The Methods give none.'
OPEN_A='Question for the authors: which score is "auditory hallucination proneness" (Methods name two, non-verbal and verbal)?'
def clean(t): return ' '.join(t.split())
outs=[]
for c in claims:
    k=c['id']; o=OUT[k]
    d={'claim':k,'outcome':'blocked' if o.startswith('blocked') else o.replace(' ','_')}
    if d['outcome']=='blocked':
        d.update(blocked_by='data_missing',notes='The comparison needs the scores of the 210 participants of the validation study, which the paper cites as a personal communication (Sara Siddi) and which are not in the dataset. The study\'s own mean, 1.77 over 26 participants, matches the paper and does not settle the claim.')
        outs.append(d); continue
    d.update(notebook=NB,output='claim:'+k)
    if k in M: d['measured']=M[k]
    n=clean(R[k][1]); fmri=bool(re.match('table[1-4]|encoding-|recall-(hall|del)',k))
    dev=[]
    if fmri:
        rec=k.startswith(('table3','table4','recall-'))
        dev=[PORT,SPACE,CLOCK,EXR if rec else EXE+'The other is the variant.']
        if k in WPC: dev.append(N24)
        if k=='table1-encoding-pictures-loc': dev.append(LOCN)
        if k in ASSUMED:
            dev.append(O15['group']); n+=' '+OPEN_D
        if k.startswith(('table2','table4')) or 'delusion' in k: dev.append(SUB)
        if k in CLOSE: n+=' '+OPEN_A
        if k in ('table3-recall-pp-pw','table2-imagery-wp-pp'): n+=' Question for the authors: which runs were left out for machine errors?'
        n+=' Event times are 4 s earlier than in the files.' if False else ''
    elif k=='rt-false-memories-longer': dev=['Only the mean reading of O7 was run (participants.tsv gives one average per answer type); no trial response times are in the files.','The value of sub-13 for false memories, who had none, is kept as the paper\'s t(25) implies; the test without it is a variant.']
    elif k=='imagery-subgroups': dev=['The two imagery items are not in the files; the subgroup flag VisScore_high of participants.tsv is used.']
    elif k.startswith('table5'): dev=['Only the averages of participants.tsv are available for response times, so the median reading of O7 was not run.']
    if k=='table5-imagery-slower-false-memories': n+=' Measured values are those of the non-verbal score, the only reading of O5 with all four values within tolerance.'
    if k=='imagery-correlates-with-proneness': n+=' Measured values are those of the first matching reading (all 26, sum).'
    d['notes']=n
    if dev: d['deviations']=dev
    if k in ASSUMED: d['assumed']=True
    outs.append(d)
def F(kind,about,statement,sev=None,cell=None):
    f={'kind':kind,'about':about,'statement':clean(statement)}
    if sev: f['severity']=sev
    if cell: f.update(notebook=NB,output=cell)
    return f
find=[
F('metadata_error','data','The event times and the images do not share a clock. The contrast of pictures against words in the back of the brain is strongest with the event times 4 s earlier than events.tsv gives them (mean T 6.52, against 3.32 as given), and the best shift is -5 to -3 s in 24 of 26 participants (not in sub-14 and sub-21). At recall, a weaker contrast peaks at -3 s for the group and does not settle single participants. This fits two volumes missing before the first stored one, which nothing in the files says.','critical','finding-event-clock'),
F('data_missing','data','The recall run of sub-02 has 242 volumes (484 s) and its events run to 522 s, so 7 of 90 trials start after the last volume. The other runs have 267 or 265 volumes. The paper has 270 collected and the first seven discarded; the files do not say which volumes were removed.','major','finding-stored-volumes'),
F('selection_undocumented','data','The paper left out one encoding run and two recall runs for machine errors. The dataset has all 52 runs and does not mark the three. The paper\'s subgroup sizes narrow them to sub-20 or sub-23 at encoding and, with sub-02, to sub-21 or sub-24 at recall.','major','finding-excluded-runs'),
F('data_missing','data','The event files hold onset, duration and event_type only. Trial response times at recall, the answers at encoding (vegetable or other) and the stimulus names are missing, and no file describes the labels. Only the average response time per answer type is given, in participants.tsv.','major','finding-trial-responses'),
F('metadata_error','data','sub-13 has no false memory (FalseAlarms 0) but a false memory response time in participants.tsv (TRfalseAlarm 1328), equal to TRcorrectRej. sub-08 and sub-21 also have the same average for two answer types.','minor','finding-no-false-alarms'),
F('other','data','Trials start 5.84 s apart on average (5.40 to 8.01 s) in every run. The paper gives a mean of 6.68 s and a range of 5.5 to 9 s.','minor','finding-trial-interval'),
F('metadata_error','data','The bold sidecar gives EchoTime 0.40 s, where the paper has 40 ms. It gives a multiband factor of 4 (under a misspelled key, MultibandAccellerationFactor) and 26 different slice times for 26 slices, which contradict each other.','minor','finding-bold-sidecar'),
F('other','data','The recall run of sub-11 has steps of about 4% in the whole-head signal (near volumes 3, 29, 137 and 159 of 265). Nothing in the files mentions them.','minor','finding-signal-step'),
F('methods_unavailable','paper','The Methods call the first-level model event-related and give no event duration. Impulses and events of 3.5 s give different outcomes for most encoding findings of Table 1 and for table4-imagery-wp-ww. Which was used?'),
F('methods_unavailable','paper','The Methods name two auditory scores, non-verbal and verbal, and the analyses use one "auditory hallucination proneness score" without saying which. Table 5 is matched to within 0.01 with the non-verbal score only. Was it also the covariate in the fMRI tests of Tables 2 and 4?'),
F('methods_unavailable','paper','The paper does not say which participant\'s encoding run and which two recall runs were left out for machine errors. Were they sub-23, and sub-02 and sub-21?'),
F('methods_unavailable','paper','The images were "transformed into SRI24 space, with a standard EPI template as deformation target". Which template was it, and how was SRI24 space reached? The voxel size of the normalised images is also not given.'),
F('methods_unavailable','paper','Do the 270 volumes include the seven discarded ones, and do the event times count from the first volume collected, or from a later one? The dataset has 265 or 267 volumes per run.'),
F('paper_inconsistency','paper','90 trials at a mean interval of 6.68 s take about 600 s, and 270 volumes at 2 s take 540 s.'),
F('paper_inconsistency','paper','One participant (sub-13) has no false memory trial, so contrasts with false memories can have at most 24 participants at encoding and 23 at recall. Tables 1 and 3 give 25 and 24. The t(25) for response times also needs a false memory response time from all 26.'),
F('paper_inconsistency','paper','In Table 1, the left medial superior frontal peak is at SRI24 (-6, 23, 32) and MNI (6, 33, 27). One affine transform fits the printed pairs to a median of 0.7 mm and misses this one by 10.5 mm, which suggests a wrong sign or number.'),
]
fm=open('entries/stephan-otto-2017/spmlike.py').read()
s8=re.search('SPM8_COMMIT = "(\w+)"',fm)[1]; s12=re.search('SPM12_COMMIT = "(\w+)"',fm)[1]
rec={'schema_version':3,'id':'stephan-otto-2017-01','datasets':[{'archive':'openneuro','id':'ds000203','version':'00001','doi':'10.18112/openneuro.ds000203.v00001','relation':'primary'}],
'paper':'doi:10.1371/journal.pone.0169551','date':'2026-12-30','entry':'stephan-otto-2017',
'provenance':{'kind':'agent','accountable':{'name':'CatalystNeuro'},'agent':{'harness':'Claude Code','model':'claude-opus-5-6','protocol':'pilot-20'},'runner':{'platform':'GitHub Actions','url':'https://github.com/encorescience/encore-registry/actions/runs/52821951747'}},
'inputs':[{'what':'SPM8 EPI template (templates/EPI.nii) and grey matter prior (apriori/grey.nii), and the SPM8 source that the port follows.','source':f'https://github.com/spm/spm8 at commit {s8}'},
{'what':'SPM source of the old normalisation (toolbox/OldNorm), which the port follows.','source':f'https://github.com/spm/spm12 at commit {s12}'},
{'what':'SRI24 atlas images and SRI24/TZO labels (a public mirror; the atlas home on NITRC could not be read by a script).','source':'https://github.com/muschellij2/sri24 at commit 1910b84536976ba5c72498ac19a6ebca40d8d943'},
{'what':'AAL labels in MNI space (aal_for_SPM12), for the MNI reading of O2.','source':'AALSRC'}],
'outcomes':outs,'findings':find}
rec['inputs'][3]['source']='https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz (no version given; sha256 '+sys.argv[1]+')'
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda s,d:True
txt=yaml.dump(rec,Dumper=D,sort_keys=False,width=98,allow_unicode=True)
assert '\u2014' not in txt and 'rather' not in txt.lower()
open('attempts/stephan-otto-2017-01.yaml','w').write(txt)
P
cd $TMPDIR/dev; H=$(curl -sfL https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz | sha256sum | cut -d' ' -f1); echo $H; v/bin/python record.py $H && sed -n 1,60p $OLDPWD/attempts/stephan-otto-2017-01.yaml; cd $OLDPWD; grep -n "attempts\|validate" tools/entry.py | head; ls tests .github/workflows 2>/dev/null | head -40
```

```
Wed Dec 30 20:45:57 UTC 2026
exit 0
Installed kernelspec registry-stephan-otto-2017 in executed/stephan-otto-2017/.venv/share/jupyter/kernels/registry-stephan-otto-2017
0 error(s)
pass  reproduce_stephan_otto_2017.ipynb  (3456 s)
total 468
drwxr-xr-x 3 runner runner   4096 Dec 30 21:43 .
drwxr-xr-x 3 runner runner   4096 Dec 30 20:46 ..
-rw-r--r-- 1 runner runner    329 Dec 30 21:43 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 30 20:46 .venv
-rw-r--r-- 1 runner runner 455841 Dec 30 21:43 reproduce_stephan_otto_2017.ipynb
-rw-r--r-- 1 runner runner    183 Dec 30 21:43 result.json
Wed Dec 30 21:43:46 UTC 2026
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > cmp.py <<'E'
import json,re,sys
n=json.load(open(sys.argv[1])); out=[]
for c in n['cells']:
    for o in c.get('outputs',[]):
        out.append(''.join(o.get('text',[])))
        if o['output_type'] not in('stream','display_data'): print('OTHER',o['output_type'])
        if o.get('name')=='stderr': print('STDERR',''.join(o['text'])[:300])
ex='\n'.join(out).split('\n'); dry=[l for l in open('dry.txt').read().split('\n') if not l.startswith(('####','-- result'))]
ex=[l for l in ex if l.strip()]; dry=[l for l in dry if l.strip()]
import difflib
print(len(ex),len(dry)); print('\n'.join(l for l in difflib.unified_diff(dry,ex,lineterm='',n=0))[:5000])
import base64
i=0
for c in n['cells']:
    for o in c.get('outputs',[]):
        d=o.get('data',{}).get('image/png')
        if d: open(f'fig{i}.png','wb').write(base64.b64decode(d)); i+=1
print(i,'figures')
E
python3 cmp.py $OLDPWD/executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb; grep -n "threadpool\|OMP\|OPENBLAS" $OLDPWD/entries/stephan-otto-2017/*.py; cat $OLDPWD/executed/stephan-otto-2017/result.json; nproc; date -u
```

```
1071 1070
--- 
+++ 
@@ -1 +1 @@
-OpenNeuro ds000203, snapshot 00001: 301 files listed in 13 s
+OpenNeuro ds000203, snapshot 00001: 301 files listed in 12 s
@@ -97 +97 @@
-52 runs in 0.0 min
+52 runs in 52.1 min
@@ -99,7 +99,7 @@
- sub-01  01      267       1.6  27  18  41   4      0.989         53578    0.989       70486 0.51
- sub-02  01      267       0.9  22  23  28  17      0.988         54092    0.987       70705 0.50
- sub-03  01      265       1.7  18  27  40   5      0.989         53834    0.988       70402 0.47
- sub-04  01      267       0.3  21  23  38   5      0.988         54328    0.987       71152 0.51
- sub-05  01      267       0.8  39   6  25  19      0.987         53873    0.986       70925 0.47
- sub-06  01      267       3.2  30  15  40   5      0.987         53456    0.986       70190 0.47
- sub-07  01      267       1.6  20  25  36   9      0.989         54025    0.988       70810 0.49
+ sub-01  01      267       1.6  27  18  41   4      0.989         53604    0.989       70486 0.51
+ sub-02  01      267       0.9  22  23  28  17      0.988         54096    0.987       70705 0.50
+ sub-03  01      265       1.7  18  27  40   5      0.989         53825    0.988       70402 0.47
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; E=$OLDPWD/entries/stephan-otto-2017; cat > tm.py <<'P'
import sys,time,pickle
order=sys.argv[2]
if order=='np': import numpy, statsmodels.api
sys.path.insert(0,sys.argv[1]); import falsememory as fm
b=pickle.load(open('base.pkl','rb')); f,e,t=b if isinstance(b,tuple) else [b[k] for k in ('files','events','templates')]
a=time.time(); fm.process_all(f,e,t,[('sub-01','01'),('sub-02','01'),('sub-03','01'),('sub-04','01')]); print(order,round(time.time()-a),'s')
P
timeout 900 v/bin/python tm.py $E fm; timeout 1200 v/bin/python tm.py $E np
```

```
fm 49 s
np 239 s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; E=$OLDPWD/entries/stephan-otto-2017
python3 - <<'P'
p='cells.py'; s=open(p).read()
old='''import re
import time
from itertools import product

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

import falsememory as fm
'''
new='''import json
import time

import falsememory as fm  # before NumPy: it limits each process to one thread, as runs go in parallel

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

'''
assert old in s; s=s.replace(old,new).replace("\ncode('finding-bold-sidecar','''\nimport json\n","\ncode('finding-bold-sidecar','''\n"); open(p,'w').write(s)
P
sed -n 1,12p cells.py; sed -n 16,34p cells.py
python3 cmp.py $OLDPWD/executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb | grep -vE "^[-+] sub-" | wc -l
sed -i 's/\[:5000\]//' cmp.py; python3 cmp.py $OLDPWD/executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb | grep -E "^[-+]" | grep -vE "^[-+] sub-" | cut -c1-240 | head -260 > d.txt; wc -l d.txt; grep -E "deciding|Outcomes|found under|reproduced|of [0-9]+$|significant" d.txt | head -60
```

```
# (kind, tag, source); texts for results are filled from texts.py
C=[]
def md(s): C.append(('markdown',None,s.strip('\n')))
def code(tag,s): C.append(('code',tag,s.strip('\n')))
def text(k): C.append(('text',None,k))

text('header')
code(None,'''
import json
import time

import falsememory as fm  # before NumPy: it limits each process to one thread, as runs go in parallel
import pandas as pd
import statsmodels.api as sm
from scipy import stats

import grouptests as gt
import spmlike as spm

pd.set_option("display.width", 220)
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fig0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fig1.png"
}
```

Result: no output.

**Agent**

Both figures read as intended, and no deciding outcome moved. Rerunning with the import order fixed, and fixing the record script alongside.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; E=$OLDPWD/entries/stephan-otto-2017; cp $OLDPWD/executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb first_run.ipynb; python3 build.py $E; cd $OLDPWD; date -u; python tools/entry.py all entries/stephan-otto-2017 > $TMPDIR/dev/all.txt 2>&1; echo exit $?; tail -3 $TMPDIR/dev/all.txt; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -i 's/re.search(.SPM8/re.search(r'"'"'SPM8/; s/re.search(.SPM12/re.search(r'"'"'SPM12/' record.py; (python record.py 1a2817b2745ceae8e92f97a82b8a8390965d8b636dd890348de7c908da18975b || python3 record.py 1a2817b2745ceae8e92f97a82b8a8390965d8b636dd890348de7c908da18975b) 2>&1 | tail -3; sed -n 30,75p $OLDPWD/attempts/stephan-otto-2017-01.yaml; grep -n "statement\|quantity\|value:" $OLDPWD/claims/stephan-otto-2017.yaml | sed -n '/table5-imag/,$p' | head -3; sed -n 719,740p $OLDPWD/claims/stephan-otto-2017.yaml
```

```
Wed Dec 30 21:49:04 UTC 2026
exit 0
Installed kernelspec registry-stephan-otto-2017 in executed/stephan-otto-2017/.venv/share/jupyter/kernels/registry-stephan-otto-2017
0 error(s)
pass  reproduce_stephan_otto_2017.ipynb  (849 s)
Wed Dec 30 22:03:31 UTC 2026
```

```
[('estimated marginal mean response time, WP, high imagery', 2224), ('estimated marginal mean response time, WP, low imagery', 1596), ('standardized coefficient of imagery subgroup', 0.83), ('R squared of the model', 0.64)]
    be read by a script).
  source: https://github.com/muschellij2/sri24 at commit 1910b84536976ba5c72498ac19a6ebca40d8d943
- what: AAL labels in MNI space (aal_for_SPM12), for the MNI reading of O2.
  source: https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz (no version given; sha256
    1a2817b2745ceae8e92f97a82b8a8390965d8b636dd890348de7c908da18975b)
outcomes:
- claim: recall-scores
  outcome: reproduced
  notebook: reproduce_stephan_otto_2017.ipynb
  output: claim:recall-scores
  measured:
  - 25.38
  - 9.54
  notes: Participants remembered 25.38 of 45 pictures as pictures (sd 7.4) and 9.54 of 45 words as pictures
    (sd 6.7), as the paper says. In the 24 participants assumed to have usable recall images the means
    are 25.08 and 9.50.
- claim: rt-false-memories-longer
  outcome: reproduced
  notebook: reproduce_stephan_otto_2017.ipynb
[... 50 more lines not kept]
```

**Agent**

The run is down to 14 minutes. Now I'll check every number in each conclusion against that claim's executed output, and the two clean runs against each other.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > chk.py <<'E'
import json,re,sys
from texts import R
def load(p):
    n=json.load(open(p)); d={}
    for c in n['cells']:
        for t in c['metadata'].get('tags',[]): d[t]=d.get(t,'')+''.join(''.join(o.get('text',[])) for o in c.get('outputs',[]))
    return d
a=load('first_run.ipynb'); b=load(sys.argv[1])
for t in b:
    x,y=[re.sub(r'\d+ s\b|[\d.]+ min','',z[t]) for z in (a,b)]
    if x!=y and t not in('sanity','finding-bold-sidecar'):
        import difflib; print('DIFF',t,sum(l[0] in '+-' for l in difflib.unified_diff(x.split('\n'),y.split('\n'),n=0,lineterm='')))
for k,(o,t) in R.items():
    out=b['claim:'+k]; miss=[]
    for v in re.findall(r'(?<![\w(])\d+(?:\.\d+)?(?:e-\d+)?',t):
        if v not in out: miss.append(v)
    print(k,'MISSING',miss) if miss else None
E
python3 chk.py $OLDPWD/executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb; python3 - <<'E'
import json,os
n=json.load(open('executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'))
for c in n['cells']:
    t=(c['metadata'].get('tags') or [''])[0]
    if t in('claim:table1-words-over-pictures','claim:table1-false-memory-over-pp','claim:table1-encoding-pictures-loc','claim:table2-imagery-wp-ww','claim:table2-imagery-wp-pp','claim:table3-recall-pp-pw'):
        x=''.join(''.join(o.get('text',[])) for o in c['outputs'])
        print(t); print(x[x.find('The (a)'):x.find('Printed clusters')][:2600] if 'Printed clusters' in x else ''); i=x.find('Items found under'); print(x[i:][:700] if 'table1' in t and i>=0 else '')
        j=x.find('Outcomes over'); print(x[j:] if j>=0 else '')
E
```

```
DIFF claim:table1-pictures-over-words 32
DIFF claim:table1-words-over-pictures 38
DIFF claim:table1-encoding-pictures-loc 10
DIFF claim:table1-encoding-words-over-pictures 42
DIFF claim:table1-false-memory-over-pp 30
DIFF claim:table1-encoding-words-none 4
DIFF claim:table1-false-memory-none-over-ww 4
DIFF claim:table2-imagery-correct-none 16
DIFF claim:table2-imagery-wp-ww 12
DIFF claim:table2-imagery-wp-pp 18
DIFF claim:encoding-hallucination-none 10
DIFF claim:encoding-delusion-none 12
DIFF claim:table3-recall-pp-pw 16
DIFF claim:table3-recall-pp-ww 28
DIFF claim:table3-recall-ww-none 6
DIFF claim:table3-recall-false-none 4
DIFF claim:table4-imagery-pp-ww 24
DIFF claim:table4-imagery-wp-ww 50
DIFF claim:table4-imagery-wp-pp 8
DIFF claim:table4-imagery-correct-none 10
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; E=$OLDPWD/entries/stephan-otto-2017; cat > det.py <<'P'
import sys,pickle,hashlib
if sys.argv[2]=='np': import numpy, statsmodels.api
sys.path.insert(0,sys.argv[1]); import falsememory as fm, numpy as np
t=fm.load_templates(); pickle.dump(t,open(sys.argv[3],'wb'))
for s,d in t.items(): print(sys.argv[2:],s,{k:hashlib.md5(np.asarray(v).tobytes()).hexdigest()[:8] for k,v in d.items() if isinstance(v,np.ndarray)},list(d))
P
for a in "fm t1.pkl" "fm t2.pkl" "np t3.pkl"; do v/bin/python det.py $E $a & done; wait
(cd $OLDPWD/executed/stephan-otto-2017/.venv && ls bin | head -3); $OLDPWD/executed/stephan-otto-2017/.venv/bin/python det.py $E fm t4.pkl; v/bin/pip list 2>/dev/null | grep -iE "numpy|scipy|nibabel"; grep -E "^(numpy|scipy|nibabel)" $E/requirements.lock.txt
grep -n "def load_templates" -A75 $E/falsememory.py; v/bin/python - <<E
import pickle,numpy as np,sys; sys.path.insert(0,"$E")
b=pickle.load(open('base.pkl','rb')); b=b[2] if isinstance(b,tuple) else b['templates']
for f in ('t1.pkl','t2.pkl','t3.pkl','t4.pkl'):
    t=pickle.load(open(f,'rb'))
    for s in t:
        for k in t[s]:
            if isinstance(t[s][k],np.ndarray): 
                x,y=t[s][k],b[s][k]; print(f,s,k,x.shape==y.shape and float(np.abs(x-y).max()))
E
```

```
['fm', 't1.pkl'] SRI24 {'template': '00f305ec', 'affine': '20e19cfe', 'labels': 'c27d22f6'} ['template', 'affine', 'labels', 'names', 'sn']
['fm', 't1.pkl'] MNI {'template': 'c8d34c6a', 'affine': '34d2ff91', 'labels': 'a129adf2'} ['template', 'affine', 'names', 'labels']
['fm', 't2.pkl'] SRI24 {'template': '00f305ec', 'affine': '20e19cfe', 'labels': 'c27d22f6'} ['template', 'affine', 'labels', 'names', 'sn']
['fm', 't2.pkl'] MNI {'template': 'c8d34c6a', 'affine': '34d2ff91', 'labels': 'a129adf2'} ['template', 'affine', 'names', 'labels']
['np', 't3.pkl'] SRI24 {'template': 'fa47733c', 'affine': '20e19cfe', 'labels': 'c27d22f6'} ['template', 'affine', 'labels', 'names', 'sn']
['np', 't3.pkl'] MNI {'template': 'c8d34c6a', 'affine': '34d2ff91', 'labels': 'a129adf2'} ['template', 'affine', 'names', 'labels']
activate
activate.bat
activate.csh
['fm', 't4.pkl'] SRI24 {'template': '00f305ec', 'affine': '20e19cfe', 'labels': 'c27d22f6'} ['template', 'affine', 'labels', 'names', 'sn']
['fm', 't4.pkl'] MNI {'template': 'c8d34c6a', 'affine': '34d2ff91', 'labels': 'a129adf2'} ['template', 'affine', 'names', 'labels']
nibabel==5.5.0 \
numpy==2.6.0 \
scipy==1.18.1 \
135:def load_templates():
136-    """The two normalisation targets (O2) and their label maps on the 3 mm grid.
137-
138-    MNI: SPM8's EPI template and the AAL labels of Tzourio-Mazoyer et al. SRI24: the SRI24 atlas has
139-    no EPI image, so SPM8's EPI template is moved into SRI24 space by normalising SPM8's grey matter
140-    map to the SRI24 grey matter map (`sn` maps SRI24 positions to MNI). Labels are the TZO
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; python3 - $OLDPWD/executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb <<'E'
import sys; sys.argv=['x',sys.argv[1]]
src=open('chk.py').read().split("for t in b:")[0]; exec(src)
import difflib
for t in ('claim:table1-words-over-pictures','claim:table3-recall-pp-pw','sanity'):
    print(t); print('\n'.join(l[:170] for l in difflib.unified_diff(a[t].split('\n'),b[t].split('\n'),n=0,lineterm=''))[:3500])
E
stat -c '%y %n' base.pkl runs.pkl a.pkl first_run.ipynb $OLDPWD/entries/stephan-otto-2017/*.py; which v/bin/python; ls s1.py s2.py all.py && head -30 all.py
```

```
claim:table1-words-over-pictures
--- 
+++ 
@@ -7 +7 @@
-lowest cluster FWE p within 8 mm of each printed peak: {'Supramarginal R': '0.36', 'Inf. parietal R': '0.36'}
+lowest cluster FWE p within 8 mm of each printed peak: {'Supramarginal R': '0.38', 'Inf. parietal R': '0.38'}
@@ -10,7 +10,7 @@
- voxels p_FWE peak_T                                                                                  peaks
-     71  0.36    4.1 (57, -49, 32) SupraMarginal_R; (51, -46, 26) SupraMarginal_R; (63, -34, 32) Background
-     57   0.5    3.9                                    (6, -85, 35) Precuneus_R; (-3, -82, 38) Precuneus_L
-      7     1    4.0                                                             (-24, -97, -22) Background
-      6     1    3.6                                                         (-12, 2, 50) Supp_Motor_Area_L
-      4     1    3.3                                                            (9, -43, 20) Cingulum_Mid_R
-      3     1    3.1                                                              (-6, -61, 47) Precuneus_L
+ voxels p_FWE peak_T                                                                             peaks
+     69  0.38    4.0 (54, -49, 32) SupraMarginal_R; (63, -46, 29) Background; (63, -34, 32) Background
+     57   0.5    3.9                               (6, -85, 35) Precuneus_R; (-3, -82, 38) Precuneus_L
+      7     1    4.0                                                        (-24, -97, -22) Background
+      6     1    3.6                                                    (-12, 2, 50) Supp_Motor_Area_L
+      5     1    3.3                                                       (9, -43, 20) Cingulum_Mid_R
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; E=$OLDPWD/entries/stephan-otto-2017; python3 - $E <<'P'
import sys
p=sys.argv[1]+'/falsememory.py'; s=open(p).read()
old='''spm.warp_grid(sn, axes).reshape(3, -1)).reshape(target.shape)
'''
new=old+'''    # Rounded, so that differences of 1e-12 between machines or thread counts do not reach the fits.
    epi_sri = np.round(epi_sri, 6)
'''
assert s.count(old)==1; open(p,'w').write(s.replace(old,new))
p='cells.py'; s=open(p).read()
s=s.replace('"p_FWE": "{:.2g}".format','"p_FWE": "{:.3g}".format').replace('f"{v:.2g}" for k, v in decide.near_p','f"{v:.3g}" for k, v in decide.near_p')
open(p,'w').write(s)
P
cat > stab.py <<'P'
import sys,pickle
if sys.argv[2]=='np': import numpy, statsmodels.api
sys.path.insert(0,sys.argv[1]); import falsememory as fm, numpy as np
F,Ev,_=pickle.load(open('base.pkl','rb')); T=fm.load_templates()
pickle.dump((F,Ev,T),open(f'base_{sys.argv[2]}.pkl','wb'))
r=fm.process_run if False else fm.process_all(F,Ev,T,[('sub-16','01'),('sub-14','01')],processes=2)
pickle.dump({k:{s:(e['voxels'],e['betas']) for s,e in v['spaces'].items()} for k,v in r.items()},open(f'st_{sys.argv[2]}.pkl','wb'))
P
time (v/bin/python stab.py $E fm; v/bin/python stab.py $E np); v/bin/python - <<'E'
import pickle,numpy as np
a,b=[pickle.load(open(f'st_{x}.pkl','rb')) for x in('fm','np')]
for k in a:
    for s in a[k]:
        va,ba=a[k][s]; vb,bb=b[k][s]; print(k,s,len(va),len(vb),np.array_equal(np.asarray(va),np.asarray(vb)), type(ba), max(float(np.nanmax(np.abs(np.asarray(ba[c])-np.asarray(bb[c])))) for c in (ba if isinstance(ba,dict) else range(len(ba)))) if len(va)==len(vb) and not isinstance(ba,dict) else '')
t=[pickle.load(open(f'base_{x}.pkl','rb'))[2]['SRI24']['template'] for x in('fm','np')]; print(np.array_equal(*t), np.abs(t[0]).max())
E
date -u
```

```
real	2m2.621s
user	6m14.158s
sys	0m14.700s
('sub-14', '01') SRI24 52810 52810 True <class 'dict'> 
('sub-14', '01') MNI 68789 68789 True <class 'dict'> 
('sub-16', '01') SRI24 54467 54466 False <class 'dict'> 
('sub-16', '01') MNI 70851 70851 True <class 'dict'> 
False 0.823234
Wed Dec 30 22:06:43 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; E=$OLDPWD/entries/stephan-otto-2017; v/bin/python - <<'E'
import pickle,numpy as np
a,b=[pickle.load(open(f'base_{x}.pkl','rb'))[2]['SRI24'] for x in('fm','np')]
d=np.abs(a['template']-b['template']); i=np.argwhere(d>0); print(len(i),d.max(),i[:10].tolist())
for k in a['sn']:
    try: print(k,np.abs(np.asarray(a['sn'][k],float)-np.asarray(b['sn'][k],float)).max())
    except Exception as e: print(k,type(a['sn'][k]))
x,y=[pickle.load(open(f'st_{x}.pkl','rb'))[('sub-16','01')]['SRI24'] for x in('fm','np')]
print(np.setxor1d(np.asarray(x[0]),np.asarray(y[0])))
E
grep -n "def inside" -A8 $E/spmlike.py; grep -n "def sample" -A32 $E/spmlike.py; grep -n "def normalise" -A95 $E/spmlike.py
```

```
546 1.0000000000287557e-06 [[4, 9, 14], [4, 26, 48], [4, 82, 50], [4, 89, 70], [4, 97, 18], [5, 13, 12], [6, 29, 1], [7, 13, 39], [7, 17, 32], [7, 97, 69]]
affine 0.0
tr 0.00015122514991361413
k 0.0
dims 0.0
t_aff 0.0
correlation 8.768719084173426e-11
[ 49886  81687  98498 102167 108951 150078 150346]
67:def inside(points, shape):
68-    top = np.array(shape)[:, None] - 1
69-    return ((points >= 0) & (points <= top)).all(0)
70-
71-
72-def spm_matrix(p):
73-    """spm_matrix: translations, rotations (pitch, roll, yaw), zooms, shears."""
74-    p = np.concatenate([p, [0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0][len(p):]])
75-    t = np.eye(4); t[:3, 3] = p[:3]
45:def sample(volume, points, gradient=False):
46-    """Trilinear interpolation at 3 x N voxel positions, with the exact derivatives of the
47-    interpolant when asked (spm_sample_vol, hold 1). Positions must lie inside the image."""
[... 127 more lines not kept]
```

**Agent**

The cause is the normal equations, which I accumulated in float32, so their sums depend on thread count. Switching them to double precision and repeating the check.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; E=$OLDPWD/entries/stephan-otto-2017; python3 - $E <<'P'
import sys
p=sys.argv[1]+'/spmlike.py'; s=open(p).read()
for a,b in ((".reshape(x.shape[1], -1).astype(np.float32)",".reshape(x.shape[1], -1)"),("a = np.empty((n, 3 * nb + 4), np.float32)","a = np.empty((n, 3 * nb + 4))      # double precision: single made the fit depend on the thread count"),
 ("alpha = (a.T @ a).astype(np.float64) / var","alpha = (a.T @ a) / var"),("beta = (a.T @ dv.astype(np.float32)).astype(np.float64) / var","beta = (a.T @ dv) / var")):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
P
grep -n float32 $E/*.py
sed -i "s/processes=2/processes=2/" stab.py
(time v/bin/python stab.py $E fm) 2>&1 | grep real; (time v/bin/python stab.py $E np) 2>&1 | grep real; v/bin/python - <<'E'
import pickle,numpy as np
t=[pickle.load(open(f'base_{x}.pkl','rb'))[2]['SRI24'] for x in('fm','np')]; print('template equal',np.array_equal(t[0]['template'],t[1]['template']), 'tr',np.abs(t[0]['sn']['tr']-t[1]['sn']['tr']).max())
a,b=[pickle.load(open(f'st_{x}.pkl','rb')) for x in('fm','np')]
for k in a:
    for s in a[k]:
        (va,ba),(vb,bb)=a[k][s],b[k][s]; same=np.array_equal(va,vb)
        print(k,s,len(va),same)
        if same:
            c=list(ba)[0]; print(c, type(ba[c]), max(float(np.nanmax(np.abs(np.asarray(v,float)-np.asarray(w,float)))) for v,w in zip(ba[c].values(),bb[c].values())) if isinstance(ba[c],dict) else float(np.nanmax(np.abs(ba[c]-bb[c]))))
E
date -u
```

```
entries/stephan-otto-2017/falsememory.py:129:    return np.asanyarray(image.dataobj).astype(np.float32), image.affine
entries/stephan-otto-2017/falsememory.py:243:        series = np.empty((data.shape[3], positions.shape[1]), np.float32)
entries/stephan-otto-2017/falsememory.py:247:            vol = spm.smooth(vol.astype(np.float32), SMOOTHING_MM, GRID_AFFINE)
entries/stephan-otto-2017/grouptests.py:165:        image = np.full(int(np.prod(fm.GRID_SHAPE)), np.nan, np.float32)
entries/stephan-otto-2017/spmlike.py:97:    first = smooth(data[..., 0].astype(np.float32), fwhm, affine)
entries/stephan-otto-2017/spmlike.py:118:        vol = smooth(data[..., t].astype(np.float32), fwhm, affine)
entries/stephan-otto-2017/spmlike.py:476:    return ({name: beta[2 * i].astype(np.float32) for i, (name, _) in enumerate(events)},
real	0m39.989s
real	1m33.933s
template equal True tr 2.5863755581667647e-12
('sub-14', '01') SRI24 52811 True
impulse <class 'dict'> 2.384185791015625e-07
('sub-14', '01') MNI 68788 True
impulse <class 'dict'> 2.9802322387695312e-08
('sub-16', '01') SRI24 54466 True
impulse <class 'dict'> 7.867813110351562e-06
('sub-16', '01') MNI 70851 True
impulse <class 'dict'> 2.8945505619049072e-06
Wed Dec 30 22:09:12 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; E=$OLDPWD/entries/stephan-otto-2017; cp base_fm.pkl base.pkl; mv dry.txt dry_old.txt; time v/bin/python all.py $E $PWD | head -2
cat >> dry.py <<'E'
if not len(sys.argv)>3: g['presence'].to_pickle(D+'/a.pkl'); g['absence'].to_pickle(D+'/b.pkl')
E
time v/bin/python dry.py $PWD $E > dry.txt 2>&1; tail -2 dry.txt; date -u
```

```
min 11.839682539304098
('sub-01', '01') 267 1.57 {'SRI24': (0.989, 53604, 0.5), 'MNI': (0.989, 70486, 0.48)}

real	11m51.289s
user	42m15.310s
sys	3m31.586s

real	5m34.371s
user	19m47.787s
sys	0m13.536s
WW      0.07     -0.41     -0.16  0.50      -0.18  0.74  5.8
-- result r:table5-other-response-times
Wed Dec 30 22:26:42 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > chk2.py <<'E'
import re
from texts import R
d={}
for b in open('dry.txt').read().split('\n#### ')[1:]:
    h,_,t=b.partition('\n'); d[h.strip()]=d.get(h.strip(),'')+t
if __name__=='__main__':
  for k,(o,t) in R.items():
    miss=[v for v in re.findall(r'(?<![\w(])\d+(?:\.\d+)?(?:e-\d+)?',t) if v not in d['claim:'+k]]
    if miss: print(k,'MISSING',miss)
E
python3 chk2.py
v/bin/python - <<'E'
import pandas as pd
a=pd.read_pickle('a.pkl')
for ex in('assumed','other candidate'):
    d=a[a['O1 duration'].eq('impulse')&a['O2 space'].eq('SRI24')&a['O3 variance'].isin(['','unequal'])&a['O5 auditory'].isin(['','sum'])&(a.clock=='4 s earlier')&(a.excluded==ex)]
    print(ex); print(d[['claim','O4 matching','found','outcome']].to_string(index=False)) 
x=a[(a.clock=='4 s earlier')&(a.excluded=='assumed')]; print(x.groupby('claim').outcome.value_counts().to_string())
E
grep -E "claim:table[1-4]|^lowest|^ +[0-9]+ +[0-9.e-]+ +[0-9.]+ .*\(" dry.txt | cut -c1-190; python3 - <<'E'
from chk2 import d
for k in d:
    if 'none' in k and 'finding' not in k: print(k); print('\n'.join(l[:200] for l in d[k].split('\n') if l.strip()))
E
```

```
<persisted-output>
Output too large (35.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cca7b5f-8c1f-416d-b81c-2db0dc7f7bf5/tool-results/be4rg5et6.txt

Preview (first 2KB):
imagery-correlates-with-proneness MISSING ['0.13']
table1-pictures-over-words MISSING ['3.4e-06']
table1-words-over-pictures MISSING ['74', '0.33', '429', '0.0004', '5.94']
table1-encoding-pictures-loc MISSING ['116', '0.11', '0.21', '245', '0.0092', '0.21']
table1-encoding-words-over-pictures MISSING ['0.0016', '0.0016']
table1-false-memory-over-pp MISSING ['0.59', '239', '0.013', '3.09']
table1-encoding-words-none MISSING ['3.73', '0.98', '25', '13']
table1-false-memory-none-over-ww MISSING ['4.53', '0.89']
table2-imagery-correct-none MISSING ['283', '0.0059', '3.5']
table2-imagery-wp-ww MISSING ['0.95', '175', '0.00077', '45', '0.21']
table2-imagery-wp-pp MISSING ['20', '2.51', '1.09', '3.31']
encoding-hallucination-none MISSING ['16']
encoding-delusion-none MISSING ['112', '0.21', '191', '0.039']
table3-recall-pp-pw MISSING ['0.047', '0.087', '0.16', '0.026']
table3-recall-pp-ww MISSING ['0.0082']
table3-recall-ww-none MISSING ['0.95']
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; grep -E "participants above 0|^ .* high -?[0-9.]+, low|#### +claim:table[1-4]" dry.txt | cut -c1-120; for c in table1-words-over-pictures table1-false-memory-over-pp table1-encoding-words-over-pictures table1-pictures-over-words table3-recall-pp-pw table3-recall-pp-ww table2-imagery-wp-pp table2-imagery-wp-ww table4-imagery-wp-ww; do python3 - $c <<'E'
import sys; from chk2 import d
t=d['claim:'+sys.argv[1]]; i=t.find('Items found under'); print(sys.argv[1]); print(t[i:t.find('Mean contrast',i)])
E
done; grep -nE "own best|best shift of|rank from|sub-2[0134] +[0-9]|printed peaks a label|median of|First stored" dry.txt | cut -c1-300
```

```
####  claim:table1-pictures-over-words
####  claim:table1-pictures-over-words
      Fusiform L     impulse             13.13  22     3.5e-12 25 of 25 participants above 0
      Fusiform R     impulse             12.45  22     9.7e-12 25 of 25 participants above 0
     Lingual R/L     impulse             10.07  22     5.4e-10 25 of 25 participants above 0
Mid. occipital L     impulse              5.08  22     2.2e-05 22 of 25 participants above 0
      Fusiform L       3.5 s             15.16  22       2e-13 25 of 25 participants above 0
      Fusiform R       3.5 s             16.18  22     5.3e-14 25 of 25 participants above 0
     Lingual R/L       3.5 s              9.83  22     8.2e-10 25 of 25 participants above 0
Mid. occipital L       3.5 s              7.42  22       1e-07 23 of 25 participants above 0
####  claim:table1-pictures-over-words
####  claim:table1-words-over-pictures
####  claim:table1-words-over-pictures
Supramarginal R     impulse             4.11  22     0.00023 21 of 25 participants above 0
Inf. parietal R     impulse             1.86  22       0.038 16 of 25 participants above 0
Supramarginal R       3.5 s             5.92  22     2.9e-06 23 of 25 participants above 0
Inf. parietal R       3.5 s             5.07  22     2.2e-05 22 of 25 participants above 0
####  claim:table1-encoding-pictures-loc
####  claim:table1-encoding-pictures-loc
 LOC L     impulse             3.80  22     0.00049 20 of 25 participants above 0
[... 292 more lines not kept]
```

**Agent**

Every outcome holds under the stabilised code, though the caudate cluster is still marginal. I need the remaining cluster and absence numbers to update the text.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; python3 - <<'E'
from chk2 import d
for k in d:
    if k.startswith('claim:') and ('Clusters in SRI24' in d[k]):
        print('##',k)
        for l in d[k].split('\n'):
            if l.startswith('lowest'): print(l[:330])
            if l.startswith('Clusters'): print(l[:60]); n=4
            elif l.lstrip()[:1].isdigit() and '(' in l and n>0: print(l[:110]); n-=1
E
```

```
## claim:table1-pictures-over-words
lowest cluster FWE p within 8 mm of each printed peak: {'Fusiform L': '6.12e-18', 'Fusiform R': '1.51e-25', 'Lingual R/L': '2.17e-11', 'Mid. occipital L': '3.39e-06'}
Clusters in SRI24 space at T = 6.14, the (a) readings (smoot
    521 1.51e-25   15.6 (24, -67, -13) Fusiform_R; (30, -79, -22) Occipital_Inf_R; (24, -49, -10) Lingual_R
    290 6.12e-18   14.5   (-21, -70, -16) Fusiform_L; (-30, -55, -16) Fusiform_L; (-21, -82, -22) Lingual_L
    131 2.17e-11   10.4                                                             (0, -88, -19) Lingual_L
     39 3.39e-06    8.0                                                      (-27, -91, -1) Occipital_Mid_L
Clusters in SRI24 space at T = 6.08, events of 3.5 s (smooth
   1377  1e-42   19.7 (24, -67, -10) Background; (-24, -70, -16) Fusiform_L; (27, -49, -16) Fusiform_R
     86  2e-08    9.2                    (-30, -85, -4) Occipital_Mid_L; (-27, -91, 2) Occipital_Mid_L
      7 0.0032    6.8                                                        (9, -100, -1) Calcarine_R
## claim:table1-words-over-pictures
lowest cluster FWE p within 8 mm of each printed peak: {'Supramarginal R': '0.367', 'Inf. parietal R': '0.367'}
Clusters in SRI24 space at T = 3.00, the (a) readings (smoot
     70 0.367    4.0 (57, -49, 32) SupraMarginal_R; (51, -46, 26) SupraMarginal_R; (63, -34, 32) Background
     58 0.492    3.9                                    (6, -85, 35) Precuneus_R; (-3, -82, 38) Precuneus_L
      7 0.998    4.0                                                             (-24, -97, -22) Background
      6 0.999    3.6                                                         (-12, 2, 50) Supp_Motor_Area_L
Clusters in SRI24 space at T = 3.00, events of 3.5 s (smooth
    430 0.000388    6.3 (60, -49, 32) Background; (48, -52, 41) Parietal_Inf_R; (51, -46, 26) SupraMarginal_R
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; python3 - <<'E'
from chk2 import d
for k in d:
    if k.startswith('claim:') and "The paper's test, (a)" in d[k]:
        print('##',k); print('\n'.join(l[:175] for l in d[k].split('\n') if l.strip()))
E
grep -nE "table1-encoding-pictures" -A0 dry.txt | head -2; python3 - <<'E'
from chk2 import d
t=d['claim:table4-imagery-wp-pp']; i=t.find('Mean contrast'); print(t[i:i+700]); t=d['claim:table4-imagery-wp-ww']; i=t.find('Mean contrast'); print(t[i:i+1500])
t=d['claim:table2-imagery-wp-pp']; i=t.find('Mean contrast'); print(t[i:i+1300]);
for c in ('table4-imagery-pp-ww','table4-imagery-wp-pp','table1-encoding-pictures-loc'):
    t=d['claim:'+c]; i=t.find('Outcomes over'); print(c,t[i:i+650])
E
```

```
## claim:table1-encoding-words-none
The paper's test, (a) readings: clusters with FWE p < 0.05, and the one with the lowest p, at T = 3.0
contrast  n  significant  largest p_FWE  peak_T                     peaks
 WW > WP 24            0     16.0 0.976    3.75 (30, -64, -22) Fusiform_R
readings with no significant cluster in any contrast: 4 of 4; with the other clock or run left out too: 16 of 16
Variant, the reverse direction: clusters with FWE p < 0.05, and the one with the lowest p, at T = 3.0
contrast  n  significant  largest p_FWE  peak_T                         peaks
 WW > WP 24            0     29.0 0.885    4.61 (-30, -76, 38) Parietal_Sup_L
readings with no significant cluster in any contrast: 4 of 4; with the other clock or run left out too: 16 of 16
-- result r:table1-encoding-words-none
## claim:table1-false-memory-none-over-ww
The paper's test, (a) readings: clusters with FWE p < 0.05, and the one with the lowest p, at T = 3.0
contrast  n  significant  largest p_FWE  peak_T                         peaks
 WP > WW 24            0     29.0 0.885    4.61 (-30, -76, 38) Parietal_Sup_L
readings with no significant cluster in any contrast: 4 of 4; with the other clock or run left out too: 16 of 16
Variant, the reverse direction: clusters with FWE p < 0.05, and the one with the lowest p, at T = 3.0
contrast  n  significant  largest p_FWE  peak_T                     peaks
 WP > WW 24            0     16.0 0.976    3.75 (30, -64, -22) Fusiform_R
readings with no significant cluster in any contrast: 4 of 4; with the other clock or run left out too: 16 of 16
-- result r:table1-false-memory-none-over-ww
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; E=$OLDPWD/entries/stephan-otto-2017
python3 - <<'P'
s=open('cells.py').read()
old='''        keys = ["clock", "excluded", "O1 duration", "O2 space", "O3 variance", "O5 auditory"]
        clean ='''
new='''        if direction == "stated":
            run, near = gt.ABSENCE[claim][0], {}
            for contrast in contrasts:
                result = study.test(run, contrast, kind, "impulse", "SRI24")
                tables = {u: study.cluster_table(result, u, "SRI24") for u in (2.9, 2.95, 3.0, 3.05, 3.1)}
                near[contrast] = "; ".join(f"T {u}: {t.p_FWE.min():.2g} ({t.voxels.max()} voxels)" if len(t) else f"T {u}: none" for u, t in tables.items())
            print("lowest FWE p and largest cluster at voxel thresholds near 3.0:", *[f"  {c}: {v}" for c, v in near.items()], sep="\\n")
'''+old
assert s.count(old)==1; s=s.replace(old,new)
o='start = pd.Series({(s, r): v["signal"][0] - 100'; assert o in s
s=s.replace(o,'start = pd.Series({(s, r): float(v["signal"][0]) - 100').replace('{k: start[k] for k in','{k: float(start[k]) for k in')
open('cells.py','w').write(s)
t=open('texts.py').read()
def r(a,b,n=1):
    global t; assert t.count(a)==n,(t.count(a),a); t=t.replace(a,b)
r("'encoding-delusion-none':'reproduced'","'encoding-delusion-none':'not reproduced'")
r("(r = 0.13, p = 0.53)","(r = 0.129, p = 0.530)")
r("cluster FWE p of 3.4e-06 or less","cluster FWE p of 3.39e-06 or less")
r("has 74 voxels and FWE p = 0.33 (paper","has 70 voxels and FWE p = 0.367 (paper")
r("a cluster of 429 voxels (p = 0.0004) covers both printed peaks, and both regions are found under O4 (b), one under O4 (a).","a cluster of 430 voxels (p = 0.000388) covers both printed peaks, and both regions are found in three of four readings, one in the fourth.")
r("(T = 4.11 and 5.94,","(T = 4.11 and 5.92,")
r("the left cluster has 116 voxels and FWE p = 0.11,","the left cluster has 118 voxels and FWE p = 0.107,")
r("(92 voxels, p = 0.21)","(93 voxels, p = 0.203)")
r("245 voxels and p = 0.0092, the right 99 voxels and p = 0.21,","246 voxels and p = 0.00902, the right 99 voxels and p = 0.209,")
r("the precuneus (278 voxels, p = 0.0016) and the right temporal and parietal cluster (278 voxels, p = 0.0016). The anterior cingulate cluster (50 voxels, p = 0.55)","the precuneus (275 voxels, p = 0.00171) and the right temporal and parietal cluster (282 voxels, p = 0.00147). The anterior cingulate cluster (p = 0.559)")
r("has p = 0.18 here","has p = 0.189 here")
r("has 53 voxels and FWE p = 0.59 (paper","has 53 voxels and FWE p = 0.586 (paper")
r("a cluster of 239 voxels (p = 0.013) covers","a cluster of 241 voxels (p = 0.0128) covers")
r("(T of 3.09 or more)","(T of 3.18 or more)")
r("peak T = 3.73 and FWE p = 0.98","peak T = 3.75 and FWE p = 0.976")
r("peak T = 4.53 and FWE p = 0.89","peak T = 4.61 and FWE p = 0.885")
r("283 voxels, FWE p = 0.0059,","284 voxels, FWE p = 0.00582,")
r("has 9 voxels and FWE p = 0.95.","has 10 voxels and FWE p = 0.932.")
r("a cluster of 175 voxels (p = 0.00077) beside the left amygdala, and one of 45 voxels at the right amygdala that does not pass (p = 0.21)","a cluster of 172 voxels (p = 0.000877) beside the left amygdala, and one of 43 voxels at the right amygdala that does not pass (p = 0.231)")
r("(T of 2.51 or more), and less clearly under the deciding readings (T from 1.09 to 3.31)","(T of 2.50 or more), and less clearly under the deciding readings (T from 1.07 to 3.33)")
r("has 16 voxels and FWE p above 0.99. The subgroups have 8","has 15 voxels and FWE p = 0.999. The subgroups have 8")
i=t.index("'encoding-delusion-none':('Reproduced'"); j=t.index("\n",i)
t=t[:i]+"""'encoding-delusion-none':('Not reproduced','''One cluster passes for WP > PP under the deciding readings: 198 voxels, FWE p = 0.0304, with its peak at (-24, -49, 50) in the left postcentral gyrus. WP > WW gives none. This is fragile. At a voxel threshold of DELTHR. 22 of 24 readings give no cluster, among them all with the non-verbal score and all with events of 3.5 s; the two that do use the impulse model, the SRI24 template and the sum. With sub-20 left out, or the event times as given, none passes under any reading. The subgroups have 11 and 9 participants, as in the paper.'''),"""+t[j:]
r("the right caudate (56 voxels, FWE p = 0.047, paper 94 voxels, p = 0.007). The left caudate (43 voxels, p = 0.087) and the calcarine and lingual cluster (31 voxels, p = 0.16) are present and do not pass. This is fragile: with","the right caudate (55 voxels, FWE p = 0.0495, paper 94 voxels, p = 0.007). The left caudate (42 voxels, p = 0.0913) and the calcarine and lingual cluster (31 voxels, p = 0.159) are present and do not pass. This is fragile: the right caudate only just passes, with")
r("(one-sided p of 0.026 or less)","(one-sided p of 0.027 or less)")
r("(163 voxels, FWE p = 0.0005) and right caudate (88 voxels, p = 0.0082)","(163 voxels, FWE p = 0.000504) and right caudate (87 voxels, p = 0.00854)")
r("has 21 voxels and FWE p = 0.95 (WW > PP)","has 21 voxels and FWE p = 0.947 (WW > PP)")
r("peak T = 4.85 and FWE p = 0.31 (WP > WW)","peak T = 5.03 and FWE p = 0.311 (WP > WW)")
r("(T = 1.77, one-sided p = 0.054;","(T = 1.78, one-sided p = 0.053;")
r("the largest clusters have 300 voxels (p = 6.2e-05), 183 (p = 0.0016) and 91 (p = 0.037), where the paper has 197, 199 and 141","the three clusters have 310 (p = 4.73e-05), 233 (p = 0.000374) and 96 voxels (p = 0.0301), where the paper has 197, 199 and 141")
r("(T = 1.02 and 1.03), and larger with events of 3.5 s and the non-verbal score (T = 3.00 and 2.31)","(T = 1.01 and 1.04), and larger with events of 3.5 s and the non-verbal score (T = 2.99 and 2.33)")
r("The largest under the deciding readings has 36 voxels and FWE p = 0.97. In","The largest under the deciding readings has 37 voxels and FWE p = 0.947. In")
r("(199 voxels, p = 0.03)","(the one with the lowest p has 205 voxels, p = 0.0263)")
r("has 28 voxels, with FWE p above 0.99.","has 29 voxels and FWE p = 0.997.")
r("has 108 voxels and FWE p = 0.26 (WP > PP). Over the other clock and left-out run too, 95 of 96 give none.","has 103 voxels and FWE p = 0.292 (WP > PP). Nor does any pass with the other clock or left-out run (96 of 96).")
r("One of 24 readings","One of 24 readings",0)
r("the claims file lets the impulse model and the sum decide. Table 5","the claims file lets the impulse model and the sum decide. The two findings of no difference that are not reproduced, table2-imagery-correct-none and encoding-delusion-none, would be reproduced with the non-verbal score. Table 5")
open('texts.py','w').write(t)
P
v/bin/python - <<'E'
import pandas as pd
b=pd.read_pickle('b.pkl'); print(b[(b.claim=='encoding-delusion-none')&(b.direction=='stated')&(b.significant>0)].drop(columns='peaks').to_string())
E
sed -n '/^for k,t,s in C/,$p' dry.py
cat > part.py <<'E'
# run only setup and the absence cells + similarity
import sys,pickle; D,EN=sys.argv[1:3]; sys.path[:0]=[EN,D]
import matplotlib; matplotlib.use('Agg')
import falsememory as fm, pandas as pd
from cells import C
R=pickle.load(open(D+'/runs.pkl','rb')); fm.process_all=lambda *a,**k:R
import grouptests as gt; gt.run_all=lambda s:(pd.read_pickle(D+'/a.pkl'),pd.read_pickle(D+'/b.pkl'))
T=pickle.load(open(D+'/base.pkl','rb'))[2]; fm.load_templates=lambda:T
g={}
for k,t,s in C:
    if k=='code' and (t is None or (t=='sanity' and any(w in s for w in ('load_templates','process_all','alike','run_all'))) or 'show_absence("' in s): print('\n#### ',t); exec(compile(s,str(t),'exec'),g)
E
time v/bin/python part.py $PWD $E > part.txt 2>&1; tail -2 part.txt; grep -E "####|T 2.9|First stored" part.txt; date -u
```

```
claim contrast direction        clock excluded O1 duration O2 space O3 variance O5 auditory     n  significant  largest     p_FWE  peak_T
960  encoding-delusion-none  WP > PP    stated  4 s earlier  assumed     impulse    SRI24     unequal         sum  11/9            1    198.0  0.030375    4.50
966  encoding-delusion-none  WP > PP    stated  4 s earlier  assumed     impulse    SRI24       equal         sum  11/9            1    210.0  0.025967    4.47
for k,t,s in C:
    if k=='code': print('\n#### ',t); exec(compile(s,'<cell %s>'%t,'exec'),g)
    elif k=='text' and s.startswith('r:'): print('-- result',s)
if not len(sys.argv)>3: g['presence'].to_pickle(D+'/a.pkl'); g['absence'].to_pickle(D+'/b.pkl')

real	0m14.487s
user	0m2.153s
sys	0m0.438s
                                                                                                                           ^
SyntaxError: unterminated string literal (detected at line 74)
####  None
####  sanity
####  sanity
####  sanity
First stored volume against the run's median signal (%): {('sub-20', '01'): 0.2, ('sub-23', '01'): 0.3, ('sub-21', '02'): 3.2, ('sub-24', '02'): -0.2} ; median over runs 0.1
####  sanity
    if k=='code' and (t is None or (t=='sanity' and any(w in s for w in ('load_templates','process_all','alike','run_all'))) or 'show_absence("' in s): print('\n#### ',t); exec(compile(s,str(t),'exec'),g)
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; E=$OLDPWD/entries/stephan-otto-2017
python3 - <<'P'
s=open('cells.py').read(); s=s.replace('near.items()], sep="\\n")','near.items()], sep="\\\\n")'); open('cells.py','w').write(s)
P
grep -n 'near.items()\], sep' cells.py
v/bin/python part.py $PWD $E > part.txt 2>&1; tail -1 part.txt | cut -c1-200; grep -E "####|: T 2.9" part.txt; date -u
```

```
283:            print("lowest FWE p and largest cluster at voxel thresholds near 3.0:", *[f"  {c}: {v}" for c, v in near.items()], sep="\\n")
readings with no significant cluster in any contrast: 24 of 24; with the other clock or run left out too: 96 of 96
####  None
####  sanity
####  sanity
####  sanity
####  sanity
####  claim:table1-encoding-words-none
  WW > WP: T 2.9: 0.98 (20 voxels); T 2.95: 0.98 (17 voxels); T 3.0: 0.98 (16 voxels); T 3.05: 0.97 (14 voxels); T 3.1: 0.96 (14 voxels)
####  claim:table1-false-memory-none-over-ww
  WP > WW: T 2.9: 0.89 (35 voxels); T 2.95: 0.9 (31 voxels); T 3.0: 0.89 (29 voxels); T 3.05: 0.88 (26 voxels); T 3.1: 0.88 (23 voxels)
####  claim:table2-imagery-correct-none
  PP > PW: T 2.9: 0.006 (318 voxels); T 2.95: 0.0063 (297 voxels); T 3.0: 0.0058 (284 voxels); T 3.05: 0.0057 (269 voxels); T 3.1: 0.013 (219 voxels)
  WW > WP: T 2.9: 1 (26 voxels); T 2.95: 1 (25 voxels); T 3.0: 1 (22 voxels); T 3.05: 1 (21 voxels); T 3.1: 1 (20 voxels)
  WW > PP: T 2.9: 0.98 (35 voxels); T 2.95: 0.97 (34 voxels); T 3.0: 0.97 (31 voxels); T 3.05: 0.97 (30 voxels); T 3.1: 0.97 (27 voxels)
####  claim:encoding-hallucination-none
  WP > WW: T 2.9: 1 (17 voxels); T 2.95: 1 (15 voxels); T 3.0: 1 (15 voxels); T 3.05: 1 (14 voxels); T 3.1: 1 (9 voxels)
  WP > PP: T 2.9: 1 (6 voxels); T 2.95: 1 (5 voxels); T 3.0: 1 (5 voxels); T 3.05: 1 (5 voxels); T 3.1: 1 (5 voxels)
####  claim:encoding-delusion-none
  WP > WW: T 2.9: 0.76 (61 voxels); T 2.95: 0.74 (58 voxels); T 3.0: 0.75 (53 voxels); T 3.05: 0.72 (51 voxels); T 3.1: 0.74 (45 voxels)
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; E=$OLDPWD/entries/stephan-otto-2017
python3 - <<'P'
t=open('texts.py').read()
a="At a voxel threshold of DELTHR."; assert a in t
t=t.replace(a,"At a voxel threshold of T = 3.1 in place of 3.0 the cluster breaks up and none passes (97 voxels, p = 0.21).")
a="- The rule for when a region counts as found"; assert a in t
open('texts.py','w').write(t)
s=open('record.py').read(); s=s.replace("'table2-imagery-correct-none'}\nOPEN","'table2-imagery-correct-none','encoding-delusion-none'}\nOPEN"); open('record.py','w').write(s)
p='questions/stephan-otto-2017.yaml'; q=open(p).read()
old='''table2-imagery-correct-none would be reproduced, and table2-imagery-wp-pp (1 of 4) and
    table4-imagery-wp-ww (1 of 5) partially reproduced, where all three are now not reproduced.'''
assert old in q
q=q.replace(old,'''table2-imagery-correct-none and encoding-delusion-none would be reproduced, and
    table2-imagery-wp-pp (1 of 4) and table4-imagery-wp-ww (2 of 5) partially reproduced, where all
    four are now not reproduced.''').replace('concerns table2-imagery-correct-none, table2-imagery-wp-ww, table2-imagery-wp-pp and the other\n    subgroup claims','concerns table2-imagery-correct-none, table2-imagery-wp-pp, encoding-delusion-none and the other\n    subgroup claims'); open(p,'w').write(q)
P
grep -n "CLOSE=" record.py
python3 chk2.py; python3 build.py $E; python3 record.py 1a2817b2745ceae8e92f97a82b8a8390965d8b636dd890348de7c908da18975b 2>/dev/null; cd $OLDPWD; python tools/entry.py check entries/stephan-otto-2017 | tail -5; cat questions/stephan-otto-2017.yaml; date -u
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/stephan-otto-2017 > $TMPDIR/dev/all.txt 2>&1; echo exit $?; tail -3 $TMPDIR/dev/all.txt; date -u; cd $TMPDIR/dev; cat > chk3.py <<'E'
import json,re,difflib
from texts import R
n=json.load(open('executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'))
d={}
for c in n['cells']:
    for t in c['metadata'].get('tags',[]): d[t]=d.get(t,'')+''.join(''.join(o.get('text',[])) for o in c.get('outputs',[]))
    for o in c.get('outputs',[]):
        if o.get('name')=='stderr': print('STDERR',''.join(o['text'])[:300])
for k,(o,t) in R.items():
    miss=[v for v in re.findall(r'(?<![\w(])\d+(?:\.\d+)?(?:e-\d+)?',t) if v not in d['claim:'+k]]
    if miss: print(k,'MISSING',miss)
import chk2
for k in d:
    x=set(l.strip() for l in chk2.d.get(k,'').split('\n')); new=[l for l in d[k].split('\n') if l.strip() and l.strip() not in x]
    if new and k!='sanity': print(k,len(new),[l[:150] for l in new[:3]])
print([l for l in d['sanity'].split('\n') if ' min' in l])
E
python3 chk3.py
```

```
19:CLOSE={'table4-imagery-wp-ww','table2-imagery-wp-ww','table2-imagery-wp-pp','table2-imagery-correct-none','encoding-delusion-none'}
table1-encoding-words-none MISSING ['25', '13']
table2-imagery-correct-none MISSING ['3.5']
table2-imagery-wp-pp MISSING ['20']
encoding-delusion-none MISSING ['3.1', '0.21', '3.5', '20']
table3-recall-false-none MISSING ['24']
scores-not-associated-with-imagery MISSING ['0.10']
0 error(s)
# Question from attempt stephan-otto-2017-01 (author, 2026-12-30) about claims/stephan-otto-2017.yaml,
# asked under docs/protocol.md, "Author", step 1.6. The attempt applied the criteria as written.
paper: doi:10.1371/journal.pone.0169551
questions:
- claim: table4-imagery-wp-ww
  asked: 2026-12-30
  question: Should reading (c) of O5, the non-verbal score alone, decide for "auditory hallucination
    proneness" in place of (a), the sum of the verbal and non-verbal scores? The question also
    concerns table2-imagery-correct-none, table2-imagery-wp-pp, encoding-delusion-none and the other
    subgroup claims that use the score as a covariate.
  passage: 'Methods, Scales, paragraph 2: "Auditory non-verbal and verbal hallucination proneness scores
    were computed as well by adding up the sub-scores obtained on the corresponding items." No
[... 14 more lines not kept]
```

```
Wed Dec 30 22:28:29 UTC 2026
exit 0
Installed kernelspec registry-stephan-otto-2017 in executed/stephan-otto-2017/.venv/share/jupyter/kernels/registry-stephan-otto-2017
0 error(s)
pass  reproduce_stephan_otto_2017.ipynb  (951 s)
Wed Dec 30 22:44:38 UTC 2026
table1-encoding-words-none MISSING ['25', '13']
table2-imagery-correct-none MISSING ['3.5']
table2-imagery-wp-pp MISSING ['20']
encoding-delusion-none MISSING ['3.5', '20']
table3-recall-false-none MISSING ['24']
scores-not-associated-with-imagery MISSING ['0.10']
claim:table1-encoding-words-none 2 ['lowest FWE p and largest cluster at voxel thresholds near 3.0:', '  WW > WP: T 2.9: 0.98 (20 voxels); T 2.95: 0.98 (17 voxels); T 3.0: 0.98 (16 voxels); T 3.05: 0.97 (14 voxels); T 3.1: 0.96 (14 voxels)']
claim:table1-false-memory-none-over-ww 2 ['lowest FWE p and largest cluster at voxel thresholds near 3.0:', '  WP > WW: T 2.9: 0.89 (35 voxels); T 2.95: 0.9 (31 voxels); T 3.0: 0.89 (29 voxels); T 3.05: 0.88 (26 voxels); T 3.1: 0.88 (23 voxels)']
claim:table2-imagery-correct-none 4 ['lowest FWE p and largest cluster at voxel thresholds near 3.0:', '  PP > PW: T 2.9: 0.006 (318 voxels); T 2.95: 0.0063 (297 voxels); T 3.0: 0.0058 (284 voxels); T 3.05: 0.0057 (269 voxels); T 3.1: 0.013 (219 voxels)', '  WW > WP: T 2.9: 1 (26 voxels); T 2.95: 1 (25 voxels); T 3.0: 1 (22 voxels); T 3.05: 1 (21 voxels); T 3.1: 1 (20 voxels)']
claim:encoding-hallucination-none 3 ['lowest FWE p and largest cluster at voxel thresholds near 3.0:', '  WP > WW: T 2.9: 1 (17 voxels); T 2.95: 1 (15 voxels); T 3.0: 1 (15 voxels); T 3.05: 1 (14 voxels); T 3.1: 1 (9 voxels)', '  WP > PP: T 2.9: 1 (6 voxels); T 2.95: 1 (5 voxels); T 3.0: 1 (5 voxels); T 3.05: 1 (5 voxels); T 3.1: 1 (5 voxels)']
claim:encoding-delusion-none 3 ['lowest FWE p and largest cluster at voxel thresholds near 3.0:', '  WP > WW: T 2.9: 0.76 (61 voxels); T 2.95: 0.74 (58 voxels); T 3.0: 0.75 (53 voxels); T 3.05: 0.72 (51 voxels); T 3.1: 0.74 (45 voxels)', '  WP > PP: T 2.9: 0.0
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py handover entries/stephan-otto-2017; python tools/entry.py check entries/stephan-otto-2017 | tail -2; ls executed/stephan-otto-2017/handover; git status --short | head -20; git check-ignore executed; python3 - <<'E'
import yaml,json
r=yaml.safe_load(open('attempts/stephan-otto-2017-01.yaml'))
for o in r['outcomes']: print(o['claim'],o['outcome'],o.get('assumed',''),o.get('measured',''))
print(len(r['findings'])); o=[x for x in r['outcomes'] if x['claim']=='encoding-delusion-none'][0]; print(yaml.dump(o,width=110,sort_keys=False))
n=json.load(open('entries/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb')); print(''.join(n['cells'][-1]['source'])[-3300:])
E
grep -nE "—|[Rr]ather|\*\*" attempts/stephan-otto-2017-01.yaml questions/stephan-otto-2017.yaml entries/stephan-otto-2017/README.md entries/stephan-otto-2017/*.py | head; date -u
```

```
wrote executed/stephan-otto-2017/handover
0 error(s)
falsememory.py
grouptests.py
reproduce_stephan_otto_2017.ipynb
spmlike.py
stephan-otto-2017.yaml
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
?? attempts/stephan-otto-2017-01.yaml
?? entries/stephan-otto-2017/
?? questions/stephan-otto-2017.yaml
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la scripts .ripgreprc | head; ls -A entries/stephan-otto-2017; git check-ignore entries/stephan-otto-2017/__pycache__; python3 -c "
import json;n=json.load(open('entries/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'));print(sum(len(c.get('outputs',[])) for c in n['cells']))"; git diff --stat
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 30 19:18 .ripgreprc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 30 19:18 scripts
.claude
README.md
__pycache__
entry.yaml
falsememory.py
grouptests.py
reproduce_stephan_otto_2017.ipynb
requirements.in
requirements.lock.txt
spmlike.py
entries/stephan-otto-2017/__pycache__
0
```

**Agent calls Bash**

```bash
ls -laR entries/stephan-otto-2017/.claude; git status --short --untracked-files=all entries/stephan-otto-2017; date -u
```

```
entries/stephan-otto-2017/.claude:
total 12
drwxr-xr-x 3 runner runner 4096 Dec 30 19:41 .
drwxr-xr-x 4 runner runner 4096 Dec 30 20:45 ..
drwx------ 2 runner runner 4096 Dec 30 19:41 .cc-writes

entries/stephan-otto-2017/.claude/.cc-writes:
total 8
drwx------ 2 runner runner 4096 Dec 30 19:41 .
drwxr-xr-x 3 runner runner 4096 Dec 30 19:41 ..
?? entries/stephan-otto-2017/README.md
?? entries/stephan-otto-2017/entry.yaml
?? entries/stephan-otto-2017/falsememory.py
?? entries/stephan-otto-2017/grouptests.py
?? entries/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb
?? entries/stephan-otto-2017/requirements.in
?? entries/stephan-otto-2017/requirements.lock.txt
?? entries/stephan-otto-2017/spmlike.py
Wed Dec 30 22:45:34 UTC 2026
```

**Agent**

The attempt on Stephan-Otto et al. (2017) is written, run from a clean environment and handed over for verification. Of 30 claims, 16 are reproduced, 4 partially, 9 not reproduced and 1 blocked. `entry.py all` passed with 0 errors. Nothing is committed or pushed, and I did not verify my own work.

## 1. Outcomes

"Assumed" means the outcome rests on a reading the paper leaves open.

| Claim | Outcome | Assumed |
|---|---|---|
| recall-scores | reproduced | |
| rt-false-memories-longer | reproduced | |
| imagery-subgroups | reproduced | |
| imagery-correlates-with-proneness | reproduced | |
| imagery-lower-than-norm | blocked (data missing) | |
| table1-pictures-over-words | reproduced | yes |
| table1-words-over-pictures | not reproduced | yes |
| table1-encoding-pictures-loc | partially reproduced | yes |
| table1-encoding-words-none | reproduced | |
| table1-encoding-words-over-pictures | partially reproduced (2 of 4) | yes |
| table1-false-memory-none-over-ww | reproduced | |
| table1-false-memory-over-pp | not reproduced | yes |
| table2-imagery-correct-none | not reproduced | yes |
| table2-imagery-wp-ww | not reproduced | yes |
| table2-imagery-wp-pp | not reproduced | yes |
| encoding-hallucination-none | reproduced | |
| encoding-delusion-none | not reproduced | yes |
| table3-recall-pp-pw | partially reproduced (1 of 5) | yes |
| table3-recall-pp-ww | partially reproduced (2 of 3) | |
| table3-recall-ww-none | reproduced | |
| table3-recall-false-none | reproduced | |
| table4-imagery-pp-ww | not reproduced | |
| table4-imagery-correct-none | reproduced | |
| table4-imagery-wp-ww | not reproduced | yes |
| table4-imagery-wp-pp | not reproduced | |
| recall-hallucination-none | reproduced | |
| recall-delusion-none | reproduced | |
| scores-not-associated-with-imagery | reproduced | |
| table5-imagery-slower-false-memories | reproduced | |
| table5-other-response-times | reproduced | |

Three of these are fragile:
- **encoding-delusion-none:** one cluster passes at T = 3.0 (p = 0.030), but none does at T = 3.1 (p = 0.21).
- **table3-recall-pp-pw:** its one cluster passes at p = 0.0495, and disappears if sub-24's recall run is left out in place of sub-21's.
- **table4-imagery-wp-ww:** with 3.5 s events and the non-verbal auditory score, all five regions are found under one matching rule and three to five under the other.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Event clock (critical):** the images fit the events best about 4 s earlier than the files say, in 24 of 26 participants at encoding. At recall this holds only for the group.
- **Short run (major):** sub-02's recall run stops before the last 7 trials. Other runs have 265 or 267 volumes, and what was removed is not described.
- **Excluded runs (major):** nothing marks the three runs the paper left out.
- **Missing behaviour (major):** there are no trial response times, encoding answers or label descriptions.
- **Minor:**
  - sub-13 has a false-memory response time but no false memories.
  - Trials start every 5.84 s on average, where the paper says 6.68 s.
  - The sidecar's echo time is ten times the paper's, and its multiband factor contradicts its slice times.
  - sub-11's recall run has unexplained signal steps of about 4%.

**Assumptions**
- The claims file's (a) readings decide where readings differ: impulse events, SRI24 space, unequal variances, matching by atlas label, and the summed auditory score.
- The runs left out are sub-23 at encoding, and sub-02 and sub-21 at recall.
- The 4 s shift is inferred from the images. The notebook also shows results with the times as given and with the other candidate runs.

**Questions for the paper's authors**
- Were events modelled as impulses or as 3.5 s?
- Which auditory score was the covariate?
- Which runs were left out?
- Which template was used, and at what voxel size?
- Which volume do the event times count from?

**Question for a reader:** should the non-verbal auditory score decide in place of the sum? Table 5 matches to within 0.01 only with that score. It would change four outcomes: table2-imagery-correct-none and encoding-delusion-none to reproduced, and table2-imagery-wp-pp and table4-imagery-wp-ww to partially reproduced.

## 3. Where the protocol was unclear or missing something

1. **When the data settle a reading the claims file decides otherwise.** The protocol doesn't cover this. I followed the file, showed every reading and asked a reader.
2. **Absence claims with open readings.** Absence is judged once, but the protocol doesn't say when that counts as assumed. I marked it assumed where any reading gave a different outcome.
3. **Undocumented exclusions.** Nothing says how to treat them. I inferred the runs from the paper's subgroup sizes, treated that as an assumption, and ran the alternative.
4. **Software that can't be installed.** There is no guidance for tools such as SPM8 under MATLAB. I wrote a Python port and recorded it as a deviation.
5. **Numerical sensitivity.** The seed rules cover random draws, not rounding. I made the fits stable across thread counts and reported how close the marginal results are.
6. **Reading files by `urls[0]`.** This returned HTTP 500 for the dataset's README. I read the same file, with a matching hash, from the snapshot address and the GitHub mirror.

## 4. Runtime and failures

- **Runtime:** the final clean run took 16 minutes, above the protocol's ten-minute aim but well under its limit of sixty.
- **First full run:** it took 58 minutes because parallel processes competed for CPUs. Fixed.
- **Second full run:** checking it showed small numerical drift between runs. The fix changed one outcome, encoding-delusion-none, from reproduced to not reproduced. I kept the change, since the fix was made before I saw its effect. The final run then matched my separate development run on every claim's numbers.
- **SRI24 atlas:** its home page blocks scripts, so I used a public GitHub mirror.
- **Denied command:** one attempt to read a saved tool output was refused. I fetched the metadata again from the archive.

The entry is in `entries/stephan-otto-2017/`, the record is `attempts/stephan-otto-2017-01.yaml`, and the reader question is `questions/stephan-otto-2017.yaml`. The handover is in `executed/stephan-otto-2017/handover/`, which git ignores.

## End of run

101 turns, 192 minutes, $10.67 at API prices, result: success.
