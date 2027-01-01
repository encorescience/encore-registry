# reteig-2022 · author · run 52887372783

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . entries/* claims attempts paper docs tools
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/openneuro.md
```

**Agent calls Bash**

```bash
cat claims/reteig-2022.yaml
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a3830a26-7bdd-42bf-8403-9ef3cb12887c/tool-results/bios30h28.txt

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

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

```
<persisted-output>
Output too large (181.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a3830a26-7bdd-42bf-8403-9ef3cb12887c/tool-results/bhpqhwx31.txt

Preview (first 2KB):
Thu Dec 31 02:47:14 UTC 2026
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
wc docs/protocol.md; grep -n '^#' docs/protocol.md; wc claims/reteig-2022.yaml; ls . paper docs docs/archives tools entries/fouke-2025; ls paper/*; nproc; free -g | head -2
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/reteig-2022.yaml",
 "allow_large": true
}
```

```
1	# Claims for Reteig, Newman, Ridderinkhof & Slagter (2022), PLoS ONE, "Effects of tDCS on the
2	# attentional blink revisited: A statistical evaluation of a replication attempt",
3	# doi:10.1371/journal.pone.0262718. Dataset OPENNEURO:ds001810.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record from PubMed Central (PMC8794161, JATS flattened to text), in
8	# paper/10.1371-journal.pone.0262718.txt: main text, Methods, Tables 1 to 3 and all legends. Of the
9	# supplement, S1 Table and S2 Table were read in full; S1 Fig was supplied as a PDF and only its
10	# legend was read (S1 Table holds its numbers). The check of this file viewed S1 Fig as well. No PDF of the article was supplied, so Figures 3 to 6
11	# were viewed as the images that the paper's own R Markdown source renders (docs/AB-tDCS_paper_files
12	# in the code repository, committed as "Adapt paper to match published version").
13	#
14	# Code read. github.com/lcreteig/AB-tDCS at commit 0afabfbe0e078c357c4538c9b9f8dc3780ad12d0 (Zenodo
15	# 10.5281/zenodo.4782446 is its earlier tag v1.0.0). It holds the R Markdown source of the paper
16	# (paper/AB-tDCS_paper.Rmd), the analysis functions (src/func/behavioral_analysis.R), notebooks with
17	# further analyses (src/*.Rmd), the task program (task/mainTask.sce) and the EEG preprocessing code.
18	# The replication Bayes factor function was read at osf.io/v7nux, the address the source gives.
19	# The repository also holds metadata and event files of one example participant of the dataset. They
20	# were listed, not opened. The dataset's README and its key to the event codes were read as its
[... 692 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/archives/openneuro.md"
}
```

```
1	# OpenNeuro
2	
3	- **Datasets.** An OpenNeuro dataset, named by its accession number:
4	  `https://openneuro.org/datasets/ds002778` is `OPENNEURO:ds002778`, in folders
5	  `openneuro-ds002778`. Every dataset is in BIDS, mostly human MRI, EEG, MEG
6	  and iEEG. The registry's list, `targets/openneuro.json`, is built from
7	  chosen accession numbers by `tools/build_openneuro_targets.py`, which reads
8	  each snapshot's metadata and file tree from OpenNeuro's GraphQL API and
9	  records its layout (how many files of each BIDS kind, with their sizes),
10	  the BIDS validator's errors, whether it has events files and derivatives,
11	  and its top-level files with their checksums; for now it holds three
12	  datasets with a paper in PubMed Central, one each of scalp EEG, iEEG and
13	  fMRI, to test the pipeline on OpenNeuro. A dataset names its paper in
14	  several places, none required: the paper DOI fields of OpenNeuro's metadata
15	  (`associatedPaperDOI`, and `openneuroPaperDOI`, which is often a whole
16	  citation), and `ReferencesAndLinks` and `HowToAcknowledge` in
17	  `dataset_description.json`, as DOIs, PubMed links, journal links or bare
18	  citations. The builder reads DOIs, PubMed ids and Nature links from all of
19	  them; otherwise give the paper's DOI to the builder (`<id>=<paper DOI>`).
20	- **Versions.** A snapshot, tagged `1.0.5` (older datasets also have
[... 56 more lines not kept]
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
 "file_path": "docs/design.md"
}
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1	# Encore Science: the registry
2	
3	Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).
4	
5	Agents, and people, try to reproduce the key findings of papers from the open
6	data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
7	here: the notebooks when it works, and the reason when it does not.
8	
9	- **For the archive:** evidence of whether each dandiset is complete and
10	  accurate enough to support the findings of its paper.
11	- **For analysts:** working notebooks to build new analyses on.
12	
13	Status: pilot. All eight pilot targets have been attempted and checked by an
14	independent agent.
15	
16	**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.
17	
18	## Reading the outcomes
19	
20	An outcome says what one attempt could recover from the data in a dandiset,
[... 139 more lines not kept]
```

```
1	# Reproduction registry: design
2	
3	Status: draft for discussion. "Reproduction registry" is a working name.
4	
5	## Goal
6	
7	Agents work through the dandisets on the DANDI Archive that have an associated
8	paper. For each one, an agent tries to reproduce the paper's key findings and
9	figures from the open data, writes the analysis as a notebook, and registers it
10	here. People can deposit too, but most deposits are expected to come from
11	agents.
12	
13	This serves two purposes:
14	
15	1. **Check the data.** A finding that can be reproduced shows the dandiset is
16	   complete and accurate enough to support it. A finding that cannot be
17	   reproduced, with the reason, tells the data owner and the archive what is
18	   missing.
19	2. **Give analysts a starting point.** Someone who wants to test a new
20	   hypothesis on a dandiset starts from notebooks that already load the data
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml; cat entries/fouke-2025/{README.md,entry.yaml,requirements.in}
```

```
<persisted-output>
Output too large (38.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a3830a26-7bdd-42bf-8403-9ef3cb12887c/tool-results/broxnu63t.txt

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

**Agent calls Bash**

```bash
wc -c paper/*.txt; cut -c1-3000 paper/*.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0262718.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a3830a26-7bdd-42bf-8403-9ef3cb12887c/tool-results/broxnu63t.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: fouke-2025-01
3	datasets:
4	- archive: dandi
5	  id: "001453"
6	  version: 0.250518.1950
7	  doi: 10.48324/dandi.001453/0.250518.1950
8	  relation: primary
9	paper: doi:10.1016/j.cub.2025.04.027
10	date: 2026-10-14
11	entry: fouke-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code (GitHub Actions)
18	    model: claude-opus-5-5
19	    protocol: pilot-5
20	  runner:
[... 693 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat papers/datasets/reteig-2022.yaml; ls papers/author-notes 2>/dev/null | grep reteig; ls schemas questions | head -30; mkdir -p $TMPDIR; cat > $TMPDIR/ls.py <<'E'
import requests,json,os
q='{ snapshot(datasetId: "ds001810", tag: "1.1.0") { created readme description { Name DatasetDOI ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } dataset(id:"ds001810"){ snapshots { tag created } } }'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
json.dump(r,open(os.environ["TMPDIR"]+"/snap.json","w"))
s=r["data"]["snapshot"];print(r["data"]["dataset"],s["created"],s["description"]);print(s["readme"])
f=[x for x in s["files"] if not x["directory"]];print(len(f))
import collections,re
print(collections.Counter(re.sub(r'sub-\d+','sub-X',re.sub(r'ses-\w+?_','ses-S_',re.sub(r'ses-\w+/','ses-S/',re.sub(r'task-\w+?_run-\d+|task-[a-zA-Z]+','task-T',x["filename"]))))for x in f).most_common(60))
print([ (x["filename"],x["size"],x["id"],x["urls"]) for x in f if "/" not in x["filename"]])
print([ (x["filename"],x["size"],x["urls"][:1]) for x in f if "sub-07" in x["filename"]])
E
python3 $TMPDIR/ls.py
```

```
Exit code 1
Thu Dec 31 02:47:30 UTC 2026
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pone.0262718
title: 'Effects of tDCS on the attentional blink revisited: A statistical evaluation of a replication
  attempt'
datasets:
- archive: openneuro
  id: ds001810
  relation: primary
questions:
README.md
adams-2017.yaml
aimon-2019.yaml
allen-2026.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
ammann-2025.yaml
arsenault-2019.yaml
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && . v/bin/activate && uv pip install -q requests pandas numpy scipy statsmodels matplotlib fsspec aiohttp nbformat pyyaml jsonschema mne nbclient ipykernel 2>&1 | tail -3; python --version; which python3; mkdir -p s && mv ls.py s/; python s/ls.py > ls.out; head -c 14000 ls.out
```

**Agent calls Bash**

```bash
ls attempts/reteig* questions/reteig* entries/reteig* 2>&1; ls schemas; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) 
print(json.dumps(s)[:9000])
E
cat schemas/entry*.json | head -80; cat entries/fouke-2025/omr.py | head -40
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'])
for i,c in enumerate(n['cells'][:12]+n['cells'][-3:]): print('##',i,c['cell_type'],c['metadata'],c.get('id'));print(''.join(c['source'])[:2500])
E
wc -l tools/entry.py; grep -n 'def \|fail(\|error(' tools/entry.py | head -150
```

```
Python 3.13.18
/tmp/claude-1001/v/bin/python3
{'snapshots': [{'tag': '1.0.0', 'created': '2019-03-22T00:54:23.000Z'}, {'tag': '1.1.0', 'created': '2019-05-28T12:25:39.000Z'}]} 2019-05-28T12:25:39.000Z {'Name': 'EEG study of the attentional blink; before, during, and after transcranial Direct Current Stimulation (tDCS)', 'DatasetDOI': '10.18112/openneuro.ds001810.v1.1.0', 'ReferencesAndLinks': ['1. Noury, N., Hipp, J. F., & Siegel, M. (2016). Physiological processes non-linearly affect electrophysiological recordings during transcranial electric stimulation. NeuroImage. http://doi.org/10.1016/j.neuroimage.2016.03.065', '2. Gebodh, N., Esmaeilpour, Z., Adair, D., Chelette, K., Dmochowski, J., Woods, A. J., … Bikson, M. (2019). Inherent physiological artifacts in EEG during tDCS. NeuroImage, 185(September 2018), 408–424. http://doi.org/10.1016/j.neuroimage.2018.10.025'], 'HowToAcknowledge': 'Please cite this paper: [FIXME] PUBLICATION LINK HERE'}
Overview
--------
AB_tDCS-EEG: EEG data from participants who performed an attentional blink (AB) task before, during and after transcranial Direct Current Stimulation (tDCS). They visited the lab twice (complete data for 40 participants; some did only one session); on each visit they received either anodal or cathodal tDCS.

Sessions
--------
Both lab visits were about one week apart. During each visit, three EEG files were recorded, each about 20 minutes long: before applying tDCS ("pre"), during tDCS ("tDCS"), and after tDCS ("post"). The order of the visits (anodal vs. cathodal) differs across participants.

Each block for each visit is considered a session here (you could also argue this dataset should have 2 "sessions" [visits] with 3 "runs" [blocks], but given there was a manipulation between the runs, it seemed better to count everything as a session). So each sub*-folder with complete data has 6 sessions:

1. anodalpost (data from anodal visit, after tDCS)
2. anodalpre (data from anodal visit, before tDCS)
3. anodaltD
[... 67 more lines not kept]
```

```
ls: cannot access 'attempts/reteig*': No such file or directory
ls: cannot access 'questions/reteig*': No such file or directory
ls: cannot access 'entries/reteig*': No such file or directory
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archi
[... 98 more lines not kept]
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
## 0 markdown {} 55a2264c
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

[... 362 more lines not kept]
```

**Agent**

The protocol, claims file and paper are read, and the snapshot is listed. Next I'm looking at the metadata tables and event files.

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && cat > s/ev.py <<'E'
import json,os,io,requests,pandas as pd,re,time
from concurrent.futures import ThreadPoolExecutor
T=os.environ["TMPDIR"]
fs={x["filename"]:x for x in json.load(open(T+"/snap.json"))["data"]["snapshot"]["files"]}
def g(n):
    for k in range(5):
        r=requests.get(fs[n]["urls"][0],timeout=60)
        if r.ok: return r.text
        time.sleep(2)
    r.raise_for_status()
print(g("CHANGES"));print(g("participants.tsv"));print(g("participants.json"));print(g("task-attentionalblink_events.json"));print(g("sourcedata/README"))
print(g("sub-07/sub-07_sessions.tsv"),g("sub-07/sub-07_sessions.json"))
names=[n for n in fs if n.endswith("_events.tsv") or n.endswith("_sessions.tsv")]
t=time.time()
with ThreadPoolExecutor(8) as ex: txt=dict(zip(names,ex.map(g,names)))
print(len(txt),time.time()-t)
json.dump(txt,open(T+"/ev.json","w"))
e=[n for n in names if "events" in n]
d=pd.read_csv(io.StringIO(txt[e[0]]),sep="\t");print(e[0]);print(d.head(25).to_string());print(d.columns)
import collections
print(collections.Counter(tuple(pd.read_csv(io.StringIO(txt[n]),sep="\t",nrows=1).columns) for n in e))
src=[n for n in fs if n.startswith("sourcedata") and n.endswith("bdf")]
print(len(src)); print([ (s,fs[s]["size"]) for s in src if "S07" in s])
subs=sorted({n.split("/")[0] for n in e});print(len(subs),subs)
print({s:sum(s in n for n in e) for s in subs if sum(s in n for n in e)!=6})
print(sorted(s.split("/")[1] for s in {re.sub(r"_.*","",x) for x in src}))
E
python s/ev.py
```

```
1.1.0 2019-05-28
  - Made compatible with BIDS v1.2.0-dev.

1.0.0 2019-01-24
 - Initial release.

participant_id	tDCS_on_first_day	gender	age
sub-01	anodal	female	20
sub-02	cathodal	female	19
sub-03	cathodal	female	24
sub-04	anodal	female	21
sub-05	anodal	female	18
sub-06	cathodal	female	20
sub-07	anodal	female	24
sub-08	anodal	female	21
sub-09	cathodal	female	28
sub-10	cathodal	female	20
sub-11	anodal	female	21
sub-12	cathodal	female	19
sub-13	cathodal	female	24
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && mkdir -p repo && cd repo && B=https://raw.githubusercontent.com/lcreteig/AB-tDCS/0afabfbe0e078c357c4538c9b9f8dc3780ad12d0; for f in paper/AB-tDCS_paper.Rmd src/func/behavioral_analysis.R src/load_data.Rmd task/mainTask.sce; do curl -sfL $B/$f -o $(basename $f) || echo fail $f; done; ls -la; curl -s "https://api.github.com/repos/lcreteig/AB-tDCS/git/trees/0afabfbe0e078c357c4538c9b9f8dc3780ad12d0?recursive=1" | python -c "import json,sys;[print(x['path'],x.get('size')) for x in json.load(sys.stdin)['tree'] if x['type']=='blob' and not x['path'].startswith('docs')]" | head -120
curl -s https://api.osf.io/v2/nodes/y6hsf/ | head -c 1500; echo; curl -s https://api.osf.io/v2/nodes/y6hsf/files/osfstorage/ | python -c "import json,sys;[print(x['attributes']['kind'],x['attributes']['name'],x['attributes'].get('size'),x['attributes'].get('current_version'),x['attributes'].get('guid'),x['links'].get('download'),x['attributes']['extra'].get('hashes'),x['relationships'].get('files',{}).get('links',{})) for x in json.load(sys.stdin)['data']]"; curl -s https://api.osf.io/v2/nodes/y6hsf/children/ | head -c 3000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && cat > s/osf.py <<'E'
import requests
def walk(u,p=""):
    while u:
        j=requests.get(u).json()
        for x in j["data"]:
            a=x["attributes"]
            if a["kind"]=="folder": walk(x["relationships"]["files"]["links"]["related"]["href"],p+a["name"]+"/")
            else: print(p+a["name"],a["size"],"v",a["current_version"],a["date_modified"],x["links"]["download"],a["extra"]["hashes"]["sha256"][:64])
        u=j["links"].get("next")
walk("https://api.osf.io/v2/nodes/rju7f/files/osfstorage/")
E
python s/osf.py > osf.out; wc -l osf.out; head -30 osf.out; grep -v 'txt.*txt' osf.out | head; curl -sfL https://raw.githubusercontent.com/lcreteig/AB-tDCS/0afabfbe0e078c357c4538c9b9f8dc3780ad12d0/src/func/load_data.Rmd -o repo/load_data.Rmd; cat repo/load_data.Rmd repo/behavioral_analysis.R; curl -sL https://osf.io/v7nux/download | head -120
```

**Agent calls Bash**

````bash
cd $TMPDIR/repo; sed -n '/```{r/,/```/p' AB-tDCS_paper.Rmd | head -900; cat mainTask.sce | tail -170
````

Result: the fetched text is not kept.

````
```{r setup, results='hide', message=FALSE, warning=FALSE}
#Setup
library(knitr) # rmarkdown output
library(papaja) # APA formatted manuscripts
library(here) # (relative) file paths
library(ggm) # partial correlations
library(psychometric) # confidence intervals for (partial) correlations
library(pwr) # power analysis
library(TOSTER) # equivalence tests
library(predictionInterval) # prediction intervals
library(metafor) # meta-analysis
library(afex) # analysis of factorial experiments (repeated measures anova)
library(tidyverse)  # importing, transforming, and visualizing data frames
library(cowplot) # themes and placement of graphs (installed from github)
library(kableExtra) # complex tables

# These are not used here, but in other notebooks, so load for referencing purposes
library(BayesFactor) # Bayesian statistics
library(broom) # transform model output into a data frame
library(emmeans) # post-hoc tests / contrasts
[... 575 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && (curl -sL https://osf.io/v7nux/download -o repo/jeffreys.R; grep -n "repBfR0\|posteriorRho\|function" repo/jeffreys.R; grep -n -A45 "^repBfR0" repo/jeffreys.R; grep -n -A25 "^.*posteriorRho *<-" repo/jeffreys.R | head -60; grep -n -A40 "^repPosteriorRho" repo/jeffreys.R | head -60)
cat > s/parse.py <<'E'
import json,os,io,re,collections,pandas as pd,numpy as np
T=os.environ["TMPDIR"]
txt=json.load(open(T+"/ev.json"))
fs={x["filename"]:x for x in json.load(open(T+"/snap.json"))["data"]["snapshot"]["files"]}
rows=[];odd=[]
allv=collections.Counter()
for n,t in txt.items():
    if "events" not in n: continue
    m=re.search(r"sub-(\d+)_ses-(anodal|cathodal)(pre|tDCS|post)",n)
    d=pd.read_csv(io.StringIO(t),sep="\t")
    s=d[d.type=="STATUS"]; v=(s.value-61440).round().astype(int).to_numpy(); on=s.onset.to_numpy()
    allv.update(v.tolist())
    # trial = from stream onset to next stream onset
    st=np.flatnonzero((v==23)|(v==28))
    cnt=collections.Counter()
    for i,a in enumerate(st):
        b=st[i+1] if i+1<len(st) else len(v)
        w=v[a:b]; t1=[x for x in w if x in(60,61)]; t2=[x for x in w if x in(70,71)]
        ok=len(t1)==1 and len(t2)==1
        if not ok: odd.append((m[0],i,len(st),w.tolist()))
        rows.append(dict(sub=int(m[1]),stim=m[2],block=m[3],lag=int(v[a]-20),i=i,T1=t1[0]-60 if t1 else np.nan,T2=t2[0]-70 if t2 else np.nan,ok=ok,on=on[a]))
    n70=((v==70)|(v==71)).sum()
    if n70!=len(st): print("mismatch",m[0],len(st),n70,((v==60)|(v==61)).sum(), v[:12], v[-12:])
print(allv); print(len(odd)); [print(o) for o in odd[:60]]
r=pd.DataFrame(rows); r.to_pickle(T+"/tr.pkl")
print(r.groupby(["sub","stim","block"]).size().describe())
dup=collections.Counter(fs[n]["id"] for n in fs if n.endswith("events.tsv"));print([k for k,c in dup.items() if c>1])
E
python s/parse.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 125,200p $TMPDIR/repo/jeffreys.R; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a3830a26-7bdd-42bf-8403-9ef3cb12887c/tool-results/b4yuchx5g.txt; grep -n "mismatch\|Counter\|^\[" $F | cut -c1-300; tail -12 $F; grep "^('sub" $F | cut -c1-260 | head -60
```

```
<persisted-output>
Output too large (35.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a3830a26-7bdd-42bf-8403-9ef3cb12887c/tool-results/blonc2cur.txt

Preview (first 2KB):
# 	How to quantify the evidence for the absence of a correlation
# 		Manuscript submitted for publication.
#
###############################################################################
# 
# TODOTODO: check code for robustness.

estimationPosteriorU <- function(rho, n, r, alpha=1){
	dataTerm <- (1-rho^2)^((n-1)/2)/((1-rho*r)^((2*n-3)/2))*priorRho(rho, alpha)
	hyperTerm <- Re(hypergeo(1/2, 1/2, (2*n-1)/2, 1/2+1/2*r*rho))
	myResult <- dataTerm*hyperTerm
	return(myResult)
}

estimationPosteriorNormalisationConstant <- function(n, r, alpha=1){
	# The normalisation constant for the replication Bayes factor
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 176,196p $TMPDIR/repo/jeffreys.R; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a3830a26-7bdd-42bf-8403-9ef3cb12887c/tool-results/b4yuchx5g.txt; grep  "mismatch\|Counter" $F | cut -c1-400|head -40; tail -11 $F | cut -c1-300; grep "^('sub" $F | cut -c1-200 | awk '{print $1}' | sort | uniq -c; grep "^('sub" $F | cut -c1-220 | head -20
```

```
repPosteriorU <- function(rho, nOri, rOri, nRep, rRep){
	# Unnormalised posterior for the replication Bayes factor
	dataTerm <- (1-rho^2)^((nOri+nRep-2)/2)/((1-rho*rRep)^((2*nRep-3)/2)*(1-rho*rOri)^((2*nOri-3)/2))
	hyperTerm <- Re(hypergeo(1/2, 1/2, (2*nOri-1)/2, 1/2+1/2*rOri*rho))
	myResult <- dataTerm*hyperTerm
	return(myResult)
}

repPosteriorNormalisationConstant <- function(nOri, rOri, nRep, rRep){
	# The normalisation constant for the replication Bayes factor
	integrand <- function(x){repPosteriorU(x, nOri, rOri, nRep, rRep)}
	myResult <- integrate(integrand, -1, 1)$value
	return(myResult)
}

repPosterior <- function(rho, nOri, rOri, nRep, rRep){
	normalisationConstant <- repPosteriorNormalisationConstant(nOri, rOri, nRep, rRep)
	myResult <- 1/normalisationConstant*repPosteriorU(rho, nOri, rOri, nRep, rRep)
	return(myResult)
}
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && grep "Counter" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a3830a26-7bdd-42bf-8403-9ef3cb12887c/tool-results/b4yuchx5g.txt | cut -c1-600
cat > s/osfget.py <<'E'
import requests,os,json,re,time
from concurrent.futures import ThreadPoolExecutor
L=[l.split() for l in open("osf.out")]
want=[(l[0],[x for x in l if x.startswith("https")][0]) for l in L if re.search(r"/AB_S\d+.*txt$",l[0]) or l[0].count("/")==1]
def g(a):
    for k in range(6):
        r=requests.get(a[1],timeout=60)
        if r.ok: return a[0],r.text
        time.sleep(3*(k+1))
    return a[0],None
t=time.time()
with ThreadPoolExecutor(8) as ex: d=dict(ex.map(g,want))
print(len(d),[k for k,v in d.items() if v is None],time.time()-t)
json.dump(d,open("osf.json","w"))
print(d["data/README.md"]);print(d["data/subject_info.csv"][:1200]);print(d["data/tDCS_AE.csv"][:1500]);print(d["data/AB-tDCS_study1.txt"][:1500]);print(d["data/S01/AB_S01_1B_pre.txt"][:400])
E
cat > s/bdf.py <<'E'
import json,os,requests,numpy as np,time
from concurrent.futures import ThreadPoolExecutor
fs={x["filename"]:x for x in json.load(open("snap.json"))["data"]["snapshot"]["files"]}
f=fs["sourcedata/S07/S07_2D_post.bdf"];u=f["urls"][0]
S=requests.Session()
def rng(a,b):
    for k in range(5):
        r=S.get(u,headers={"Range":f"bytes={a}-{b-1}"},timeout=60)
        if r.status_code==206: return r.content
    raise IOError(r.status_code)
h=rng(0,256);hb=int(h[184:192]);nr=int(h[236:244]);dur=float(h[244:252]);ns=int(h[252:256])
hh=rng(256,hb);lab=[hh[i*16:(i+1)*16].decode().strip() for i in range(ns)]
sp=[int(hh[ns*216+i*8:ns*216+(i+1)*8]) for i in range(ns)]
print(f["size"],hb,nr,dur,ns,lab[-3:],set(sp),h[168:184])
rs=3*sum(sp);si=lab.index("Status");off=3*sum(sp[:si]);print("expected",hb+nr*rs, "records in file",(f["size"]-hb)/rs)
nrec=(f["size"]-hb)//rs
t=time.time()
with ThreadPoolExecutor(16) as ex: parts=list(ex.map(lambda i:rng(hb+i*rs+off,hb+i*rs+off+3*sp[si]),range(nrec)))
print(time.time()-t)
b=np.frombuffer(b"".join(parts),np.uint8).reshape(-1,3).astype(int);v=b[:,0]
low=b[:,0]+256*b[:,1]
ch=np.flatnonzero(np.diff(low)!=0)+1
print(len(ch),low[ch][:40]);np.save("bdf07.npy",np.c_[ch,low[ch]])
import collections;print(collections.Counter(v[ch].tolist()))
E
(python s/osfget.py > osfget.out 2>&1 &  python s/bdf.py > bdf.out 2>&1; wait); cat osfget.out bdf.out
```

```
Counter({10: 50921, 31: 50920, 32: 50920, 40: 50920, 50: 50891, 61: 40590, 23: 33934, 71: 27458, 70: 23204, 28: 16986, 60: 10186, 254: 1439, 0: 261, 1024: 11, 2048: 3, 4: 1, 63: 1, 16: 1})
293 ['data/S28/AB_S28_1I_post.txt', 'data/S30/AB_S30_2D_pre.txt', 'data/S40/AB_S40_2I_post.txt', 'data/S48/AB_S48_1D_post.txt'] 236.8410575389862
# Study 2

## Task data (individual subjects)

Data for each participant are in a separate folder, named with their subject ID (e.g. "S01", "S47").

### Task performance data

Each folder should contain multiple `.txt` files, named in the following way: "AB_`SUBJECTID`\_`SESSION` `POLARITY`_`BLOCK`.txt", where:

* `SUBJECTID` is the same as the folder name (e.g. "S01", "S47")
* `SESSION` is either _1_ (first session) or _2_ (second session)
* `POLARITY` is the code for which tDCS polarity was received during this session (_anodal_ or _cathodal_). See `doc/tDCS_blinding.md` for the key.
* `BLOCK` is whether the data is from the block before tDCS (_pre_), during tDCS (_tDCS_) or after tDCS (_post_).

Each file contains a table with the following columns:

* __totalTrial__: trial number
[... 174 more lines not kept]
```

**Agent**

The sub-07 block can be read from its BDF status channel in about 3 s. Fetching the OSF logs was slow because of rate limits, so I'm retrying the four that failed and then comparing trial by trial.

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && cat > s/fix.py <<'E'
import json,requests,time,re
d=json.load(open("osf.json"));L=[l.split() for l in open("osf.out")]
u={l[0]:[x for x in l if x.startswith("https")][0] for l in L}
for k in [k for k,v in d.items() if v is None]:
    r=requests.get(u[k],timeout=30); print(k,r.status_code,r.headers.get("Retry-After"),r.elapsed)
    if r.ok:d[k]=r.text
json.dump(d,open("osf.json","w"))
E
python s/fix.py
cat > s/cmp.py <<'E'
import json,io,re,pandas as pd,numpy as np
d=json.load(open("osf.json"));r=pd.read_pickle("tr.pkl")
# sub07
b=np.load("bdf07.npy");v=[x-61440 for _,x in b if x!=61440];v=np.array(v)
st=np.flatnonzero((v==23)|(v==28));rows=[]
for i,a in enumerate(st):
    w=v[a:st[i+1] if i+1<len(st) else len(v)];t1=[x for x in w if x in(60,61)];t2=[x for x in w if x in(70,71)]
    rows.append(dict(sub=7,stim="cathodal",block="post",lag=v[a]-20,i=i,T1=t1[0]-60 if t1 else np.nan,T2=t2[0]-70 if t2 else np.nan,ok=len(t1)==1 and len(t2)==1))
print("sub07",len(rows),sum(not x["ok"] for x in rows))
r=pd.concat([r,pd.DataFrame(rows)]);r.to_pickle("tr2.pkl")
o={}
for k,t in sorted(d.items()):
    m=re.search(r"AB_S(\d+)_(\d)([BDI])_(pre|tDCS|post)(\d*)\.txt",k)
    if not m or t is None: continue
    s=int(m[1]);an="B" if s<=21 else "D";x=pd.read_csv(io.StringIO(t),sep="\t")
    o.setdefault((s,"anodal" if m[3]==an else "cathodal",m[4]),[]).append((k,x))
print("multi",[ (k,[(a,len(b)) for a,b in v]) for k,v in o.items() if len(v)>1])
g={k:x for k,x in r.groupby(["sub","stim","block"])}
print("only events",sorted(set(g)-set(o)),"only osf",sorted(set(o)-set(g)))
import difflib
n=0;res=[]
for k in sorted(set(g)&set(o)):
    e=g[k].reset_index(drop=True);x=pd.concat([b for _,b in o[k]],ignore_index=True)
    c=e[e.T1.notna()&e.T2.notna()]
    same=len(c)==len(x) and (c.lag.to_numpy()==x.lag.to_numpy()).all() and (c["T1"].to_numpy()==x.T1acc).all() and (c["T2"].to_numpy()==x.T2acc).all()
    if same: n+=1;continue
    A=[f"{a}{int(b) if b==b else '?'}{int(q) if q==q else '?'}" for a,b,q in zip(e.lag,e["T1"],e["T2"])];B=[f"{a}{b}{q}" for a,b,q in zip(x.lag,x.T1acc,x.T2acc)]
    ops=[(t,i1,i2,j1,j2,A[i1:i2][:3],B[j1:j2][:3]) for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes() if t!="equal"]
    res.append((k,len(e),len(c),len(x),ops))
print("identical",n,"differ",len(res))
for q in res: print(q[:4],len(q[4]),str(q[4][:5])[:260])
E
python s/cmp.py
```

```
data/S28/AB_S28_1I_post.txt 429 None 0:00:00.032109
data/S30/AB_S30_2D_pre.txt 429 None 0:00:00.025457
data/S40/AB_S40_2I_post.txt 429 None 0:00:00.019331
data/S48/AB_S48_1D_post.txt 429 None 0:00:00.239404
sub07 224 1
multi [((2, 'anodal', 'tDCS'), [('data/S02/AB_S02_2B_tDCS.txt', 162), ('data/S02/AB_S02_2B_tDCS2.txt', 34)]), ((3, 'cathodal', 'pre'), [('data/S03/AB_S03_1D_pre.txt', 56), ('data/S03/AB_S03_1D_pre2.txt', 107)]), ((3, 'cathodal', 'tDCS'), [('data/S03/AB_S03_1D_tDCS.txt', 45), ('data/S03/AB_S03_1D_tDCS2.txt', 41), ('data/S03/AB_S03_1D_tDCS3.txt', 92)]), ((9, 'anodal', 'pre'), [('data/S09/AB_S09_2B_pre.txt', 0), ('data/S09/AB_S09_2B_pre1.txt', 234)]), ((9, 'anodal', 'tDCS'), [('data/S09/AB_S09_2B_tDCS.txt', 148), ('data/S09/AB_S09_2B_tDCS2.txt', 85)]), ((15, 'cathodal', 'tDCS'), [('data/S15/AB_S15_2D_tDCS.txt', 134), ('data/S15/AB_S15_2D_tDCS2.txt', 29)]), ((18, 'cathodal', 'tDCS'), [('data/S18/AB_S18_1D_tDCS.txt', 31), ('data/S18/AB_S18_1D_tDCS2.txt', 76), ('data/S18/AB_S18_1D_tDCS3.txt', 68), ('data/S18/AB_S18_1D_tDCS4.txt', 45)]), ((23, 'cathodal', 'post'), [('data/S23/AB_S23_2I_post.txt', 8), ('data/S23/AB_S23_2I_post1.txt', 221)]), ((27, 'cathodal', 'post'), [('data/S27/AB_S27_1I_post.txt', 202), ('data/S27/AB_S27_1I_post1.txt', 42)]), ((27, 'cathodal', 'pre'), [('data/S27/AB_S27_1I_pre.txt', 60), ('data/S27/AB_S27_1I_pre1.txt', 155)]), ((28, 'cathodal', 'tDCS'), [('data/S28/AB_S28_1I_tDCS.txt', 183), ('data/S28/AB_S28_1I_tDCS1.txt', 15)]), ((38, 'anodal', 'post'), [('data/S38/AB_S38_1D_post.txt', 54), ('data/S38/AB_S38_1D_post1.txt', 116)]), ((40, 'cathodal', 'tDCS'), [('data/S40/AB_S40_2I_tDCS.txt', 29), ('data/S40/AB_S40_2I_tDCS1.txt', 17), ('data/S40/AB_S40_2I_tDCS2.txt', 153)]), ((45, 'anodal', 'post'), [('data/S45/AB_S45_2D_post.txt', 100), ('data/S45/AB_S45_2D_post1.txt', 88), ('data/S45/AB_S45_2D_post2.txt', 41)]), ((46, 'anodal', 'tDCS'), [('data/S46/AB_S46_1D_tDCS.txt', 34), ('data/S46/AB_S46_1D_tDCS1.txt', 132)]), ((49, 'anodal', 'post'),
[... 218 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && cat > s/zip.py <<'E'
import requests,time,json
j=requests.get("https://api.osf.io/v2/nodes/rju7f/files/osfstorage/").json()
x=j["data"][0];print(x["id"],x["attributes"]["name"],x["links"].keys())
u=f"https://files.osf.io/v1/resources/rju7f/providers/osfstorage/{x['id']}/?zip="
t=time.time();n=0
r=requests.get(u,stream=True,timeout=60);print(r.status_code,r.headers)
buf=[]
for c in r.iter_content(1<<20):
    n+=len(c);buf.append(c)
    if time.time()-t>75:break
else: open("all.zip","wb").write(b"".join(buf));print("complete")
print(n/1e6,"MB",time.time()-t)
E
cat > s/stats.py <<'E'
import json,io,itertools,numpy as np,pandas as pd
from scipy import stats
EX=[3,25,29,31,38,43,46]
r=pd.read_pickle("tr2.pkl");r=r[~r["sub"].isin(EX)]
import requests
def order(s):
    first=dict(l.split("\t")[:2] for l in P.splitlines()[1:]);return first[f"sub-{s:02d}"]
fs={x["filename"]:x for x in json.load(open("snap.json"))["data"]["snapshot"]["files"]}
P=requests.get(fs["participants.tsv"]["urls"][0]).text
def cells(c):
    g=c.groupby(["sub","stim","block","lag"])
    o=g.agg(n=("T1","size"),T1=("T1","mean")).join(c[c["T1"]==1].groupby(["sub","stim","block","lag"]).agg(T2T1=("T2","mean"))).reset_index()
    o["order"]=o["sub"].map(order);return o
def anova(o,dv):
    lv={"block":["pre","tDCS","post"],"stim":["anodal","cathodal"],"lag":[3,8]}
    w=o.pivot(index="sub",columns=["block","stim","lag"],values=dv)
    Y=w[list(itertools.product(*lv.values()))].to_numpy();G=np.array([1. if order(s)=="anodal" else -1. for s in w.index])
    X=np.c_[np.ones(len(G)),G];n=len(G)
    C={"block":np.linalg.qr(np.c_[np.ones(3),np.eye(3)[:,:2]])[0][:,1:],"stim":np.array([[1],[-1]])/2**.5,"lag":np.array([[1],[-1]])/2**.5}
    I=lambda k:np.ones((k,1))/k**.5
    out={};sse_all=0
    for k in range(4):
        for f in itertools.combinations(["block","stim","lag"],k):
            M=np.ones((1,1))
            for name in lv: M=np.kron(M,C[name] if name in f else I(len(lv[name])))
            Z=Y@M;B,*_=np.linalg.lstsq(X,Z,rcond=None);E=Z-X@B;S=E.T@E;sse=np.trace(S);sse_all+=sse
            q=M.shape[1];eps=np.trace(S)**2/(q*np.sum(S*S));V=np.linalg.inv(X.T@X)
            for j,p in((0,""),(1,"order")):
                if k==0 and j==0: continue
                ss=float(B[j]@B[j]/V[j,j]);out[":".join(([p] if p else [])+list(f))]=(ss,sse,q,eps)
    rows=[]
    for t,(ss,sse,q,eps) in out.items():
        F=ss/q/(sse/(q*(n-2)));rows.append((t,F,q*eps,q*eps*(n-2),stats.f.sf(F,q*eps,q*eps*(n-2)),ss/(ss+sse_all)))
    return pd.DataFrame(rows,columns="term F df1 df2 p ges".split()).set_index("term")
def pc(d):
    a,c,z=d.T;R=np.corrcoef(d.T);r=(R[0,1]-R[0,2]*R[1,2])/np.sqrt((1-R[0,2]**2)*(1-R[1,2]**2))
    n=len(d);t=r*np.sqrt((n-3)/(1-r*r));return r,2*stats.t.sf(abs(t),n-3)
def change(o,dv="T2T1",s=3,l=8):
    w=o.pivot(index=["sub","stim","block"],columns="lag",values=dv);m=(w[l]-w[s]).unstack("block")
    return {b:(m[b]-m["pre"]).unstack("stim") for b in("tDCS","post")}
if __name__=="__main__":
    c=r[r["T1"].notna()&r["T2"].notna()];o=cells(c)
    print(o.n.isna().sum(),len(o),o.drop_duplicates("sub").order.value_counts().to_dict())
    print(o.groupby("lag").n.describe())
    print(r.groupby(["sub","stim","block","lag"]).size().groupby("lag").agg(["mean","std","min","max"]))
    print(o.groupby(["order","stim","block","lag"]).T2T1.agg(["mean","std"]).unstack(["order","stim"]).round(3).to_string())
    pd.options.display.width=200
    for dv in("T2T1","T1"): print(dv);print(anova(o,dv).round(4).to_string())
    print("T1 mean",o["T1"].mean(),o.groupby("lag").T1.mean().to_dict(),o.groupby("block").T1.mean().to_dict())
    for b,x in change(o).items():
        z=np.array([order(s)=="anodal" for s in x.index],float);print(b,pc(np.c_[x[["anodal","cathodal"]],z]),x.std().to_dict(),(x.max()-x.min()).to_dict())
E
(timeout 100 python s/zip.py > zip.out 2>&1 & python s/stats.py > stats.out 2>&1; wait); cat zip.out stats.out; date -u
```

```
5c98eac9e0a7de0019929c5d data dict_keys(['info', 'move', 'upload', 'delete', 'new_folder', 'self'])
200 {'Date': 'Thu, 31 Dec 2026 02:54:03 GMT', 'Content-Type': 'application/zip', 'Transfer-Encoding': 'chunked', 'Connection': 'keep-alive', 'X-Waterbutler-Request-Id': '7d3e71d0-5def-4a52-ac3e-1385328271e4', 'Content-Disposition': 'attachment; filename="rju7f-osfstorage-data-archive.zip"; filename*=UTF-8\'\'rju7f-osfstorage-data-archive.zip', 'Cache-Control': 'no-cache, no-store, max-age=0, must-revalidate', 'Expires': '-1', 'Pragma': 'no-cache'}
4.005874 MB 76.3200101852417
0 480 {'cathodal': 22, 'anodal': 18}
     count        mean        std   min     25%    50%     75%    max
lag                                                                  
3    240.0  129.625000  17.476374  78.0  118.75  130.0  143.00  162.0
8    240.0   64.979167   8.714173  39.0   60.00   65.0   71.25   86.0
           mean        std  min  max
lag                                 
3    130.429167  17.562417   78  164
8     65.316667   8.786623   39   87
            mean                               std                           
order     anodal          cathodal          anodal          cathodal         
stim      anodal cathodal   anodal cathodal anodal cathodal   anodal cathodal
block lag                                                                    
post  3    0.438    0.452    0.453    0.448  0.171    0.159    0.190    0.165
      8    0.783    0.825    0.840    0.848  0.119    0.098    0.146    0.119
pre   3    0.396    0.485    0.470    0.422  0.149    0.168    0.213    0.169
      8    0.825    0.819    0.854    0.855  0.120    0.095    0.125    0.087
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && cat > s/rep.py <<'E'
import json,io,sys,numpy as np,pandas as pd
from scipy import stats,optimize,integrate,special
sys.path.insert(0,"s");import stats as _;import importlib.util
sp=importlib.util.spec_from_file_location("st","s/stats.py");S=importlib.util.module_from_spec(sp);sp.loader.exec_module(S)
d=json.load(open("osf.json"));s1=pd.read_csv(io.StringIO(d["data/AB-tDCS_study1.txt"]),sep="\t",decimal=",");print(s1.shape,s1.First_Session.value_counts().to_dict(),s1.fileno.head(3).tolist(),s1.fileno.is_unique)
def s1cells():
    R=[]
    for b,B in dict(v="pre",t="tDCS",n="post").items():
        for t,St in dict(b="anodal",d="cathodal").items():
            for l in(2,4,10): R.append(pd.DataFrame(dict(sub=s1.fileno,first=s1.First_Session,stim=St,block=B,lag=l,T2T1=s1[f"{b}{t}_NB_{l}_NP"],T1=s1[f"{b}{t}_T1_{l}_NP"])))
    return pd.concat(R)
a=s1cells();z1=s1.set_index("fileno").First_Session.astype(float)
def r_of(o,z,s,l,b="tDCS"):
    x=S.change(o,s=s,l=l)[b];return S.pc(np.c_[x[["anodal","cathodal"]],z.loc[x.index]]),x
(r1,p1),x1=r_of(a,z1,2,10)
w=a.pivot_table(index=["sub","stim","block"],columns="lag",values="T2T1");w[3]=(w[2]+w[4])/2
a3=w[[3,10]].stack().rename("T2T1").reset_index()
_,x3=r_of(a3,z1,3,10)
def ci(r,n,l=.95): q=stats.norm.ppf(.5+l/2)/np.sqrt(n-3);return np.tanh(np.arctanh(r)-q),np.tanh(np.arctanh(r)+q)
def r33(n):
    t=stats.t.isf(.025,n-2);rc=np.sqrt(t*t/(t*t+n-2));f=lambda r:stats.norm.cdf((np.arctanh(r)+r/2/(n-1)-np.arctanh(rc))*np.sqrt(n-3))+stats.norm.cdf((-np.arctanh(r)-r/2/(n-1)-np.arctanh(rc))*np.sqrt(n-3))-.33
    return optimize.brentq(f,1e-6,.99)
def bf(n1,r1,n2,r2):
    h=lambda x:special.hyp2f1(.5,.5,(2*n1-1)/2,.5+.5*r1*x)
    pr=lambda x:(1-x*x)**((n1-1)/2)/(1-x*r1)**((2*n1-3)/2)*.5*h(x)
    po=lambda x:(1-x*x)**((n1+n2-2)/2)/((1-x*r2)**((2*n2-3)/2)*(1-x*r1)**((2*n1-3)/2))*h(x)
    return (po(0)/integrate.quad(po,-1,1)[0])/(pr(0)/integrate.quad(pr,-1,1)[0])
def all_(r2,n1,n2,rp=None):
    q=r33(n1);l1,u1=ci(r1,n1);l2,u2=ci(r1,n2)
    ze=np.average(np.arctanh([r1,r2]),weights=[n1-3,n2-3]);se=(n1+n2-6)**-.5
    return dict(ci2=ci(r2,n2),r33=q,pinf=stats.norm.sf((np.arctanh(r2)+np.arctanh(q))*np.sqrt(n2-3)),ci90=ci(r2,n2,.9),PI=(r1-np.hypot(r1-l1,u2-r1),r1+np.hypot(u1-r1,r1-l2)),BF=bf(n1,r1,n2,r2),meta=(np.tanh(ze),np.tanh(ze-1.96*se),np.tanh(ze+1.96*se),2*stats.norm.sf(abs(ze)/se)))
print("study1",r1,p1,ci(r1,33))
print("lag3 s1",r_of(a3,z1,3,10)[0],"means",a3[a3.lag==3].T2T1.agg(["mean","std"]).tolist(),a3.T2T1.agg(["mean","std"]).tolist(),a3[a3.lag==10].T2T1.mean(),"sd",x1.std().to_dict(),x3.std().to_dict(),(x3.max()-x3.min()).to_dict())
E0=pd.read_pickle("tr2.pkl");E0=E0[~E0["sub"].isin(S.EX)]
def study2(e,name):
    o=S.cells(e);z=pd.Series({s:1. if S.order(s)=="anodal" else 2. for s in o["sub"].unique()})
    (r2,p2),x2=r_of(o,z,3,8);(rp,_),_x=r_of(o,z,3,8,"post")
    c=pd.concat([x2,x3]);zz=pd.concat([z,z1]);R,P=S.pc(np.c_[c[["anodal","cathodal"]],zz.loc[c.index] if c.index.is_unique else np.r_[z.loc[x2.index],z1.loc[x3.index]]])
    print("\n##",name,"r",r2,p2,"post",rp,_,"pooled",R,P,ci(R,73),"T2T1 means",o[o.lag==3].T2T1.agg(["mean","std"]).tolist(),o.T2T1.agg(["mean","std"]).tolist());print(all_(r2,33,39));print(all_(r2,34,40))
    A=S.anova(o,"T2T1");print(A.loc["block:stim:lag"].round(4).to_dict(),A.loc["order:block:stim:lag"].round(4).to_dict())
study2(E0[E0["T1"].notna()&E0["T2"].notna()],"complete")
study2(E0[E0["T1"].notna()],"T1 known (T2 missing dropped by mean)")
e=E0.copy();e.loc[e["T2"].isna(),"T2"]=0;study2(e[e["T1"].notna()],"missing T2 as wrong")
# osf
import re
R=[]
for k,t in d.items():
    m=re.search(r"AB_S(\d+)_(\d)([BDI])_(pre|tDCS|post)(\d*)\.txt",k)
    if m and t: 
        s=int(m[1]);x=pd.read_csv(io.StringIO(t),sep="\t");R.append(pd.DataFrame(dict(sub=s,stim="anodal" if m[3]==("B" if s<=21 else "D") else "cathodal",block=m[4],lag=x.lag,T1=x.T1acc,T2=x.T2acc)))
O=pd.concat(R);O=O[~O["sub"].isin(S.EX+[14])]
c=E0[E0["T1"].notna()&E0["T2"].notna()]
key=lambda q:q["sub"].astype(str)+q.stim+q.block
miss=set(key(c))-set(key(O));print(miss)
study2(pd.concat([O,c[key(c).isin(miss)]]),"OSF")
sel=lambda q:(q["sub"]==39)&(q.stim=="anodal")&(q.block=="pre")
study2(pd.concat([c[~sel(c)],O[sel(O)]]),"dataset + sub39 from OSF")
ae=pd.read_csv(io.StringIO(d["data/tDCS_AE.csv"]),sep=";");print(ae.groupby("stimulation").size());print((ae.set_index("stimulation")[ae.columns[3:11]]>0).groupby(level=0).sum().T)
E
sed -i 's/^sys.path.*/import importlib.util/' s/rep.py
cat > s/bdf2.py <<'E'
import json,sys,requests,numpy as np,collections
from concurrent.futures import ThreadPoolExecutor
fs={x["filename"]:x for x in json.load(open("snap.json"))["data"]["snapshot"]["files"]}
def ev(name):
    f=fs[name];u=f["urls"][0];s=requests.Session()
    def rng(a,b):
        for k in range(5):
            r=s.get(u,headers={"Range":f"bytes={a}-{b-1}"},timeout=60)
            if r.status_code==206:return r.content
    h=rng(0,256);hb=int(h[184:192]);ns=int(h[252:256]);hh=rng(256,hb);lab=[hh[i*16:(i+1)*16].decode().strip() for i in range(ns)]
    sp=[int(hh[ns*216+i*8:ns*216+(i+1)*8]) for i in range(ns)];rs=3*sum(sp);si=lab.index("Status");off=3*sum(sp[:si]);n=(f["size"]-hb)//rs
    with ThreadPoolExecutor(12) as ex:b=np.frombuffer(b"".join(ex.map(lambda i:rng(hb+i*rs+off,hb+i*rs+off+3*sp[si]),range(n))),np.uint8).reshape(-1,3).astype(int)
    v=(b[:,0]+256*b[:,1])-61440;ch=np.flatnonzero(np.diff(v)!=0)+1;v=v[ch]
    print(name,"nrec hdr",h[236:244],"n",n,"start",h[168:184],"stream onsets",((v==23)|(v==28)).sum(),"first",[(round(int(c)/sp[si],1),int(x)) for c,x in zip(ch,v) if x][:5],"last",[(round(int(c)/sp[si],1),int(x)) for c,x in zip(ch,v) if x][-4:])
