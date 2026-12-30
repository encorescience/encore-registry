# moerel-2022 · author · run 52539424724

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries claims attempts tools docs docs/archives; wc docs/*.md README.md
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

**Agent calls Read**

```json
{
 "file_path": "claims/moerel-2022.yaml"
}
```

```
1	# Claims for Moerel, Grootswagers, Robinson, Shatek, Woolgar, Carlson & Rich (2022), Scientific Reports,
2	# tested on OpenNeuro ds004043.
3	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-29, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by PubMed Central (PMC9050682, JATS flattened to text), main
7	# text, Methods and all figure legends. The text cites no supplement. No PDF or figure image was supplied,
8	# so no claim rests on reading a curve from a figure.
9	#
10	# Code read: the paper's OSF project 10.17605/OSF.IO/5B8K6, folder code/, files dated 2022-02-24. OSF has
11	# no commits, so the files are pinned by the start of their SHA-256: step1_preprocessing.m (8c8cfbdf),
12	# step2_run_decoding.m (8a02849c), step3_summarise_results.m (318feaac), step4_stats.m (a470152f). There is
13	# no code for the behaviour, for the onset times or for the figures. The project's folder results/
14	# (per-participant decoding outputs) was listed and not opened. Two functions the code calls were read for
15	# their defaults: cosmo_classify_lda.m (github.com/CoSMoMVPA/CoSMoMVPA, master, last changed in 8c328fba,
16	# 2025) and codes/local_functions/bayesfactor_R_wrapper.m (github.com/LinaTeichmann1/BFF_repo at 863eb8d7; the
17	# paper does not say which copy it used). The dataset's data and files were not looked at.
18	#
19	# Data the paper used: EEG of 20 healthy adults (12 female, 8 male; 19 right-handed; mean age 23.80 years,
20	# range 18 to 59), 64 electrodes, BrainVision ActiChamp, 1000 Hz, online reference Cz. Stimuli
[... 334 more lines not kept]
```

```
<persisted-output>
Output too large (39.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea89f6ba-3169-4cd9-845a-57ca791eec97/tool-results/b2rhzy63g.txt

Preview (first 2KB):
Tue Dec 29 14:27:57 UTC 2026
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
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; cat docs/archives/openneuro.md; cat papers/datasets/moerel-2022.yaml; ls questions | grep moerel; ls papers/author-notes; ls -la entries/fouke-2025; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; cat attempts/fouke-2025-01.yaml; nproc; free -g
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md | head -150; cat docs/design.md | head -150; ls schemas; ls entries | head -400 | tail -100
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
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 20,200p docs/archives/openneuro.md; cat papers/datasets/moerel-2022.yaml; ls questions | grep moerel; ls papers/author-notes; ls -la entries/fouke-2025; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}
```

````
- **Versions.** A snapshot, tagged `1.0.5` (older datasets also have
  `00001`-style tags), is fixed, and has its own DOI,
  `10.18112/openneuro.<id>.v<tag>`, and a git commit (`git_commit` in the
  target list): each dataset is a DataLad dataset, mirrored on GitHub as
  `OpenNeuroDatasets/<id>` with a tag per snapshot. The tag is
  `published_version` in the target list and pins it. Record the tag under
  `dataset: version` and the snapshot DOI under `dataset: doi`. The draft
  can change, and so can the bucket's unversioned keys, which hold the latest
  snapshot. OpenNeuro's own size for a snapshot leaves out `derivatives/`,
  which can be most of the data (`size_gb` in the target list counts them;
  `snapshot_size_gb` does not).
- **Reading.** Everything is public, with no account. List a snapshot's files
  by POSTing a query to `https://openneuro.org/crn/graphql`:

  ```graphql
  { snapshot(datasetId: "ds002778", tag: "1.0.5") {
      description { Name ReferencesAndLinks HowToAcknowledge }
      files(recursive: true) { filename size annexed directory id urls } } }
  ```

[... 119 more lines not kept]
````

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -c 24000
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
[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,85p paper/*.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/attempt.schema.json | head -c 28000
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
[... 828 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 8,45p paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 46,75p paper/*.txt | head -c 25000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import json,urllib.request
q='{ snapshot(datasetId: "ds004043", tag: "1.1.0") { id tag description { Name ReferencesAndLinks HowToAcknowledge DatasetDOI } files(recursive: true) { filename size annexed directory id urls } } dataset(id:"ds004043"){ snapshots{tag created} } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"content-type":"application/json"})
d=json.load(urllib.request.urlopen(r))["data"]
json.dump(d,open(__file__.replace("ls.py","ls.json"),"w"))
print(d["snapshot"]["description"],d["dataset"])
for f in d["snapshot"]["files"]:
    if not f["directory"]: print(f["filename"],f["size"],f["annexed"],f["id"][:40],(f["urls"] or [''])[0][:150] if 'sub-' not in f["filename"] or 'sub-01' in f["filename"] else '')
E
python -I $TMPDIR/w/ls.py | head -c 28000
```

```
{'Name': 'The time-course of feature-based attention effects dissociated from temporal expectation and target-related processes', 'ReferencesAndLinks': ['https://doi.org/10.17605/OSF.IO/5B8K6', 'https://doi.org/10.1101/2021.05.24.445376'], 'HowToAcknowledge': 'Moerel, D., Grootswagers T., Robinson, A.K. et al. Undivided attention: The temporal effects of attention dissociated from decision, memory, and expectation. bioRxiv. (2021). https://doi.org/10.1101/2021.05.24.445376', 'DatasetDOI': 'doi:10.18112/openneuro.ds004043.v1.1.0'} {'snapshots': [{'tag': '1.0.0', 'created': '2022-02-25T03:16:36.000Z'}, {'tag': '1.1.0', 'created': '2022-02-25T07:20:37.000Z'}]}
CHANGES 59 False 67d2470930012fff32220aa697708e345f1777f3 https://openneuro.org/crn/datasets/ds004043/objects/67d2470930012fff32220aa697708e345f1777f3?filename=CHANGES
README 820 False b6501580533cc4b79e7b6d6eb512be58814a1153 https://openneuro.org/crn/datasets/ds004043/objects/b6501580533cc4b79e7b6d6eb512be58814a1153?filename=README
dataset_description.json 1192 False 4728cf08d61e0d2cdf7514a4b742a97207cd9d98 https://openneuro.org/crn/datasets/ds004043/objects/4728cf08d61e0d2cdf7514a4b742a97207cd9d98?filename=dataset_description.json
.gitattributes 284 False f4b5faabcd70025b58df65a8077562d51ee70247 https://openneuro.org/crn/datasets/ds004043/objects/f4b5faabcd70025b58df65a8077562d51ee70247?filename=.gitattributes
task-tempex_eeg.json 229 False 42016f12135fbded77127c01f0e9a46d4e15db33 https://openneuro.org/crn/datasets/ds004043/objects/42016f12135fbded77127c01f0e9a46d4e15db33?filename=task-tempex_eeg.json
sub-20/eeg/sub-20_task-tempex_eeg.eeg 973203840 True MD5E-s973203840--726814cee5e46e0997da595 
sub-20/eeg/sub-20_task-tempex_eeg.vhdr 11201 True MD5E-s11201--564dc7614cffd4d89dfd82bafe3 
sub-20/eeg/sub-20_task-tempex_eeg.vmrk 544252 True MD5E-s544252--9481e92e2180aa1cbdf381f613 
sub-20/eeg/sub-20_task-tempex_events.tsv 1476384 False 010bd4fb7d23fa042a2e7669e28897575379456d 
sub-19/eeg/sub-19_task-tempex_eeg.eeg 91
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/look.py <<'E'
import json,os,urllib.request,io,sys
d=json.load(open(sys.argv[1]))["snapshot"]["files"]
U={f["filename"]:f["urls"][0] for f in d if f["urls"]}
get=lambda n:urllib.request.urlopen(U[n]).read()
for n in ["CHANGES","README","dataset_description.json","task-tempex_eeg.json"]: print("##",n);print(get(n).decode())
v=get("sub-01/eeg/sub-01_task-tempex_eeg.vhdr").decode("utf8","replace");print(v[:9000])
print(get("sub-01/eeg/sub-01_task-tempex_eeg.vmrk").decode("utf8","replace")[:1500])
import pandas as pd
e=pd.read_csv(io.BytesIO(get("sub-01/eeg/sub-01_task-tempex_events.tsv")),sep="\t");print(e.head(8).T.to_string());print(e.describe().T.to_string());print(e.dtypes.to_string())
s=pd.read_csv(io.BytesIO(get("sourcedata/sub-01_task-tempex_events.csv")));print(s.head(8).T.to_string());print(s.describe().T.to_string())
E
python -c "import pandas" || pip install pandas -q; python -I $TMPDIR/w/look.py $TMPDIR/w/ls.json
```

**Agent calls Bash**

```bash
sed -n 76,95p paper/*.txt | grep -v '^\[' | head -c 14000; which Rscript R matlab octave; date -u
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pandas
ModuleNotFoundError: No module named 'pandas'
ERROR: Could not install packages due to an OSError: [Errno 30] Read-only file system: '/home/runner/.local/bin/f2py'

## CHANGES
1.1.0 2022-02-25
  - derivatives
1.0.0 2022-02-25
  - init

## README
Experiment Details

Human electroencephalography recordings from 20 participants. Participants viewed rapid sequences of overlaid oriented grating pairs while detecting a “target” grating of a particular orientation. We manipulated attention, one grating was attended and the other ignored (cued by colour), and temporal expectation, with stimulus onset timing either predictable or not.

Experiment length: 1 hour

[... 241 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent**

The snapshot holds raw 1000 Hz EEG, event tables, and the authors' own preprocessed derivatives for all 20 participants. Next I'm setting up an environment and inspecting the events and the OSF code.

**Agent calls Bash**

```bash
cd $TMPDIR/w && export UV_CACHE_DIR=$TMPDIR/uvc; grep -n "python" ~/work/encore-registry/encore-registry/tools/entry.py | head -40; uv venv -q --python 3.12 v && uv pip install -q -p v pandas numpy scipy mne h5py matplotlib joblib 2>&1 | tail -3; v/bin/python -I look.py ls.json | sed -n '/^     *0 /,$p' | cut -c1-220
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -s "https://api.osf.io/v2/nodes/5b8k6/files/osfstorage/?format=json" | python -c "
import json,sys
for x in json.load(sys.stdin)['data']: print(x['attributes']['name'],x['attributes']['kind'],x['relationships'].get('files',{}).get('links',{}).get('related',{}).get('href'))"; date -u
```

```
3:    python tools/entry.py lock  entries/<name>   # pin the environment
4:    python tools/entry.py check entries/<name>   # validate metadata and conventions
5:    python tools/entry.py check entries/*/       # the same for every entry, in one process
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
7:    python tools/entry.py all   entries/<name>   # check, then run
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
209:        if entry.get("python") and locked_for and locked_for.group(1) != str(entry["python"]):
211:                         f"says {entry['python']}; run `tools/entry.py lock`")
504:LOCK_VERSION = re.compile(r"--python-version\s+(\d+\.\d+)")
507:def python_of(entry_dir: Path) -> str:
508:    """The Python version an entry runs on: its entry.yaml's `python`, else the version its lock was compiled for
511:    if entry.get("python"):
512:        return str(entry["python"])
521:def set_python(entry_dir: Path, version: str) -> None:
522:    """Write `python: "<version>"` into entry.yaml, replacing the field or adding it after `license`."""
525:    line = f'python: "{version}"'
526:    if re.search(r"^python:.*$", text, re.M):
527:        text = re.sub(r"^python:.*$", line, text, count=1, flags=re.M)
537:    version = version or python_of(entry_dir)
538:    r = subprocess.run(["uv", "pip", "compile", "--quiet", "--generate-hashes", "--python-version", version,
[... 141 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -sL "https://api.osf.io/v2/nodes/5b8k6/files/osfstorage/" | head -c 1500; echo; curl -sL "https://api.osf.io/v2/nodes/5b8k6/" | head -c 600
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; mkdir -p osf; python -I - <<'E'
import json,urllib.request,hashlib
o=lambda u:urllib.request.urlopen(u).read()
d=json.loads(o("https://api.osf.io/v2/nodes/5b8k6/files/osfstorage/62180e54b702cd02e1fc3b4e/"))
for x in d["data"]:
    n=x["attributes"]["name"];b=o(x["links"]["download"]);print(n,hashlib.sha256(b).hexdigest()[:8],len(b));open("osf/"+n,"wb").write(b)
E
cat osf/step1* osf/step2*; sed -n 1,200p osf/step3*; cat osf/step4*
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -sL https://raw.githubusercontent.com/CoSMoMVPA/CoSMoMVPA/8c328fba/mvpa/cosmo_classify_lda.m | grep -v '^%' | sed -n 60,260p; curl -sL https://raw.githubusercontent.com/LinaTeichmann1/BFF_repo/863eb8d7/codes/local_functions/bayesfactor_R_wrapper.m | head -150; curl -sL https://raw.githubusercontent.com/sccn/firfilt/master/pop_eegfiltnew.m | sed -n 90,260p
```

```
step1_preprocessing.m 8c8cfbdf 3223
step2_run_decoding.m 8a02849c 4734
step3_summarise_results.m 318feaac 2022
step4_stats.m a470152f 2537
%% Step 1: Pre-processing
% This code runs the pre-processing of the EEG data
%   - re-reference to the average
%   - high-pass filter: 0.1Hz
%   - low-pass filter: 100Hz
%   - down-sample: 250Hz
%   - Epoch: -100 - 800ms
%
% The following toolboxes need to be on the path: EEGlab, cosmomvpa

clearvars; clc;

%% Set the path
data_dir = './bids';
eeglab

[... 289 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > beh.py <<'E'
import json,io,urllib.request,sys,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
d=json.load(open(sys.argv[1]))["snapshot"]["files"]
U={f["filename"]:f["urls"][0] for f in d if f["urls"]}
def g(i):
    e=pd.read_csv(io.BytesIO(urllib.request.urlopen(U[f"sub-{i:02}/eeg/sub-{i:02}_task-tempex_events.tsv"]).read()),sep="\t")
    c=pd.read_csv(io.BytesIO(urllib.request.urlopen(U[f"sourcedata/sub-{i:02}_task-tempex_events.csv"]).read()))
    e["sub"]=i;c["sub"]=i;return e,c
R=list(T(8).map(g,range(1,21)));E=pd.concat([r[0] for r in R]);C=pd.concat([r[1] for r in R])
E.to_pickle("E.pkl")
print([c for c in E if c not in C],len(E),len(C)); common=[c for c in C if c in E]
print({c:int((~np.isclose(E[c],C[c],equal_nan=True)).sum()) for c in common})
print(E.groupby("sub").agg(n=("onset","size"),streams=("stream_number","nunique"),resp=("response","sum"),last=("onset","max"),rt=("rt","max")).to_string())
print(E.groupby(["is_target","response","correct"]).size())
print(E.groupby(["is_target","ori_pair_num"]).size()); print(E.groupby(["is_target"])[["att_ori","unatt_ori"]].agg(lambda x:sorted(set(x))).to_string())
r=E[E.response==1];print(r[["is_target","timing_predictability","rt","correct","event_num_per_stream","time_stimon","ISI_dur"]].head(20)); print(r.rt.describe())
S=E.groupby(["sub","stream_number"]).agg(tp=("timing_predictability","first"),tc=("target_col","first"),to=("target_ori","first"),nt=("n_targets","first"),nd=("n_distractors","first"),n=("onset","size"),n0=("is_target",lambda x:(x==0).sum()),n1=("is_target",lambda x:(x==1).sum()),n2=("is_target",lambda x:(x==2).sum()),n3=("is_target",lambda x:(x==3).sum())).reset_index()
print(S.groupby("sub")[["tp","tc","to"]].agg(lambda x:dict(x.value_counts())).to_string());print(S[["n","n0","n1","n2","n3"]].describe().to_string());print(((S.n1!=S.nt)|(S.n2!=S.nd)).sum(),((S.n1!=S.nd)|(S.n2!=S.nt)).sum())
z=E[E.is_target==0];k=z.groupby(["sub","stream_number","att_ori","unatt_ori"]).size();print(k.describe());k=z.groupby(["sub","timing_predictability","ori_pair_num","att_ori"]).size();print(k.describe())
print(z.groupby(["sub","stream_number","ori_pair_num","att_ori"]).size().describe())
print(E.groupby("timing_predictability")[["ISI_dur","blank_dur"]].describe().T.to_string())
E
v/bin/python -I beh.py ls.json
U=$(python -c "import json;d=json.load(open('ls.json'))['snapshot']['files'];print([f['urls'][0] for f in d if f['filename'].endswith('sub-01_task-tempex_eeg.eeg')][0])"); curl -s -o /dev/null -w '%{speed_download} %{time_total}\n' -r 0-300000000 "$U"; for i in 1 2 3 4; do curl -s -o /dev/null -w '%{speed_download} %{time_total}\n' -r $((i*150000000))-$((i*150000000+150000000)) "$U" & done; wait
```

```
['onset', 'duration'] 174080 174080
{'total_event_number': 0, 'stream_number': 0, 'event_num_per_stream': 0, 'timing_predictability': 0, 'target_col': 0, 'target_ori': 0, 'n_targets': 0, 'n_distractors': 0, 'is_target': 0, 'ori_pair_num': 0, 'att_ori': 0, 'unatt_ori': 0, 'gabor_phase_att': 0, 'gabor_phase_unatt': 0, 'blank_dur': 0, 'response': 0, 'rt': 0, 'correct': 0, 'time_stimon': 0, 'time_stimoff': 0, 'stim_dur': 0, 'ISI_dur': 1280, 'sub': 0}
        n  streams  resp        last        rt
sub                                           
1    8704       64    66   791217.25  0.983559
2    8704       64    95   745256.25  1.108649
3    8704       64    76   788598.25  1.358882
4    8704       64    62   736107.00  1.175324
5    8704       64    82   880521.75  1.700299
6    8704       64   186   807486.25  1.992211
7    8704       64   100   786862.75  1.992205
8    8704       64    58   815714.25  1.992202
9    8704       64    71   773104.75  1.592193
10   8704       64   104   747743.50  1.750390
11   8704       64    77   778551.00  1.092160
12   8704       64    97   827853.00  1.692183
13   8704       64    77   752920.00  1.108663
14   8704       64    60   784123.75  1.992169
15   8704       64   144   836652.00  1.992231
16   8704       64    59   756203.50  0.858802
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/moerel-2022; cat > entries/moerel-2022/tempex.py <<'E'
"""Loading, preprocessing, decoding and statistics for OpenNeuro ds004043 (Moerel et al. 2022).

