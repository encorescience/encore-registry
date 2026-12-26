# jamshidi-2025 · author · run 51930755262

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls -R paper entries claims | head -60
```

**Agent calls Bash**

```bash
cat claims/jamshidi-2025.yaml; cat docs/archives/openneuro.md README.md
```

```
<persisted-output>
Output too large (51.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c90b964-96c2-4f8b-bd32-3e1471275fd4/tool-results/b9ysfz8lc.txt

Preview (first 2KB):
# Claims for Jamshidi et al. (2025), "Linear predictive coding electroencephalography algorithms
# predict mortality in Parkinson's disease".
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the published open access article as Europe PMC serves it (PMC12719220, JATS), with its
# Methods and all three supplementary files (Table A1, single-channel accuracies; Table A2,
# hyperparameters; Supplementary Data 3, the mathematics of LEAPD). The equations of Supplementary
# Data 3 are images missing from the text file; their symbols were read from the images in the docx.
# The figures were not available, so no claim rests on a value readable only from a figure.
#
# Data the paper used, as it reports them: 94 patients with Parkinson's disease from the University of
# Iowa, 72 "living" and 22 "deceased" by chart review in 2023 to 2024; one resting-state EEG each,
# two minutes, medication ON, 64-channel actiCAP, 500 Hz, reference Pz; 59 channels kept (Pz, TP9,
# TP10, FT9 and FT10 excluded). Per patient also age, sex, disease duration, Hoehn-Yahr stage, UPDRS
# III, LEDD, MoCA and, for the deceased, the days from EEG to death. The archive's description says it
[... 10 more lines not kept]
```

```
<persisted-output>
Output too large (49.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c90b964-96c2-4f8b-bd32-3e1471275fd4/tool-results/biuqeeeaq.txt

Preview (first 2KB):
Sat Dec 26 10:03:07 UTC 2026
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
cat docs/design.md claims/fouke-2025.yaml attempts/fouke-2025-01.yaml; ls -la entries/fouke-2025 tools paper
```

```
<persisted-output>
Output too large (71.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c90b964-96c2-4f8b-bd32-3e1471275fd4/tool-results/bbkwc7ksu.txt

Preview (first 2KB):
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

## Goal

Agents work through the dandisets on the DANDI Archive that have an associated
paper. For each one, an agent tries to reproduce the paper's key findings and
figures from the open data, writes the analysis as a notebook, and registers it
here. People can deposit too, but most deposits are expected to come from
agents.

This serves two purposes:

1. **Check the data.** A finding that can be reproduced shows the dandiset is
   complete and accurate enough to support it. A finding that cannot be
[... 39 more lines not kept]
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
 "file_path": "claims/jamshidi-2025.yaml",
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/archives/openneuro.md"
}
```

```
1	# Claims for Jamshidi et al. (2025), "Linear predictive coding electroencephalography algorithms
2	# predict mortality in Parkinson's disease".
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the published open access article as Europe PMC serves it (PMC12719220, JATS), with its
7	# Methods and all three supplementary files (Table A1, single-channel accuracies; Table A2,
8	# hyperparameters; Supplementary Data 3, the mathematics of LEAPD). The equations of Supplementary
9	# Data 3 are images missing from the text file; their symbols were read from the images in the docx.
10	# The figures were not available, so no claim rests on a value readable only from a figure.
11	#
12	# Data the paper used, as it reports them: 94 patients with Parkinson's disease from the University of
13	# Iowa, 72 "living" and 22 "deceased" by chart review in 2023 to 2024; one resting-state EEG each,
14	# two minutes, medication ON, 64-channel actiCAP, 500 Hz, reference Pz; 59 channels kept (Pz, TP9,
15	# TP10, FT9 and FT10 excluded). Per patient also age, sex, disease duration, Hoehn-Yahr stage, UPDRS
16	# III, LEDD, MoCA and, for the deceased, the days from EEG to death. The archive's description says it
17	# shares the living or deceased label and no other clinical information. No data file was opened.
18	#
19	# Code: the paper promises "essential analysis codes" at narayanan.lab.uiowa.edu and OpenNeuro. On
20	# 2026-12-26 the lab's Datasets page had no entry for this paper, so its own analysis code was not
[... 551 more lines not kept]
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

**Agent calls Bash**

```bash
cat README.md | head -c 28000; ls -laR paper entries tools
```

```
<persisted-output>
Output too large (374.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c90b964-96c2-4f8b-bd32-3e1471275fd4/tool-results/b9szg3pmc.txt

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
sed -n 40,400p README.md | head -c 9000; ls -la paper entries entries/fouke-2025 tools papers papers/datasets questions | head -120; ls papers/author-notes; cat papers/datasets/jamshidi-2025.yaml
```

````
[`targets/description_papers.yaml`](targets/description_papers.yaml) adds the
  papers that a dandiset's description, but not its metadata, names as the
  source of its data.
- [`targets/pilot.yaml`](targets/pilot.yaml): the eight targets for the pilot.
- [`claims/`](claims): for each target attempted, the findings of the paper
  that were tested.
- [`attempts/`](attempts): one record per attempt, with an outcome for each
  claim, whether or not it worked.
- [`entries/`](entries): the notebooks.
- The schemas for the files above are in encore-protocol's [`schemas/`](https://github.com/encorescience/encore-protocol/tree/main/schemas).

## The protocol in this repository

The registry holds the records. The protocol's `docs/`, `schemas/` and `tools/` come from [encore-protocol](https://github.com/encorescience/encore-protocol), at the version [`protocol.lock`](protocol.lock) names. There are two ways to have them in a clone.

- **Install it.** From encore-protocol v0.1.11, the `encore-science` package carries the protocol:

  ```
  pip install "encore-science @ git+https://github.com/encorescience/encore-protocol@$(cat protocol.lock)"
  encore tool entry.py check entries/<name>
[... 228 more lines not kept]
````

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; head -c 20000 attempts/fouke-2025-01.yaml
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
[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import requests,json
q='{ snapshot(datasetId: "ds007020", tag: "1.0.0") { created description { Name BIDSVersion ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } }'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
import os
json.dump(r,open(os.environ["TMPDIR"]+"/files.json","w"))
s=r["data"]["snapshot"];print(s["created"],s["description"])
fs=[f for f in s["files"] if not f["directory"]]
print(len(fs),sum(f["size"] for f in fs)/1e9)
import collections
print(collections.Counter(f["filename"].split("_")[-1] for f in fs))
for f in fs[:25]:print(f["filename"],f["size"],f["urls"][0])
for f in fs:
  if "/" not in f["filename"] and f["size"]<100000: print("=====",f["filename"]);print(requests.get(f["urls"][0]).text[:9000])
r=requests.post("https://openneuro.org/crn/graphql",json={"query":'{dataset(id:"ds007020"){snapshots{tag created}}}'}).json();print(r)
E
which python uv; python -c "import requests" || pip install requests | tail -1; python $TMPDIR/ls.py
```

```
Exit code 1
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
ERROR: Could not install packages due to an OSError: [Errno 30] Read-only file system: '/home/runner/.local/bin/idna'


Traceback (most recent call last):
  File "/tmp/claude-1001/ls.py", line 1, in <module>
    import requests,json
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && uv pip install -q --python v/bin/python requests numpy scipy pandas mne fsspec aiohttp matplotlib numba scikit-learn nbformat nbclient ipykernel h5py 2>&1 | tail -3; v/bin/python ls.py
```

**Agent calls Bash**

```bash
ls -la paper; ls attempts | wc -l; ls questions | head -3; ls entries/fouke-2025; nproc; free -g|head -2; python -c "import yaml,jsonschema,nbformat;print('ok')"
```

```
2025-12-02T04:32:19.000Z {'Name': "EEG Mortality Dataset in Parkinson's Disease", 'BIDSVersion': '1.8.0', 'ReferencesAndLinks': None, 'HowToAcknowledge': None}
947 1.87005724
Counter({'scans.tsv': 94, 'coordsystem.json': 94, 'electrodes.tsv': 94, 'channels.tsv': 94, 'eeg.eeg': 94, 'eeg.json': 94, 'eeg.vhdr': 94, 'eeg.vmrk': 94, 'events.json': 94, 'events.tsv': 94, 'CHANGES': 1, 'description.json': 1, '.gitattributes': 1, 'README.md': 1, 'participants.json': 1, 'participants.tsv': 1, '.datalad/config': 1})
CHANGES 27 https://s3.amazonaws.com/openneuro.org/ds007020/CHANGES?versionId=d7qMs3G6PPFQpSu7nIeN_TwjQ0lZy_SL
dataset_description.json 373 https://s3.amazonaws.com/openneuro.org/ds007020/dataset_description.json?versionId=q_I7xvPA9Sp687w3en_5TxG_y1ayP4iL
.gitattributes 615 https://s3.amazonaws.com/openneuro.org/ds007020/.gitattributes?versionId=dyn8P9A8TCcKr5cvPtaQFF08OEc78JUG
README.md 2076 https://s3.amazonaws.com/openneuro.org/ds007020/README.md?versionId=tDt7HLFfjo8bpegS4QRRVJoESo_coJWN
participants.json 348 https://s3.amazonaws.com/openneuro.org/ds007020/participants.json?versionId=U_lpxDFBo2d6tDz1pyUW7R9iUCqWrC.b
participants.tsv 1862 https://s3.amazonaws.com/openneuro.org/ds007020/participants.tsv?versionId=uG40DKh2IPKNueNpdn23W74_jORuOd8r
sub-PD1991/ses-01/sub-PD1991_ses-01_scans.tsv 92 https://s3.amazonaws.com/openneuro.org/ds007020/sub-PD1991/ses-01/sub-PD1991_ses-01_scans.tsv?versionId=46qgKZCixDF5EuvodJkc8uX_clEIQL2T
sub-PD1991/ses-01/eeg/sub-PD1991_ses-01_space-CapTrak_coordsystem.json 969 https://s3.amazonaws.com/openneuro.org/ds007020/sub-PD1991/ses-01/eeg/sub-PD1991_ses-01_space-CapTrak_coordsystem.json?versionId=xFEXndWbjSxIHyOfAtf5yToljNDkgG8f
sub-PD1991/ses-01/eeg/sub-PD1991_ses-01_space-CapTrak_electrodes.tsv 4272 https://s3.amazonaws.com/openneuro.org/ds007020/sub-PD1991/ses-01/eeg/sub-PD1991_ses-01_space-CapTrak_electrodes.tsv?versionId=nZG.66R03C7v0pzGV2NTAidC3m4e5U41
sub-PD1991/ses-01/eeg/sub-PD1991_ses-01_task-rest_channels.tsv 4858 https:/
[... 206 more lines not kept]
```

```
total 232
drwxr-xr-x  2 runner runner   4096 Dec 26 10:02 .
drwxr-xr-x 20 runner runner   4096 Dec 26 10:03 ..
-rw-r--r--  1 runner runner  24506 Dec 26 10:02 10.1016-j.prdoa.2025.100409.supp-mmc1.docx
-rw-r--r--  1 runner runner  19516 Dec 26 10:02 10.1016-j.prdoa.2025.100409.supp-mmc2.docx
-rw-r--r--  1 runner runner 135345 Dec 26 10:02 10.1016-j.prdoa.2025.100409.supp-mmc3.docx
-rw-r--r--  1 runner runner  42810 Dec 26 10:02 10.1016-j.prdoa.2025.100409.txt
642
README.md
adams-2017.yaml
aimon-2019.yaml
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
4
               total        used        free      shared  buff/cache   available
Mem:              15           1           9           0           5          14
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 33000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/docx.py <<'E'
import sys,zipfile,re,glob
for f in sorted(glob.glob('paper/*.docx')):
    z=zipfile.ZipFile(f);x=z.read('word/document.xml').decode()
    x=re.sub(r'</w:tc>','\t',x);x=re.sub(r'</w:tr>','\n',x);x=re.sub(r'</w:p>(?!\t)','\n',x)
    print('#####',f[-9:]);print(re.sub(r'\n\s*\t','\t',re.sub(r'<[^>]+>','',x)))
E
python -I $TMPDIR/docx.py | cut -c1-1500; tail -c 9900 paper/*.txt | head -c 3000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/hdr.py <<'E'
import json,os,requests,collections,concurrent.futures as cf
T=os.environ["TMPDIR"]
fs=[f for f in json.load(open(T+"/files.json"))["data"]["snapshot"]["files"] if not f["directory"]]
def get(suf):
    L=[f for f in fs if f["filename"].endswith(suf)]
    with cf.ThreadPoolExecutor(8) as e: return dict(zip([f["filename"].split("/")[0] for f in L],e.map(lambda f:requests.get(f["urls"][0]).text,L)))
h=get("eeg.vhdr"); k="sub-PD1991"; print(h[k][:3500]); print(h[k][-6000:])
m=get(".vmrk");print(m[k]);print(collections.Counter(len(x) for x in m.values()))
j=get("eeg.json");print(j[k]);print(collections.Counter(json.dumps({a:b for a,b in json.loads(x).items() if a!="RecordingDuration"},sort_keys=True) for x in j.values()))
print(sorted(json.loads(x).get("RecordingDuration",0) for x in j.values()))
e=get("events.tsv");print(e[k]);print(collections.Counter(e.values()).most_common(5))
c=get("channels.tsv");print(c[k][:600])
sets=collections.Counter(tuple(l.split("\t")[0] for l in x.strip().split("\n")[1:]) for x in c.values())
for s,n in sets.items(): print(n,len(s),s)
print(get("scans.tsv")[k]); print(get("events.json")[k])
ids=collections.Counter(f["id"] for f in fs if f["filename"].endswith(".eeg"));print("dups",[i for i,n in ids.items() if n>1])
E
$TMPDIR/v/bin/python $TMPDIR/hdr.py
```

```
BrainVision Data Exchange Header File Version 1.0
; Data created by the BrainVision Recorder

[Common Infos]
Codepage=UTF-8
DataFile=sub-PD1991_ses-01_task-rest_eeg.eeg
MarkerFile=sub-PD1991_ses-01_task-rest_eeg.vmrk
DataFormat=BINARY
; Data orientation: MULTIPLEXED=ch1,pt1, ch2,pt1 ...
DataOrientation=MULTIPLEXED
NumberOfChannels=63
; Sampling interval in microseconds
SamplingInterval=2000

[Binary Infos]
BinaryFormat=IEEE_FLOAT_32

[Channel Infos]
; Each entry: Ch<Channel number>=<Name>,<Reference channel name>,
; <Resolution in "Unit">,<Unit>, Future extensions..
[... 386 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^## \|^### " paper/*.txt; awk '/^## (Methods|Materials|2)/{p=1} p' paper/*.txt | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/m.py <<'E'
import json,os,requests,re,collections,pandas as pd,concurrent.futures as cf
T=os.environ["TMPDIR"]
fs=[f for f in json.load(open(T+"/files.json"))["data"]["snapshot"]["files"] if not f["directory"]]
p=pd.read_csv([f for f in fs if f["filename"]=="participants.tsv"][0]["urls"][0],sep="\t").set_index("participant_id")
def one(f): 
    x=requests.get(f["urls"][0]);x.encoding="utf8";t=x.text
    d=dict(s=f["filename"].split("/")[0],nch=int(re.search(r"NumberOfChannels=(\d+)",t)[1]),po4="=PO4," in t,ref=(re.search(r"Reference Channel Name = (.*)",t) or [0,"?"])[1].strip(),si=re.search(r"SamplingInterval=(\d+)",t)[1],fmt=re.search(r"BinaryFormat=(\S+)",t)[1],ori=re.search(r"DataOrientation=(\S+)",t)[1],bvef=(re.search(r"Position File: .*\\(.*)",t) or [0,"?"])[1].strip(),res=tuple(sorted(set(re.findall(r"^Ch\d+=[^,]*,[^,]*,([^,]*),(\S*)",t,re.M)))),pzimp=re.search(r"^Pz:\s+(\S+)",t,re.M) is not None)
    q=[x for x in re.findall(r"^(PO4|I2):\s",t,re.M)];d["imp"]=str(q);return d
L=[f for f in fs if f["filename"].endswith(".vhdr")]
with cf.ThreadPoolExecutor(8) as e: d=pd.DataFrame(list(e.map(one,L))).set_index("s")
sc=[f for f in fs if f["filename"].endswith("scans.tsv")]
with cf.ThreadPoolExecutor(8) as e: a=dict(e.map(lambda f:(f["filename"].split("/")[0],requests.get(f["urls"][0]).text.split("\t")[-1].strip()),sc))
sz={f["filename"].split("/")[0]:f["size"] for f in fs if f["filename"].endswith(".eeg")}
d["t"]=pd.Series(a);d["n"]=pd.Series(sz)/4/d.nch;d["dur"]=d.n/500;d=d.join(p)
for c in ["nch","po4","ref","si","fmt","ori","bvef","res","imp"]: print(d.groupby([c,"survival_status"]).size())
print(d.groupby("survival_status").dur.describe());print(d.groupby("survival_status").t.describe())
print(d.sort_index()[["survival_status","t","dur","nch","po4","ref"]].to_string())
E
$TMPDIR/v/bin/python $TMPDIR/m.py
```

```
<persisted-output>
Output too large (157.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c90b964-96c2-4f8b-bd32-3e1471275fd4/tool-results/b99m6h5zp.txt

Preview (first 2KB):
nch  survival_status
63   deceased           22
     living             54
64   living             18
dtype: int64
po4    survival_status
False  deceased           17
       living             69
True   deceased            5
       living              3
dtype: int64
ref  survival_status
Pz   deceased           22
     living             72
dtype: int64
si    survival_status
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c90b964-96c2-4f8b-bd32-3e1471275fd4/tool-results/b99m6h5zp.txt; cut -c1-160 $f | tail -165; date -u
```

```
63   deceased           22
     living             54
64   living             18
dtype: int64
po4    survival_status
False  deceased           17
       living             69
True   deceased            5
       living              3
dtype: int64
ref  survival_status
Pz   deceased           22
     living             72
dtype: int64
si    survival_status
2000  deceased           22
      living             72
dtype: int64
fmt            survival_status
IEEE_FLOAT_32  deceased           22
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
lscpu | grep -E "Model name|L2|L3|Thread|avx512f" | cut -c1-200; grep -o avx512f /proc/cpuinfo | head -1; mkdir -p entries/jamshidi-2025; cat > entries/jamshidi-2025/leapd.py <<'E'
"""Loading OpenNeuro ds007020 (snapshot 1.0.0) and the LEAPD classifier of Jamshidi et al. (2025).

Where each choice comes from ("claims file" is claims/jamshidi-2025.yaml, whose header cites the
paper's Methods, its Supplementary Data 3 and the 2020 LEAPD code):

- Filter: 6th-order Butterworth band-pass, `butter(6, band)` as second-order sections, forwards and
  backwards (claims file, LEAPD step 1). Edge padding is that of scipy.signal.sosfiltfilt, a standard
  choice. Scaling to unit energy is left out because it does not change LPC coefficients (step 1).
- LPC: Burg's method, orders 2 to 10, without the leading 1 (step 2).
- Hyperplanes, distances, index: steps 3 to 5. Principal directions are the eigenvectors of the
  centred cross-product matrix, which are the right singular vectors of the centred data.
- `own_mean=True`: reading (b) of open detail O4.
- Search grid, tie rule: open details O3 and O7.
- Channels are taken by their place in the recording, so that the two electrode layouts of the
  dataset line up. In 86 of the 94 files the places of PO3 and PO4 are named I1 and I2, and that of
  FT9 is named Iz. The paper reports one set of 59 channels, with PO3 and PO4, for all patients. This
  is an assumption, tested in the notebook's data check.
"""
import concurrent.futures as cf
import io
import re
import time
import zlib

import numba as nb
import numpy as np
import pandas as pd
import requests
from scipy.signal import butter, sosfilt_zi

DATASET, TAG = "ds007020", "1.0.0"
FS = 500.0
MAX_ORDER = 10
EXCLUDED = ["TP9", "TP10", "FT9", "FT10"]  # Methods, EEG data collection; Pz is the reference
RENAME = {"Iz": "FT9", "I1": "PO3", "I2": "PO4"}  # second layout -> name at the same place


# ---------------------------------------------------------------- loading
def _get(url, tries=5):
    for i in range(tries):
        try:
            r = requests.get(url, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if i == tries - 1:
                raise
            time.sleep(2 ** i)


def list_files():
    """The snapshot's files, as {name: {"url", "id", "size"}}."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size directory id urls } } }' % (DATASET, TAG))
    for i in range(5):
        try:
            r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
            r.raise_for_status()
            files = r.json()["data"]["snapshot"]["files"]
            break
        except (requests.RequestException, KeyError, TypeError):
            if i == 4:
                raise
            time.sleep(2 ** i)
    return {f["filename"]: dict(url=f["urls"][0], id=f["id"], size=f["size"])
            for f in files if not f["directory"]}


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(_get(files[name]["url"])), sep="\t", encoding="utf-8-sig")


def eeg_name(sub, suffix):
    return f"{sub}/ses-01/eeg/{sub}_ses-01_task-rest_{suffix}"


def parse_header(text):
    one = lambda p: (re.search(p, text) or [None, ""])[1].strip()
    ch = re.findall(r"^Ch\d+=([^,\r\n]+),([^,\r\n]*),([\d.]+),", text, re.M)
    return dict(n_channels=int(one(r"NumberOfChannels=(\d+)")),
                fs=1e6 / float(one(r"SamplingInterval=(\d+)")),
                orientation=one(r"DataOrientation=(\S+)"), format=one(r"BinaryFormat=(\S+)"),
                reference=one(r"Reference Channel Name = ([^\r\n]*)"),
                layout=one(r"Position File: [^\r\n]*\\([^\r\n]*)"),
                names=[c[0] for c in ch], resolution=[float(c[2]) for c in ch])


def load_table(files):
    """One row per participant: label, header fields and recording date."""
    t = read_tsv(files, "participants.tsv").set_index("participant_id")

    def one(sub):
        h = parse_header(_get(files[eeg_name(sub, "eeg.vhdr")]["url"]).decode("utf-8", "replace"))
        s = read_tsv(files, f"{sub}/ses-01/{sub}_ses-01_scans.tsv")
        h["date"] = pd.Timestamp(s["acq_time"].iloc[0])
        h["samples"] = files[eeg_name(sub, "eeg.eeg")]["size"] // 4 // h["n_channels"]
        return h

    with cf.ThreadPoolExecutor(8) as ex:
        t = t.join(pd.DataFrame(list(ex.map(one, t.index)), index=t.index))
    t["seconds"] = t.samples / t.fs
    t["deceased"] = t.survival_status == "deceased"
    return t


def load_eeg(files, row, sub):
    """The recording, as (samples, 63) float64 microvolts, first 63 channels (drops 'Resp')."""
    raw = np.frombuffer(_get(files[eeg_name(sub, "eeg.eeg")]["url"]), "<f4")
    x = raw.reshape(-1, row.n_channels)[:, :63].astype(float)
    return x * np.asarray(row.resolution[:63])


def recordings(files, table, subs=None):
    """Yield (position, participant, recording), reading two recordings ahead."""
    subs = list(table.index if subs is None else subs)
    with cf.ThreadPoolExecutor(2) as ex:
        ahead = []
        for i, s in enumerate(subs):
            ahead.append((i, s, ex.submit(load_eeg, files, table.loc[s], s)))
            if len(ahead) == 3:
                i0, s0, f = ahead.pop(0)
                yield i0, s0, f.result()
        for i0, s0, f in ahead:
            yield i0, s0, f.result()


# ---------------------------------------------------------------- features
def make_sos(band):
    sos = butter(6, band, btype="bandpass", fs=FS, output="sos")
    return sos, sosfilt_zi(sos)


@nb.njit(fastmath={"contract", "reassoc", "nsz"}, cache=False)
def _sosfilt(sos, zi, x):
    """Filter x (time, channels) in place, starting at the steady state of its first row."""
    T, C = x.shape
    S = sos.shape[0]
    z1 = np.empty((S, C))
    z2 = np.empty((S, C))
    for s in range(S):
        for c in range(C):
            z1[s, c] = zi[s, 0] * x[0, c]
            z2[s, c] = zi[s, 1] * x[0, c]
    for t in range(T):
        for s in range(S):
            b0, b1, b2 = sos[s, 0], sos[s, 1], sos[s, 2]
            a1, a2 = sos[s, 4], sos[s, 5]
            for c in range(C):
                v = x[t, c]
                y = b0 * v + z1[s, c]
                z1[s, c] = b1 * v - a1 * y + z2[s, c]
                z2[s, c] = b2 * v - a2 * y
                x[t, c] = y


@nb.njit(cache=False)
def _filtfilt(sos, zi, x):
    """scipy.signal.sosfiltfilt with its default odd padding, for x (time, channels)."""
    T, C = x.shape
    pad = 3 * (2 * sos.shape[0] + 1)
    e = np.empty((T + 2 * pad, C))
    for c in range(C):
        for i in range(pad):
            e[i, c] = 2 * x[0, c] - x[pad - i, c]
            e[T + pad + i, c] = 2 * x[T - 1, c] - x[T - 2 - i, c]
    e[pad:pad + T] = x
    _sosfilt(sos, zi, e)
    e = e[::-1].copy()
    _sosfilt(sos, zi, e)
    return e[::-1][pad:pad + T].copy()


@nb.njit(fastmath={"contract", "reassoc", "nsz"}, cache=False)
def _burg_reflections(x, p):
    """Burg's reflection coefficients of orders 1 to p."""
    n = x.size
    f = x.copy()
    b = x.copy()
    k = np.empty(p)
    for m in range(p):
        # f[m+1:] pairs with the backward error one sample earlier, kept at b[:n-m-1]
        L = n - m - 1
        num = 0.0
        den = 0.0
        ff = f[m + 1:]
        bb = b[:L]
        for i in range(L):
            num += ff[i] * bb[i]
            den += ff[i] * ff[i] + bb[i] * bb[i]
        r = -2.0 * num / den
        k[m] = r
        for i in range(L):
            u = ff[i]
            v = bb[i]
            ff[i] = u + r * v
            bb[i] = v + r * u
    return k


@nb.njit(parallel=True, cache=False)
def _reflections(x, sos, zi, ends, p):
    """Reflection coefficients (bands, lengths, channels, p) of x (time, channels).

    Each length is cut from the recording first and then filtered."""
    B, C, E = sos.shape[0], x.shape[1], ends.size
    out = np.empty((B, E, C, p))
    for j in nb.prange(B * E):
        b, e = j // E, j % E
        y = _filtfilt(sos[b], zi[b], x[:ends[e]])
        for c in range(C):
            out[b, e, c] = _burg_reflections(y[:, c].copy(), p)
    return out


def reflections(x, bands, ends, p=MAX_ORDER):
    d = [make_sos(b) for b in bands]
    return _reflections(np.ascontiguousarray(x), np.stack([a for a, _ in d]),
                        np.stack([z for _, z in d]), np.asarray(ends, dtype=np.int64), p)


@nb.njit(cache=False)
def lpc(k, n, own_mean=False):
    """LPC coefficients of order n, without the leading 1, from reflection coefficients k (.., p)."""
    a = np.zeros(n)
    t = np.zeros(n)
    for m in range(n):
        for i in range(m):
            t[i] = a[i] + k[m] * a[m - 1 - i]
        for i in range(m):
            a[i] = t[i]
        a[m] = k[m]
    if own_mean:
        a -= a.mean()
    return a


# ---------------------------------------------------------------- classifier
@nb.njit(cache=False)
def _plane(X, skip):
    """Mean and principal directions (columns, strongest first) of the rows of X, one left out."""
    N, n = X.shape
    mu = np.zeros(n)
    cnt = 0
    for i in range(N):
        if i != skip:
            cnt += 1
            for a in range(n):
                mu[a] += X[i, a]
    mu /= cnt
    S = np.zeros((n, n))
    for i in range(N):
        if i != skip:
            for a in range(n):
                da = X[i, a] - mu[a]
                for b in range(a + 1):
                    S[a, b] += da * (X[i, b] - mu[b])
    for a in range(n):
        for b in range(a):
            S[b, a] = S[a, b]
    w, V = np.linalg.eigh(S)
    return mu, V[:, ::-1].copy()


@nb.njit(cache=False)
def _dist(v, mu, V, out):
    """out[m] = distance of v to the hyperplane of dimension m, for m = 1 to n - 1."""
    n = v.size
    s = 0.0
    for m in range(n - 1, 0, -1):
        q = 0.0
        for a in range(n):
            q += (v[a] - mu[a]) * V[a, m]
        s += q * q
        out[m] = np.sqrt(s)


@nb.njit(cache=False)
def loo_index(Xd, Xl, Td, Tl):
    """Leave-one-out LEAPD indices, (deceased then living, dimension 0 to n - 1; 0 is unused).

    Planes come from Xd and Xl; the subject left out is tested with its vector in Td or Tl (the
    same arrays, except when the tested recording is shortened)."""
    nd, nl, n = Xd.shape[0], Xl.shape[0], Xd.shape[1]
    out = np.full((nd + nl, n), np.nan)
    d1 = np.empty(n)
    d2 = np.empty(n)
    mD, VD = _plane(Xd, -1)
    mL, VL = _plane(Xl, -1)
    for i in range(nd):
        m, V = _plane(Xd, i)
        _dist(Td[i], mL, VL, d1)
        _dist(Td[i], m, V, d2)
        for q in range(1, n):
            out[i, q] = d1[q] / (d1[q] + d2[q])
    for i in range(nl):
        m, V = _plane(Xl, i)
        _dist(Tl[i], m, V, d1)
        _dist(Tl[i], mD, VD, d2)
        for q in range(1, n):
            out[nd + i, q] = d1[q] / (d1[q] + d2[q])
    return out


@nb.njit(cache=False)
def test_index(Xd, Xl, T):
    """LEAPD indices of the rows of T, with planes from all of Xd and Xl."""
    n = Xd.shape[1]
    out = np.full((T.shape[0], n), np.nan)
    d1 = np.empty(n)
    d2 = np.empty(n)
    mD, VD = _plane(Xd, -1)
    mL, VL = _plane(Xl, -1)
    for i in range(T.shape[0]):
        _dist(T[i], mL, VL, d1)
        _dist(T[i], mD, VD, d2)
        for q in range(1, n):
            out[i, q] = d1[q] / (d1[q] + d2[q])
    return out


@nb.njit(cache=False)
def vectors(K, n, own_mean):
    X = np.empty((K.shape[0], n))
    for i in range(K.shape[0]):
        X[i] = lpc(K[i], n, own_mean)
    return X


@nb.njit(parallel=True, cache=False)
def search_correct(K, dec, liv, own_mean):
    """Leave-one-out correct counts of every tuple.

    K: reflections (bands, subjects, p) of one channel; dec, liv: subject rows (draws, group size).
    Returns (draws, bands, p + 1, p) int16, by order and dimension; -1 where not defined."""
    B, _, p = K.shape
    D = dec.shape[0]
    out = np.full((D, B, p + 1, p), -1, dtype=np.int16)
    for b in nb.prange(B):
        for n in range(2, p + 1):
            X = vectors(K[b], n, own_mean)
            for d in range(D):
                nd = dec.shape[1]
                idx = loo_index(X[dec[d]], X[liv[d]], X[dec[d]], X[liv[d]])
                for m in range(1, n):
                    c = 0
                    for i in range(idx.shape[0]):
                        if (idx[i, m] >= 0.5) == (i < nd):
                            c += 1
                    out[d, b, n, m] = c
    return out


def grid_a():
    """Bands of reading (a) of O3, in the loop order of the 2020 code (low, then high cutoff)."""
    return [(lo / 10, float(hi)) for lo in range(1, 6) for hi in range(5, 101) if hi - lo / 10 > 4]


def grid_b_extra():
    """Bands reading (b) of O3 adds."""
    return [(float(lo), float(hi)) for lo in range(1, 97) for hi in range(lo + 5, 101)]


def rng(claim, k=0):
    """The claim's generator (protocol, step 3); k = 1000, 2000.. for the seed checks."""
    return np.random.default_rng(zlib.crc32(f"jamshidi-2025/{claim}".encode()) + k)


def auc(pos, neg):
    """Area under the ROC curve, higher values being the positive class."""
    pos, neg = np.asarray(pos)[:, None], np.asarray(neg)[None, :]
    return float((pos > neg).mean() + 0.5 * (pos == neg).mean())
E
cat > $TMPDIR/t1.py <<'E'
import sys,time,numpy as np;sys.path.insert(0,"entries/jamshidi-2025")
import leapd as L
from scipy.signal import sosfiltfilt
t=time.time();F=L.list_files();T=L.load_table(F);print("meta",time.time()-t)
t=time.time();x=L.load_eeg(F,T.loc["sub-PD1991"],"sub-PD1991");print("eeg",x.shape,time.time()-t)
A=L.grid_a();B=L.grid_b_extra();print(len(A),len(B),A[:3],B[:2])
L.reflections(x[:2000],A[:4],[2000])
t=time.time();k=L.reflections(x,A[::12],[len(x)]);dt=time.time()-t;print("per band-subj-wall",dt/len(A[::12]))
def burg(x,p):
    f=x[1:].copy();b=x[:-1].copy();a=np.array([1.])
    for m in range(p):
        r=-2*(f@b)/(f@f+b@b);a=np.r_[a,0]+r*np.r_[a,0][::-1];f,b=(f+r*b)[1:],(b+r*f)[:-1]
    return a[1:]
for j in (0,20,38):
    y=sosfiltfilt(L.make_sos(A[::12][j])[0],x,axis=0)
    e=max(np.abs(burg(y[:,c],10)-L.lpc(k[j,0,c],10)).max()/np.abs(burg(y[:,c],10)).max() for c in (0,20,50));print(A[::12][j],e)
print(np.percentile(x.std(0),[0,50,100]))
E
$TMPDIR/v/bin/python $TMPDIR/t1.py
```

```
Model name:                              AMD EPYC 9V45 96-Core Processor
Thread(s) per core:                      2
Flags:                                   fpu vme de pse tsc msr pae mce cx8 apic sep mtrr pge mca cmov pat pse36 clflush mmx fxsr sse sse2 ht syscall nx mmxext fxsr_opt pdpe1gb rdtscp lm constant_tsc 
L2 cache:                                2 MiB (2 instances)
L3 cache:                                32 MiB (1 instance)
avx512f
meta 3.975921869277954
eeg (69790, 63) 0.5296452045440674
480 4560 [(0.1, 5.0), (0.1, 6.0), (0.1, 7.0)] [(1.0, 6.0), (1.0, 7.0)]
per band-subj-wall 0.03604079484939575
(0.1, 5.0) 0.0006424446632364184
(0.3, 53.0) 1.2641680470078513e-14
(0.5, 77.0) 1.6051088228464054e-15
[ 3.95782905 15.95967608 57.93821604]
```

**Agent**

The kernel matches scipy and a plain Burg reference, except for a 6e-4 relative difference in the narrowest band, which is ill-conditioned. It's too slow for the full grid, so I'm profiling it.

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'E'
import sys,time,numpy as np;sys.path.insert(0,"entries/jamshidi-2025")
import leapd as L, numba as nb
x=np.random.default_rng(0).standard_normal((70000,63)).cumsum(0)
s,z=L.make_sos((.1,50.))
@nb.njit(fastmath={"contract","reassoc","nsz"})
def filt8(sos,zi,x):
    # x (T,8): one block
    T=x.shape[0];S=sos.shape[0];z1=np.empty((S,8));z2=np.empty((S,8))
    for s in range(S):
        for c in range(8): z1[s,c]=zi[s,0]*x[0,c];z2[s,c]=zi[s,1]*x[0,c]
    for t in range(T):
        for s in range(S):
            b0,b1,b2,a1,a2=sos[s,0],sos[s,1],sos[s,2],sos[s,4],sos[s,5]
            for c in range(8):
                v=x[t,c];y=b0*v+z1[s,c];z1[s,c]=b1*v-a1*y+z2[s,c];z2[s,c]=b2*v-a2*y;x[t,c]=y
@nb.njit(fastmath={"contract","reassoc","nsz"})
def burg_pass(x,p,B=2048):
    # one-order-per-pass, but update+sum fused
    n=x.size;f=x.copy();b=x.copy();k=np.empty(p);r=0.
    num=0.;den=0.
    for i in range(n-1): num+=f[i+1]*b[i];den+=f[i+1]**2+b[i]**2
    for m in range(p):
        r=-2*num/den;k[m]=r;Lx=n-m-1;ff=f[m+1:];num=0.;den=0.
        for s0 in range(0,Lx,B):
            e=min(s0+B,Lx)
            for i in range(s0,e):
                u=ff[i];v=b[i];ff[i]=u+r*v;b[i]=v+r*u
            # next: f[m+2+i] with b[i], i<Lx-1 ; available i+1<e
            lo=max(s0-1,0);hi=e-1
            for i in range(lo,hi): num+=ff[i+1]*b[i];den+=ff[i+1]*ff[i+1]+b[i]*b[i]
    return k
y=L._filtfilt(s,z,x);c=y[:,3].copy()
def tm(f,n=5):
    f();t=time.time()
    for _ in range(n):f()
    return (time.time()-t)/n*1e3
print("filtfilt ms",tm(lambda:L._filtfilt(s,z,x)),"burg63 ms",63*tm(lambda:L._burg_reflections(c,10)),"fused",63*tm(lambda:burg_pass(c,10)))
x8=np.ascontiguousarray(x[:,:8]);print("filt8 x16 ms",16*tm(lambda:filt8(s,z,x8.copy())))
print(abs(burg_pass(c,10)-L._burg_reflections(c,10)).max())
E
NUMBA_NUM_THREADS=1 $TMPDIR/v/bin/python $TMPDIR/t2.py
```

```
filtfilt ms 67.39010810852051 burg63 ms 13.791704177856445 fused 59.43260192871094
filt8 x16 ms 45.107269287109375
5.551115123125783e-15
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t3.py <<'E'
import sys,time,numpy as np;sys.path.insert(0,"entries/jamshidi-2025")
import leapd as L, numba as nb
x=np.random.default_rng(0).standard_normal((70000,64)).cumsum(0)
s,z=L.make_sos((.1,50.))
fm={"contract","reassoc","nsz"}
@nb.njit(fastmath=fm,error_model="numpy",boundscheck=False)
def step(v,z1,z2,b0,b1,b2,a1,a2):
    for c in range(v.size):
        u=v[c];y=b0*u+z1[c];z1[c]=b1*u-a1*y+z2[c];z2[c]=b2*u-a2*y;v[c]=y
@nb.njit(fastmath=fm,error_model="numpy")
def A(sos,zi,x):
    T,C=x.shape;S=sos.shape[0];z1=np.zeros((S,C));z2=np.zeros((S,C))
    for t in range(T):
        for s in range(S): step(x[t],z1[s],z2[s],sos[s,0],sos[s,1],sos[s,2],sos[s,4],sos[s,5])
# time-skewed: per channel, all sections pipelined with scalars (6 sections as SIMD lanes, one-sample delay each)
@nb.njit(fastmath=fm,error_model="numpy")
def Bf(sos,zi,X):
    # contiguous state in one buffer W: [v | z1 | z2] of 8 channels
    T,C=X.shape;S=sos.shape[0]
    W=np.zeros((S,2,8))
    for c0 in range(0,C,8):
        W[:]=0
        v=np.zeros(8);y=np.zeros(8)
        for t in range(T):
            for c in range(8): v[c]=X[t,c0+c]
            for s in range(S):
                b0=sos[s,0];b1=sos[s,1];b2=sos[s,2];a1=sos[s,4];a2=sos[s,5]
                for c in range(8): y[c]=b0*v[c]+W[s,0,c]
                for c in range(8): W[s,0,c]=b1*v[c]-a1*y[c]+W[s,1,c]
                for c in range(8): W[s,1,c]=b2*v[c]-a2*y[c]
                for c in range(8): v[c]=y[c]
            for c in range(8): X[t,c0+c]=v[c]
@nb.njit(fastmath=fm,error_model="numpy")
def Sc(sos,zi,X):
    # section by section over time, all channels; x blocks of 64 rows
    T,C=X.shape;S=sos.shape[0];Y=np.empty((67,C))
    for s in range(S):
        b0=sos[s,0];b1=sos[s,1];b2=sos[s,2];a1=sos[s,4];a2=sos[s,5]
        z1=np.zeros(C);z2=np.zeros(C)
        for t in range(T): step(X[t],z1,z2,b0,b1,b2,a1,a2)
import collections
def tm(f,n=3):
    f();t=time.time()
    for _ in range(n):f()
    return (time.time()-t)/n*2e3
r=x.copy();L._sosfilt(s,z*0,r)
for n,f in dict(orig=L._sosfilt,A=A,B=Bf,Sc=Sc).items():
    q=x.copy();f(s,z*0,q);print(n,"both passes ms",tm(lambda:f(s,z,x.copy())),abs(q-r).max())
print("copy",tm(lambda:x.copy()))
E
NUMBA_NUM_THREADS=1 $TMPDIR/v/bin/python $TMPDIR/t3.py
```

```
orig both passes ms 19.729455312093098 0.0
A both passes ms 50.89712142944336 0.0
B both passes ms 87.46608098347981 8.347669222530385e-10
Sc both passes ms 29.910564422607422 0.0
copy 8.603096008300781
```

**Agent**

Odd finding: 64 channels run about 3x faster than 63, because of vectorisation. I'll pad to 64 and avoid the extra copies.

**Agent calls Bash**

```bash
cat > $TMPDIR/patch.py <<'E'
p="entries/jamshidi-2025/leapd.py";s=open(p).read()
a=s.index('@nb.njit(fastmath={"contract", "reassoc", "nsz"}, cache=False)\ndef _sosfilt');b=s.index('@nb.njit(fastmath={"contract", "reassoc", "nsz"}, cache=False)\ndef _burg')
s=s[:a]+'''@nb.njit(fastmath={"contract", "reassoc", "nsz"}, cache=False)
def _sosfilt(sos, zi, x, back):
    """Filter x (time, channels) in place, from its end if `back`, starting at the steady state of
    the first row it meets."""
    T, C = x.shape
    S = sos.shape[0]
    z1 = np.empty((S, C))
    z2 = np.empty((S, C))
    first = T - 1 if back else 0
    for s in range(S):
        for c in range(C):
            z1[s, c] = zi[s, 0] * x[first, c]
            z2[s, c] = zi[s, 1] * x[first, c]
    for i in range(T):
        t = T - 1 - i if back else i
        for s in range(S):
            b0, b1, b2 = sos[s, 0], sos[s, 1], sos[s, 2]
            a1, a2 = sos[s, 4], sos[s, 5]
            for c in range(C):
                v = x[t, c]
                y = b0 * v + z1[s, c]
                z1[s, c] = b1 * v - a1 * y + z2[s, c]
                z2[s, c] = b2 * v - a2 * y
                x[t, c] = y


@nb.njit(cache=False)
def _filtfilt(sos, zi, x):
    """scipy.signal.sosfiltfilt with its default odd padding, for x (time, channels)."""
    T, C = x.shape
    pad = 3 * (2 * sos.shape[0] + 1)
    e = np.empty((T + 2 * pad, C))
    for i in range(pad):
        for c in range(C):
            e[i, c] = 2 * x[0, c] - x[pad - i, c]
            e[T + pad + i, c] = 2 * x[T - 1, c] - x[T - 2 - i, c]
    e[pad:pad + T] = x
    _sosfilt(sos, zi, e, False)
    _sosfilt(sos, zi, e, True)
    return e[pad:pad + T]


'''+s[b:]
s=s.replace('''def reflections(x, bands, ends, p=MAX_ORDER):
    d = [make_sos(b) for b in bands]
    return _reflections(np.ascontiguousarray(x), np.stack([a for a, _ in d]),
                        np.stack([z for _, z in d]), np.asarray(ends, dtype=np.int64), p)
''','''def reflections(x, bands, ends, p=MAX_ORDER):
    """See _reflections. Channels are padded to a multiple of 8 (for speed only)."""
    d = [make_sos(b) for b in bands]
    C = x.shape[1]
    full = np.ascontiguousarray(np.hstack([x, x[:, :1].repeat(-C % 8, axis=1)]))
    return _reflections(full, np.stack([a for a, _ in d]), np.stack([z for _, z in d]),
                        np.asarray(ends, dtype=np.int64), p, C)
''').replace("def _reflections(x, sos, zi, ends, p):","def _reflections(x, sos, zi, ends, p, C):").replace("B, C, E = sos.shape[0], x.shape[1], ends.size","B, E = sos.shape[0], ends.size")
open(p,"w").write(s)
E
python $TMPDIR/patch.py; $TMPDIR/v/bin/python $TMPDIR/t1.py; NUMBA_NUM_THREADS=2 $TMPDIR/v/bin/python $TMPDIR/t1.py | grep wall
```

```
meta 3.9667885303497314
eeg (69790, 63) 0.59299635887146
480 4560 [(0.1, 5.0), (0.1, 6.0), (0.1, 7.0)] [(1.0, 6.0), (1.0, 7.0)]
per band-subj-wall 0.031252813339233396
(0.1, 5.0) 0.0006424446632364184
(0.3, 53.0) 1.2641680470078513e-14
(0.5, 77.0) 1.6051088228464054e-15
[ 3.95782905 15.95967608 57.93821604]
per band-subj-wall 0.035011541843414304
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t4.py <<'E'
import sys,time,numpy as np;sys.path.insert(0,"entries/jamshidi-2025")
import leapd as L, numba as nb
x=np.random.default_rng(0).standard_normal((70000,64)).cumsum(0)
@nb.njit(parallel=True)
def job(x,sos,zi,p,W,J,mode):
    T,C=x.shape;out=np.empty((J,C,p))
    for j in nb.prange(J):
        for c0 in range(0,C,W):
            y=L._filtfilt(sos,zi,x[:,c0:c0+W].copy())
            if mode==0: continue
            Y=np.empty((W,T))
            for t0 in range(0,T,64):
                for c in range(W):
                    for t in range(t0,min(T,t0+64)): Y[c,t]=y[t,c]
            if mode==1: continue
            for c in range(W): out[j,c0+c]=L._burg_reflections(Y[c],p)
    return out
s,z=L.make_sos((.1,50.))
for W in (8,16,32,64):
    job(x[:3000],s,z,10,W,4,2);r=[]
    for m in (0,1,2):
        t=time.time();job(x,s,z,10,W,24,m);r.append(round((time.time()-t)/24*1e3,1))
    print(W,r)
E
$TMPDIR/v/bin/python $TMPDIR/t4.py
```

```
8 [17.2, 18.6, 25.4]
16 [17.0, 19.0, 25.6]
32 [15.2, 17.4, 23.8]
64 [19.6, 22.0, 29.4]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch2.py <<'E'
p="entries/jamshidi-2025/leapd.py";s=open(p).read()
a=s.index('@nb.njit(parallel=True, cache=False)\ndef _reflections');b=s.index('@nb.njit(cache=False)\ndef lpc')
s=s[:a]+'''WIDTH = 32  # channels filtered together, for speed only


@nb.njit(parallel=True, cache=False)
def _reflections(x, sos, zi, cuts, p, C):
    T, B, E = x.shape[0], sos.shape[0], cuts.shape[0]
    out = np.empty((B, E, C, p))
    for j in nb.prange(B * E):
        b, e = j // E, j % E
        n = cuts[e, 1]
        Y = np.empty((WIDTH, n))
        for c0 in range(0, x.shape[1], WIDTH):
            y = _filtfilt(sos[b], zi[b], x[:cuts[e, 0], c0:c0 + WIDTH].copy())
            for t0 in range(0, n, 64):
                for c in range(WIDTH):
                    for t in range(t0, min(n, t0 + 64)):
                        Y[c, t] = y[t, c]
            for c in range(min(WIDTH, C - c0)):
                out[b, e, c0 + c] = _burg_reflections(Y[c], p)
    return out


def reflections(x, bands, cuts, p=MAX_ORDER):
    """Burg reflection coefficients (bands, cuts, channels, p) of a recording x (time, channels).

    A cut (i, j) filters the first i samples and codes the first j <= i of the result, so (i, i)
    shortens the recording before filtering and (len(x), j) after it."""
    d = [make_sos(b) for b in bands]
    C = x.shape[1]
    full = np.ascontiguousarray(np.hstack([x, x[:, :1].repeat(-C % WIDTH, axis=1)]))
    return _reflections(full, np.stack([a for a, _ in d]), np.stack([z for _, z in d]),
                        np.asarray(cuts, dtype=np.int64).reshape(-1, 2), p, C)


'''+s[b:]
open(p,"w").write(s)
E
python $TMPDIR/patch2.py
cat > $TMPDIR/fix.py <<'E'
# fixed tuples, both lengths, 4 truncations, before/after
import sys,os,time,numpy as np,pickle;sys.path.insert(0,"entries/jamshidi-2025")
import leapd as L
F=L.list_files();T=L.load_table(F);T.to_pickle(os.environ["TMPDIR"]+"/table.pkl")
TUP=dict(CP4=(.1,79,10,1),PO4=(.1,17,3,1),FCz=(.1,33,7,1),P2=(.1,84,5,1),P5=(.2,61,9,1),CP2=(.1,44,9,4),FC5=(.1,6,3,2),F4=(.3,40,9,1),
 F4c=(.3,36,10,5),AFz=(.4,29,4,3),AF7=(.2,10,9,8),Cz=(.3,25,6,4),AF4=(.2,11,10,6),C1=(.1,11,2,1),P6=(.5,18,6,1))
names=[L.RENAME.get(c,c) for c in T.names.iloc[-1][:63]]
bands=[v[:2] for v in TUP.values()];ci=[names.index(k.rstrip("c") if k=="F4c" else k) for k in TUP]
u=sorted(set(ci));t0=time.time();out=np.empty((94,len(bands),14,10))
q=np.empty((94,63,3))
for i,s,x in L.recordings(F,T):
    n=len(x);m=60000;cuts=[]
    for N in (n,m):
        k=[int(round(N*f)) for f in (1,.9,.66,.5)]
        cuts+=[(a,a) for a in k]+[(N,a) for a in k[1:]]
    r=L.reflections(x[:,u],bands,cuts)
    for j in range(len(bands)): out[i,j]=r[j,:,u.index(ci[j])]
    q[i]=np.c_[x.std(0),np.abs(x-np.median(x,0)).max(0),(np.diff(x,axis=0)==0).mean(0)]
    if i%20==0: print(i,time.time()-t0,flush=True)
np.savez(os.environ["TMPDIR"]+"/fix.npz",out=out,q=q,names=names,keys=list(TUP),tup=np.array(list(TUP.values())))
print(time.time()-t0)
E
time $TMPDIR/v/bin/python $TMPDIR/fix.py
```

```
0 12.289958238601685
20 46.40654134750366
40 70.61820602416992
60 92.24771547317505
80 114.16779136657715
127.87112426757812

real	2m13.333s
user	6m33.782s
sys	0m29.866s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/an.py <<'E'
import sys,os,numpy as np,pandas as pd;sys.path.insert(0,"entries/jamshidi-2025")
import leapd as L
T=pd.read_pickle(os.environ["TMPDIR"]+"/table.pkl");z=np.load(os.environ["TMPDIR"]+"/fix.npz");K=z["out"];q=z["q"];names=list(z["names"])
dec=np.where(T.deceased)[0];liv=np.where(~T.deceased)[0]
g=np.random.default_rng(1);D=[g.choice(liv,22,replace=False) for _ in range(200)]
i4=np.r_[np.ones(22),np.zeros(22)]>0
print("LOO median [2.5,97.5] acc / auc, 200 draws; full, 120s; own mean")
for j,k in enumerate(z["keys"]):
    n,m=z["tup"][j][2:].astype(int);r=[]
    for cut in (0,7):
      for om in (0,1):
        X=L.vectors(K[:,j,cut],n,bool(om));a=[];u=[]
        for l in D:
            s=L.loo_index(X[dec],X[l],X[dec],X[l])[:,m];a.append(((s>=.5)==i4).mean()*100);u.append(L.auc(s[:22],s[22:]))
        r.append("%.1f[%.0f,%.0f]/%.2f"%(np.median(a),*np.percentile(a,[2.5,97.5]),np.median(u)))
    print(k,z["tup"][j],r)
print("AUC date dec earlier:",L.auc(-T.date[dec].astype('int64'),-T.date[liv].astype('int64')))
# quality
print("sd per channel median:",dict(zip(names,np.median(q[:,:,0],0).round(0))))
bad=np.argwhere(q[:,:,0]>500);print(len(bad),"sd>500");bad=np.argwhere(q[:,:,0]<.5);print(len(bad),"flat",[(T.index[a],names[b]) for a,b in bad][:20]);print("const frac>.2",(q[:,:,2]>.2).sum(), "max",q[:,:,1].max())
E
time $TMPDIR/v/bin/python $TMPDIR/an.py
```

```
Exit code 1
LOO median [2.5,97.5] acc / auc, 200 draws; full, 120s; own mean
CP4 [ 0.1 79.  10.   1. ] ['47.7[32,57]/0.40', '47.7[32,57]/0.40', '52.3[34,61]/0.45', '52.3[34,61]/0.45']
PO4 [ 0.1 17.   3.   1. ] ['56.8[32,68]/0.52', '56.8[32,68]/0.52', '56.8[43,68]/0.55', '56.8[43,68]/0.55']
FCz [ 0.1 33.   7.   1. ] ['50.0[20,61]/0.45', '50.0[20,61]/0.45', '50.0[25,61]/0.44', '50.0[25,61]/0.44']
P2 [ 0.1 84.   5.   1. ] ['54.5[32,70]/0.54', '54.5[32,70]/0.54', '50.0[25,64]/0.46', '50.0[25,64]/0.46']
P5 [ 0.2 61.   9.   1. ] ['47.7[20,66]/0.48', '47.7[20,66]/0.48', '50.0[20,66]/0.50', '50.0[20,66]/0.50']
CP2 [ 0.1 44.   9.   4. ] ['47.7[36,64]/0.47', '47.7[36,64]/0.47', '47.7[32,59]/0.45', '47.7[32,59]/0.45']
FC5 [0.1 6.  3.  2. ] ['40.9[23,55]/0.35', '47.7[25,66]/0.50', '43.2[20,55]/0.38', '36.4[18,57]/0.34']
F4 [ 0.3 40.   9.   1. ] ['63.6[39,73]/0.65', '63.6[39,73]/0.65', '62.5[32,70]/0.65', '62.5[32,70]/0.65']
F4c [ 0.3 36.  10.   5. ] ['50.0[36,61]/0.46', '50.0[36,61]/0.46', '40.9[27,57]/0.39', '40.9[27,57]/0.39']
AFz [ 0.4 29.   4.   3. ] ['52.3[39,61]/0.51', '56.8[34,80]/0.57', '47.7[27,64]/0.47', '43.2[23,64]/0.40']
AF7 [ 0.2 10.   9.   8. ] ['70.5[48,86]/0.78', '54.5[34,73]/0.57', '63.6[43,86]/0.72', '61.4[39,82]/0.68']
Cz [ 0.3 25.   6.   4. ] ['45.5[27,57]/0.42', '50.0[39,64]/0.49', '47.7[34,64]/0.46', '52.3[39,66]/0.51']
AF4 [ 0.2 11.  10.   6. ] ['54.5[41,75]/0.56', '52.3[39,75]/0.53', '50.0[39,71]/0.50', '47.7[32,70]/0.39']
Traceback (most recent call last):
  File "/tmp/claude-1001/an.py", line 14, in <module>
    s=L.loo_index(X[dec],X[l],X[dec],X[l])[:,m];a.append(((s>=.5)==i4).mean()*100);u.append(L.auc(s[:22],s[22:]))
      ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
ZeroDivisionError: division by zero
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q.py <<'E'
import sys,os,numpy as np,pandas as pd;sys.path.insert(0,"entries/jamshidi-2025")
import leapd as L
T=pd.read_pickle(os.environ["TMPDIR"]+"/table.pkl");z=np.load(os.environ["TMPDIR"]+"/fix.npz");K=z["out"];q=z["q"];names=list(z["names"])
for j,k in enumerate(z["keys"]):
    bad=[(T.index[i],int(c)) for i in range(94) for c in range(14) if not np.isfinite(K[i,j,c]).all()]
    if bad: print(k,bad[:6],len(bad))
sd=q[:,:,0]
print("sd median by ch",dict(zip(names,np.median(sd,0).round(0))))
f=np.argwhere(sd<.5);print("flat",[(T.index[a],names[b],T.survival_status.iloc[a]) for a,b in f])
f=np.argwhere(q[:,:,2]>.2);print("const>.2",[(T.index[a],names[b],round(q[a,b,2],2)) for a,b in f][:30],len(f))
f=np.argwhere(sd>1000);print("sd>1000",len(f),[(T.index[a],names[b],int(sd[a,b])) for a,b in f][:30])
print("max abs dev",np.percentile(q[:,:,1],[50,90,99,100]))
d=T.date.astype('int64').values;D=T.deceased.values
print("AUC earlier date, dec:",L.auc(-d[D],-d[~D]))
E
$TMPDIR/v/bin/python $TMPDIR/q.py
```

```
sd median by ch {np.str_('Fp1'): np.float64(75.0), np.str_('Fz'): np.float64(27.0), np.str_('F3'): np.float64(32.0), np.str_('F7'): np.float64(39.0), np.str_('FT9'): np.float64(22.0), np.str_('FC5'): np.float64(32.0), np.str_('FC1'): np.float64(24.0), np.str_('C3'): np.float64(23.0), np.str_('T7'): np.float64(30.0), np.str_('TP9'): np.float64(29.0), np.str_('CP5'): np.float64(23.0), np.str_('CP1'): np.float64(16.0), np.str_('P3'): np.float64(14.0), np.str_('P7'): np.float64(18.0), np.str_('O1'): np.float64(19.0), np.str_('Oz'): np.float64(17.0), np.str_('O2'): np.float64(18.0), np.str_('P4'): np.float64(16.0), np.str_('P8'): np.float64(18.0), np.str_('TP10'): np.float64(30.0), np.str_('CP6'): np.float64(20.0), np.str_('CP2'): np.float64(18.0), np.str_('Cz'): np.float64(19.0), np.str_('C4'): np.float64(23.0), np.str_('T8'): np.float64(29.0), np.str_('FT10'): np.float64(35.0), np.str_('FC6'): np.float64(30.0), np.str_('FC2'): np.float64(24.0), np.str_('F4'): np.float64(31.0), np.str_('F8'): np.float64(38.0), np.str_('Fp2'): np.float64(66.0), np.str_('AF7'): np.float64(62.0), np.str_('AF3'): np.float64(42.0), np.str_('AFz'): np.float64(40.0), np.str_('F1'): np.float64(28.0), np.str_('F5'): np.float64(39.0), np.str_('FT7'): np.float64(34.0), np.str_('FC3'): np.float64(26.0), np.str_('C1'): np.float64(20.0), np.str_('C5'): np.float64(25.0), np.str_('TP7'): np.float64(26.0), np.str_('CP3'): np.float64(19.0), np.str_('P1'): np.float64(5.0), np.str_('P5'): np.float64(17.0), np.str_('PO7'): np.float64(19.0), np.str_('PO3'): np.float64(22.0), np.str_('POz'): np.float64(12.0), np.str_('PO4'): np.float64(23.0), np.str_('PO8'): np.float64(19.0), np.str_('P6'): np.float64(17.0), np.str_('P2'): np.float64(8.0), np.str_('CPz'): np.float64(17.0), np.str_('CP4'): np.float64(18.0), np.str_('TP8'): np.float64(22.0), np.str_('C6'): np.float64(25.0), np.str_('C2'): np.float64(21.0), np.str_('FC4'): np.float64(27.0), np.str_('FT8'): np.float64(33.0), np.str_('F6'): np.float64(35.0), np.st
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch3.py <<'E'
p="entries/jamshidi-2025/leapd.py";s=open(p).read()
s=s.replace('''            out[i, q] = d1[q] / (d1[q] + d2[q])
    for i in range(nl)''','''            out[i, q] = d1[q] / (d1[q] + d2[q])
    for i in range(nl)''')
s=s.replace('''        for n in range(2, p + 1):
            X = vectors(K[b], n, own_mean)''','''        for n in range(3 if own_mean else 2, p + 1):
            X = vectors(K[b], n, own_mean)''')
s=s.replace('''                for m in range(1, n):
                    c = 0''','''                # own means take one dimension away, so the last distance would be rounding error
                for m in range(1, n - 1 if own_mean else n):
                    c = 0''')
s=s.replace('@nb.njit(cache=False)\ndef loo_index','@nb.njit(error_model="numpy", cache=False)\ndef loo_index').replace('@nb.njit(cache=False)\ndef test_index','@nb.njit(error_model="numpy", cache=False)\ndef test_index')
s=s.replace('''@nb.njit(cache=False)
def lpc(''','''def welch_power(x):
    """Welch spectrum (Hann, 20 s segments, 0.05 Hz bins) of x (time, channels) and its bins."""
    f, P = welch(x, FS, nperseg=10000, axis=0)
    return f, P


def spectral_weights(bands, f):
    """Power gain of the filter applied both ways, (bands, bins)."""
    return np.stack([np.abs(sosfreqz(make_sos(b)[0], worN=f, fs=FS)[1]) ** 4 for b in bands])


def spectral_reflections(P, W, f, p=MAX_ORDER):
    """Approximate reflection coefficients (bands, channels, p) without filtering: the
    autocorrelation of the filtered signal is taken from its Welch spectrum times the filter's gain,
    and the Levinson recursion gives the coefficients. For stationary signals and long recordings
    Burg's method gives the same. Used only for the wide search grid."""
    cos = np.cos(2 * np.pi * f[:, None] / FS * np.arange(p + 1))
    R = (W @ (P[:, :, None] * cos[:, None, :]).reshape(len(f), -1)).reshape(len(W), -1, p + 1)
    R /= R[..., :1]
    k = np.empty(R.shape[:-1] + (p,))
    a = np.zeros(R.shape[:-1] + (p + 1,))
    a[..., 0] = 1
    e = np.ones(R.shape[:-1])
    for m in range(1, p + 1):
        r = -(a[..., :m] * R[..., m:0:-1]).sum(-1) / e
        a[..., :m + 1] = a[..., :m + 1] + r[..., None] * a[..., m::-1]
        e = e * (1 - r * r)
        k[..., m - 1] = r
    return k


@nb.njit(cache=False)
def lpc(''').replace("from scipy.signal import butter, sosfilt_zi","from scipy.signal import butter, sosfilt_zi, sosfreqz, welch")
open(p,"w").write(s)
E
python $TMPDIR/patch3.py
cat > $TMPDIR/sub.py <<'E'
import sys,os,time,numpy as np,pandas as pd;sys.path.insert(0,"entries/jamshidi-2025")
import leapd as L
P=os.environ["TMPDIR"];F=L.list_files();T=pd.read_pickle(P+"/table.pkl")
names=[L.RENAME.get(c,c) for c in T.names.iloc[-1][:63]];keep=[i for i,c in enumerate(names) if c not in L.EXCLUDED]
A=L.grid_a()[7::16];B=L.grid_b_extra();g=np.random.default_rng(0);Bs=[B[i] for i in g.choice(len(B),24,replace=False)]
t0=time.time();ka=np.empty((94,len(A),59,10));kb=np.empty((94,24,59,10));ps=np.empty((94,5001,59))
for i,s,x in L.recordings(F,T):
    x=x[:,keep];r=L.reflections(x,A+Bs,[(len(x),)*2])[:,0];ka[i]=r[:len(A)];kb[i]=r[len(A):]
    f,ps[i]=L.welch_power(x)
np.savez(P+"/sub.npz",ka=ka,kb=kb,ps=ps,f=f,A=A,Bs=Bs,ch=[names[i] for i in keep]);print(time.time()-t0)
E
time $TMPDIR/v/bin/python $TMPDIR/sub.py
```

```
129.3868088722229

real	2m11.575s
user	6m18.669s
sys	0m40.670s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import sys,os,time,numpy as np,pandas as pd;sys.path.insert(0,"entries/jamshidi-2025")
import leapd as L
P=os.environ["TMPDIR"];T=pd.read_pickle(P+"/table.pkl");z=np.load(P+"/sub.npz");ka,kb,ps,f=z["ka"],z["kb"],z["ps"],z["f"]
dec=np.where(T.deceased)[0];liv=np.where(~T.deceased)[0]
t=time.time();W=L.spectral_weights([tuple(b) for b in z["Bs"]],f);ks=np.stack([L.spectral_reflections(p,W,f) for p in ps]);print("spec",time.time()-t)
g=np.random.default_rng(1);D=np.stack([g.choice(liv,22,replace=False) for _ in range(5)]);DE=np.repeat(dec[None],5,0)
def run(k,own=False,ch=range(59)): return np.stack([L.search_correct(k[:,:,c].transpose(1,0,2).copy(),DE,D,own) for c in ch],1)
run(kb[:,:1]);t=time.time();cb=run(kb);print("search s per draw-band",(time.time()-t)/5/24)
cs=run(ks);ok=cb>=0
d=(cb-cs)[ok];print("count diff exact-spectral: mean %.2f sd %.2f |d|<=2 %.3f"%(d.mean(),d.std(),(abs(d)<=2).mean()),"corr",np.corrcoef(cb[ok],cs[ok])[0,1])
for j,b in enumerate(z["Bs"]):
    e=[np.corrcoef(np.concatenate([L.lpc(kb[i,j,c],10) for c in range(0,59,6)]),np.concatenate([L.lpc(ks[i,j,c],10) for c in range(0,59,6)]))[0,1] for i in range(0,94,9)]
    print(b,"min r lpc %.4f"%min(e),"max acc exact/spec",cb[:,:,j].max()/44,cs[:,:,j].max()/44)
ca=run(ka)
for nm,c in (("a sub",ca),("b sub",cb),("b spec",cs)):
    m=c.max((2,3,4))/44*100;print(nm,"per draw: median channel best",np.median(m,1).round(1),"lowest",m.min(1).round(1),"n100",(m==100).sum(1),"max",m.max(1).round(1))
E
time $TMPDIR/v/bin/python $TMPDIR/cmp.py
```

```
spec 0.8731083869934082
search s per draw-band 0.04300438364346822
count diff exact-spectral: mean 0.00 sd 3.62 |d|<=2 0.600 corr 0.6186255267453337
[79. 94.] min r lpc 1.0000 max acc exact/spec 0.8409090909090909 0.8409090909090909
[31. 96.] min r lpc 1.0000 max acc exact/spec 0.8181818181818182 0.8181818181818182
[38. 72.] min r lpc 0.9994 max acc exact/spec 0.7954545454545454 0.8636363636363636
[ 1. 18.] min r lpc -0.3128 max acc exact/spec 0.8409090909090909 0.8181818181818182
[ 2. 98.] min r lpc 1.0000 max acc exact/spec 0.8181818181818182 0.7954545454545454
[ 4. 68.] min r lpc 1.0000 max acc exact/spec 0.8181818181818182 0.8409090909090909
[67. 98.] min r lpc 1.0000 max acc exact/spec 0.8181818181818182 0.8636363636363636
[ 9. 78.] min r lpc 1.0000 max acc exact/spec 0.8181818181818182 0.7954545454545454
[39. 89.] min r lpc 1.0000 max acc exact/spec 0.8181818181818182 0.7954545454545454
[16. 98.] min r lpc 1.0000 max acc exact/spec 0.7954545454545454 0.8181818181818182
[14. 86.] min r lpc 1.0000 max acc exact/spec 0.7954545454545454 0.8863636363636364
[33. 44.] min r lpc -0.1356 max acc exact/spec 0.8636363636363636 0.8636363636363636
[ 1. 81.] min r lpc 1.0000 max acc exact/spec 0.7954545454545454 0.8409090909090909
[15. 44.] min r lpc 0.9934 max acc exact/spec 0.8181818181818182 0.8636363636363636
[55. 79.] min r lpc 0.9978 max acc exact/spec 0.8409090909090909 0.8181818181818182
[38. 84.] min r lpc 1.0000 max acc exact/spec 0.8636363636363636 0.8181818181818182
[29. 72.] min r lpc 1.0000 max acc exact/spec 0.8409090909090909 0.7954545454545454
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/patch4.py <<'E'
p="entries/jamshidi-2025/leapd.py";s=open(p).read()
s=s.replace("WIDTH = 32 ","WIDTH = 8 ")
s=s.replace('''def grid_a():''','''@nb.njit(parallel=True, error_model="numpy", cache=False)
def search_fixed(K, dec, liv, own_mean, leave_out=True):
    """search_correct for one deceased group (dec, 1-D) and several living ones (liv, 2-D).

    The same counts, faster, as the deceased planes are computed once. leave_out=False tests every
    subject on planes it helped to build (a variant, not the paper's method)."""
    B, S, p = K.shape
    D, nd, nl = liv.shape[0], dec.size, liv.shape[1]
    out = np.full((D, B, p + 1, p), -1, dtype=np.int16)
    for b in nb.prange(B):
        for n in range(3 if own_mean else 2, p + 1):
            top = n - 1 if own_mean else n
            X = vectors(K[b], n, own_mean)
            Xd = X[dec]
            own = np.empty((nd, n))
            far = np.empty((S, n))
            m0, V0 = _plane(Xd, -1)
            for i in range(S):
                _dist(X[i], m0, V0, far[i])
            for i in range(nd):
                if leave_out:
                    m1, V1 = _plane(Xd, i)
                    _dist(Xd[i], m1, V1, own[i])
                else:
                    _dist(Xd[i], m0, V0, own[i])
            d1 = np.empty(n)
            for d in range(D):
                Xl = X[liv[d]]
                c = np.zeros(n, dtype=np.int16)
                mL, VL = _plane(Xl, -1)
                for i in range(nd):
                    _dist(Xd[i], mL, VL, d1)
                    for m in range(1, top):
                        c[m] += d1[m] / (d1[m] + own[i, m]) >= 0.5
                for i in range(nl):
                    if leave_out:
                        m2, V2 = _plane(Xl, i)
                        _dist(Xl[i], m2, V2, d1)
                    else:
                        _dist(Xl[i], mL, VL, d1)
                    for m in range(1, top):
                        c[m] += d1[m] / (d1[m] + far[liv[d, i], m]) < 0.5
                for m in range(1, top):
                    out[d, b, n, m] = c[m]
    return out


def grid_a():''')
open(p,"w").write(s)
E
python $TMPDIR/patch4.py
cat > $TMPDIR/c2.py <<'E'
import sys,os,time,numpy as np,pandas as pd;sys.path.insert(0,"entries/jamshidi-2025")
import leapd as L
P=os.environ["TMPDIR"];T=pd.read_pickle(P+"/table.pkl");z=np.load(P+"/sub.npz");ka=z["ka"];ch=list(z["ch"])
dec=np.where(T.deceased)[0];liv=np.where(~T.deceased)[0];g=np.random.default_rng(1)
D=np.stack([g.choice(liv,22,replace=False) for _ in range(20)])
G=lambda c:ka[:,:,c].transpose(1,0,2).copy()
L.search_fixed(G(0)[:2],dec,D[:2],False)
a=L.search_fixed(G(5),dec,D[:3],False);b=L.search_correct(G(5),np.repeat(dec[None],3,0),D[:3],False);print("equal",(a==b).all())
t=time.time();r=np.stack([L.search_fixed(G(c),dec,D,False) for c in range(59)],1);print("s per draw-band-59ch",(time.time()-t)/20/30)
t=time.time();rs=np.stack([L.search_fixed(G(c),dec,D[:5],False,False) for c in range(59)],1).max((2,3,4))/44*100;print("resub",time.time()-t,np.median(rs),rs.min(),rs.max())
m=r.max((2,3,4))/44*100;print("median",np.median(m),"lowest med",np.median(m.min(1)))
# null: living only, 22 vs 22 of living
m=[]
for s in range(6):
    q=g.permutation(94);m.append(np.stack([L.search_fixed(G(c),q[:22],q[None,22:44],False) for c in range(59)],1).max((2,3,4))[0]/44*100)
m=np.array(m);print("null median",np.median(m),"lowest",np.median(m.min(1)))
# earliest 22 living
e=np.array(sorted(liv,key=lambda i:T.date.iloc[i])[:22]);r1=np.stack([L.search_fixed(G(c),dec,e[None],False) for c in range(59)],1).max((2,3,4))[0]/44*100;print("earliest",np.median(r1),r1.min(),r1.max())
# positive control O1/Oz vs Fz channel identity
b,n=20,8
for c1,c2 in (("Oz","Fz"),("O1","FCz")):
    X=np.r_[L.vectors(ka[dec,b,ch.index(c1)],n,False),L.vectors(ka[liv[:22],b,ch.index(c2)],n,False)]
    s=L.loo_index(X[:22],X[22:],X[:22],X[22:]);print("control",c1,c2,[(np.r_[s[:22,q]>=.5,s[22:,q]<.5].mean()*100).round(1) for q in range(1,n)])
# synthetic control
from scipy.signal import lfilter
def sim(f0):
    p=np.exp(2j*np.pi*f0/500)*.98;return lfilter([1],np.poly([p,p.conj(),.95]).real,g.standard_normal(20000))
Y=np.stack([sim(10+g.normal()*.5) for _ in range(22)]+[sim(7+g.normal()*.5) for _ in range(22)],1)
X=L.vectors(L.reflections(Y,[(.1,40.)],[(20000,)*2])[0,0],6,False);s=L.loo_index(X[:22],X[22:],X[:22],X[22:]);print("synthetic",np.r_[s[:22,1]>=.5,s[22:,1]<.5].mean())
E
$TMPDIR/v/bin/python $TMPDIR/c2.py &
cat > $TMPDIR/lay.py <<'E'
import sys,os,time,numpy as np,pandas as pd;sys.path.insert(0,"entries/jamshidi-2025")
import leapd as L
from scipy.signal import sosfiltfilt,butter
P=os.environ["TMPDIR"];F=L.list_files();T=pd.read_pickle(P+"/table.pkl")
old=list(T.index[[("PO4" in n) for n in T.names]]);new=list(T.index[8:24]);names=T.names.iloc[0]
R={}
for i,s,x in L.recordings(F,T,old+new):
    y=sosfiltfilt(butter(4,(1,40),"bandpass",fs=500,output="sos"),x[:60000],axis=0);R[s]=np.corrcoef(y.T)
ix=names.index
for a,bs in (("PO4",["P2","P6","PO8","O2","Oz","POz","P8"]),("PO3",["P1","P5","PO7","O1","Oz","POz","P7"]),("FT9",["F7","FT7","T7","TP9","Oz","O1","O2"])):
    print(a,L.RENAME and "old",{b:round(float(np.median([R[s][ix(a),ix(b)] for s in old])),2) for b in bs},"new",{b:round(float(np.median([R[s][ix(a),ix(b)] for s in new])),2) for b in bs})
print("PO3-PO4 r old",np.round([R[s][ix("PO3"),ix("PO4")] for s in old],2),"new",np.round([R[s][ix("PO3"),ix("PO4")] for s in new],2))
E
$TMPDIR/v/bin/python $TMPDIR/lay.py; wait
```

```
Sat Dec 26 10:16:11 UTC 2026
PO4 old {'P2': 0.44, 'P6': 0.7, 'PO8': 0.88, 'O2': 0.96, 'Oz': 0.7, 'POz': 0.7, 'P8': 0.67} new {'P2': 0.27, 'P6': 0.52, 'PO8': 0.8, 'O2': 0.89, 'Oz': 0.85, 'POz': 0.53, 'P8': 0.6}
PO3 old {'P1': 0.38, 'P5': 0.81, 'PO7': 0.86, 'O1': 0.86, 'Oz': 0.73, 'POz': 0.59, 'P7': 0.77} new {'P1': 0.1, 'P5': 0.47, 'PO7': 0.8, 'O1': 0.93, 'Oz': 0.92, 'POz': 0.5, 'P7': 0.52}
FT9 old {'F7': 0.64, 'FT7': 0.72, 'T7': 0.79, 'TP9': 0.66, 'Oz': 0.23, 'O1': 0.19, 'O2': 0.14} new {'F7': 0.03, 'FT7': 0.22, 'T7': 0.31, 'TP9': 0.33, 'Oz': 0.92, 'O1': 0.91, 'O2': 0.86}
PO3-PO4 r old [-0.7   0.39  0.62 -0.43  0.66  0.12  0.53  0.46] new [0.92 1.   0.74 0.75 1.   1.   0.55 0.75 0.94 0.57 1.   1.   0.58 1.
 0.99 0.96]
equal True
s per draw-band-59ch 0.023072774807612103
resub 3.8046913146972656 88.63636363636364 81.81818181818183 100.0
median 77.27272727272727 lowest med 70.45454545454545
null median 77.27272727272727 lowest 69.31818181818181
earliest 77.27272727272727 68.18181818181817 90.9090909090909
control Oz Fz [np.float64(56.8), np.float64(63.6), np.float64(65.9), np.float64(63.6), np.float64(70.5), np.float64(61.4), np.float64(59.1)]
control O1 FCz [np.float64(75.0), np.float64(93.2), np.float64(86.4), np.float64(88.6), np.float64(81.8), np.float64(77.3), np.float64(79.5)]
synthetic 0.7045454545454546
```

**Agent calls Bash**

```bash
python - <<'E'
import nbformat
nb=nbformat.read("entries/fouke-2025/reproduce_fouke_2025.ipynb",4);print(nb.metadata)
for c in nb.cells[:6]+nb.cells[-3:]: print("-----",c.cell_type,c.metadata,"\n",c.source[:1800])
E
grep -n "def \|errors.append\|err(" tools/entry.py | cut -c1-190 | head -130; ls schemas 2>/dev/null; cat questions/README.md 2>/dev/null | head -5
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
----- markdown {} 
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

[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
for u in https://narayanan.lab.uiowa.edu https://narayanan.lab.uiowa.edu/datasets; do curl -sL -m 30 "$u" -o - | sed 's/<[^>]*>/ /g' | grep -v '^\s*$' | tr -s ' ' | grep -i -E "mortal|LEAPD|dataset|death|surviv|openneuro|EEG" | head -30; echo ---; done; curl -sL -m 30 https://narayanan.lab.uiowa.edu/datasets | grep -o 'href="[^"]*"' | grep -iE "bit.ly|zip|openneuro|github|predict|dropbox|drive|box" | head -40
```

**Agent calls Bash**

```bash
cat schemas/attempt*.json | head -400; sed -n 1,80p tools/entry.py
```

Result: the fetched text is not kept.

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
[... 460 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch5.py <<'E'
import os
p="entries/jamshidi-2025/leapd.py";s=open(p).read()
open(os.environ["TMPDIR"]+"/leapd_old.py","w").write(s)
a=s.index('@nb.njit(parallel=True, cache=False)\ndef search_correct');b=s.index('def grid_a():')
s=s[:a]+'''@nb.njit(parallel=True, cache=False)
def all_vectors(K, own_mean):
    """LPC vectors of every order: (bands, subjects, p + 1, p) from K (bands, subjects, p)."""
    B, S, p = K.shape
    X = np.zeros((B, S, p + 1, p))
    for b in nb.prange(B):
        for i in range(S):
            for n in range(2, p + 1):
                X[b, i, n, :n] = lpc(K[b, i], n, own_mean)
    return X


@nb.njit(error_model="numpy", cache=False)
def _search_one(X, dec, liv, own_mean, leave_out, out):
    B, S, P, p = X.shape
    nd, nl = dec.size, liv.size
    best = 0
    for b in range(B):
        for n in range(3 if own_mean else 2, p + 1):
            # own means take one dimension away, so the last distance would be rounding error
            top = n - 1 if own_mean else n
            Xd = np.empty((nd, n))
            Xl = np.empty((nl, n))
            for i in range(nd):
                Xd[i] = X[b, dec[i], n, :n]
            for i in range(nl):
                Xl[i] = X[b, liv[i], n, :n]
            mD, VD = _plane(Xd, -1)
            mL, VL = _plane(Xl, -1)
            toD = np.empty((nd + nl, n))
            toL = np.empty((nd + nl, n))
            bound = np.zeros(n, dtype=np.int64)
            for i in range(nd + nl):
                v = Xd[i] if i < nd else Xl[i - nd]
                _dist(v, mD, VD, toD[i])
                _dist(v, mL, VL, toL[i])
                for m in range(1, top):
                    bound[m] += (toL[i, m] / (toL[i, m] + toD[i, m]) >= 0.5) == (i < nd)
            if not leave_out:
                for m in range(1, top):
                    out[b, n, m] = bound[m]
                continue
            if bound[1:top].max() < best:
                continue
            c = np.zeros(n, dtype=np.int64)
            for i in range(nd + nl):
                if i < nd:
                    m1, V1 = _plane(Xd, i)
                    _dist(Xd[i], m1, V1, toD[i])
                else:
                    m1, V1 = _plane(Xl, i - nd)
                    _dist(Xl[i - nd], m1, V1, toL[i])
                for m in range(1, top):
                    c[m] += (toL[i, m] / (toL[i, m] + toD[i, m]) >= 0.5) == (i < nd)
            for m in range(1, top):
                out[b, n, m] = c[m]
                best = max(best, c[m])


@nb.njit(parallel=True, cache=False)
def search(X, dec, liv, own_mean=False, leave_out=True):
    """Exhaustive search of one channel for the highest leave-one-out accuracy.

    X: all_vectors; dec, liv: subject rows of each draw, (draws, group size). Returns the counts of
    correct subjects, (draws, bands, order, dimension), and -1 for tuples passed over. Leaving a
    subject out of a least-squares plane can only move the plane away from it, so a subject that is
    wrong with planes from all subjects is wrong when left out, and the count with all subjects is an
    upper bound. Tuples whose bound is below the best count so far are passed over; every tuple that
    reaches the best count is evaluated. leave_out=False returns the counts with all subjects (a
    variant, not the paper's method)."""
    B, S, P, p = X.shape
    D = dec.shape[0]
    out = np.full((D, B, P, p), -1, dtype=np.int16)
    for d in nb.prange(D):
        _search_one(X, dec[d], liv[d], own_mean, leave_out, out[d])
    return out


def first_best(counts, bands):
    """The first tuple with the highest count, in the order low cutoff, high cutoff, order,
    dimension (O7), and the number of tuples tied with it."""
    b, n, m = np.unravel_index(np.argmax(counts), counts.shape)
    return (*bands[b], int(n), int(m)), int((counts == counts.max()).sum())


'''+s[b:]
open(p,"w").write(s)
E
python $TMPDIR/patch5.py
cat > $TMPDIR/c3.py <<'E'
import sys,os,time,numpy as np,pandas as pd;sys.path.insert(0,"entries/jamshidi-2025");sys.path.insert(1,os.environ["TMPDIR"])
import leapd as L, leapd_old as O
P=os.environ["TMPDIR"];T=pd.read_pickle(P+"/table.pkl");z=np.load(P+"/sub.npz");ka=z["ka"]
dec=np.where(T.deceased)[0];liv=np.where(~T.deceased)[0];g=np.random.default_rng(1)
D=np.stack([g.choice(liv,22,replace=False) for _ in range(20)]);DE=np.repeat(dec[None],20,0)
G=lambda c:ka[:,:,c].transpose(1,0,2).copy()
L.search(L.all_vectors(G(0)[:2],False),DE[:2],D[:2])
for own in (False,True):
  for c in (5,17,40):
    a=O.search_fixed(G(c),dec,D,own);b=L.search(L.all_vectors(G(c),own),DE,D,own)
    ma,mb=a.max((1,2,3)),b.max((1,2,3));print(own,c,(ma==mb).all(),all((np.argwhere(a[d]==ma[d]).tolist()==np.argwhere(b[d]==mb[d]).tolist()) for d in range(20)),"evaluated",(b>=0).sum()/(a>=0).sum(), "agree",(a[b>=0]==b[b>=0]).all())
t=time.time()
for c in range(59): L.search(L.all_vectors(G(c),False),DE,D)
print("s per draw-band-59ch",(time.time()-t)/20/30)
# real-data controls, searched
DEC=dec[None];LIV=D[:1]
for c1,c2 in ((13,1),(14,57),(0,14)):
    X=L.all_vectors(G(c1),False);Y=L.all_vectors(G(c2),False);X[:,LIV[0]]=Y[:,LIV[0]];print("control",z["ch"][c1],z["ch"][c2],L.search(X,DEC,LIV).max()/44)
E
$TMPDIR/v/bin/python $TMPDIR/c3.py; date -u
```

```
False 5 False False evaluated 0.49807407407407406 agree True
False 17 False False evaluated 0.39366666666666666 agree True
False 40 False False evaluated 0.4057777777777778 agree True
True 5 False False evaluated 0.3799537037037037 agree True
True 17 False False evaluated 0.37287037037037035 agree True
True 40 False False evaluated 0.34685185185185186 agree True
s per draw-band-59ch 0.02257527470588684
control Oz Fz 0.8409090909090909
control O2 F2 0.8409090909090909
control Fp1 O2 0.9090909090909091
Sat Dec 26 10:19:00 UTC 2026
```

**Agent**

The pruned search doesn't match brute force. Checking the bound directly.

**Agent calls Bash**

```bash
cat > $TMPDIR/c4.py <<'E'
import sys,os,time,numpy as np,pandas as pd;sys.path.insert(0,"entries/jamshidi-2025");sys.path.insert(1,os.environ["TMPDIR"])
import leapd as L, leapd_old as O
P=os.environ["TMPDIR"];T=pd.read_pickle(P+"/table.pkl");z=np.load(P+"/sub.npz");ka=z["ka"]
dec=np.where(T.deceased)[0];liv=np.where(~T.deceased)[0];g=np.random.default_rng(1)
D=np.stack([g.choice(liv,22,replace=False) for _ in range(20)]);DE=np.repeat(dec[None],20,0)
K=ka[:,:,5].transpose(1,0,2).copy();X=L.all_vectors(K,False)
a=O.search_fixed(K,dec,D,False);u=L.search(X,DE,D,False,False);uo=O.search_fixed(K,dec,D,False,False)
print("bounds equal",(u==uo).all(),"violations",((a>u)&(u>=0)).sum(),(a>=0).sum())
v=np.argwhere(a>u);print(v[:5]);print("by order",np.bincount(v[:,2]),"by dim",np.bincount(v[:,3]))
d,b,n,m=v[0];Xd=L.vectors(K[b],n,False)[dec]
def r(X,i,skip):
    M=np.delete(X,i,0) if skip else X;mu=M.mean(0);V=np.linalg.svd(M-mu)[2][:m];w=X[i]-mu;return np.linalg.norm(w-V.T@(V@w))
for i in range(22):
    m0,V0=L._plane(Xd,-1);m1,V1=L._plane(Xd,i);o=np.empty(n);q=np.empty(n);L._dist(Xd[i],m0,V0,o);L._dist(Xd[i],m1,V1,q)
    if i<5 or q[m]<o[m]: print(i,"in %.5g %.5g  loo %.5g %.5g"%(o[m],r(Xd,i,0),q[m],r(Xd,i,1)))
print(np.linalg.svd(Xd-Xd.mean(0))[1])
E
$TMPDIR/v/bin/python $TMPDIR/c4.py
```

```
bounds equal True violations 142 27000
[[ 0 12  8  7]
 [ 0 18 10  8]
 [ 0 18 10  9]
 [ 0 24  9  6]
 [ 0 24  9  7]]
by order [ 0  0  0  0  0  0  0  0 18 61 63] by dim [ 0  0  0  0  0  0 20 55 39 28]
0 in 5.3736e-11 8.6866e-11  loo 1.6408e-11 1.1113e-10
1 in 1.5711e-11 3.2331e-11  loo 1.0934e-10 6.0266e-11
2 in 6.4149e-11 6.609e-12  loo 3.903e-11 1.047e-11
3 in 1.9841e-10 6.6739e-13  loo 2.51e-10 9.318e-13
4 in 4.7956e-11 2.5837e-11  loo 3.5323e-11 4.0607e-11
7 in 1.6662e-10 3.339e-11  loo 2.3559e-11 4.3841e-11
9 in 5.4586e-11 2.207e-11  loo 1.8371e-11 3.5457e-11
11 in 1.1419e-10 1.175e-12  loo 1.0065e-10 2.1052e-12
16 in 1.0186e-10 2.2463e-11  loo 7.5316e-12 2.9454e-11
18 in 2.5051e-10 5.1655e-12  loo 8.5254e-12 1.4226e-11
19 in 6.8267e-11 2.6891e-11  loo 4.6537e-11 3.2689e-11
[4.50861358e-01 3.10140666e-02 1.10846834e-04 2.28202355e-05
 6.88505907e-08 2.90796486e-08 7.41286079e-10 1.55393691e-10]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch6.py <<'E'
p="entries/jamshidi-2025/leapd.py";s=open(p).read()
a=s.index('@nb.njit(cache=False)\ndef _plane');b=s.index('@nb.njit(cache=False)\ndef _dist')
s=s[:a]+'''@nb.njit(cache=False)
def _plane(X, skip):
    """Mean and principal directions (columns, strongest first) of the rows of X, one left out.

    By SVD of the centred data, as in Supplementary Data 3. The eigenvectors of the cross-product
    matrix are not accurate enough here: in narrow low bands the singular values span ten orders of
    magnitude."""
    N, n = X.shape
    rows = N if skip < 0 else N - 1
    Y = np.empty((rows, n))
    r = 0
    for i in range(N):
        if i != skip:
            Y[r] = X[i]
            r += 1
    mu = np.zeros(n)
    for i in range(rows):
        for a in range(n):
            mu[a] += Y[i, a]
    mu /= rows
    for i in range(rows):
        for a in range(n):
            Y[i, a] -= mu[a]
    Vt = np.linalg.svd(Y, full_matrices=False)[2]
    return mu, np.ascontiguousarray(Vt.T)


'''+s[b:]
s=s.replace("Principal directions are the eigenvectors of the\n  centred cross-product matrix, which are the right singular vectors of the centred data.","Principal directions come from the SVD of\n  the centred vectors, as in Supplementary Data 3.")
a=s.index('            if bound[1:top].max() < best:');b=s.index('@nb.njit(parallel=True, cache=False)\ndef search(')
s=s[:a]+'''            # bound[m] falls by one for each subject that is right with all subjects, wrong left out
            if bound[1:top].max() < best:
                continue
            done = True
            for i in range(nd + nl):
                use = False
                for m in range(1, top):
                    if bound[m] >= best:
                        use |= (toL[i, m] / (toL[i, m] + toD[i, m]) >= 0.5) == (i < nd)
                if not use:
                    continue
                if i < nd:
                    m1, V1 = _plane(Xd, i)
                    _dist(Xd[i], m1, V1, new)
                else:
                    m1, V1 = _plane(Xl, i - nd)
                    _dist(Xl[i - nd], m1, V1, new)
                alive = False
                for m in range(1, top):
                    was = (toL[i, m] / (toL[i, m] + toD[i, m]) >= 0.5) == (i < nd)
                    if i < nd:
                        now = toL[i, m] / (toL[i, m] + new[m]) >= 0.5
                    else:
                        now = not (new[m] / (new[m] + toD[i, m]) >= 0.5)
                    if was and not now:
                        bound[m] -= 1
                    alive |= bound[m] >= best
                if not alive:
                    done = False
                    break
            if done:
                for m in range(1, top):
                    if bound[m] >= best:
                        out[b, n, m] = bound[m]
                best = max(best, bound[1:top].max())


'''+s[b:]
s=s.replace("    best = 0\n    for b in range(B):","    best = 0\n    new = np.empty(p)\n    for b in range(B):")
open(p,"w").write(s)
E
python $TMPDIR/patch6.py
python - <<'E'
import os
P=os.environ["TMPDIR"];s=open(P+"/leapd_old.py").read();n=open("entries/jamshidi-2025/leapd.py").read()
a=s.index('@nb.njit(cache=False)\ndef _plane');b=s.index('@nb.njit(cache=False)\ndef _dist')
a2=n.index('@nb.njit(cache=False)\ndef _plane');b2=n.index('@nb.njit(cache=False)\ndef _dist')
open(P+"/leapd_old.py","w").write(s[:a]+n[a2:b2]+s[b:])
E
$TMPDIR/v/bin/python $TMPDIR/c4.py; OPENBLAS_NUM_THREADS=1 $TMPDIR/v/bin/python $TMPDIR/c3.py
```

```
bounds equal True violations 0 27000
[]
by order [] by dim []
Traceback (most recent call last):
  File "/tmp/claude-1001/c4.py", line 10, in <module>
    d,b,n,m=v[0];Xd=L.vectors(K[b],n,False)[dec]
            ~^^^
IndexError: index 0 is out of bounds for axis 0 with size 0
False 5 True True evaluated 0.009888888888888888 agree True
False 17 True True evaluated 0.007814814814814814 agree True
False 40 True True evaluated 0.010444444444444444 agree True
True 5 True True evaluated 0.010138888888888888 agree True
True 17 True True evaluated 0.00875 agree True
True 40 True True evaluated 0.012361111111111111 agree True
s per draw-band-59ch 0.0171938435236613
control Oz Fz 0.8409090909090909
control O2 F2 0.8409090909090909
control Fp1 O2 0.8636363636363636
```

**Agent**

Exact now: same maxima and same tied tuples as brute force, with no bound violations. Processing candidates in descending bound order should make it faster still.

**Agent calls Bash**

```bash
cat > $TMPDIR/patch7.py <<'E'
p="entries/jamshidi-2025/leapd.py";s=open(p).read()
a=s.index('@nb.njit(error_model="numpy", cache=False)\ndef _search_one');b=s.index('@nb.njit(parallel=True, cache=False)\ndef search(')
s=s[:a]+'''@nb.njit(error_model="numpy", cache=False)
def _all_in(Xd, Xl, top, toD, toL, bound):
    """Distances of every subject to both planes, and the correct counts, with nobody left out."""
    nd, nl, n = Xd.shape[0], Xl.shape[0], Xd.shape[1]
    mD, VD = _plane(Xd, -1)
    mL, VL = _plane(Xl, -1)
    bound[:] = 0
    for i in range(nd + nl):
        v = Xd[i] if i < nd else Xl[i - nd]
        _dist(v, mD, VD, toD[i])
        _dist(v, mL, VL, toL[i])
        for m in range(1, top):
            bound[m] += (toL[i, m] / (toL[i, m] + toD[i, m]) >= 0.5) == (i < nd)


@nb.njit(cache=False)
def _take(X, rows, n):
    out = np.empty((rows.size, n))
    for i in range(rows.size):
        out[i] = X[rows[i], n, :n]
    return out


@nb.njit(error_model="numpy", cache=False)
def _search_one(X, dec, liv, own_mean, leave_out, out):
    B, S, P, p = X.shape
    nd, nl = dec.size, liv.size
    lo = 3 if own_mean else 2
    less = 1 if own_mean else 0  # own means take one dimension away: its distance is rounding error
    toD = np.empty((nd + nl, p))
    toL = np.empty((nd + nl, p))
    new = np.empty(p)
    allin = np.zeros((B, P, p), dtype=np.int16)
    peak = np.full(B * P, -1, dtype=np.int64)
    for b in range(B):
        for n in range(lo, P):
            _all_in(_take(X[b], dec, n), _take(X[b], liv, n), n - less, toD, toL, allin[b, n])
            peak[b * P + n] = allin[b, n].max()
            if not leave_out:
                out[b, n, 1:n - less] = allin[b, n, 1:n - less]
    if not leave_out:
        return
    best = 0
    for j in np.argsort(-peak):
        if peak[j] < best:
            break
        b, n = j // P, j % P
        top = n - less
        Xd, Xl = _take(X[b], dec, n), _take(X[b], liv, n)
        bound = np.zeros(p, dtype=np.int16)
        _all_in(Xd, Xl, top, toD, toL, bound)
        # bound[m] falls by one for each subject that is right with nobody left out, wrong left out
        alive = True
        for i in range(nd + nl):
            use = False
            for m in range(1, top):
                if bound[m] >= best:
                    use |= (toL[i, m] / (toL[i, m] + toD[i, m]) >= 0.5) == (i < nd)
            if not use:
                continue
            if i < nd:
                m1, V1 = _plane(Xd, i)
                _dist(Xd[i], m1, V1, new[:n])
            else:
                m1, V1 = _plane(Xl, i - nd)
                _dist(Xl[i - nd], m1, V1, new[:n])
            alive = False
            for m in range(1, top):
                was = (toL[i, m] / (toL[i, m] + toD[i, m]) >= 0.5) == (i < nd)
                if i < nd:
                    now = toL[i, m] / (toL[i, m] + new[m]) >= 0.5
                else:
                    now = not (new[m] / (new[m] + toD[i, m]) >= 0.5)
                if was and not now:
                    bound[m] -= 1
                alive |= bound[m] >= best
            if not alive:
                break
        if alive:
            for m in range(1, top):
                if bound[m] >= best:
                    out[b, n, m] = bound[m]
                    best = max(best, int(bound[m]))


'''+s[b:]
s=s.replace("peak[j] < best","peak[j] < best")
s=s.replace("upper bound. Tuples whose bound is below the best count so far are passed over; every tuple that\n    reaches the best count is evaluated.","upper bound. Tuples are taken from the highest bound down, and those that cannot reach the best\n    count so far are passed over, so every tuple that reaches the final best count is evaluated.")
open(p,"w").write(s)
E
python $TMPDIR/patch7.py; OPENBLAS_NUM_THREADS=1 timeout 200 $TMPDIR/v/bin/python $TMPDIR/c3.py
```

```
False 5 True True evaluated 0.00837037037037037 agree True
False 17 True True evaluated 0.005148148148148148 agree True
False 40 True True evaluated 0.006814814814814815 agree True
True 5 True True evaluated 0.007361111111111111 agree True
True 17 True True evaluated 0.006712962962962963 agree True
True 40 True True evaluated 0.007222222222222222 agree True
s per draw-band-59ch 0.01713897466659546
control Oz Fz 0.8409090909090909
control O2 F2 0.8409090909090909
control Fp1 O2 0.8636363636363636
```

**Agent**

The time is now nearly all LAPACK SVDs of tiny matrices, at about 60 µs each. I'll try a one-sided Jacobi SVD, which is accurate for badly scaled data, and check it against LAPACK.

**Agent calls Bash**

```bash
cat > $TMPDIR/patch8.py <<'E'
p="entries/jamshidi-2025/leapd.py";s=open(p).read()
s=s.replace('''@nb.njit(cache=False)
def _plane(X, skip):''','''@nb.njit(fastmath={"contract", "reassoc", "nsz"}, error_model="numpy", cache=False)
def _right_vectors(A):
    """Right singular vectors (rows, strongest first) of the matrix whose columns are the rows of A
    (overwritten), by one-sided Jacobi rotations. The same result as np.linalg.svd, faster for
    matrices this small, and accurate when the columns have very different sizes."""
    n, N = A.shape
    V = np.eye(n)
    for sweep in range(40):
        rotated = False
        for i in range(n - 1):
            for j in range(i + 1, n):
                x = y = z = 0.0
                for k in range(N):
                    x += A[i, k] * A[i, k]
                    y += A[j, k] * A[j, k]
                    z += A[i, k] * A[j, k]
                if y > x or abs(z) > 1e-15 * np.sqrt(x * y):
                    if abs(z) > 1e-15 * np.sqrt(x * y):
                        t = (y - x) / (2 * z)
                        t = (1.0 if t >= 0 else -1.0) / (abs(t) + np.sqrt(1 + t * t))
                        c = 1 / np.sqrt(1 + t * t)
                        q = c * t
                        rotated = True
                    else:
                        c, q = 1.0, 0.0
                    # keep the stronger row first
                    if x - (t * z if q != 0.0 else 0.0) < y + (t * z if q != 0.0 else 0.0):
                        for k in range(N):
                            u, v = A[i, k], A[j, k]
                            A[i, k], A[j, k] = q * u + c * v, c * u - q * v
                        for k in range(n):
                            u, v = V[i, k], V[j, k]
                            V[i, k], V[j, k] = q * u + c * v, c * u - q * v
                    else:
                        for k in range(N):
                            u, v = A[i, k], A[j, k]
                            A[i, k], A[j, k] = c * u - q * v, q * u + c * v
                        for k in range(n):
                            u, v = V[i, k], V[j, k]
                            V[i, k], V[j, k] = c * u - q * v, q * u + c * v
        if not rotated:
            break
    return V


@nb.njit(cache=False)
def _plane(X, skip):''')
a=s.index("    Y = np.empty((rows, n))\n    r = 0");b=s.index('@nb.njit(cache=False)\ndef _dist')
s=s[:a]+'''    A = np.empty((n, rows))
    mu = np.zeros(n)
    r = 0
    for i in range(N):
        if i != skip:
            for a in range(n):
                A[a, r] = X[i, a]
                mu[a] += X[i, a]
            r += 1
    mu /= rows
    for a in range(n):
        for i in range(rows):
            A[a, i] -= mu[a]
    return mu, np.ascontiguousarray(_right_vectors(A).T)


'''+s[b:]
open(p,"w").write(s)
E
cp entries/jamshidi-2025/leapd.py $TMPDIR/leapd_lapack.py; python $TMPDIR/patch8.py
cat > $TMPDIR/c5.py <<'E'
import sys,os,time,numpy as np;sys.path.insert(0,"entries/jamshidi-2025");sys.path.insert(1,os.environ["TMPDIR"])
import leapd as L, leapd_lapack as O
P=os.environ["TMPDIR"];z=np.load(P+"/sub.npz");ka=z["ka"];g=np.random.default_rng(3);d=[];fl=tot=0;so=[]
for _ in range(400):
    b,c,n=g.integers(30),g.integers(59),g.integers(2,11);q=g.permutation(94);X=L.vectors(ka[:,b,c],n,bool(g.integers(2)) and n>2)
    A,B=X[q[:22]],X[q[22:44]];i1=L.loo_index(A,B,A,B)[:,1:n-1 or None];i2=O.loo_index(A,B,A,B)[:,1:n-1 or None]
    d.append(np.nanmax(abs(i1-i2),initial=0));fl+=((i1>=.5)!=(i2>=.5)).sum();tot+=i1.size
print("index diff pct",np.percentile(d,[50,90,99,100]),"flips",fl,tot)
X=L.vectors(ka[:22,3,5],10,False)
for M in (L,O):
    M._plane(X,-1);t=time.time()
    for _ in range(20000):M._plane(X,-1)
    print((time.time()-t)/2e4*1e6,"us")
E
$TMPDIR/v/bin/python $TMPDIR/c5.py; OPENBLAS_NUM_THREADS=1 timeout 200 $TMPDIR/v/bin/python $TMPDIR/c3.py
```

```
index diff pct [1.67693637e-12 1.31091483e-08 1.67063508e-04 9.32371511e-04] flips 0 67188
9.41089391708374 us
13.361775875091553 us
False 5 True True evaluated 0.00837037037037037 agree True
False 17 True True evaluated 0.005148148148148148 agree True
False 40 True True evaluated 0.006814814814814815 agree True
True 5 True True evaluated 0.007361111111111111 agree True
True 17 True True evaluated 0.006712962962962963 agree True
True 40 True True evaluated 0.007222222222222222 agree True
s per draw-band-59ch 0.008693098227183024
control Oz Fz 0.8409090909090909
control O2 F2 0.8409090909090909
control Fp1 O2 0.8636363636363636
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch9.py <<'E'
p="entries/jamshidi-2025/leapd.py";s=open(p).read()
def R(a,b,c=1):
    global s
    assert s.count(a)==c,(a,s.count(a)); s=s.replace(a,b)
R('def _all_in(Xd, Xl, top, toD, toL, bound):\n    """Distances of every subject to both planes, and the correct counts, with nobody left out."""','def _all_in(Xd, Xl, top, toD, toL, bound, have_D):\n    """Distances of every subject to both planes, and the correct counts, with nobody left out.\n    have_D: toD is filled already."""')
R('''    mD, VD = _plane(Xd, -1)
    mL, VL = _plane(Xl, -1)
    bound[:] = 0''','''    if not have_D:
        mD, VD = _plane(Xd, -1)
        for i in range(nd + nl):
            _dist(Xd[i] if i < nd else Xl[i - nd], mD, VD, toD[i])
    mL, VL = _plane(Xl, -1)
    bound[:] = 0''')
R('''        _dist(v, mD, VD, toD[i])
        _dist(v, mL, VL, toL[i])
        for m in range(1, top):
            bound[m] += ''','''        _dist(v, mL, VL, toL[i])
        for m in range(1, top):
            bound[m] += ''')
R('def _search_one(X, dec, liv, own_mean, leave_out, out):','def _search_one(X, dec, liv, own_mean, leave_out, D_all, out):')
R('''            _all_in(_take(X[b], dec, n), _take(X[b], liv, n), n - less, toD, toL, allin[b, n])
''','''            if D_all.shape[0]:
                for i in range(nd):
                    toD[i] = D_all[b, n, dec[i]]
                for i in range(nl):
                    toD[nd + i] = D_all[b, n, liv[i]]
            _all_in(_take(X[b], dec, n), _take(X[b], liv, n), n - less, toD, toL, allin[b, n],
                    D_all.shape[0] > 0)
''')
R("_all_in(Xd, Xl, top, toD, toL, bound)\n","_all_in(Xd, Xl, top, toD, toL, bound, False)\n")
R('''    out = np.full((D, B, P, p), -1, dtype=np.int16)
    for d in nb.prange(D):
        _search_one(X, dec[d], liv[d], own_mean, leave_out, out[d])
''','''    out = np.full((D, B, P, p), -1, dtype=np.int16)
    # one deceased group in every draw: the distances to its plane are computed once
    same = D > 1
    for d in range(1, D):
        same = same and (dec[d] == dec[0]).all()
    D_all = np.zeros((B if same else 0, P, S, p))
    for b in nb.prange(D_all.shape[0]):
        for n in range(2, P):
            mu, V = _plane(_take(X[b], dec[0], n), -1)
            for i in range(S):
                _dist(X[b, i, n, :n], mu, V, D_all[b, n, i])
    for d in nb.prange(D):
        _search_one(X, dec[d], liv[d], own_mean, leave_out, D_all, out[d])
''')
open(p,"w").write(s)
E
python $TMPDIR/patch9.py;  OPENBLAS_NUM_THREADS=1 timeout 200 $TMPDIR/v/bin/python $TMPDIR/c3.py; date -u
```

```
False 5 True True evaluated 0.00837037037037037 agree True
False 17 True True evaluated 0.005148148148148148 agree True
False 40 True True evaluated 0.006814814814814815 agree True
True 5 True True evaluated 0.007361111111111111 agree True
True 17 True True evaluated 0.006712962962962963 agree True
True 40 True True evaluated 0.007222222222222222 agree True
s per draw-band-59ch 0.008156805833180744
control Oz Fz 0.8409090909090909
control O2 F2 0.8409090909090909
control Fp1 O2 0.8636363636363636
Sat Dec 26 10:23:49 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c6.py <<'E'
import sys,os,time,numpy as np,pandas as pd;sys.path.insert(0,"entries/jamshidi-2025")
import leapd as L
P=os.environ["TMPDIR"];T=pd.read_pickle(P+"/table.pkl");z=np.load(P+"/sub.npz");ps,f=z["ps"],z["f"];ch=list(z["ch"])
dec=np.where(T.deceased)[0];liv=np.where(~T.deceased)[0];g=np.random.default_rng(1)
D=np.stack([g.choice(liv,22,replace=False) for _ in range(20)]);DE=np.repeat(dec[None],20,0)
B=L.grid_b_extra();t=time.time();W=L.spectral_weights(B,f);print("W",time.time()-t)
L.search(L.all_vectors(L.spectral_reflections(ps[0][:,:1],W[:2],f).repeat(94,1)+np.random.rand(2,94,10)*1e-3,False),DE[:2],D[:2])
for c in map(ch.index,("C3","P5","AF7")):
    t=time.time();K=L.spectral_reflections(ps[:,:,c].T,W,f);t1=time.time();X=L.all_vectors(K,False);t2=time.time();o=L.search(X,DE,D);t3=time.time()
    m=o.max((1,2,3))/44*100;print(ch[c],"times",t1-t,t2-t1,t3-t2,"best",np.median(m),m.min(),m.max())
E
OPENBLAS_NUM_THREADS=2 $TMPDIR/v/bin/python $TMPDIR/c6.py
```

```
W 8.368559122085571
C3 times 0.5841214656829834 0.14893484115600586 3.359632730484009 best 84.0909090909091 81.81818181818183 88.63636363636364
P5 times 0.5572056770324707 0.19185972213745117 3.5222079753875732 best 86.36363636363636 81.81818181818183 90.9090909090909
AF7 times 0.57708740234375 0.1722707748413086 3.3972864151000977 best 86.36363636363636 81.81818181818183 90.9090909090909
```

**Agent calls Bash**

```bash
cat >> entries/jamshidi-2025/leapd.py <<'E'


# ---------------------------------------------------------------- claims
# Tuples the paper reports: low cutoff (Hz), high cutoff (Hz), LPC order, hyperplane dimension
TOP5 = dict(CP4=(0.1, 79, 10, 1), PO4=(0.1, 17, 3, 1), FCz=(0.1, 33, 7, 1), P2=(0.1, 84, 5, 1),
            P5=(0.2, 61, 9, 1))  # Results, Initial classification and truncation analysis
FIVE = dict(CP2=(0.1, 44, 9, 4), FC5=(0.1, 6, 3, 2), F4=(0.3, 40, 9, 1), PO4=(0.1, 17, 3, 1),
            CP4=(0.1, 79, 10, 1))  # Supplementary Table A2
CORR = dict(C1=(0.1, 11, 2, 1), AFz=(0.4, 29, 4, 3), AF7=(0.2, 10, 9, 8), AF4=(0.2, 11, 10, 6),
            P6=(0.5, 18, 6, 1), F4=(0.3, 36, 10, 5), Cz=(0.3, 25, 6, 4))  # Results, Correlation
FRACTIONS = (1.0, 0.9, 0.66, 0.5)
SEEDS = (0, 1000, 2000, 3000, 4000)


def place_names(names):
    """Names of the first 63 channels by place: Iz, I1, I2 become FT9, PO3, PO4."""
    return [RENAME.get(c, c) for c in names[:63]]


def truncation_cuts(n):
    """Cuts for n samples: the four lengths cut before filtering, then the same cut after it."""
    k = [int(round(n * f)) for f in FRACTIONS]
    return [(a, a) for a in k] + [(n, a) for a in k]


def draw_living(g, living, size, draws):
    """Random groups of living patients, without replacement within a group (O1, reading b)."""
    return np.stack([g.choice(living, size, replace=False) for _ in range(draws)])


def draw_splits(g, deceased, living, draws):
    """Random training sets of 15 deceased and 15 living (O2, reading b)."""
    return (np.stack([g.choice(deceased, 15, replace=False) for _ in range(draws)]),
            np.stack([g.choice(living, 15, replace=False) for _ in range(draws)]))


@nb.njit(parallel=True, cache=False)
def fixed_loo(Xp, Xt, dec, livs, m, mode):
    """Indices (draws, deceased then living) of one tuple's vectors at dimension m.

    Planes come from Xp and the tested vectors from Xt. mode 1: the tested subject is left out of
    the planes (T1, and T3 when Xp is shortened too). mode 2: it is not (T2)."""
    D = livs.shape[0]
    out = np.empty((D, dec.size + livs.shape[1]))
    for d in nb.prange(D):
        l = livs[d]
        if mode == 1:
            out[d] = loo_index(Xp[dec], Xp[l], Xt[dec], Xt[l])[:, m]
        else:
            out[d] = test_index(Xp[dec], Xp[l], np.concatenate((Xt[dec], Xt[l])))[:, m]
    return out


def score(index, n_dec):
    """Accuracy (%) and AUC of each row of indices, the first n_dec columns being deceased."""
    right = np.concatenate([index[:, :n_dec] >= 0.5, index[:, n_dec:] < 0.5], axis=1)
    p, q = index[:, :n_dec, None], index[:, None, n_dec:]
    return right.mean(1) * 100, ((p > q) + 0.5 * (p == q)).mean((1, 2))


def truncation(K, tup, dec, livs, own_mean=False, how="T1", after=False):
    """Accuracy and AUC, (4 lengths, draws). K: (subjects, 8 cuts of truncation_cuts, p)."""
    n, m = int(tup[2]), int(tup[3])
    X = [vectors(np.ascontiguousarray(K[:, c]), n, own_mean) for c in range(8)]
    res = []
    for i in range(4):
        t = X[i + 4 * after]
        res.append(score(fixed_loo(t if how == "T3" else X[0], t, dec, livs, m, 2 if how == "T2" else 1),
                         dec.size))
    return np.array([r[0] for r in res]), np.array([r[1] for r in res])


def comparisons(g, n=10000, living=57, size=7):
    """n random choices of 7 of the 57 living test patients (positions)."""
    return np.argsort(g.random((n, living)), axis=1)[:, :size]


def out_of_sample(vecs, dims, td, tl, dec, liv, picks, odds=False):
    """Test of the five-channel classifier trained on td (deceased) and tl (living).

    vecs: one (subjects, order) array per channel; dims: its dimension. The index is the geometric
    mean of the channels' (Methods), or, with odds, that of the 2020 code. Returns mean accuracy, its
    SD over the comparisons, sensitivity, specificity (%), AUC with all living, mean AUC over the
    comparisons, and the median index of each group."""
    test_d, test_l = np.setdiff1d(dec, td), np.setdiff1d(liv, tl)
    rows = np.r_[test_d, test_l]
    ix = np.stack([test_index(X[td], X[tl], X[rows])[:, m] for X, m in zip(vecs, dims)])
    if odds:
        g = np.exp(np.log(ix / (1 - ix)).mean(0))
        s = g / (1 + g)
    else:
        s = np.exp(np.log(ix).mean(0))
    p, q = s[:7], s[7:]
    acc = ((p >= 0.5).sum() + (q[picks] < 0.5).sum(1)) / 14 * 100
    wins = ((p[:, None] > q[None]) + 0.5 * (p[:, None] == q[None])).mean(0)
    return (acc.mean(), acc.std(), (p >= 0.5).mean() * 100, (q < 0.5).mean() * 100, wins.mean(),
            wins[picks].mean(), np.median(p), np.median(q))


def tied(counts):
    """Every (band, order, dimension) with the highest count, first in loop order first."""
    return np.argwhere(counts == counts.max())


def searched_splits(X_by_channel, tds, tls, dec, liv, picks, g, own_mean=False, others=50):
    """P2: search each channel on each training set, then test. Returns the out_of_sample rows for
    the first best tuples, the training accuracies, the number of ties, and mean accuracies when
    each channel's tuple is instead drawn at random from its ties (`others` times per split)."""
    counts = [search(X, tds, tls, own_mean) for X in X_by_channel]
    rows, train, ties, spread = [], [], [], []
    for d in range(len(tds)):
        T = [tied(c[d]) for c in counts]
        train.append([c[d].max() / 30 * 100 for c in counts])
        ties.append([len(t) for t in T])

        def test(choice):
            v = [np.ascontiguousarray(X[b, :, n, :n]) for X, (b, n, m) in zip(X_by_channel, choice)]
            return out_of_sample(v, [c[2] for c in choice], tds[d], tls[d], dec, liv, picks)

        rows.append(test([t[0] for t in T]))
        spread.append([test([t[g.integers(len(t))] for t in T])[0] for _ in range(others)])
    return np.array(rows), np.array(train), np.array(ties), np.array(spread)


def best_by_channel(X_of, channels, dec, livs, own_mean=False, leave_out=True, keep=()):
    """Highest accuracy (%) of the search, (channels, draws); X_of(c) gives all_vectors of channel
    c. dec is one group, or one per draw. Counts of the channels in `keep` are returned too."""
    decs = np.repeat(dec[None], len(livs), 0) if dec.ndim == 1 else dec
    best, kept = [], {}
    for c in channels:
        n = search(X_of(c), decs, livs, own_mean, leave_out)
        best.append(n.max((1, 2, 3)) / (decs.shape[1] + livs.shape[1]) * 100)
        if c in keep:
            kept[c] = n
    return np.array(best), kept


def spread(a):
    """Median and central 95% range, as text."""
    lo, mid, hi = np.percentile(a, [2.5, 50, 97.5])
    return f"{mid:.2f} [{lo:.2f}, {hi:.2f}]" if hi <= 1.5 else f"{mid:.1f} [{lo:.1f}, {hi:.1f}]"
E
cat > $TMPDIR/build.py <<'E'
import nbformat as nf, os, json, re
T=os.environ["TMPDIR"];R=json.load(open(T+"/results.json")) if os.path.exists(T+"/results.json") else {}
def nb(cells,path):
    n=nf.v4.new_notebook();n.metadata["kernelspec"]={"display_name":"Python 3","language":"python","name":"python3"}
    for i,(k,src,tags) in enumerate(cells):
        c=nf.v4.new_markdown_cell(src.strip("\n")) if k=="m" else nf.v4.new_code_cell(src.strip("\n"))
        c["id"]=f"c{i:02d}"
        if tags:c.metadata["tags"]=tags
        n.cells.append(c)
    nf.write(n,path)
def m(s):return("m",s,[])
def c(s,*t):return("c",s,list(t))
def r(k):return m("**Result: "+R.get(k,"TO WRITE.** to write"))
HEAD=R.get("HEAD","# header to write")
A=[m(HEAD),
c('''
import time
import warnings

import numpy as np
import pandas as pd
from scipy.signal import butter, lfilter, sosfiltfilt

import leapd as L

warnings.filterwarnings("ignore")
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
started = time.time()
clock = lambda: f"[{(time.time() - started) / 60:.1f} min]"

files = L.list_files()
table = L.load_table(files)
dec = np.flatnonzero(table.deceased.values)
liv = np.flatnonzero(~table.deceased.values)
names = L.place_names(table.names.iloc[0])
keep = [i for i, c in enumerate(names) if c not in L.EXCLUDED]
ch = [names[i] for i in keep]
at = ch.index
print(f"openneuro:{L.DATASET}/{L.TAG}: {len(files)} files, {len(table)} participants, "
      f"{len(dec)} deceased, {len(liv)} living; {len(ch)} channels kept", clock())
'''),
m('''
## Loading

One pass over the 94 recordings. For each it keeps the LPC reflection coefficients of every band of
the search grid (reading (a) of O3) at full length, those of the tuples the paper reports at every
shortened length, the Welch spectrum (for the wide grid, reading (b) of O3), those of 60 random bands of the wide
grid by the exact method, and a few measures of signal quality. The signals of FCz and P5 are kept for the
truncation of tuples found again.
'''),
c('''
S, C = len(table), len(ch)
grid, extra = L.grid_a(), L.grid_b_extra()
g = np.random.default_rng(L.zlib.crc32(b"jamshidi-2025/fig1e-single-channel-loocv") + 1)
sample = [extra[i] for i in np.sort(g.choice(len(extra), 60, replace=False))]
fixed = [(c, t) for d in (L.TOP5, L.FIVE, L.CORR) for c, t in d.items()]
fixed = list(dict.fromkeys(fixed))
fixed_bands = sorted({t[:2] for _, t in fixed})
fixed_ch = sorted({at(c) for c, _ in fixed})

K_grid = np.empty((len(grid), S, C, L.MAX_ORDER))
K_sample = np.empty((len(sample), S, C, L.MAX_ORDER))
K_fixed = {k: np.empty((S, 16, L.MAX_ORDER)) for k in fixed}   # 8 cuts of the recording, 8 of its first 120 s
power = np.empty((S, 5001, C))
raw = {"FCz": [], "P5": []}
sd, peak, corr = np.empty((S, 63)), np.empty((S, 63)), np.empty((S, 63, 63))
slow = butter(4, (1, 40), "bandpass", fs=L.FS, output="sos")

for i, sub, x in L.recordings(files, table):
    n = len(x)
    assert n == table.samples.iloc[i] and np.isfinite(x).all()
    sd[i], peak[i] = x.std(0), np.abs(x - np.median(x, axis=0)).max(0)
    corr[i] = np.corrcoef(sosfiltfilt(slow, x[:60000], axis=0).T)
    x = x[:, keep]
    k = L.reflections(x, grid + sample, [(n, n)])[:, 0]
    K_grid[:, i], K_sample[:, i] = k[:len(grid)], k[len(grid):]
    k = L.reflections(x[:, fixed_ch], fixed_bands, L.truncation_cuts(n) + L.truncation_cuts(60000))
    for c, t in fixed:
        K_fixed[c, t][i] = k[fixed_bands.index(t[:2]), :, fixed_ch.index(at(c))]
    freq, power[i] = L.welch_power(x)
    for c in raw:
        raw[c].append(x[:, [at(c)]].copy())
print(f"{len(grid)} bands in the grid of reading (a), {len(extra)} more in reading (b)", clock())
'''),
m("## Data check\n\nEach check of the description against the values is stated under its output."),
c('''
print("Channels per file:", table.n_channels.value_counts().to_dict(), "(the 64th is 'Resp', left out)")
for col in ("fs", "format", "orientation", "reference"):
    print(f"{col}:", table[col].value_counts().to_dict())
print("Resolution (uV per unit):", {r for v in table.resolution for r in v[:63]})
g2 = table.groupby("survival_status")
print("\\nRecording length (s):\\n", g2.seconds.describe().round(1).to_string())
print("\\nRecording date:\\n", g2.date.agg(["min", "median", "max"]).to_string())
print("Weekday of recording (0 is Monday):", table.date.dt.dayofweek.value_counts().sort_index().to_dict())
q = lambda v: np.percentile(v, [0, 5, 50, 95, 100]).round(1)
print("\\nSD of each channel and recording (uV), 0/5/50/95/100th percentile:", q(sd[:, keep]))
print("Largest deviation from the median (uV), same percentiles:", q(peak[:, keep]))
print("Channels with SD below 0.5 uV:", int((sd[:, keep] < 0.5).sum()))
loud = pd.Series((sd[:, keep] > 1000).sum(1), table.index)
print("Kept channels with SD above 1 mV, by recording:", loud[loud > 0].to_dict())
print("Distinct file checksums among the 94 recordings:",
      len({files[L.eeg_name(s, 'eeg.eeg')]["id"] for s in table.index}))
z = np.stack([v[:60000, 0] for v in raw["FCz"]]); z = (z - z.mean(1, keepdims=True)) / z.std(1, keepdims=True)
r = np.abs(z @ z.T / z.shape[1]); np.fill_diagonal(r, 0)
print(f"Largest correlation of FCz between two recordings, sample by sample: {r.max():.2f}")
print("Values not finite in the coefficients:", int((~np.isfinite(K_grid)).sum() + (~np.isfinite(K_sample)).sum()))
''',"sanity"),
r("SANITY").__class__(("m",R.get("SANITY","to write"),[])),
c('''
# Which electrodes the recordings hold, and whether the names fit the signals
layout = pd.Series(["PO4" in n for n in table.names], table.index).map({True: "PO3, PO4, FT9", False: "I1, I2, Iz"})
print(pd.crosstab(layout.rename("electrodes"), table.survival_status).to_string())
print("\\nMedian correlation (1 to 40 Hz) between the electrode at a place and others:")
ix = names.index
for place, others in (("PO4", ["P2", "P6", "POz", "O2", "Oz"]), ("PO3", ["P1", "P5", "POz", "O1", "Oz"]), ("FT9", ["F7", "FT7", "T7", "Oz", "O1"])):
    print(pd.DataFrame({o: {k: np.median(corr[layout == k][:, ix(place), ix(o)]) for k in layout.unique()} for o in others})
          .round(2).rename_axis(f"place of {place}").to_string())
''',"sanity"),
m(R.get("LAYOUT","to write")),
c('''
# Controls: does the classifier find a difference that is there?
rs = np.random.default_rng(L.zlib.crc32(b"jamshidi-2025/fig1e-single-channel-loocv") + 2)
def simulate(freq, radius):
    p = radius * np.exp(2j * np.pi * freq / L.FS)
    return lfilter([1], np.poly([p, p.conj(), 0.95]).real, rs.standard_normal(30000))
sim = np.stack([simulate(10 + rs.normal(0, .2), .97) for _ in range(22)]
               + [simulate(6 + rs.normal(0, .2), .99) for _ in range(22)], axis=1)
X = L.all_vectors(L.reflections(sim, grid[::20], [(30000, 30000)])[:, 0], False)
n = L.search(X, np.arange(22)[None], np.arange(22, 44)[None])
print(f"Simulated groups (a 10 Hz against a 6 Hz rhythm): best leave-one-out accuracy {n.max() / 44 * 100:.1f}%")
pairs = [("Fp1", "O2"), ("Fp1", "Cz"), ("Oz", "Fz"), ("AF7", "PO7"), ("T7", "CPz")]
some = L.draw_living(rs, liv, 22, 20)
for a, b in pairs:
    X = L.all_vectors(K_grid[:, :, at(a)].copy(), False)
    X[:, liv] = L.all_vectors(K_grid[:, :, at(b)].copy(), False)[:, liv]
    best = L.search(X, np.repeat(dec[None], 20, 0), some).max((1, 2, 3)) / 44 * 100
    print(f"{a} of 22 patients against {b} of 22 others: best accuracy {L.spread(best)}% over 20 draws")
''',"sanity"),
m(R.get("CONTROL","to write")),
m("### Problems found in the dataset\n\nEach cell loads only what it needs."),
c('''
import leapd as L
t = L.load_table(L.list_files())
print("Files with electrodes PO3 and PO4:", sum("PO4" in n for n in t.names), "of", len(t))
print("Files with I1, I2 and Iz instead:", sum("I2" in n for n in t.names))
print("Deceased patients with PO3 and PO4:", sum("PO4" in n for n in t.names[t.deceased]), "of", t.deceased.sum())
''',"finding-electrode-layout"),
c('''
import leapd as L
f = L.list_files()
print("Columns of participants.tsv:", list(L.read_tsv(f, "participants.tsv").columns))
print("Files outside the recordings:", [n for n in f if "/" not in n])
print("Kinds of file per recording:", sorted({n.split("_")[-1] for n in f if n.startswith("sub-")}))
''',"finding-no-clinical-data"),
c('''
import leapd as L
f = L.list_files()
print(L._get(f["README.md"]["url"]).decode()[:330])
print("\\nGroups in participants.tsv:", L.read_tsv(f, "participants.tsv").survival_status.value_counts().to_dict())
''',"finding-readme-controls"),
c('''
import leapd as L
t = L.load_table(L.list_files())
d, a = t[t.deceased], t[~t.deceased]
print(f"Length: {t.seconds.min():.0f} to {t.seconds.max():.0f} s; median {d.seconds.median():.0f} s deceased, {a.seconds.median():.0f} s living")
print(f"AUC of length for deceased (longer): {L.auc(d.seconds, a.seconds):.2f}")
print(f"AUC of recording date for deceased (earlier): {L.auc(-d.date.astype('int64'), -a.date.astype('int64')):.2f}")
print("Last recording of a deceased patient:", d.date.max().date(), "; living patients recorded later:", (a.date > d.date.max()).sum())
''',"finding-length-and-date"),
c('''
import leapd as L
f = L.list_files()
t = L.load_table(f)
x = L.load_eeg(f, t.loc["sub-PD1391"], "sub-PD1391")
c = L.read_tsv(f, L.eeg_name("sub-PD1391", "channels.tsv"))
for n in ("FC5", "FC3", "Fp1", "Cz"):
    i = list(c.name).index(n)
    print(f"{n}: SD {x[:, i].std():.0f} uV, range {x[:, i].min():.0f} to {x[:, i].max():.0f} uV, status '{c.status[i]}'")
''',"finding-artefacts"),
m("""## Single-channel classification (fig1e-single-channel-loocv)

> "Classification performance was assessed independently for each EEG channel, with most channels
> achieving 100 % accuracy and the lowest observed accuracy being 93.33 %"

For each channel, the highest leave-one-out accuracy over all tuples, on the 22 deceased patients and
22 living ones drawn at random (O1, reading (b); the dataset marks no selection). The main reading is the
grid of O3 (a), group means (O4 (a)) and whole recordings (O5 (a)): 20 draws under the claim's seed and
20 under each of four more. The first 120 s are in `first_120_s.ipynb`."""),
c('''
CLAIM = "fig1e-single-channel-loocv"
TABLE_A1 = dict.fromkeys(ch, 100.0) | {"C3": 93.182} | dict.fromkeys(["F7", "CP1", "PO4", "P6"], 95.455) | dict.fromkeys(
    "P3 P7 O2 P4 P8 CP6 Cz F4 F1 FT7 C5 CP3 PO7 PO3 C2".split(), 97.727)     # Supplementary Table A1
draws = {k: L.draw_living(L.rng(CLAIM, k), liv, 22, 20) for k in L.SEEDS}
X_a = lambda c: L.all_vectors(K_grid[:, :, c].copy(), False)
X_a_own = lambda c: L.all_vectors(K_grid[:, :, c].copy(), True)
best_all, _ = L.best_by_channel(X_a, range(C), dec, np.concatenate(list(draws.values())))
best = {k: best_all[:, 20 * i:20 * i + 20] for i, k in enumerate(L.SEEDS)}

def judge(b, label):
    low, full = np.median(b.min(0)), np.median((b == 100).mean(0) * 100)
    print(f"{label}: lowest channel {L.spread(b.min(0))}%, median channel {L.spread(np.median(b, 0))}%, highest "
          f"{L.spread(b.max(0))}%, channels at 100% {np.median((b == 100).sum(0)):.0f} of {len(b)} "
          f"-> lowest within 93.182 +- 9.318: {abs(low - 93.182) <= 9.3182}; more than half at 100%: {full > 50}")

for k in L.SEEDS:
    judge(best[k], f"seed +{k}")
print(clock())
t = pd.DataFrame({"channel": ch, "Table A1": [TABLE_A1[c] for c in ch], "median here": np.median(best[0], 1),
                  "min": best[0].min(1), "max": best[0].max(1)}).round(1).sort_values(["Table A1", "channel"])
print(t.to_string(index=False))
''',"claim:fig1e-single-channel-loocv"),
c('''
# Other readings, and references, under the claim's own seed
W = L.spectral_weights(extra, freq)
def X_b(c, own=False):
    return L.all_vectors(L.spectral_reflections(power[:, :, c].T, W, freq), own)

own, _ = L.best_by_channel(X_a_own, range(C), dec, draws[0], own_mean=True)
judge(own, "O4 (b), each vector's own mean subtracted")
wide, _ = L.best_by_channel(X_b, range(C), dec, draws[0])
judge(np.maximum(wide, best[0]), "O3 (b), wide grid (extra bands from the spectrum)")
wide_own, _ = L.best_by_channel(lambda c: X_b(c, True), range(C), dec, draws[0], own_mean=True)
judge(np.maximum(wide_own, own), "O3 (b) and O4 (b)")
print(clock())

exact, _ = L.best_by_channel(lambda c: L.all_vectors(K_sample[:, :, c].copy(), False), range(C), dec, draws[0])
W60 = L.spectral_weights(sample, freq)
approx, _ = L.best_by_channel(lambda c: L.all_vectors(L.spectral_reflections(power[:, :, c].T, W60, freq), False), range(C), dec, draws[0])
print("\\nThe wide grid's shortcut against exact filtering, on 60 of its bands:")
judge(exact, "  exact"); judge(approx, "  shortcut")
print(f"  difference of a channel's best accuracy (shortcut less exact): mean {(approx - exact).mean():.2f}, SD {(approx - exact).std():.2f} points")

first = np.array(sorted(liv, key=lambda i: table.date.iloc[i])[:22])[None]
judge(L.best_by_channel(X_a, range(C), dec, first)[0], "\\nThe 22 living patients recorded first")
allin, _ = L.best_by_channel(X_a, range(C), dec, draws[0], leave_out=False)
judge(allin, "Nobody left out (a variant, not the paper's method)")
gn = L.rng(CLAIM, 3)
mix = np.stack([gn.permutation(S)[:44] for _ in range(20)])
null, _ = L.best_by_channel(X_a, range(C), mix[:, :22], mix[:, 22:])
judge(null, "Chance: 22 against 22 patients drawn from all 94 without regard to their label")
print(f"Median channel, true labels less chance: {np.median(best[0]) - np.median(null):.1f} points; mean over channels {best[0].mean():.2f} against {null.mean():.2f}")
print(clock())
''',"claim:fig1e-single-channel-loocv"),
r("fig1e"),
m("""## Shortened recordings (fig1f and fig2ab)

> "The top 5 performing channels (CP4, PO4, FCz, P2, and P5) maintained strong classification performance
> across all truncation levels"

The tuples the paper reports, 1,000 draws of 22 living patients. Main reading: T1 (planes from the
full-length data of the other 43), cut before filtering, group means, whole recordings. The other
readings are all combinations of T1 to T3, cut before or after filtering, O4 and O5."""),
c('''
def readings(claim, channel, seed=0, only_main=False):
    livs = L.draw_living(L.rng(claim, seed), liv, 22, 1000)
    K = K_fixed[channel, L.TOP5[channel]]
    out = {}
    for o5, part in (("whole", K[:, :8]), ("120 s", K[:, 8:])):
        for o4 in ("group mean", "own mean"):
            if o4 == "own mean" and L.TOP5[channel][3] > L.TOP5[channel][2] - 2:
                continue
            for how in ("T1", "T2", "T3"):
                for cut in ("before", "after"):
                    out[how, cut, o4, o5] = L.truncation(part, L.TOP5[channel], dec, livs, o4 == "own mean", how, cut == "after")
                    if only_main:
                        return out[how, cut, o4, o5]
    return out

def show(res, which=0):
    rows = [list(k) + [L.spread(v[which][i]) for i in range(4)] for k, v in res.items()]
    return pd.DataFrame(rows, columns=["planes", "cut", "O4", "O5", "100%", "90%", "66%", "50%"]).to_string(index=False)

CLAIM = "fig1f-truncation-top5"
main = {c: readings(CLAIM, c) for c in L.TOP5}
key = ("T1", "before", "group mean", "whole")
print("Leave-one-out accuracy (%), median and central 95% range over 1,000 draws, main reading:")
print(show({(c, *key[1:]): main[c][key] for c in L.TOP5}).replace("planes", "channel"))
print("\\nMedian accuracy by reading, lowest of the four lengths for each channel, and channels at or above 65.4% throughout:")
rows = []
for k in main["P5"]:
    low = {c: np.median(main[c][k][0], 1).min() for c in L.TOP5 if k in main[c]}
    rows.append([*k, *[round(low.get(c, np.nan), 1) for c in L.TOP5], sum(v >= 65.4 for v in low.values())])
print(pd.DataFrame(rows, columns=["planes", "cut", "O4", "O5", *L.TOP5, "channels passing"]).to_string(index=False))
for s in L.SEEDS:
    m5 = [np.median(readings(CLAIM, c, s, True)[0], 1).min() for c in L.TOP5]
    print(f"seed +{s}: lowest median accuracy by channel {np.round(m5, 1)}, passing {sum(v >= 65.4 for v in m5)}")
every = np.stack([main[c][key][0] for c in L.TOP5]).min(1)      # channels, draws
print("Draws in which 3 or more channels pass at every length:", int(((every >= 65.4).sum(0) >= 3).sum()), "of 1000")
''',"claim:fig1f-truncation-top5"),
r("top5"),
m('''### FCz (fig1f-fcz-truncation)

> "FCz achieved 100.0 %, 97.7 %, 84.1 %, and 81.8 % accuracy at 100 %, 90 %, 66 %, and 50 % data retention"'''),
c('''
def against(claim, channel, paper, which=0):
    paper = np.array(paper)
    res = readings(claim, channel)
    print(show(res, which))
    print("\\nPaper:", paper, "; readings with the full length within 10%:",
          sum(abs(np.median(v[which][0]) - paper[0]) <= paper[0] / 10 for v in res.values()), "of", len(res))
    for s in L.SEEDS:
        a = readings(claim, channel, s, True)[which]
        print(f"seed +{s}: medians {np.round(np.median(a, 1), 3)}; within 10% {(abs(np.median(a, 1) - paper) <= paper / 10).tolist()}; "
              f"largest full-length value over draws {a[0].max():.3g}")

def found_again(claim, channel, draws=20):
    """A tuple searched on each draw's 44 subjects (O3 (a), first of the ties), then shortened (T1, before)."""
    livs = L.draw_living(L.rng(claim, 1), liv, 22, draws)
    n = L.search(X_a(at(channel)), np.repeat(dec[None], draws, 0), livs)
    tup = [L.first_best(n[d], grid) for d in range(draws)]
    bands = sorted({t[:2] for t, _ in tup})
    K = np.stack([L.reflections(x, bands, L.truncation_cuts(len(x)))[:, :, 0] for x in raw[channel]])
    r = [L.truncation(K[:, bands.index(t[:2])], t, dec, livs[[d]]) for d, (t, _) in enumerate(tup)]
    acc, area = np.array([v[0][:, 0] for v in r]).T, np.array([v[1][:, 0] for v in r]).T
    print(f"\\nVariant, tuple found again on each of {draws} draws ({len(set(t for t, _ in tup))} different tuples, median {np.median([k for _, k in tup]):.0f} tied):")
    print("  accuracy at 100, 90, 66, 50%:", [L.spread(a) for a in acc])
    print("  AUC at 100, 90, 66, 50%:", [L.spread(a) for a in area])

against("fig1f-fcz-truncation", "FCz", [100, 97.7, 84.1, 81.8])
found_again("fig1f-fcz-truncation", "FCz")
''',"claim:fig1f-fcz-truncation"),
r("fcz"),
m('''### P5 (fig1f-p5-truncation)

> "P5 sustained performance with 100 %, 100 %, 81.8 %, and 72.7 % accuracy"'''),
c('''
against("fig1f-p5-truncation", "P5", [100, 100, 81.8, 72.7])
found_again("fig1f-p5-truncation", "P5")
''',"claim:fig1f-p5-truncation"),
r("p5"),
m('''### ROC areas at P5 (fig2ab-p5-truncation-auc)

> "The corresponding ROC curves ( Fig. 2b ) show AUCs of 1.00 (100 % and 90 % truncation), 0.89 (66 %), and
> 0.74 (50 %)"

The indices are those of the P5 section, with the same draws.'''),
c('''
against("fig1f-p5-truncation", "P5", [1.0, 1.0, 0.89, 0.74], which=1)
livs = L.draw_living(L.rng("fig1f-p5-truncation"), liv, 22, 1000)
K, t = K_fixed["P5", L.TOP5["P5"]], L.TOP5["P5"]
X = [L.vectors(K[:, i].copy(), t[2], False) for i in range(4)]
for i, f in enumerate(L.FRACTIONS):
    s = L.fixed_loo(X[0], X[i], dec, livs, t[3], 1)
    print(f"{f:.0%}: median index of the deceased {L.spread(np.median(s[:, :22], 1))}, of the living {L.spread(np.median(s[:, 22:], 1))}")
''',"claim:fig2ab-p5-truncation-auc"),
r("auc"),
m('''## Out-of-sample classification (oos-five-channel-accuracy, fig2cd-oos-five-channel-auc)

> "A 5-channel combination (CP2, FC5, F4, PO4, CP4) was evaluated across all 10,000 randomized 7-vs-7
> comparisons, yielding a mean classification accuracy of 83 % with a standard deviation of 7 %"

Random training sets of 15 deceased and 15 living (O2, reading (b)); the other 7 deceased are compared
10,000 times with 7 of the other 57 living. P2, the best supported reading, searches each channel's tuple
on each training set (20 splits). P1 takes the tuples of Table A2 (1,000 splits); it is not strictly out of
sample, as those tuples were chosen on patients who may be in the test set here.'''),
c('''
CLAIM = "oos-five-channel-accuracy"
COLS = ["accuracy", "SD over comparisons", "sensitivity", "specificity", "AUC", "AUC over comparisons", "index deceased", "index living"]
five = list(L.FIVE)

def report(rows, label):
    print(f"{label}: " + "; ".join(f"{n} {L.spread(rows[:, i])}" for i, n in enumerate(COLS)))
    a, u = rows[:, 0], rows[:, 4]
    print(f"    accuracy within 83 +- 7: {abs(np.median(a) - 83) <= 7}; splits above 50%: {(a > 50).mean():.1%}; splits at 83% or more: {(a >= 83).mean():.1%}; "
          f"AUC within 0.80 +- 0.08: {abs(np.median(u) - .8) <= .08}; splits with AUC above 0.5: {(u > .5).mean():.1%}")

def p1(seed=0, own=False, col=0, odds=False, splits=1000):
    g = L.rng(CLAIM, seed)
    tds, tls = L.draw_splits(g, dec, liv, splits)
    picks = L.comparisons(g)
    v = [L.vectors(K_fixed[c, t][:, col].copy(), t[2], own) for c, t in L.FIVE.items()]
    return np.array([L.out_of_sample(v, [t[3] for t in L.FIVE.values()], a, b, dec, liv, picks, odds) for a, b in zip(tds, tls)])

def p2(seed=0, X_of=X_a, own=False):
    g = L.rng(CLAIM, seed)
    tds, tls = L.draw_splits(g, dec, liv, 20)
    picks = L.comparisons(g)
    return L.searched_splits([X_of(at(c)) for c in five], tds, tls, dec, liv, picks, g, own)

P2 = {s: p2(s) for s in L.SEEDS}
for s in L.SEEDS:
    report(P2[s][0], f"P2, seed +{s}")
r0 = P2[0]
print(f"\\nP2, seed +0: training accuracy {L.spread(r0[1])}%; tuples tied per channel {L.spread(r0[2])}; "
      f"mean test accuracy with ties drawn at random {L.spread(r0[3])}%")
report(np.concatenate([P2[s][0] for s in L.SEEDS]), "P2, all 100 splits")
print(clock())
''',"claim:oos-five-channel-accuracy"),
c('''
for s in L.SEEDS:
    report(p1(s), f"P1, seed +{s}")
print("\\nOther readings, claim's own seed:")
report(p1(col=8), "P1, O5 (b) first 120 s")
report(p1(own=True), "P1, O4 (b) own mean")
report(p1(col=8, own=True), "P1, O4 (b) and O5 (b)")
report(p1(odds=True), "P1, channels combined as in the 2020 code")
report(p2(own=True, X_of=X_a_own)[0], "P2, O4 (b) own mean")
def X_ab(c, own=False):
    """The whole wide grid: the bands of reading (a), exact, then the extra ones from the spectrum."""
    return np.concatenate([L.all_vectors(K_grid[:, :, c].copy(), own), X_b(c, own)])
report(p2(X_of=X_ab)[0], "P2, O3 (b) wide grid")
report(p2(own=True, X_of=lambda c: X_ab(c, True))[0], "P2, O3 (b) and O4 (b)")
print(clock())
''',"claim:oos-five-channel-accuracy"),
r("oos"),
m('''### ROC area (fig2cd-oos-five-channel-auc)

> "The corresponding ROC curve in Fig. 2d demonstrates strong discriminative performance, with an AUC of
> 0.80 for the 5-channel classifier"

The same splits and indices. "AUC" is reading (a), 7 deceased against all 57 living, and "AUC over
comparisons" is reading (b).'''),
c('''
for name, rows in [(f"P2 seed +{s}", P2[s][0]) for s in L.SEEDS] + [("P1 seed +0", p1())]:
    print(f"{name}: AUC (a) {L.spread(rows[:, 4])}, (b) {L.spread(rows[:, 5])}; above 0.5 in {(rows[:, 4] > .5).mean():.1%} of splits; "
          f"at 0.80 or more in {(rows[:, 4] >= .8).mean():.1%}; median index deceased {np.median(rows[:, 6]):.3f}, living {np.median(rows[:, 7]):.3f}")
''',"claim:fig2cd-oos-five-channel-auc"),
r("oosauc"),
m('''## Channels that correlate with time to death (corr-channels-loocv-accuracy)

> "Among these channels with high correlation, several, viz C1, AFz, AF7, AF4 and P6 exhibit 100 % LOOCV
> accuracy. Even the F4 and Cz have an accuracy of 97.727 %"

First reading: the accuracies of the single-channel section, with tuples searched for accuracy. Second
reading: the accuracy at the tuples the paper chose for correlation, over 1,000 draws. The correlation
itself cannot be tested, as the dataset has no time to death.'''),
c('''
CLAIM = "corr-channels-loocv-accuracy"
paper = {c: 97.727 if c in ("F4", "Cz") else 100.0 for c in L.CORR}
ok = lambda v, c: abs(v - paper[c]) <= paper[c] / 10
rows = []
wide_all = np.maximum(wide, best[0])
livs = L.draw_living(L.rng(CLAIM), liv, 22, 1000)
for c, t in L.CORR.items():
    a = L.score(L.fixed_loo(*[L.vectors(K_fixed[c, t][:, 0].copy(), t[2], False)] * 2, dec, livs, t[3], 1), 22)[0]
    b = L.score(L.fixed_loo(*[L.vectors(K_fixed[c, t][:, 8].copy(), t[2], False)] * 2, dec, livs, t[3], 1), 22)[0]
    rows.append([c, paper[c], L.spread(best[0][at(c)]), L.spread(own[at(c)]), L.spread(wide_all[at(c)]), L.spread(a), L.spread(b)])
print(pd.DataFrame(rows, columns=["channel", "paper", "searched", "searched, own mean", "searched, wide grid", "correlation tuple", "same, 120 s"]).to_string(index=False))
for s in L.SEEDS:
    med = {c: np.median(best[s][at(c)]) for c in L.CORR}
    print(f"seed +{s}: medians { {c: round(v, 1) for c, v in med.items()} }; within 10%: {sum(ok(v, c) for c, v in med.items())} of 7; "
          f"lowest of C1, AFz, AF7, AF4, P6: {min(med[c] for c in list(L.CORR)[:5]):.1f}")
print("Wide grid, channels within 10%:", sum(ok(np.median(wide_all[at(c)]), c) for c in L.CORR), "of 7; own mean:",
      sum(ok(np.median(own[at(c)]), c) for c in L.CORR), "of 7")
print(clock())
''',"claim:corr-channels-loocv-accuracy"),
r("corrch"),
m(R.get("SUMMARY","## Summary\n\nto write"))]
A=[x if isinstance(x,tuple) and len(x)==3 else x[0] for x in A]
nb(A,"entries/jamshidi-2025/reproduce_jamshidi_2025.ipynb")
B=[m(R.get("HEAD2","# header 2 to write")),
c('''
import time
import warnings

import numpy as np
import pandas as pd

import leapd as L

warnings.filterwarnings("ignore")
started = time.time()
clock = lambda: f"[{(time.time() - started) / 60:.1f} min]"
files = L.list_files()
table = L.load_table(files)
dec = np.flatnonzero(table.deceased.values)
liv = np.flatnonzero(~table.deceased.values)
names = L.place_names(table.names.iloc[0])
keep = [i for i, c in enumerate(names) if c not in L.EXCLUDED]
ch = [names[i] for i in keep]
at, S, C = ch.index, len(table), len(ch)
grid, extra = L.grid_a(), L.grid_b_extra()
N = 60000                                             # the first 120 s
K_grid = np.empty((len(grid), S, C, L.MAX_ORDER))
power = np.empty((S, 5001, C))
for i, sub, x in L.recordings(files, table):
    x = x[:N, keep]
    K_grid[:, i] = L.reflections(x, grid, [(N, N)])[:, 0]
    freq, power[i] = L.welch_power(x)
W = L.spectral_weights(extra, freq)
X_a = lambda c, own=False: L.all_vectors(K_grid[:, :, c].copy(), own)
X_b = lambda c, own=False: L.all_vectors(L.spectral_reflections(power[:, :, c].T, W, freq), own)
print(clock())
'''),
c('''
print(f"openneuro:{L.DATASET}/{L.TAG}: {S} recordings, {len(dec)} deceased and {len(liv)} living, {C} channels")
print(f"Recordings of at least 120 s: {(table.samples >= N).sum()}; share of each recording used: {L.spread(N / table.samples * 100)}%")
print("Values not finite in the coefficients:", int((~np.isfinite(K_grid)).sum()))
''',"sanity"),
m("## Single-channel classification (fig1e-single-channel-loocv, corr-channels-loocv-accuracy)\n\nThe draws are those of the main notebook."),
c('''
draws = L.draw_living(L.rng("fig1e-single-channel-loocv"), liv, 22, 20)
def judge(b, label):
    print(f"{label}: lowest channel {L.spread(b.min(0))}%, median channel {L.spread(np.median(b, 0))}%, highest {L.spread(b.max(0))}%, "
          f"channels at 100% {np.median((b == 100).sum(0)):.0f} of {len(b)} -> lowest within 93.182 +- 9.318: "
          f"{abs(np.median(b.min(0)) - 93.182) <= 9.3182}; more than half at 100%: {np.median((b == 100).mean(0)) > .5}")
    print("    ", {c: float(np.round(np.median(b[at(c)]), 1)) for c in L.CORR})
a, _ = L.best_by_channel(X_a, range(C), dec, draws)
judge(a, "O5 (b), O3 (a), O4 (a)")
own, _ = L.best_by_channel(lambda c: X_a(c, True), range(C), dec, draws, own_mean=True)
judge(own, "O5 (b), O3 (a), O4 (b)")
b, _ = L.best_by_channel(X_b, range(C), dec, draws)
judge(np.maximum(a, b), "O5 (b), O3 (b), O4 (a)")
b, _ = L.best_by_channel(lambda c: X_b(c, True), range(C), dec, draws, own_mean=True)
judge(np.maximum(own, b), "O5 (b), O3 (b), O4 (b)")
print(clock())
''',"fig1e-first-120-s"),
r("n2a"),
m("## Out-of-sample classification with searched tuples (P2)\n\nThe splits are those of the main notebook."),
c('''
def p2(X_of, own):
    g = L.rng("oos-five-channel-accuracy")
    tds, tls = L.draw_splits(g, dec, liv, 20)
    picks = L.comparisons(g)
    return L.searched_splits([X_of(at(c)) for c in L.FIVE], tds, tls, dec, liv, picks, g, own)
def X_ab(c, own=False):
    return np.concatenate([X_a(c, own), X_b(c, own)])
for label, f, own_mean in (("O3 (a), O4 (a)", X_a, False), ("O3 (a), O4 (b)", lambda c: X_a(c, True), True),
                           ("O3 (b), O4 (a)", X_ab, False), ("O3 (b), O4 (b)", lambda c: X_ab(c, True), True)):
    rows, train, ties, other = p2(f, own_mean)
    print(f"{label}: accuracy {L.spread(rows[:, 0])}%, AUC {L.spread(rows[:, 4])}, splits above 50% {(rows[:, 0] > 50).mean():.0%}, "
          f"with AUC above 0.5 {(rows[:, 4] > .5).mean():.0%}; training accuracy {L.spread(train)}%; with ties at random {L.spread(other)}%")
print(clock())
''',"oos-first-120-s"),
r("n2b"),
m(R.get("SUMMARY2","## Summary\n\nto write"))]
nb(B,"entries/jamshidi-2025/first_120_s.ipynb")
E
sed -i 's/^r("SANITY").__class__((.*$/m(R.get("SANITY","to write")),/' $TMPDIR/build.py
sed -i '/^A=\[x if isinstance/d' $TMPDIR/build.py
python $TMPDIR/build.py && cat > entries/jamshidi-2025/requirements.in <<'E'
numba
numpy
pandas
requests
scipy
E
cat > entries/jamshidi-2025/entry.yaml <<'E'
schema_version: 1
name: jamshidi-2025
type: reproduction
title: LEAPD classification of mortality in Parkinson's disease from resting EEG (Jamshidi et al. 2025)
description: Tests the classification findings of Jamshidi and colleagues (2025) on OpenNeuro ds007020,
  which holds one resting-state EEG and a living or deceased label for each of 94 patients. It codes
  each channel by linear prediction, searches the filter, order and plane dimension as the paper does,
  and measures leave-one-out and out-of-sample accuracy over random choices of the patients the paper
  does not name. The clinical comparisons and the correlations with time to death cannot be tested, as
  those values are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_jamshidi_2025.ipynb
  title: Reproducing Jamshidi et al. (2025) from OpenNeuro ds007020
  runtime_minutes: 45
- path: first_120_s.ipynb
  title: The searches again on the first 120 s of each recording
  runtime_minutes: 30
helpers:
- leapd.py
related:
- id: openneuro:ds007020/1.0.0
  relation: uses_data
- id: doi:10.1016/j.prdoa.2025.100409
  relation: reproduces
E
date -u
```

```
Sat Dec 26 10:27:18 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ["TMPDIR"]+"/build.py";s=open(p).read()
s=s.replace('''    v = [L.vectors(K_fixed[c, t][:, col].copy(), t[2], own) for c, t in L.FIVE.items()]
    return np.array([L.out_of_sample(v, [t[3] for t in L.FIVE.values()], a, b, dec, liv, picks, odds) for a, b in zip(tds, tls)])''','''    # with own means the plane of FC5 (order 3, dimension 2) fills the space, so FC5 has no index
    use = {c: t for c, t in L.FIVE.items() if not own or t[3] <= t[2] - 2}
    v = [L.vectors(K_fixed[c, t][:, col].copy(), t[2], own) for c, t in use.items()]
    return np.array([L.out_of_sample(v, [t[3] for t in use.values()], a, b, dec, liv, picks, odds) for a, b in zip(tds, tls)])''')
s=s.replace('"P1, O4 (b) own mean")','"P1, O4 (b) own mean (without FC5)")').replace('"P1, O4 (b) and O5 (b)")','"P1, O4 (b) and O5 (b) (without FC5)")')
open(p,"w").write(s)
E
python $TMPDIR/build.py
python - <<'E'
import nbformat,os
T=os.environ["TMPDIR"]
for a in ("reproduce_jamshidi_2025","first_120_s"):
    n=nbformat.read(f"entries/jamshidi-2025/{a}.ipynb",4);s="\n\n".join("print('=====',%r)\n"%str(c.metadata.get("tags"))+c.source for c in n.cells if c.cell_type=="code")
    s=s.replace("L.grid_a(), L.grid_b_extra()","L.grid_a()[7::48], L.grid_b_extra()[::200]").replace("extra), 60,","extra), 6,").replace("grid[::20]","grid[::3]")
    open(f"{T}/{a}.py","w").write("import sys;sys.path.insert(0,'entries/jamshidi-2025')\n"+s)
E
(OPENBLAS_NUM_THREADS=2 $TMPDIR/v/bin/python $TMPDIR/first_120_s.py > $TMPDIR/o2.txt 2>&1) & OPENBLAS_NUM_THREADS=2 $TMPDIR/v/bin/python $TMPDIR/reproduce_jamshidi_2025.py > $TMPDIR/o1.txt 2>&1; wait; cat $TMPDIR/o1.txt; echo; echo NB2; cat $TMPDIR/o2.txt; date -u
```

```
<persisted-output>
Output too large (37.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c90b964-96c2-4f8b-bd32-3e1471275fd4/tool-results/b7ltz7hw5.txt

Preview (first 2KB):
===== None
openneuro:ds007020/1.0.0: 947 files, 94 participants, 22 deceased, 72 living; 59 channels kept [0.1 min]
===== None
10 bands in the grid of reading (a), 23 more in reading (b) [3.5 min]
===== ['sanity']
Channels per file: {63: 76, 64: 18} (the 64th is 'Resp', left out)
fs: {500.0: 94}
format: {'IEEE_FLOAT_32': 94}
orientation: {'MULTIPLEXED': 94}
reference: {'Pz': 94}
Resolution (uV per unit): {0.0488281}

Recording length (s):
                  count   mean   std    min    25%    50%    75%    max
survival_status                                                       
deceased          22.0  183.1  67.7  120.8  131.3  158.9  222.4  342.7
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,400p $TMPDIR/o1.txt | cut -c1-330 | grep -v "^ *channel " | head -c 27000
```

```
place of PO3                               
PO3, PO4, FT9  0.38  0.81  0.59  0.86  0.73
I1, I2, Iz     0.07  0.45  0.55  0.87  0.85
                 F7   FT7    T7    Oz    O1
place of FT9                               
PO3, PO4, FT9  0.64  0.72  0.79  0.23  0.19
I1, I2, Iz     0.12  0.20  0.28  0.91  0.79
===== ['sanity']
Simulated groups (a 10 Hz against a 6 Hz rhythm): best leave-one-out accuracy 100.0%
Fp1 of 22 patients against O2 of 22 others: best accuracy 84.1 [78.4, 93.4]% over 20 draws
Fp1 of 22 patients against Cz of 22 others: best accuracy 83.0 [76.1, 90.9]% over 20 draws
Oz of 22 patients against Fz of 22 others: best accuracy 85.2 [79.4, 93.2]% over 20 draws
AF7 of 22 patients against PO7 of 22 others: best accuracy 86.4 [84.1, 90.9]% over 20 draws
T7 of 22 patients against CPz of 22 others: best accuracy 94.3 [89.7, 97.7]% over 20 draws
===== ['finding-electrode-layout']
Files with electrodes PO3 and PO4: 8 of 94
Files with I1, I2 and Iz instead: 86
Deceased patients with PO3 and PO4: 5 of 22
===== ['finding-no-clinical-data']
Columns of participants.tsv: ['participant_id', 'survival_status']
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/o2.txt | cut -c1-400; tail -5 $TMPDIR/o1.txt
```

```
===== None
[1.1 min]
===== ['sanity']
openneuro:ds007020/1.0.0: 94 recordings, 22 deceased and 72 living, 59 channels
Recordings of at least 120 s: 94; share of each recording used: 85.9 [43.5, 99.0]%
Values not finite in the coefficients: 0
===== ['fig1e-first-120-s']
O5 (b), O3 (a), O4 (a): lowest channel 65.9 [63.6, 70.5]%, median channel 75.0 [72.7, 77.3]%, highest 84.1 [79.5, 86.4]%, channels at 100% 0 of 59 -> lowest within 93.182 +- 9.318: False; more than half at 100%: False
     {'C1': 75.0, 'AFz': 77.3, 'AF7': 75.0, 'AF4': 73.9, 'P6': 76.1, 'F4': 75.0, 'Cz': 72.7}
O5 (b), O3 (a), O4 (b): lowest channel 65.9 [63.6, 68.2]%, median channel 73.9 [72.7, 76.2]%, highest 84.1 [79.5, 86.4]%, channels at 100% 0 of 59 -> lowest within 93.182 +- 9.318: False; more than half at 100%: False
     {'C1': 72.7, 'AFz': 75.0, 'AF7': 75.0, 'AF4': 75.0, 'P6': 73.9, 'F4': 75.0, 'Cz': 72.7}
O5 (b), O3 (b), O4 (a): lowest channel 70.5 [70.5, 72.7]%, median channel 77.3 [75.0, 79.5]%, highest 84.1 [81.8, 90.9]%, channels at 100% 0 of 59 -> lowest within 93.182 +- 9.318: False; more than half at 100%: False
     {'C1': 77.3, 'AFz': 79.5, 'AF7': 77.3, 'AF4': 76.1, 'P6': 77.3, 'F4': 77.3, 'Cz': 76.1}
O5 (b), O3 (b), O4 (b): lowest channel 70.5 [69.3, 72.7]%, median channel 77.3 [75.0, 78.5]%, highest 84.1 [81.8, 91.0]%, channels at 100% 0 of 59 -> lowest within 93.182 +- 9.318: False; more than half at 100%: False
     {'C1': 77.3, 'AFz': 79.5, 'AF7': 75.0, 'AF4': 75.0, 'P6': 77.3, 'F4': 77.3, 'Cz': 75.0}
[2.7 min]
===== ['oos-first-120-s']
O3 (a), O4 (a): accuracy 55.2 [35.8, 67.8]%, AUC 0.52 [0.38, 0.77], splits above 50% 75%, with AUC above 0.5 60%; training accuracy 76.7 [70.0, 88.4]%; with ties at random 52.9 [31.6, 70.0]%
O3 (a), O4 (b): accuracy 53.5 [40.1, 79.2]%, AUC 0.55 [0.31, 0.81], splits above 50% 80%, with AUC above 0.5 55%; training accuracy 76.7 [70.0, 86.7]%; with ties at random 52.9 [30.0, 86.1]%
O3 (b), O4 (a): accuracy 50.7 [36.8, 74.6]%, AUC 0.49 [0.34, 0.77], 
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ["TMPDIR"]+"/build.py";s=open(p).read()
def R(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
R("z = np.stack([v[:60000, 0] for v in raw[\"FCz\"]])","z = np.stack([np.diff(v[:60000, 0]) for v in raw[\"FCz\"]])")
R("Largest correlation of FCz between two recordings, sample by sample:","Largest correlation of FCz between two recordings, sample to sample changes over 120 s:")
R("med = {c: np.median(best[s][at(c)]) for c in L.CORR}","med = {c: float(np.median(best[s][at(c)])) for c in L.CORR}")
open(p,"w").write(s)
E
python $TMPDIR/build.py; python tools/entry.py lock entries/jamshidi-2025 2>&1 | tail -3; python tools/entry.py check entries/jamshidi-2025; python tools/entry.py run --help | tail -22
```

```
wrote jamshidi-2025/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)

Requires `uv` on PATH, and `pyyaml`, `jsonschema` and `nbformat` to run this
script itself. The entry's own dependencies come only from its lock file.

positional arguments:
  {lock,check,run,all,handover,upgrade-python,hash}
  entry                 the entry directory, e.g.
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
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '"--timeout"\|"--max-minutes"' -A3 tools/entry.py; date -u; python tools/entry.py run entries/jamshidi-2025 2>&1 | tail -15; date -u; ls executed/jamshidi-2025
```

```
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
741-                        help="a notebook that takes longer than this fails")
742-    parser.add_argument("--fresh", action="store_true",
743-                        help="run: execute even when the executed copies were made from the entry as it is now")
Sat Dec 26 10:34:55 UTC 2026
Installed kernelspec registry-jamshidi-2025 in executed/jamshidi-2025/.venv/share/jupyter/kernels/registry-jamshidi-2025
pass  reproduce_jamshidi_2025.ipynb  (2202 s)
pass  first_120_s.ipynb  (1349 s)
Sat Dec 26 11:34:11 UTC 2026
first_120_s.ipynb
reproduce_jamshidi_2025.ipynb
result.json
```

**Agent**

Both passed (37 and 22 min). Reading the outputs.

**Agent calls Bash**

```bash
cat > $TMPDIR/out.py <<'E'
import nbformat,sys
n=nbformat.read(sys.argv[1],4)
for c in n.cells:
    if c.cell_type=="code":
        print("=====",c.metadata.get("tags"))
        for o in c.outputs: print(o.get("text","") or o.get("data",{}).get("text/plain",""))
E
python $TMPDIR/out.py executed/jamshidi-2025/reproduce_jamshidi_2025.ipynb > $TMPDIR/f1.txt; python $TMPDIR/out.py executed/jamshidi-2025/first_120_s.ipynb > $TMPDIR/f2.txt
grep -v "after \|  own mean\|T3 before" $TMPDIR/f1.txt | head -c 24000
```

**Agent calls Bash**

```bash
sed -n "/claim:oos/,\$p" $TMPDIR/f1.txt; cat $TMPDIR/f2.txt
```

```
===== None
openneuro:ds007020/1.0.0: 947 files, 94 participants, 22 deceased, 72 living; 59 channels kept [0.1 min]

===== None
480 bands in the grid of reading (a), 4560 more in reading (b) [19.3 min]

===== ['sanity']
Channels per file: {63: 76, 64: 18} (the 64th is 'Resp', left out)
fs: {500.0: 94}
format: {'IEEE_FLOAT_32': 94}
orientation: {'MULTIPLEXED': 94}
reference: {'Pz': 94}
Resolution (uV per unit): {0.0488281}

Recording length (s):
                  count   mean   std    min    25%    50%    75%    max
survival_status                                                       
deceased          22.0  183.1  67.7  120.8  131.3  158.9  222.4  342.7
living            72.0  149.4  34.0  120.6  125.6  138.9  157.4  264.0

[... 316 more lines not kept]
```

```
===== ['claim:oos-five-channel-accuracy']
P2, seed +0: accuracy 52.7 [35.0, 65.4]; SD over comparisons 7.7 [5.0, 8.8]; sensitivity 28.6 [0.0, 57.1]; specificity 75.4 [56.0, 91.4]; AUC 0.57 [0.30, 0.69]; AUC over comparisons 0.57 [0.30, 0.69]; index deceased 0.41 [0.30, 0.60]; index living 0.42 [0.35, 0.46]
    accuracy within 83 +- 7: False; splits above 50%: 55.0%; splits at 83% or more: 0.0%; AUC within 0.80 +- 0.08: False; splits with AUC above 0.5: 60.0%
P2, seed +1000: accuracy 55.1 [35.9, 68.2]; SD over comparisons 8.5 [6.2, 8.9]; sensitivity 42.9 [0.0, 78.9]; specificity 64.9 [43.7, 86.0]; AUC 0.53 [0.32, 0.76]; AUC over comparisons 0.53 [0.32, 0.76]; index deceased 0.48 [0.32, 0.59]; index living 0.45 [0.37, 0.52]
    accuracy within 83 +- 7: False; splits above 50%: 65.0%; splits at 83% or more: 0.0%; AUC within 0.80 +- 0.08: False; splits with AUC above 0.5: 60.0%
P2, seed +2000: accuracy 49.0 [39.5, 67.8]; SD over comparisons 8.3 [6.3, 8.9]; sensitivity 28.6 [0.0, 71.4]; specificity 69.3 [51.7, 85.1]; AUC 0.46 [0.24, 0.68]; AUC over comparisons 0.47 [0.24, 0.68]; index deceased 0.43 [0.24, 0.57]; index living 0.43 [0.32, 0.49]
    accuracy within 83 +- 7: False; splits above 50%: 45.0%; splits at 83% or more: 0.0%; AUC within 0.80 +- 0.08: False; splits with AUC above 0.5: 45.0%
P2, seed +3000: accuracy 52.1 [36.8, 67.0]; SD over comparisons 8.3 [6.4, 8.9]; sensitivity 42.9 [6.8, 64.6]; specificity 68.4 [47.3, 84.4]; AUC 0.53 [0.34, 0.71]; AUC over comparisons 0.53 [0.34, 0.71]; index deceased 0.47 [0.28, 0.53]; index living 0.43 [0.37, 0.51]
    accuracy within 83 +- 7: False; splits above 50%: 60.0%; splits at 83% or more: 0.0%; AUC within 0.80 +- 0.08: False; splits with AUC above 0.5: 60.0%
P2, seed +4000: accuracy 48.8 [30.6, 67.4]; SD over comparisons 8.4 [4.3, 8.9]; sensitivity 28.6 [0.0, 64.6]; specificity 66.7 [53.4, 93.9]; AUC 0.54 [0.22, 0.74]; AUC over comparisons 0.54 [0.22, 0.74]; index deceased 0.45 [0.25, 0.55]; index living 0.45 [0.33, 0.
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dup.py <<'E'
import sys,os,numpy as np,pandas as pd;sys.path.insert(0,"entries/jamshidi-2025")
import leapd as L
from scipy.signal import sosfiltfilt,butter,welch
F=L.list_files();T=pd.read_pickle(os.environ["TMPDIR"]+"/table.pkl");Z=[];D=[]
s=butter(4,(1,40),"bandpass",fs=500,output="sos")
for i,sub,x in L.recordings(F,T): v=x[:60000,62];D.append(np.diff(v));Z.append(sosfiltfilt(s,v))
def top(Z):
    z=np.stack(Z);z=(z-z.mean(1,keepdims=True))/z.std(1,keepdims=True);r=z@z.T/z.shape[1];np.fill_diagonal(r,0);k=np.argsort(-abs(r).ravel())[::2][:4]
    return [(T.index[a//94],T.index[a%94],round(r.ravel()[a],3)) for a in k]
print("diff",top(D));print("1-40",top(Z))
a=T.index.get_loc(top(D)[0][0]);f,p=welch(D[a],500,nperseg=5000);print("peak freq of diff",f[p.argmax()],"power share 59-61",p[(f>59)&(f<61)].sum()/p.sum())
E
$TMPDIR/v/bin/python $TMPDIR/dup.py
```

```
diff [('sub-PD1881', 'sub-PD1681', np.float64(-0.713)), ('sub-PD1831', 'sub-PD1201', np.float64(0.579)), ('sub-PD1711', 'sub-PD1201', np.float64(-0.555)), ('sub-PD1681', 'sub-PD1451', np.float64(0.521))]
1-40 [('sub-PD1081', 'sub-PD1391', np.float64(0.109)), ('sub-PD1391', 'sub-PD1041', np.float64(-0.092)), ('sub-PD1391', 'sub-PD1941', np.float64(0.087)), ('sub-PD1941', 'sub-PD1651', np.float64(0.085))]
peak freq of diff 60.0 power share 59-61 0.8525662041937123
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ["TMPDIR"]+"/build.py";s=open(p).read()
def R(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
R("z = np.stack([np.diff(v[:60000, 0]) for v in raw[\"FCz\"]])","z = np.stack([sosfiltfilt(slow, v[:60000, 0]) for v in raw[\"FCz\"]])")
R("Largest correlation of FCz between two recordings, sample to sample changes over 120 s:","Largest correlation of FCz between two recordings, 1 to 40 Hz, first 120 s:")
R('''allin, _ = L.best_by_channel(''','''clean = liv[(loud.values[liv] < 2)]
judge(L.best_by_channel(X_a, range(C), dec, L.draw_living(L.rng(CLAIM, 4), clean, 22, 20))[0],
      f"Living patients drawn without the {len(liv) - len(clean)} recordings that exceed 1 mV SD on several channels")
allin, _ = L.best_by_channel(''')
R('''print(f"{len(grid)} bands in the grid of reading (a), {len(extra)} more in reading (b)", clock())
\'\'\'),''','''print(f"{len(grid)} bands in the grid of reading (a), {len(extra)} more in reading (b)", clock())
\'\'\'),
c(\'\'\'
print("Checksums of the files read (git-annex keys or git blobs):")
print("participants.tsv", files["participants.tsv"]["id"])
for s in table.index:
    print(s, files[L.eeg_name(s, "eeg.eeg")]["id"])
\'\'\'),''')
open(p,"w").write(s)
E
cat > $TMPDIR/texts.py <<'E'
import json,os
R={}
CL=[("table1-deceased-older-more-severe","blocked: data missing"),("table1-deceased-lower-moca","blocked: data missing"),("table1-no-difference-duration-ledd-sex","blocked: data missing"),
("fig1e-single-channel-loocv","not reproduced"),("fig1f-truncation-top5","not reproduced"),("fig1f-fcz-truncation","not reproduced"),("fig1f-p5-truncation","not reproduced"),("fig2ab-p5-truncation-auc","not reproduced"),
("oos-five-channel-accuracy","not reproduced"),("fig2cd-oos-five-channel-auc","not reproduced"),
("corr-top5-time-to-death","blocked: data missing"),("corr-all-channels","blocked: data missing"),("corr-out-of-sample","blocked: data missing"),("corr-channels-loocv-accuracy","not reproduced"),("corr-adjusted-for-covariates","blocked: data missing"),("corr-five-channel-set","blocked: data missing")]
R["HEAD"]="""# Reproducing Jamshidi et al. (2025) from OpenNeuro ds007020

**Paper.** Jamshidi S, Espinoza AI, Heinzman JT, May P, Uc EY, Narayanan NS, Dasgupta S (2025). Linear
predictive coding electroencephalography algorithms predict mortality in Parkinson's disease. *Clinical
Parkinsonism & Related Disorders*. [doi:10.1016/j.prdoa.2025.100409](https://doi.org/10.1016/j.prdoa.2025.100409).
The claims file was written from the published open access text (PMC12719220) and its three supplementary files.

**Dataset.** [OpenNeuro ds007020](https://openneuro.org/datasets/ds007020/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds007020.v1.0.0. The paper names OpenNeuro but no version; 1.0.0 is the only
snapshot. The checksums of the files read are printed after the loading cell.

**What the dataset holds.** One resting-state EEG and a living or deceased label for each of 94 patients
(72 living, 22 deceased), as in the paper. It holds no age, clinical score or time to death, and it does not mark which
44 patients formed the paper's balanced set or which 30 its training set.

**How the unnamed patients are handled.** The claims file prescribes random draws (O1 and O2, reading
(b)). Every number below is a median over draws with the central 95% range in brackets. Seeds come from
the claim's name, and each result is repeated under four more seeds. O1 to O7 and T1 to T3 are
the open details and readings listed in the claims file.

**Outside inputs.** None.

| Claim | Status |
|---|---|
""".replace("**Paper.**","Paper.").replace("**Dataset.**","Dataset.").replace("**What the dataset holds.**","What the dataset holds.").replace("**How the unnamed patients are handled.**","How the unnamed patients are handled.").replace("**Outside inputs.**","Outside inputs.")+"\n".join(f"| {c} | {'blocked' if 'blocked' in o else 'tested'} |" for c,o in CL)
R["SANITY"]="""The counts (72 living, 22 deceased), the sampling rate (500 Hz), the Pz reference and the 59 channels
left after the paper's exclusions agree with the paper. Amplitudes are plausible for scalp EEG in microvolts (median SD
25 uV). Recordings last 121 to 343 s, where the paper speaks of two minutes, so readings with the whole
recording and with its first 120 s are both run (O5). Two recordings have large artefacts on many channels
(sub-PD1391 and sub-PD1861). No recording is deposited twice: all checksums differ, and in the EEG band
no two recordings share a signal. There are no trials or events to align."""
R["LAYOUT"]="""The paper reports one set of 59 channels for all patients, with PO3 and PO4. Only 8 recordings have these
electrodes. The other 86 have I1, I2 and Iz at the same places in the file. The names fit the signals: the electrode called
Iz follows Oz (r 0.91) and not F7 (0.12), while FT9 does the opposite (0.23 and 0.64), and I1 and I2 are
less like P5 and P6 than PO3 and PO4 are.

Assumption: channels are taken by their place in the file, so "PO3" and "PO4" below are I1 and I2 in 86
recordings. No other choice gives 59 channels in 44 patients, as only 5 of the 22 deceased have PO3 and
PO4. It bears on PO3 and PO4 only."""
R["CONTROL"]="""The classifier separates simulated groups without error, and with real signals it tells electrodes at
different sites apart in different patients with a best accuracy of 89 to 98% (medians), so it can find a difference that is
there. Its best accuracy must still be read against chance, which the next section gives, because the search
takes the best of 21,600 tuples on the same patients."""
R["fig1e"]="""not reproduced.** The lowest channel has a best leave-one-out accuracy of 75.0% [72.7, 77.3], where the
claim needs 83.9% or more, and no channel reaches 100% in the median draw, where the paper has 39 of 59. The
five seeds give 75.0% each. Every other reading fails both parts too: with own means the lowest channel is at
75.0%, and with the wide grid at 81.8% [79.5, 81.8], one patient short of the bound. The first 120 s give the
same (`first_120_s.ipynb`).

The accuracies are at the level of chance for this search. Groups of 22 and 22 patients drawn without regard to
their label give a median channel of 79.5%, as the true labels do (79.5%); the means over channels are 80.7% and
79.5%. Leaving nobody out raises the median channel to 93.2% and still gives no channel 100% in
the median draw."""
R["top5"]="""not reproduced.** With the reported tuples no channel of the five stays at or above 65.4%. Median
accuracy is 47.7 to 56.8% at every length, near the 50% of guessing. In all 24 readings no channel
passes; the highest of the lowest accuracies is 59.1% (PO4, planes that include the tested patient). No draw of 1,000 has
three passing channels, and the five seeds agree. PO4 rests on the assumption about electrode places; the other four channels do not."""
R["fcz"]="""not reproduced.** FCz with the reported tuple gives 47.7, 47.7, 47.7 and 52.3% at 100, 90, 66 and 50% of the
recording, against 100, 97.7, 84.1 and 81.8% in the paper. None of the 24 readings is within 10% at full length, and the
best of 1,000 draws reaches 68.2% (72.7% under other seeds). A tuple searched again on each draw starts at 81.8%, which is the level the search
reaches by chance, and falls to 75.0% at half length."""
R["p5"]="""not reproduced.** P5 with the reported tuple gives 50.0% at all four lengths, against 100, 100, 81.8 and 72.7%
in the paper. None of the 24 readings is within 10% at full length, and the best of 1,000 draws reaches 70.5% (77.3% under
other seeds). A tuple searched again on each draw gives 79.5, 75.0, 71.6 and 71.6%. The two values at 66 and 50% that this
variant brings near the paper's do not count, as the full-length value is far from 100%."""
R["auc"]="""not reproduced.** The areas are 0.47, 0.47, 0.50 and 0.48, against 1.00, 1.00, 0.89 and 0.74. No reading
brings the full-length area within 0.1 of 1.00; the highest median in any reading is 0.61, with planes that include the
tested patient. The median index is about 0.50 in both groups at every length, so the groups are not distinct with this tuple."""
R["oos"]="""not reproduced.** With tuples searched on each training set (P2) the mean accuracy is 52.7% [35.0,
65.4], against 83%. The five seeds give 48.8 to 55.1%. It is above 50% in 45 to 65% of splits, where partial reproduction needs 95%, and no
split of the 100 reaches 83%. The same search reaches 86.7% on the training patients. The reported tuples
(P1) give 49.0% [30.1, 68.9] over 1,000 splits, and none of those reaches 83%. Own means, the first 120 s, the wide grid and the 2020
code's way to combine channels give 45.3 to 54.2%. The SD over the 10,000 comparisons is 7.7 points, close to the paper's
7, but that spread is mostly set by comparing 7 with 7. PO4 rests on the assumption about electrode places."""
R["oosauc"]="""not reproduced.** The area is 0.57 [0.30, 0.69] with searched tuples (0.46 to 0.57 over the five seeds)
and 0.49 with the reported ones, against 0.80. It is above 0.5 in 45 to 60% of splits, where partial reproduction needs 95%. Both ways to read
the curve agree to 0.01. The median indices of the two groups are 0.41 and 0.42."""
R["corrch"]="""not reproduced.** The searched accuracies of the seven channels are 79.5 to 81.8%, none within 10% of
the paper's 97.7 and 100%, under all five seeds. The wide grid gives 84.1 to 86.4%, also outside. At the tuples the paper
chose for correlation the accuracies are 45.5 to 59.1%."""
R["SUMMARY"]="""## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| {c} | {o} |" for c,o in CL)+"""

On these data the living or deceased label could not be told from the EEG with this method. The best leave-one-out
accuracy of a full search is what shuffled groups give, and accuracy on patients left out of the
training is about 50%.

How the analysis differs from the paper's.

- The paper does not name the 22 living patients of its balanced set or the 30 of its training set, and the
  dataset does not mark them. Random draws are used. A particular choice of patients could do better than these
  draws, but none of the draws came near the paper's values.
- The steps of the search grid are not in the paper. Two grids are run.
- The paper's cleaning of the signals (FASTER, pop_rejchan) has no stated settings. Signals are used as
  deposited, without the four channels the paper drops.
- PO3 and PO4 are I1 and I2 in 86 recordings (assumption, see the data check).
- The wide grid uses the filter's gain on the Welch spectrum in place of filtering, which would take over three
  hours. On 60 bands the two give the same median and lowest accuracies.
- The paper's own code was not found.

What was found about the dataset.

- It has no age, clinical score or time to death, so eight claims cannot be tested.
- 86 of 94 recordings have I1, I2 and Iz where the paper has PO3, PO4 and FT9.
- It does not mark the patients of the balanced and training sets, nor the two minutes analysed.
- The deceased were recorded earlier than the living (AUC of the date 0.78) and for longer (0.65).
- The README speaks of healthy controls; there are none.
- Channels with large artefacts are marked good."""
R["HEAD2"]="""# Jamshidi et al. (2025) from OpenNeuro ds007020: the searches on the first 120 s

A companion to `reproduce_jamshidi_2025.ipynb`. The paper speaks of two minutes of EEG, and the recordings of
ds007020 (snapshot 1.0.0, doi:10.18112/openneuro.ds007020.v1.0.0, the only one) last 121 to 343 s without a mark for the part
that was analysed. The main notebook uses whole recordings. This one repeats the hyperparameter searches on the first 120 s (open
detail O5, reading (b)), for the claims fig1e-single-channel-loocv, corr-channels-loocv-accuracy,
oos-five-channel-accuracy and fig2cd-oos-five-channel-auc. The other claims' results on the first 120 s are in the main notebook.
The draws and seeds are the same."""
R["n2a"]="""not reproduced on the first 120 s either.** The lowest channel is at 75.0% with the grid of reading (a) and at 81.8%
with the wide grid, below the 83.9% the claim needs, and no channel reaches 100% in the median draw. The seven channels of
corr-channels-loocv-accuracy are at 78.4 to 86.4%, all more than 10% below the paper's values."""
R["n2b"]="""not reproduced on the first 120 s either.** Mean out-of-sample accuracy is 46.2 to 52.5% and the ROC area 0.51 to
0.54 over the four readings, against 83% and 0.80, while the training accuracy is 86.7 to 93.3%."""
R["SUMMARY2"]="""## Summary

Using the first 120 s in place of the whole recording changes no outcome. A failure to reproduce here may be a
failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method in the
main notebook."""
json.dump(R,open(os.environ["TMPDIR"]+"/results.json","w"))
readme="""# Jamshidi et al. (2025) from OpenNeuro ds007020

Tests the findings of [Jamshidi et al. (2025)](https://doi.org/10.1016/j.prdoa.2025.100409) on
[OpenNeuro ds007020](https://openneuro.org/datasets/ds007020/versions/1.0.0), which holds one resting-state EEG and a
living or deceased label for each of 94 patients with Parkinson's disease.

| Claim | Outcome |
|---|---|
| Single-channel leave-one-out accuracy, most channels at 100% and the lowest about 93% | Not reproduced |
| Five channels stay strong when recordings are shortened | Not reproduced |
| FCz accuracy at four lengths | Not reproduced |
| P5 accuracy at four lengths | Not reproduced |
| P5 ROC areas at four lengths | Not reproduced |
| Five-channel out-of-sample accuracy of 83% | Not reproduced |
| Five-channel out-of-sample ROC area of 0.80 | Not reproduced |
| Channels that correlate with time to death classify almost without error | Not reproduced |
| Clinical differences between the groups (three claims) | Blocked: data missing |
| Correlations with time to death (five claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

The paper does not say which living patients formed its balanced set of 44 or its training set of 30, and the
dataset does not mark them, so results are medians over random draws. The best accuracy the search finds equals
what it finds with shuffled groups. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/jamshidi-2025-01.yaml`](../../attempts/jamshidi-2025-01.yaml).

Checks made on the data: counts of patients, sampling rate, reference, units and amplitude ranges, recording lengths and
dates, recordings deposited twice (none), electrode names against the signals, and whether the classifier finds
differences that are there (simulated groups, and electrodes at different sites).

- `reproduce_jamshidi_2025.ipynb`: the analysis, about 40 minutes.
- `first_120_s.ipynb`: the searches again on the first 120 s of each recording, about 25 minutes.
- `leapd.py`: loading, the linear prediction features, the classifier and its exhaustive search. Other notebooks on
  this dataset can import it.
"""
open("entries/jamshidi-2025/README.md","w").write(readme)
E
python $TMPDIR/texts.py; python $TMPDIR/build.py; sed -i 's/runtime_minutes: 45/runtime_minutes: 38/;s/runtime_minutes: 30/runtime_minutes: 23/' entries/jamshidi-2025/entry.yaml
grep -nE "—|\brather\b|TO WRITE|to write" -r entries/jamshidi-2025 | cut -c1-160; grep -n '^    \(def _\|"""\)' /dev/null; python tools/entry.py check entries/jamshidi-2025; sed -n '/"findings": {/,/^    },/p' schemas/attempt.schema.json | grep -v description | head -120; grep -n "P5\|FCz" $TMPDIR/f1.txt | head -5; grep "T3\|own mean" $TMPDIR/f1.txt | grep -oE "0\.6[0-9] \[" | sort | uniq -c
```

```
0 error(s)
          "findings": {
            "type": "array",
            "items": {
              "type": "object",
              "additionalProperties": false,
              "required": [
                "finding",
                "agrees"
              ],
              "properties": {
                "finding": {
                  "type": "integer",
                  "minimum": 1
                },
                "agrees": {
                  "type": "boolean"
                },
                "severity": {
                  "enum": [
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os,re
T=os.environ["TMPDIR"];f=open(T+"/f1.txt").read()
def tab(tag):
    b=f.split(f"===== ['{tag}']")[1].split("=====")[0];return [[float(x) for x in re.findall(r"([\d.]+) \[",l)] for l in b.splitlines() if re.match(r"\s+T[123] ",l)]
for t in ("claim:fig1f-fcz-truncation","claim:fig1f-p5-truncation","claim:fig2ab-p5-truncation-auc"):
    r=tab(t);print(t,len(r),"max",max(max(x) for x in r),"max full",max(x[0] for x in r))
b=f.split("['claim:fig1f-truncation-top5']")[1].split("=====")[0]
r=[[float(x) for x in l.split()[-6:-1]] for l in b.splitlines() if re.match(r"\s+T[123] ",l)];print(len(r),max(max(x) for x in r))
p=T+"/texts.py";s=open(p).read()
def R(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
R("which is the level the search\nreaches by chance, and falls","close to the 79.5% the median channel\nreaches by chance, and falls")
R(" The SD over the 10,000 comparisons is 7.7 points, close to the paper's\n7, but that spread is mostly set by comparing 7 with 7."," The SD over the 10,000 comparisons is 7.7 points, close to the paper's\n7.")
R("chose for correlation the accuracies are 45.5 to 59.1%.","chose for correlation the accuracies are 45.5 to 59.1%, and 40.9 to 59.1% on the first 120 s.")
R("which would take over three\n  hours","which would take about three\n  hours")
open(p,"w").write(s)
E
python $TMPDIR/texts.py; python $TMPDIR/build.py; python tools/entry.py check entries/jamshidi-2025; date -u
```

```
claim:fig1f-fcz-truncation 24 max 56.8 max full 54.5
claim:fig1f-p5-truncation 24 max 59.1 max full 59.1
claim:fig2ab-p5-truncation-auc 24 max 0.61 max full 0.61
24 59.1
0 error(s)
Sat Dec 26 11:36:45 UTC 2026
```

**Agent**

Now the attempt record, so the final `all` run validates everything together.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,os
NB="reproduce_jamshidi_2025.ipynb"
O1="Which 22 living patients form the balanced 44 is not in the paper or the dataset, so random draws of 22 are used (O1, reading b), and results are medians over draws."
O2="Which 30 patients form the training set is not in the paper or the dataset, so random splits of 15 and 15 are used (O2, reading b)."
O6="Signals are used as deposited, without the four channels the paper drops. The Methods (EEG data collection and preprocessing) name FASTER and pop_rejchan without settings (O6)."
O3="The search grid's steps are not in the paper. Both grids of O3 are run; the extra bands of the wide grid use the filter's gain on the Welch spectrum in place of filtering, which would take about three hours. On 60 bands the two ways give the same median and lowest best accuracies."
PO4="Assumption. Electrodes are taken by their place in the file, so PO4 is the electrode named I2 in 86 of 94 recordings. The Methods (LOOCV classification, paragraph 1) use one set of 59 channels for all patients and Table A1 lists PO3 and PO4 in it, and only 5 of the 22 deceased have an electrode named PO4, so no other choice gives the paper's 44 patients."
PAD="The filter's edge padding (that of scipy's sosfiltfilt) is a standard choice."
def nr(c,notes,dev,measured=None,assumed=False):
    d=dict(claim=c,outcome="not_reproduced",notebook=NB,output="claim:"+c)
    if measured is not None:d["measured"]=measured
    if assumed:d["assumed"]=True
    d["notes"]=notes;d["deviations"]=dev;return d
def bl(c,notes):return dict(claim=c,outcome="blocked",blocked_by="data_missing",notes=notes)
LOOK=" The lab's Datasets page, which the paper names beside OpenNeuro, had no entry for this paper on 2026-12-26."
TAB="participants.tsv holds only the living or deceased label, and the README says no other clinical or demographic information is shared."
TTD="The days from EEG to death are not in the dataset, which holds only the living or deceased label."
Q=" Questions for the paper's authors are in the findings."
out=[
bl("table1-deceased-older-more-severe",TAB+" Age, Hoehn-Yahr stage and UPDRS III are missing."+LOOK+" The group sizes, 72 living and 22 deceased, match Table 1."),
bl("table1-deceased-lower-moca",TAB+" MoCA is missing."+LOOK),
bl("table1-no-difference-duration-ledd-sex",TAB+" Disease duration, LEDD and sex are missing."+LOOK),
nr("fig1e-single-channel-loocv","The lowest of 59 channels has a best leave-one-out accuracy of 75.0% (central 95% range over 20 draws 72.7 to 77.3), below the 83.9% the tolerance allows, and no channel is at 100% in the median draw. The median channel is at 79.5%. The five seeds give a lowest channel of 75.0% each. Own means (O4 b) give 75.0%, the wide grid (O3 b) 81.8% (79.5 to 81.8), which is one patient short of the bound, and the first 120 s (O5 b, first_120_s.ipynb) 75.0 and 81.8%; no reading has a channel at 100% in the median draw. The search takes the best of 21,600 tuples on the same 44 patients, and groups drawn without regard to the label reach as much (median channel 79.5%, mean over channels 79.5% against 80.7% for the true labels). With nobody left out, a variant, the median channel is at 93.2% and the lowest at 88.6%. The 22 living patients recorded first give a lowest channel of 72.7%. The classifier separates simulated groups at 100%, and electrodes at different sites at 88.6 to 97.7%. CLEANVAR"+Q,
 [O1,O3,O6,PAD,"Electrodes are taken by their place in the file, so PO3 and PO4 are I1 and I2 in 86 of 94 recordings. This touches 2 of 59 channels and cannot change the outcome."],75.0),
nr("fig1f-truncation-top5","With the reported tuples, median accuracy over 1,000 draws is 47.7 to 56.8% for the five channels at all four lengths, where 65.4% is needed. No channel passes in any of the 24 readings (T1 to T3, cut before or after filtering, O4, O5); the highest of the lowest accuracies is 59.1%, for PO4 with planes that include the tested patient. In no draw do three channels pass. The five seeds agree. Without PO4, whose electrode is an assumption, the other four channels fail as well, so the outcome does not depend on it."+Q,
 [O1,PO4,O6,PAD,"The Methods do not say how the kept hyperplanes join with leave-one-out. T1 is the main reading, and T2, T3 and both orders of cutting and filtering are run."],assumed=True),
nr("fig1f-fcz-truncation","With the reported tuple FCz gives 47.7, 47.7, 47.7 and 52.3% (medians over 1,000 draws). No reading of 24 is within 10% at full length (highest median 54.5%), and the best draw reaches 68.2% (72.7% under other seeds). The five seeds give 47.7 to 50.0% at full length. A tuple searched again on each of 20 draws gives 81.8, 79.5, 75.0 and 75.0%, where the full-length value is close to what the search reaches by chance (median channel 79.5%)."+Q,
 [O1,O6,PAD],[47.7,47.7,47.7,52.3]),
nr("fig1f-p5-truncation","With the reported tuple P5 gives 50.0% at all four lengths (medians over 1,000 draws). No reading of 24 is within 10% at full length (highest median 59.1%), and the best draw reaches 70.5% (77.3% under other seeds). The five seeds give 47.7 to 50.0% at full length. A tuple searched again on each of 20 draws gives 79.5, 75.0, 71.6 and 71.6%."+Q,
 [O1,O6,PAD],[50.0,50.0,50.0,50.0]),
nr("fig2ab-p5-truncation-auc","The areas are 0.47, 0.47, 0.50 and 0.48 (medians over the draws of fig1f-p5-truncation), and 0.47 to 0.48 at full length over the five seeds. The highest median at full length in any reading is 0.61, with planes that include the tested patient. The median index is about 0.50 in both groups at every length. A tuple searched again on each of 20 draws gives 0.78, 0.75, 0.75 and 0.75."+Q,
 [O1,O6,PAD],[0.47,0.47,0.50,0.48]),
nr("oos-five-channel-accuracy","P2, tuples searched on each training set, gives a mean accuracy of 52.7% (35.0 to 65.4 over 20 splits), with an SD over the 10,000 comparisons of 7.7 points, sensitivity 28.6% and specificity 75.4%. The five seeds give 52.7, 55.1, 49.0, 52.1 and 48.8%. Accuracy is above 50% in 45 to 65% of splits (95% is needed for partial reproduction) and no split of 100 reaches 83%, though training accuracy is 86.7%. Drawing among tied tuples gives 54.2%. P1, the tuples of Table A2, gives 49.0% (30.1 to 68.9 over 1,000 splits; 48.8 to 49.4 over seeds), with no split at 83% under the claim's seed. P1 is not strictly out of sample, as its tuples were chosen on patients who may be in the test set. The tuples of PO4 and CP4 in Table A2 equal those of the 44-patient analysis, so they may have been chosen on all 44. Other readings (own means, first 120 s, wide grid) and the 2020 code's way to combine channels give 45.3 to 54.2%. Choosing the five channels again on each training set was not run."+Q,
 [O2,PO4,O3,O6,PAD,"P2 keeps the first of tied tuples in the order of the 2020 code's loops (O7), and the spread over the ties is shown.","With own means the index of FC5 at order 3 and dimension 2 is undefined, so that variant of P1 uses four channels."],52.7,True),
nr("fig2cd-oos-five-channel-auc","The area over the 7 deceased and 57 living test patients is 0.57 (0.30 to 0.69) with searched tuples, and 0.57, 0.53, 0.46, 0.53 and 0.54 over the five seeds; the mean over the comparisons agrees to 0.01. It is above 0.5 in 45 to 60% of splits, where 95% is needed for partial reproduction. The reported tuples give 0.49. The median indices are 0.41 (deceased) and 0.42 (living)."+Q,
 [O2,PO4,O3,O6,PAD],0.57,True),
bl("corr-top5-time-to-death",TTD+LOOK),
bl("corr-all-channels",TTD+LOOK),
bl("corr-out-of-sample",TTD+LOOK),
nr("corr-channels-loocv-accuracy","Searched for accuracy, the lowest of C1, AFz, AF7, AF4 and P6 is at 79.5%, F4 at 79.5% and Cz at 80.7% (medians over 20 draws). None of the seven channels is within 10% under any of the five seeds. The wide grid gives 84.1 to 86.4%, and the first 120 s 78.4 to 86.4%, all outside. At the tuples the paper chose for correlation the accuracies are 45.5 to 59.1% over 1,000 draws. That these channels correlate with time to death cannot be tested."+Q,
 [O1,O3,O6,PAD],[79.5,79.5,80.7]),
bl("corr-adjusted-for-covariates",TTD+" Age, UPDRS III and MoCA are missing too."+LOOK),
bl("corr-five-channel-set",TTD+LOOK)]
f=lambda kind,sev,st,tag=None,about=None:{k:v for k,v in dict(kind=kind,about=about,severity=sev,statement=st,notebook=NB if tag else None,output=tag).items() if v}
finds=[
f("data_missing","major","The dataset holds no age, sex, disease duration, Hoehn-Yahr stage, UPDRS III, LEDD, MoCA or days from EEG to death. The README says so. Eight of the paper's findings, on clinical differences and on the correlation with time to death, cannot be tested.","finding-no-clinical-data"),
f("other","major","86 of the 94 recordings, 17 of the 22 deceased among them, have electrodes I1, I2 and Iz at the places where the other 8 have PO3, PO4 and FT9. The signals fit these names (Iz follows Oz with r 0.91, FT9 with 0.23). The paper reports results for PO3 and PO4 as part of one set of 59 channels in all patients, and PO4 is in its five-channel classifier, but only 8 recordings have these electrodes.","finding-electrode-layout","data"),
f("selection_undocumented","major","The dataset does not mark which 22 living patients form the paper's balanced set of 44, which 30 patients form its training set, or which two minutes of recordings of 121 to 343 s were analysed. Every classification result of the paper rests on these choices.","finding-no-clinical-data","data"),
f("other","minor","Deceased and living patients differ in when and how long they were recorded. The deceased were recorded earlier (area under the curve 0.78 for the date alone), 18 living patients were recorded after the last deceased one, and recordings of the deceased are longer (0.65). A classifier that picks up changes in the recording set-up could separate the groups for this reason.","finding-length-and-date","data"),
f("metadata_error","minor","The README says the dataset contains patients and age-matched healthy control subjects. participants.tsv has 72 living and 22 deceased patients and no control group.","finding-readme-controls"),
f("metadata_insufficient","minor","Channels with large artefacts are marked good in channels.tsv. In sub-PD1391 FC5 and FC3 range over more than 300 mV. The paper calls some channels noisy, but the files do not mark any.","finding-artefacts"),
f("methods_unavailable",None,"The paper promises its essential analysis codes on the lab's site and OpenNeuro. Neither has them (2026-12-26)."),
f("methods_unavailable",None,"Questions for the paper's authors. Which 22 living patients form the balanced 44, and which 15 deceased and 15 living the training 30? Which two minutes of each recording were used? What were the steps of the search over cutoffs, and what accuracy was maximized on the training set? Was the tested patient left out of both hyperplanes when the 100% accuracies were computed, and how were the kept hyperplanes combined with leave-one-out in the truncation analysis? What did FASTER and pop_rejchan remove, and was any other filter or re-referencing applied? For the 86 recordings with I1, I2 and Iz, which electrodes are the PO3 and PO4 of the paper?"),
f("paper_inconsistency",None,"The lowest single-channel accuracy is 93.33% in the Results and 93.182% in Table A1, and only the second is possible with 44 patients. P6 has 100% in the Results and 95.455% in Table A1. The class is called death within three years, but the median time to death of the 22 deceased is 45 months."),
]
rec=dict(schema_version=3,id="jamshidi-2025-01",datasets=[dict(archive="openneuro",id="ds007020",version="1.0.0",doi="10.18112/openneuro.ds007020.v1.0.0",relation="primary")],
 paper="doi:10.1016/j.prdoa.2025.100409",date="2026-12-26",entry="jamshidi-2025",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/51930755262")),
 outcomes=out,findings=finds)
s=yaml.safe_dump(rec,sort_keys=False,allow_unicode=True,width=100)
v=os.environ.get("CLEANVAR","")
s=yaml.safe_dump(yaml.safe_load(s.replace("CLEANVAR",v)) if not v else yaml.safe_load(yaml.safe_dump(rec).replace("CLEANVAR",v)),sort_keys=False,allow_unicode=True,width=100)
s=s.replace("date: '2026-12-26'","date: 2026-12-26")
open("attempts/jamshidi-2025-01.yaml","w").write(s)
E
python $TMPDIR/rec.py; python tools/entry.py check entries/jamshidi-2025; grep -nE "—|\brather\b" attempts/jamshidi-2025-01.yaml; head -30 attempts/jamshidi-2025-01.yaml; ls tests | head -30
```

```
0 error(s)
schema_version: 3
id: jamshidi-2025-01
datasets:
- archive: openneuro
  id: ds007020
  version: 1.0.0
  doi: 10.18112/openneuro.ds007020.v1.0.0
  relation: primary
paper: doi:10.1016/j.prdoa.2025.100409
date: 2026-12-26
entry: jamshidi-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 23 more lines not kept]
```

**Agent**

Record validates. Final full run; about an hour again, since the text edits changed the entry's hash.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/jamshidi-2025 2>&1 | tail -6; date -u
```

```
Sat Dec 26 11:37:41 UTC 2026
Installed kernelspec registry-jamshidi-2025 in executed/jamshidi-2025/.venv/share/jupyter/kernels/registry-jamshidi-2025
0 error(s)
pass  reproduce_jamshidi_2025.ipynb  (2250 s)
pass  first_120_s.ipynb  (1365 s)
Sat Dec 26 12:38:11 UTC 2026
```

**Agent**

Passed. Comparing this run's outputs with the numbers I wrote from the first run.

**Agent calls Bash**

```bash
python $TMPDIR/out.py executed/jamshidi-2025/reproduce_jamshidi_2025.ipynb > $TMPDIR/g1.txt; python $TMPDIR/out.py executed/jamshidi-2025/first_120_s.ipynb > $TMPDIR/g2.txt
diff <(grep -v '^$' $TMPDIR/f1.txt) <(grep -v '^$' $TMPDIR/g1.txt) | grep -v "^> sub-PD.*SHA256\|MD5E" | cut -c1-420; echo ---; diff <(grep -v '^$' $TMPDIR/f2.txt) <(grep -v '^$' $TMPDIR/g2.txt)
```

```
4c4,101
< 480 bands in the grid of reading (a), 4560 more in reading (b) [19.3 min]
---
> 480 bands in the grid of reading (a), 4560 more in reading (b) [19.8 min]
> ===== None
> Checksums of the files read (git-annex keys or git blobs):
> participants.tsv dffcc7e29cdeb34eb5bdc791791ec06007a6f499
28c125
< Largest correlation of FCz between two recordings, sample to sample changes over 120 s: 0.71
---
> Largest correlation of FCz between two recordings, 1 to 40 Hz, first 120 s: 0.11
84c181
< [23.2 min]
---
> [23.6 min]
149c246
< [31.5 min]
---
> [31.8 min]
154a252
[... 30 more lines not kept]
```

**Agent**

The numbers are identical. I'll add the clean-recordings variant to the record, build the handover package and run the last checks.

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ["TMPDIR"]+"/rec.py";s=open(p).read()
a=s.index('s=yaml.safe_dump(rec,sort_keys');b=s.index("s=s.replace(\"date: '2026")
s=s[:a]+'''for o in out: o["notes"]=o["notes"].replace("CLEANVAR","Drawing the living patients without the two recordings with large artefacts on several channels also gives a lowest channel of 75.0%.")
s=yaml.dump(rec,Dumper=type("D",(yaml.SafeDumper,),{"ignore_aliases":lambda *a:True}),sort_keys=False,allow_unicode=True,width=100)
'''+s[b:]
open(p,"w").write(s)
E
python $TMPDIR/rec.py; grep -c "CLEANVAR\|&id\|\*id" attempts/jamshidi-2025-01.yaml; python tools/entry.py check entries/jamshidi-2025; python tools/entry.py run entries/jamshidi-2025 | tail -3; python tools/entry.py handover entries/jamshidi-2025; ls -R executed/jamshidi-2025/handover; python tools/claims_check.py --help 2>/dev/null | head -5; git status --short; git diff --stat; date -u; grep -c "Result:" executed/jamshidi-2025/handover/*.ipynb
```

```
0
0 error(s)
pass  reproduce_jamshidi_2025.ipynb  (2250 s, reused)
pass  first_120_s.ipynb  (1365 s, reused)
reused the executed copies of 2026-12-26 12:38 UTC: nothing the run reads has changed since (hash ebac430d00e6). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/jamshidi-2025/handover
executed/jamshidi-2025/handover:
first_120_s.ipynb
jamshidi-2025.yaml
leapd.py
reproduce_jamshidi_2025.ipynb
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
git status --short --ignored entries/jamshidi-2025; ls -la entries/jamshidi-2025 scripts .bashrc | head -20
```

```
?? entries/jamshidi-2025/
!! entries/jamshidi-2025/__pycache__/
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 26 09:52 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 26 09:52 scripts

entries/jamshidi-2025:
total 172
drwxr-xr-x   3 runner runner  4096 Dec 26 11:36 .
drwxr-xr-x 574 runner runner 20480 Dec 26 10:06 ..
-rw-r--r--   1 runner runner  2272 Dec 26 11:36 README.md
drwxr-xr-x   2 runner runner  4096 Dec 26 10:27 __pycache__
-rw-r--r--   1 runner runner  1143 Dec 26 11:36 entry.yaml
-rw-r--r--   1 runner runner  7255 Dec 26 11:36 first_120_s.ipynb
-rw-r--r--   1 runner runner 28810 Dec 26 10:27 leapd.py
-rw-r--r--   1 runner runner 45510 Dec 26 11:36 reproduce_jamshidi_2025.ipynb
-rw-r--r--   1 runner runner    34 Dec 26 10:27 requirements.in
-rw-r--r--   1 runner runner 37839 Dec 26 10:34 requirements.lock.txt
```

**Agent**

# Attempt jamshidi-2025-01: report

The attempt is finished: 8 of the 16 claims were tested and none was reproduced; the other 8 are blocked. The entry passes its checks, both notebooks ran from a clean environment, and the handover package is built. I have not verified my own work.

## 1. Outcomes

| Claim | Outcome | Measured (paper) |
|---|---|---|
| fig1e-single-channel-loocv | not reproduced | lowest channel 75.0% (93.2); 0 of 59 channels at 100% (39) |
| fig1f-truncation-top5 | not reproduced, assumed | medians 47.7 to 56.8% (65.4% needed) |
| fig1f-fcz-truncation | not reproduced | 47.7, 47.7, 47.7, 52.3% (100, 97.7, 84.1, 81.8) |
| fig1f-p5-truncation | not reproduced | 50% at all four lengths (100, 100, 81.8, 72.7) |
| fig2ab-p5-truncation-auc | not reproduced | 0.47, 0.47, 0.50, 0.48 (1.00, 1.00, 0.89, 0.74) |
| oos-five-channel-accuracy | not reproduced, assumed | 52.7% (83) |
| fig2cd-oos-five-channel-auc | not reproduced, assumed | 0.57 (0.80) |
| corr-channels-loocv-accuracy | not reproduced | 79.5 to 81.8% (97.7 to 100) |
| table1 (3 claims) | blocked, `data_missing` | no clinical data |
| corr-top5, corr-all-channels, corr-out-of-sample, corr-adjusted, corr-five-channel-set | blocked, `data_missing` | no time to death |

- **Same outcome throughout:** every reading I ran and all five seeds give these outcomes. The closest is the wide search grid, whose lowest channel is at 81.8%, one patient short of the bound.
- **Chance level:** groups drawn without regard to the label give the same median-channel accuracy as the true labels (79.5%).
- **Controls:** the classifier separates simulated groups at 100%. It tells electrode sites apart with a best accuracy of 89 to 98%.

## 2. Dataset, assumptions and questions

**Found about the data**
- There are no clinical scores and no days to death.
- 86 of 94 recordings have electrodes I1, I2 and Iz where the paper has PO3, PO4 and FT9. The signals fit the file's names.
- The balanced 44, the training 30 and the two minutes analysed are not marked.
- The deceased were recorded earlier (AUC 0.78 for date alone) and for longer (0.65).
- The README mentions healthy controls, but there are none.
- Channels with large artefacts are marked "good".

**Not in the record, for you to decide:** the files carry full recording dates and times, all on weekdays, while the README calls the data fully de-identified. I could not tell whether the dates were shifted. You may want to raise this with the data owner privately.

**Assumption:** channels are taken by their place in the file, so PO4 is the electrode named I2 in 86 recordings. This affects the three claims marked "assumed". The top-five claim fails without PO4 too.

**Questions for the paper's authors** (in the findings):
- Which patients form the 44 and the 30, and which two minutes were used?
- What were the search steps, and which accuracy was maximized in training?
- Was the tested patient left out of both hyperplanes, and how was that done in the truncation analysis?
- What artefact handling was applied?
- Which electrodes are the paper's PO3 and PO4?

**Questions to a reader:** none.

## 3. Protocol points

1. **File ids in the header.** Listing the `id` of every file read is impractical for 94 recordings. A cell after loading prints the ids of the recordings and `participants.tsv`; ids of the small header files are not listed.
2. **When to set `assumed`.** The protocol does not say whether random draws prescribed by the criterion count as an assumption. I treated them as deviations only.
3. **One notebook per outcome.** A claim whose readings span two notebooks does not fit the single `notebook` field. The record points to the main one and the notes name the other.
4. **Text edits force a full re-run.** Conclusions need the numbers first, so the hour-long run was done twice.
5. **Wide search grid.** Exact filtering would take about three hours. I computed the extra bands from the signal's spectrum and compared 60 of them with exact filtering. The median and lowest accuracies matched, but single channels differ (SD 3.5 points).
6. **Undefined case.** With each vector's own mean removed, the paper's FC5 setting has no defined index, so that variant uses four channels.
7. **Optional variant not run.** Choosing the five channels again on each training set was skipped, and the record says so.

## 4. Runtime and failures

- The final run took 38 and 23 minutes for the two notebooks. Its results matched the first full run exactly.
- An early version of the classifier lost precision in narrow low-frequency bands. I found this before any full run and replaced it with a proper SVD, checked against LAPACK and a brute-force search.
- `git status` shows sandbox placeholders at the repository root (`.bashrc`, `.mcp.json`, `scripts` and others). They are not mine and should not be committed. The files to commit are `entries/jamshidi-2025/` and `attempts/jamshidi-2025-01.yaml`.

## End of run

56 turns, 156 minutes, $7.78 at API prices, result: success.