for n in sys.argv[1:]: ev(n)
print([n for n in fs if n.startswith("derivatives") or n.startswith("code")][:5],len(fs))
print([n for n in fs if "S39" in n or "S23" in n])
E
(python s/bdf2.py $(python - <<'E'
import json,re
fs=[x["filename"] for x in json.load(open("snap.json"))["data"]["snapshot"]["files"]]
print(*[n for n in fs if re.search(r"S39_\dD_pre.bdf|S23_\dI_tDCS.bdf",n)])
E
) > bdf2.out 2>&1 & python s/rep.py > rep.out 2>&1; wait); cat bdf2.out rep.out
```

```
sourcedata/S39/S39_2D_pre.bdf nrec hdr b'1211    ' n 1211 start b'26.04.1610.40.45' stream onsets 162 first [(1.0, 23), (1.4, 31), (1.7, 32), (2.4, 40), (3.4, 50)] last [(1206.5, 32), (1207.2, 40), (1208.2, 50), (1210.4, 61)]
sourcedata/S23/S23_2I_tDCS.bdf nrec hdr b'1223    ' n 1223 start b'15.03.1610.49.53' stream onsets 228 first [(24.4, 254), (25.9, 10), (27.4, 23), (27.8, 31), (28.1, 32)] last [(1220.2, 50), (1220.4, 61), (1222.4, 70), (1222.7, 10)]
['derivatives/README', 'derivatives/S01_1B_post_rejectedICs_2016-05-20_12-39-10.txt', 'derivatives/S01_1B_post_rejectedICs_2016-07-29_10-55-15.txt', 'derivatives/S01_1B_post_rejectedtrials_2016-05-18_15-47-44.txt', 'derivatives/S01_1B_pre_rejectedICs_2016-05-19_11-38-40.txt'] 3012
['sourcedata/S39/S39_1I_post.bdf', 'sourcedata/S39/S39_1I_pre.bdf', 'sourcedata/S39/S39_1I_tDCS.bdf', 'sourcedata/S39/S39_2D_post.bdf', 'sourcedata/S39/S39_2D_pre.bdf', 'sourcedata/S39/S39_2D_tDCS.bdf', 'sourcedata/S23/S23_1D_post.bdf', 'sourcedata/S23/S23_1D_pre.bdf', 'sourcedata/S23/S23_1D_tDCS.bdf', 'sourcedata/S23/S23_2I_post.bdf', 'sourcedata/S23/S23_2I_pre.bdf', 'sourcedata/S23/S23_2I_tDCS.bdf', 'derivatives/S23_1D_post_rejectedICs_2017-07-04_15-11-15.txt', 'derivatives/S23_1D_post_rejectedtrials_2016-07-18_23-22-44.txt', 'derivatives/S23_1D_pre_rejectedICs_2017-07-04_13-23-01.txt', 'derivatives/S23_1D_pre_rejectedtrials_2016-07-06_16-38-10.txt', 'derivatives/S23_1D_tDCS_rejectedICs_2017-07-04_13-42-24.txt', 'derivatives/S23_1D_tDCS_rejectedtrials_2016-07-18_22-58-12.txt', 'derivatives/S23_2I_post_rejectedICs_2017-07-04_16-23-16.txt', 'derivatives/S23_2I_post_rejectedtrials_2016-07-19_00-04-46.txt', 'derivatives/S23_2I_pre_rejectedICs_2017-07-04_15-31-33.txt', 'derivatives/S23_2I_pre_rejectedtrials_2016-07-18_23-33-27.txt', 'derivatives/S23_2I_tDCS_rejectedICs_2017-07-04_15-41-15.txt', 'derivatives/S23_2I_tDCS_rejectedtrials_2016-07-18_23-53-37.txt', 'derivatives/S39_1I_post_rejectedICs_2018-02-28_17-58-23.txt', 'derivatives/S39_1I_p
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && sed -i 's/T1=x.T1acc,T2=x.T2acc/T1=x.T1acc.astype(float),T2=x.T2acc.astype(float)/; s/^def study2(e,name):/def study2(e,name):\n    e=e.assign(T1=e["T1"].astype(float),T2=e["T2"].astype(float),lag=e["lag"].astype(int))/' s/rep.py && python s/rep.py | sed -n '/## OSF/,$p'
cat > s/meta.py <<'E'
import json,re,io,collections,numpy as np,pandas as pd,requests
fs={x["filename"]:x for x in json.load(open("snap.json"))["data"]["snapshot"]["files"]};txt=json.load(open("ev.json"))
f=[x for x in fs.values() if not x["directory"]]
c=collections.Counter(re.sub(r"_\d{4}-.*?(\.\w+)$",r"_DATE\1",re.sub(r"S\d+_\d\w_(post|pre|tDCS)","SX",x["filename"])) for x in f if x["filename"].startswith("derivatives"));print(c)
print(requests.get(fs["derivatives/README"]["urls"][0]).text)
print(sum(x["size"] for x in f if x["filename"].startswith("derivatives"))/1e9)
ids=collections.Counter(x["id"] for x in f if x["filename"].endswith((".eeg",".bdf","events.tsv",".vmrk")));print("dup",[k for k,v in ids.items() if v>1])
P=pd.read_csv(io.StringIO(requests.get(fs["participants.tsv"]["urls"][0]).text),sep="\t",na_values="n/a").set_index("participant_id")
EX=[3,25,29,31,38,43,46];p=P.drop([f"sub-{s:02d}" for s in EX]);print(p.gender.value_counts().to_dict(),p.age.describe(),p.age.std(ddof=0),p.age.isna().sum())
gap=[];bad=[]
for n,t in txt.items():
    if "sessions.tsv" in n:
        d=pd.read_csv(io.StringIO(t),sep="\t").dropna(how="all");s=d.session_id.iloc[0];sub=n.split("/")[0];d["pol"]=d.session_id.str.extract("(anodal|cathodal)")[0];d["b"]=d.session_id.str.replace("anodal|cathodal","",regex=True)
        d["t"]=pd.to_datetime(d.acq_time);f1=d[d.session_order==1].pol.unique()
        src=sorted({re.search(r"_(\d)(\w)_",k)[0] for k in fs if k.startswith(f"sourcedata/S{sub[4:]}/") and k.endswith("bdf")})
        an="B" if int(sub[4:])<=21 else "D"
        sf=[x for x in src if x[1]=="1"];okp=("anodal" if sf[0][2]==an else "cathodal")==P.tDCS_on_first_day[sub]
        w=d.pivot(index="session_order",columns="b",values="t");inorder=((w["pre"]<w["tDCS"])&((w["tDCS"]<w["post"])|w["post"].isna())).all()
        if len(f1)!=1 or f1[0]!=P.tDCS_on_first_day[sub] or not okp or not inorder or len(sf)!=1: bad.append((sub,f1,P.tDCS_on_first_day[sub],src,inorder,w.astype(str).values.tolist()))
        if len(w)==2: gap.append((sub,round((w["pre"][2]-w["pre"][1]).total_seconds()/86400,1)))
print("bad",bad);print(collections.Counter(g for _,g in gap).most_common(5),min(g for _,g in gap),max(g for _,g in gap),[g for g in gap if not 5<g[1]<10])
r=pd.read_pickle("tr2.pkl")
v=r.merge(P.tDCS_on_first_day.rename("o").reset_index().assign(sub=lambda d:d.participant_id.str[4:].astype(int)),on="sub")
x=v[(v.stim==v.o)&v["T1"].notna()&v["T2"].notna()].groupby("sub").T1.mean();print("first visit T1",x.sort_values().head(9).round(3).to_dict())
x=v[(v.stim==v.o)&(v.block=="pre")&v["T1"].notna()].groupby("sub").T1.mean();print("baseline only",x.sort_values().head(9).round(3).to_dict())
# timing
A=[];D=[]
for n,t in txt.items():
    if "events" not in n: continue
    d=pd.read_csv(io.StringIO(t),sep="\t");d=d[d.type=="STATUS"];q=(d.value-61440).to_numpy();on=d.onset.to_numpy()
    for l in(23,28):
        i=np.flatnonzero(q[:-2]==l);i=i[(q[i+1]==31)&(q[i+2]==32)];A.append((n,l,np.median(on[i+1]-on[i]),np.median(on[i+2]-on[i+1]),np.ptp(on[i+2]-on[i+1])))
    s=np.flatnonzero((q==23)|(q==28));D.append((n,(on[s[-1]]-on[s[0]])/60,(d["sample"].diff()/d.onset.diff()).median()))
A=pd.DataFrame(A,columns="n lag t1 soa range".split());print(A.groupby("lag")[["t1","soa","range"]].agg(["min","median","max"]).round(4).to_string())
D=pd.DataFrame(D,columns="n min fs".split());D["b"]=D.n.str.extract("(pre|tDCS|post)_task")[0];print(D.groupby("b")["min"].describe().round(2),D.fs.describe());print(D.sort_values("min").head(6).to_string())
E
python s/meta.py; date -u
```

```
## OSF r 0.023088725276544715 0.8890422202011465 post 0.08362549299330992 0.6127599530703797 pooled -0.17561600942039998 0.13724138783575568 (np.float64(-0.3899287993996544), np.float64(0.05674392050287274)) T2T1 means [0.4445047474681139, 0.17460417936697728] [0.636987440771151, 0.24239144431390067]
{'ci2': (np.float64(-0.2945742660184126), np.float64(0.33615691152155847)), 'r33': 0.26730348767131556, 'pinf': np.float64(0.03734997512509885), 'ci90': (np.float64(-0.2459048994126808), np.float64(0.2887803175679857)), 'PI': (np.float64(-0.8242974933864853), np.float64(-0.05200130425840077)), 'BF': np.float64(9.802744557506403), 'meta': (np.float64(-0.20225939795517864), np.float64(-0.4188912244800494), np.float64(0.03615634814752778), np.float64(0.09568626189671778))}
{'ci2': (np.float64(-0.29051007493562897), np.float64(0.3322087116702468)), 'r33': 0.26325472906377806, 'pinf': np.float64(0.03750567628028346), 'ci90': (np.float64(-0.2423972479771365), np.float64(0.28535770608976885)), 'PI': (np.float64(-0.8189688863435218), np.float64(-0.0581269796385282)), 'BF': np.float64(10.422631514373647), 'meta': (np.float64(-0.2029029735867596), np.float64(-0.4164944645706694), np.float64(0.0319157452452596), np.float64(0.0897483599867787))}
{'F': 2.791, 'df1': 1.7668, 'df2': 67.1372, 'p': 0.0749, 'ges': 0.0012} {'F': 7.2472, 'df1': 1.7668, 'df2': 67.1372, 'p': 0.0021, 'ges': 0.0032}

## dataset + sub39 from OSF r 0.07111022010418379 0.6670646797555579 post 0.08782077717598195 0.5949851765074343 pooled -0.15502393120540814 0.19033219077680183 (np.float64(-0.3718295598577206), np.float64(0.07781882701821444)) T2T1 means [0.4448732216984624, 0.17450361517487537] [0.6373350519767036, 0.2423572172345482]
{'ci2': (np.float64(-0.2500163189722606), np.float64(0.3781430692595092)), 'r33': 0.26730348767131556, 'pinf': np.float64(0.019173418836239298), 'ci90': (np.float64(-0.20017209482970424), np.float64(0.33226546292620246)), 'PI': (np.float64(-0.8242974933864853), np.float64(-0.052001
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && cat > s/dec.py <<'E'
import re,runpy,io,contextlib,collections,json,requests,numpy as np,pandas as pd
b=io.StringIO()
with contextlib.redirect_stdout(b): G=runpy.run_path("s/rep.py")
S,O,c,key,E0=[G[k] for k in("S","O","c","key","E0")]
O=pd.concat([O,c[key(c).isin(G["miss"])]])[["sub","stim","block","lag","T1","T2"]].astype({"T1":float,"T2":float,"lag":int})
oc=S.cells(c.assign(T1=c["T1"].astype(float),T2=c["T2"].astype(float),lag=c.lag.astype(int)));oo=S.cells(O)
def r(o):
    x=S.change(o)["tDCS"];z=np.array([S.order(s)=="anodal" for s in x.index],float);return S.pc(np.c_[x[["anodal","cathodal"]],z])[0]
base=r(oc);print("dataset",base,"osf",r(oo))
K=["sub","stim","block","lag"];oc=oc.set_index(K).sort_index();oo=oo.set_index(K).sort_index()
D=(oo.T2T1-oc.T2T1);print("cells changed",(D.abs()>1e-9).sum(),"max",D.abs().max());print(D.abs().sort_values(ascending=False).head(12))
out={}
for s in oc.index.unique("sub"):
    m=oc.copy();i=m.index.get_level_values("sub")==s;m.loc[i,"T2T1"]=oo.loc[i,"T2T1"];out[s]=r(m.reset_index())-base
o=pd.Series(out).sort_values(key=abs,ascending=False);print(o.head(10).round(4).to_dict(),"sum",o.sum())
fs={x["filename"]:x for x in json.load(open("snap.json"))["data"]["snapshot"]["files"]}
print(collections.Counter(k.split("/")[0] if not k.startswith("sub-") else "sub" for k in fs)); 
def h(n):
    q=requests.get(fs[n]["urls"][0],headers={"Range":"bytes=0-255"}).content;return n,q[168:184].decode()
for n in sorted(k for k in fs if re.search(r"S(04|22)_.*bdf",k)): print(h(n))
t=json.load(open("ev.json"));print(t["sub-04/sub-04_sessions.tsv"],t["sub-22/sub-22_sessions.tsv"])
E
python s/dec.py; grep -E "S22_2I|S04_1B" osf.out | awk '{print $1}'; for f in S04_1B_pre S22_2I_pre S22_2I_post S22_2I_tDCS; do u=$(grep "$f-mainTask" osf.out | grep -o 'https[^ ]*'); [ -n "$u" ] && echo $f && curl -sL -r 0-300 $u | head -3; done
```

```
dataset 0.07255535695444681 osf 0.02308872527654475
cells changed 160 max 0.030751034890597273
sub  stim      block  lag
39   anodal    pre    3      0.030751
45   cathodal  post   8      0.020207
39   cathodal  post   8      0.018776
34   anodal    post   8      0.018142
33   anodal    tDCS   8      0.016667
36   anodal    pre    8      0.016234
26   cathodal  tDCS   8      0.016162
5    anodal    post   8      0.014278
8    cathodal  tDCS   8      0.013636
40   cathodal  tDCS   3      0.013492
13   anodal    tDCS   8      0.013312
6    cathodal  tDCS   8      0.012324
Name: T2T1, dtype: float64
{15: -0.0105, 26: -0.0075, 9: -0.0072, 8: -0.0067, 5: -0.0051, 4: -0.0046, 32: -0.004, 13: -0.0028, 40: -0.0025, 6: -0.0023} sum -0.0491800193206896
Counter({'sub': 1672, 'derivatives': 1032, 'sourcedata': 269, 'code': 30, '.datalad': 2, 'CHANGES': 1, 'README': 1, 'dataset_description.json': 1, '.gitattributes': 1, 'participants.json': 1, 'participants.tsv': 1, 'task-attentionalblink_events.json': 1})
('sourcedata/S04/S04_1B_post.bdf', '24.02.1517.30.54')
('sourcedata/S04/S04_1B_pre.bdf', '24.02.1516.16.14')
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && cat > s/wb.py <<'E'
import requests,time,collections
from concurrent.futures import ThreadPoolExecutor
B="https://files.osf.io/v1/resources/rju7f/providers/osfstorage/"
S=requests.Session();t=time.time()
def js(p):
    r=S.get(B+p+"?meta=",timeout=30);st[r.status_code]+=1;return r.json().get("data",[]) if r.ok else []
st=collections.Counter()
top=js("");print([ (x["attributes"]["name"],x["attributes"]["path"],x["attributes"]["kind"]) for x in top][:5],time.time()-t)
sub=js(top[0]["attributes"]["path"].lstrip("/"));print(len(sub),sub[0]["attributes"].keys(),time.time()-t)
fold=[x["attributes"] for x in sub if x["attributes"]["kind"]=="folder"]
with ThreadPoolExecutor(6) as ex: L=[y["attributes"] for z in ex.map(lambda a:js(a["path"].lstrip("/")),fold) for y in z]
print(len(fold),len(L),st,time.time()-t)
ab=[a for a in L if a["name"].startswith("AB_")];print(len(ab),ab[0])
def g(a):
    r=S.get(B+a["path"].lstrip("/")+"?version=1",timeout=30);return r.status_code,len(r.content)==int(a["size"])
t=time.time()
with ThreadPoolExecutor(6) as ex: print(collections.Counter(ex.map(g,ab[:100])),time.time()-t)
E
timeout 80 python s/wb.py
```

```
[('data', '/5c98eac9e0a7de0019929c5d/', 'folder')] 0.21065306663513184
52 dict_keys(['extra', 'kind', 'name', 'path', 'provider', 'materialized', 'etag', 'resource', 'size', 'sizeInt']) 0.40979576110839844
48 679 Counter({200: 50}) 5.6130897998809814
289 {'extra': {'guid': None, 'version': 1, 'downloads': 6, 'checkout': None, 'latestVersionSeen': None, 'hashes': {'md5': 'a8d625d16610c98a7f4bd76466a5d165', 'sha256': 'eb8fc616e7a8f144c974547b38b5e5b4a974b5a996d03cc561a96daa539cbefa'}}, 'kind': 'file', 'name': 'AB_S48_1D_post.txt', 'path': '/5c98d3255a0cd3001cf41088', 'provider': 'osfstorage', 'materialized': '/data/S48/AB_S48_1D_post.txt', 'etag': 'd535752e6380244e867547e579d3e40f0689f7ff16937cb0b1f79ade878b94fb', 'contentType': 'application/octet-stream', 'modified': '2019-03-25T13:09:57.769585+00:00', 'modified_utc': '2019-03-25T13:09:57.769585+00:00', 'created_utc': '2019-03-25T13:09:57.769585+00:00', 'size': 4952, 'sizeInt': 4952, 'resource': 'rju7f'}
Counter({(200, True): 100}) 13.373568058013916
Shell cwd was reset to
```

**Agent**

OSF's file server works: all 289 behavioural logs load in about 40 s, pinned to version 1, so the whole notebook should run in about 2 minutes. I'll load the chart guidance, then write the entry.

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/7df1f7498e6feefb6f276325f5bcf11e/dataviz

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
sed -n 182,262p tools/entry.py; sed -n 475,506p tools/entry.py; sed -n 691,731p tools/entry.py; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s["properties"]["findings"])[:3500]);print(json.dumps(s["properties"].get("inputs")))
E
cat questions/README.md | head -30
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

[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz && grep -n -i "slot\|surface\|ink" references/palette.md | head -40
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
35:  --surface-1:      #191919;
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
130:deliberately distinct from the categorical slots so a status color never
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz && sed -n 52,60p references/palette.md; cd - >/dev/null
mkdir -p entries/reteig-2022 && cat > entries/reteig-2022/ab_tdcs.py <<'E'
"""Loading and measures for the attentional blink task in OPENNEURO:ds001810.

Reteig, Newman, Ridderinkhof & Slagter (2022), PLoS ONE, doi:10.1371/journal.pone.0262718.

The dataset holds EEG. Behaviour is in the event codes: each trial's lag (stream onset 23 or 28),
whether T1 was right (T2 question, 60 or 61) and whether T2 was right (post-response cross, 70 or
71), all shifted by 61440 (the dataset's README). Files are read into memory from the URLs that
OpenNeuro gives for the pinned snapshot. Nothing is written to disk.

Where the methods come from (M1 to M6 are in the head of claims/reteig-2022.yaml, which cites the
paper and its code, github.com/lcreteig/AB-tDCS at 0afabfbe0e078c357c4538c9b9f8dc3780ad12d0):

- Accuracy, `cells`: M1. A trial counts when both answers have a code, as the task program writes
  a line once both answers are given.
- `anova`: M2. Type III sums of squares, sum-to-zero contrasts, Greenhouse-Geisser correction,
  generalized eta squared with every factor manipulated (the afex defaults).
- `change_scores`, `partial_correlation`, `fisher_ci`: M3 and M4.
- `r_with_power`: the formula of pwr.r.test (R package pwr), two-sided.
- `inferiority_p`: the lower bound of TOSTr (R package TOSTER), Fisher z, one-sided.
- `prediction_interval`, `replication_bf0r`, `meta_analysis`: the claims prediction-interval,
  replication-bayes-factor and meta-analysis. The densities are those of osf.io/v7nux
  (estimationPosteriorU, repPosteriorU) with its default uniform prior.
- Polarity codes of the source files and OSF logs: B anodal and D cathodal up to S21, D anodal and
  I cathodal from S22 (sourcedata/README of the dataset).

Outside data come from the authors' OSF project (doi:10.17605/OSF.IO/Y6HSF, component rju7f), each
file at its version 1: the study 1 accuracies, the side effect questionnaire, and the task logs of
study 2, which serve only to check the event codes.
"""

from __future__ import annotations

import io
import itertools
import re
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
from scipy import integrate, optimize, special, stats

DATASET, VERSION = "ds001810", "1.1.0"
OSF = "https://files.osf.io/v1/resources/rju7f/providers/osfstorage/"
OFFSET = 61440
BLOCKS, STIMS, LAGS = ["pre", "tDCS", "post"], ["anodal", "cathodal"], [3, 8]
KEYS = ["sub", "stim", "block"]
_http = requests.Session()


def get(url: str, tries: int = 7, **kwargs) -> requests.Response:
    for attempt in range(tries):
        try:
            r = _http.get(url, timeout=60, **kwargs)
            if r.ok:
                return r
            problem = f"HTTP {r.status_code}"
        except requests.RequestException as error:
            problem = repr(error)
        time.sleep(min(2 ** attempt, 30))
    raise OSError(f"{url}: {problem}")


# --- the dataset --------------------------------------------------------------

def snapshot_files() -> dict[str, dict]:
    """Every file of the pinned snapshot, by name, with its size, id (checksum) and URL."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, VERSION))
    for attempt in range(6):
        try:
            r = _http.post("https://openneuro.org/crn/graphql", json={"query": query}, timeout=120)
            files = r.json()["data"]["snapshot"]["files"]
            return {f["filename"]: f for f in files if not f["directory"]}
        except (requests.RequestException, ValueError, KeyError, TypeError):
            time.sleep(2 ** attempt)
    raise OSError("the snapshot's file list could not be read")


def read_text(files: dict, names: list[str]) -> dict[str, str]:
    with ThreadPoolExecutor(8) as pool:
        return dict(zip(names, pool.map(lambda n: get(files[n]["urls"][0]).text, names)))


def table(text: str) -> pd.DataFrame:
    return pd.read_csv(io.StringIO(text), sep="\t", na_values="n/a").dropna(how="all")


def block_of(name: str) -> tuple[int, str, str]:
    m = re.search(r"sub-(\d+)_ses-(anodal|cathodal)(pre|tDCS|post)_", name)
    return int(m[1]), m[2], m[3]


def codes_of_tsv(text: str) -> tuple[np.ndarray, np.ndarray]:
    """Event codes with the 61440 offset removed, and their onsets in seconds."""
    d = table(text)
    d = d[d.type == "STATUS"]
    return (d.value - OFFSET).round().astype(int).to_numpy(), d.onset.to_numpy()


def bdf_codes(file: dict) -> tuple[np.ndarray, np.ndarray]:
    """Event codes and onsets from the Status channel of a BDF file, read by byte ranges."""
    url = file["urls"][0]

    def part(start, stop):
        return get(url, headers={"Range": f"bytes={start}-{stop - 1}"}).content

    head = part(0, 256)
    header_bytes, n_channels = int(head[184:192]), int(head[252:256])
    fields = part(256, header_bytes)
    labels = [fields[16 * i:16 * (i + 1)].decode().strip() for i in range(n_channels)]
    at = 216 * n_channels
    n_samples = [int(fields[at + 8 * i:at + 8 * (i + 1)]) for i in range(n_channels)]
    status = labels.index("Status")
    record, before, wanted = 3 * sum(n_samples), 3 * sum(n_samples[:status]), 3 * n_samples[status]
    n_records = (file["size"] - header_bytes) // record
    starts = [header_bytes + i * record + before for i in range(n_records)]
    with ThreadPoolExecutor(12) as pool:
        raw = b"".join(pool.map(lambda s: part(s, s + wanted), starts))
    b = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(int)
    code = b[:, 0] + 256 * b[:, 1] - OFFSET
    change = np.flatnonzero(np.diff(code)) + 1
    change = change[code[change] != 0]
    return code[change], change / (n_samples[status] / float(head[244:252]))


def bdf_start(file: dict) -> pd.Timestamp:
    head = get(file["urls"][0], headers={"Range": "bytes=0-255"}).content
    return pd.to_datetime(head[168:184].decode(), format="%d.%m.%y%H.%M.%S")


def trials(codes: np.ndarray, onsets: np.ndarray, block: tuple[int, str, str]) -> pd.DataFrame:
    """One row per letter stream: its lag, and T1 and T2 correct (missing when there is no code)."""
    start = np.flatnonzero(np.isin(codes, [23, 28]))
    rows = []
    for i, (a, b) in enumerate(zip(start, np.r_[start[1:], len(codes)])):
        window = codes[a:b]
        t1, t2 = window[np.isin(window, [60, 61])], window[np.isin(window, [70, 71])]
        assert len(t1) <= 1 and len(t2) <= 1, "more than one answer code in a trial"
        rows.append((*block, i, int(codes[a]) - 20, t1[0] - 60 if len(t1) else np.nan,
                     t2[0] - 70 if len(t2) else np.nan, onsets[a], i == len(start) - 1))
    return pd.DataFrame(rows, columns=[*KEYS, "trial", "lag", "T1", "T2", "onset", "last"])


def complete(t: pd.DataFrame) -> pd.DataFrame:
    return t[t["T1"].notna() & t["T2"].notna()]


# --- the authors' OSF project ---------------------------------------------------

def osf_listing() -> dict[str, dict]:
    """The files of the OSF component, by path, with sha256 and version."""
    def listing(path):
        return [x["attributes"] for x in get(OSF + path.lstrip("/") + "?meta=").json()["data"]]

    top = [a for a in listing("") if a["name"] == "data"][0]
    items = listing(top["path"])
    folders = [a["path"] for a in items if a["kind"] == "folder"]
    with ThreadPoolExecutor(6) as pool:
        items += [a for part in pool.map(listing, folders) for a in part]
    return {a["materialized"]: a for a in items if a["kind"] == "file"}


def osf_text(item: dict) -> str:
    return get(OSF + item["path"].lstrip("/") + "?version=1").text


def osf_logs(listing: dict, subjects) -> pd.DataFrame:
    """The task logs of study 2. Files of one block are joined, as the paper's loader does."""
    found = []
    for path, item in sorted(listing.items()):
        m = re.search(r"/AB_S(\d+)_\d([BDI])_(pre|tDCS|post)\d*\.txt$", path)
        if m and int(m[1]) in subjects:
            anodal = "B" if int(m[1]) <= 21 else "D"
            found.append(((int(m[1]), "anodal" if m[2] == anodal else "cathodal", m[3]), item))
    with ThreadPoolExecutor(6) as pool:
        texts = list(pool.map(lambda f: osf_text(f[1]), found))
    parts = []
    for (block, _), text in zip(found, texts):
        d = pd.read_csv(io.StringIO(text), sep="\t")
        if len(d):
            parts.append(pd.DataFrame({"sub": block[0], "stim": block[1], "block": block[2],
                                       "lag": d.lag.astype(int), "T1": d.T1acc.astype(float),
                                       "T2": d.T2acc.astype(float)}))
    return pd.concat(parts, ignore_index=True)


def study1_cells(text: str) -> tuple[pd.DataFrame, pd.Series]:
    """Study 1, T2|T1 accuracy per cell on trials without a prime, and the session order (1 or 2)."""
    d = pd.read_csv(io.StringIO(text), sep="\t", decimal=",").set_index("fileno")
    parts = [pd.DataFrame({"sub": d.index, "stim": stim, "block": block, "lag": lag,
                           "T2T1": d[f"{b}{s}_NB_{lag}_NP"].to_numpy()})
             for b, block in zip("vtn", BLOCKS) for s, stim in zip("bd", STIMS) for lag in (2, 4, 10)]
    return pd.concat(parts, ignore_index=True), d.First_Session.astype(float)


def with_lag3(cells1: pd.DataFrame) -> pd.DataFrame:
    """M6: study 1 with lag 3 as the mean of lags 2 and 4, and lag 10."""
    w = cells1.pivot(index=KEYS, columns="lag", values="T2T1")
    w[3] = (w[2] + w[4]) / 2
    return w[[3, 10]].stack().rename("T2T1").reset_index()


# --- measures -------------------------------------------------------------------

def cells(t: pd.DataFrame) -> pd.DataFrame:
    """M1: trials, T1 accuracy and T2|T1 accuracy per participant, stimulation, block and lag."""
    by = [*KEYS, "lag"]
    out = t.groupby(by).agg(n=("T1", "size"), T1=("T1", "mean"))
    out["T2T1"] = t[t["T1"] == 1].groupby(by)["T2"].mean()
    return out.reset_index()


def anova(c: pd.DataFrame, order: pd.Series, dv: str) -> pd.DataFrame:
    """M2. `order` gives each participant's first polarity."""
    factors = {"Block": BLOCKS, "Stimulation": STIMS, "Lag": LAGS}
    wide = c.pivot(index="sub", columns=["block", "stim", "lag"], values=dv)
    y = wide[list(itertools.product(*factors.values()))].to_numpy()
    assert np.isfinite(y).all()
    x = np.c_[np.ones(len(y)), np.where(order.loc[wide.index] == "anodal", 1.0, -1.0)]
    inverse, df_error = np.linalg.inv(x.T @ x), len(y) - 2

    def contrasts(k):
        return np.linalg.qr(np.c_[np.ones(k), np.eye(k)[:, :k - 1]])[0][:, 1:]

    rows, total_error = [], 0.0
    for size in range(4):
        for used in itertools.combinations(factors, size):
            m = np.ones((1, 1))
            for name, levels in factors.items():
                k = len(levels)
                m = np.kron(m, contrasts(k) if name in used else np.ones((k, 1)) / np.sqrt(k))
            z = y @ m
            beta = inverse @ x.T @ z
            s = (z - x @ beta).T @ (z - x @ beta)
            q, error = m.shape[1], np.trace(s)
            epsilon = error ** 2 / (q * np.sum(s * s))
            total_error += error
            for j, prefix in enumerate([[], ["Session order"]]):
                if used or j:
                    rows.append((" x ".join(prefix + list(used)), beta[j] @ beta[j] / inverse[j, j],
                                 error, q, epsilon))
    out = []
    for term, effect, error, q, epsilon in rows:
        f, df1, df2 = (effect / q) / (error / (q * df_error)), q * epsilon, q * epsilon * df_error
        out.append((term, f, df1, df2, stats.f.sf(f, df1, df2), effect / (effect + total_error)))
    return pd.DataFrame(out, columns=["term", "F", "df1", "df2", "p", "ges"]).set_index("term")


def ab_magnitude(c: pd.DataFrame, short: int = 3, long: int = 8) -> pd.DataFrame:
    w = c.pivot(index=KEYS, columns="lag", values="T2T1")
    return (w[long] - w[short]).unstack("block")


def change_scores(c: pd.DataFrame, block: str = "tDCS", short: int = 3, long: int = 8) -> pd.DataFrame:
    """M3: AB magnitude in `block` minus baseline, one row per participant."""
    m = ab_magnitude(c, short, long)
    return (m[block] - m["pre"]).unstack("stim")[STIMS]


def partial_correlation(change: pd.DataFrame, order: pd.Series) -> tuple[float, float]:
    """M4: r of anodal with cathodal change scores given session order, and its two-sided p."""
    r = np.corrcoef(np.c_[change.to_numpy(), order.loc[change.index].to_numpy(float)].T)
    partial = (r[0, 1] - r[0, 2] * r[1, 2]) / np.sqrt((1 - r[0, 2] ** 2) * (1 - r[1, 2] ** 2))
    df = len(change) - 3
    return partial, 2 * stats.t.sf(abs(partial) * np.sqrt(df / (1 - partial ** 2)), df)


def fisher_ci(r: float, n: int, level: float = 0.95) -> tuple[float, float]:
    half = stats.norm.ppf(0.5 + level / 2) / np.sqrt(n - 3)
    return np.tanh(np.arctanh(r) - half), np.tanh(np.arctanh(r) + half)


def r_with_power(n: int, power: float = 0.33, alpha: float = 0.05) -> float:
    t = stats.t.isf(alpha / 2, n - 2)
    critical = np.arctanh(np.sqrt(t ** 2 / (t ** 2 + n - 2)))

    def excess(r):
        z = np.arctanh(r) + r / (2 * (n - 1))
        return (stats.norm.cdf((z - critical) * np.sqrt(n - 3))
                + stats.norm.cdf((-z - critical) * np.sqrt(n - 3)) - power)

    return optimize.brentq(excess, 1e-6, 0.99)


def inferiority_p(r: float, n: int, bound: float) -> float:
    """One-sided p that r is above -bound."""
    return stats.norm.sf((np.arctanh(r) + np.arctanh(bound)) * np.sqrt(n - 3))


def prediction_interval(r1: float, n1: int, n2: int) -> tuple[float, float]:
    (l1, u1), (l2, u2) = fisher_ci(r1, n1), fisher_ci(r1, n2)
    return r1 - np.hypot(r1 - l1, u2 - r1), r1 + np.hypot(u1 - r1, r1 - l2)


def replication_bf0r(r1: float, n1: int, r2: float, n2: int) -> float:
    """Density at 0 after both studies over the density at 0 after study 1."""
    def hyper(rho):
        return special.hyp2f1(0.5, 0.5, (2 * n1 - 1) / 2, 0.5 + 0.5 * r1 * rho)

    def after_one(rho):
        return (1 - rho ** 2) ** ((n1 - 1) / 2) / (1 - rho * r1) ** ((2 * n1 - 3) / 2) * hyper(rho)

    def after_both(rho):
        return ((1 - rho ** 2) ** ((n1 + n2 - 2) / 2) * hyper(rho)
                / ((1 - rho * r2) ** ((2 * n2 - 3) / 2) * (1 - rho * r1) ** ((2 * n1 - 3) / 2)))

    def at_zero(density):
        return density(0.0) / integrate.quad(density, -1, 1)[0]

    return at_zero(after_both) / at_zero(after_one)


def meta_analysis(r1: float, n1: int, r2: float, n2: int) -> tuple[float, float, float, float]:
    """Fixed effects on Fisher z with variance 1/(n - 3): r, its 95% CI and two-sided p."""
    weights = np.array([n1 - 3, n2 - 3])
    z, se = np.average(np.arctanh([r1, r2]), weights=weights), weights.sum() ** -0.5
    half = stats.norm.ppf(0.975) * se
    return np.tanh(z), np.tanh(z - half), np.tanh(z + half), 2 * stats.norm.sf(abs(z) / se)
E
printf 'requests\nnumpy\npandas\nscipy\nmatplotlib\nipykernel\n' > entries/reteig-2022/requirements.in; cat entries/*/requirements.in | sort | uniq -c | sort -rn | head -14; ls schemas/ >/dev/null; date -u
```

```
| Slot | Hue | Light | Dark |
|------|-----|-------|------|
| 1 | blue | `#257de0` | `#338ced` |
| 2 | orange | `#f47230` | `#e76624` |
| 3 | aqua | `#00b894` | `#00a888` |
| 4 | yellow | `#f2a600` | `#d28e05` |
| 5 | magenta | `#ee7fac` | `#e24d8b` |
| 6 | green | `#008a17` | `#0aac23` |
| 7 | violet | `#6a4ce2` | `#9887ef` |
    744 numpy
    739 scipy
    714 pandas
    632 matplotlib
    499 requests
    421 h5py
    330 remfile
    272 fsspec
    272 aiohttp
    223 statsmodels
    179 scikit-learn
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "MAX_LITERAL_NUMBERS\|LONG_LITERAL\|LOCAL_PATH" tools/entry.py | head; cd $TMPDIR && . v/bin/activate; python - <<'E'
import json,requests
fs={x["filename"]:x for x in json.load(open("snap.json"))["data"]["snapshot"]["files"]}
t=requests.get(fs["derivatives/preprocessing_log.csv"]["urls"][0]).content.decode("utf8","replace");print(len(t));print("\n".join(l for l in t.splitlines()[:3]));print("\n".join(l[:500] for l in t.splitlines() if "39" in l[:12] or "S23" in l[:12] or "S07" in l[:12] or "trigger" in l.lower() or "start" in l.lower()))
E
python - <<'E'
import zipfile,re
t=zipfile.ZipFile("paper/10.1371-journal.pone.0262718.supp-pone.0262718.s004.docx").read("word/document.xml").decode()
print(re.sub(r"\s*\|\s*(\|\s*)+"," | ",re.sub("<[^>]+>","|",t))[:4500])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/s/build.py <<'PY'
import nbformat as nbf, hashlib, sys
C=[]
def md(s): C.append(nbf.v4.new_markdown_cell(s.strip("\n")))
def code(s,*tags): C.append(nbf.v4.new_code_cell(s.strip("\n"),metadata={"tags":list(tags)} if tags else {}))
exec(open(sys.argv[1]).read())
nb=nbf.v4.new_notebook(cells=C,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}})
for i,c in enumerate(C): c["id"]=hashlib.sha1(f"{i}{c.source[:60]}".encode()).hexdigest()[:8]
nbf.write(nb,"entries/reteig-2022/reproduce_reteig_2022.ipynb")
PY
cat > $TMPDIR/s/cells.py <<'PY'
md(r'''
# Reproducing Reteig et al. (2022) from OPENNEURO:ds001810

**Paper.** Reteig LC, Newman LA, Ridderinkhof KR, Slagter HA (2022). Effects of tDCS on the
attentional blink revisited: A statistical evaluation of a replication attempt. *PLoS ONE* 17(1).
[doi:10.1371/journal.pone.0262718](https://doi.org/10.1371/journal.pone.0262718). The claims file was
written from the version of record in PubMed Central (PMC8794161) and its supplement.

**Dataset.** [OPENNEURO:ds001810](https://openneuro.org/datasets/ds001810/versions/1.1.0), snapshot
1.1.0, doi:10.18112/openneuro.ds001810.v1.1.0. This is the version the paper cites (Methods, EEG), and
the newest published one. The `id` (checksum) of each file read is in the snapshot's file list; those
of the top-level files, and one checksum over the ids of all event and session files, are printed below.

**What is tested.** The dataset holds the EEG of study 2. The paper analyses only behaviour, which is
in the event codes of the EEG files: the lag of each trial and whether T1 and T2 were answered
correctly. All claims about study 2 are computed from those codes.

**Outside data.** All from the authors' OSF project,
[doi:10.17605/OSF.IO/Y6HSF](https://doi.org/10.17605/OSF.IO/Y6HSF) (component rju7f, version 1 of each
file). The accuracies of study 1 (London & Slagter 2021) and the side effect questionnaire are needed
by the claims marked "with inputs" and "elsewhere". The task logs of study 2 are used only to
check the event codes, and to show what a difference from the paper comes from.

**Methods.** M1 to M6 are set out at the head of `claims/reteig-2022.yaml`, from the paper and its
code. No random numbers are drawn in this notebook.

| Claim | Data | Status |
|---|---|---|
| trial-counts, table1-t2-accuracy | dataset | tested |
| t2-lag-effect, t2-no-group-tdcs-effect, t2-four-way-interaction | dataset | tested |
| t2-learning-across-sessions, t2-learning-stronger-anodal-first, t2-session-order-by-stimulation | dataset | tested |
| t1-mean-accuracy, t1-lag-effect, t1-block-effect, t1-decrease-across-sessions | dataset | tested |
| t1-no-group-tdcs-effect, t1-order-block-stimulation | dataset | tested |
| fig4-no-correlation-tdcs, fig4-no-correlation-post, no-signal-inconsistent, equivalence-inferiority | dataset | tested |
| prediction-interval, replication-bayes-factor, meta-analysis | with inputs | tested |
| pooled-correlation, pooled-lag3-comparable, fig5-larger-spread-study1, overall-not-replicated | with inputs | tested |
| study1-negative-correlation, s1-side-effects | elsewhere (OSF) | tested |

No claim is blocked.
''')
code(r'''
import hashlib
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import ab_tdcs as ab

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 300)
started = time.time()

files = ab.snapshot_files()
event_names = sorted(n for n in files if n.startswith("sub-") and n.endswith("_events.tsv"))
session_names = sorted(n for n in files if n.endswith("_sessions.tsv"))
texts = ab.read_text(files, event_names + session_names + ["participants.tsv"])

codes = {ab.block_of(n): ab.codes_of_tsv(texts[n]) for n in event_names}
# The one block with no BIDS files is read from the Status channel of its source recording.
SOURCE_ONLY = "sourcedata/S07/S07_2D_post.bdf"
codes[(7, "cathodal", "post")] = ab.bdf_codes(files[SOURCE_ONLY])
every = pd.concat([ab.trials(*codes[b], b) for b in sorted(codes)], ignore_index=True)

people = ab.table(texts["participants.tsv"])
people.index = people.participant_id.str[4:].astype(int)
order_all = people.tDCS_on_first_day
print(f"{len(files)} files in {ab.DATASET} {ab.VERSION}; {len(event_names)} event files read in {time.time() - started:.0f} s")
''')
md(r'''
## Data check
''')
code(r'''
for name in ["dataset_description.json", "README", "participants.tsv", "task-attentionalblink_events.json", SOURCE_ONLY]:
    print(f"{name}: id {files[name]['id']}")
listing = "\n".join(f"{n} {files[n]['id']}" for n in event_names + session_names)
print(f"sha256 over the names and ids of the {len(event_names)} event and {len(session_names)} session files:",
      hashlib.sha256(listing.encode()).hexdigest())

blocks = every.groupby(ab.KEYS).size().rename("streams").reset_index()
visits = blocks.groupby("sub").stim.nunique()
first_visit = every[every["stim"] == every["sub"].map(order_all)]
t1_first = ab.complete(first_visit).groupby("sub")["T1"].mean()
print(f"\nParticipants: {len(visits)} (paper: 48 took part); two visits: {(visits == 2).sum()}, one visit: {(visits == 1).sum()}")
print("One visit only:", visits.index[visits == 1].tolist(), "; ids 1 to 49 not in the dataset:", sorted(set(range(1, 50)) - set(visits.index)))
print("\nT1 accuracy at the first visit, lowest ten (the paper excludes below 0.63):")
print(t1_first.sort_values().head(10).round(3).to_string())

# Methods, Participants: two visits, and T1 accuracy of 63% or more at the first.
kept = [s for s in visits.index if visits[s] == 2 and t1_first[s] >= 0.63]
by_code = set(visits.index) - {3, 14, 25, 29, 31, 38, 43, 46}  # exclusions listed in the paper's code, load_data.Rmd
print(f"\nKept by the paper's rule: {len(kept)}; same participants as in the paper's code: {set(kept) == by_code}")
order = order_all.loc[kept]
sample = people.loc[kept]
print("Session order:", order.value_counts().to_dict(), "(paper: 18 anodal first, 22 cathodal first)")
print(f"Female: {(sample.gender == 'female').sum()} (paper 29); age mean {sample.age.mean():.2f}, population SD {sample.age.std(ddof=0):.2f}, "
      f"range {sample.age.min():.0f} to {sample.age.max():.0f}, {sample.age.isna().sum()} missing (paper 20.94, 2.45, 18 to 28)")

data = every[every["sub"].isin(kept)]
used = ab.complete(data)
print(f"\nBlocks: {data.groupby(ab.KEYS).ngroups} (40 x 6 = 240); letter streams {len(data)}, with both answers coded {len(used)}")
print("Values: lag", sorted(used.lag.unique()), "; T1", sorted(used["T1"].unique()), "; T2", sorted(used["T2"].unique()))
''', "sanity")
code(r'''
# Codes against the task's timing: T1 at position 5, T2 three or eight letters later, 91.7 ms per letter.
rows = []
for block, (code_, onset) in codes.items():
    i = np.flatnonzero(np.isin(code_[:-2], [23, 28]))
    i = i[(code_[i + 1] == 31) & (code_[i + 2] == 32)]
    rows.append(pd.DataFrame({"lag": code_[i] - 20, "stream_to_T1": onset[i + 1] - onset[i], "T1_to_T2": onset[i + 2] - onset[i + 1]}))
timing = pd.concat(rows)
print("Seconds between codes (expected: T1 4 letters after stream onset 0.367; T2 after T1 0.275 at lag 3, 0.733 at lag 8):")
print(timing.groupby("lag").agg(["min", "median", "max"]).round(4).to_string())
length = data.groupby(ab.KEYS).onset.agg(np.ptp) / 60
print("\nMinutes from first to last letter stream, by block:")
print(length.groupby("block").describe().round(2).to_string())
share = data.groupby("lag").size() / len(data)
print("\nShare of trials by lag (paper: twice as many at lag 3):", share.round(3).to_dict())

# Polarity and visit: folder names, sessions.tsv, participants.tsv and the source file names must agree.
disagree = []
for name in session_names:
    s = int(name[4:6])
    d = ab.table(texts[name])
    first = set(d[d.session_order == 1].session_id.str.extract("(anodal|cathodal)")[0])
    anodal = "B" if s <= 21 else "D"
    source = {("anodal" if n.split("_")[1][1] == anodal else "cathodal") for n in files
              if n.startswith(f"sourcedata/S{s:02d}/S{s:02d}_1")}
    if not first == source == {order_all[s]}:
        disagree.append(s)
print("\nParticipants whose first polarity differs between sessions.tsv, participants.tsv and the source names:", disagree or "none")
''', "sanity")
md(r'''
The task's timing, the 2 to 1 ratio of lags and the 20 minute blocks fit the paper, so the lag codes
mean what the README says. The paper's exclusion rule, applied to the codes, keeps the same 40
participants as the paper's code, with the paper's session orders, sexes and ages. sub-38 has a T1
accuracy of 7% at its only visit and is excluded by the same rule.

### The event codes against the authors' task logs

The OSF project holds the log that the task program wrote for each block, one line per trial. It is a
second record of the same trials, so it can show whether the codes are right.
''')
code(r'''
osf = ab.osf_listing()
OSF_FILES = {k: osf[f"/data/{k}"] for k in ["AB-tDCS_study1.txt", "tDCS_AE.csv"]}
for name, item in OSF_FILES.items():
    print(f"{name}: version {item['extra']['version']}, sha256 {item['extra']['hashes']['sha256']}")
logs = ab.osf_logs(osf, set(kept))

def text_of(t):
    return ["%d%s%s" % (l, "?" if np.isnan(a) else int(a), "?" if np.isnan(b) else int(b)) for l, a, b in zip(t.lag, t["T1"], t["T2"])]

def aligned(codes_, log):
    """Offset of the coded trials in the log after dropping trials with no answer in the log, and mismatches."""
    best = None
    for shift in range(-5, 60):
        pairs = [(codes_[i], log[i + shift]) for i in range(len(codes_)) if 0 <= i + shift < len(log)]
        bad = sum(any(x != y and x != "?" for x, y in zip(a, b)) for a, b in pairs)
        if len(pairs) > 20 and (best is None or bad < best[1]):
            best = (shift, bad, len(pairs))
    return best

from difflib import SequenceMatcher
rows, conflicts = [], 0
log_blocks = dict(list(logs.groupby(ab.KEYS)))
for block, t in data.groupby(ab.KEYS):
    a, b = text_of(t), text_of(log_blocks[block])
    lost, extra = 0, 0
    for op, i1, i2, j1, j2 in SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        n = min(i2 - i1, j2 - j1)
        # In a replaced run, an incomplete coded trial may stand for a log line; a complete one that differs is a conflict.
        fits = [x for x in a[i1:i2] if "?" in x]
        conflicts += max(0, n - len(fits))
        lost += max(0, (j2 - j1) - n)
        extra += max(0, (i2 - i1) - n)
    rows.append((*block, len(t), len(ab.complete(t)), len(b), lost, extra))
versus = pd.DataFrame(rows, columns=[*ab.KEYS, "streams", "complete", "log_lines", "log_only", "codes_only"])
print(f"\nBlocks compared: {len(versus)}; log lines {versus.log_lines.sum()}, coded trials with both answers {versus.complete.sum()}")
print("Trials whose lag or answers are coded differently from the log:", conflicts)
print("Blocks where the log has trials that the event codes lack:")
print(versus[versus.log_only > 0].to_string(index=False))
print("\nBlocks where the codes have letter streams that the log lacks (streams cut off when the task program crashed or stopped):",
      (versus.codes_only > 0).sum(), "blocks,", versus.codes_only.sum(), "streams")
''', "sanity")
md(r'''
Every trial that has both codes agrees with the log in lag, T1 and T2, in order. The codes are right.
They are not complete, as the next cells show.

### Problems found in the dataset
''')
code(r'''
# Letter streams without a code for one or both answers.
missing = every[every["T1"].isna() | every["T2"].isna()]
per_block = missing.groupby(ab.KEYS).size()
print(f"All {every.groupby(ab.KEYS).ngroups} blocks: {len(missing)} of {len(every)} letter streams lack an answer code, in {len(per_block)} blocks")
print("Last stream of its block:", int(missing["last"].sum()), "; earlier in the block:", int((~missing["last"]).sum()))
print("T1 code missing:", int(missing["T1"].isna().sum()), "; T2 code missing:", int(missing["T2"].isna().sum()))
print("\nThe end of one block (codes, 61440 removed):", codes[(1, "cathodal", "tDCS")][0][-12:].tolist())
in_log = versus.log_lines.sum() - versus.complete.sum()
print(f"In the 240 blocks analysed, the task logs hold {in_log} answered trials more than the codes")
''', "finding-missing-answer-codes")
code(r'''
# One recording starts after the task did. In every other baseline block the codes start with 254 and 10.
late = {b: c[c != 0][:3].tolist() for b, (c, _) in codes.items() if 254 not in c[c != 0][:2]}
print("Blocks that do not start with the start code 254 (first three codes):", late)
print(versus[versus.log_only > 0].to_string(index=False))
source_codes, source_onsets = ab.bdf_codes(files["sourcedata/S39/S39_2D_pre.bdf"])
print("Source recording S39_2D_pre.bdf: letter streams", int(np.isin(source_codes, [23, 28]).sum()),
      "; first codes", source_codes[:4].tolist(), "at", source_onsets[:4].round(1).tolist(), "s")
''', "finding-recording-starts-late")
code(r'''
# One block has no BIDS files, only a source recording.
have = {n.split("/")[1] for n in files if n.startswith("sub-07/ses-")}
print("sub-07 sessions with BIDS files:", sorted(have))
print(SOURCE_ONLY, "is in the snapshot:", SOURCE_ONLY in files)
c = codes[(7, "cathodal", "post")][0]
print("Read from its Status channel:", int(np.isin(c, [23, 28]).sum()), "letter streams,", int(np.isin(c, [70, 71]).sum()), "T2 answers; log lines:",
      int(versus.set_index(ab.KEYS).loc[(7, "cathodal", "post"), "log_lines"]))
''', "finding-block-without-bids-files")
code(r'''
# acq_time in the sessions files against the start time in the header of each source recording.
from concurrent.futures import ThreadPoolExecutor
rows = []
for name in session_names:
    s = int(name[4:6])
    letters = {"anodal": "B", "cathodal": "D"} if s <= 21 else {"anodal": "D", "cathodal": "I"}
    for r in ab.table(texts[name]).itertuples():
        stim = "anodal" if r.session_id.startswith("anodal") else "cathodal"
        block = r.session_id[len(stim):]
        rows.append((s, r.session_id, r.acq_time, f"sourcedata/S{s:02d}/S{s:02d}_{int(r.session_order)}{letters[stim]}_{block}.bdf"))
clock = pd.DataFrame(rows, columns=["sub", "session", "acq_time", "source"])
with ThreadPoolExecutor(8) as pool:
    clock["bdf_start"] = list(pool.map(lambda n: ab.bdf_start(files[n]), clock.source))
clock["acq_time"] = pd.to_datetime(clock.acq_time)
clock["minutes_later"] = (clock.acq_time - clock.bdf_start).dt.total_seconds() / 60
print(f"{len(clock)} sessions; acq_time minus recording start, minutes:")
print(clock.minutes_later.describe(percentiles=[0.05, 0.5, 0.95]).round(1).to_string())
print("\nMore than 60 minutes apart:")
print(clock[clock.minutes_later.abs() > 60].drop(columns="source").round(1).to_string(index=False))
''', "finding-acq-time")
code(r'''
# Who was left out of the paper's sample is not marked.
print("participants.tsv columns:", [c for c in people.columns])
print("Not in the paper's sample:", sorted(set(visits.index) - set(kept)), "; of these with both visits:",
      [s for s in visits.index if visits[s] == 2 and s not in kept], f"(T1 accuracy at first visit {t1_first[3]:.3f})")
print("Participants with both visits:", (visits == 2).sum(), "; README:",
      [l for l in ab.get(files["README"]["urls"][0]).text.splitlines() if "complete data for" in l][0][-190:])
''', "finding-exclusions-not-marked")
code(r'''
# The dataset does not name its paper.
import json
about = json.loads(ab.get(files["dataset_description.json"]["urls"][0]).text)
print("HowToAcknowledge:", about.get("HowToAcknowledge"))
print("ReferencesAndLinks:", [x[:60] for x in about.get("ReferencesAndLinks", [])])
''', "finding-paper-link-missing")
md(r'''
## Measures

`cells` gives each participant's accuracies (M1). A trial counts when it has a code for both answers.
Two variants are carried through the study 2 claims:

- **T1 codes**: T1 accuracy from every trial with a T1 code, even when the T2 code is missing. T2|T1
  accuracy needs both codes, so it is the same as in the main analysis.
- **task logs**: the authors' own logs from OSF in place of the event codes. These hold the answers the
  codes lack. This variant is not the dataset, and never decides an outcome.
''')
code(r'''
main = ab.cells(used)
t1_codes = ab.cells(data[data["T1"].notna()])
from_logs = ab.cells(logs)
versions = {"dataset": main, "T1 codes": t1_codes, "task logs": from_logs}
print("Cells per version (40 x 2 x 3 x 2 = 480):", {k: len(v) for k, v in versions.items()}, "; empty:", {k: int(v[["T1", "T2T1"]].isna().sum().sum()) for k, v in versions.items()})
first_of = main["sub"].map(order)
main["visit"] = np.where(main.stim == first_of, 1, 2)
main["order"] = first_of
BLUE, ORANGE = "#257de0", "#f47230"
COLOUR = {"anodal": ORANGE, "cathodal": BLUE}
plt.rcParams.update({"figure.facecolor": "white", "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#666666",
                     "xtick.color": "#666666", "ytick.color": "#666666", "axes.labelcolor": "#666666", "text.color": "#191919", "font.size": 9})
''')
md(r'''
## trial-counts

> On average, participants completed 130 short lag trials (SD = 17; range = 78-163) and 65 long lag
> trials (SD = 9; range = 39-87) per 20-minute block.
''')
code(r'''
for name, c in versions.items():
    d = c.groupby("lag").n.agg(["mean", "std", "min", "max", "size"])
    print(f"{name}:\n{d.round(2).to_string()}\n")
streams = data.groupby([*ab.KEYS, "lag"]).size().groupby("lag").agg(["mean", "std", "min", "max"])
print(f"every letter stream, answered or not:\n{streams.round(2).to_string()}")
print("\nTolerance: lag 3 117 to 143, lag 8 58.5 to 71.5")
print("Mean trials per block by participant, lag 3: min %.1f, max %.1f" % tuple(main[main.lag == 3].groupby("sub").n.mean().agg(["min", "max"])))
''', "claim:trial-counts")
md(R["trial-counts"])
md(r'''
## table1-t2-accuracy

> Table 1. Descriptive statistics for T2|T1 accuracy.
''')
code(r'''
printed = pd.DataFrame(  # Table 1: mean and SD by first session and session
    {("anodal", "anodal"): [0.395, 0.826, 0.415, 0.787, 0.437, 0.783], ("anodal", "cathodal"): [0.486, 0.819, 0.450, 0.819, 0.451, 0.825],
     ("cathodal", "anodal"): [0.469, 0.854, 0.460, 0.830, 0.453, 0.840], ("cathodal", "cathodal"): [0.423, 0.855, 0.444, 0.849, 0.447, 0.846]},
    index=pd.MultiIndex.from_product([ab.BLOCKS, ab.LAGS], names=["block", "lag"]))
printed_sd = pd.DataFrame(
    {("anodal", "anodal"): [0.149, 0.119, 0.168, 0.131, 0.171, 0.118], ("anodal", "cathodal"): [0.167, 0.095, 0.165, 0.098, 0.160, 0.098],
     ("cathodal", "anodal"): [0.211, 0.125, 0.201, 0.115, 0.190, 0.145], ("cathodal", "cathodal"): [0.168, 0.087, 0.188, 0.096, 0.164, 0.120]},
    index=printed.index)
for name, c in versions.items():
    g = c.assign(order=c["sub"].map(order)).groupby(["block", "lag", "order", "stim"]).T2T1
    mean, sd = (getattr(g, f)().unstack(["order", "stim"]).loc[printed.index, printed.columns] for f in ("mean", "std"))
    off = (mean - printed).abs()
    print(f"{name}: means within 10%: {(off <= 0.1 * printed + 1e-12).sum().sum()} of 24; largest difference {off.max().max():.4f}; "
          f"equal to three decimals: {(mean.round(3) == printed).sum().sum()}; largest difference of an SD {(sd - printed_sd).abs().max().max():.4f}")
    if name == "dataset":
        print("\nMeans (columns: first session, session)\n" + mean.round(3).to_string() + "\n\nSDs\n" + sd.round(3).to_string() + "\n")
''', "claim:table1-t2-accuracy")
md(R["table1-t2-accuracy"])
md(r'''
## The analyses of variance

Both ANOVAs (M2) are computed once. The printed values of Tables 2 and 3 stand beside them. Run on the
task logs, the same function serves as a check of the implementation against the paper.
''')
code(r'''
TERMS = ["Session order", "Block", "Stimulation", "Lag", "Session order x Block", "Session order x Stimulation", "Session order x Lag",
         "Block x Stimulation", "Block x Lag", "Stimulation x Lag", "Session order x Block x Stimulation", "Session order x Block x Lag",
         "Session order x Stimulation x Lag", "Block x Stimulation x Lag", "Session order x Block x Stimulation x Lag"]
PRINTED = {"T2T1": pd.DataFrame({"F": [0.33, 1.13, 2.47, 432.11, 0.29, 5.55, 0.48, 0.28, 1.67, 0.10, 1.93, 0.24, 5.84, 2.77, 7.25],
                                 "p": [.568, .328, .125, .001, .741, .024, .494, .747, .199, .751, .154, .752, .021, .076, .002]}, index=TERMS),
           "T1": pd.DataFrame({"F": [0.96, 6.64, 0.00, 29.23, 0.60, 11.24, 0.04, 0.24, 1.91, 0.31, 9.94, 0.19, 0.96, 0.31, 0.53],
                               "p": [.332, .003, .996, .001, .540, .002, .844, .777, .158, .584, .001, .821, .333, .718, .580]}, index=TERMS)}
tables = {(name, dv): ab.anova(c, order, dv).loc[TERMS] for name, c in versions.items() for dv in ("T2T1", "T1")}
for dv, title in (("T2T1", "T2|T1 accuracy (Table 2)"), ("T1", "T1 accuracy (Table 3)")):
    show = tables[("dataset", dv)].copy()
    show["F paper"], show["p paper"] = PRINTED[dv]["F"], PRINTED[dv]["p"]
    show["F logs"], show["p logs"] = tables[("task logs", dv)]["F"], tables[("task logs", dv)]["p"]
    print(f"{title}\n{show.round({'F': 2, 'df1': 2, 'df2': 2, 'p': 4, 'ges': 3, 'F logs': 2, 'p logs': 4}).to_string()}\n")
print("p printed as < .001 is shown as 0.001")

def show_terms(dv, *terms):
    for term in terms:
        for name in versions:
            t = tables[(name, dv)].loc[term]
            print(f"{term} [{name}]: F({t.df1:.2f}, {t.df2:.2f}) = {t.F:.2f}, p = {t.p:.3g}, generalized eta squared {t.ges:.3f}")
        print(f"{term} [paper]: F = {PRINTED[dv].F[term]}, p = {PRINTED[dv].p[term]}")
''')
md(r'''
## t2-lag-effect

> There was a clear attentional blink effect on average (main effect of Lag, F[1,38] = 432.11, p <.001),
> as T2|T1 accuracy for lag 8 was higher than lag 3.
''')
code(r'''
show_terms("T2T1", "Lag")
by_lag = main.groupby(["sub", "lag"])[["T1", "T2T1"]].mean().unstack("lag")
print("\nMean T2|T1 accuracy:", by_lag["T2T1"].mean().round(3).to_dict(), "; mean T1 accuracy:", by_lag["T1"].mean().round(3).to_dict())
print("Participants with higher T2|T1 accuracy at lag 8:", int((by_lag["T2T1"][8] > by_lag["T2T1"][3]).sum()), "of", len(by_lag))

fig, axes = plt.subplots(1, 3, figsize=(7.5, 3), sharey=True, layout="constrained")
means = main.groupby(["block", "stim", "lag"])[["T1", "T2T1"]].mean()
for ax, block in zip(axes, ab.BLOCKS):
    for stim, marker in zip(ab.STIMS, "os"):
        for measure, style, label in (("T1", "-", "T1"), ("T2T1", "--", "T2|T1")):
            ax.plot([0, 1], means.loc[(block, stim)][measure], style, marker=marker, ms=6, lw=2, color=COLOUR[stim], label=f"{label}, {stim}")
    ax.set(title=block, xlabel="lag", xticks=[0, 1], xticklabels=[3, 8], ylim=(0, 1), xlim=(-0.3, 1.3))
    ax.grid(axis="y", color="#e5e5e5", lw=0.6)
axes[0].set_ylabel("accuracy")
fig.legend(*axes[0].get_legend_handles_labels(), loc="outside lower center", ncols=4, frameon=False)
plt.show()
print("Plotted means: T1 %.3f to %.3f, T2|T1 %.3f to %.3f" % (means["T1"].min(), means["T1"].max(), means["T2T1"].min(), means["T2T1"].max()))
''', "claim:t2-lag-effect")
md(R["t2-lag-effect"])
md(r'''
## t2-no-group-tdcs-effect

> As in the original study, this interaction was not significant (F[1.77,67.17] = 2.77, p = .076).

A claim of absence, judged on Block x Stimulation x Lag alone.
''')
code(r'''
show_terms("T2T1", "Block x Stimulation x Lag")
magnitude = ab.ab_magnitude(main)[ab.BLOCKS]
print("\nMean AB magnitude (lag 8 minus lag 3):\n" + magnitude.groupby("stim").mean().round(3).to_string())
''', "claim:t2-no-group-tdcs-effect")
md(R["t2-no-group-tdcs-effect"])
md(r'''
## t2-four-way-interaction

> However, the higher-order interaction with Session order did reach significance (F[1.77,67.17] = 7.25,
> p = .002).
''')
code(r'''
show_terms("T2T1", "Session order x Block x Stimulation x Lag")
print("\nMean AB magnitude by session order, stimulation and block:")
print(magnitude.reset_index().assign(order=lambda d: d["sub"].map(order)).groupby(["order", "stim"])[ab.BLOCKS].mean().round(3).to_string())
''', "claim:t2-four-way-interaction")
md(R["t2-four-way-interaction"])
md(r'''
## t2-learning-across-sessions

> From the first to the second session, lag 3 performance improved, while lag 8 performance declined
> somewhat (leading to a smaller attentional blink).

Readings: (a) the mean of the three blocks, (b) the baseline block alone.
''')
code(r'''
show_terms("T2T1", "Session order x Stimulation x Lag")

def session_change(c, blocks, who=None):
    """Mean over participants of session two minus session one: T2|T1 at lags 3 and 8, and AB magnitude."""
    d = c[c.block.isin(blocks)].copy()
    if who is not None:
        d = d[d["sub"].map(order) == who]
    d["visit"] = np.where(d.stim == d["sub"].map(order), 1, 2)
    w = d.groupby(["sub", "lag", "visit"]).T2T1.mean().unstack("visit")
    change = (w[2] - w[1]).unstack("lag")
    return change.assign(AB=change[8] - change[3])

READINGS = {"(a) mean of three blocks": ab.BLOCKS, "(b) baseline block": ["pre"]}
for name in ("dataset", "task logs"):
    for label, blocks_ in READINGS.items():
        ch = session_change(versions[name], blocks_)
        print(f"[{name}] {label}: lag 3 {ch[3].mean():+.4f} ({(ch[3] > 0).sum()} of 40 up), lag 8 {ch[8].mean():+.4f} ({(ch[8] < 0).sum()} of 40 down), AB magnitude {ch.AB.mean():+.4f}")
''', "claim:t2-learning-across-sessions")
md(R["t2-learning-across-sessions"])
md(r'''
## t2-learning-stronger-anodal-first

> This change was stronger in participants that received anodal tDCS in the first session, and less
> pronounced in the cathodal-first group. ... the largest difference between the anodal and cathodal
> session occurred in the baseline block already

Judged on means. Measures: (a) AB magnitude, (b) T2|T1 at lag 3. Blocks: (i) mean of three, (ii) baseline.
''')
code(r'''
for name in ("dataset", "task logs"):
    print(f"[{name}] change from session one to two (mean over participants)")
    c = versions[name]
    for measure, column, sign in (("(a) AB magnitude", "AB", -1), ("(b) lag 3 accuracy", 3, 1)):
        for label, blocks_ in (("(i) three blocks", ab.BLOCKS), ("(ii) baseline", ["pre"])):
            a, k = (session_change(c, blocks_, g)[column].mean() for g in ("anodal", "cathodal"))
            print(f"  {measure}, {label}: anodal first {a:+.4f}, cathodal first {k:+.4f}; larger in anodal first: {sign * a > sign * k}")
        values = ab.ab_magnitude(c) if column == "AB" else c[c.lag == 3].set_index(ab.KEYS).T2T1.unstack("block")
        diff = values.unstack("stim").groupby(order).mean()
        diff = pd.DataFrame({b: diff[b]["anodal"] - diff[b]["cathodal"] for b in ab.BLOCKS})
        where = diff.abs().stack().idxmax()
        print(f"  {measure}, anodal minus cathodal session by block:\n{diff.round(4).to_string()}\n  largest in size: {where[0]} first, {where[1]} block\n")
''', "claim:t2-learning-stronger-anodal-first")
md(R["t2-learning-stronger-anodal-first"])
md(r'''
## t2-session-order-by-stimulation

> Table 2: Session order x Stimulation F(1, 38) = 5.55, p = .024; Session order p = .568, Block p =
> .328, Stimulation p = .125.
''')
code(r'''
show_terms("T2T1", "Session order x Stimulation", "Session order", "Block", "Stimulation")
print("\nMean T2|T1 accuracy by visit:", main.groupby("visit").T2T1.mean().round(4).to_dict())
''', "claim:t2-session-order-by-stimulation")
md(R["t2-session-order-by-stimulation"])
md(r'''
## t1-mean-accuracy

> On average, participants correctly identified T1 in 82% of trials
''')
code(r'''
for name, c in versions.items():
    print(f"{name}: mean T1 accuracy {100 * c['T1'].mean():.2f}% (tolerance 73.8 to 90.2)")
person = main.groupby("sub")["T1"].mean()
print(f"By participant: {100 * person.min():.1f}% to {100 * person.max():.1f}%, SD {100 * person.std():.1f}")
''', "claim:t1-mean-accuracy")
md(R["t1-mean-accuracy"])
md(r'''
## t1-lag-effect

> T1 accuracy was also slightly lower for lag 3 than lag 8 (main effect of Lag, F[1,38] = 29.23, p <.001).
''')
code(r'''
show_terms("T1", "Lag")
m = by_lag["T1"]
print(f"\nMean T1 accuracy: lag 3 {m[3].mean():.4f}, lag 8 {m[8].mean():.4f}, difference {(m[8] - m[3]).mean():.4f}; lower at lag 3 in {(m[3] < m[8]).sum()} of 40 participants")
''', "claim:t1-lag-effect")
md(R["t1-lag-effect"])
md(r'''
## t1-block-effect

> There was a main effect of Block, reflecting that T1 accuracy decreased within a session
> (F[1.89,71.87] = 6.64, p = .003).
''')
code(r'''
show_terms("T1", "Block")
m = main.groupby(["sub", "block"])["T1"].mean().unstack("block")[ab.BLOCKS]
print("\nMean T1 accuracy by block:", m.mean().round(4).to_dict())
print("(a) falls at each step:", bool(m["pre"].mean() > m["tDCS"].mean() > m["post"].mean()), "; (b) post below baseline:", bool(m["post"].mean() < m["pre"].mean()))
print("Post below baseline in", int((m["post"] < m["pre"]).sum()), "of 40 participants")
''', "claim:t1-block-effect")
md(R["t1-block-effect"])
md(r'''
## t1-decrease-across-sessions

> Finally, T1 performance also decreased across the sessions (interaction between Session order and
> Stimulation: F[1,38] = 11.24, p = .002).
''')
code(r'''
show_terms("T1", "Session order x Stimulation")
m = main.groupby(["sub", "visit"])["T1"].mean().unstack("visit")
print(f"\nMean T1 accuracy: first session {m[1].mean():.4f}, second session {m[2].mean():.4f}; lower in the second in {(m[2] < m[1]).sum()} of 40 participants")
''', "claim:t1-decrease-across-sessions")
md(R["t1-decrease-across-sessions"])
md(r'''
## t1-no-group-tdcs-effect

> In sum, we conclude that there is no significant effect of tDCS on the attentional blink or T1
> accuracy at the group level

A claim of absence. Both Block x Stimulation and Block x Stimulation x Lag must have p >= .05.
''')
code(r'''
show_terms("T1", "Block x Stimulation", "Block x Stimulation x Lag", "Stimulation")
print("\nMean T1 accuracy:\n" + main.groupby(["stim", "block"])["T1"].mean().unstack("block")[ab.BLOCKS].round(4).to_string())
''', "claim:t1-no-group-tdcs-effect")
md(R["t1-no-group-tdcs-effect"])
md(r'''
## t1-order-block-stimulation

> Table 3: Session order x Block x Stimulation F(1.92, 73.08) = 9.94, p < .001.
''')
code(r'''
show_terms("T1", "Session order x Block x Stimulation")
print("\nMean T1 accuracy:\n" + main.groupby(["order", "stim", "block"])["T1"].mean().unstack("block")[ab.BLOCKS].round(4).to_string())
''', "claim:t1-order-block-stimulation")
md(R["t1-order-block-stimulation"])
md(r'''
## fig4-no-correlation-tdcs

> However, here the resulting correlation did not go in the same direction (r(37) = .02, 95%CI[-0.30,
> 0.33]), and was not significant (p = .899).

A claim of absence, judged on the partial correlation of M4.
''')
code(r'''
N1, N2 = 33, 39  # M5: one less than the 34 and 40 participants, as in the paper's code
def study2_r(c, block="tDCS"):
    return ab.partial_correlation(ab.change_scores(c, block), order == "anodal")

for name in ("dataset", "task logs"):
    r, p = study2_r(versions[name])
    print(f"[{name}] r(37) = {r:.4f}, p = {p:.3f}, 95% CI {np.round(ab.fisher_ci(r, N2), 3)}; with n = 40 {np.round(ab.fisher_ci(r, N2 + 1), 3)}")
r2, p2 = study2_r(main)
change = ab.change_scores(main)
print(f"Without the covariate: r = {np.corrcoef(change.T)[0, 1]:.4f}")
drop = [ab.partial_correlation(change.drop(s), (order == "anodal").drop(s)) for s in kept]
print(f"Leaving out one participant at a time: r from {min(d[0] for d in drop):.3f} to {max(d[0] for d in drop):.3f}, p from {min(d[1] for d in drop):.3f}")

# What moves r away from the paper's value: put the log's trials in for one participant at a time.
logs_change = ab.change_scores(from_logs)
effect = {}
for s in kept:
    mixed = change.copy()
    mixed.loc[s] = logs_change.loc[s]
    effect[s] = ab.partial_correlation(mixed, order == "anodal")[0] - r2
effect = pd.Series(effect)
print(f"\nReplacing one participant's codes by the logs moves r by {effect.min():.4f} to {effect.max():.4f}; the 40 single moves add up to {effect.sum():.4f}")
print(f"sub-39, whose baseline lacks its first 37 trials, moves it by {effect[39]:.4f}")
''', "claim:fig4-no-correlation-tdcs")
md(R["fig4-no-correlation-tdcs"])
md(r'''
## fig4-no-correlation-post

> The effects of anodal and cathodal tDCS are not correlated in the present study. (Figure 4, right
> panel: r(37) = .08, p = .616)
''')
code(r'''
for name in ("dataset", "task logs"):
    r, p = study2_r(versions[name], "post")
    print(f"[{name}] r(37) = {r:.4f}, p = {p:.3f}, 95% CI {np.round(ab.fisher_ci(r, N2), 3)}")
r2_post, _ = study2_r(main, "post")

fig, axes = plt.subplots(1, 2, figsize=(7, 3.6), sharey=True, layout="constrained")
for ax, block, r in zip(axes, ["tDCS", "post"], [r2, r2_post]):
    d = ab.change_scores(main, block)
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    ax.axvline(0, color="#bbbbbb", lw=0.8)
    ax.scatter(d.anodal, d.cathodal, s=34, color=BLUE, edgecolor="white", linewidth=1)
    ax.set(title=f"{block} minus baseline, partial r = {r:.2f}", xlabel="AB change, anodal session", xlim=(-0.4, 0.4), ylim=(-0.4, 0.4), aspect="equal")
    outside = int(((d.abs() > 0.4).any(axis=1)).sum())
    print(f"{block}: anodal {d.anodal.min():.3f} to {d.anodal.max():.3f}, cathodal {d.cathodal.min():.3f} to {d.cathodal.max():.3f}; outside the axes: {outside}")
axes[0].set_ylabel("AB change, cathodal session")
plt.show()
''', "claim:fig4-no-correlation-post")
md(R["fig4-no-correlation-post"])
md(r'''
## no-signal-inconsistent

> we obtained no signal (the 95% confidence interval includes 0 ...), and our result is inconsistent (the
> 95% confidence interval excludes the point estimate of the original correlation)
''')
code(r'''
for name in ("dataset", "task logs"):
    r, _ = study2_r(versions[name])
    for n in (N2, N2 + 1):
        low, high = ab.fisher_ci(r, n)
        print(f"[{name}, n = {n}] 95% CI {low:.3f} to {high:.3f}; includes 0: {low < 0 < high}; excludes -.45: {not low <= -0.45 <= high}")
''', "claim:no-signal-inconsistent")
md(R["no-signal-inconsistent"])
md(r'''
## study1-negative-correlation

> a negative correlation between AB magnitude change scores (comparing the tDCS and baseline blocks) in
> the anodal and cathodal sessions (r(31) = -.45, 95%CI[-0.68, -0.12], p = .009)

Data from OSF, not from the dataset. The short lag is 2 and the long lag 10, on trials without a prime.
''')
code(r'''
cells1, order1 = ab.study1_cells(ab.osf_text(OSF_FILES["AB-tDCS_study1.txt"]))
print("Study 1 participants:", len(order1), "; session order (1 anodal first, 2 cathodal first):", order1.value_counts().to_dict(),
      "; T2|T1 accuracy from", round(cells1.T2T1.min(), 3), "to", round(cells1.T2T1.max(), 3))
change1 = ab.change_scores(cells1, "tDCS", 2, 10)
r1, p1 = ab.partial_correlation(change1, order1)
print(f"r(31) = {r1:.4f}, p = {p1:.4f}, 95% CI {np.round(ab.fisher_ci(r1, N1), 3)}; with n = 34 {np.round(ab.fisher_ci(r1, N1 + 1), 3)}")
''', "claim:study1-negative-correlation")
md(R["study1-negative-correlation"])
md(r'''
## equivalence-inferiority

> An inferiority test shows that the correlation here is significantly less negative than -r33% (p = .038)
''')
code(r'''
for name in ("dataset", "task logs"):
    r, _ = study2_r(versions[name])
    for n1, n2 in ((N1, N2), (N1 + 1, N2 + 1)):
        bound = ab.r_with_power(n1)
        print(f"[{name}, n = {n1} and {n2}] r33% = {bound:.4f}; one-sided p = {ab.inferiority_p(r, n2, bound):.4f}; 90% CI {np.round(ab.fisher_ci(r, n2, 0.90), 3)}")
r33 = ab.r_with_power(N1)
p_inferior = ab.inferiority_p(r2, N2, r33)
''', "claim:equivalence-inferiority")
md(R["equivalence-inferiority"])
md(r'''
## prediction-interval

> The 95% PI[-0.82, -0.05] around the original correlation (r = -.45) is very wide ... However, it does
> not include the replication result (r = .02)
''')
code(r'''
for n1, n2 in ((N1, N2), (N1 + 1, N2 + 1)):
    low, high = ab.prediction_interval(r1, n1, n2)
    print(f"[n = {n1} and {n2}] 95% PI {low:.4f} to {high:.4f}; study 2 r = {r2:.4f} outside: {not low <= r2 <= high}")
low, high = ab.prediction_interval(-0.45, N1, N2)
print(f"[from the printed r = -.45] {low:.4f} to {high:.4f}")
pi = ab.prediction_interval(r1, N1, N2)
''', "claim:prediction-interval")
md(R["prediction-interval"])
md(r'''
## replication-bayes-factor

> This replication Bayes factor expresses that the data are BF0r = 9.66 times more likely under H0 than
> under Hr.
''')
code(r'''
for name in ("dataset", "task logs"):
    r, _ = study2_r(versions[name])
    print(f"[{name}] r = {r:.4f}: BF0r = {ab.replication_bf0r(r1, N1, r, N2):.2f} with n = 33 and 39; {ab.replication_bf0r(r1, N1 + 1, r, N2 + 1):.2f} with 34 and 40")
bf = ab.replication_bf0r(r1, N1, r2, N2)
print("Tolerance: 8.69 to 10.63")
print("\nHow BF0r depends on the correlation of study 2:")
print(pd.Series({r: ab.replication_bf0r(r1, N1, r, N2) for r in (0.0, 0.02, 0.03, 0.04, 0.06, 0.08)}).round(2).to_string())
''', "claim:replication-bayes-factor")
md(R["replication-bayes-factor"])
md(r'''
## meta-analysis

> The meta-analytic estimate of the correlation is r = -0.20, 95%CI[-0.42, 0.04], p = .094
''')
code(r'''
for name in ("dataset", "task logs"):
    r, _ = study2_r(versions[name])
    for n1, n2 in ((N1, N2), (N1 + 1, N2 + 1)):
        print(f"[{name}, n = {n1} and {n2}] r = %.4f, 95%% CI %.3f to %.3f, p = %.3f" % ab.meta_analysis(r1, n1, r, n2))
meta = ab.meta_analysis(r1, N1, r2, N2)
''', "claim:meta-analysis")
md(R["meta-analysis"])
md(r'''
## pooled-correlation

> The partial correlation based on the pooled data is r(71) = -.18. Thus, the correlation across a
> combination of both samples is a lot smaller than in the first study, and slightly smaller still than
> the meta-analytic estimate
''')
code(r'''
lag3_1 = ab.with_lag3(cells1)
change1_lag3 = ab.change_scores(lag3_1, "tDCS", 3, 10)
order_codes = pd.concat([order1, order.map({"anodal": 1.0, "cathodal": 2.0})])
def pooled_r(c):
    return ab.partial_correlation(pd.concat([change1_lag3, ab.change_scores(c)]), order_codes)

for name in ("dataset", "task logs"):
    r, _ = pooled_r(versions[name])
    print(f"[{name}] pooled r(71) = {r:.4f} over {len(order_codes)} participants, 95% CI {np.round(ab.fisher_ci(r, 73), 3)} (n = 73); {np.round(ab.fisher_ci(r, 74), 3)} (n = 74)")
r_pooled, _ = pooled_r(main)
print(f"Smaller in size than study 1 ({r1:.3f}): {abs(r_pooled) < abs(r1)}; than the meta-analytic estimate ({meta[0]:.3f}): {abs(r_pooled) < abs(meta[0])}")
print(f"Study 1 alone with the lag 3 condition: r = {ab.partial_correlation(change1_lag3, order1)[0]:.3f}")
''', "claim:pooled-correlation")
md(R["pooled-correlation"])
md(r'''
## pooled-lag3-comparable

> The resulting T2|T1 accuracies at lag 3 are very comparable across the two studies (study 1: M = 0.65,
> SD = 0.26; study 2: M = 0.64, SD = 0.24).

Readings: (a) lag 3 alone, as written, (b) both lags together.
''')
code(r'''
for label, one, two in (("(a) lag 3 alone", lag3_1[lag3_1.lag == 3], main[main.lag == 3]), ("(b) both lags", lag3_1, main)):
    print(f"{label}: study 1 M = {one.T2T1.mean():.4f}, SD = {one.T2T1.std():.3f}; study 2 M = {two.T2T1.mean():.4f}, SD = {two.T2T1.std():.3f}; difference {two.T2T1.mean() - one.T2T1.mean():+.4f}")
print("Tolerance: study 1 0.585 to 0.715, study 2 0.576 to 0.704")
print(f"Long lags: study 1 lag 10 {lag3_1[lag3_1.lag == 10].T2T1.mean():.3f}, study 2 lag 8 {main[main.lag == 8].T2T1.mean():.3f}")
''', "claim:pooled-lag3-comparable")
md(R["pooled-lag3-comparable"])
md(r'''
## fig5-larger-spread-study1

> Indeed, from Fig 5 it seems that the previous sample had a larger spread, at least in the change scores
> for AB magnitude.
''')
code(r'''
spread = pd.DataFrame({(study, f): getattr(d, "std")() if f == "SD" else d.max() - d.min()
                       for study, d in (("study 1", change1_lag3), ("study 2", change)) for f in ("SD", "range")})
print(spread.round(4).to_string())
for f in ("SD", "range"):
    print(f"{f} larger in study 1:", (spread[("study 1", f)] > spread[("study 2", f)]).to_dict())

fig, ax = plt.subplots(figsize=(4.4, 4.2), layout="constrained")
ax.axhline(0, color="#bbbbbb", lw=0.8)
ax.axvline(0, color="#bbbbbb", lw=0.8)
for d, colour, marker, label in ((change1_lag3, ORANGE, "o", "study 1"), (change, BLUE, "^", "study 2")):
    ax.scatter(d.anodal, d.cathodal, s=38, color=colour, marker=marker, edgecolor="white", linewidth=1, label=label)
ax.set(xlabel="AB change, anodal session", ylabel="AB change, cathodal session", xlim=(-0.4, 0.4), ylim=(-0.4, 0.4), aspect="equal", title=f"tDCS minus baseline, pooled partial r = {r_pooled:.2f}")
ax.legend(frameon=False, loc="upper left")
plt.show()
print("Points outside the axes:", int((pd.concat([change1_lag3, change]).abs() > 0.4).any(axis=1).sum()))
''', "claim:fig5-larger-spread-study1")
md(R["fig5-larger-spread-study1"])
md(r'''
## overall-not-replicated

> In sum, all the analyses we conducted seem to support the same conclusion ... that the current study is
> not a successful replication of the previous

Judged on the decisions of the claims above.
''')
code(r'''
ci_pooled = ab.fisher_ci(r_pooled, 73)
decisions = {
    f"(1) study 2 correlation not significant, p = {p2:.3f}": p2 >= 0.05,
    f"(2) inferiority test significant, p = {p_inferior:.3f}": p_inferior < 0.05,
    f"(3) r = {r2:.3f} outside the prediction interval {pi[0]:.3f} to {pi[1]:.3f}": not pi[0] <= r2 <= pi[1],
    f"(4) BF0r = {bf:.2f} above 1": bf > 1,
    f"(5) meta-analysis not significant, p = {meta[3]:.3f}": meta[3] >= 0.05,
    f"(6) pooled 95% CI {ci_pooled[0]:.3f} to {ci_pooled[1]:.3f} includes 0": ci_pooled[0] < 0 < ci_pooled[1]}
for text, holds in decisions.items():
    print(text, "->", bool(holds))
print("Decisions that hold:", sum(map(bool, decisions.values())), "of 6")

rows = [("Study 1", r1, ab.fisher_ci(r1, N1), "95% CI"), ("Study 2", r2, ab.fisher_ci(r2, N2), "95% CI"), ("Inferiority test", r2, ab.fisher_ci(r2, N2, 0.9), "90% CI"),
        ("Prediction interval", r1, pi, "95% PI"), ("Meta-analysis", meta[0], meta[1:3], "95% CI"), ("Pooled data", r_pooled, ci_pooled, "95% CI")]
fig, ax = plt.subplots(figsize=(7, 3), layout="constrained")
ax.axvline(0, color="#bbbbbb", lw=0.8)
for y, (label, r, (low, high), kind) in enumerate(rows):
    ax.plot([low, high], [y, y], color="#666666", lw=2)
    ax.plot(r, y, "o", ms=8, color=BLUE, markeredgecolor="white")
    ax.text(0.62, y, f"{r:.2f}, {kind} {low:.2f} to {high:.2f}", va="center")
ax.plot(-r33, 2, "x", color="#191919", ms=7)
ax.set(yticks=range(len(rows)), yticklabels=[x[0] for x in rows], xlim=(-1, 1.25), xticks=[-1, -0.5, 0, 0.5], xlabel="correlation (x: minus r33%)")
ax.invert_yaxis()
plt.show()
''', "claim:overall-not-replicated")
md(R["overall-not-replicated"])
md(r'''
## s1-side-effects

> S1 Table: number of reports of tDCS side effects, out of 89 sessions.

Data from OSF, not from the dataset. Excluded participants are included, as in the paper's appendix.
''')
code(r'''
import io
effects = pd.read_csv(io.StringIO(ab.osf_text(OSF_FILES["tDCS_AE.csv"])), sep=";")
SENSATIONS = ["itching", "tingling", "burning", "pain", "headache", "fatigue", "dizziness", "nausea"]
print("Sessions with a questionnaire:", effects.stimulation.value_counts().to_dict(), "; missing ratings:", int(effects[SENSATIONS].isna().sum().sum()))
counts = (effects.set_index("stimulation")[SENSATIONS] > 0).groupby(level=0).sum().T.sort_values("anodal", ascending=False)
print(counts.to_string())
for stim in ab.STIMS:
    ranked = counts[stim].sort_values()
    print(f"{stim}: highest {ranked.index[-1]}; three lowest {sorted(ranked.index[:3])} (at most {ranked.iloc[2]}, the next {ranked.iloc[3]})")
''', "claim:s1-side-effects")
md(R["s1-side-effects"])
md(R["summary"])
PY
cat > $TMPDIR/s/all.py <<'PY'
import collections
R=collections.defaultdict(lambda:"**Result: TODO.**")
import os
p=os.path.join(os.environ["TMPDIR"],"s/results.py")
if os.path.exists(p): exec(open(p).read())
exec(open(os.path.join(os.environ["TMPDIR"],"s/cells.py")).read())
PY
. $TMPDIR/v/bin/activate; cat > entries/reteig-2022/entry.yaml <<'E'
schema_version: 1
name: reteig-2022
type: reproduction
title: Effects of tDCS on the attentional blink, a replication (Reteig et al. 2022)
description: Tests the findings of Reteig, Newman, Ridderinkhof and Slagter (2022) on OpenNeuro dataset
  ds001810, the EEG of 40 participants who did an attentional blink task before, during and after anodal
  and cathodal tDCS. Behaviour is read from the event codes. It repeats the analyses of variance of T1
  and T2 accuracy, the correlation between the effects of anodal and cathodal tDCS, and the tests of
  whether that correlation replicates the original study, whose data come from the authors' OSF project.
license: Apache-2.0
notebooks:
- path: reproduce_reteig_2022.ipynb
  title: Reproducing Reteig et al. (2022) from OpenNeuro ds001810
  runtime_minutes: 3
helpers:
- ab_tdcs.py
related:
- id: openneuro:ds001810/1.1.0
  relation: uses_data
- id: doi:10.1371/journal.pone.0262718
  relation: reproduces
E
python $TMPDIR/s/build.py $TMPDIR/s/all.py && cp entries/reteig-2022/ab_tdcs.py $TMPDIR/nbrun_ab.py; mkdir -p $TMPDIR/run && cp entries/reteig-2022/{ab_tdcs.py,reproduce_reteig_2022.ipynb} $TMPDIR/run/ && cd $TMPDIR/run && time timeout 600 jupyter execute --inplace reproduce_reteig_2022.ipynb 2>&1 | tail -30
cat > $TMPDIR/s/show.py <<'E'
import nbformat,sys
for c in nbformat.read(sys.argv[1],4).cells:
    if c.cell_type=="code":
        print("=====",c.metadata.get("tags"))
        for o in c.outputs:
            if o.output_type=="stream": print(o.text)
            elif o.output_type=="error": print("ERR",o.evalue)
E
python $TMPDIR/s/show.py reproduce_reteig_2022.ipynb > ../out.txt; wc ../out.txt; head -c 24000 ../out.txt
```

```
[32m--> [39m[32m402[39m         [38;5;28;01mraise[39;00m [38;5;28mself[39m._exception
[32m    403[39m     [38;5;28;01mfinally[39;00m:
[32m    404[39m         [38;5;66;03m# Break a reference cycle with the exception in self._exception[39;00m
[32m    405[39m         [38;5;28mself[39m = [38;5;28;01mNone[39;00m

[36mFile [39m[32m/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/thread.py:59[39m, in [36m_WorkItem.run[39m[34m(self)[39m
[32m     56[39m     [38;5;28;01mreturn[39;00m
[32m     58[39m [38;5;28;01mtry[39;00m:
[32m---> [39m[32m59[39m     result = [30;43mself[39;49m[30;43m.[39;49m[30;43mfn[39;49m[30;43m([39;49m[30;43m*[39;49m[30;43mself[39;49m[30;43m.[39;49m[30;43margs[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43m*[39;49m[30;43m*[39;49m[30;43mself[39;49m[30;43m.[39;49m[30;43mkwargs[39;49m[30;43m)[39;49m
[32m     60[39m [38;5;28;01mexcept[39;00m [38;5;167;01mBaseException[39;00m [38;5;28;01mas[39;00m exc:
[32m     61[39m     [38;5;28mself[39m.future.set_exception(exc)

[36mFile [39m[32m/tmp/claude-1001/run/ab_tdcs.py:178[39m, in [36mosf_logs.<locals>.<lambda>[39m[34m(f)[39m
[32m    176[39m         found.append((([38;5;28mint[39m(m[[32m1[39m]), [33m"[39m[33manodal[39m[33m"[39m [38;5;28;01mif[39;00m m[[32m2[39m] == anodal [38;5;28;01melse[39;00m [33m"[39m[33mcathodal[39m[33m"[39m, m[[32m3[39m]), item))
[32m    177[39m [38;5;28;01mwith[39;00m ThreadPoolExecutor([32m6[39m) [38;5;28;01mas[39;00m pool:
[32m--> [39m[32m178[39m     texts = [38;5;28mlist[39m(pool.map([38;5;28;01mlambda[39;00m f: [30;43mosf_text[39;49m[30;43m([39;49m[30;43mf[39;49m[30;43m[[39;49m[30;43m1[39;49m[30;43m][39;49m[30;43m)[39;49m, found))
[32m    179[39m parts = []
[32m    180[39m [38;5;28;01mfor[39;00m (block, _), text [38;5;129;01min[39;00m [38;5;28mzip[39m(found, texts):

[36mFile [39m[32m/tmp/claude-1001/run/ab
[... 55 more lines not kept]
```

**Agent**

OSF's file server rate-limits too (HTTP 429), so a full log download can't be a hard requirement. I'm checking the limit's headers before choosing a design.

**Agent calls Bash**

```bash
cd $TMPDIR; for i in 1 2 3; do curl -s -D - -o /dev/null "https://files.osf.io/v1/resources/rju7f/providers/osfstorage/5c98a15a74462c0017af119d?version=1" -m 20 | grep -iv "cookie\|policy"; sleep 12; done; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; python - <<'E'
p="entries/reteig-2022/ab_tdcs.py";s=open(p).read()
a=s.index("def osf_listing()");b=s.index("def study1_cells")
s=s[:a]+'''def _osf_folder(path: str, tries: int = 7) -> list[dict]:
    return [x["attributes"] for x in get(OSF + path.lstrip("/") + "?meta=", tries).json()["data"]]


def osf_listing() -> dict[str, dict]:
    """The items at the top of the OSF component's data folder, by name, with sha256 and version."""
    top = [a for a in _osf_folder("") if a["name"] == "data"][0]
    return {a["name"]: a for a in _osf_folder(top["path"])}


def osf_text(item: dict, tries: int = 12) -> str:
    return get(OSF + item["path"].lstrip("/") + "?version=1", tries).text


def osf_logs(listing: dict, subjects, minutes: float = 12) -> tuple[pd.DataFrame, list]:
    """The task logs of study 2, and the blocks whose log could not be fetched.

    Files of one block are joined, as the paper's loader does. OSF limits the rate of requests, so
    this waits and asks again, for at most `minutes` in all. The logs only check the dataset, so a
    log that cannot be had does not stop the run.
    """
    deadline = time.time() + minutes * 60

    def patient(function, item):
        while time.time() < deadline:
            try:
                return function(item, 1)
            except OSError:
                time.sleep(4)
        return None

    names = [f"S{s:02d}" for s in sorted(subjects)]
    with ThreadPoolExecutor(4) as pool:
        folders = list(pool.map(lambda n: patient(_osf_folder, listing[n]["path"]), names))
        found, missing = [], []
        for s, items in zip(sorted(subjects), folders):
            if items is None:
                missing += [(s, stim, block) for stim in STIMS for block in BLOCKS]
            for item in sorted(items or [], key=lambda a: a["name"]):
                m = re.fullmatch(r"AB_S\\d+_\\d([BDI])_(pre|tDCS|post)\\d*\\.txt", item["name"])
                if m:
                    anodal = "B" if s <= 21 else "D"
                    found.append(((s, "anodal" if m[1] == anodal else "cathodal", m[2]), item))
        texts = list(pool.map(lambda f: patient(osf_text, f[1]), found))
    missing += [block for (block, _), text in zip(found, texts) if text is None]
    parts = []
    for (block, _), text in zip(found, texts):
        if block in missing:
            continue
        d = pd.read_csv(io.StringIO(text), sep="\\t")
        if len(d):
            parts.append(pd.DataFrame({"sub": block[0], "stim": block[1], "block": block[2],
                                       "lag": d.lag.astype(int), "T1": d.T1acc.astype(float),
                                       "T2": d.T2acc.astype(float)}))
    return pd.concat(parts, ignore_index=True), sorted(set(missing))


'''+s[b:]
s=s.replace("        time.sleep(min(2 ** attempt, 30))","        if attempt < tries - 1:\n            time.sleep(min(2 ** attempt, 30))")
open(p,"w").write(s)
p="/tmp/claude-1001/s/cells.py" if False else __import__("os").environ["TMPDIR"]+"/s/cells.py";s=open(p).read()
s=s.replace('osf[f"/data/{k}"]','osf[k]').replace('''logs = ab.osf_logs(osf, set(kept))
''','''text1, text_effects = (ab.osf_text(OSF_FILES[k]) for k in ["AB-tDCS_study1.txt", "tDCS_AE.csv"])
for name, text in (("AB-tDCS_study1.txt", text1), ("tDCS_AE.csv", text_effects)):
    print(f"{name}: sha256 of what was read {hashlib.sha256(text.encode()).hexdigest()}")
at = time.time()
logs, not_fetched = ab.osf_logs(osf, set(kept))
print(f"Task logs read in {time.time() - at:.0f} s for {logs.groupby(ab.KEYS).ngroups} of 240 blocks; not fetched from OSF: {not_fetched or 'none'}")
''')
a=s.index("def aligned(");b=s.index("from difflib import");s=s[:a]+s[b:]
s=s.replace('''for block, t in data.groupby(ab.KEYS):
    a, b =''','''for block, t in data.groupby(ab.KEYS):
    if block in not_fetched:
        continue
    a, b =''')
s=s.replace('from_logs = ab.cells(logs)\n','''in_place = used[[k in not_fetched for k in zip(used["sub"], used["stim"], used["block"])]]  # normally empty
from_logs = ab.cells(pd.concat([logs, in_place[logs.columns]], ignore_index=True))
''')
s=s.replace('ab.osf_text(OSF_FILES["AB-tDCS_study1.txt"])','text1').replace('io.StringIO(ab.osf_text(OSF_FILES["tDCS_AE.csv"]))','io.StringIO(text_effects)')
s=s.replace('in_log = versus.log_lines.sum() - versus.complete.sum()\nprint(f"In the 240 blocks analysed','in_log = versus.log_lines.sum() - versus.complete.sum()\nprint(f"In the {len(versus)} blocks compared')
open(p,"w").write(s)
E
python $TMPDIR/s/build.py $TMPDIR/s/all.py
cp entries/reteig-2022/{ab_tdcs.py,reproduce_reteig_2022.ipynb} $TMPDIR/run/
cat >> $TMPDIR/run/ab_tdcs.py <<'E'


# DEVELOPMENT ONLY, in a scratch copy: use logs already fetched.
import json as _j, os as _o
_d = _j.load(open(_o.environ["TMPDIR"] + "/osf.json"))
def osf_logs(listing, subjects):
    P, bad = {}, []
    for k, t in sorted(_d.items()):
        m = re.search(r"/AB_S(\d+)_\d([BDI])_(pre|tDCS|post)\d*\.txt$", k)
        if m and int(m[1]) in subjects:
            b = (int(m[1]), "anodal" if m[2] == ("B" if int(m[1]) <= 21 else "D") else "cathodal", m[3])
            if t is None: bad.append(b); continue
            x = pd.read_csv(io.StringIO(t), sep="\t")
            if len(x): P.setdefault(b, []).append(pd.DataFrame({"sub": b[0], "stim": b[1], "block": b[2], "lag": x.lag.astype(int), "T1": x.T1acc.astype(float), "T2": x.T2acc.astype(float)}))
    return pd.concat([y for v in P.values() for y in v], ignore_index=True), sorted(bad)
E
cd $TMPDIR/run; (timeout 300 jupyter execute --inplace reproduce_reteig_2022.ipynb > nb.log 2>&1; tail -5 nb.log) ; python $TMPDIR/s/show.py reproduce_reteig_2022.ipynb > ../out.txt; wc ../out.txt; head -c 27000 ../out.txt; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; mkdir -p lt; cp ~/work/encore-registry/encore-registry/entries/reteig-2022/ab_tdcs.py lt/; cat > lt/t.py <<'E'
import time,ab_tdcs as ab
t=time.time();l=ab.osf_listing();EX={3,14,25,29,31,38,42,43,46}
x,m=ab.osf_logs(l,set(range(1,50))-EX);print(len(x),x.groupby(ab.KEYS).ngroups,m,time.time()-t);x.to_pickle("logs.pkl")
E
timeout 900 python lt/t.py
```

```
[NbClientApp] Executing reproduce_reteig_2022.ipynb
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbClientApp] Executing notebook with kernel: python3
[NbClientApp] Save executed results to reproduce_reteig_2022.ipynb
  499  3843 27113 ../out.txt
===== None
3012 files in ds001810 1.1.0; 263 event files read in 11 s

===== ['sanity']
dataset_description.json: id fb65875d66b28d2715ef571f8d006bbe6bc05538
README: id 7bb3821842e84dabc35131481bbae13ee2a1dfdf
participants.tsv: id e8c05315c49c53843d6b6035d2d4b14503edcd07
task-attentionalblink_events.json: id e0da83c75febe0ca0d1716816f8373cdf7da5141
sourcedata/S07/S07_2D_post.bdf: id MD5E-s136366592--2ebb3578c20cde02be0cd6ed68c49b2d.bdf
sha256 over the names and ids of the 263 event and 47 session files: a748483939317f46a20c4ff425fa5a0d49b90636489ed264ae0e42af253cc64f

Participants: 47 (paper: 48 took part); two visits: 41, one visit: 6
One visit only: [25, 29, 31, 38, 43, 46] ; ids 1 to 49 not in the dataset: [14, 42]

T1 accuracy at the first visit, lowest ten (the paper excludes below 0.63):
[... 483 more lines not kept]
```

```
46998 240 [] 353.1194257736206
Shell cwd was reset to
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; python - <<'E'
import os
p=os.environ["TMPDIR"]+"/s/cells.py";s=open(p).read()
s=s.replace('''late = {b: c[c != 0][:3].tolist() for b, (c, _) in codes.items() if 254 not in c[c != 0][:2]}
print("Blocks that do not start with the start code 254 (first three codes):", late)''','''late = {b: c[c != 0][:3].tolist() for b, (c, _) in codes.items() if 254 not in c[:np.flatnonzero(np.isin(c, [23, 28]))[0]]}
print("Blocks with no start code (254) before the first letter stream, and their first three codes:", late)''')
s=s.replace("# One recording starts after the task did. In every other baseline block the codes start with 254 and 10.","# One recording starts after the task did: it lacks the start code, and the first 37 trials of the log.")
s=s.replace('.drop(columns="source").round(1).to_string(index=False)','.drop(columns="source").to_string(index=False, float_format="%.1f")')
s=s.replace('int(effects[SENSATIONS].isna().sum().sum()))','int(effects.dropna(subset="stimulation")[SENSATIONS].isna().sum().sum()),\n      "; rows without a session:", int(effects.stimulation.isna().sum()))')
open(p,"w").write(s)
E
cat >> $TMPDIR/run/dev.txt <<'E'
E
cat > $TMPDIR/s/results.py <<'PY'
def res(k,t): R[k]="**Result: "+t.strip()
res("trial-counts",r'''
reproduced.** The mean is 129.6 lag 3 trials and 65.0 lag 8 trials per block, both within 10% of 130 and
65. The SDs (17.5 and 8.7) and ranges (78 to 162 and 39 to 86) are those printed to within one trial.
The authors' logs give the printed maxima of 163 and 87, so the difference is the answers without a
code.''')
res("table1-t2-accuracy",r'''
reproduced.** All 24 means are within tolerance, and none differs from the printed one by more than
0.0022. The SDs differ by at most 0.0020. From the authors' logs the same code gives all 24 means to
three decimals.''')
res("t2-lag-effect",r'''
reproduced.** T2|T1 accuracy is 0.830 at lag 8 and 0.445 at lag 3, F(1, 38) = 432.55, p = 2.3e-22,
generalized eta squared 0.633, and it is higher at lag 8 in all 40 participants. The legend's remark
that lag 8 is on par with T1 fits: T1 accuracy at lag 8 is also 0.830.''')
res("t2-no-group-tdcs-effect",r'''
reproduced.** Block x Stimulation x Lag is not significant, F(1.75, 66.64) = 2.66, p = .084, generalized
eta squared .001.''')
res("t2-four-way-interaction",r'''
reproduced.** Session order x Block x Stimulation x Lag gives F(1.75, 66.64) = 7.11, p = .0024.''')
res("t2-learning-across-sessions",r'''
reproduced, under reading (b).** The interaction has F(1, 38) = 5.95, p = .020. In the baseline block
accuracy rises by 0.067 at lag 3 and falls by 0.003 at lag 8 from the first to the second session. The
fall at lag 8 is very small (19 of 40 participants). Over the three blocks, reading (a), lag 3 rises
by 0.034 and lag 8 rises too, by 0.005. The blink gets smaller under both readings (by 0.069 and 0.029).''')
res("t2-learning-stronger-anodal-first",r'''
reproduced.** At baseline the blink shrinks by 0.096 in the anodal-first group and by 0.048 in the
cathodal-first group, and lag 3 accuracy rises by 0.090 and 0.048. Over three blocks this holds for lag
3 accuracy (0.047 and 0.023) but not for AB magnitude (0.024 and 0.032). With both measures the largest
difference between the anodal and cathodal session is in the baseline block. So three of the four
combinations fit the claim.''')
res("t2-session-order-by-stimulation",r'''
reproduced.** Session order x Stimulation has F(1, 38) = 5.61, p = .023. The main effects of Session order
(p = .568), Block (p = .378) and Stimulation (p = .119) are not significant.''')
res("t1-mean-accuracy",r'''
reproduced.** Mean T1 accuracy is 81.9%.''')
res("t1-lag-effect",r'''
reproduced.** T1 accuracy is 0.807 at lag 3 and 0.830 at lag 8, a difference of 0.023, F(1, 38) = 28.62,
p = 4.4e-06. It is lower at lag 3 in 33 of 40 participants.''')
res("t1-block-effect",r'''
reproduced.** Block has F(1.87, 70.95) = 6.51, p = .003, and T1 accuracy falls at each step, from 0.833 to
0.814 to 0.809. Both readings hold.''')
res("t1-decrease-across-sessions",r'''
reproduced.** Session order x Stimulation has F(1, 38) = 11.11, p = .002. Mean T1 accuracy is 0.837 in the
first session and 0.801 in the second, and lower in the second in 30 of 40 participants.''')
res("t1-no-group-tdcs-effect",r'''
reproduced.** Block x Stimulation has F(1.93, 73.45) = 0.24, p = .776, and Block x Stimulation x Lag has
F(1.86, 70.75) = 0.30, p = .724.''')
res("t1-order-block-stimulation",r'''
reproduced.** Session order x Block x Stimulation has F(1.93, 73.45) = 10.05, p = .0002.''')
res("fig4-no-correlation-tdcs",r'''
reproduced.** The partial correlation is r(37) = .07, p = .661, 95% CI -.25 to .38. It is positive and
within tolerance, but does not round to the printed .02. From the authors' logs it is .02 (p = .889; the
paper prints .899). No single participant explains the difference: the 40 single replacements move r by
-.011 to .002 and add up to -.049.''')
res("fig4-no-correlation-post",r'''
reproduced.** For the post block r(37) = .09, p = .582. The figure prints .08 and .616, and the logs give
.08 and .613.''')
res("no-signal-inconsistent",r'''
reproduced.** The 95% CI is -.25 to .38. It includes 0 and excludes -.45, with n of 39 or 40.''')
res("study1-negative-correlation",r'''
reproduced.** In the study 1 data r(31) = -.45, p = .009, 95% CI -.68 to -.12, the printed values.''')
res("equivalence-inferiority",r'''
reproduced.** r33% is .267 and the one-sided p is .019 (90% CI -.20 to .33, which excludes -.267). The paper
prints p = .038, and the authors' logs give .037. With n of 34 and 40 p is also .019.''')
res("prediction-interval",r'''
reproduced.** The interval is -.824 to -.052, both bounds within tolerance, and the study 2 correlation of
.07 is outside. With n of 34 and 40 the bounds are -.819 and -.058, also within tolerance.''')
res("replication-bayes-factor",r'''
partially reproduced.** BF0r is 13.6, outside the tolerance of 8.69 to 10.63 and above 3. The direction is
the paper's, with stronger evidence for no correlation. The function is not the cause: with the
correlation from the authors' logs it gives 9.80, close to the printed 9.66. The cause is the
correlation of study 2, .073 from the event codes against .023 from the logs, and BF0r changes fast with
it (9.6 at r = .02, 12.6 at r = .06). With n of 34 and 40 BF0r is 14.6.''')
res("meta-analysis",r'''
reproduced.** The estimate is r = -.18, 95% CI -.40 to .06, p = .148. The paper prints -.20 and p = .094,
and the authors' logs give -.20 and .096.''')
res("pooled-correlation",r'''
reproduced.** Over 74 participants r(71) = -.16, 95% CI -.37 to .08, which includes 0. It is smaller in size
than the study 1 correlation (-.45) and than the meta-analytic estimate (-.18). The logs give the
printed -.18.''')
res("pooled-lag3-comparable",r'''
reproduced, under reading (b) only.** Over both lags the means are 0.654 (SD 0.260) and 0.637 (SD 0.242),
the printed 0.65 (0.26) and 0.64 (0.24). The printed numbers are therefore not lag 3 accuracy. At lag 3
alone, reading (a), the means are 0.428 and 0.445. They are 0.017 apart, so the two studies are close at
lag 3 as well.''')
res("fig5-larger-spread-study1",r'''
reproduced.** The change scores spread more in study 1 in both sessions, by SD (0.110 and 0.103 against 0.085
and 0.079) and by range (0.434 and 0.481 against 0.380 and 0.387).''')
res("overall-not-replicated",r'''
reproduced.** All six decisions hold.''')
res("s1-side-effects",r'''
reproduced.** Tingling was reported in 35 anodal and 38 cathodal sessions, the printed counts, and is the most
frequent in both. Pain, dizziness and nausea are the three rarest (at most 5 anodal and 6 cathodal
sessions).''')
R["summary"]=r'''
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

| Claim | Data | Outcome |
|---|---|---|
| trial-counts | dataset | reproduced |
| table1-t2-accuracy | dataset | reproduced |
| t2-lag-effect | dataset | reproduced |
| t2-no-group-tdcs-effect | dataset | reproduced |
| t2-four-way-interaction | dataset | reproduced |
| t2-learning-across-sessions | dataset | reproduced |
| t2-learning-stronger-anodal-first | dataset | reproduced |
| t2-session-order-by-stimulation | dataset | reproduced |
| t1-mean-accuracy | dataset | reproduced |
| t1-lag-effect | dataset | reproduced |
| t1-block-effect | dataset | reproduced |
| t1-decrease-across-sessions | dataset | reproduced |
| t1-no-group-tdcs-effect | dataset | reproduced |
| t1-order-block-stimulation | dataset | reproduced |
| fig4-no-correlation-tdcs | dataset | reproduced |
| fig4-no-correlation-post | dataset | reproduced |
| no-signal-inconsistent | dataset | reproduced |
| equivalence-inferiority | dataset | reproduced |
| prediction-interval | with inputs | reproduced |
| replication-bayes-factor | with inputs | partially reproduced |
| meta-analysis | with inputs | reproduced |
| pooled-correlation | with inputs | reproduced |
| pooled-lag3-comparable | with inputs | reproduced |
| fig5-larger-spread-study1 | with inputs | reproduced |
| overall-not-replicated | with inputs | reproduced |
| study1-negative-correlation | elsewhere | reproduced |
| s1-side-effects | elsewhere | reproduced |

**How the analysis differs from the paper's.** The paper reads the task program's logs. This notebook
reads the event codes of the EEG files, which lack an answer for 0.6% of trials. Trials without both
codes are left out. The ANOVA and the replication statistics are written in Python from the formulas of
the R packages the paper used. On the authors' logs they give the paper's numbers or come close to them.

**What was found about the dataset.**

- The event codes agree with the authors' logs on every trial that has both answer codes.
- 311 of 51144 letter streams lack one or both answer codes, 200 of them the last of their block.
- The baseline recording of sub-39's anodal visit starts late and lacks the first 37 trials. The codes
  of sub-23's cathodal tDCS block lack two trials that are in the log.
- sub-07's cathodal post block has no BIDS files. Its source recording can be read, and was used here.
- Two of the acquisition times are wrong (sub-04 and sub-22), and the others are about 21 minutes after
  the recording started, near its end.
- The participants left out of the paper's sample are not marked. sub-03 has both visits and is one of them.
- The dataset does not name its paper.

**What was found about the paper.** The accuracies printed as "at lag 3" for the two studies are means
over both lags. The decline of lag 8 accuracy across sessions holds in the baseline block only, and is
0.003 there.
'''
PY
python - <<'E'
import os
T=os.environ["TMPDIR"];s=open("entries/reteig-2022/ab_tdcs.py").read()
open(T+"/run/ab_tdcs.py","w").write(s+'''

# scratch copy only: logs fetched a minute ago by this same function
def osf_logs(listing, subjects):
    return pd.read_pickle(__import__("os").environ["TMPDIR"] + "/logs.pkl"), []
''')
E
python $TMPDIR/s/build.py $TMPDIR/s/all.py; cp entries/reteig-2022/*.ipynb $TMPDIR/run/
(python tools/entry.py lock entries/reteig-2022 2>&1 | tail -3) & (cd $TMPDIR/run; timeout 200 jupyter execute --inplace reproduce_reteig_2022.ipynb > nb.log 2>&1; python $TMPDIR/s/show.py reproduce_reteig_2022.ipynb > ../out2.txt); wait
diff $TMPDIR/out.txt $TMPDIR/out2.txt; tail -8 $TMPDIR/out2.txt
python - <<'E'
import nbformat,base64,os
T=os.environ["TMPDIR"];k=0
for c in nbformat.read(T+"/run/reproduce_reteig_2022.ipynb",4).cells:
    for o in c.get("outputs",[]):
        if "data" in o and "image/png" in o.data: k+=1;open(f"{T}/f{k}.png","wb").write(base64.b64decode(o.data["image/png"]))
import matplotlib.pyplot as p
f,a=p.subplots(2,2,figsize=(16,11))
for i,x in enumerate(a.flat): x.imshow(p.imread(f"{T}/f{i+1}.png"));x.axis("off")
p.tight_layout();p.savefig(T+"/figs.png",dpi=70);print(k)
E
```

```
wrote reteig-2022/requirements.lock.txt (Python 3.13, with hashes)
2c2
< 3012 files in ds001810 1.1.0; 263 event files read in 11 s
---
> 3012 files in ds001810 1.1.0; 263 event files read in 14 s
60a61
> Task logs read in 0 s for 240 of 240 blocks; not fetched from OSF: none
62d62
< Task logs read in 0 s for 236 of 240 blocks; not fetched from OSF: [(28, 'cathodal', 'post'), (30, 'anodal', 'pre'), (40, 'cathodal', 'post'), (48, 'anodal', 'post')]
64,65c64
< 
< Blocks compared: 236; log lines 46186, coded trials with both answers 45897
---
> Blocks compared: 240; log lines 46998, coded trials with both answers 46705
80c79
< In the 236 blocks compared, the task logs hold 289 answered trials more than the codes
---
> In the 240 blocks compared, the task logs hold 293 answered trials more than the codes
83c82
< Blocks that do not start with the start code 254 (first three codes): {(4, 'cathodal', 'tDCS'): [1024, 1024, 1024], (39, 'anodal', 'pre'): [23, 31, 32]}
[... 204 more lines not kept]
```

**Agent**

Results with all 240 logs differ only in the third digit, so I'm updating those figures. Now checking the plots.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs.png"
}
```

Result: no output.

**Agent**

The plots are fine apart from overlapping lines in the first one, which I'll offset. Next I'm writing the README and attempt record, then running the entry for real.

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; python - <<'E'
import os
T=os.environ["TMPDIR"]
p=T+"/s/cells.py";s=open(p).read()
s=s.replace("ax.plot([0, 1], means","ax.plot([-0.05, 0.95] if stim == \"anodal\" else [0.05, 1.05], means")
s=s.replace("correlation (x: minus r33%)","correlation (cross: minus r33%)")
open(p,"w").write(s)
p=T+"/s/results.py";s=open(p).read()
for a,b in (("(p = .889; the\npaper prints .899)","(p = .888; the\npaper prints .899)"),(".08 and .613",".08 and .611"),("it gives 9.80, close","it gives 9.81, close")): assert a in s,a; s=s.replace(a,b)
open(p,"w").write(s)
E
sed -i 's/runtime_minutes: 3/runtime_minutes: 8/' entries/reteig-2022/entry.yaml
python $TMPDIR/s/build.py $TMPDIR/s/all.py
cat > entries/reteig-2022/README.md <<'E'
# Reteig, Newman, Ridderinkhof & Slagter (2022) from OpenNeuro ds001810

Tests the findings of [Reteig et al. (2022)](https://doi.org/10.1371/journal.pone.0262718) on
[OPENNEURO:ds001810](https://openneuro.org/datasets/ds001810/versions/1.1.0), snapshot 1.1.0. The dataset
is the EEG of an attentional blink task before, during and after anodal and cathodal tDCS. The paper
analyses only behaviour, which is read here from the event codes of the EEG files.

| Claims | Outcome |
|---|---|
| Trial counts, and the 24 means of Table 1 | Reproduced |
| ANOVA of T2\|T1 accuracy: attentional blink, no group effect of tDCS, four-way interaction, learning across sessions (six claims) | Reproduced |
| ANOVA of T1 accuracy: mean, lag, block and session effects, no group effect of tDCS (six claims) | Reproduced |
| The effects of anodal and cathodal tDCS are not correlated (Figure 4), and the result is "no signal, inconsistent" (three claims) | Reproduced |
| Inferiority test, prediction interval, meta-analysis, pooled correlation, and the conclusion that study 1 was not replicated | Reproduced |
| Replication Bayes factor BF0r = 9.66 | Partially reproduced: 13.6 |
| T2\|T1 accuracy of the pooled studies, and the larger spread in study 1 (Figure 5) | Reproduced |
| The correlation in study 1, and the side effects of S1 Table (data on OSF, not in the dataset) | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The Bayes factor differs because 0.6% of the trials have no answer code in the event files. That moves
the correlation of study 2 from .02 to .07, and the Bayes factor changes fast with it. With the
authors' own task logs the same code gives 9.81.

Checks made: the event codes against the task's timing and against the authors' task logs, trial by
trial (no trial with both codes disagrees); the polarity and order of the visits across four sources; the
paper's exclusion rule, which keeps the paper's 40 participants; and the sample's sex and age.

Data from outside the dataset come from the authors' OSF project,
[doi:10.17605/OSF.IO/Y6HSF](https://doi.org/10.17605/OSF.IO/Y6HSF): the accuracies of study 1, the side
effect questionnaire, and the task logs of study 2, which only check the event codes.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/reteig-2022-01.yaml`](../../attempts/reteig-2022-01.yaml).

- `reproduce_reteig_2022.ipynb`: the analysis. It takes about eight minutes, six of them for the task
  logs, as OSF limits the rate of requests.
- `ab_tdcs.py`: reading the event codes (from the event files, or from the Status channel of a source
  BDF file), the accuracies, the ANOVA and the replication statistics.
E
cat > $TMPDIR/s/rec.py <<'E'
import yaml,re
NB="reproduce_reteig_2022.ipynb"
DEV="Behaviour is read from the event codes of the EEG files, not from the task logs the paper used. A trial counts when both of its answers have a code, as the task program writes a line once both answers are given (M1). 293 answered trials of the logs are left out for lack of a code."
O=[]
def o(c,n,m=None,d=(),out="reproduced",base=True):
    x=dict(claim=c,outcome=out,notebook=NB,output="claim:"+c)
    if m is not None:x["measured"]=m
    x["notes"]=n
    d=([DEV] if base else [])+list(d)
    if d:x["deviations"]=d
    O.append(x)
PY="Computed in Python from the formulas of the R package the paper used, not with the package."
AN="The ANOVA is computed in Python (type III sums of squares, sum-to-zero contrasts), not with afex. On the authors' logs it gives the F values of Tables 2 and 3 to within 0.02, except for Lag on T2|T1 accuracy (432.33 against 432.11)."
READ="The criterion names readings the paper leaves open. All are shown in the notebook."
o("trial-counts","Lag 3 has 129.6 trials per block (SD 17.5, range 78 to 162) and lag 8 has 65.0 (SD 8.7, range 39 to 86), over 240 blocks. The paper prints SD 17, range 78 to 163, and SD 9, range 39 to 87. The authors' logs give 130.5 and 65.4 with the printed ranges.",[129.62,64.98])
T=[.396,.485,.470,.422,.825,.819,.854,.855,.414,.451,.460,.444,.788,.820,.830,.849,.438,.452,.453,.448,.783,.825,.840,.848]
o("table1-t2-accuracy","All 24 means are within tolerance and at most 0.0022 from the printed ones. SDs differ by at most 0.0020. From the authors' logs all 24 means equal the printed ones to three decimals.",T)
o("t2-lag-effect","F(1, 38) = 432.55, p = 2.3e-22, generalized eta squared 0.633. T2|T1 accuracy is 0.445 at lag 3 and 0.830 at lag 8, higher at lag 8 in 40 of 40 participants. T1 accuracy at lag 8 is 0.830, so the legend's remark that the two are on par fits.",d=[AN])
o("t2-no-group-tdcs-effect","Block x Stimulation x Lag, F(1.75, 66.64) = 2.66, p = .084, generalized eta squared .001.",d=[AN])
o("t2-four-way-interaction","F(1.75, 66.64) = 7.11, p = .0024, generalized eta squared .003.",d=[AN])
o("t2-learning-across-sessions","The interaction has F(1, 38) = 5.95, p = .020. Reading (b), the baseline block, matches, with lag 3 accuracy up by 0.067 and lag 8 down by 0.003 from the first to the second session. The fall at lag 8 is very small (19 of 40 participants). Under reading (a), the mean of the three blocks, lag 3 rises by 0.034 and lag 8 rises by 0.005, which alone would be partially reproduced. AB magnitude falls under both (0.069 and 0.029).",d=[AN,READ])
o("t2-learning-stronger-anodal-first","At baseline AB magnitude falls by 0.096 in the anodal-first and 0.048 in the cathodal-first group, and lag 3 accuracy rises by 0.090 and 0.048. Over three blocks lag 3 accuracy rises by 0.047 and 0.023, and AB magnitude falls by 0.024 and 0.032, against the claim. The largest difference between the anodal and cathodal session is in the baseline block with both measures (0.096 and 0.090, anodal first). Three of the four combinations fit.",d=[READ])
o("t2-session-order-by-stimulation","Session order x Stimulation, F(1, 38) = 5.61, p = .023. Main effects of Session order p = .568, Block p = .378, Stimulation p = .119.",d=[AN])
o("t1-mean-accuracy","81.9% (by participant 64.2 to 96.5%). It is 81.8% when T1 is taken from every trial with a T1 code.",81.88)
o("t1-lag-effect","F(1, 38) = 28.62, p = 4.4e-06. T1 accuracy is 0.807 at lag 3 and 0.830 at lag 8, a difference of 0.023, and lower at lag 3 in 33 of 40 participants.",d=[AN])
o("t1-block-effect","F(1.87, 70.95) = 6.51, p = .003. T1 accuracy is 0.833 at baseline, 0.814 during and 0.809 after tDCS, so both readings hold.",d=[AN,READ])
o("t1-decrease-across-sessions","F(1, 38) = 11.11, p = .002. Mean T1 accuracy is 0.837 in the first and 0.801 in the second session, lower in the second in 30 of 40 participants.",d=[AN])
o("t1-no-group-tdcs-effect","Block x Stimulation, F(1.93, 73.45) = 0.24, p = .776. Block x Stimulation x Lag, F(1.86, 70.75) = 0.30, p = .724. Main effect of Stimulation p = .983, not judged.",d=[AN])
o("t1-order-block-stimulation","F(1.93, 73.45) = 10.05, p = .0002, generalized eta squared .007.",d=[AN])
o("fig4-no-correlation-tdcs","r(37) = .07, p = .661, 95% CI -.25 to .38. It is positive and within tolerance but does not round to the printed .02. With the authors' logs r = .02, p = .888. The difference is spread over many participants. Leaving out one participant at a time, r runs from -.06 to .14 and p stays above .39.",0.0726)
o("fig4-no-correlation-post","r(37) = .09, p = .582, 95% CI -.23 to .40. With the authors' logs r = .08, p = .611.",0.0910)
o("no-signal-inconsistent","The 95% CI is -.25 to .38 with n = 39 and -.24 to .38 with n = 40. Both include 0 and exclude -.45.",d=["The interval uses n = 39, as the paper's code does (M5). The text gives 40, shown as a variant."])
N="Sample sizes are 33 and 39, as in the paper's code (M5). The variant with 34 and 40, the numbers in the text, is shown."
S1="The correlation of study 1 comes from the study 1 data on OSF."
o("study1-negative-correlation","r(31) = -.445, p = .0094, 95% CI -.68 to -.12, from 34 participants. Not a test of the dataset, which does not hold study 1.",-0.4454,base=False)
o("equivalence-inferiority","r33% = .267, one-sided p = .019, 90% CI -.20 to .33. The paper prints p = .038, and the authors' logs give .037. With n of 34 and 40, r33% = .263 and p = .019.",0.2673,[N,PY])
o("prediction-interval","The 95% PI is -.824 to -.052, and the study 2 correlation of .073 is outside. With n of 34 and 40 it is -.819 to -.058. The bounds rest on study 1 (OSF) and the sample sizes, not on the dataset's values.",[-0.8243,-0.0520],[N,PY,S1])
o("replication-bayes-factor","BF0r = 13.6, outside the tolerance (8.69 to 10.63) and above 3, in the paper's direction and stronger. The difference comes from the dataset's side. The study 2 correlation is .073 from the event codes and .023 from the authors' logs, and with the latter the same code gives 9.81. The study 1 correlation is the printed one. The cause is the trials without an answer code. With n of 34 and 40 BF0r is 14.6.",13.60,[N,PY,S1],"partially_reproduced")
o("meta-analysis","r = -.18, 95% CI -.40 to .06, p = .148. The paper prints -.20, -.42 to .04 and .094. The authors' logs give -.20, -.42 to .04 and .096. With n of 34 and 40 p = .140.",-0.1762,[N,PY,S1])
o("pooled-correlation","r(71) = -.16 over 74 participants, 95% CI -.37 to .08 (n = 73). It is smaller in size than the study 1 correlation (-.45) and than the meta-analytic estimate (-.18). The authors' logs give -.18.",-0.1555,["The interval uses n = 73, as the paper's code does. With 74 it is the same to two decimals (-.37 to .08)."])
o("pooled-lag3-comparable","Only reading (b), both lags together, matches, with M = 0.654 (SD 0.260) in study 1 and 0.637 (SD 0.242) in study 2. The printed numbers are therefore not lag 3 accuracy. At lag 3 alone, reading (a), the means are 0.428 (SD 0.151) and 0.445 (SD 0.175), 0.017 apart, so the studies are close there too. Measured values are those of reading (b).",[0.6540,0.6374],["The paper says lag 3, but its numbers match only the mean over both lags. Both readings are shown."])
o("fig5-larger-spread-study1","SD of the change scores, study 1 against study 2, is 0.110 and 0.085 for the anodal session and 0.103 and 0.079 for the cathodal one. The range is 0.434 and 0.380, and 0.481 and 0.387. Both readings hold in both sessions.",d=[READ])
o("overall-not-replicated","All six decisions hold. Study 2 correlation p = .661, inferiority p = .019, r outside the prediction interval, BF0r 13.6 above 1, meta-analysis p = .148, pooled 95% CI -.37 to .08.")
o("s1-side-effects","Tingling was reported in 35 of 46 anodal and 38 of 43 cathodal sessions, the highest count in both. Pain (5 and 6), dizziness (3 and 3) and nausea (3 and 2) are the three lowest. Not a test of the dataset, which does not hold the questionnaire.",[35,38],base=False)
def f(k,s,sev=None,tag=None,about=None):
    x=dict(kind=k,statement=s)
    if about:x["about"]=about
    if sev:x.update(severity=sev,notebook=NB,output=tag)
    return x
F=[f("data_missing","311 of 51144 letter streams (0.6%) lack the code for one or both answers, in 223 of 264 blocks. 200 of them are the last stream of their block and 111 come earlier. In the 240 blocks analysed the authors' task logs hold 293 more answered trials than the event codes. The dataset does not mention it. Means and ANOVAs barely change, but the correlation between the effects of anodal and cathodal tDCS is .07 from the codes and .02 from the logs.","minor","finding-missing-answer-codes"),
f("data_missing","The recording of sub-39, ses-anodalpre, starts after the task did. It has no start code and lacks the first 37 of 199 trials in the authors' task log, in the source BDF file as well as in the event file. The event file of sub-23, ses-cathodaltDCS, lacks two trials that are in the log. Neither is noted in the README.","minor","finding-recording-starts-late"),
f("data_missing","sub-07, ses-cathodalpost, has no BIDS files, as the README says. Its source file sourcedata/S07/S07_2D_post.bdf can be read, and its Status channel gives 224 letter streams, as many as the authors' task log.","minor","finding-block-without-bids-files"),
f("metadata_error","acq_time in the sessions files is wrong for sub-04, ses-anodalpre (2015-05-18, where the source recording's header says 2015-02-24) and for sub-22, ses-cathodalpre (18:02, after the two later blocks, where the header says 15:40). In the other sessions it is a median of about 21 minutes after the start time in the source header, so it is near the end of a recording and not its start.","minor","finding-acq-time"),
f("selection_undocumented","The dataset holds 47 of the 48 participants (S14 is absent) and does not mark the seven who are not in the paper's sample of 40. Six of them have one visit. sub-03 has both visits, though the paper says those excluded were excluded after the first session, and can be told apart only by its T1 accuracy of 53% at the first visit. The README counts 40 participants with complete data, where 41 have both visits.","minor","finding-exclusions-not-marked","data"),
f("metadata_insufficient","dataset_description.json does not name the paper. HowToAcknowledge reads 'Please cite this paper [FIXME] PUBLICATION LINK HERE' in place of a reference.","minor","finding-paper-link-missing"),
f("paper_inconsistency","The Results give T2|T1 accuracy 'at lag 3' as 0.65 (SD 0.26) in study 1 and 0.64 (SD 0.24) in study 2. These are the means over both lags. At lag 3 alone they are 0.43 and 0.45, in line with Table 1."),
f("paper_inconsistency","The Results explain the Session order x Stimulation x Lag interaction, which has no Block factor, by lag 3 accuracy improving and lag 8 accuracy declining from the first to the second session. Averaged over the three blocks lag 8 accuracy rises by 0.005. It falls only in the baseline block, by 0.003."),
f("code_mismatch","The text gives the sample sizes of the replication statistics as 34 and 40. The paper's code enters 33 and 39, one less for the covariate. No conclusion depends on it.")]
rec=dict(schema_version=3,id="reteig-2022-01",datasets=[dict(archive="openneuro",id="ds001810",version="1.1.0",doi="10.18112/openneuro.ds001810.v1.1.0",relation="primary")],
paper="doi:10.1371/journal.pone.0262718",date="2026-12-31",entry="reteig-2022",
provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52887372783")),
inputs=[dict(what="Accuracies per participant of study 1 (London & Slagter 2021), AB-tDCS_study1.txt, version 1, sha256 22097c239fdd139a3019ef6d8127d45e6f4a353f092a256e24a142342f32d0e0.",source="doi:10.17605/OSF.IO/Y6HSF"),
dict(what="Side effect questionnaire, tDCS_AE.csv, version 1, sha256 07604f1cd326922fec6aad2d74ae8c6972848e7042ef0e5029dd8ae44f5f260a.",source="doi:10.17605/OSF.IO/Y6HSF"),
dict(what="Task logs of study 2 (AB_S*.txt, version 1 of each), used to check the event codes and to show what the differences from the paper come from. No outcome rests on them.",source="doi:10.17605/OSF.IO/Y6HSF"),
dict(what="The paper's analysis code, read for the exclusions, sample sizes and loading of files. Not run.",source="https://github.com/lcreteig/AB-tDCS at commit 0afabfbe0e078c357c4538c9b9f8dc3780ad12d0"),
dict(what="Functions for the replication Bayes factor, read for the densities and the default prior. Not run.",source="https://osf.io/v7nux")],
outcomes=O,findings=F)
class D(yaml.SafeDumper):pass
D.ignore_aliases=lambda *a:True
D.add_representer(list,lambda d,v:d.represent_sequence("tag:yaml.org,2002:seq",v,flow_style=all(isinstance(i,(int,float)) for i in v)))
t=yaml.dump(rec,Dumper=D,sort_keys=False,allow_unicode=True,width=100)
t=t.replace("date: '2026-12-31'","date: 2026-12-31")
open("attempts/reteig-2022-01.yaml","w").write(t)
E
python $TMPDIR/s/rec.py && python tools/entry.py check entries/reteig-2022; grep -n "—" -r entries/reteig-2022 attempts/reteig-2022-01.yaml; grep -n -i -w "rather" entries/reteig-2022/*.{md,py,ipynb,yaml} attempts/reteig-2022-01.yaml; date -u
```

```
0 error(s)
Thu Dec 31 03:16:08 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; time python tools/entry.py all entries/reteig-2022 2>&1 | tail -8; python $TMPDIR/s/show.py executed/reteig-2022/reproduce_reteig_2022.ipynb > $TMPDIR/out3.txt; diff $TMPDIR/out2.txt $TMPDIR/out3.txt; python tools/entry.py handover entries/reteig-2022; git status --short | head; date -u
```

```
Installed kernelspec registry-reteig-2022 in executed/reteig-2022/.venv/share/jupyter/kernels/registry-reteig-2022
0 error(s)
pass  reproduce_reteig_2022.ipynb  (393 s)

real	6m51.621s
user	0m34.987s
sys	0m4.614s
2c2
< 3012 files in ds001810 1.1.0; 263 event files read in 14 s
---
> 3012 files in ds001810 1.1.0; 263 event files read in 11 s
61c61,62
< Task logs read in 0 s for 240 of 240 blocks; not fetched from OSF: none
---
> 
> Task logs read in 362 s for 240 of 240 blocks; not fetched from OSF: none
394d394
< [task logs] r(37) = 0.0232, p = 0.888, 95% CI [-0.294  0.336]; with n = 40 [-0.29   0.332]
395a396
> [task logs] r(37) = 0.0232, p = 0.888, 95% CI [-0.294  0.336]; with n = 40 [-0.29   0.332]
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
git status --short | grep -v '^?? \.' ; grep -n "Task logs\|disagree\|differently" $TMPDIR/out3.txt; ls executed/reteig-2022/handover
```

```
?? attempts/reteig-2022-01.yaml
?? entries/reteig-2022/
?? scripts
62:Task logs read in 362 s for 240 of 240 blocks; not fetched from OSF: none
66:Trials whose lag or answers are coded differently from the log: 0
ab_tdcs.py
reproduce_reteig_2022.ipynb
reteig-2022.yaml
```

**Agent calls Bash**

```bash
ls -la --time-sort=yes scripts 2>/dev/null | head || true; stat scripts | head -8; ls -A scripts | head
```

```
File: scripts
  Size: 0         	Blocks: 0          IO Block: 4096   character special file
Device: 0,7	Inode: 5           Links: 1     Device Type: 1,3
Access: (0666/crw-rw-rw-)  Uid: (65534/  nobody)   Gid: (65534/ nogroup)
Access: 2026-12-31 02:36:46.960970169 +0000
Modify: 2026-12-31 02:36:46.960970169 +0000
Change: 2026-12-31 02:36:46.960970169 +0000
 Birth: 2026-12-31 02:36:40.184000000 +0000
scripts
```

**Agent**

# Reproduction of Reteig et al. (2022) on OPENNEURO:ds001810, snapshot 1.1.0

Steps 1 to 6 are done. 26 of the 27 claims are reproduced, one is partially reproduced and none is blocked. The entry passes its check with 0 errors, ran from a clean environment, and the handover package is built. I committed nothing and did not verify my own work.

## 1. Outcomes

| Claim | Data | Outcome | Main numbers (paper in brackets) |
|---|---|---|---|
| trial-counts | dataset | reproduced | 129.6 and 65.0 (130 and 65) |
| table1-t2-accuracy | dataset | reproduced | 24 of 24 means, largest difference 0.0022 |
| t2-lag-effect | dataset | reproduced | F = 432.55 (432.11) |
| t2-no-group-tdcs-effect | dataset | reproduced | p = .084 (.076) |
| t2-four-way-interaction | dataset | reproduced | p = .0024 (.002) |
| t2-learning-across-sessions | dataset | reproduced, baseline reading only | p = .020 (.021) |
| t2-learning-stronger-anodal-first | dataset | reproduced | 3 of 4 readings fit |
| t2-session-order-by-stimulation | dataset | reproduced | p = .023 (.024) |
| t1-mean-accuracy | dataset | reproduced | 81.9% (82%) |
| t1-lag-effect | dataset | reproduced | F = 28.62 (29.23) |
| t1-block-effect | dataset | reproduced | p = .003 (.003) |
| t1-decrease-across-sessions | dataset | reproduced | p = .002 (.002) |
| t1-no-group-tdcs-effect | dataset | reproduced | p = .776 and .724 (.777 and .718) |
| t1-order-block-stimulation | dataset | reproduced | p = .0002 (< .001) |
| fig4-no-correlation-tdcs | dataset | reproduced | r = .07, p = .661 (.02, .899) |
| fig4-no-correlation-post | dataset | reproduced | r = .09, p = .582 (.08, .616) |
| no-signal-inconsistent | dataset | reproduced | CI -.25 to .38 (-.30 to .33) |
| equivalence-inferiority | dataset | reproduced | p = .019 (.038) |
| prediction-interval | with inputs | reproduced | -.82 to -.05 (same) |
| **replication-bayes-factor** | with inputs | **partially reproduced** | 13.6 (9.66) |
| meta-analysis | with inputs | reproduced | r = -.18, p = .148 (-.20, .094) |
| pooled-correlation | with inputs | reproduced | r = -.16 (-.18) |
| pooled-lag3-comparable | with inputs | reproduced, both-lags reading only | 0.654 and 0.637 (0.65 and 0.64) |
| fig5-larger-spread-study1 | with inputs | reproduced | larger in both sessions |
| overall-not-replicated | with inputs | reproduced | 6 of 6 decisions hold |
| study1-negative-correlation | elsewhere (OSF) | reproduced | r = -.45, p = .009 (same) |
| s1-side-effects | elsewhere (OSF) | reproduced | 35 and 38 (same) |

**Why the Bayes factor differs:** 0.6% of trials have no answer code in the event files. That moves the study 2 correlation from .02 to .07, and the Bayes factor changes quickly with it. With the authors' own task logs, the same code gives 9.81.

## 2. The dataset, assumptions and questions

The event codes are right: no trial with both answer codes disagrees with the authors' logs in any of the 240 blocks. The paper's exclusion rule, applied to the codes, keeps its 40 participants.

**Problems in the data (all rated minor):**
- 311 of 51,144 letter streams lack an answer code, 200 of them the last in their block.
- The sub-39 anodal baseline recording starts late and misses the first 37 trials. The sub-23 cathodal tDCS event file lacks two logged trials.
- The sub-07 cathodal post block has no BIDS files. I read it from its source BDF file.
- Two acquisition times are wrong (sub-04 and sub-22). The others are near the end of the recording, not its start.
- The seven participants outside the paper's sample are not marked, and S14 is absent. sub-03 has both visits but is not in the sample.
- The dataset does not name its paper.

**Problems in the paper:**
- The accuracies given "at lag 3" for the two studies are means over both lags.
- The decline at lag 8 across sessions holds only in the baseline block, and is 0.003 there.
- The text gives sample sizes of 34 and 40, while the code uses 33 and 39.

No outcome rests on an assumption. I have no questions for the paper's authors or for a reader.

**For the registry:** the paper should also be listed on OSF Y6HSF, where the authors deposited its behavioural data. OSF is an archive the registry reads.

## 3. Points where the protocol was unclear or missing something

1. **Authors' second deposit:** step 1.4 calls it "one of the paper's datasets, not outside data", but also says to list it under `inputs`. I listed it there and let no study 2 outcome rest on the OSF logs.
2. **Link claims:** it does not say whether a trial-by-trial check against outside logs needs one. No claim depends on the match, so I made it a data check.
3. **Severity:** a small loss of trials fits both "trials missing" (major) and "small difference in counts" (minor). I chose minor and stated the effect on the correlation.
4. **`measured` with several readings:** the rule says to record the first reading listed when several match. For pooled-lag3-comparable only the second matches, so I recorded that one and said so in the notes.
5. **Rate-limited sources:** there is no guidance on these. The OSF loader waits and retries for up to 12 minutes, then fills any missing blocks from the event codes and reports them. None were missing in the final run.

## 4. Runtime and failures

- **Runtime:** the notebook took 393 s in the final run, about 360 s of it waiting on OSF. The whole attempt took about 45 minutes.
- **Failure, fixed:** the first full notebook run failed on OSF's request limit (HTTP 429), which led to the slower loader.
- **Remaining risk:** a verifier's re-run depends on OSF for the two required files (study 1 and the questionnaire).

The new files are `entries/reteig-2022/` and `attempts/reteig-2022-01.yaml`. `git status` also lists `scripts` and several dotfiles that I did not create. They look like sandbox placeholders and should not be committed.

## End of run

48 turns, 37 minutes, $5.48 at API prices, result: success.