Where each parameter comes from ("claims header" is the opening comment of claims/moerel-2022.yaml; OSF is the paper's
code, 10.17605/OSF.IO/5B8K6, folder code/):

- Filters, reference, 250 Hz, epochs from -100 to 800 ms: Methods, "EEG acquisition and pre-processing". The filter
  orders are the defaults of EEGLAB's pop_eegfiltnew, which step1_preprocessing.m calls: transition band of 0.1 Hz
  (order 33000, -6 dB at 0.05 Hz) for the high pass and 25 Hz (order 132, -6 dB at 112.5 Hz) for the low pass.
- The anti-aliasing filter of the downsampling is the default of EEGLAB's pop_resample, which step1 calls: a Kaiser
  window (beta 5), cutoff 0.9 and transition 0.2 of the new Nyquist frequency, order 130. The Methods do not state it.
  It is checked against the authors' preprocessed files in the notebook.
- Epoch alignment: pop_epoch takes the sample at or before the (fractional) marker latency, and leaves out the end of
  the interval, so an epoch holds 225 samples from -100 to 796 ms. The notebook checks this against the authors' epochs.
- Classifier: cosmo_classify_lda with its default regularisation of 0.01 (claims header), one sequence left out.
- Bayes factors: ttestBF of the R package BayesFactor with the priors of step4_stats.m (claims header).
"""
import io
import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache

import numpy as np
import pandas as pd
from scipy import integrate, signal, stats

DATASET, TAG = "ds004043", "1.1.0"
SUBJECTS = range(1, 21)
FS_RAW, FS = 1000, 250
PRE, POST = 25, 200                       # samples at 250 Hz before and from the stimulus onset
TIMES = np.arange(-PRE, POST) * 1000 // FS  # -100 to 796 ms


# ---------------------------------------------------------------- reading the pinned snapshot
@lru_cache(maxsize=None)
def files(tag=TAG):
    """{path: {size, id, url}} for every file of a snapshot, from OpenNeuro's GraphQL API."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    req = urllib.request.Request("https://openneuro.org/crn/graphql", data=json.dumps({"query": query}).encode(),
                                 headers={"content-type": "application/json"})
    listing = json.loads(_open(req))["data"]["snapshot"]["files"]
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0]) for f in listing if not f["directory"]}


def _open(req, tries=5):
    for k in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise


def read(path, tag=TAG):
    """A whole (small) file, as bytes."""
    return _open(files(tag)[path]["url"])


def read_big(path, start=0, stop=None, block=2 ** 24, workers=12):
    """Bytes start:stop of a large file, read into memory by parallel range requests."""
    f = files()[path]
    stop = f["size"] if stop is None else stop
    out = bytearray(stop - start)

    def part(a):
        b = min(a + block, stop)
        got = _open(urllib.request.Request(f["url"], headers={"Range": f"bytes={a}-{b - 1}"}))
        assert len(got) == b - a
        out[a - start:b - start] = got

    with ThreadPoolExecutor(workers) as pool:
        list(pool.map(part, range(start, stop, block)))
    return out


def eeg_path(sub, suffix):
    return f"sub-{sub:02}/eeg/sub-{sub:02}_task-tempex_{suffix}"


def load_events():
    """The events.tsv of all participants in one table, with the participant in `sub`."""
    def one(sub):
        return pd.read_csv(io.BytesIO(read(eeg_path(sub, "events.tsv"))), sep="\t").assign(sub=sub)
    with ThreadPoolExecutor(8) as pool:
        return pd.concat(list(pool.map(one, SUBJECTS)), ignore_index=True)


def header(sub):
    """Channel names, units and sampling interval of a BrainVision header."""
    text = read(eeg_path(sub, "eeg.vhdr")).decode("utf-8", "replace")
    info = dict(line.split("=", 1) for line in text.split("[Comment]")[0].splitlines()
                if "=" in line and not line.startswith(";"))
    n = int(info["NumberOfChannels"])
    ch = [info[f"Ch{i}"].split(",") for i in range(1, n + 1)]     # the first match per key is overwritten by
    if not ch[0][0].isalpha() and "Channel Infos" in text:         # [Coordinates], so read the section itself
        block = text.split("[Channel Infos]")[1].split("\n[")[0]
        ch = [line.split("=", 1)[1].split(",") for line in block.splitlines() if line.startswith("Ch")]
    return dict(names=[c[0] for c in ch], resolution=[float(c[2]) for c in ch], unit=[c[3].strip() for c in ch],
                interval_us=float(info["SamplingInterval"]), format=info["BinaryFormat"],
                orientation=info["DataOrientation"])


def markers(sub):
    """The marker file as a table: type, description, position (1-based sample at 1000 Hz)."""
    rows = [line.split("=", 1)[1].split(",") for line in read(eeg_path(sub, "eeg.vmrk")).decode("utf-8").splitlines()
            if line.startswith("Mk")]
    return pd.DataFrame([(r[0], r[1], int(r[2])) for r in rows], columns=["type", "description", "position"])


# ---------------------------------------------------------------- preprocessing
def _firws(order, cutoff, window):
    """Windowed-sinc low pass, cutoff in units of the Nyquist frequency, unit gain at 0 Hz (firfilt's firws)."""
    n = np.arange(order + 1) - order / 2
    b = np.sinc(cutoff * n) * window
    return b / b.sum()


def _kernel():
    """High pass, low pass and anti-aliasing filters of step1_preprocessing.m, convolved into one linear-phase FIR."""
    high = -_firws(33000, 0.05 / (FS_RAW / 2), np.hamming(33001))
    high[16500] += 1
    low = _firws(132, 112.5 / (FS_RAW / 2), np.hamming(133))
    alias = _firws(130, 0.9 / 4, np.kaiser(131, 5))
    return np.convolve(high, np.convolve(low, alias))


def preprocess(raw, workers=4):
    """raw: samples x 63 channels at 1000 Hz (reference Cz). Returns 64 channels (Cz last) x samples at 250 Hz."""
    n, n_ch = raw.shape
    mean = np.empty(n, np.float32)
    for a in range(0, n, 2 ** 18):                    # average reference with Cz (all zero) as the 64th channel
        mean[a:a + 2 ** 18] = raw[a:a + 2 ** 18].sum(1, dtype=np.float64) / (n_ch + 1)
    kernel = _kernel()
    half = len(kernel) // 2

    def one(c):
        x = -mean if c == n_ch else raw[:, c] - mean
        x = np.pad(x.astype(np.float64), half, mode="edge")
        return signal.oaconvolve(x, kernel, mode="valid")[::FS_RAW // FS].astype(np.float32)

    with ThreadPoolExecutor(workers) as pool:
        return np.stack(list(pool.map(one, range(n_ch + 1))))


def load_raw(sub):
    """The raw recording, samples x channels, float32, in the units of the file."""
    n_ch = len(header(sub)["names"])
    return np.frombuffer(read_big(eeg_path(sub, "eeg.eeg")), "<f4").reshape(-1, n_ch)


def load_derivative(sub):
    """The authors' preprocessed continuous data (EEGLAB .fdt), 64 channels x samples at 250 Hz."""
    path = f"derivatives/eeglab/sub-{sub:02}_task-tempex_continuous.fdt"
    return np.frombuffer(read_big(path), "<f4").reshape(-1, 64).T


def epochs(cont, onset):
    """trials x channels x 225 samples. `onset` is the 1-based latency at 250 Hz of events.tsv."""
    at = np.floor(onset).astype(int) - 1
    return np.stack([cont[:, k - PRE:k + POST] for k in at])


# ---------------------------------------------------------------- decoding
def lda_loso(x, y, seq, reg=0.01, step=25):
    """Leave-one-sequence-out accuracy of a two-class regularised LDA at each time point.

    x: trials x channels x times; y: labels; seq: sequence of each trial. As cosmo_classify_lda: the within-class
    covariance is divided by the number of training trials, and reg times its mean variance is added to the diagonal.
    Training statistics are the totals less those of the left-out sequence. Returns correct (trials x times).
    """
    classes = np.unique(y)
    assert len(classes) == 2
    seqs = np.unique(seq)
    n_ch = x.shape[1]
    of = np.searchsorted(seqs, seq)
    count = np.array([[np.sum((of == f) & (y == c)) for f in range(len(seqs))] for c in classes])  # class x fold
    n_train = count.sum(1, keepdims=True) - count
    assert (n_train[0] == n_train[1]).all(), "CoSMoMVPA needs balanced classes"
    correct = np.empty((len(y), x.shape[2]), bool)
    for a in range(0, x.shape[2], step):
        z = np.ascontiguousarray(x[:, :, a:a + step].transpose(2, 0, 1), dtype=np.float64)     # time x trial x ch
        z -= z.mean(1, keepdims=True)                                                # for precision only
        t = len(z)
        m2 = np.stack([z[:, of == f].transpose(0, 2, 1) @ z[:, of == f] for f in range(len(seqs))], 1)
        s = np.stack([np.stack([z[:, (of == f) & (y == c)].sum(1) for f in range(len(seqs))], 1) for c in classes])
        m = (s.sum(2, keepdims=True) - s) / n_train[:, None, :, None]                # class x time x fold x ch
        cov = m2.sum(1, keepdims=True) - m2
        for k in range(2):
            cov -= n_train[k][None, :, None, None] * m[k][..., :, None] * m[k][..., None, :]
        cov /= n_train.sum(0)[None, :, None, None]
        cov += reg * (np.trace(cov, axis1=2, axis2=3) / n_ch)[..., None, None] * np.eye(n_ch)
        w = np.linalg.solve(cov, (m[1] - m[0])[..., None])[..., 0]                   # time x fold x ch
        b = 0.5 * np.sum(w * (m[1] + m[0]), -1)
        score = np.einsum("tnc,tnc->tn", z, w[:, of]) - b[:, of]
        correct[:, a:a + step] = ((score > 0) == (y == classes[1])[None]).T
    return correct


CONDITIONS = [(att, isi) for isi in ("all", "constant", "varied") for att in ("cued", "uncued")]


def decode(x, ev):
    """Accuracy (6 conditions x times) in the order of CONDITIONS, the mean over the two orientation pairs."""
    out = []
    for att, isi in CONDITIONS:
        col = dict(cued="att_ori", uncued="unatt_ori")[att]
        pairs = []
        for pair in (1, 2):
            use = (ev.ori_pair_num == pair).values
            if isi != "all":
                use &= (ev.timing_predictability == dict(constant=1, varied=2)[isi]).values
            pairs.append(lda_loso(x[use], ev[col].values[use], ev.stream_number.values[use]).mean(0))
        out.append(np.mean(pairs, 0))
    return np.array(out)


# ---------------------------------------------------------------- Bayes factors
def _bf(t, n, intervals, r=np.sqrt(2) / 2):
    """One-sample JZS Bayes factor for a Cauchy(0, r) prior cut to `intervals`, against d = 0."""
    df = n - 1
    null = stats.t.pdf(t, df)
    centre = t / np.sqrt(n)
    num = mass = 0.0
    for lo, hi in intervals:
        # the likelihood is negligible more than 12 standard errors away from the observed effect
        cuts = [lo] + sorted(c for c in (centre - 1.5, centre, centre + 1.5, -5, -1, 0, 1, 5) if lo < c < hi) + [hi]
        f = lambda d: np.nan_to_num(stats.nct.pdf(t, df, d * np.sqrt(n))) * stats.cauchy.pdf(d, 0, r)
        for a, b in zip(cuts[:-1], cuts[1:]):
            num += integrate.quad(f, max(a, -30), min(b, 30), limit=200)[0] if a < 30 and b > -30 else 0
        mass += stats.cauchy.cdf(hi, 0, r) - stats.cauchy.cdf(lo, 0, r)
    return num / mass / null


def bayes_factor(x, kind="directional"):
    """BF10 per column of x (participants x times). `directional`: d > 0.5. `two-sided`: d < -0.5 or d > 0.5."""
    intervals = dict(directional=[(0.5, np.inf)], **{"two-sided": [(-np.inf, -0.5), (0.5, np.inf)]},
                     full=[(-np.inf, np.inf)], negative=[(-np.inf, 0)])[kind]
    x = np.asarray(x, float)
    t = x.mean(0) / (x.std(0, ddof=1) / np.sqrt(len(x)))
    return np.array([_bf(v, len(x), intervals) for v in np.atleast_1d(t)])


def onset(bf, start=0):
    """Second consecutive time point with BF > 10 (ms), searching from `start` ms; None when there is none."""
    use = TIMES >= start
    hit, times = np.asarray(bf)[use] > 10, TIMES[use]
    both = np.flatnonzero(hit[1:] & hit[:-1])
    return int(times[both[0] + 1]) if len(both) else None


def runs(mask):
    """(start ms, end ms) of each run of two or more consecutive true time points."""
    edge = np.flatnonzero(np.diff(np.r_[0, np.asarray(mask).astype(int), 0]))
    return [(int(TIMES[a]), int(TIMES[b - 1])) for a, b in zip(edge[::2], edge[1::2]) if b - a > 1]
E
cat > $TMPDIR/w/t1.py <<'E'
import sys,time,resource;sys.path.insert(0,sys.argv[1])
import tempex as T,numpy as np,io
print(T.header(1)["names"][:3],T.header(1)["resolution"][0],T.header(1)["unit"][0])
x=np.array([.7,-1.6,-.2,-1.2,-.1,3.4,3.7,.8,0,2.0])-np.array([1.9,.8,1.1,.1,-.1,4.4,5.5,1.6,4.6,3.4])
print("BF sleep 17.259 / 34.17 expected:",T.bayes_factor(x[:,None],"full"),T.bayes_factor(x[:,None],"negative"))
t=time.time();raw=T.load_raw(1);print("raw",raw.shape,time.time()-t,raw[:2,:4])
t=time.time();c=T.preprocess(raw);print("prep",c.shape,time.time()-t)
d=T.load_derivative(1);print(d.shape)
for k in (0,10,62,63): print(k,np.corrcoef(c[k,5000:-5000],d[k,5000:-5000])[0,1],c[k].std(),d[k].std(),np.abs(c[k,5000:-5000]-d[k,5000:-5000]).max())
E_=T.load_events();ev=E_[(E_["sub"]==1)&(E_.is_target==0)].reset_index(drop=True)
np.savez(sys.argv[2],c=c,d=d);ev.to_pickle(sys.argv[2]+".pkl")
for nm,q in (("mine",c),("deriv",d)):
    t=time.time();e=T.epochs(q,ev.onset.values);a=T.decode(e,ev);print(nm,e.shape,"decode",time.time()-t);print((a[:, ::6]*100).round(1))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
cd $TMPDIR/w; time v/bin/python t1.py ~/work/encore-registry/encore-registry/entries/moerel-2022 $TMPDIR/w/s1.npz
```

```
Exit code 1
['Fp1', 'Fz', 'F3'] 0.0488281 µV
BF sleep 17.259 / 34.17 expected: [17.25888027] [34.41693597]
raw (3173480, 63) 3.2879045009613037 [[-252260.   59670.   64667.   59447.]
 [-252317.   59603.   64811.   59465.]]
prep (64, 793370) 3.3114852905273438
(64, 793370)
0 0.9999986734422041 4201.5317 205.1662 69386.195
10 0.9999995536335035 418.76822 20.44847 5746.46
62 0.9999990753244229 202.03864 9.865239 2208.8816
63 0.9999989129227418 323.2938 15.785768 3032.664
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t1.py", line 13, in <module>
    t=time.time();e=T.epochs(q,ev.onset.values);a=T.decode(e,ev);print(nm,e.shape,"decode",time.time()-t);print((a[:, ::6]*100).round(1))
                                                  ^^^^^^^^^^^^^^
  File "entries/moerel-2022/tempex.py", line 213, in decode
    use &= (ev.timing_predictability == dict(constant=1, varied=2)[isi]).values
ValueError: output array is read-only

real	0m18.827s
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/moerel-2022; python - <<'E'
s=open("tempex.py").read()
a=s.index("    info = dict(line.split"); b=s.index("    return dict(names=")
s=s[:a]+'''    section = {name: dict(line.split("=", 1) for line in body.splitlines() if "=" in line and line[0] != ";")
               for name, body in (part.split("]", 1) for part in text.split("\\n[")[1:] if "]" in part)}
    info = {**section["Common Infos"], **section["Binary Infos"]}
    ch = [section["Channel Infos"][f"Ch{i}"].split(",") for i in range(1, int(info["NumberOfChannels"]) + 1)]
'''+s[b:]
s=s.replace("use = (ev.ori_pair_num == pair).values\n","use = (ev.ori_pair_num == pair).to_numpy(copy=True)\n")
s=s.replace('''    """The raw recording, samples x channels, float32, in the units of the file."""
    n_ch = len(header(sub)["names"])
    return np.frombuffer(read_big(eeg_path(sub, "eeg.eeg")), "<f4").reshape(-1, n_ch)''','''    """The raw recording in microvolts (stored value times the header's resolution), samples x channels, float32."""
    h = header(sub)
    raw = np.frombuffer(read_big(eeg_path(sub, "eeg.eeg")), "<f4").reshape(-1, len(h["names"]))
    raw *= np.array(h["resolution"], np.float32)
    return raw''')
open("tempex.py","w").write(s)
E
cat > $TMPDIR/w/t2.py <<'E'
import sys,time,resource;sys.path.insert(0,sys.argv[1])
import tempex as T,numpy as np,pandas as pd
z=np.load(sys.argv[2]);ev=pd.read_pickle(sys.argv[2]+".pkl")
which=sys.argv[3];q=z[which]
t=time.time();e=T.epochs(q,ev.onset.values);print(which,e.shape,time.time()-t);t=time.time();a=T.decode(e,ev);print(which,"decode",time.time()-t);np.save(sys.argv[2]+which,a)
print((a[:, ::12]*100).round(1),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
cat > $TMPDIR/w/t3.py <<'E'
import sys,time;sys.path.insert(0,sys.argv[1])
import tempex as T,numpy as np,pandas as pd,fsspec,h5py
print(T.header(1)["names"][-2:],T.header(1))
m=T.markers(1);on=m[m.description=="E  1"].position.values;ev=T.load_events();ev=ev[ev["sub"]==1];print(len(on),np.abs((on-1)/4+1-ev.onset.values).max())
p="derivatives/cosmomvpa/sub-01_task-tempex_cosmomvpa.mat"
with fsspec.open(T.files()[p]["url"],block_size=2**20) as f:
    h=h5py.File(f);s=h["ds/samples"];print(s.shape,s.chunks,s.dtype,s.compression);print(list(h["ds/sa"])[:30],list(h["ds"]),list(h["ds/a/fdim"]))
    v=h["ds/a/fdim/values"];print(v.shape);t=h[v[0,1] if v.shape[1]>1 else v[1,0]][()].ravel();print(t[:3],t[-3:],len(t))
    t0=time.time();x=s[:64*3 if s.shape[0]!=8704 else 1]; print(x.shape,time.time()-t0)
    d=np.load(sys.argv[2])["d"];np.save(sys.argv[2]+"cos",x)
    # x feature x trial, chan fastest
    if x.shape[0]==192:
        for off in (-1,0,1):
            for nm,fn in(("floor",np.floor),("round",np.round),("ceil",np.ceil)):
                at=fn(ev.onset.values).astype(int)-1; print(nm,off,np.abs(x[:64]-d[:,at-25+off]).max(), np.abs(x[:64]-d[:,at-25+off]).max(0).__gt__(1e-3).sum())
E
cd $TMPDIR/w; P=~/work/encore-registry/encore-registry/entries/moerel-2022
(OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 v/bin/python t2.py $P $PWD/s1.npz c > o1 2>&1 &  OPENBLAS_NUM_THREADS=1 v/bin/python t2.py $P $PWD/s1.npz d >o2 2>&1 & timeout 200 v/bin/python t3.py $P $PWD/s1.npz > o3 2>&1 & wait); cat o1 o2 o3
```

```
c (6656, 64, 225) 0.07770657539367676
c decode 13.131618738174438
[[49.6 50.2 49.2 48.9 53.2 49.7 50.3 56.3 54.8 52.2 52.9 52.  51.5 50.3
  50.3 50.1 50.2 49.3 48.7]
 [49.4 49.4 48.8 49.8 53.2 51.1 50.9 52.7 52.2 51.8 52.4 49.2 49.8 50.7
  48.8 50.6 48.7 49.2 50. ]
 [50.8 50.6 48.8 50.3 52.  50.2 48.8 55.6 52.5 51.1 51.8 53.6 51.4 49.6
  52.  50.2 50.8 51.4 48.1]
 [48.9 49.2 49.5 50.7 54.5 48.6 52.9 52.9 50.9 50.6 50.7 50.5 51.1 51.
  48.1 49.1 49.3 49.6 51.3]
 [48.9 51.2 49.5 49.4 52.3 51.  48.9 55.2 55.  51.7 51.5 49.5 50.9 49.7
  49.5 50.7 51.9 49.8 49.8]
 [50.  49.2 50.2 50.2 51.9 51.4 49.6 51.6 48.7 49.8 50.5 49.8 50.2 50.
  49.5 51.7 50.5 50.8 49.7]] 1.168632
d (6656, 64, 225) 0.03943991661071777
d decode 12.35128664970398
[[49.6 50.2 49.2 49.  53.2 49.8 50.3 56.3 54.8 52.2 52.9 51.9 51.6 50.4
  50.3 50.1 50.2 49.3 48.7]
 [49.5 49.4 48.8 49.8 53.2 51.1 50.9 52.7 52.3 51.8 52.4 49.2 49.7 50.7
  48.8 50.6 48.7 49.2 50. ]
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export UV_CACHE_DIR=$TMPDIR/uvc; uv pip install -q -p v fsspec aiohttp requests; P=~/work/encore-registry/encore-registry/entries/moerel-2022
cat > full.py <<'E'
import sys,time,resource;sys.path.insert(0,sys.argv[1])
import tempex as T,numpy as np,pandas as pd
subs=[int(s) for s in sys.argv[3].split(",")];E=T.load_events()
for s in subs:
    t=time.time();ev=E[(E["sub"]==s)&(E.is_target==0)].reset_index(drop=True)
    r=T.load_raw(s);c=T.preprocess(r);del r;d=T.load_derivative(s)
    cc=[np.corrcoef(c[k],d[k])[0,1] for k in range(64)] if c.shape==d.shape else c.shape+d.shape
    m=T.markers(s);on=m[m.description=="E  1"].position.values;ao=E[E["sub"]==s].onset.values
    A=T.decode(T.epochs(c,ev.onset.values),ev);B=T.decode(T.epochs(d,ev.onset.values),ev)
    np.savez(f"{sys.argv[2]}/r{s}.npz",A=A,B=B)
    print(s,"mincorr",np.min(cc),len(on),np.abs((on-1)/4+1-ao).max() if len(on)==len(ao) else "LEN",dict(m.description.value_counts()),(m.type=="New Segment").sum(),"flat/noisy",np.round(np.sort(c.std(1))[[0,1,-2,-1]],1),round(time.time()-t),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,flush=True)
E
mkdir -p res
(OPENBLAS_NUM_THREADS=1 v/bin/python full.py $P res 1,3,5,7,9 >f1 2>&1 & OPENBLAS_NUM_THREADS=1 v/bin/python full.py $P res 2,4,6,8,10 >f2 2>&1 & OPENBLAS_NUM_THREADS=1 v/bin/python full.py $P res 11,13,15,17,19 >f3 2>&1 & OPENBLAS_NUM_THREADS=1 v/bin/python full.py $P res 12,14,16,18,20 >f4 2>&1 & (timeout 250 v/bin/python t3.py $P $PWD/s1.npz > o3 2>&1) & wait); cat f1 f2 f3 f4 o3; date -u; free -g|head -2
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > b2.py <<'E'
import pandas as pd,numpy as np
E=pd.read_pickle("E.pkl").reset_index(drop=True);r=E[E.response==1]
print(r.groupby(["is_target","correct"]).rt.describe().to_string())
print("neg rt",(r.rt<0).sum(),r[r.rt<0][["sub","is_target","correct","rt"]].to_string()[:600])
# for each press: time since last target/foil onset from row onset
rows=[]
for (s,q),g in E.groupby(["sub","stream_number"]):
    on=g.time_stimon.values;it=g.is_target.values
    ev=np.flatnonzero((it==1)|(it==2))
    for i in np.flatnonzero(g.response.values==1):
        p=[j for j in ev if on[j]<=on[i]]
        rows.append(dict(sub=s,seq=q,tp=g.timing_predictability.values[0],row=i,it=it[i],correct=g.correct.values[i],rt=g.rt.values[i],since=on[i]-on[p[-1]] if p else np.nan,last=it[p[-1]] if p else 0,since2=on[i]-on[p[-2]] if len(p)>1 else np.nan,nxt=(on[i+1]-on[i]) if i+1<len(on) else np.nan))
R=pd.DataFrame(rows);R.to_pickle("R.pkl")
h=R[R.correct!=0];print((h.rt-h.since).describe(), ((h.rt-h.since)>h.nxt).sum(),((h.rt-h.since)<0).sum())
print(h.groupby(["correct","last"]).size());z=R[R.correct==0];print(z.rt.describe(),z.groupby(["last",pd.cut(z.since,[-1,.5,1,1.5,1.7,1.8,1.9,2,2.1,2.2,2.5,1e3])]).size().to_string())
print(R.groupby(["sub","seq"]).row.apply(lambda x:(np.diff(x)<3).sum()).sum())
gaps=[];
for (s,q),g in E.groupby(["sub","stream_number"]):
    o=g.time_stimon.values[(g.is_target==1)|(g.is_target==2)];gaps+=[(g.timing_predictability.iloc[0],x) for x in np.diff(o)]
G=pd.DataFrame(gaps);print(G.groupby(0)[1].agg(["min","count",lambda x:(x<2).sum()]))
print(r.groupby("sub").rt.min().to_string())
E
v/bin/python b2.py
```

```
1 mincorr 0.9999986838170355 8704 0.0 {'E  1': np.int64(8704), 'E  2': np.int64(8704), 'E  3': np.int64(64), '': np.int64(1)} 1 flat/noisy [  9.    9.4 154.7 205.2] 58 2.148032
3 mincorr 0.9999941645725057 8704 0.0 {'E  1': np.int64(8704), 'E  2': np.int64(8704), 'E  3': np.int64(64), '': np.int64(1)} 1 flat/noisy [ 7.9  8.  69.1 87.2] 59 2.790136
5 mincorr 0.9999983048166399 8704 0.0 {'E  1': np.int64(8704), 'E  2': np.int64(8704), 'E  3': np.int64(64), '': np.int64(1)} 1 flat/noisy [ 7.6  7.7 43.8 48.6] 60 2.904048
7 mincorr 0.9999963776686873 8704 0.0 {'E  1': np.int64(8704), 'E  2': np.int64(8704), 'E  3': np.int64(64), '': np.int64(1)} 1 flat/noisy [ 9.1  9.3 69.5 71.6] 61 2.904048
9 mincorr 0.9999966763158205 8704 0.0 {'E  1': np.int64(8704), 'E  2': np.int64(8704), 'E  3': np.int64(64), '': np.int64(1)} 1 flat/noisy [ 4.4  4.8 32.3 38.7] 58 2.904048
2 mincorr 0.999999457633143 8704 0.0 {'E  1': np.int64(8704), 'E  2': np.int64(8704), 'E  3': np.int64(64), '': np.int64(1)} 1 flat/noisy [ 3861.5  3861.5 12126.5 13944.6] 61 2.104296
4 mincorr 0.9999966260896852 8704 0.0 {'E  1': np.int64(8704), 'E  2': np.int64(8704), 'E  3': np.int64(64), '': np.int64(1)} 1 flat/noisy [ 6.8  7.  38.4 53.2] 58 2.634252
6 mincorr 0.9999861535907604 8704 0.0 {'E  1': np.int64(8704), 'E  2': np.int64(8704), 'E  3': np.int64(64), '': np.int64(1)} 1 flat/noisy [ 8.2  8.2 55.3 60.2] 59 2.933156
8 mincorr 0.9999959790692003 8704 0.0 {'E  1': np.int64(8704), 'E  2': np.int64(8704), 'E  3': np.int64(64), '': np.int64(1)} 1 flat/noisy [  6.2   6.2  60.7 129.7] 60 2.985608
10 mincorr 0.9999949547061183 8704 0.0 {'E  1': np.int64(8704), 'E  2': np.int64(8704), 'E  3': np.int64(64), '': np.int64(1)} 1 flat/noisy [ 6.2  6.7 39.5 43.5] 59 2.985608
11 mincorr 0.9999955425204946 8704 0.0 {'E  1': np.int64(8704), 'E  2': np.int64(8704), 'E  3': np.int64(64), '': np.int64(1)} 1 flat/noisy [ 10.1  10.3 114.4 165.6] 59 2.070504
13 mincorr 0.999994380071716 8704 0.0 {'E  1': np.int64(8704), 'E  2': n
[... 28 more lines not kept]
```

```
count      mean       std       min       25%       50%       75%       max
is_target correct                                                                              
0         -1         22.0  1.535582  0.218140  1.225607  1.392182  1.448451  1.698282  1.992231
           0        372.0  0.000000  0.000000  0.000000  0.000000  0.000000  0.000000  0.000000
           1         20.0  1.661750  0.266339  1.175546  1.467058  1.692200  1.929656  1.992211
1          1          4.0 -0.079843  0.048190 -0.107821 -0.107806 -0.101740 -0.073777 -0.008068
2         -1          5.0 -0.085381  0.043569 -0.107879 -0.107878 -0.107841 -0.095252 -0.008058
3         -1        142.0  0.577871  0.201350  0.192160  0.492163  0.492206  0.625526  1.266922
           0         78.0  0.000000  0.000000  0.000000  0.000000  0.000000  0.000000  0.000000
           1       1112.0  0.563688  0.152286  0.192162  0.492162  0.504190  0.608833  1.192034
neg rt 9         sub  is_target  correct        rt
9049      2          1        1 -0.095680
16057     2          1        1 -0.008068
43860     6          2       -1 -0.095252
46692     6          1        1 -0.107821
52403     7          1        1 -0.107801
55397     7          2       -1 -0.107841
64839     8          2       -1 -0.107879
78918    10          2       -1 -0.008058
125500   15          2       -1 -0.107878
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > st.py <<'E'
import sys;sys.path.insert(0,sys.argv[1])
import tempex as T,numpy as np
from joblib import Parallel,delayed
for K in "AB":
    X=np.stack([np.load(f"res/r{s}.npz")[K] for s in T.SUBJECTS]);cu,un,cc,uc,cv,uv=X.transpose(1,0,2)
    M=dict(cued=cu-.5,uncued=un-.5,att=cu-un,const=(cc+uc)/2-.5,varied=(cv+uv)/2-.5,exp=(cc+uc-cv-uv)/2,attc=cc-uc,attv=cv-uv,inter=cc-uc-cv+uv)
    B=dict(zip(M,Parallel(4)(delayed(T.bayes_factor)(M[k],"two-sided" if k=="inter" else "directional") for k in M)))
    print("raw" if K=="A" else "deriv")
    for k,b in B.items():
        print(k,"S1",T.onset(b),"S2",T.onset(b,-100),"n>10",(b>10).sum(),"n<.1",(b<.1).sum(),"peak",(M[k].mean(0).max()*100).round(2),T.TIMES[M[k].mean(0).argmax()],"runs",T.runs(b>10)[:9],"pts",[int(t) for t in T.TIMES[b>10]] if (b>10).sum()<15 else "")
    a=T.TIMES>200;i2=T.TIMES==200;p=(T.TIMES>=80)&(T.TIMES<=208);l=T.TIMES>300
    print("BF>10 after200",(B["cued"][a]>10).sum(),(B["uncued"][a]>10).sum());print("level", [(M[k][:,a].mean()-M[k][:,i2].mean())*100 for k in("cued","uncued")])
    print("equal period",M["att"][:,p].mean()*100,B["att"][p].round(2)); print("exp >300",l.sum(),(B["exp"][l]>10).sum(),(B["exp"][l]<.1).sum())
    print("inter pts BF>3",[(int(t),round(float(b),1),round(float(m)*100,2)) for t,b,m in zip(T.TIMES,B["inter"],M["inter"].mean(0)) if b>3], B["inter"].max())
    print("BF around onset", {k:dict(zip(T.TIMES[43:52].tolist(),B[k][43:52].round(1).tolist())) for k in("cued","uncued","const","varied")});print({k:dict(zip(T.TIMES[78:92].tolist(),B[k][78:92].round(1).tolist())) for k in("att","attc","attv")})
E
cat > b3.py <<'E'
import pandas as pd,numpy as np
E=pd.read_pickle("E.pkl").reset_index(drop=True);R=pd.read_pickle("R.pkl")
N=E.groupby(["sub","timing_predictability"]).agg(nt=("is_target",lambda x:(x==1).sum()),nf=("is_target",lambda x:(x==2).sum()),pad=("is_target",lambda x:((x==0)|(x==3)).sum()))
R["ev"]=R.row-R.since  # placeholder
print("since 2-2.1 with correct!=0:",((R.since>2)&(R.correct!=0)).sum(),"dup events:",R[R.correct!=0].duplicated(["sub","seq","last"]).sum())
R["on"]=[0]*len(R)
def rate(R,mask,kind):
    x=R[mask&(R["last"]==kind)].copy();return x
key=lambda x:(x.since.round(6))
for nm,m in {"correct col":R.correct!=0,"row onset<=2":R.since<=2}.items():
    for kind,c in((1,"nt"),(2,"nf")):
        x=R[m&(R["last"]==kind)].copy()
        x["evt"]=x.apply(lambda q:E[(E["sub"]==q["sub"])&(E.stream_number==q.seq)].time_stimon.values[int(q.row)]-q.since,axis=1).round(3)
        u=x.drop_duplicates(["sub","seq","evt"]).groupby(["sub","tp"]).size().reindex(N.index,fill_value=0)
        p=(100*u/N[c]).unstack();a=(100*x.groupby(["sub","tp"]).size().reindex(N.index,fill_value=0)/N[c]).unstack()
        print(nm,c,"unique",p.agg(["mean","std","min","max"]).round(2).values.tolist(),"all",a.mean().round(2).tolist())
    y=R[~m|(R["last"]==0)|R.since.isna()].groupby(["sub","tp"]).size().reindex(N.index,fill_value=0)
    for d,q in(("3328",3328),("allnontarget",N["pad"])): print(nm,"FA",d,(100*y/q).unstack().agg(["mean","std","min","max"]).round(3).values.tolist())
print(N.unstack().describe().to_string())
print("pooled",N.groupby("timing_predictability").sum())
E
(OPENBLAS_NUM_THREADS=1 v/bin/python st.py ~/work/encore-registry/encore-registry/entries/moerel-2022 >os 2>&1 & v/bin/python b3.py >ob 2>&1 & wait);cat os ob
```

```
raw
cued S1 84 S2 84 n>10 130 n<.1 46 peak 3.49 260 runs [(80, 432), (456, 488), (496, 500), (508, 532), (540, 576), (664, 672), (680, 684)] pts 
uncued S1 80 S2 80 n>10 86 n<.1 74 peak 2.51 108 runs [(76, 340), (348, 356), (364, 380), (388, 392), (408, 412)] pts 
att S1 232 S2 232 n>10 50 n<.1 102 peak 1.93 280 runs [(228, 320), (332, 348), (356, 392), (416, 420)] pts 
const S1 88 S2 88 n>10 99 n<.1 66 peak 2.14 112 runs [(84, 380), (388, 420), (484, 488), (496, 504), (512, 516), (588, 592)] pts 
varied S1 84 S2 84 n>10 71 n<.1 130 peak 2.12 244 runs [(80, 340), (348, 352)] pts 
exp S1 308 S2 308 n>10 15 n<.1 127 peak 0.89 356 runs [(304, 308), (392, 400), (544, 548)] pts 
attc S1 248 S2 248 n>10 13 n<.1 150 peak 1.52 256 runs [(244, 248), (256, 260), (292, 296), (408, 412)] pts [232, 244, 248, 256, 260, 276, 284, 292, 296, 304, 396, 408, 412]
attv S1 240 S2 240 n>10 37 n<.1 116 peak 2.16 268 runs [(236, 316), (328, 344), (360, 368), (380, 384), (540, 544)] pts 
inter S1 None S2 None n>10 2 n<.1 179 peak 0.96 748 runs [] pts [176, 336]
BF>10 after200 99 53
level [np.float64(-1.1328629162364459), np.float64(-1.428503726768198)]
equal period 0.17794380099067622 [0.0000e+00 2.0000e-02 0.0000e+00 2.0000e-02 4.1000e-01 1.1100e+00
 2.0000e-02 0.0000e+00 8.0000e-02 3.4000e-01 3.0000e-02 1.0000e-02
 1.6000e+00 1.2055e+02 1.0000e-02 2.6000e-01 0.0000e+00 1.0000e-01
 1.0000e-02 0.0000e+00 2.0000e-02 1.0000e-02 1.0000e-02 0.0000e+00
 0.0000e+00 1.0000e-02 7.0000e-02 3.0000e-02 4.1000e-01 1.8000e-01
 7.0000e-02 1.2000e-01 4.5000e-01]
exp >300 124 14 40
inter pts BF>3 [(-84, 6.8, -1.4), (-52, 5.2, -1.15), (176, 15.7, -1.56), (188, 10.0, -1.06), (336, 23.9, -1.62)] 23.891394153459284
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > b4.py <<'E'
import pandas as pd,numpy as np
E=pd.read_pickle("E.pkl").reset_index(drop=True)
N=E.groupby(["sub","timing_predictability"]).agg(nt=("is_target",lambda x:(x==1).sum()),nf=("is_target",lambda x:(x==2).sum()))
G=E.groupby(["sub","stream_number"]).agg(tp=("timing_predictability","first"),nt=("is_target",lambda x:(x==1).sum()),nf=("is_target",lambda x:(x==2).sum()),h=("correct",lambda x:(x==1).sum()),f=("correct",lambda x:(x==-1).sum()),resp=("response","sum"))
f=lambda x:x.unstack().agg(["mean","std","min","max"]).round(2).values.tolist()
print("paper hit 60.96/58.06 sd 11.60 11.49 range 36.73-85.42, 36.73-78.85; foil 11.12 9.89 sd 6.46 6.43 max 28.26 25.00")
H=G.groupby(["sub","tp"]).sum()
print("seq mean",f(100*(G.h/G.nt).groupby([G.index.get_level_values(0),G.tp]).mean()),f(100*(G.f/G.nf).groupby([G.index.get_level_values(0),G.tp]).mean()))
print("swap denom",f(100*H.h/H.nf),f(100*H.f/H.nt))
# window scan from true onsets, row onset as press time; by next event any stream; include offset .108
P=[]
for (s,q),g in E.groupby(["sub","stream_number"]):
    on=g.time_stimon.values;it=g.is_target.values;ev=np.flatnonzero((it==1)|(it==2));pr=np.flatnonzero(g.response.values==1)
    for j in ev: P.append((s,g.timing_predictability.values[0],it[j],[on[i]-on[j] for i in pr if i>=j],[i-j for i in pr if i>=j],len(on)-j,on[-1]-on[j]))
for w in (1.5,1.9,2,2.1,2.2,2.3,2.4,2.5,3,3.5,4,5):
    o=[]
    for k,c in((1,"nt"),(2,"nf")):
        u=pd.Series({}, dtype=float);d=pd.DataFrame([(p[0],p[1],any(x<=w for x in p[3])) for p in P if p[2]==k],columns=["sub","tp","y"]).groupby(["sub","tp"]).y.sum();o.append(f(100*d/N[c].rename_axis(["sub","tp"])))
    print(w,o)
for w in (5,6,7,8,9,10,12):
    o=[]
    for k,c in((1,"nt"),(2,"nf")):
        d=pd.DataFrame([(p[0],p[1],any(x<=w for x in p[4])) for p in P if p[2]==k],columns=["sub","tp","y"]).groupby(["sub","tp"]).y.sum();o.append(f(100*d/N[c].rename_axis(["sub","tp"])))
    print("ev",w,o)
c=E[E.correct!=0];print("rt with correct",c.groupby("correct").rt.describe().to_string());print("response 0, correct!=0",((E.response==0)&(E.correct!=0)).sum(),"rt!=0",((E.response==0)&(E.rt!=0)).sum())
x=E[E.response==1].copy();print("per-sub presses", x.groupby(["sub","timing_predictability"]).correct.value_counts().unstack().fillna(0).astype(int).join(N).to_string())
print("min events after last target/foil in sequence",min(p[5] for p in P),min(p[6] for p in P))
E
v/bin/python b4.py
```

```
paper hit 60.96/58.06 sd 11.60 11.49 range 36.73-85.42, 36.73-78.85; foil 11.12 9.89 sd 6.46 6.43 max 28.26 25.00
seq mean [[60.7, 57.27], [11.89, 13.13], [37.5, 31.25], [89.06, 78.12]] [[9.53, 8.59], [7.22, 6.9], [0.0, 0.0], [28.12, 26.56]]
swap denom [[61.1, 57.48], [12.88, 12.98], [35.42, 34.0], [87.5, 90.91]] [[9.42, 8.32], [6.45, 6.47], [0.0, 0.0], [27.27, 25.0]]
1.5 [[[59.16, 56.8], [12.3, 11.6], [32.65, 34.69], [83.33, 76.92]], [[7.94, 7.82], [5.7, 6.43], [0.0, 0.0], [22.92, 25.0]]]
1.9 [[[59.91, 56.9], [12.21, 11.52], [32.65, 34.69], [85.42, 76.92]], [[9.0, 8.33], [6.02, 6.52], [0.0, 0.0], [23.91, 25.0]]]
2 [[[59.91, 56.9], [12.21, 11.52], [32.65, 34.69], [85.42, 76.92]], [[9.0, 8.33], [6.02, 6.52], [0.0, 0.0], [23.91, 25.0]]]
2.1 [[[59.91, 57.01], [12.21, 11.57], [32.65, 34.69], [85.42, 76.92]], [[9.0, 8.33], [6.02, 6.52], [0.0, 0.0], [23.91, 25.0]]]
2.2 [[[60.54, 57.01], [11.63, 11.57], [34.69, 34.69], [85.42, 76.92]], [[9.54, 8.44], [6.65, 6.54], [0.0, 0.0], [28.26, 25.0]]]
2.3 [[[60.54, 57.01], [11.63, 11.57], [34.69, 34.69], [85.42, 76.92]], [[9.54, 8.44], [6.65, 6.54], [0.0, 0.0], [28.26, 25.0]]]
2.4 [[[60.54, 57.01], [11.63, 11.57], [34.69, 34.69], [85.42, 76.92]], [[9.54, 8.44], [6.65, 6.54], [0.0, 0.0], [28.26, 25.0]]]
2.5 [[[60.64, 57.01], [11.4, 11.57], [36.73, 34.69], [85.42, 76.92]], [[9.95, 8.54], [6.93, 6.58], [0.0, 0.0], [28.26, 25.0]]]
3 [[[60.64, 57.41], [11.4, 11.4], [36.73, 34.69], [85.42, 76.92]], [[10.05, 8.85], [6.97, 6.72], [0.0, 0.0], [28.26, 25.0]]]
3.5 [[[60.75, 57.83], [11.4, 11.06], [36.73, 34.69], [85.42, 76.92]], [[10.47, 9.35], [7.22, 7.31], [0.0, 0.0], [30.43, 26.53]]]
4 [[[61.16, 58.24], [11.38, 11.02], [36.73, 34.69], [85.42, 76.92]], [[11.22, 9.75], [8.35, 7.78], [0.0, 0.0], [34.78, 30.61]]]
5 [[[61.69, 58.75], [11.0, 10.65], [38.78, 34.69], [85.42, 76.92]], [[12.94, 10.8], [10.06, 8.49], [0.0, 0.0], [43.48, 32.65]]]
ev 5 [[[59.69, 56.8], [12.45, 11.6], [32.65, 34.69], [85.42, 76.92]], [[8.68, 8.02], [5.92, 6.3], [0.0, 0.0
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; P=~/work/encore-registry/encore-registry/entries/moerel-2022; grep -io "[^.]*openneuro[^.]*\.[^.]*\.[^.]*" ~/work/encore-registry/encore-registry/paper/*.txt | sort -u; grep -n -i "data availab" -A3 ~/work/encore-registry/encore-registry/paper/*.txt | cut -c1-500
cat > amp.py <<'E'
import sys;sys.path.insert(0,sys.argv[1])
import tempex as T,numpy as np
s=int(sys.argv[2]);d=T.load_derivative(s);n=T.header(s)["names"]+["Cz"];E=T.load_events();e=E[(E["sub"]==s)&(E.is_target==0)]
x=T.epochs(d,e.onset.values);pp=np.ptp(x,2);med=np.median(pp,0);big=np.abs(d).max(0)>1000
print(s,"median ptp per ch top",[(n[i],round(float(med[i]),1)) for i in np.argsort(-med)[:4]],"median ch",round(float(np.median(med)),1),"trials with ptp>1000uV in any ch",int((pp.max(1)>1000).sum()),"of",len(pp),"chs>1000 med",int((med>1000).sum()),"frac samples>1mV",round(float(big.mean()),3),"max",round(float(np.abs(x).max())),"flat trials-ch",int((pp<.01).sum()))
if s in(2,19,20):
    for i in np.argsort(-med)[:3]:
        y=d[i]; f=np.abs(np.fft.rfft(y[100000:200000]*np.hanning(100000)));fr=np.fft.rfftfreq(100000,.004);print("  ",n[i],"std by 10th",[round(float(q.std())) for q in np.array_split(y,10)],"top freq",fr[f.argmax()],"50Hz share",round(float((f[(fr>49)&(fr<51)]**2).sum()/(f**2).sum()),3))
E
for b in "1 2 3 4" "5 6 7 8" "9 10 11 12" "13 14 15 16" "17 18 19 20"; do (for s in $b; do OPENBLAS_NUM_THREADS=1 v/bin/python amp.py $P $s; done >a_${b%% *} 2>&1) & [ "$b" = "9 10 11 12" ] && wait; done; wait; cat a_*
cat > ver.py <<'E'
import sys;sys.path.insert(0,sys.argv[1])
import tempex as T
a,b=T.files("1.0.0"),T.files();print(len(a),len(b),"changed",[k for k in a if k in b and a[k]["id"]!=b[k]["id"]],"removed",[k for k in a if k not in b][:5],"added",len([k for k in b if k not in a]),[k for k in b if k not in a and "deriv" not in k][:5]);print("dup ids",len({v["id"] for v in b.values()}),len(b))
E
v/bin/python ver.py $P; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

Nothing in the recordings blocks the analysis. Version 1.1.0 is the newest and leaves the 1.0.0 recordings unchanged. I'll check the chart guidance, then write the notebook.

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/83285a07ca2458450e36798f3cfff5f1/dataviz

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
python - <<'E'
import json
n=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"))
print(n["metadata"],n["nbformat"],n["nbformat_minor"])
for c in n["cells"][:9]+n["cells"][-2:]: print("=====",c["cell_type"],c["metadata"],c.get("id"));print("".join(c["source"])[:1800])
E
sed -n 60,330p tools/entry.py; sed -n 1,60p entries/fouke-2025/requirements.lock.txt | head -8
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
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

[... 458 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -m14 "slot\|surface.*#" /tmp/claude-1001/bundled-skills/2.1.354/83285a07ca2458450e36798f3cfff5f1/dataviz/references/palette.md | cut -c1-260; sed -n 330,500p tools/entry.py
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
35:  --surface-1:      #191919;
52:| Slot | Hue | Light | Dark |
70:chart forms carry a series cap: **the first three slots validate all-pairs
73:facet: the fourth slot puts yellow and orange on screen
76:both modes, so re-ordering cannot raise the cap. Four light-mode slots (orange,
83:The slot **ordering** is the CVD-safety mechanism, not cosmetic - candidate
93:once, the second takes the next categorical slot's hue (orange), each as its own
126:Dark: same four steps - all clear 3:1 on the dark surface (`#191919`), and good
127:is the same green as dark slot 6. On the light surface, warning and
130:deliberately distinct from the categorical slots so a status color never
        # names the datasets it is about (docs/protocol.md, the attempt record).
        import datasets as archive_datasets
        used = [archive_datasets.folder(archive_datasets.key_of(d["archive"], str(d["id"])))
                for d in attempt.get("datasets") or ([attempt["dataset"]] if attempt.get("dataset") else [])]
        # The rule is the protocol's from pilot-15. An attempt made under an earlier version is not held to it: its
        # agents had not been told (a chain under way when the rule reached main ended in a failed check, as
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 50,66p /tmp/claude-1001/bundled-skills/2.1.354/83285a07ca2458450e36798f3cfff5f1/dataviz/references/palette.md
cat >> entries/moerel-2022/tempex.py <<'E'


def critical_t(threshold=10, n=20):
    """The t value above which the directional Bayes factor of n participants exceeds the threshold (it rises with t)."""
    return optimize.brentq(lambda t: np.log(_bf(t, n, [(0.5, np.inf)]) / threshold), 1, 15)


# ---------------------------------------------------------------- one participant, and the button presses
def participant(sub, ev):
    """Everything the notebook needs of one participant: accuracies from the raw recording and from the authors'
    preprocessed file (each 6 x 225, order of CONDITIONS), and checks of the recording."""
    ev = ev[ev["sub"] == sub]
    use = ev[ev.is_target == 0].reset_index(drop=True)
    m = markers(sub)
    at = m.position[m.description == "E  1"].values
    raw = load_raw(sub)
    seconds = len(raw) / FS_RAW
    cont = preprocess(raw, workers=1)
    del raw
    x = epochs(cont, use.onset.values)
    out = dict(sub=sub, minutes=seconds / 60, markers=len(at), events=len(ev),
               onset_mismatch=np.abs((at - 1) / 4 + 1 - ev.onset.values).max(),
               clock_ms=_clock_residual(at, ev.time_stimon.values), acc=decode(x, use))
    theirs = load_derivative(sub)
    out["min_r"] = min(np.corrcoef(a, b)[0, 1] for a, b in zip(cont, theirs))
    ptp = np.ptp(x, axis=2)
    del cont, x
    out["acc_theirs"] = decode(epochs(theirs, use.onset.values), use)
    out["median_ptp_uv"] = np.median(ptp)
    out["trials_over_1mv"] = int((ptp.max(1) > 1000).sum())
    out["worst_channel"] = (header(sub)["names"] + ["Cz"])[int((ptp > 1000).sum(0).argmax())]
    return out


def _clock_residual(position, seconds):
    """Largest deviation (ms) between the EEG markers and the stimulus computer's times after a straight-line fit."""
    fit = np.polyfit(position / FS_RAW, seconds, 1)
    return 1000 * np.abs(np.polyval(fit, position / FS_RAW) - seconds).max()


def presses(ev):
    """One row per button press: the last target or foil before it (`kind` 1 or 2, `event` its row) and the time from
    that event's onset to the onset of the stimulus on which the press was logged (`since`, s)."""
    rows = []
    for (sub, seq), g in ev.groupby(["sub", "stream_number"]):
        on, kind = g.time_stimon.values, g.is_target.values
        special = np.flatnonzero((kind == 1) | (kind == 2))
        for i in np.flatnonzero(g.response.values == 1):
            before = special[special <= i]
            j = before[-1] if len(before) else None
            rows.append(dict(sub=sub, isi=g.timing_predictability.values[0], correct=g.correct.values[i],
                             rt=g.rt.values[i], kind=0 if j is None else kind[j],
                             event=-1 if j is None else g.index[j], since=np.inf if j is None else on[i] - on[j]))
    return pd.DataFrame(rows)


def rates(ev, press, counted):
    """Percent of targets and of foils with a counted press, and the presses not counted, per participant and ISI."""
    size = ev.groupby(["sub", "timing_predictability"]).is_target.value_counts().unstack()
    out = {}
    for name, kind in (("hit", 1), ("foil", 2)):
        p = press[counted & (press.kind == kind)].drop_duplicates("event").groupby(["sub", "isi"]).size()
        out[name] = 100 * p.reindex(size.index, fill_value=0) / size[kind]
    out["other presses"] = press[~counted].groupby(["sub", "isi"]).size().reindex(size.index, fill_value=0)
    out["analysed non-targets"], out["all non-targets"] = size[0], size[0] + size[3]
    return pd.DataFrame(out)
E
sed -i 's/^from scipy import integrate, signal, stats/from scipy import integrate, optimize, signal, stats/' entries/moerel-2022/tempex.py
cat > entries/moerel-2022/requirements.in <<'E'
aiohttp
fsspec
h5py
joblib
matplotlib
numpy
pandas
requests
scipy
E
cat > entries/moerel-2022/entry.yaml <<'E'
schema_version: 1
name: moerel-2022
type: reproduction
title: Feature-based attention and temporal expectation in EEG orientation decoding (Moerel et al. 2022)
description: Tests the findings of Moerel et al. (2022) on OpenNeuro ds004043, EEG of 20 participants who
  watched rapid sequences of overlaid blue and orange gratings. From the raw recordings it decodes the cued
  and the uncued orientation over time, and tests the onset of decoding, the effect of attention, the effect
  of temporal expectation and their interaction with the paper's Bayes factors. It also scores the target
  detection task.
license: Apache-2.0
notebooks:
- path: reproduce_moerel_2022.ipynb
  title: Reproducing Moerel et al. (2022) from OpenNeuro ds004043
  runtime_minutes: 10
helpers:
- tempex.py
related:
- id: openneuro:ds004043/1.1.0
  relation: uses_data
- id: doi:10.1038/s41598-022-10687-x
  relation: reproduces
E
python tools/entry.py lock entries/moerel-2022; cat > $TMPDIR/w/t4.py <<'E'
import sys,time,resource;sys.path.insert(0,sys.argv[1])
import tempex as T
E=T.load_events();t=time.time();r=T.participant(18,E);print({k:v for k,v in r.items() if "acc" not in k},time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print([T.critical_t(k) for k in(3,10,30)]);p=T.presses(E);print(T.rates(E,p,p.correct!=0).unstack().mean().round(3).to_string())
E
cd $TMPDIR/w; OPENBLAS_NUM_THREADS=1 v/bin/python t4.py ~/work/encore-registry/encore-registry/entries/moerel-2022
```

```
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
(OKLab ×100, >=8 target), worst adjacent normal-vision Delta E 20.5 light / 21.1
dark (>=15 floor). Under `--pairs all` (scatter, bubble, choropleth, small
wrote moerel-2022/requirements.lock.txt (Python 3.13, with hashes)
{'sub': 18, 'minutes': 76.61200000000001, 'markers': 8704, 'events': 8704, 'onset_mismatch': np.float64(0.0), 'clock_ms': np.float64(0.5455150701436651), 'min_r': np.float64(0.9999981466516521), 'median_ptp_uv': np.float32(34.90061), 'trials_over_1mv': 0, 'worst_channel': 'Fp1'} 40.009422063827515 1.952416
[2.3466848698340415, 2.8465231143681775, 3.3226629503228815]
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/build.py <<'PYEOF'
import nbformat,sys,hashlib
from nbformat.v4 import *
C=[]
def md(s): C.append(new_markdown_cell(s.strip()))
def code(s,*tags): C.append(new_code_cell(s.strip(),metadata={"tags":list(tags)} if tags else {}))
md('''
# Reproducing Moerel et al. (2022) from OpenNeuro ds004043

**Paper.** Moerel D, Grootswagers T, Robinson AK, Shatek SM, Woolgar A, Carlson TA, Rich AN (2022). The time-course of
feature-based attention effects dissociated from temporal expectation and target-related processes. *Scientific
Reports*. [doi:10.1038/s41598-022-10687-x](https://doi.org/10.1038/s41598-022-10687-x). The claims file was written
from the version of record as served by PubMed Central (PMC9050682) and the paper's code.

**Dataset.** [OpenNeuro ds004043](https://openneuro.org/datasets/ds004043/versions/1.1.0), snapshot 1.1.0, DOI
10.18112/openneuro.ds004043.v1.1.0. The paper cites the dataset without a version. 1.1.0 is the most recent of its two
snapshots. The other, 1.0.0, was made four hours earlier and has the same recordings and event tables, without
`derivatives/` and `sourcedata/` (compared below). The `id` (checksum) of every file read is printed below.

**What it holds.** The raw 1000 Hz EEG of 20 participants (63 channels, reference Cz), an event table for each, and the
authors' own preprocessed data. The analysis starts from the raw EEG. The authors' preprocessed continuous files are
used to check the preprocessing and as a variant of every EEG result.

**Method details from outside the claims file.** The claims' criteria give the method. Filter and downsampling defaults
come from EEGLAB functions that the paper's code (OSF 10.17605/OSF.IO/5B8K6, `step1_preprocessing.m`) calls; `tempex.py`
lists each with its source. No random numbers are drawn anywhere in this notebook.

| Claim | Status |
|---|---|
| behaviour-hit-rate | tested |
| behaviour-foil-false-alarms | tested |
| behaviour-nontarget-false-alarms | tested |
| behaviour-discriminate-colours | tested |
| fig2a-cued-onset | tested |
| fig2a-uncued-onset | tested |
| fig2b-attention-onset | tested |
| fig2-initially-equal | tested |
| fig2a-cued-maintained-uncued-decreases | tested |
| fig3a-constant-varied-onsets | tested |
| fig3b-no-expectation-effect | tested |
| fig3b-few-points-constant-stronger | tested |
| fig4a-attention-onset-constant | tested |
| fig4b-attention-onset-varied | tested |
| fig4c-no-interaction | tested |
| fig4c-few-points-varied-larger | tested |

No claim is blocked.
''')
code('''
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"      # many small solves: one thread each, participants in parallel
import io
import time

import fsspec
import h5py
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from joblib import Parallel, delayed

import tempex as tx

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
T = tx.TIMES
events = tx.load_events()
print(f"{len(events)} events of {events['sub'].nunique()} participants from {tx.DATASET} {tx.TAG}")
''')
md('''
## Data check

First the event tables against the design in the Methods, then the recordings.
''')
code('''
names = {0: "analysed non-target", 1: "target", 2: "foil", 3: "padding"}
seq = events.groupby(["sub", "stream_number"]).agg(
    isi=("timing_predictability", "first"), colour=("target_col", "first"), orientation=("target_ori", "first"),
    stimuli=("onset", "size"), n_targets=("n_targets", "first"), n_foils=("n_distractors", "first"),
    **{v.replace(" ", "_"): ("is_target", lambda x, k=k: (x == k).sum()) for k, v in names.items()}).reset_index()
print("Sequences per participant:", seq.groupby("sub").size().unique(), "(paper 64)")
print("Constant ISI sequences per participant:", (seq.isi == 1).groupby(seq["sub"]).sum().unique(), "(half of 64)")
print("Range per sequence:")
print(seq[["stimuli", "analysed_non-target", "target", "foil", "padding"]].agg(["min", "max"]).to_string())
print("Paper: 128 to 144 stimuli, 104 analysed, 1 or 2 targets, 1 or 2 foils")
print("Sequences whose n_targets / n_distractors differ from the counted targets / foils:",
      int((seq.n_targets != seq.target).sum()), "/", int((seq.n_foils != seq.foil).sum()))
for k, v in names.items():
    g = events[events.is_target == k]
    print(f"{v}: cued orientations {sorted(g.att_ori.unique())}, uncued {sorted(g.unatt_ori.unique())}")
use = events[events.is_target == 0]
print("Analysed stimuli per sequence and orientation combination:",
      use.groupby(["sub", "stream_number", "att_ori", "unatt_ori"]).size().unique(), "(8 combinations, balanced)")
isi = events[events.ISI_dur > 0]
for k, v in ((1, "constant"), (2, "varied")):
    g = isi[isi.timing_predictability == k]
    print(f"{v} ISI: measured {1000 * g.ISI_dur.min():.1f} to {1000 * g.ISI_dur.max():.1f} ms, planned values",
          g.blank_dur.round(4).nunique())
print("Stimulus duration measured: %.1f to %.1f ms" % (1000 * events.stim_dur.min(), 1000 * events.stim_dur.max()))
key = ["att_ori", "unatt_ori", "gabor_phase_att"]
print("Distinct stimulus lists among participants:",
      len({tuple(g.gabor_phase_att.round(6)) for _, g in events.groupby("sub")}), "of 20")
''','sanity')
code('''
new, old = tx.files(), tx.files("1.0.0")
print("Files in 1.0.0 whose content differs in 1.1.0:", [k for k in old if new.get(k, {}).get("id") != old[k]["id"]])
print("Folders added in 1.1.0:", sorted({k.split("/")[0] for k in new if k not in old}))
rec = [k for k in new if k.endswith(("_eeg.eeg", "_events.tsv", ".fdt"))]
print("Recordings, event tables and preprocessed files:", len(rec), "; distinct checksums:", len({new[k]["id"] for k in rec}))
print("\\nFiles read, with their id:")
for k in sorted(new):
    if k.endswith((".eeg", ".vhdr", ".vmrk", "_events.tsv", ".fdt")) or k.endswith("sub-01_task-tempex_cosmomvpa.mat"):
        print(k.split("/")[-1], new[k]["id"])
''','sanity')
code('''
started = time.time()
results = Parallel(4)(delayed(tx.participant)(s, events) for s in tx.SUBJECTS)
print(f"20 recordings read, preprocessed and decoded in {(time.time() - started) / 60:.1f} min")
print(pd.DataFrame([{k: v for k, v in r.items() if not k.startswith("acc")} for r in results]).round(6).to_string(index=False))
h = tx.header(1)
print("\\nHeader, participant 1:", len(h["names"]), "channels,", h["interval_us"], "us per sample, unit", set(h["unit"]),
      ", stored value times", set(h["resolution"]))
print("Channel lists that differ from participant 1:", [s for s in tx.SUBJECTS if tx.header(s)["names"] != h["names"]])
''','sanity')
md('''
Every participant has one stimulus marker per row of the event table, at the listed onset. The marker times and the
stimulus computer's own times agree after a straight-line fit to within the milliseconds in `clock_ms`, so the events
and the EEG share one clock. `min_r` is the lowest correlation, over the 64 channels, between the continuous data
preprocessed here and the authors' file. Amplitudes (`median_ptp_uv`, peak to peak in an epoch) are plausible for scalp
EEG in microvolts.
''')
code('''
# Epochs: compare with the authors' stored epochs of participant 1 (first three time points, all channels and events).
path = "derivatives/cosmomvpa/sub-01_task-tempex_cosmomvpa.mat"
with fsspec.open(tx.files()[path]["url"], block_size=2 ** 20) as f, h5py.File(f) as mat:
    stored = mat["ds/samples"][:192]                                 # channels vary fastest, then time; events in columns
    values = mat["ds/a/fdim/values"]
    stored_times = mat[values[1, 0]][()].ravel()
mine = tx.epochs(tx.load_derivative(1), events[events["sub"] == 1].onset.values)[:, :, :3]
diff = np.abs(stored.reshape(3, 64, -1).transpose(2, 1, 0) - mine).max()
print(f"Stored epochs: {len(stored_times)} times, {stored_times[0]:.0f} to {stored_times[-1]:.0f} ms;"
      f" here {len(T)}, {T[0]} to {T[-1]} ms")
print(f"Largest difference between stored epochs and the epochs cut here: {diff:.3g} uV")

# Bayes factors: the BayesFactor manual's one-sample example (R's sleep data) prints 17.25888 for the whole Cauchy
# prior and 34.41694 for its negative half.
sleep = np.array([-1.2, -2.4, -1.3, -1.3, 0.0, -1.0, -1.8, -0.8, -4.6, -1.4])[:, None]
print("Bayes factors of the sleep example:", tx.bayes_factor(sleep, "full").round(5), tx.bayes_factor(sleep, "negative").round(5))
print(f"With 20 participants the directional Bayes factor exceeds 10 when t(19) > {tx.critical_t(10):.3f}")
''','sanity')
code('''
acc = np.stack([r["acc"] for r in results])                 # participant x condition x time
acc_theirs = np.stack([r["acc_theirs"] for r in results])
print("Conditions:", tx.CONDITIONS)
pre, post = T < 0, (T >= 80) & (T <= 300)
check = pd.DataFrame({"before onset": 100 * acc[:, :2][:, :, pre].mean((1, 2)),
                      "80 to 300 ms": 100 * acc[:, :2][:, :, post].mean((1, 2))}, index=list(tx.SUBJECTS))
check["difference"] = check.iloc[:, 1] - check.iloc[:, 0]
print("Accuracy (%), mean of cued and uncued orientation, per participant:")
print(check.round(2).T.to_string())
print("Participants with higher accuracy after than before stimulus onset:", int((check.difference > 0).sum()), "of 20;",
      "smallest difference %.2f" % check.difference.min())
print("Group mean before onset: %.2f%% (range over time points %.2f to %.2f)" % (
    check.iloc[:, 0].mean(), 100 * acc[:, :2][:, :, pre].mean((0, 1)).min(), 100 * acc[:, :2][:, :, pre].mean((0, 1)).max()))
''','sanity')
md('''
The orientation labels can be decoded after stimulus onset and not before it, in every participant, so the labels belong
to the recordings they come with and are in time with them. The epochs and Bayes factors match their references.
''')
md('''
### Problems found in the data

Each cell loads only what it needs.
''')
code('''
import pandas as pd
import tempex as tx
ev = pd.read_csv(tx.files()["sub-01/eeg/sub-01_task-tempex_events.tsv"]["url"], sep="\\t")
mk = tx.markers(1)
marker_s = (mk.position[mk.description == "E  1"].values - 1) / 1000        # position in the 1000 Hz recording
print("events.tsv onset, first three:", ev.onset[:3].tolist(), " duration:", ev.duration.unique().tolist())
print("marker times in the recording (s):", marker_s[:3].tolist(), "; recording ends near", round(marker_s[-1]), "s")
print("onset step / marker step in ms:", (ev.onset.diff() / (1000 * pd.Series(marker_s).diff())).describe()[["min", "max"]].round(6).tolist())
print("largest |(onset - 1) / 250 - marker time|:", abs((ev.onset - 1) / 250 - marker_s).max(), "s")
''','finding-onset-units')
code('''
import tempex as tx
ev = tx.load_events()
p = tx.presses(ev)
scored = p[p.correct != 0]
print("Presses:", len(p), "; with a non-zero rt:", int((p.rt != 0).sum()), "; negative rt:", int((p.rt < 0).sum()))
print("(stimulus on which the press was logged) - (target or foil onset) - rt, ms: quartiles",
      (1000 * (scored.since - scored.rt)).quantile([.25, .5, .75]).round(1).tolist())
c = scored[scored.isi == 1]
grid = [.192, .492, .792]
print("Constant ISI: share of rt within 10 ms of 192, 492 or 792 ms: %.2f of %d" % (
    sum(((c.rt - g).abs() < .010) for g in grid).mean(), len(c)))
print(c.rt.round(2).value_counts().head(6).to_string())
''','finding-rt')
code('''
import tempex as tx
print("Files outside the participants' folders:", [k for k in tx.files() if k.count("/") == 0])
print("Any participants, channels, electrodes or events description file:",
      [k for k in tx.files() if any(w in k for w in ("participants", "channels", "electrodes", "events.json"))])
ev = tx.load_events()
print("Coded columns without a description:")
for c in ("timing_predictability", "target_col", "is_target", "ori_pair_num", "correct"):
    print(" ", c, sorted(ev[c].unique().tolist()))
''','finding-undocumented')
code('''
import numpy as np
import tempex as tx
y = tx.load_derivative(20)[tx.header(20)["names"].index("PO8")]
print("Participant 20, PO8, SD (uV) in ten equal parts of the recording:", [round(float(np.std(q))) for q in np.array_split(y, 10)])
print("O2, for comparison:", [round(float(np.std(q))) for q in np.array_split(tx.load_derivative(20)[17], 10)])
''','finding-noisy-channel')
md('''
- `onset` in the event tables is in samples of the 250 Hz preprocessed data, counted from 1, and `duration` is in
  milliseconds. BIDS defines both in seconds.
- `rt` is not the time of the key press. Its values follow the stimulus onsets, about 108 ms less than the time from the
  target or foil to the stimulus on which the press was logged. The press times are known to about one stimulus.
- There is no `participants.tsv`, no description of the event columns and no list of bad channels. The codes can be
  read from the design and the paper's code.
- Channel PO8 of participant 20 has an SD in the thousands of microvolts in three tenths of the recording. The paper
  applies no artefact rejection, so none is applied.

## Behaviour

**Method** (criteria of the four claims). A press counts for a target or a foil when it falls within 2000 ms of its onset. The
time used first is the experiment's own scoring (`correct` is 1 for a target, -1 for a foil, 0 for neither; its `rt`
never reaches 2 s). As `rt` follows the stimulus onsets, the time of the stimulus on which the press was logged is run
as a second measure.
''')
code('''
press = tx.presses(events)
first = events[events.is_target.isin([1, 2])]
gap = first.groupby(["sub", "stream_number"]).time_stimon.diff().dropna()
print(f"Shortest time between two targets or foils: {gap.min():.2f} s, so no press is within 2 s of two events")
print("Presses with correct = 1 that follow a target / foil:", (press[press.correct == 1].kind.value_counts().to_dict()),
      "; correct = -1:", press[press.correct == -1].kind.value_counts().to_dict(), "(1 target, 2 foil)")
print("Largest rt of a scored press: %.3f s; smallest time since the last event among the others: %.2f s" % (
    press[press.correct != 0].rt.max(), press[press.correct == 0].since.min()))
table = {"scored by the experiment": tx.rates(events, press, press.correct != 0),
         "stimulus onset within 2 s": tx.rates(events, press, press.since <= 2)}
paper = {"hit": [(60.96, 11.60, 36.73, 85.42), (58.06, 11.49, 36.73, 78.85)],
         "foil": [(11.12, 6.46, 0.00, 28.26), (9.89, 6.43, 0.00, 25.00)]}

def show(name, column=None):
    for k, isi in enumerate(("constant", "varied"), 1):
        print(f"  {isi:9s} paper mean {paper[name][k-1][0]:.2f} SD {paper[name][k-1][1]:.2f} range {paper[name][k-1][2]:.2f} to {paper[name][k-1][3]:.2f}")
        for how, r in table.items():
            v = r[name].xs(k, level=1)
            print(f"            {how}: mean {v.mean():.2f} SD {v.std():.2f} range {v.min():.2f} to {v.max():.2f}")
''')
md('''
### behaviour-hit-rate

> Participants detected the targets with a mean hit rate of 60.96% in the constant interval condition and 58.06% in the
> varied interval condition.
''')
code('''
print("Hit rate (%), tolerance 54.86 to 67.06 constant and 52.25 to 63.87 varied")
show("hit")
print("\\nPer participant (%), scored by the experiment:")
print(table["scored by the experiment"].hit.unstack().round(1).set_axis(["constant", "varied"], axis=1).T.to_string())
''','claim:behaviour-hit-rate')
md('''@hit''')
md('''
### behaviour-foil-false-alarms

> Participants responded to foils, which show the target orientation in the uncued colour, at a mean rate of 11.12% in the
> constant and 9.89% in the varied interval condition.

Readings (a) and (b) of the criterion are the same here, as no press falls within 2 s of two events.
''')
code('''
print("Foil false alarm rate (%), tolerance 10.01 to 12.23 constant and 8.90 to 10.88 varied")
show("foil")
print("\\nPer participant (%), scored by the experiment:")
print(table["scored by the experiment"].foil.unstack().round(1).set_axis(["constant", "varied"], axis=1).T.to_string())
r = table["scored by the experiment"]
print("\\nVariant, every scored press counted (a second press on one foil too), mean per condition:",
      [round(float(v), 2) for v in (100 * press[press.correct == -1].groupby(["sub", "isi"]).size().reindex(r.index, fill_value=0)
       / events[events.is_target == 2].groupby(["sub", "timing_predictability"]).size()).groupby(level=1).mean()])
print("\\nVariant, longer windows (from the event to the stimulus of the press):")
for w in (1.5, 2, 2.5, 3, 3.5, 4, 5):
    q = tx.rates(events, press, press.since <= w)
    print(f"  {w} s: foils", q.foil.groupby(level=1).mean().round(2).tolist(), " max", q.foil.groupby(level=1).max().round(2).tolist(),
          " targets", q.hit.groupby(level=1).mean().round(2).tolist())
''','claim:behaviour-foil-false-alarms')
md('''@foil''')
md('''
### behaviour-nontarget-false-alarms

> False alarms on non-target trials were rare, with a mean rate of 0.34% in both interval conditions.
''')
code('''
print("Tolerance 0.306 to 0.374. Paper: constant SD 0.41, range 0.00 to 1.68; varied SD 0.45, range 0.03 to 1.95")
for how, r in table.items():
    for label, col in (("(a) 104 analysed stimuli per sequence", "analysed non-targets"), ("(b) with padding", "all non-targets")):
        v = (100 * r["other presses"] / r[col]).unstack()
        for k, isi in ((1, "constant"), (2, "varied")):
            print(f"{how}, {label}, {isi}: mean {v[k].mean():.3f} SD {v[k].std():.3f} range {v[k].min():.2f} to {v[k].max():.2f}")
print("\\nPresses not within 2 s of a target or foil, per participant:")
print(table["scored by the experiment"]["other presses"].unstack().set_axis(["constant", "varied"], axis=1).T.to_string())
''','claim:behaviour-nontarget-false-alarms')
md('''@non''')
md('''
### behaviour-discriminate-colours

> Participants were engaged in the task and told apart the orientations of the cued and the uncued colour, responding
> more often to targets than to foils in both interval conditions.
''')
code('''
for how, r in table.items():
    d = (r.hit - r.foil).unstack()
    for k, isi in ((1, "constant"), (2, "varied")):
        print(f"{how}, {isi}: hits {r.hit.xs(k, level=1).mean():.2f}%, foils {r.foil.xs(k, level=1).mean():.2f}%; "
              f"higher for targets in {(d[k] > 0).sum()} of 20 participants, smallest difference {d[k].min():.1f} points")
''','claim:behaviour-discriminate-colours')
md('''@disc''')
md('''
## Orientation decoding

**Method** (claims header, shared method). At each time point a regularised linear discriminant analysis on all 64
channels, trained with one sequence left out, decodes 22.5 against 112.5 and 67.5 against 157.5 degrees; the two
accuracies are averaged. Bayes factors compare the 20 participants' values with chance or with zero. The onset is the
second consecutive time point with BF > 10, searched from 0 ms (S1) or from -100 ms (S2).
''')
code('''
def measures(a):
    """The nine group measures (participants x times, in accuracy), from the six conditions of tx.CONDITIONS."""
    cued, uncued, cued_c, uncued_c, cued_v, uncued_v = a.transpose(1, 0, 2)
    return {"cued": cued - .5, "uncued": uncued - .5, "attention": cued - uncued,
            "constant": (cued_c + uncued_c) / 2 - .5, "varied": (cued_v + uncued_v) / 2 - .5,
            "expectation": (cued_c + uncued_c - cued_v - uncued_v) / 2,
            "attention, constant": cued_c - uncued_c, "attention, varied": cued_v - uncued_v,
            "interaction": cued_c - uncued_c - cued_v + uncued_v}

M, M2 = measures(acc), measures(acc_theirs)
kind = lambda k: "two-sided" if k == "interaction" else "directional"
def factors(m):
    return dict(zip(m, Parallel(4)(delayed(tx.bayes_factor)(m[k], kind(k)) for k in m)))
BF, BF2 = factors(M), factors(M2)
STARTS = {"S1": 0, "S2": -100}

def report_onset(k, value, tolerance):
    print(f"{k}: paper {value} ms, accepted {value - tolerance:.1f} to {value + tolerance:.1f} ms")
    for label, bf in (("from the raw EEG", BF[k]), ("authors' preprocessed EEG", BF2[k])):
        print(f"  {label}: onset", {s: tx.onset(bf, t) for s, t in STARTS.items()}, "ms;",
              int((bf > 10).sum()), "of 225 points with BF > 10,", int((bf[T < 0] > 10).sum()), "of them before 0 ms")
    m = M[k]
    near = np.abs(T - value) <= 16
    print("  BF near the onset:", {int(t): float(f"{b:.3g}") for t, b in zip(T[near], BF[k][near])})
    peak = m.mean(0).argmax()
    print(f"  largest group mean {100 * m.mean(0)[peak]:.2f} points at {T[peak]} ms, {(m[:, peak] > 0).sum()} of 20 participants above zero")
    t = lambda x: x.mean(0) / (x.std(0, ddof=1) / np.sqrt(len(x)))
    def by_t(x, threshold):
        return tx.onset(np.where(t(x) > tx.critical_t(threshold, len(x)), 99, 0))
    print("  onset (S1) with BF > 3, 10, 30:", [by_t(m, th) for th in (3, 10, 30)])
    left = pd.Series([by_t(np.delete(m, i, 0), 10) for i in range(20)])
    print("  onset (S1, BF > 10) leaving out one participant, ms: number of times", left.value_counts().sort_index().to_dict())

BLUE, ORANGE, INK, GREY = "#257de0", "#f47230", "#333333", "#b5b5b5"
def panel(axes, series, centre, ylabel, lim, bf_only=None):
    """Group means with the 95% interval over participants (above) and the Bayes factors (below)."""
    top, low = axes
    for (label, k, colour) in series:
        y = 100 * M[k]
        mean, half = y.mean(0) + centre, 2.093 * y.std(0, ddof=1) / np.sqrt(20)
        top.plot(T, mean, color=colour, lw=2, label=label)
        top.fill_between(T, mean - half, mean + half, color=colour, alpha=.18, lw=0)
        low.plot(T, np.clip(np.log10(np.maximum(BF[k], 1e-12)), -4, 6), "o", ms=3, color=colour)
        print(f"{label}: mean {mean.min():.2f} to {mean.max():.2f}; log10 BF {np.log10(np.maximum(BF[k], 1e-12)).min():.1f} "
              f"to {np.log10(BF[k].max()):.1f} (drawn from -4 to 6)")
    top.axhline(centre, color=GREY, lw=1); top.axvline(0, color=INK, lw=1); low.axvline(0, color=INK, lw=1)
    for y in (-1, 1):
        low.axhline(y, color=GREY, lw=1)
    top.set(ylabel=ylabel, ylim=lim, xlim=(-100, 800)); low.set(ylabel="log10 BF", xlabel="time from stimulus onset (ms)", ylim=(-4.3, 6.3))
    for a in axes:
        a.spines[["top", "right"]].set_visible(False)
    if len(series) > 1:
        top.legend(frameon=False)

def figure(panels, title):
    fig, axes = plt.subplots(2, len(panels), figsize=(6.2 * len(panels), 5), sharex=True, squeeze=False,
                             gridspec_kw=dict(height_ratios=[2, 1]), layout="constrained")
    for i, p in enumerate(panels):
        panel(axes[:, i], *p)
    fig.suptitle(title)
    plt.show()

figure([([("cued", "cued", BLUE), ("uncued", "uncued", ORANGE)], 50, "accuracy (%)", (48, 56)),
        ([("cued minus uncued", "attention", BLUE)], 0, "difference (points)", (-3, 4))],
       "All sequences: decoding of each orientation, and the effect of attention")
''')
for cid,q,k,v,t,key in [
 ("fig2a-cued-onset","The orientation in the cued colour can be decoded above chance from 84 ms after stimulus onset.","cued",84,8.4,"cued"),
 ("fig2a-uncued-onset","The orientation in the uncued colour can be decoded above chance from 80 ms after stimulus onset.","uncued",80,8,"uncued"),
 ("fig2b-attention-onset","Attention strengthens the coding of the cued compared with the uncued orientation from 232 ms after stimulus onset,\n> in an analysis of non-target trials only.","attention",232,23.2,"att")]:
    md(f"### {cid}\n\n> {q}"); code(f'report_onset("{k}", {v}, {t})',f"claim:{cid}"); md("@"+key)
md('''
### fig2-initially-equal

> The cued and uncued orientations are at first coded to a similar extent, from about 80 ms until the effect of attention
> emerges.
''')
code('''
print("Decoding onsets:", {k: tx.onset(BF[k]) for k in ("cued", "uncued")}, "ms (both must be before 208)")
for label, m, bf in (("from the raw EEG", M["attention"], BF["attention"]), ("authors' preprocessed EEG", M2["attention"], BF2["attention"])):
    for end in (208, 228):
        p = (T >= 80) & (T <= end)
        d = 100 * m[:, p].mean(1)
        print(f"{label}, 80 to {end} ms, {p.sum()} points: BF > 10 at {[int(t) for t in T[p & (bf > 10)]]}, "
              f"runs of two or more {tx.runs(p & (bf > 10))}; inconclusive {int((p & (bf <= 10) & (bf >= .1)).sum())}, "
              f"BF < 1/10 {int((p & (bf < .1)).sum())}")
        print(f"    mean difference {d.mean():.2f} points (95% interval {d.mean() - 2.093 * d.std(ddof=1) / 20 ** .5:.2f} to "
              f"{d.mean() + 2.093 * d.std(ddof=1) / 20 ** .5:.2f}), positive in {(d > 0).sum()} of 20 participants")
late = (T >= 232) & (T <= 400)
print(f"For comparison, 232 to 400 ms: mean difference {100 * M['attention'][:, late].mean():.2f} points, "
      f"positive in {(M['attention'][:, late].mean(1) > 0).sum()} of 20")
''','claim:fig2-initially-equal')
md("@equal")
md('''
### fig2a-cued-maintained-uncued-decreases

> Coding of the attended orientation is maintained after 200 ms, while coding of the unattended orientation decreases
> after 200 ms.
''')
code('''
after, at = T > 200, T == 200
for label, m, bf in (("from the raw EEG", M, BF), ("authors' preprocessed EEG", M2, BF2)):
    print(label)
    print("  (a) points after 200 ms with BF > 10:", {k: int((bf[k][after] > 10).sum()) for k in ("cued", "uncued")}, "of", after.sum(),
          "; last such point (ms):", {k: int(T[after & (bf[k] > 10)].max()) for k in ("cued", "uncued")})
    change = {k: 100 * (m[k][:, after].mean(1) - m[k][:, at].mean(1)) for k in ("cued", "uncued")}
    print("  (b) mean accuracy after 200 ms minus that at 200 ms (points):", {k: round(float(v.mean()), 2) for k, v in change.items()},
          f"; lower for uncued in {(change['uncued'] < change['cued']).sum()} of 20 participants")
for a, b in ((200, 201), (204, 300), (304, 400), (404, 500), (504, 796)):
    w = (T >= a) & (T <= b)
    print(f"  accuracy {a} to {min(b, int(T[w].max()))} ms:", {k: round(float(50 + 100 * M[k][:, w].mean()), 2) for k in ("cued", "uncued")})
''','claim:fig2a-cued-maintained-uncued-decreases')
md("@main")
md('''
### fig3a-constant-varied-onsets

> Orientation can be decoded from 88 ms after stimulus onset when stimuli come at a constant ISI and from 84 ms when they
> come at a varied ISI.
''')
code('''
figure([([("constant ISI", "constant", BLUE), ("varied ISI", "varied", ORANGE)], 50, "accuracy (%)", (48, 56)),
        ([("constant minus varied", "expectation", BLUE)], 0, "difference (points)", (-3, 4))],
       "Orientation decoding by ISI condition, and the effect of temporal expectation")
report_onset("constant", 88, 8.8)
report_onset("varied", 84, 8.4)
''','claim:fig3a-constant-varied-onsets')
md("@f3a")
md('''
### fig3b-no-expectation-effect

> Temporal expectation has no reliable effect on the coding of orientation; most time points after 300 ms give
> inconclusive evidence or strong evidence for no difference between constant and varied ISI.
''')
code('''
for label, m, bf in (("from the raw EEG", M["expectation"], BF["expectation"]), ("authors' preprocessed EEG", M2["expectation"], BF2["expectation"])):
    print(label)
    for name, w in (("after 300 ms", T > 300), ("up to 300 ms", T <= 300)):
        d = 100 * m[:, w].mean(1)
        print(f"  {name}, {w.sum()} points: BF > 10 {int((bf[w] > 10).sum())}, inconclusive {int(((bf[w] <= 10) & (bf[w] >= .1)).sum())}, "
              f"BF < 1/10 {int((bf[w] < .1).sum())}; runs with BF > 10 {tx.runs(w & (bf > 10))}")
        print(f"    mean difference {d.mean():.2f} points, 95% interval {d.mean() - 2.093 * d.std(ddof=1) / 20 ** .5:.2f} to "
              f"{d.mean() + 2.093 * d.std(ddof=1) / 20 ** .5:.2f}, positive in {(d > 0).sum()} of 20 participants")
''','claim:fig3b-no-expectation-effect')
md("@f3b")
md('''
### fig3b-few-points-constant-stronger

> At a few time points after 300 ms, orientation coding is stronger for constant than for varied ISI.
''')
code('''
late = T > 300
for label, m, bf in (("from the raw EEG", M["expectation"], BF["expectation"]), ("authors' preprocessed EEG", M2["expectation"], BF2["expectation"])):
    hit = late & (bf > 10)
    print(f"{label}: {hit.sum()} of {late.sum()} points with BF > 10 (accepted 2 to {(late.sum() - 1) // 2}) at", T[hit].tolist(), "ms")
    print("   difference at these points (points):", (100 * m.mean(0)[hit]).round(2).tolist())
print("Points with BF > 3 and BF > 30:", int((late & (BF["expectation"] > 3)).sum()), int((late & (BF["expectation"] > 30)).sum()))
''','claim:fig3b-few-points-constant-stronger')
md("@f3few")
md('''
### fig4a-attention-onset-constant

> With a constant, predictable ISI, the effect of attention on orientation coding starts at 248 ms after stimulus onset.
''')
code('''
figure([([("constant ISI", "attention, constant", BLUE), ("varied ISI", "attention, varied", ORANGE)], 0, "cued minus uncued (points)", (-3, 4)),
        ([("constant minus varied", "interaction", BLUE)], 0, "difference of the effects (points)", (-4, 4))],
       "Effect of attention by ISI condition, and the interaction")
report_onset("attention, constant", 248, 24.8)
''','claim:fig4a-attention-onset-constant')
md("@f4a")
md('''
### fig4b-attention-onset-varied

> With a varied, unpredictable ISI, the effect of attention on orientation coding starts at 232 ms after stimulus onset.
''')
code('report_onset("attention, varied", 232, 23.2)','claim:fig4b-attention-onset-varied')
md("@f4b")
md('''
### fig4c-no-interaction

> The effect of attention does not depend on temporal expectation; no two consecutive time points show strong evidence for
> a difference between the ISI conditions, and most show strong evidence for none.
''')
code('''
for label, m, bf in (("from the raw EEG", M["interaction"], BF["interaction"]), ("authors' preprocessed EEG", M2["interaction"], BF2["interaction"])):
    print(label)
    for name, w in (("all time points", T >= -100), ("from 0 ms", T >= 0)):
        print(f"  {name}: BF > 10 at {T[w & (bf > 10)].tolist()} ms, runs of two or more {tx.runs(w & (bf > 10))}; "
              f"BF < 1/10 at {int((bf[w] < .1).sum())} of {w.sum()} points ({100 * (bf[w] < .1).mean():.0f}%)")
    w = (T >= 232) & (T <= 400)
    d = 100 * m[:, w].mean(1)
    print(f"  constant minus varied effect of attention, 232 to 400 ms: {d.mean():.2f} points, 95% interval "
          f"{d.mean() - 2.093 * d.std(ddof=1) / 20 ** .5:.2f} to {d.mean() + 2.093 * d.std(ddof=1) / 20 ** .5:.2f}, "
          f"negative in {(d < 0).sum()} of 20 participants; group mean over time {100 * m.mean(0).min():.2f} to {100 * m.mean(0).max():.2f}")
''','claim:fig4c-no-interaction')
md("@f4c")
md('''
### fig4c-few-points-varied-larger

> At a few time points, the effect of attention is larger with a varied than with a constant ISI.
''')
code('''
for label, m, bf in (("from the raw EEG", M["interaction"], BF["interaction"]), ("authors' preprocessed EEG", M2["interaction"], BF2["interaction"])):
    for name, th in (("(a) BF > 10", 10), ("(b) BF > 3", 3)):
        hit = (bf > th) & (m.mean(0) < 0)
        other = (bf > th) & (m.mean(0) > 0)
        print(f"{label}, {name}: larger at varied ISI at {hit.sum()} points (accepted 2 to {(len(T) - 1) // 2}):",
              {int(t): (round(float(b), 1), round(100 * float(v), 2)) for t, b, v in zip(T[hit], bf[hit], m.mean(0)[hit])},
              "; larger at constant ISI at", int(other.sum()))
print("(time in ms: Bayes factor, constant minus varied in points)")
''','claim:fig4c-few-points-varied-larger')
md("@f4few")
md("@summary")
import text
for c in C:
    if c.cell_type=="markdown" and c.source.startswith("@"): c.source=text.T[c.source[1:]].strip()
for i,c in enumerate(C): c["id"]=hashlib.sha1(f"{i}{c.source}".encode()).hexdigest()[:8]
nb=new_notebook(cells=C,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}})
nbformat.validate(nb);nbformat.write(nb,sys.argv[1])
PYEOF
cd $TMPDIR/w; cat > text.py <<'E'
from collections import defaultdict
T=defaultdict(lambda:"TODO")
E
R=~/work/encore-registry/encore-registry; export UV_CACHE_DIR=$TMPDIR/uvc; uv pip install -q -p v nbformat
v/bin/python build.py $R/entries/moerel-2022/reproduce_moerel_2022.ipynb && cd $R && time python tools/entry.py run entries/moerel-2022 2>&1 | tail -20; ls -la executed/moerel-2022; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/build.py", line 549, in <module>
    nbformat.validate(nb);nbformat.write(nb,sys.argv[1])
    ^^^^^^^^^^^^^^^^^
AttributeError: 'int' object has no attribute 'validate'
ls: cannot access 'executed/moerel-2022': No such file or directory
Tue Dec 29 14:43:13 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/^import nbformat,sys,hashlib$/import sys,hashlib/; s/^from nbformat.v4 import \*$/from nbformat.v4 import new_markdown_cell,new_code_cell,new_notebook\nimport nbformat/' build.py
R=~/work/encore-registry/encore-registry; v/bin/python build.py $R/entries/moerel-2022/reproduce_moerel_2022.ipynb && cd $R && time python tools/entry.py run entries/moerel-2022 2>&1 | tail -20; ls -la executed/moerel-2022; date -u
cat > $TMPDIR/w/show.py <<'E'
import json,sys,base64
n=json.load(open(sys.argv[1]));i=0
for c in n["cells"]:
    if c["cell_type"]!="code":continue
    print("#####",c["metadata"].get("tags"))
    for o in c["outputs"]:
        if "text" in o: 
            s="".join(o["text"]); print(s if "Files read" not in s else s[:600])
        elif o["output_type"]=="error": print("\n".join(o["traceback"])[-1500:])
        elif "image/png" in o.get("data",{}): i+=1;open(sys.argv[2]+f"/fig{i}.png","wb").write(base64.b64decode(o["data"]["image/png"]))
E
python $TMPDIR/w/show.py executed/moerel-2022/reproduce_moerel_2022.ipynb $TMPDIR/w
```

```
Installed kernelspec registry-moerel-2022 in executed/moerel-2022/.venv/share/jupyter/kernels/registry-moerel-2022
pass  reproduce_moerel_2022.ipynb  (446 s)

real	7m30.321s
user	21m1.887s
sys	2m54.958s
total 692
drwxr-xr-x 3 runner runner   4096 Dec 29 14:50 .
drwxr-xr-x 3 runner runner   4096 Dec 29 14:43 ..
-rw-r--r-- 1 runner runner    316 Dec 29 14:50 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 29 14:43 .venv
-rw-r--r-- 1 runner runner 687865 Dec 29 14:50 reproduce_moerel_2022.ipynb
-rw-r--r-- 1 runner runner    170 Dec 29 14:50 result.json
Tue Dec 29 14:50:48 UTC 2026
##### None
174080 events of 20 participants from ds004043 1.1.0

##### ['sanity']
Sequences per participant: [64] (paper 64)
Constant ISI sequences per participant: [32] (half of 64)
[... 319 more lines not kept]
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
 "file_path": "/tmp/claude-1001/w/fig3.png"
}
```

Result: no output.

Result: no output.

**Agent**

Figures look right. I'm adding a check that shifts the events by one row, which confirms marker alignment even for participant 14. Then the conclusions, README and record.

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=~/work/encore-registry/encore-registry
python - <<'E'
import os
R=os.path.expanduser("~/work/encore-registry/encore-registry/")
p=R+"entries/moerel-2022/tempex.py";s=open(p).read()
s=s.replace("clock_ms=_clock_residual(at, ev.time_stimon.values), acc=decode(x, use))","clock_ms=_clock_residual(at, ev.time_stimon.values),\n               clock_ms_off_by_one=_clock_residual(at[1:], ev.time_stimon.values[:-1]), acc=decode(x, use))")
s=s.replace('''    out["worst_channel"] = (header(sub)["names"] + ["Cz"])[int((ptp > 1000).sum(0).argmax())]
''','''    out["worst_channel"] = (header(sub)["names"] + ["Cz"])[int(ptp.max(0).argmax())]
''')
open(p,"w").write(s)
b=open("build.py").read()
b=b.replace('key = ["att_ori", "unatt_ori", "gabor_phase_att"]\n','')
b=b.replace("cued orientations {sorted(g.att_ori.unique())}, uncued {sorted(g.unatt_ori.unique())}","cued orientations {np.sort(g.att_ori.unique())}, uncued {np.sort(g.unatt_ori.unique())}")
b=b.replace('''print("O2, for comparison:"''','''print("AF8:", [round(float(np.std(q))) for q in np.array_split(tx.load_derivative(20)[tx.header(20)["names"].index("AF8")], 10)])
print("O2, for comparison:"''')
b=b.replace('''Every participant has one stimulus marker per row of the event table, at the listed onset. The marker times and the
stimulus computer's own times agree after a straight-line fit to within the milliseconds in `clock_ms`, so the events
and the EEG share one clock.''','''Every participant has one stimulus marker per row of the event table, at the listed onset. The marker times and the
stimulus computer's own times agree after a straight-line fit to within 1 ms (`clock_ms`). With the rows shifted by one
event the largest deviation is far larger (`clock_ms_off_by_one`), as the varied intervals and the breaks no longer line
up. Each row of the event table therefore belongs to its marker in the EEG.''')
b=b.replace('''The orientation labels can be decoded after stimulus onset and not before it, in every participant, so the labels belong
to the recordings they come with and are in time with them. The epochs and Bayes factors match their references.''','''The orientation labels can be decoded after stimulus onset and not before it in the group, and 19 of 20 participants have
the higher accuracy after onset. Participant 14 does not (49.99% after, 50.06% before) and participant 6 barely does
(49.79% against 49.30%). For these two, decoding does not confirm that the labels belong to the recording; the marker
times above are the evidence. No participant is left out, as the paper leaves out none. The epochs and Bayes factors
match their references.''')
b=b.replace("The paper\n  applies no artefact","So the paper's\n  absence of artefact") if False else b
open("build.py","w").write(b)
E
cat > text.py <<'E'
F="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
T={
"hit":'''**Result: reproduced.** The mean hit rate is 60.33% at constant and 57.01% at varied ISI, both within tolerance of 60.96%
and 58.06%. With the stimulus onset as the time of the press they are 59.91% and 56.90%. Both are slightly below the
paper's values, and the ranges differ by about one press (lowest 34.69% against 36.73%).''',
"foil":'''**Result: not reproduced.** The mean false alarm rate on foils is 9.22% at constant and 8.33% at varied ISI, both below the
accepted ranges (10.01 to 12.23% and 8.90 to 10.88%). Readings (a) and (b) are the same. Counting second presses on a foil
gives 9.32% and 8.33%. A window of 4 s puts both means within tolerance (11.22% and 9.75%), but its highest participants
(34.78% and 30.61%) are above the paper's (28.26% and 25.00%), so it is not the paper's rule either. The difference from
the paper is 1.9 and 1.6 points, less than one foil per participant and condition. The paper's code does not cover
behaviour, so the source of the difference could not be found.''',
"non":'''**Result: reproduced.** Under reading (a), 104 analysed stimuli per sequence, the rate is 0.338% in both conditions, and the
SDs (0.41 and 0.45) and ranges (0.00 to 1.68% and 0.03 to 1.95%) are the paper's. Under reading (b), padding included, it is
0.265% and 0.264%, outside tolerance. The match under (a) shows that the experiment's own scoring separates these presses as
the paper did.''',
"disc":'''**Result: reproduced.** Hits exceed foil false alarms in both conditions (60.33 against 9.22% and 57.01 against 8.33%), and in
each of the 20 participants, by at least 28.5 points under either measure of the press time.''',
"cued":'''**Result: reproduced.** The onset is 84 ms, the paper's value, under S1 and S2 and from the authors' preprocessed files.
Leaving out one participant gives 80 or 84 ms.''',
"uncued":'''**Result: reproduced.** The onset is 80 ms, the paper's value, under S1 and S2, from the authors' preprocessed files, and with
any one participant left out. One isolated point before stimulus onset has BF > 10.''',
"att":'''**Result: reproduced.** The onset is 232 ms, the paper's value, under S1 and S2 and from the authors' preprocessed files. It
depends on the threshold (224 ms with BF > 3, 256 ms with BF > 30), and leaving out one participant moves it between 224 and
244 ms. The largest difference is 1.93 points, at 280 ms.''',
"equal":'''**Result: reproduced.** Both orientations are decoded before 208 ms (84 and 80 ms), and from 80 to 208 ms no two consecutive
points have BF > 10 for cued above uncued. One point has, at 132 ms; 10 are inconclusive and 22 have BF < 1/10. The mean
difference is 0.18 points (95% interval -0.12 to 0.47), against 1.19 points from 232 to 400 ms. Up to 228 ms there are three
such points (132, 220 and 228 ms), none consecutive.''',
"main":'''**Result: reproduced.** Both readings hold. (a) After 200 ms, 99 points have BF > 10 for the cued and 53 for the uncued
orientation. (b) The mean accuracy after 200 ms is lower than at 200 ms by 1.43 points for the uncued and by 1.13 for the
cued orientation. Reading (b) holds narrowly: the uncued change is the lower one in 11 of 20 participants. "Maintained" is
relative. Cued accuracy rises to 52.90% from 204 to 300 ms, then falls to 51.75% (304 to 400 ms) and 50.43% (from 504 ms),
while uncued accuracy falls from the start (51.67%, 50.76% and 50.17%).''',
"f3a":'''**Result: reproduced.** The onsets are 88 ms at constant and 84 ms at varied ISI, the paper's values, under S1 and S2 and from
the authors' preprocessed files.''',
"f3b":'''**Result: reproduced.** After 300 ms, 14 of 124 points have BF > 10 for constant above varied ISI; 70 are inconclusive and 40
have BF < 1/10. Three runs of two or three points have BF > 10 (304 to 308, 392 to 400 and 544 to 548 ms), so by the paper's onset
rule there would be an onset. The mean difference after 300 ms is 0.34 points, with a 95% interval of 0.16 to 0.52 that
leaves out zero, so a small advantage of constant ISI averaged over this period is not excluded. Up to 300 ms it is -0.01 points.''',
"f3few":'''**Result: reproduced.** 14 of 124 points after 300 ms have BF > 10 (15 from the authors' preprocessed files), between 304 and
656 ms, with differences of 0.50 to 0.82 points.''',
"f4a":'''**Result: reproduced.** The onset is 248 ms, the paper's value, under S1 and S2 and from the authors' preprocessed files. The
evidence is thin: 13 points have BF > 10, and leaving out one participant moves the onset to 260 ms in 10 of 20 cases.''',
"f4b":'''**Result: reproduced.** The onset is 240 ms from the raw EEG, within tolerance of 232 ms, and 232 ms from the authors'
preprocessed files. The two differ because the BF at 232 ms is close to 10 (7.35 from the raw EEG). Leaving out one
participant gives 216 to 240 ms.''',
"f4c":'''**Result: reproduced.** Two points have BF > 10, at 176 and 336 ms, and they are not consecutive. 179 of 225 points (80%) have
BF < 1/10, and the same share from 0 ms on. From 232 to 400 ms the effect of attention is 0.44 points smaller at constant
than at varied ISI (95% interval of the difference -0.97 to 0.09).''',
"f4few":'''**Result: reproduced.** Under reading (a), BF > 10, the effect is larger at varied ISI at two points, 176 and 336 ms, the least
that counts as "a few". Under reading (b), BF > 3, it is at five points, two of them before stimulus onset. No point favours
constant ISI under either reading.''',
"summary":f'''
## Summary

{F}

| Claim | Paper | Here | Outcome |
|---|---|---|---|
| behaviour-hit-rate | 60.96%, 58.06% | 60.33%, 57.01% | reproduced |
| behaviour-foil-false-alarms | 11.12%, 9.89% | 9.22%, 8.33% | not reproduced |
| behaviour-nontarget-false-alarms | 0.34%, 0.34% | 0.338%, 0.338% | reproduced |
| behaviour-discriminate-colours | hits above foils | 20 of 20 participants | reproduced |
| fig2a-cued-onset | 84 ms | 84 ms | reproduced |
| fig2a-uncued-onset | 80 ms | 80 ms | reproduced |
| fig2b-attention-onset | 232 ms | 232 ms | reproduced |
| fig2-initially-equal | no difference | no two consecutive points | reproduced |
| fig2a-cued-maintained-uncued-decreases | in words | both readings hold | reproduced |
| fig3a-constant-varied-onsets | 88, 84 ms | 88, 84 ms | reproduced |
| fig3b-no-expectation-effect | most points BF of 10 or less | 110 of 124 | reproduced |
| fig3b-few-points-constant-stronger | a few | 14 of 124 | reproduced |
| fig4a-attention-onset-constant | 248 ms | 248 ms | reproduced |
| fig4b-attention-onset-varied | 232 ms | 240 ms | reproduced |
| fig4c-no-interaction | no two consecutive, most below 1/10 | none, 179 of 225 | reproduced |
| fig4c-few-points-varied-larger | a few | 2 (BF > 10), 5 (BF > 3) | reproduced |

**How the analysis differs from the paper's.** The filters, the classifier and the Bayes factors are written in Python from
the definitions of the MATLAB and R functions the paper used. The preprocessed data correlate with the authors' files at
0.99998 or more in every channel, and the epochs cut from those files equal the stored ones. The downsampling filter comes from the paper's code, as the Methods do not
state it. The rule used to score the presses is the experiment's, as the paper gives no code for the behaviour.

**What was found about the dataset.**

- The `onset` column of the event tables is in samples at 250 Hz and `duration` in milliseconds, where BIDS has seconds.
- `rt` follows the stimulus onsets, so it does not give the time of a key press to better than about one stimulus.
- The event columns have no description, and there is no participants file and no list of bad channels.
- Channel PO8 of participant 20 is very noisy for three tenths of the recording.
- The foil false alarm rates printed in the paper are higher than those the event tables give.

**Checks that passed.** The design (64 sequences, 104 analysed stimuli each, balanced orientations, 13 varied intervals), one
marker per event, a shared clock, no recording deposited twice, and the same recordings in both snapshots.
'''}
E
v/bin/python build.py $R/entries/moerel-2022/reproduce_moerel_2022.ipynb; sed -i 's/runtime_minutes: 10/runtime_minutes: 8/' $R/entries/moerel-2022/entry.yaml
cd $R; cat > entries/moerel-2022/README.md <<'E'
# Moerel et al. (2022) from OpenNeuro ds004043

Tests the findings of [Moerel et al. (2022)](https://doi.org/10.1038/s41598-022-10687-x) on
[OpenNeuro ds004043](https://openneuro.org/datasets/ds004043/versions/1.1.0), snapshot 1.1.0: EEG of 20 participants who
watched rapid sequences of overlaid blue and orange gratings and attended to one colour.

| Claim | Outcome |
|---|---|
| Hit rate 60.96% (constant ISI) and 58.06% (varied ISI) | Reproduced |
| False alarms on foils 11.12% and 9.89% | Not reproduced (9.22% and 8.33%) |
| False alarms on non-targets 0.34% in both | Reproduced |
| More responses to targets than to foils | Reproduced |
| Cued orientation decoded from 84 ms | Reproduced |
| Uncued orientation decoded from 80 ms | Reproduced |
| Effect of attention from 232 ms | Reproduced |
| Cued and uncued coded to a similar extent at first | Reproduced |
| Cued coding maintained, uncued coding decreases after 200 ms | Reproduced |
| Decoding from 88 ms (constant ISI) and 84 ms (varied ISI) | Reproduced |
| No reliable effect of temporal expectation | Reproduced |
| A few points after 300 ms favour constant ISI | Reproduced |
| Effect of attention from 248 ms at constant ISI | Reproduced |
| Effect of attention from 232 ms at varied ISI | Reproduced (240 ms) |
| No interaction of attention and temporal expectation | Reproduced |
| A few points with a larger effect of attention at varied ISI | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from
the paper's method.

**Checks made on the data.** The design against the event tables (sequences, trial counts, balance, intervals); one marker
per event and a shared clock between the EEG and the stimulus computer; units and amplitudes; the preprocessing against the
authors' preprocessed files; no recording deposited twice; the two snapshots against each other; and decoding before and
after stimulus onset, which 19 of 20 participants pass (participant 14 shows no orientation decoding).

The attempt record, with the reasons, the differences from the paper's method and the problems found in the data, is
[`attempts/moerel-2022-01.yaml`](../../attempts/moerel-2022-01.yaml).

- `reproduce_moerel_2022.ipynb`: the analysis, from the raw EEG. It takes about eight minutes and streams about 21 GB.
- `tempex.py`: reading the snapshot, preprocessing, decoding, Bayes factors and scoring of the button presses. Other
  notebooks on this dataset can import it.
E
cat > attempts/moerel-2022-01.yaml <<'E'
schema_version: 3
id: moerel-2022-01
datasets:
- archive: openneuro
  id: ds004043
  version: 1.1.0
  doi: 10.18112/openneuro.ds004043.v1.1.0
  relation: primary
paper: doi:10.1038/s41598-022-10687-x
date: 2026-12-29
entry: moerel-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
    platform: GitHub Actions
    url: https://github.com/encorescience/encore-registry/actions/runs/52539424724
inputs:
- what: The paper's code, read for method details only (step1_preprocessing.m sha256 8c8cfbdf, step2_run_decoding.m
    8a02849c, step3_summarise_results.m 318feaac, step4_stats.m a470152f). No data or results were taken from it.
  source: https://doi.org/10.17605/OSF.IO/5B8K6
outcomes:
- claim: behaviour-hit-rate
  outcome: reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:behaviour-hit-rate
  measured: [60.33, 57.01]
  notes: Mean over 20 participants, SD 11.74 and 11.57, range 34.69 to 85.42% and 34.69 to 76.92% (paper SD 11.60 and
    11.49, range 36.73 to 85.42% and 36.73 to 78.85%). With the onset of the stimulus on which the press was logged as
    the time of the press, 59.91% and 56.90%. Readings (a) and (b) are the same, as two targets or foils are never less
    than 5.28 s apart.
  deviations: &press
  - The paper's code does not cover behaviour. The 2000 ms window is applied with the experiment's own scoring (the
    columns `correct` and `rt`, whose largest value is 1.992 s), and with stimulus onsets as a variant, because the
    dataset does not give the time of a key press.
- claim: behaviour-foil-false-alarms
  outcome: not_reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:behaviour-foil-false-alarms
  measured: [9.22, 8.33]
  notes: Both means are below the accepted ranges (10.01 to 12.23% and 8.90 to 10.88%). SD 6.29 and 6.52, range 0.00 to
    26.09% and 0.00 to 25.00% (paper SD 6.46 and 6.43, range 0.00 to 28.26% and 0.00 to 25.00%). Readings (a) and (b) are
    the same. With stimulus onsets as press times, 9.00% and 8.33%; counting every press, 9.32% and 8.33%. A 4 s window
    gives means within tolerance (11.22% and 9.75%) but a highest participant of 34.78% and 30.61%, so it does not
    match the paper either. The difference is less than one foil per participant and condition. The false alarms on
    non-targets, from the same scoring, match the paper. How the paper counted presses on foils is a question for its
    authors (see findings).
  deviations: *press
- claim: behaviour-nontarget-false-alarms
  outcome: reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:behaviour-nontarget-false-alarms
  measured: [0.338, 0.338]
  notes: Reading (a), 104 analysed stimuli per sequence, matches, with SD 0.41 and 0.45 and ranges 0.00 to 1.68% and 0.03
    to 1.95%, all as printed in the paper. Reading (b), padding included, gives 0.265% and 0.264%, outside tolerance.
  deviations:
  - The paper does not say which trials form the denominator. Both readings of the criterion were run, and reading (a)
    matches.
  - The 2000 ms window is applied with the experiment's own scoring. With stimulus onsets as press times, reading (a)
    gives 0.347% and 0.341%, also within tolerance.
- claim: behaviour-discriminate-colours
  outcome: reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:behaviour-discriminate-colours
  notes: Hits 60.33% against foils 9.22% at constant ISI and 57.01% against 8.33% at varied ISI. Hits exceed foils in 20 of
    20 participants in both conditions, by at least 28.5 points under either measure of the press time.
  deviations: *press
- claim: fig2a-cued-onset
  outcome: reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:fig2a-cued-onset
  measured: 84
  notes: 84 ms under S1 and S2, from the raw EEG and from the authors' preprocessed files. With one participant left out,
    80 or 84 ms. Largest group mean 53.49% at 260 ms.
  deviations: &eeg
  - The preprocessing, classifier and Bayes factors are written in Python from the definitions of the EEGLAB, CoSMoMVPA
    and BayesFactor functions the paper used. The preprocessed data correlate with the authors' files at 0.99998 or more
    in every channel and participant.
  - The Methods do not state the anti-aliasing filter of the downsampling. It is the default of EEGLAB's pop_resample, which
    the paper's code calls (step1_preprocessing.m, "Downsample").
  - Epochs start from the 250 Hz sample at or before the marker, as EEGLAB's pop_epoch does (step1_preprocessing.m). The
    Methods do not say. The epochs cut this way equal the authors' stored ones (checked in participant 1).
- claim: fig2a-uncued-onset
  outcome: reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:fig2a-uncued-onset
  measured: 80
  notes: 80 ms under S1 and S2, from the raw EEG and from the authors' preprocessed files, and with any one participant left
    out. One isolated point before 0 ms has BF > 10.
  deviations: *eeg
- claim: fig2b-attention-onset
  outcome: reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:fig2b-attention-onset
  measured: 232
  notes: 232 ms under S1 and S2, from the raw EEG and from the authors' preprocessed files. 224 ms with BF > 3 and 256 ms with
    BF > 30. With one participant left out, 224 to 244 ms. The largest difference is 1.93 points at 280 ms.
  deviations: *eeg
- claim: fig2-initially-equal
  outcome: reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:fig2-initially-equal
  notes: From 80 to 208 ms one of 33 points has BF > 10 (132 ms), 10 are inconclusive and 22 have BF < 1/10. The mean
    difference is 0.18 points (95% interval -0.12 to 0.47), against 1.19 points from 232 to 400 ms. Up to 228 ms the points
    with BF > 10 are 132, 220 and 228 ms, none consecutive.
  deviations: *eeg
- claim: fig2a-cued-maintained-uncued-decreases
  outcome: reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:fig2a-cued-maintained-uncued-decreases
  notes: Both readings hold. (a) 99 cued against 53 uncued points after 200 ms with BF > 10, of 149. (b) Mean accuracy after
    200 ms less that at 200 ms is -1.43 points for uncued and -1.13 for cued. Reading (b) holds narrowly, as the uncued
    change is the lower one in 11 of 20 participants. The claim's "maintained" holds only relative to the uncued
    orientation. Cued accuracy is 52.25% at 200 ms, 52.90% from 204 to 300 ms, 51.75% from 304 to 400 ms and 50.43% from
    504 ms.
  deviations: *eeg
- claim: fig3a-constant-varied-onsets
  outcome: reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:fig3a-constant-varied-onsets
  measured: [88, 84]
  notes: 88 and 84 ms under S1 and S2, from the raw EEG and from the authors' preprocessed files.
  deviations: *eeg
- claim: fig3b-no-expectation-effect
  outcome: reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:fig3b-no-expectation-effect
  notes: After 300 ms, 14 of 124 points have BF > 10, 70 are inconclusive and 40 have BF < 1/10. Runs with BF > 10 are 304 to
    308, 392 to 400 and 544 to 548 ms, so the paper's onset rule would give an onset at 308 ms. The mean difference after
    300 ms is 0.34 points (95% interval 0.16 to 0.52, 14 of 20 participants above zero), so a small advantage of constant
    ISI over the whole period is not excluded. Up to 300 ms, one of 101 points has BF > 10 and the mean difference is -0.01 points.
  deviations: *eeg
- claim: fig3b-few-points-constant-stronger
  outcome: reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:fig3b-few-points-constant-stronger
  notes: 14 of 124 points after 300 ms have BF > 10, at 304, 308, 392, 396, 400, 476, 488, 500, 512, 544, 548, 556, 636 and 656
    ms, with differences of 0.50 to 0.82 points. 15 points from the authors' preprocessed files.
  deviations: *eeg
- claim: fig4a-attention-onset-constant
  outcome: reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:fig4a-attention-onset-constant
  measured: 248
  notes: 248 ms under S1 and S2, from the raw EEG and from the authors' preprocessed files. 13 of 225 points have BF > 10. With
    one participant left out the onset is 260 ms in 10 of 20 cases and 236 to 252 ms in the others, all within tolerance.
  deviations: *eeg
- claim: fig4b-attention-onset-varied
  outcome: reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:fig4b-attention-onset-varied
  measured: 240
  notes: 240 ms from the raw EEG and 232 ms from the authors' preprocessed files, under S1 and S2. The BF at 232 ms is 7.35
    from the raw EEG, just under the threshold. With one participant left out, 216 to 240 ms.
  deviations: *eeg
- claim: fig4c-no-interaction
  outcome: reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:fig4c-no-interaction
  notes: BF > 10 at two points, 176 and 336 ms, not consecutive. BF < 1/10 at 179 of 225 points (80%), and at 159 of 200 from 0 ms.
    From 232 to 400 ms the effect of attention at constant less that at varied ISI is -0.44 points (95% interval -0.97 to
    0.09).
  deviations: *eeg
- claim: fig4c-few-points-varied-larger
  outcome: reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:fig4c-few-points-varied-larger
  notes: Reading (a), BF > 10, gives two points (176 and 336 ms), the least the criterion accepts. Reading (b), BF > 3, gives
    five (-84, -52, 176, 188 and 336 ms), two of them before stimulus onset. No point favours constant ISI.
  deviations: *eeg
findings:
- kind: metadata_error
  severity: major
  statement: The `onset` column of every events.tsv is in samples of the 250 Hz preprocessed data, counted from 1, and
    `duration` is in milliseconds (100). BIDS defines both in seconds, and no sidecar states the units. Read as
    milliseconds, as the duration suggests, the onsets are too small by a factor of 4. The onset in seconds from the start
    of the raw recording is (onset - 1) / 250.
  versions: ['1.0.0', '1.1.0']
  notebook: reproduce_moerel_2022.ipynb
  output: finding-onset-units
- kind: metadata_insufficient
  severity: major
  statement: The `rt` column is not the time of the key press and nothing says so. Its values follow the stimulus onsets, a
    median 108 ms less than the time from the target or foil to the stimulus on which the press was logged. At constant ISI
    73% of the scored values are within 10 ms of 192, 492 or 792 ms. 9 values are negative, and the 450 presses that were
    not scored as a response to a target or foil have 0. Reaction times cannot be taken from it to better than about one stimulus (300 ms).
  versions: ['1.0.0', '1.1.0']
  notebook: reproduce_moerel_2022.ipynb
  output: finding-rt
- kind: metadata_insufficient
  severity: minor
  statement: There is no events.json, participants.tsv, channels.tsv or electrodes.tsv. The codes of `is_target` (0 to 3),
    `timing_predictability`, `target_col` and `correct` are not described; the first two and `correct` can be worked out
    from the design and the paper's code, and which value of `target_col` is blue cannot be read from the files. The
    participants' age, sex and handedness, which the paper summarises, are not given.
  versions: ['1.0.0', '1.1.0']
  notebook: reproduce_moerel_2022.ipynb
  output: finding-undocumented
- kind: metadata_insufficient
  severity: minor
  statement: Channel PO8 of participant 20 has a standard deviation of 1473 to 2646 uV in three consecutive tenths of the
    recording, against 25 to 60 uV in the rest. The dataset has no channel status or note on it.
  versions: ['1.0.0', '1.1.0']
  notebook: reproduce_moerel_2022.ipynb
  output: finding-noisy-channel
- kind: other
  about: data
  severity: minor
  statement: The false alarm rates on foils from the event tables, 9.22% (constant ISI) and 8.33% (varied ISI), are lower
    than the 11.12% and 9.89% the paper prints, by less than one foil per participant and condition. The hit rates are
    lower by 0.6 and 1.1 points, and the false alarms on non-targets match. No window from 1.5 to 5 s gives the paper's
    means and its ranges together.
  versions: ['1.0.0', '1.1.0']
  notebook: reproduce_moerel_2022.ipynb
  output: claim:behaviour-foil-false-alarms
- kind: methods_unavailable
  statement: Question for the authors. How were button presses assigned to targets and foils for the rates in the first
    paragraph of the Results? The text gives a window of 2000 ms after onset, and the code on OSF does not cover behaviour.
    With the experiment's own scoring in the event tables (`correct`), the false alarms on non-targets equal the
    paper's, but those on foils come out at 9.22% and 8.33%, against 11.12% and 9.89%.
- kind: paper_inconsistency
  statement: The Methods (Stimuli and design) give blue as RGB 239, 159, 115 and orange as RGB 72, 179, 217. The first is an
    orange and the second a blue, so the two appear to be swapped. No claim depends on it.
E
grep -nP "—|\brather\b" entries/moerel-2022/* attempts/moerel-2022-01.yaml | head
(time python tools/entry.py all entries/moerel-2022) 2>&1 | tail -15; python $TMPDIR/w/show.py executed/moerel-2022/reproduce_moerel_2022.ipynb $TMPDIR/w > $TMPDIR/w/out2; grep -A32 "recordings read" $TMPDIR/w/out2; grep -A6 "noisy-channel\|recordings:" $TMPDIR/w/out2; grep "onset {\|mean .*SD" $TMPDIR/w/out2; date -u
```

```
grep: entries/moerel-2022/__pycache__: Is a directory
Installed kernelspec registry-moerel-2022 in executed/moerel-2022/.venv/share/jupyter/kernels/registry-moerel-2022
0 error(s)
pass  reproduce_moerel_2022.ipynb  (446 s)

real	7m45.656s
user	21m17.552s
sys	2m54.190s
20 recordings read, preprocessed and decoded in 5.1 min
 sub   minutes  markers  events  onset_mismatch  clock_ms  clock_ms_off_by_one    min_r  median_ptp_uv  trials_over_1mv worst_channel
   1 52.891333     8704    8704             0.0  0.594154         24943.510699 0.999999      36.529160                0           Fp1
   2 50.638000     8704    8704             0.0  0.531418         24027.357546 0.999999      29.279005                0           Fp2
   3 52.907667     8704    8704             0.0  0.568110         83968.738331 0.999994      31.770737                6            C1
   4 49.230333     8704    8704             0.0  0.991683          9648.961661 0.999997      36.525360                0           Fp1
   5 58.791333     8704    8704             0.0  0.547813         38560.336415 0.999998      39.054680                2           FC6
   6 53.929000     8704    8704             0.0  0.576859         46480.847370 0.999986      28.188086                0            F4
   7 52.525000     8704    8704             0.0  0.560207         23642.346450 0.999996      31.511877                0           Fp1
   8 54.443667     8704    8704             0.0  0.656758         31840.274742 0.999996      20.521168                2           TP9
   9 51.595667     8704    8704             0.0  0.544430         27453.802880 0.999997      26.767456                0           Fp1
  10 49.900667     8704    8704             0.0  0.568221         25362.097485 0.999995      28.572493                0           FC6
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=~/work/encore-registry/encore-registry; cat > fix.py <<'E'
import re,sys
def sub(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert a in s,(p,a); s=s.replace(a,b)
    open(p,"w").write(s)
R=sys.argv[1]
sub("text.py",[('''A window of 4 s puts both means within tolerance (11.22% and 9.75%), but its highest participants
(34.78% and 30.61%) are above the paper's (28.26% and 25.00%), so it is not the paper's rule either.''','''Windows of 3.5 and 4 s put both means within tolerance (10.47% and 9.35%, 11.22% and 9.75%), but
their highest participants (30.43% and 26.53%, 34.78% and 30.61%) are above the paper's (28.26% and 25.00%), and the paper
states 2000 ms.'''),
("- Channel PO8 of participant 20 is very noisy for three tenths of the recording.","- Channels PO8 and AF8 of participant 20 are very noisy for three tenths and one tenth of the recording.")])
sub("build.py",[("- Channel PO8 of participant 20 has an SD in the thousands of microvolts in three tenths of the recording. The paper","- Channels PO8 and AF8 of participant 20 have an SD in the thousands of microvolts in three tenths and in one tenth of\n  the recording. The paper")])
p=R+"/attempts/moerel-2022-01.yaml"
sub(p,[('''A 4 s window
    gives means within tolerance (11.22% and 9.75%) but a highest participant of 34.78% and 30.61%, so it does not
    match the paper either.''','''Windows of
    3.5 and 4 s give means within tolerance (10.47% and 9.35%, 11.22% and 9.75%) but highest participants above the
    paper's (30.43% and 26.53%, 34.78% and 30.61%), and the paper states 2000 ms.'''),
('''against 25 to 60 uV in the rest. The dataset has no channel status or note on it.''','''against 25 to 60 uV in the rest, and channel AF8 one of 3486 uV in one tenth, against 57 to 91 uV in the
    rest. The dataset has no channel status or note on them.''')])
s=open(p).read()
for a in("press","eeg"):
    body=re.search(r"  deviations: &%s\n((?:  - .*\n(?:    .*\n)*)+)"%a,s).group(1)
    s=s.replace("deviations: &"+a+"\n","deviations:\n").replace("  deviations: *"+a+"\n","  deviations:\n"+body)
open(p,"w").write(s)
E
python fix.py $R && v/bin/python build.py $R/entries/moerel-2022/reproduce_moerel_2022.ipynb && cd $R && rm -rf entries/moerel-2022/__pycache__ && python tools/entry.py check entries/moerel-2022 && python tools/entry.py all entries/moerel-2022 2>&1 | tail -4 && python tools/entry.py handover entries/moerel-2022; rm -rf entries/moerel-2022/__pycache__; python $TMPDIR/w/show.py executed/moerel-2022/reproduce_moerel_2022.ipynb $TMPDIR/w > $TMPDIR/w/out3; diff <(grep -v "min$" $TMPDIR/w/out2) <(grep -v "min$" $TMPDIR/w/out3); ls executed/moerel-2022/handover; git status --short | head; date -u
```

```
0 error(s)
Installed kernelspec registry-moerel-2022 in executed/moerel-2022/.venv/share/jupyter/kernels/registry-moerel-2022
0 error(s)
pass  reproduce_moerel_2022.ipynb  (449 s)
wrote executed/moerel-2022/handover
190d189
< 
202c201,202
<   onset (S1) with BF > 3, 10, 30: [80, 80, 80]
---
>   onset (S1) with BF > 3, 10, 30:
>  [80, 80, 80]
211a212
> 
moerel-2022.yaml
reproduce_moerel_2022.ipynb
tempex.py
?? .bash_profile
?? .bashrc
?? .gitconfig
[... 8 more lines not kept]
```

**Agent**

The attempt on moerel-2022 is finished: 15 of the 16 claims are reproduced, one is not, and none is blocked. The entry passes its checks, runs from a clean environment, and has its handover package. Nothing is committed.

## 1. Outcomes

| Claim | Paper | Here | Outcome |
|---|---|---|---|
| behaviour-hit-rate | 60.96 / 58.06% | 60.33 / 57.01% | reproduced |
| behaviour-foil-false-alarms | 11.12 / 9.89% | 9.22 / 8.33% | **not reproduced** |
| behaviour-nontarget-false-alarms | 0.34 / 0.34% | 0.338 / 0.338% | reproduced |
| behaviour-discriminate-colours | hits above foils | 20 of 20 participants | reproduced |
| fig2a-cued-onset | 84 ms | 84 ms | reproduced |
| fig2a-uncued-onset | 80 ms | 80 ms | reproduced |
| fig2b-attention-onset | 232 ms | 232 ms | reproduced |
| fig2-initially-equal | no difference | no two consecutive points | reproduced |
| fig2a-cued-maintained-uncued-decreases | in words | both readings hold, (b) narrowly | reproduced |
| fig3a-constant-varied-onsets | 88 / 84 ms | 88 / 84 ms | reproduced |
| fig3b-no-expectation-effect | most points without an effect | 110 of 124 points | reproduced |
| fig3b-few-points-constant-stronger | a few | 14 of 124 points | reproduced |
| fig4a-attention-onset-constant | 248 ms | 248 ms | reproduced |
| fig4b-attention-onset-varied | 232 ms | 240 ms | reproduced |
| fig4c-no-interaction | none consecutive, most BF < 1/10 | none consecutive, 179 of 225 points | reproduced |
| fig4c-few-points-varied-larger | a few | 2 points (BF > 10), the minimum accepted | reproduced |

Some reproduced outcomes are weaker than the label suggests:
- **Maintained coding:** cued decoding also falls after 300 ms. The uncued drop is the larger one in only 11 of 20 participants.
- **Temporal expectation:** averaged after 300 ms, constant ISI still has a small advantage (0.34 points, 95% interval 0.16 to 0.52).
- **Constant-ISI attention onset:** it moves to 260 ms in 10 of 20 leave-one-out runs, which is still within tolerance.

## 2. The dataset

The analysis starts from the raw EEG. My preprocessing correlates with the authors' files at 0.99998 or more in every channel. Decoding their files gives the same outcomes, with fig4b at exactly 232 ms.

**Problems in the data**
- **Major:** `onset` is in 250 Hz samples and `duration` in milliseconds, where BIDS requires seconds.
- **Major:** `rt` follows stimulus onsets, so it does not give key-press times to better than about one stimulus.
- **Minor:** there are no column descriptions, participants file or channel status file.
- **Minor:** channels PO8 and AF8 of participant 20 have very noisy stretches.
- **Minor:** the foil false alarm rates from the files are lower than those printed.

Participant 14 shows no orientation decoding. The match between marker times and the event table still confirms that recording's timing.

**Assumptions:** no outcome is marked as resting on one.

**Question for the paper's authors:** how were button presses assigned to foils? The paper's code does not cover behaviour, and no scoring rule I tried gave the printed foil rates.

**Also recorded about the paper:** the RGB values printed for blue and orange look swapped.

**Questions to a reader:** none.

## 3. Protocol points

1. **Preprocessed files in the dataset:** the protocol does not say whether to start from raw or from the authors' files. I used raw for the outcomes and theirs as a check and variant.
2. **Whole recordings:** "read only the parts needed" does not fit a 0.1 Hz filter, which needs the full recording. I streamed each one into memory.
3. **Coarse press times:** the criterion's 2000 ms window assumes exact press times. I used the experiment's own scoring, with stimulus onsets as a variant.
4. **Participants who fail the decoding check:** the protocol says to name them but not whether to keep them. I kept them, as the paper excludes nobody.
5. **Paper's code as an input:** it is unclear whether code read only for method details belongs under `inputs`. I listed it.
6. **Mismatch with the paper's numbers:** a small count difference fits both the data and the paper. I recorded a minor data finding plus a `methods_unavailable` question.

## 4. Runtime

The notebook takes 7.5 minutes and streams about 21 GB. Work ended at 15:09 UTC. The final run had no failures; earlier slips were small script errors, fixed before it.

The main files are `entries/moerel-2022/` and `attempts/moerel-2022-01.yaml`. The verifier's package is in `executed/moerel-2022/handover/`.

## End of run

39 turns, 42 minutes, $4.02 at API prices, result: success.
