# mcguire-2014 · author · run 53058286685

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper entries docs docs/archives tools
```

```
<persisted-output>
Output too large (60.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3b09897-7edb-483a-b3a8-d54768a9ccee/tool-results/bv778nxsy.txt

Preview (first 2KB):
Fri Jan  1 00:08:37 UTC 2027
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
cat claims/mcguire-2014.yaml; cat docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (67KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3b09897-7edb-483a-b3a8-d54768a9ccee/tool-results/be2oihxj8.txt

Preview (first 2KB):
# Claims for McGuire, Nassar, Gold & Kable (2014), "Functionally Dissociable Influences on Learning
# Rate in a Dynamic Environment", Neuron, doi:10.1016/j.neuron.2014.10.013, on OpenNeuro ds003772.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the accepted author manuscript as served by PubMed Central (PMC4437663, JATS XML
# flattened), with the main text, the Experimental procedures, Tables 1 and 2, and the legends of
# Figures S1 to S5, Table S1 and Movie S1. It is not the copyedited version of record. Not supplied:
# the contents of Table S1 (clusters of each single GLM term) and every figure image, including the
# regression equation printed inside Figure 2C. No PDF was supplied. The Results name in words the
# regions Table S1 lists, and the claims rest on those words; no claim gives a number from Table S1.
# Code: the paper links no analysis code. It links two display toolboxes (MGL, SnowDots) and names
# FSL, AFNI, Matlab, Freesurfer and Paraview, which are general tools. No open detail is settled by
# code.
# Seen of the dataset: no data and no file listing. The registry's record of the match between paper
# and dataset (papers/match/openneuro-ds003772.yaml) was read. It says the dataset holds the scans
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/mcguire-2014.yaml"
}
```

```
1	# Claims for McGuire, Nassar, Gold & Kable (2014), "Functionally Dissociable Influences on Learning
2	# Rate in a Dynamic Environment", Neuron, doi:10.1016/j.neuron.2014.10.013, on OpenNeuro ds003772.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the accepted author manuscript as served by PubMed Central (PMC4437663, JATS XML
7	# flattened), with the main text, the Experimental procedures, Tables 1 and 2, and the legends of
8	# Figures S1 to S5, Table S1 and Movie S1. It is not the copyedited version of record. Not supplied:
9	# the contents of Table S1 (clusters of each single GLM term) and every figure image, including the
10	# regression equation printed inside Figure 2C. No PDF was supplied. The Results name in words the
11	# regions Table S1 lists, and the claims rest on those words; no claim gives a number from Table S1.
12	# Code: the paper links no analysis code. It links two display toolboxes (MGL, SnowDots) and names
13	# FSL, AFNI, Matlab, Freesurfer and Paraview, which are general tools. No open detail is settled by
14	# code.
15	# Seen of the dataset: no data and no file listing. The registry's record of the match between paper
16	# and dataset (papers/match/openneuro-ds003772.yaml) was read. It says the dataset holds the scans
17	# and task events of the 32 participants, four 120-trial runs each, and has no files of the
18	# follow-up eye-tracking session. No criterion was changed for that.
19	#
20	# Data the paper used (Experimental procedures).
[... 1001 more lines not kept]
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
cat docs/archives/openneuro.md; ls . paper entries docs tools entries/fouke-2025 questions 2>&1| head -80; wc README.md docs/design.md attempts/fouke-2025-01.yaml paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md docs/design.md | head -470; ls papers/author-notes papers/datasets questions 2>/dev/null | grep -i mcguire; ls claims | head -3; cat papers/datasets/mcguire-2014.yaml papers/match/openneuro-ds003772.yaml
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
[... 479 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 330,708p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la entries/fouke-2025 tools; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat entries/fouke-2025/README.md; cat tools/entry.py | head -420
```

```
<persisted-output>
Output too large (31.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3b09897-7edb-483a-b3a8-d54768a9ccee/tool-results/b4wrk0bui.txt

Preview (first 2KB):
entries/fouke-2025:
total 156
drwxr-xr-x   2 runner runner  4096 Dec 31 23:54 .
drwxr-xr-x 770 runner runner 32768 Dec 31 23:54 ..
-rw-r--r--   1 runner runner  2144 Dec 31 23:54 README.md
-rw-r--r--   1 runner runner   907 Dec 31 23:54 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 31 23:54 omr.py
-rw-r--r--   1 runner runner 79403 Dec 31 23:54 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 31 23:54 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 31 23:54 requirements.lock.txt

tools:
total 984
drwxr-xr-x  8 runner runner   4096 Dec 31 23:54 .
drwxr-xr-x 20 runner runner   4096 Jan  1 00:08 ..
drwxr-xr-x  2 runner runner   4096 Dec 31 23:54 __pycache__
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -330; nproc; free -g; df -h . $TMPDIR; which uv fsl afni 3dDeconvolve; uv --version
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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3b09897-7edb-483a-b3a8-d54768a9ccee/tool-results/ba93zl488.txt",
 "offset": 25,
 "limit": 110
}
```

```
25	We used fMRI to measure blood-oxygenation-level-dependent (BOLD) signal in 32 participants as they performed a modified predictive-inference task ( Nassar et al., 2010 ). Predictions were made in the context of a video game that required repeatedly positioning a bucket to catch bags of money that subsequently dropped from an unseen helicopter ( Fig. 1 ). We used two manipulations to affect both surprise and belief uncertainty: (1) Bag locations were sampled on each trial from a Gaussian distribution, with a standard deviation (noise) that was fixed to a high or low value in each 120-trial run; and (2) the mean of this distribution, representing the location of the helicopter, usually remained stable across trials but was occasionally resampled from a uniform distribution. In addition, each bag had either a high or neutral reward value (sampled with equal probability independently on each trial), which was revealed only after the prediction had been made. Participants could maximize their overall earnings by inferring the location of the helicopter and placing their bucket directly beneath it. Successful inference required flexible belief updating in response to changes in the helicopter’s location but stable belief maintenance across trials in which the helicopter remained stationary.
26	
27	## Behavioral results
28	
29	Multiple factors influenced belief-updating behavior. We measured belief updating as the adjustment in bucket position from one trial to the next. This update, when expressed as a fraction of the spatial prediction error—i.e., the difference between the previous, chosen bucket position and the subsequent bag position, or δ —can be thought of as a direct measure of learning rate (cf. Nassar et al., 2010 ). We analyzed behavior using linear regression models of belief updating. One explanatory variable was the trial-wise prediction error δ , which could account for a tendency to update bucket position toward the most recent bag location as a fixed f
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; grep -n "def \|^#\|MAX\|limit\|timeout" tools/entry.py | head -150; pwd; ls /home/runner/work/encore-registry/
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
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; python3 - <<'E'
import json,urllib.request
q='query{snapshot(datasetId:"ds003772",tag:"1.0.1"){description{Name ReferencesAndLinks HowToAcknowledge} files(recursive:true){filename size annexed directory id urls}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json","User-Agent":"python"})
d=json.load(urllib.request.urlopen(r))
json.dump(d,open("files.json","w"))
f=[x for x in d["data"]["snapshot"]["files"] if not x["directory"]]
print(d["data"]["snapshot"]["description"],len(f),sum(x["size"] for x in f)/1e9)
for x in f[:45]: print(x["filename"],x["size"],x["urls"][:1])
import collections,re
c=collections.Counter(re.sub(r"sub-\d+","sub-X",x["filename"]) for x in f)
for k,v in c.items(): print(k,v)
g={x["filename"]:x for x in f}
for n in g:
  if "/" not in n or ("sub-01" in n or "sub-001" in n) and (n.endswith("json") or n.endswith("run-1_events.tsv") or n.endswith("run-01_events.tsv")):
    print("=====",n); print(urllib.request.urlopen(g[n]["urls"][0]).read().decode()[:6000])
q2='query{dataset(id:"ds003772"){snapshots{tag created}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q2}).encode(),{"Content-Type":"application/json"})
print(urllib.request.urlopen(r).read())
E
```

```
<persisted-output>
Output too large (38.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3b09897-7edb-483a-b3a8-d54768a9ccee/tool-results/bcii7atjv.txt

Preview (first 2KB):
{'Name': 'Functionally dissociable influences on learning rate in a dynamic environment', 'ReferencesAndLinks': ['https://doi.org/10.1016/j.neuron.2014.10.013', 'McGuire, J. T., Nassar, M. R., Gold, J. I., & Kable, J. W. (2014). Functionally dissociable influences on learning rate in a dynamic environment. Neuron, 84(4), 870-881.'], 'HowToAcknowledge': None} 491 6.88476095
CHANGES 94 ['https://openneuro.org/crn/datasets/ds003772/objects/76524928f1f6c035ef0fa41f4093609767819187?filename=CHANGES']
README 247 ['https://openneuro.org/crn/datasets/ds003772/objects/3b5bea81d40ec4302b70ed0700a95d35b94b2566?filename=README']
dataset_description.json 606 ['https://openneuro.org/crn/datasets/ds003772/objects/0b2ca43429705fe261a101785b9bd3836e144111?filename=dataset_description.json']
.gitattributes 284 ['https://openneuro.org/crn/datasets/ds003772/objects/cbe8be6ae0096250c16bdc3640e50742989569e1?filename=.gitattributes']
T1w.json 375 ['https://openneuro.org/crn/datasets/ds003772/objects/8edefe330db8757c8889a3765a0ccbfa27894d7f?filename=T1w.json']
participants.json 271 ['https://openneuro.org/crn/datasets/ds003772/objects/23d39798c673007ff4f9fd085395018ecab84665?filename=participants.json']
participants.tsv 543 ['https://openneuro.org/crn/datasets/ds003772/objects/02f80e26aa98c88a9641f6f60fd94520d3802695?filename=participants.tsv']
task-changepoint_bold.json 1098 ['https://openneuro.org/crn/datasets/ds003772/objects/1603ddb277094a91d8af0e8a6556a1e263e7c27a?filename=task-changepoint_bold.json']
task-changepoint_events.json 1171 ['https://openneuro.org/crn/datasets/ds003772/objects/47e387927c921934acac297d184f379c919f34a6?filename=task-changepoint_events.json']
sub-us2142/func/sub-us2142_task-changepoint_run-1_bold.nii.gz 55305697 ['https://s3.amazo
[... 3 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3b09897-7edb-483a-b3a8-d54768a9ccee/tool-results/bcii7atjv.txt",
 "offset": 12
}
```

```
12	sub-us2142/func/sub-us2142_task-changepoint_run-1_events.tsv 5676 ['https://openneuro.org/crn/datasets/ds003772/objects/8ad0979e09ddb2f42769bbcc1072b1c5227dac35?filename=sub-us2142_task-changepoint_run-1_events.tsv']
13	sub-us2142/func/sub-us2142_task-changepoint_run-2_bold.nii.gz 55440271 ['https://s3.amazonaws.com/openneuro.org/ds003772/sub-us2142/func/sub-us2142_task-changepoint_run-2_bold.nii.gz?versionId=pYNjKsnPyp7B7cG5L0Ata0Qs.JMNQK03']
14	sub-us2142/func/sub-us2142_task-changepoint_run-2_events.tsv 5614 ['https://openneuro.org/crn/datasets/ds003772/objects/b875832405799b9ff07a60293a564c45f772fc99?filename=sub-us2142_task-changepoint_run-2_events.tsv']
15	sub-us2142/func/sub-us2142_task-changepoint_run-3_bold.nii.gz 55469149 ['https://s3.amazonaws.com/openneuro.org/ds003772/sub-us2142/func/sub-us2142_task-changepoint_run-3_bold.nii.gz?versionId=Kg8mKdHVZMVy6P2wbmi5AIBiHjhaL0Fd']
16	sub-us2142/func/sub-us2142_task-changepoint_run-3_events.tsv 5753 ['https://openneuro.org/crn/datasets/ds003772/objects/4dcb290787d78d3112f47080ea24d59fdc805c76?filename=sub-us2142_task-changepoint_run-3_events.tsv']
17	sub-us2142/func/sub-us2142_task-changepoint_run-4_bold.nii.gz 55590656 ['https://s3.amazonaws.com/openneuro.org/ds003772/sub-us2142/func/sub-us2142_task-changepoint_run-4_bold.nii.gz?versionId=e4RhUOl6SjtBQ3ORAevVeiAy1NiJ4bOE']
18	sub-us2142/func/sub-us2142_task-changepoint_run-4_events.tsv 5697 ['https://openneuro.org/crn/datasets/ds003772/objects/57fbe15c576d348e5bfd252819f997b7b2134dc9?filename=sub-us2142_task-changepoint_run-4_events.tsv']
19	sub-us2142/fmap/sub-us2142_magnitude1.nii.gz 251570 ['https://s3.amazonaws.com/openneuro.org/ds003772/sub-us2142/fmap/sub-us2142_magnitude1.nii.gz?versionId=_9.xjmfh6zN_Sb6k2XcabrDOc8taLtJi']
20	sub-us2142/fmap/sub-us2142_magnitude2.nii.gz 247865 ['https://s3.amazonaws.com/openneuro.org/ds003772/sub-us2142/fmap/sub-us2142_magnitude2.nii.gz?versionId=cWApQUZeULOCkZBYg_yGKSrXGqp8MY_b']
21	sub-us2142/fmap/sub-us2142_phase1.
[... 725 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3b09897-7edb-483a-b3a8-d54768a9ccee/tool-results/ba93zl488.txt",
 "offset": 134,
 "limit": 130
}
```

```
134	
135	As an independent manipulation of reward, the coins that issued from each bag had either positive or neutral monetary value, randomized independently on each trial. Participants’ final earnings depended on the number of positive-value coins they caught but both outcome types were equally informative for future spatial predictions. For half the participants, positive and neutral coins were colored yellow and gray, respectively, and described as “gold” and “rocks.” For the remaining participant the colors were reversed and described as “coins” and “sand.”
136	
137	Each participant completed a one-hour behavioral practice session in advance of MRI scanning. Practice began with four 40-trial runs of a version of the task in which the helicopter was visible. This initial phase: (1) made explicit the structure of the task, with the helicopter staying stable for periods of time and sometimes randomly repositioning; (2) let participants observe the frequency of change points; and (3) served to emphasize that the best strategy was to set the prediction to the generative mean. The practice session continued with four 80-trial runs with the helicopter hidden. Participants were explicitly instructed during practice to place the bucket directly underneath the helicopter (whether visible or not), which was the optimal strategy. At the beginning of the MRI session (during anatomical scanning), participants performed two 40-trial practice runs with the helicopter visible.
138	
139	The follow-up eye-tracking session used the same task as the MRI session and consisted of two 40-trial practice runs with the helicopter visible followed by four 120-trial runs with the helicopter hidden.
140	
141	## Normative model
142	
143	## Overview
144	
145	Optimal task performance required inferring the location of the helicopter based on the locations of bags dropped on previous trials: (1) p ( μ t | X 1 : t ) = p ( X 1 : t | μ t ) p ( μ t ) p ( X 1 : t ) where μ t is the location of the h
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 182,545p tools/entry.py; sed -n 689,800p tools/entry.py; cat schemas/attempt*.json | head -400
```

```
<persisted-output>
Output too large (42.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3b09897-7edb-483a-b3a8-d54768a9ccee/tool-results/bra4k55k0.txt

Preview (first 2KB):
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
[... 20 more lines not kept]
```

**Agent**

The files, the protocol and the paper are read. The dataset has all 32 participants, each with 4 runs of BOLD, fieldmaps and a T1w. Next I check the entry rules, the events and the image headers.

**Agent calls Bash**

```bash
sed -n 215,545p tools/entry.py
```

```
name = re.split(r"[=<>!~\[ ;]", line.strip(), maxsplit=1)[0].lower().replace("_", "-")
            if name and not name.startswith("#") and name not in pinned:
                report.error(rel / "requirements.lock.txt", f"{name} is required but not locked; re-run lock")

    # Datasets are related as <archive>:<id>/<version> (docs/archives/<archive>.md); papers as doi:, entries as entry:.
    used = [r["id"].split(":", 1)[1].partition("/")
            for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))]
    archives = {r["id"].split(":", 1)[1].partition("/")[0]: r["id"].split(":", 1)[0]
                for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
    dandisets = [d for d, _, _ in used]
    versions = {d: v for d, _, v in used}
    if entry.get("type") in ("orientation", "reproduction"):
        if not dandisets:
            report.error(rel / "entry.yaml", "an orientation or reproduction entry must relate to a dataset")
        for d, v in versions.items():
            if not v:
                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
    helper_code = "\n".join((entry_dir / h).read_text() for h in helpers if (entry_dir / h).is_file())

    for name in [n for n in listed if n in present]:
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; python3 -c "import numpy,scipy,pandas,nibabel" ; uv venv -q -p 3.13 v 2>&1|tail -2; uv pip install -q --python v/bin/python numpy scipy pandas nibabel matplotlib numba statsmodels nilearn fsspec aiohttp requests dipy SimpleITK pyyaml jsonschema nbformat 2>&1 | tail -3
cat > ev.py <<'E'
import json,pandas as pd,re,concurrent.futures as cf,io,urllib.request
f={x["filename"]:x for x in json.load(open("files.json"))["data"]["snapshot"]["files"]}
ev=sorted(n for n in f if n.endswith("events.tsv"))
def g(n):
    for k in range(5):
        try: return pd.read_csv(io.BytesIO(urllib.request.urlopen(f[n]["urls"][0]).read()),sep="\t").assign(sub=re.search(r"sub-(\w+?)/",n)[1],run=int(re.search(r"run-(\d)",n)[1]))
        except Exception as e: err=e
    raise err
with cf.ThreadPoolExecutor(8) as p: d=pd.concat(p.map(g,ev))
d.to_pickle("ev.pkl")
print(d.shape,d.columns.tolist()); print(d.head(8).to_string()); print(d.describe().T.to_string()); print(d.isna().sum())
print(d.groupby(["sub","run"]).size().value_counts())
print(d.groupby(["sub","run"]).onset.agg(["min","max"]).describe())
print(d.groupby("run")["outcome noise"].value_counts())
for n in f:
    if "ug71_phase" in n and n.endswith("json"): print(urllib.request.urlopen(f[n]["urls"][0]).read().decode())
E
v/bin/python ev.py; date -u
```

```
Fri Jan  1 00:09:10 UTC 2027
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy,pandas,nibabel
ModuleNotFoundError: No module named 'numpy'
(15358, 11) ['onset', 'duration', 'trial_type', 'outcome noise', 'outcome value', 'isChangeTrial', 'current state', 'current outcome', 'current prediction', 'sub', 'run']
     onset  duration trial_type  outcome noise  outcome value  isChangeTrial  current state  current outcome  current prediction    sub  run
0   3.4273       1.6    dynamic             25              1              0             89               44            159.4737  bb914    1
1   8.0104       1.6    dynamic             25              1              0             89               92             76.9737  bb914    1
2  12.5937       1.6    dynamic             25              1              0             89               70             84.8684  bb914    1
3  17.1600       1.6    dynamic             25              1              1            198              188             63.1579  bb914    1
4  21.7431       1.6    dynamic             25              0              0            198              163            167.3684  bb914    1
5  26.3258       1.6    dynamic             25              0              0            198              151            156.3158  bb914    1
6  30.9089       1.6    dynamic             25              1              1            237              296            157.5000  bb914    1
7  35.5257       1.6    dynamic             25              1              0            237              233            263.2895  bb914    1
                      count        mean         std      min       25%        50%         75%       max
onset               15358.0  277.168441  159.695336   3.2101  137.2204  275.70095  414.543775  560.2712
duration            15358.0    1.600000    0.000000   1.6000    1.6000    1.60000    1.600000    1.6000
outcome noise       15358.0   17.617203    7.499328  10.0000  
[... 50 more lines not kept]
```

**Agent**

The events hold every task variable except whether the bucket was collected from home. Two runs have 119 trials. I'll run the behavioural analyses under all readings first.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > beh.py <<'E'
import numpy as np,pandas as pd,itertools
from scipy import stats
d=pd.read_pickle("ev.pkl"); d.columns=["onset","dur","tt","noise","rew","cp","mu","X","B","sub","run"]
g=d.groupby(["sub","run"])
d["gap"]=g.onset.diff()
print(d.gap.describe()); print(d[(d.gap>4.8)|(d.gap<4.4)].groupby(["sub","run"]).size().to_string())
for (s,r),x in g:
    if len(x)<120: print(s,r,len(x),x.onset.iloc[[0,-1]].tolist(),x.gap.max())
print(g.agg(f=("onset","min"),l=("onset","max")).sort_values("l").iloc[[0,1,2,3,-3,-2,-1]])
print("noise constant",(g.noise.nunique()==1).all(), d.groupby("sub").apply(lambda x:tuple(x.groupby("run").noise.first())).value_counts())
print("trial1 cp",g.cp.first().value_counts().to_dict(), "cp vs mu change", pd.crosstab(d.cp,(g.mu.diff()!=0)))
dm=g.mu.diff().fillna(0)!=0
print("mismatch",((d.cp==1)!=dm).sum()); print(d[(d.cp==1)!=dm].head())
res=d.X-d.mu; print("sd X-mu by noise",res.groupby(d.noise).std())
# flag
pB=g.B.shift(); pX=g.X.shift(); lo=np.minimum(pB,pX)-30; hi=np.maximum(pB,pX)+30
d["err"]=((d.B<lo)|(d.B>hi)); d["same"]=(d.B==pB); d["right"]=d.B>=299.9
aft=g.err.shift(fill_value=False).astype(bool); d["inv"]=d.err|aft
t=d.groupby("sub").agg(err=("err","sum"),inv=("inv","sum"),same=("same","sum"),right=("right","sum"),n=("X","size")); t["pct"]=100*t.inv/t.n; print(t.to_string())
v=d[d.err].assign(pB=pB,pX=pX); print(v[["sub","run","pB","pX","B","X","mu"]].head(60).to_string())
# duplicates
k=g.apply(lambda x:tuple(x.X)); print("dup outcome seqs",k.duplicated().sum()); k=g.apply(lambda x:tuple(x.B)); print("dup pred",k.duplicated().sum())
E
v/bin/python beh.py 2>/dev/null
```

```
Exit code 1
count    15230.000000
mean         4.611387
std          0.089237
min          4.328700
25%          4.599700
50%          4.615000
75%          4.631200
max          8.914800
Name: gap, dtype: float64
sub     run
bb914   3        1
        4        1
bd484   3        1
bh2044  3        1
bi933   1        2
        2        3
        3        1
        4        3
cc528   1        1
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import urllib.request,re
for p in ["tpl-MNI152NLin6Asym/","tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02","tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas"]:
  try:
    t=urllib.request.urlopen(f"https://templateflow.s3.amazonaws.com/?prefix={p}&max-keys=400").read().decode()
    print(re.findall(r"<Key>(.*?)</Key>",t)[:150])
  except Exception as e: print(e)
E
uv pip install -q --python v/bin/python antspyx 2>&1|tail -2; v/bin/python -c "import ants,numpy,numba;print(ants.__version__,numpy.__version__,numba.__version__)"
```

```
['tpl-MNI152NLin6Asym/.datalad/.gitattributes', 'tpl-MNI152NLin6Asym/.datalad/config', 'tpl-MNI152NLin6Asym/.gitattributes', 'tpl-MNI152NLin6Asym/.github/workflows/update-superdataset.yml', 'tpl-MNI152NLin6Asym/.renames.tsv', 'tpl-MNI152NLin6Asym/CHANGES', 'tpl-MNI152NLin6Asym/LICENSE', 'tpl-MNI152NLin6Asym/README.md', 'tpl-MNI152NLin6Asym/atlas-Buckner2011_description.json', 'tpl-MNI152NLin6Asym/atlas-Diedrichsen2009_description.json', 'tpl-MNI152NLin6Asym/atlas-HCP_description.json', 'tpl-MNI152NLin6Asym/atlas-HOCPAL_description.json', 'tpl-MNI152NLin6Asym/atlas-HOCPA_description.json', 'tpl-MNI152NLin6Asym/atlas-HOSPA_description.json', 'tpl-MNI152NLin6Asym/atlas-Schaefer2018_description.json', 'tpl-MNI152NLin6Asym/docs/atlases/Buckner2011.md', 'tpl-MNI152NLin6Asym/docs/atlases/Diedrichsen2009.md', 'tpl-MNI152NLin6Asym/docs/atlases/HCP.md', 'tpl-MNI152NLin6Asym/docs/atlases/HOCPA.md', 'tpl-MNI152NLin6Asym/docs/atlases/HOCPAL.md', 'tpl-MNI152NLin6Asym/docs/atlases/HOSPA.md', 'tpl-MNI152NLin6Asym/docs/atlases/Schaefer2018.md', 'tpl-MNI152NLin6Asym/docs/licenses/LicenseRef-HCPpipelines.txt', 'tpl-MNI152NLin6Asym/docs/licenses/MIT.txt', 'tpl-MNI152NLin6Asym/scripts/harvard_oxford_probseg.py', 'tpl-MNI152NLin6Asym/scripts/mniinfant-to-mni152nlin6asym.py', 'tpl-MNI152NLin6Asym/scripts/sanitize.py', 'tpl-MNI152NLin6Asym/scripts/schaefer.py', 'tpl-MNI152NLin6Asym/scripts/set_storage.py', 'tpl-MNI152NLin6Asym/scripts/update_schaefer2018.py', 'tpl-MNI152NLin6Asym/template_description.json', 'tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-Buckner2011_seg-17n_dseg.tsv', 'tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-Buckner2011_seg-17n_res-1_dseg.nii.gz', 'tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-Buckner2011_seg-7n_dseg.tsv', 'tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-Buckner2011_seg-7n_res-1_dseg.nii.gz', 'tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-DiFuMo_desc-1024dimensions_probseg.tsv', 'tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-DiFuMo_desc-128dimensions_pr
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > beh2.py <<'E'
import numpy as np,pandas as pd,itertools,warnings
warnings.filterwarnings("ignore")
from scipy import stats
d=pd.read_pickle("ev.pkl"); d.columns=["onset","dur","tt","noise","rew","cp","mu","X","B","sub","run"]
d=d.sort_values(["sub","run","onset"]).reset_index(drop=True)
g=d.groupby(["sub","run"],group_keys=False)
def model(X,s,start,H=.1):
    n=len(X);cpp=np.zeros(n);ru=np.zeros(n);b=np.zeros(n);B=150.;r=.5
    for t in range(n):
        sig2=s*s/(1-r)
        b[t]=B;ru[t]=r
        dl=X[t]-B
        if t==0 and start=="a": c=1.
        else:
            u=H/300; c=u/(u+np.exp(-dl*dl/2/sig2)/np.sqrt(2*np.pi*sig2)*(1-H))
        cpp[t]=c; a=c+r*(1-c)
        V=c*s*s+(1-c)*r*s*s+c*(1-c)*(dl*(1-r))**2
        B=B+a*dl; r=V/(V+s*s)
    return b,cpp,ru
for st in "ab":
    for H in (.1,.05,.2):
        o=[model(x.X.values.astype(float),float(x.noise.iloc[0]),st,H) for _,x in g]
        for i,k in enumerate(("mB","cpp","ru")): d[f"{k}_{st}_{H}"]=np.concatenate([q[i] for q in o])
pB=g.B.shift(); pX=g.X.shift()
d["err"]=(d.B<np.minimum(pB,pX)-30)|(d.B>np.maximum(pB,pX)+30)
d["inv"]=d.err|d.groupby(["sub","run"]).err.shift(fill_value=False)
d["upd"]=g.B.shift(-1)-d.B; d["delta"]=d.X-d.B
ninv=g.inv.shift(-1); d["inv2"]=d.inv|ninv.fillna(False).astype(bool)
d.to_pickle("beh.pkl")
print(d.groupby(["sub","run"]).apply(lambda x:pd.Series(dict(n=x.noise.iloc[0],sd=(x.X-x.mu).std()))).groupby("n").sd.describe())
def sr(x): return stats.wilcoxon(x).pvalue
def fit(o1,o2,o3,o4,inv="inv2"):
    out={}
    for s,x in d.groupby("sub"):
        x=x[x.upd.notna()&(~x[inv] if o4=="a" else True)]
        C,R,D=x[f"cpp_{o1}_0.1"],x[f"ru_{o1}_0.1"],x.delta
        q=(x.X if o2=="a" else x.B)-150; e=-np.sign(q)*(q/150)**2
        r=x.rew if o3=="a" else 2*x.rew-1
        A=np.c_[np.ones(len(x)),D,C*D,R*(1-C)*D,r*D,e]
        b,*_=np.linalg.lstsq(A,x.upd,rcond=None); res=x.upd-A@b
        out[s]=[*b,1-(res**2).sum()/((x.upd-x.upd.mean())**2).sum()]
    return pd.DataFrame(out,index=["int","fix","cpp","ru","rew","edge","r2"]).T
if __name__=="__main__":
    for o in itertools.product("ab","ab","ab","ab"):
        f=fit(*o); rr=stats.pearsonr(f.cpp,f.ru)
        print("".join(o)," ".join(f"{k}={f[k].median():.3f}(p{sr(f[k]):.0e})" for k in f.columns),f"r2cr={rr[0]**2:.3f} r={rr[0]:.2f}")
    for s in "ab":
        for H in (.05,.2):
            print(s,H,[round(np.median([np.corrcoef(x[f"{v}_{s}_0.1"],x[f"{v}_{s}_{H}"])[0,1] for _,x in d.groupby("sub")]),4) for v in("cpp","ru")])
    for iv in("none","inv2","inv"):
        y=d[d.upd.notna()]; y=y if iv=="none" else y[~y[iv]]
        print(iv,"motor r",np.median([np.corrcoef(x.B+x.upd,x.upd.abs())[0,1] for _,x in y.groupby("sub")]))
        z=y[y.delta.abs()>=5]; z=z.assign(lr=z.upd/z.delta)
        for first in(0,1):
            c=(z.cp==1)|((z.groupby(["sub","run"]).onset.transform("size")>0)&first&(z.index.isin(d.groupby(["sub","run"]).head(1).index)))
            a=z.groupby("sub").lr.median();p=z[c].groupby("sub").lr.median();q=z[~c].groupby("sub").lr.median()
            print("  first",first,"all %.3f cp %.3f oth %.3f diff %.3f p%.1e"%(a.median(),p.median(),q.median(),(p-q).median(),sr(p-q)))
E
v/bin/python beh2.py; date -u
```

```
count       mean       std  ...        50%        75%        max
n                                 ...                                 
10.0   63.0   9.756369  0.573643  ...   9.689432  10.157727  11.280207
25.0   65.0  23.737077  1.582361  ...  23.714122  24.802294  27.136939

[2 rows x 8 columns]
aaaa int=0.305(p5e-03) fix=0.393(p2e-08) cpp=0.529(p5e-10) ru=0.310(p1e-06) rew=0.021(p6e-04) edge=1.828(p5e-08) r2=0.969(p5e-10) r2cr=0.653 r=0.81
aaab int=0.411(p2e-03) fix=0.399(p1e-08) cpp=0.523(p9e-10) ru=0.295(p5e-06) rew=0.016(p5e-03) edge=2.101(p1e-08) r2=0.968(p5e-10) r2cr=0.716 r=0.85
aaba int=0.305(p5e-03) fix=0.404(p2e-08) cpp=0.529(p5e-10) ru=0.310(p1e-06) rew=0.011(p6e-04) edge=1.828(p5e-08) r2=0.969(p5e-10) r2cr=0.653 r=0.81
aabb int=0.411(p2e-03) fix=0.424(p1e-08) cpp=0.523(p9e-10) ru=0.295(p5e-06) rew=0.008(p5e-03) edge=2.101(p1e-08) r2=0.968(p5e-10) r2cr=0.716 r=0.85
abaa int=0.330(p4e-03) fix=0.387(p2e-08) cpp=0.533(p5e-10) ru=0.317(p1e-06) rew=0.021(p5e-04) edge=1.431(p1e-07) r2=0.969(p5e-10) r2cr=0.648 r=0.80
abab int=0.368(p1e-03) fix=0.393(p2e-08) cpp=0.524(p5e-10) ru=0.309(p4e-06) rew=0.015(p5e-03) edge=1.644(p5e-08) r2=0.968(p5e-10) r2cr=0.712 r=0.84
abba int=0.330(p4e-03) fix=0.399(p2e-08) cpp=0.533(p5e-10) ru=0.317(p1e-06) rew=0.011(p5e-04) edge=1.431(p1e-07) r2=0.969(p5e-10) r2cr=0.648 r=0.80
abbb int=0.368(p1e-03) fix=0.413(p1e-08) cpp=0.524(p5e-10) ru=0.309(p4e-06) rew=0.008(p5e-03) edge=1.644(p5e-08) r2=0.968(p5e-10) r2cr=0.712 r=0.84
baaa int=0.315(p4e-03) fix=0.388(p2e-08) cpp=0.536(p5e-10) ru=0.324(p6e-07) rew=0.022(p2e-04) edge=1.828(p4e-08) r2=0.968(p5e-10) r2cr=0.694 r=0.83
baab int=0.436(p1e-03) fix=0.389(p2e-08) cpp=0.536(p9e-10) ru=0.301(p1e-06) rew=0.019(p3e-03) edge=2.106(p1e-08) r2=0.967(p5e-10) r2cr=0.741 r=0.86
baba int=0.315(p4e-03) fix=0.405(p3e-08) cpp=0.536(p5e-10) ru=0.324(p6e-07) rew=0.011(p2e-04) edge=1.828(p4e-08) r2=0.968(p5e-10) r2cr=0.694 r=0.83
babb int=0.436(p1e-03) fix=0.414(p2e-08) cpp=0.536(p9e-10) ru=0.301(p1e-
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > hd.py <<'E'
import json,nibabel as nib,urllib.request,gzip,numpy as np,time,re,io
f={x["filename"]:x for x in json.load(open("files.json"))["data"]["snapshot"]["files"]}
def im(n):
    t=time.time(); b=urllib.request.urlopen(f[n]["urls"][0]).read(); t1=time.time(); h=nib.Nifti1Image.from_bytes(gzip.decompress(b)); print(n[-40:],len(b)/1e6,"dl %.1f gz %.1f"%(t1-t,time.time()-t1)); return h
for n in f:
    if "ug71" in n and n.endswith("nii.gz") and ("run-1" in n or "fmap" in n or "anat" in n):
        h=im(n); a=np.asanyarray(h.dataobj); print(h.shape,h.header.get_zooms(),h.get_data_dtype(),nib.aff2axcodes(h.affine),a.min(),a.max(),np.percentile(a[...,0] if a.ndim==4 else a,[5,50,95])); print(h.affine.round(2).tolist(),h.header["sform_code"],h.header["qform_code"],h.header["descrip"],h.header.get_xyzt_units())
E
v/bin/python hd.py
```

```
-ug71_task-changepoint_run-1_bold.nii.gz 52.143339 dl 1.1 gz 0.4
(64, 64, 44, 226) (np.float32(3.0), np.float32(3.0), np.float32(3.0), np.float32(2.5)) int16 ('L', 'A', 'S') 0 1840 [ 23.  79. 831.]
[[-3.0, 0.0, -0.0, 96.67], [-0.0, 2.62, -1.45, -49.14], [0.0, 1.45, 2.62, -96.03], [0.0, 0.0, 0.0, 1.0]] 1 1 np.bytes_(b'TE=25;Time=161933.073;phase=1') ('mm', 'sec')
sub-ug71/fmap/sub-ug71_magnitude1.nii.gz 0.234289 dl 0.3 gz 0.0
(64, 64, 44) (np.float32(3.0), np.float32(3.0), np.float32(3.0)) int16 ('L', 'A', 'S') 0 1935 [  3. 233. 926.]
[[-3.0, 0.0, -0.0, 96.67], [-0.0, 2.62, -1.45, -49.14], [0.0, 1.45, 2.62, -96.03], [0.0, 0.0, 0.0, 1.0]] 1 1 np.bytes_(b'TE=2.7;Time=161800.750;phase=1') ('mm', 'sec')
sub-ug71/fmap/sub-ug71_magnitude2.nii.gz 0.231579 dl 0.3 gz 0.0
(64, 64, 44) (np.float32(3.0), np.float32(3.0), np.float32(3.0)) int16 ('L', 'A', 'S') 0 1588 [  3. 147. 833.]
[[-3.0, 0.0, -0.0, 96.67], [-0.0, 2.62, -1.45, -49.14], [0.0, 1.45, 2.62, -96.03], [0.0, 0.0, 0.0, 1.0]] 1 1 np.bytes_(b'TE=5.3;Time=161800.755;phase=1') ('mm', 'sec')
sub-ug71/fmap/sub-ug71_phase1.nii.gz 0.304687 dl 0.4 gz 0.0
(64, 64, 44) (np.float32(3.0), np.float32(3.0), np.float32(3.0)) int16 ('L', 'A', 'S') -4096.0 4092.0 [-3722.  -324.  3700.]
[[-3.0, 0.0, -0.0, 96.67], [-0.0, 2.62, -1.45, -49.14], [0.0, 1.45, 2.62, -96.03], [0.0, 0.0, 0.0, 1.0]] 1 1 np.bytes_(b'TE=2.7;Time=161800.750;phase=1') ('mm', 'sec')
sub-ug71/fmap/sub-ug71_phase2.nii.gz 0.305755 dl 0.4 gz 0.0
(64, 64, 44) (np.float32(3.0), np.float32(3.0), np.float32(3.0)) int16 ('L', 'A', 'S') -4096.0 4092.0 [-3730.  -360.  3720.]
[[-3.0, 0.0, -0.0, 96.67], [-0.0, 2.62, -1.45, -49.14], [0.0, 1.45, 2.62, -96.03], [0.0, 0.0, 0.0, 1.0]] 1 1 np.bytes_(b'TE=5.3;Time=161800.755;phase=1') ('mm', 'sec')
sub-ug71/anat/sub-ug71_T1w.nii.gz 8.273214 dl 0.5 gz 0.1
(192, 256, 160) (np.float32(0.9375), np.float32(0.9375), np.float32(1.0)) int16 ('R', 'A', 'S') 0.0 1645.0000453926623 [  0.          10.64286289 311.00252632]
[[0.94, 0.0, 0.0, -86.36],
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > hd2.py <<'E'
import json,nibabel as nib,urllib.request,zlib,numpy as np,re,collections,concurrent.futures as cf
f={x["filename"]:x for x in json.load(open("files.json"))["data"]["snapshot"]["files"]}
def h(n):
    r=urllib.request.Request(f[n]["urls"][0],headers={"Range":"bytes=0-65535"})
    b=zlib.decompressobj(31).decompress(urllib.request.urlopen(r).read(),400)
    x=nib.Nifti1Header.from_fileobj(__import__("io").BytesIO(b[:352]),check=False)
    return n,tuple(int(i) for i in x["dim"][1:5]),tuple(np.round(x["pixdim"][1:5],3).tolist()),str(x["descrip"].item()), x.get_best_affine()
N=[n for n in f if n.endswith("nii.gz")]
with cf.ThreadPoolExecutor(16) as p: R=list(p.map(h,N))
c=collections.Counter((re.sub(r".*_","",n),d,z) for n,d,z,_,_ in R)
for k,v in c.items(): print(k,v)
for n,d,z,s,a in R:
    if "bold" in n and (d[2]!=44 or d[3]!=226): print(n,d,s)
# bold vs fmap affine, and run-to-run affine
A={n:a for n,_,_,_,a in R}; S={n:s for n,_,_,s,_ in R}
for s in sorted({n.split("/")[0] for n in N}):
    b=[A[n] for n in N if n.startswith(s) and "bold" in n]; m=[A[n] for n in N if n.startswith(s) and "magnitude1" in n]
    t=[re.search(r"Time=([\d.]+)",S[n])[1] for n in N if n.startswith(s) and "bold" in n]
    print(s,len(m),"maxdiff runs %.2f fmap %.2f"%(max(np.abs(x-b[0]).max() for x in b),np.abs(m[0]-b[0]).max() if m else -1),t)
E
v/bin/python hd2.py; date -u
```

```
('bold.nii.gz', (64, 64, 44, 226), (3.0, 3.0, 3.0, 2.5)) 128
('magnitude1.nii.gz', (64, 64, 44, 1), (3.0, 3.0, 3.0, 1.0)) 32
('magnitude2.nii.gz', (64, 64, 44, 1), (3.0, 3.0, 3.0, 1.0)) 32
('phase1.nii.gz', (64, 64, 44, 1), (3.0, 3.0, 3.0, 1.0)) 32
('phase2.nii.gz', (64, 64, 44, 1), (3.0, 3.0, 3.0, 1.0)) 32
('T1w.nii.gz', (192, 256, 160, 1), (0.9380000233650208, 0.9380000233650208, 1.0, 1.6299999952316284)) 32
sub-bb914 1 maxdiff runs 0.00 fmap 0.00 ['200537.515', '201536.557', '202532.620', '203526.733']
sub-bd484 1 maxdiff runs 0.00 fmap 0.00 ['200623.867', '201610.617', '202555.830', '203537.360']
sub-bh2044 1 maxdiff runs 0.00 fmap 0.00 ['181144.740', '182151.177', '183136.082', '184122.195']
sub-bi933 1 maxdiff runs 0.00 fmap 0.00 ['194458.345', '195545.628', '200552.595', '201605.635']
sub-bn968 1 maxdiff runs 0.00 fmap 0.00 ['175131.552', '180127.805', '181112.957', '182107.275']
sub-cc528 1 maxdiff runs 0.00 fmap 0.00 ['190744.372', '191807.320', '192818.175', '193833.533']
sub-cs928 1 maxdiff runs 0.00 fmap 0.00 ['184449.522', '185445.612', '190443.337', '191441.320']
sub-dt1017 1 maxdiff runs 15.52 fmap 0.00 ['190052.460', '191133.080', '193105.367', '194111.328']
sub-ee924 1 maxdiff runs 0.00 fmap 0.00 ['120625.505', '121642.087', '122707.515', '123726.208']
sub-fd967 1 maxdiff runs 0.00 fmap 0.00 ['171331.405', '172335.655', '173326.082', '174313.557']
sub-ff2134 1 maxdiff runs 0.00 fmap 0.00 ['165828.242', '170815.663', '171822.825', '172818.900']
sub-fp878 1 maxdiff runs 0.00 fmap 0.00 ['204806.872', '205838.070', '210834.730', '211833.170']
sub-hu2138 1 maxdiff runs 0.00 fmap 0.00 ['191422.188', '192455.290', '193515.975', '194514.775']
sub-id926 1 maxdiff runs 0.00 fmap 0.00 ['151111.400', '152115.582', '153117.758', '154114.603']
[... 20 more lines not kept]
```

**Agent**

Every run has 44 slices where the paper says 42, and sub-dt1017 was repositioned between runs. Now I'll write the preprocessing module and time it on one participant.

**Agent calls Bash**

```bash
mkdir -p entries/mcguire-2014; cat > entries/mcguire-2014/prep.py <<'E'
"""Loading and preprocessing for McGuire et al. (2014) on OpenNeuro ds003772, snapshot 1.0.1.

Everything is read into memory from the pinned addresses that OpenNeuro's API gives for the snapshot.

The steps and their order are those of the paper (MRI data acquisition and preprocessing, paragraph 2): slice timing to
the midpoint of each acquisition, rigid motion correction, fieldmap undistortion with boundary-based registration to the
structural image, nonlinear registration to MNI, one concatenated resampling, despiking, 6 mm FWHM smoothing and scaling by
one grand mean per run. The paper used FSL and AFNI, which cannot be installed from PyPI into a locked environment. Each
step is replaced here:
  3dTshift        Fourier interpolation after removing a linear trend (the AFNI default method)
  MCFLIRT         Gauss-Newton least-squares rigid alignment of every volume to one reference (middle of run 1)
  FLIRT + FNIRT   ANTs affine + SyN (antspyx) to FSL's own template, MNI152NLin6Asym (TemplateFlow), 2 mm
  BBR             the cost of Greve & Fischl (2009), started from an ANTs mutual-information rigid fit
  3dDespike       the 3dDespike -NEW procedure (smooth curve fit, then tanh squashing with c1=2.5, c2=4)
  randomise       see stats.py
Output voxels are 3 mm, the acquired size, on the grid that holds the paper's peak coordinates (multiples of 3 mm).
These are substitutions of software, not choices between readings of the paper.
"""
import gzip, io, json, os, re, tempfile, time, urllib.request
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_v, "1")
import nibabel as nib
import numba as nb
import numpy as np
import pandas as pd
from scipy import ndimage as ndi
from scipy.optimize import minimize

DATASET, VERSION, DOI = "ds003772", "1.0.1", "10.18112/openneuro.ds003772.v1.0.1"
TR, NVOL, NRUN = 2.5, 226, 4
FWHM = 6.0
# Template and atlases: TemplateFlow tpl-MNI152NLin6Asym (FSL's MNI152), S3 object versions found with `template_file`.
TF = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
TEMPLATE_MD5 = {}          # name -> md5 of the file read, filled as files are read and printed by the notebook
GRID_SHAPE = (61, 73, 61)  # 3 mm grid of the MNI box, x from 90 to -90, y from -126 to 90, z from -72 to 108
GRID_AFFINE = np.array([[-3., 0, 0, 90], [0, 3, 0, -126], [0, 0, 3, -72], [0, 0, 0, 1]])


def fetch(url, tries=6, data=None, headers=None):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers=headers or {"User-Agent": "python"})
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.read()
        except Exception as e:
            err = e
            time.sleep(2 * (k + 1))
    raise err


def snapshot_files():
    """{path: {size, id, urls}} of every file of the pinned snapshot."""
    q = ('query{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed directory id urls}}}'
         % (DATASET, VERSION))
    d = json.loads(fetch("https://openneuro.org/crn/graphql", data=json.dumps({"query": q}).encode(),
                         headers={"Content-Type": "application/json", "User-Agent": "python"}))
    return {f["filename"]: f for f in d["data"]["snapshot"]["files"] if not f["directory"]}


def nifti(raw):
    return nib.Nifti1Image.from_bytes(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)


def template_file(name):
    import hashlib
    raw = fetch(TF + name)
    TEMPLATE_MD5[name] = hashlib.md5(raw).hexdigest()
    im = nifti(raw)
    return np.asarray(im.dataobj), im.affine


def on_grid(vol, affine, order=0):
    """A template-space volume sampled on the 3 mm grid."""
    ijk = np.indices(GRID_SHAPE).reshape(3, -1)
    m = np.linalg.inv(affine) @ GRID_AFFINE
    return ndi.map_coordinates(vol, m[:3, :3] @ ijk + m[:3, 3:], order=order).reshape(GRID_SHAPE)


# --- sampling and motion -------------------------------------------------------
@nb.njit(fastmath=True, cache=False)
def _linear(vol, pts, out):
    nx, ny, nz = vol.shape
    for p in range(pts.shape[1]):
        x = min(max(pts[0, p], 0.), nx - 1.001); y = min(max(pts[1, p], 0.), ny - 1.001); z = min(max(pts[2, p], 0.), nz - 1.001)
        i, j, k = int(x), int(y), int(z); a, b, c = x - i, y - j, z - k
        out[p] = ((1-a)*((1-b)*((1-c)*vol[i, j, k] + c*vol[i, j, k+1]) + b*((1-c)*vol[i, j+1, k] + c*vol[i, j+1, k+1]))
                  + a*((1-b)*((1-c)*vol[i+1, j, k] + c*vol[i+1, j, k+1]) + b*((1-c)*vol[i+1, j+1, k] + c*vol[i+1, j+1, k+1])))


@nb.njit(fastmath=True, cache=False)
def _cubic(co, pts, out):
    """Cubic B-spline sampling from prefiltered coefficients; points are clamped to the volume."""
    n = co.shape
    w = np.empty((3, 4)); idx = np.empty((3, 4), np.int64)
    for p in range(pts.shape[1]):
        for d in range(3):
            x = min(max(pts[d, p], 0.), n[d] - 1.)
            i = int(x); t = x - i
            w[d, 0] = (1-t)**3/6; w[d, 1] = (4-6*t*t+3*t**3)/6; w[d, 2] = (1+3*t+3*t*t-3*t**3)/6; w[d, 3] = t**3/6
            for q in range(4):
                j = i - 1 + q
                if j < 0: j = -j
                if j > n[d] - 1: j = 2*(n[d]-1) - j
                idx[d, q] = j
        s = 0.
        for a in range(4):
            for b in range(4):
                wab = w[0, a]*w[1, b]; ia, ib = idx[0, a], idx[1, b]
                for c in range(4):
                    s += wab*w[2, c]*co[ia, ib, idx[2, c]]
        out[p] = s


def rigid(p, c):
    """4x4 rotation about c (radians) and translation (voxels)."""
    cx, cy, cz = np.cos(p[:3]); sx, sy, sz = np.sin(p[:3])
    R = (np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
         @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]))
    M = np.eye(4); M[:3, :3] = R; M[:3, 3] = c + np.asarray(p[3:6]) - R @ c
    return M


def params(M, c):
    R = M[:3, :3]
    return np.r_[np.arctan2(R[2, 1], R[2, 2]), -np.arcsin(np.clip(R[2, 0], -1, 1)), np.arctan2(R[1, 0], R[0, 0]),
                 M[:3, 3] - c + R @ c]


class Aligner:
    """Inverse-compositional Gauss-Newton rigid alignment to a reference volume, with free gain and offset."""
    def __init__(self, ref, sigma=1.0):
        self.sigma = sigma
        r = ndi.gaussian_filter(ref.astype(np.float32), sigma)
        m = r > 0.25 * np.percentile(r, 98)
        m[:2] = m[-2:] = m[:, :2] = m[:, -2:] = m[:, :, :2] = m[:, :, -2:] = False
        self.x = np.array(np.nonzero(m), float)
        self.c = (np.array(ref.shape) - 1) / 2
        g = np.array([a[m] for a in np.gradient(r)], float)
        d = self.x - self.c[:, None]
        rot = [g[2]*d[1] - g[1]*d[2], g[0]*d[2] - g[2]*d[0], g[1]*d[0] - g[0]*d[1]]
        self.r = r[m].astype(float)
        self.J = np.vstack([*rot, *g, self.r, np.ones_like(self.r)]).T
        self.pinv = np.linalg.solve(self.J.T @ self.J, self.J.T)

    def fit(self, vol, M, iters=12):
        v = ndi.gaussian_filter(vol.astype(np.float32), self.sigma)
        out = np.empty(self.x.shape[1])
        for _ in range(iters):
            _linear(v, M[:3, :3] @ self.x + M[:3, 3:], out)
            q = self.pinv @ out                 # out ~ ref + J dp, with gain q[6]
            dp = q[:6] / q[6]
            M = M @ np.linalg.inv(rigid(dp, self.c))
            if np.abs(dp[:3]).max() < 2e-5 and np.abs(dp[3:]).max() < 1e-3:
                break
        return M


def slice_time(data, slice_times):
    """Fourier shift of each slice to TR/2, the midpoint of the acquisition (3dTshift, as the paper says)."""
    n = data.shape[3]
    t = np.arange(n) - (n - 1) / 2
    nf = 2 * n
    fr = np.fft.rfftfreq(nf)
    for z in range(data.shape[2]):
        y = data[:, :, z].reshape(-1, n)
        mean = y.mean(1, keepdims=True); slope = (y @ t / (t @ t))[:, None]
        r = y - mean - slope * t
        r = np.concatenate([r, r[:, ::-1]], 1)   # mirrored, so that the series is periodic
        s = (TR / 2 - slice_times[z]) / TR
        r = np.fft.irfft(np.fft.rfft(r, axis=1) * np.exp(2j * np.pi * fr * s), nf, axis=1)[:, :n]
        data[:, :, z] = (r + mean + slope * (t + s)).reshape(data.shape[0], data.shape[1], n)
    return data


def despike(y):
    """3dDespike -NEW on (time, voxel): local clip, least-squares curve of Fourier order NT/30, tanh squash (2.5 to 4)."""
    n = len(y)
    med = ndi.median_filter(y, size=(9, 1), mode="nearest")
    mad = 1.4826 * ndi.median_filter(np.abs(y - med), size=(9, 1), mode="nearest") + 1e-6
    c = np.where(np.abs(y - med) > 6.789 * mad / 1.4826, med, y)
    t = np.arange(n); L = n // 30
    X = np.column_stack([np.ones(n), t / n - .5, (t / n - .5) ** 2]
                        + [f(2 * np.pi * k * t / n) for k in range(1, L + 1) for f in (np.sin, np.cos)])
    fit = (X @ np.linalg.lstsq(X, c.astype(float), rcond=None)[0]).astype(np.float32)
    r = y - fit
    sig = 1.4826 * np.median(np.abs(r), 0) + 1e-6
    s = r / sig; a = np.abs(s)
    sq = np.where(a > 2.5, np.sign(s) * (2.5 + 1.5 * np.tanh((a - 2.5) / 1.5)), s)
    return fit + sq * sig, float((a > 2.5).mean())


# --- registration --------------------------------------------------------------
def _ants(vol, affine):
    import ants
    return ants.from_nibabel(nib.Nifti1Image(np.asarray(vol, np.float32), affine))


def _points(transforms, xyz, invert=None):
    """RAS millimetres through ANTs transforms (ITK works in LPS)."""
    import ants
    d = pd.DataFrame(dict(x=-xyz[0], y=-xyz[1], z=xyz[2]))
    o = ants.apply_transforms_to_points(3, d, transforms, whichtoinvert=invert)
    return np.array([-o.x.values, -o.y.values, o.z.values])


def fieldmap_shift(ph1, ph2, mag, dte=0.00258, readout=0.0315):
    """Voxel shift along j from two phase images (-4096 to 4096 is -pi to pi), smoothed, median removed in the brain."""
    from skimage.restoration import unwrap_phase
    d = np.angle(np.exp(1j * (ph2 - ph1) * np.pi / 4096))
    m = ndi.gaussian_filter(mag, 1) > 0.15 * np.percentile(mag, 98)
    lab, n = ndi.label(m); m = lab == 1 + np.argmax(ndi.sum(m, lab, range(1, n + 1)))
    m = ndi.binary_fill_holes(ndi.binary_closing(m, iterations=2))
    u = np.ma.filled(unwrap_phase(np.ma.array(d, mask=~m), rng=0), 0.).astype(float)
    u[m] -= np.median(u[m])
    hz = u / (2 * np.pi * dte)
    w = ndi.gaussian_filter(m.astype(float), 1.)
    hz = np.where(w > .05, ndi.gaussian_filter(hz * m, 1.) / np.maximum(w, .05), 0)
    return hz * readout, hz, m


def bbr(epi, epi_aff, wm, gm, t1_aff, M0):
    """Greve & Fischl (2009): M maps T1 mm to EPI mm; minimises 1 + tanh(-0.5 * percent grey-white contrast)."""
    w = ndi.gaussian_filter(wm.astype(np.float32), .8)
    edge = (wm > 0) & ~ndi.binary_erosion(wm > 0)
    out = ndi.binary_dilation(gm > 0)
    ijk = np.array(np.nonzero(edge & out)); ijk = ijk[:, ::max(1, ijk.shape[1] // 20000)]
    g = np.array([a[tuple(ijk)] for a in np.gradient(w)])
    nrm = -(t1_aff[:3, :3] @ (g / np.linalg.norm(t1_aff[:3, :3], axis=0)[:, None]))
    k = np.linalg.norm(nrm, axis=0); ijk, nrm = ijk[:, k > 1e-3], nrm[:, k > 1e-3] / k[k > 1e-3]
    p = t1_aff[:3, :3] @ ijk + t1_aff[:3, 3:] + .5 * nrm
    c = p.mean(1); iA = np.linalg.inv(epi_aff)
    a, b = np.empty(p.shape[1]), np.empty(p.shape[1])
    e = ndi.gaussian_filter(epi.astype(np.float32), .3)

    def cost(q):
        M = iA @ M0 @ rigid(np.r_[q[:3] / 50, q[3:]], c)
        for s, o in ((-1.5, a), (2., b)):
            _linear(e, M[:3, :3] @ (p + s * nrm) + M[:3, 3:], o)
        return np.mean(1 + np.tanh(-.5 * 200 * (b - a) / (np.abs(a + b) + 1e-3) / 1.))
    first = cost(np.zeros(6))
    best = None
    for start in (np.zeros(6), *(s * np.eye(6)[i] * 1.5 for i in range(3, 6) for s in (-1, 1))):
        r = minimize(cost, start, method="Powell", options=dict(xtol=.02, ftol=1e-4, maxiter=6))
        if best is None or r.fun < best.fun:
            best = r
    return M0 @ rigid(np.r_[best.x[:3] / 50, best.x[3:]], c), first, best.fun, best.x


def participant(sub, files, tmpl, mask, verbose=False):
    """Preprocess the four runs of one participant. Returns scaled data (time, mask voxels) per run as float16, centred,
    the motion parameters, and checks."""
    import ants
    t0 = time.time(); log = {}
    def tick(k): log["t_" + k] = round(time.time() - t0, 1)
    get = lambda rel: nifti(fetch(files[f"sub-{sub}/{rel}"]["urls"][0]))
    fm = {k: np.asarray(get(f"fmap/sub-{sub}_{k}.nii.gz").dataobj, np.float32).squeeze()
          for k in ("magnitude1", "magnitude2", "phase1", "phase2")}
    t1im = get(f"anat/sub-{sub}_T1w.nii.gz")
    st = np.array(tmpl["slice_times"])
    runs, affs, Ms, mean = [], [], [], 0
    for r in range(1, NRUN + 1):
        im = get(f"func/sub-{sub}_task-changepoint_run-{r}_bold.nii.gz")
        data = np.asarray(im.dataobj, np.float32)
        assert data.shape == (64, 64, 44, NVOL), data.shape
        data = slice_time(data, st)
        if r == 1:
            ref, refaff = data[..., NVOL // 2].copy(), im.affine
            al = Aligner(ref)
        M = np.linalg.inv(im.affine) @ refaff
        mm = []
        # from the middle volume outwards, each start at its neighbour's solution
        res = {}
        for seq in (range(NVOL // 2, NVOL), range(NVOL // 2 - 1, -1, -1)):
            cur = res.get(NVOL // 2, M)
            for v in seq:
                cur = al.fit(data[..., v], cur, 30 if v == NVOL // 2 else 12); res[v] = cur
        Ms.append(np.array([res[v] for v in range(NVOL)]))
        affs.append(im.affine); runs.append(data.astype(np.int16) if False else data.astype(np.float16) if False else data)
        # mean image in reference space
        ijk = np.indices(ref.shape).reshape(3, -1).astype(float); o = np.empty(ijk.shape[1])
        for v in range(0, NVOL, 25):
            _linear(data[..., v], Ms[-1][v][:3, :3] @ ijk + Ms[-1][v][:3, 3:], o); mean = mean + o.reshape(ref.shape)
        runs[-1] = np.clip(np.round(data), -32000, 32000).astype(np.int16); del data
    tick("motion")
    mean = mean / mean.max() * 1000
    # fieldmap: shift along j; its magnitude image is aligned to the undistorted mean
    shift, hz, fmask = fieldmap_shift(fm["phase1"], fm["phase2"], fm["magnitude1"])
    ijk = np.indices(ref.shape).reshape(3, -1).astype(float)
    def undistort(sign, sh=shift):
        q = ijk.copy(); q[1] += sign * sh.ravel(); o = np.empty(q.shape[1]); _linear(mean, q, o); return o.reshape(ref.shape)
    em = ndi.binary_erosion(fmask, iterations=2)
    log["fmap_corr"] = {s: round(float(np.corrcoef(undistort(s)[em], fm["magnitude2"][em])[0, 1]), 4) for s in (-1, 0, 1)}
    log["shift_sd_vox"] = round(float(shift[fmask].std()), 3)
    und = undistort(tmpl["fmap_sign"])
    Mf = Aligner(und).fit(fm["magnitude2"], np.eye(4), 40)        # reference voxel -> fieldmap voxel
    q = Mf[:3, :3] @ ijk + Mf[:3, 3:]
    shift = ndi.map_coordinates(shift, q, order=1, mode="nearest").reshape(ref.shape)
    log["fmap_move_vox"] = np.round(params(Mf, (np.array(ref.shape) - 1) / 2), 3).tolist()
    und = undistort(tmpl["fmap_sign"], shift)
    tick("fmap")
    # structural image at 1.5 mm, to MNI
    with tempfile.TemporaryDirectory() as tmp:
        t1 = ants.resample_image(_ants(np.asarray(t1im.dataobj, np.float32).squeeze(), t1im.affine), (1.5, 1.5, 1.5), False, 0)
        t1 = ants.n4_bias_field_correction(t1, shrink_factor=4, convergence=dict(iters=[30, 30, 20], tol=1e-6))
        Th, Tb, Tm = (_ants(tmpl[k], tmpl["affine"]) for k in ("head", "brain", "mask"))
        w0 = ants.registration(Th, t1, "SyN", reg_iterations=(40, 20, 0), outprefix=tmp + "/a", random_seed=1)
        bm = ants.apply_transforms(t1, Tm, w0["invtransforms"], whichtoinvert=[True, False], interpolator="linear")
        bm = ants.threshold_image(bm, .5, 2)
        t1b = ants.n4_bias_field_correction(t1, mask=bm, shrink_factor=3, convergence=dict(iters=[30, 30], tol=1e-6)) * bm
        w = ants.registration(Tb, t1b, "SyN", reg_iterations=(60, 40, 15), outprefix=tmp + "/b", random_seed=1)
        tick("syn")
        wt = w["warpedmovout"].numpy(); tb = tmpl["brain"]; mk = tmpl["mask"] > 0
        log["t1_mni_corr"] = round(float(np.corrcoef(wt[mk], tb[mk])[0, 1]), 3)
        seg = ants.atropos(a=t1b, m="[0.1,1x1x1]", c="[3,0]", i="kmeans[3]", x=bm)["segmentation"].numpy()
        t1aff = np.asarray(ants.to_nibabel(t1).affine)
        wm = ndi.binary_opening(seg == 3)
        # EPI to T1: mutual-information rigid start, then BBR
        ue = _ants(und, refaff)
        rg = ants.registration(t1b, ue, "Rigid", mask=ants.iMath(bm, "MD", 3), outprefix=tmp + "/c", random_seed=1)
        cn = np.array([[0, 40, 0, 0], [0, 0, 40, 0], [0, 0, 0, 40]], float)
        im4 = _points(rg["fwdtransforms"], cn)
        M0 = np.eye(4); M0[:3, :3] = (im4[:, 1:] - im4[:, :1]) / 40; M0[:3, 3] = im4[:, 0]
        Mb, c0, c1, px = bbr(und, refaff, wm, seg == 2, t1aff, M0)
        log["bbr"] = [round(float(c0), 3), round(float(c1), 3)]; log["bbr_move"] = np.round(px, 2).tolist()
        tick("bbr")
        # grid points of a box around the brain -> T1 -> EPI reference -> distorted EPI
        box = ndi.binary_dilation(mask, iterations=3)
        g = np.array(np.nonzero(box)).astype(float)
        xyz = GRID_AFFINE[:3, :3] @ g + GRID_AFFINE[:3, 3:]
        pt1 = _points(w["fwdtransforms"], xyz)
    # check of the point mapping: the brain-extracted T1 sampled at the points looks like the template
    i1 = np.linalg.inv(t1aff)
    s = ndi.map_coordinates(t1b.numpy(), i1[:3, :3] @ pt1 + i1[:3, 3:], order=1)
    it = np.linalg.inv(tmpl["affine"]); ts = ndi.map_coordinates(tb, it[:3, :3] @ xyz + it[:3, 3:], order=1)
    log["point_corr"] = round(float(np.corrcoef(s, ts)[0, 1]), 3)
    E = np.linalg.inv(refaff) @ Mb
    pe = E[:3, :3] @ pt1 + E[:3, 3:]
    pe[1] += tmpl["fmap_sign"] * ndi.map_coordinates(shift, pe, order=1, mode="nearest")
    inb = mask[box]
    fov = np.ones(pe.shape[1], bool)
    lim = np.array(ref.shape)[:, None] - 1
    out, mot, spikes = [], [], []
    c = (np.array(ref.shape) - 1) / 2
    means = []
    for r in range(NRUN):
        y = np.empty((NVOL, pe.shape[1]), np.float32); o = np.empty(pe.shape[1])
        for v in range(NVOL):
            M = Ms[r][v]; p = M[:3, :3] @ pe + M[:3, 3:]
            _cubic(ndi.spline_filter(runs[r][..., v].astype(np.float64), 3, mode="mirror"), p, o)
            y[v] = o
            if v % 20 == 0:
                fov &= ((p >= -.5) & (p <= lim + .5)).all(0)
        runs[r] = None
        y, sp = despike(y); spikes.append(round(sp, 4))
        vol = np.zeros(GRID_SHAPE, np.float32); ys = np.empty((NVOL, int(mask.sum())), np.float32)
        sg = FWHM / 2.3548 / 3
        for v in range(NVOL):
            vol[box] = y[v]; ys[v] = ndi.gaussian_filter(vol, sg, truncate=4)[mask]
        gm = ys[:, ys.mean(0) > .3 * np.percentile(ys.mean(0), 90)].mean()
        ys *= 100 / gm
        mu = ys.mean(0); means.append(mu); out.append((ys - mu).astype(np.float16))
        ic = np.linalg.inv(np.linalg.inv(affs[r]) @ refaff)
        mot.append(np.array([params(m @ ic, c) for m in Ms[r]]))
    tick("all")
    mu = np.array(means)
    mot = np.array(mot); d = np.diff(mot, axis=1); log["max_step_mm"] = round(float(np.abs(d[..., 3:]).max() * 3), 2)
    log["range_mm"] = round(float(np.ptp(mot[..., 3:].reshape(-1, 3), axis=0).max() * 3), 2)
    log["spikes"] = spikes
    good = fov[inb] & (mu.min(0) > 10)
    return dict(sub=sub, Y=out, motion=mot, mean=mu.mean(0).astype(np.float32), good=good, log=log)


def templates(files):
    """What every participant needs: the template, its brain mask, and the slice times."""
    head, aff = template_file("T1w.nii.gz"); brain, _ = template_file("desc-brain_T1w.nii.gz"); mk, _ = template_file("desc-brain_mask.nii.gz")
    js = json.loads(fetch(files["task-changepoint_bold.json"]["urls"][0]))
    return dict(head=head.astype(np.float32), brain=brain.astype(np.float32), mask=mk.astype(np.float32), affine=aff,
                slice_times=js["SliceTiming"], fmap_sign=1, bold_json=js)
E
cd $TMPDIR/w; cat > one.py <<'E'
import sys,time,resource,numpy as np,pickle; sys.path.insert(0,"entries/mcguire-2014")
import prep
f=prep.snapshot_files(); t=prep.templates(f); m=prep.on_grid(t["mask"],t["affine"])>0
print(m.sum(),prep.TEMPLATE_MD5)
t0=time.time(); r=prep.participant(sys.argv[1],f,t,m); print(time.time()-t0,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6); print(r["log"],r["good"].mean())
pickle.dump(r,open("one.pkl","wb"))
E
uv pip install -q --python v/bin/python scikit-image; v/bin/python one.py ug71 2>&1 | tail -20; date -u
```

```
67676 {'T1w.nii.gz': 'b28139dd120e83da003d717b5ef51f42', 'desc-brain_T1w.nii.gz': '6071a87fd702e99ffc0347b0b1a1f796', 'desc-brain_mask.nii.gz': '0bb024a75b8529860417c57ea806a0e2'}
Traceback (most recent call last):
  File "/tmp/claude-1001/w/one.py", line 5, in <module>
    t0=time.time(); r=prep.participant(sys.argv[1],f,t,m); print(time.time()-t0,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6); print(r["log"],r["good"].mean())
                      ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^
  File "entries/mcguire-2014/prep.py", line 303, in participant
    t1 = ants.resample_image(_ants(np.asarray(t1im.dataobj, np.float32).squeeze(), t1im.affine), (1.5, 1.5, 1.5), False, 0)
                             ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/mcguire-2014/prep.py", line 195, in _ants
    return ants.from_nibabel(nib.Nifti1Image(np.asarray(vol, np.float32), affine))
           ^^^^^^^^^^^^^^^^^
AttributeError: module 'ants' has no attribute 'from_nibabel'
Fri Jan  1 00:13:32 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -c "
import ants;print([x for x in dir(ants) if 'nib' in x.lower()])"
```

```
['from_nibabel_nifti', 'nibabel_nifti_to_ants', 'to_nibabel_nifti']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; P=entries/mcguire-2014/prep.py
sed -i 's/ants\.from_nibabel(/ants.from_nibabel_nifti(/; s/ants\.to_nibabel(/ants.to_nibabel_nifti(/' $P
sed -i 's/"one.pkl"/"one_"+sys.argv[1]+".pkl"/' one.py
(v/bin/python one.py ug71 > o1 2>&1 & v/bin/python one.py dt1017 > o2 2>&1 & wait); tail -8 o1 o2; date -u
```

```
error: unexpected argument '-8' found

  tip: to pass '-8' as a value, use '-- -8'

Usage: tail [OPTION]... [FILE]...

For more information, try '--help'.
Fri Jan  1 00:15:37 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for o in o1 o2; do tail -n 8 $o; done
```

```
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
107.62753796577454 1.88328
{'t_motion': 26.5, 'fmap_corr': {-1: 0.733, 0: 0.7237, 1: 0.6787}, 'shift_sd_vox': 1.05, 'fmap_move_vox': [-0.012, -0.013, -0.005, -0.001, -0.175, 0.072], 't_fmap': 26.7, 't_syn': 73.1, 't1_mni_corr': 0.793, 'bbr': [0.563, 0.322], 'bbr_move': [6.17, 0.98, 1.66, -0.85, -4.29, -0.09], 't_bbr': 79.1, 'point_corr': 0.972, 't_all': 106.8, 'max_step_mm': 0.41, 'range_mm': 1.45, 'spikes': [0.0204, 0.0201, 0.0187, 0.0205]} 0.9940599326201313
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
112.74462842941284 1.869932
{'t_motion': 31.4, 'fmap_corr': {-1: 0.8019, 0: 0.8025, 1: 0.7627}, 'shift_sd_vox': 0.917, 'fmap_move_vox': [-0.05, 0.0, 0.014, -0.194, -0.366, -0.161], 't_fmap': 31.6, 't_syn': 78.9, 't1_mni_corr': 0.804, 'bbr': [0.342, 0.296], 'bbr_move': [0.89, 1.79, -1.11, 0.14, -1.28, -0.26], 't_bbr': 84.2, 'point_corr': 0.973, 't_all': 111.8, 'max_step_mm': 0.84, 'range_mm': 14.6, 'spikes': [0.0387, 0.026, 0.0263, 0.0252]} 0.996350257107394
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; P=entries/mcguire-2014/prep.py
sed -i 's/fmap_sign=1,/fmap_sign=-1,/' $P
(v/bin/python one.py ug71 > o1 2>&1 & v/bin/python one.py dt1017 > o2 2>&1 & v/bin/python one.py pv536 > o3 2>&1 & v/bin/python one.py kz838 > o4 2>&1 & wait)
for o in o1 o2 o3 o4; do tail -n 2 $o; done
cat > look.py <<'E'
import sys,pickle,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0,"entries/mcguire-2014"); import prep
f=prep.snapshot_files(); t=prep.templates(f); m=prep.on_grid(t["mask"],t["affine"])>0; T=prep.on_grid(t["brain"],t["affine"],1)
S=["ug71","dt1017","pv536","kz838"]; fig,ax=plt.subplots(5,7,figsize=(16,13))
sl=[("z",-30),("z",-6),("z",21),("z",48),("x",0),("x",33),("y",-60)]
def cut(v,a,c):
    i={"x":(90-c)//3,"y":(c+126)//3,"z":(c+72)//3}[a]; return (v[i] if a=="x" else v[:,i] if a=="y" else v[:,:,i]).T
for r,s in enumerate([None]+S):
    v=T if s is None else np.zeros(prep.GRID_SHAPE)
    if s: v[m]=pickle.load(open(f"one_{s}.pkl","rb"))["mean"]
    for c,(a,p) in enumerate(sl):
        ax[r,c].imshow(cut(v,a,p),origin="lower",cmap="gray"); ax[r,c].contour(cut(T,a,p),levels=[np.percentile(T[m],12),np.percentile(T[m],60)],colors=["r","c"],linewidths=.5); ax[r,c].axis("off"); ax[r,c].set_title(f"{s} {a}{p}",fontsize=8)
plt.tight_layout(); plt.savefig("look.png",dpi=70)
E
v/bin/python look.py; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/look.png"
}
```

```
158.99293756484985 1.886548
{'t_motion': 43.6, 'fmap_corr': {-1: 0.733, 0: 0.7237, 1: 0.6787}, 'shift_sd_vox': 1.05, 'fmap_move_vox': [-0.013, -0.001, 0.001, -0.021, -0.063, -0.409], 't_fmap': 44.3, 't_syn': 107.8, 't1_mni_corr': 0.793, 'bbr': [0.679, 0.349], 'bbr_move': [6.31, -1.36, -1.5, -0.78, -0.51, -2.48], 't_bbr': 117.8, 'point_corr': 0.971, 't_all': 157.9, 'max_step_mm': 0.41, 'range_mm': 1.45, 'spikes': [0.0203, 0.0202, 0.0187, 0.0204]} 0.9982859507063065
160.05984687805176 1.872988
{'t_motion': 42.5, 'fmap_corr': {-1: 0.8019, 0: 0.8025, 1: 0.7627}, 'shift_sd_vox': 0.917, 'fmap_move_vox': [-0.062, 0.001, 0.02, -0.257, -0.255, -0.674], 't_fmap': 43.0, 't_syn': 109.9, 't1_mni_corr': 0.808, 'bbr': [0.528, 0.304], 'bbr_move': [0.73, 0.23, -2.86, 0.69, -5.28, -1.92], 't_bbr': 118.3, 'point_corr': 0.973, 't_all': 159.0, 'max_step_mm': 0.84, 'range_mm': 14.6, 'spikes': [0.0389, 0.0262, 0.026, 0.0256]} 0.9966605591347006
164.42875337600708 1.84576
{'t_motion': 51.5, 'fmap_corr': {-1: 0.8491, 0: 0.8445, 1: 0.7951}, 'shift_sd_vox': 1.144, 'fmap_move_vox': [-0.004, 0.012, 0.001, 0.069, 0.12, -0.399], 't_fmap': 51.9, 't_syn': 114.3, 't1_mni_corr': 0.75, 'bbr': [0.667, 0.39], 'bbr_move': [-2.1, -0.31, -0.03, 0.38, -0.46, -4.79], 't_bbr': 123.3, 'point_corr': 0.966, 't_all': 163.5, 'max_step_mm': 0.67, 'range_mm': 1.88, 'spikes': [0.0241, 0.029, 0.0222, 0.025]} 0.9975766889296057
162.63045454025269 1.853088
{'t_motion': 49.5, 'fmap_corr': {-1: 0.8527, 0: 0.844, 1: 0.7948}, 'shift_sd_vox': 1.111, 'fmap_move_vox': [-0.021, -0.007, 0.008, -0.169, -0.129, -0.419], 't_fmap': 49.8, 't_syn': 113.2, 't1_mni_corr': 0.81, 'bbr': [0.337, 0.198], 'bbr_move': [-0.45, 1.13, 0.47, 1.31, -3.16, -1.95], 't_bbr': 122.1, 'point_corr': 0.972, 't_all': 161.6, 'max_step_mm': 0.18, 'range_mm': 1.86, 'spikes': [0.0161, 0.0162, 0.0167, 0.0176]} 0.9989952124830073
Fri Jan  1 00:18:44 UTC 2027
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > sign.py <<'E'
import sys,numpy as np; from scipy import ndimage as ndi
sys.path.insert(0,"entries/mcguire-2014"); import prep
f=prep.snapshot_files(); s=sys.argv[1]
get=lambda r: np.asarray(prep.nifti(prep.fetch(f[f"sub-{s}/{r}"]["urls"][0])).dataobj,np.float32)
m1,m2,p1,p2=[get(f"fmap/sub-{s}_{k}.nii.gz").squeeze() for k in("magnitude1","magnitude2","phase1","phase2")]
e=get(f"func/sub-{s}_task-changepoint_run-1_bold.nii.gz")[...,::30].mean(3)
sh,hz,m=prep.fieldmap_shift(p1,p2,m1)
hp=lambda v: ndi.gaussian_filter(v,.6)/ (ndi.gaussian_filter(v,4)+20)
E,M=hp(e),hp(m2); ds=np.arange(-5,5.01,.5); w=6
loc=[]
for d in ds:
    Es=ndi.shift(E,(0,-d,0),order=1)  # Es(y)=E(y+d)
    u=lambda a: ndi.uniform_filter(a,w)
    c=(u(Es*M)-u(Es)*u(M))/np.sqrt((u(Es**2)-u(Es)**2)*(u(M**2)-u(M)**2)+1e-9); loc.append(c)
loc=np.array(loc); b=ds[loc.argmax(0)]; pk=loc.max(0); k=ndi.binary_erosion(m,iterations=3)&(pk>.6)&(np.abs(b)<5)
k2=np.zeros_like(k); k2[::3,::3,::3]=True; k&=k2
off=np.median(b[k]-0)
print(s,k.sum(),"displacement d (EPI(y+d)=mag(y)) vs shift: r=%.2f slope=%.2f"%(np.corrcoef(b[k],sh[k])[0,1],np.polyfit(sh[k],b[k],1)[0]),
 {q:round(float(np.median(b[k&(np.digitize(sh,[-2,-1,0,1,2])==q)])),2) for q in range(6) if (k&(np.digitize(sh,[-2,-1,0,1,2])==q)).sum()>10})
E
for s in ug71 kz838 bb914 us2142; do v/bin/python sign.py $s & done; wait; date -u
```

```
ug71 2231 displacement d (EPI(y+d)=mag(y)) vs shift: r=-0.55 slope=-0.63 {0: 1.5, 1: 1.0, 2: 0.5, 3: 0.0, 4: -0.5, 5: -2.0}
bb914 2235 displacement d (EPI(y+d)=mag(y)) vs shift: r=-0.51 slope=-0.60 {0: 1.75, 1: 1.5, 2: 0.5, 3: 0.0, 4: -0.5, 5: -0.5}
kz838 1984 displacement d (EPI(y+d)=mag(y)) vs shift: r=-0.43 slope=-0.51 {1: 1.0, 2: 0.5, 3: 0.0, 4: -0.5, 5: -1.0}
us2142 2418 displacement d (EPI(y+d)=mag(y)) vs shift: r=-0.44 slope=-0.72 {0: 1.5, 1: 1.0, 2: 0.5, 3: 0.0, 4: -1.0}
Fri Jan  1 00:19:03 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; mkdir -p cache; cat > batch.py <<'E'
import sys,time,pickle,os,multiprocessing as mp,json; sys.path.insert(0,"entries/mcguire-2014")
import prep,numpy as np
def go(a):
    s,f,t,m=a; r=prep.participant(s,f,t,m); pickle.dump(r,open(f"cache/{s}.pkl","wb")); return s,r["log"],float(r["good"].mean())
if __name__=="__main__":
    f=prep.snapshot_files(); t=prep.templates(f); m=prep.on_grid(t["mask"],t["affine"])>0
    S=sorted({n.split("/")[0][4:] for n in f if n.startswith("sub-")}); k=int(sys.argv[1]); S=S[:16] if k==0 else S[16:]
    t0=time.time()
    with mp.get_context("spawn").Pool(4,maxtasksperchild=1) as p:
        for s,l,g in p.imap_unordered(go,[(s,f,t,m) for s in S]):
            print(round(time.time()-t0),s,round(g,4),json.dumps({k:l[k] for k in("t_motion","t_syn","t_all","fmap_corr","t1_mni_corr","bbr","bbr_move","point_corr","max_step_mm","range_mm")}),flush=True)
E
v/bin/python batch.py 0 2>/dev/null; date -u; free -m | head -2
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python batch.py 1 2>/dev/null; date -u; ls cache | wc -l; du -sh cache
```

```
134 bd484 0.9981 {"t_motion": 25.4, "t_syn": 86.6, "t_all": 131.3, "fmap_corr": {"-1": 0.8318, "0": 0.8279, "1": 0.7867}, "t1_mni_corr": 0.834, "bbr": [0.732, 0.352], "bbr_move": [0.37, -0.58, -0.43, 0.18, 0.52, -4.15], "point_corr": 0.974, "max_step_mm": 0.26, "range_mm": 1.58}
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
136 bh2044 0.9976 {"t_motion": 25.6, "t_syn": 87.0, "t_all": 133.6, "fmap_corr": {"-1": 0.7783, "0": 0.7769, "1": 0.733}, "t1_mni_corr": 0.826, "bbr": [0.717, 0.312], "bbr_move": [0.26, -1.57, -0.69, 0.04, -0.34, -3.96], "point_corr": 0.975, "max_step_mm": 0.23, "range_mm": 1.22}
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
[... 160 more lines not kept]
```

```
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
128 lh2143 0.9982 {"t_motion": 25.1, "t_syn": 83.6, "t_all": 126.0, "fmap_corr": {"-1": 0.7794, "0": 0.7876, "1": 0.7534}, "t1_mni_corr": 0.833, "bbr": [0.638, 0.237], "bbr_move": [1.1, -0.72, -0.2, -0.58, -0.6, -4.27], "point_corr": 0.975, "max_step_mm": 1.17, "range_mm": 2.16}
130 kz838 0.9991 {"t_motion": 24.7, "t_syn": 84.6, "t_all": 127.7, "fmap_corr": {"-1": 0.8527, "0": 0.844, "1": 0.7948}, "t1_mni_corr": 0.803, "bbr": [0.522, 0.183], "bbr_move": [3.35, 1.79, 1.26, 1.23, -1.29, -3.48], "point_corr": 0.971, "max_step_mm": 0.18, "range_mm": 1.86}
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > patch.py <<'E'
P="entries/mcguire-2014/prep.py"; s=open(P).read()
a=s.index("def bbr("); b=s.index("def participant(")
new='''def _search(cost, scales, rounds, starts=None):
    """Powell from each start; parameters are in units where one step is about one millimetre."""
    best = None
    for st in (starts if starts is not None else [np.zeros(6)]):
        r = minimize(cost, st, method="Powell", options=dict(xtol=.02, ftol=1e-5, maxiter=rounds),
                     bounds=[(-scales, scales)] * 6)
        if best is None or r.fun < best.fun:
            best = r
    return best


def mi_rigid(epi, epi_aff, t1, t1_aff, mask):
    """Rigid T1 mm -> EPI mm by normalised mutual information, started from the scanner coordinates both images carry
    (they come from one session). Deterministic. Sampled every 3 mm inside the brain."""
    ijk = np.array(np.nonzero(mask[::2, ::2, ::2])) * 2
    p = t1_aff[:3, :3] @ ijk + t1_aff[:3, 3:]; c = p.mean(1)
    v = t1[tuple(ijk)]; vb = np.clip((v / np.percentile(v, 99) * 31).astype(int), 0, 31)
    M = np.eye(4); iA = np.linalg.inv(epi_aff); o = np.empty(p.shape[1]); start = np.zeros(6)
    for sg in (2., 1.):
        e = ndi.gaussian_filter(epi.astype(np.float32), sg); top = np.percentile(e, 99.5)
        def cost(q):
            A = iA @ rigid(np.r_[q[:3] / 50, q[3:]], c)
            _linear(e, A[:3, :3] @ p + A[:3, 3:], o)
            h = np.bincount(vb * 32 + np.clip((o / top * 31).astype(int), 0, 31), minlength=1024).reshape(32, 32) + 1e-3
            h = ndi.gaussian_filter(h, 1.); h /= h.sum(); H = lambda x: -(x * np.log(x)).sum()
            return -(H(h.sum(0)) + H(h.sum(1))) / H(h.ravel())
        start = _search(cost, 25, 8, [start]).x
    return rigid(np.r_[start[:3] / 50, start[3:]], c), start


def bbr(epi, epi_aff, wm, gm, t1_aff, M0):
    """Greve & Fischl (2009): M maps T1 mm to EPI mm; minimises 1 + tanh(-0.5 * percent grey-white contrast). The search
    stays within 6 mm (and 6/50 rad) of the start."""
    w = ndi.gaussian_filter(wm.astype(np.float32), .8)
    edge = (wm > 0) & ~ndi.binary_erosion(wm > 0)
    out = ndi.binary_dilation(gm > 0)
    ijk = np.array(np.nonzero(edge & out)); ijk = ijk[:, ::max(1, ijk.shape[1] // 20000)]
    g = np.array([a[tuple(ijk)] for a in np.gradient(w)])
    nrm = -(t1_aff[:3, :3] @ (g / np.linalg.norm(t1_aff[:3, :3], axis=0)[:, None]))
    k = np.linalg.norm(nrm, axis=0); ijk, nrm = ijk[:, k > 1e-3], nrm[:, k > 1e-3] / k[k > 1e-3]
    p = t1_aff[:3, :3] @ ijk + t1_aff[:3, 3:] + .5 * nrm
    c = p.mean(1); iA = np.linalg.inv(epi_aff)
    a, b = np.empty(p.shape[1]), np.empty(p.shape[1])
    e = ndi.gaussian_filter(epi.astype(np.float32), .3); low = .1 * np.percentile(e, 98)

    def cost(q):
        M = iA @ M0 @ rigid(np.r_[q[:3] / 50, q[3:]], c)
        for s, o in ((-1.5, a), (2., b)):
            _linear(e, M[:3, :3] @ (p + s * nrm) + M[:3, 3:], o)
        t = 1 + np.tanh(-.5 * 200 * (b - a) / (np.abs(a + b) + 1e-3))
        t[(a < low) | (b < low)] = 1.        # no signal: no evidence either way
        return t.mean()
    first = cost(np.zeros(6))
    best = _search(cost, 6, 6, [np.zeros(6), *(s * np.eye(6)[i] * 2 for i in range(6) for s in (-1, 1))])
    return M0 @ rigid(np.r_[best.x[:3] / 50, best.x[3:]], c), first, best.fun, best.x


'''
s=s[:a]+new+s[b:]
i=s.index("        ue = _ants(und, refaff)"); j=s.index("        Mb, c0, c1, px = bbr(")
s=s[:i]+"        M0, mx = mi_rigid(und, refaff, t1b.numpy(), t1aff, bm.numpy() > 0); log[\"mi_move\"] = np.round(mx, 2).tolist()\n"+s[j:]
s=s.replace("# EPI to T1: mutual-information rigid start, then BBR","# EPI to T1: mutual-information rigid start from scanner coordinates, then BBR")
s=s.replace("FLIRT + FNIRT   ANTs","FLIRT + FNIRT   ANTs").replace("started from an ANTs mutual-information rigid fit","started from a mutual-information rigid fit")
# runs argument so the alignment can be tested alone
s=s.replace("def participant(sub, files, tmpl, mask, verbose=False):","def participant(sub, files, tmpl, mask, align_only=False):")
s=s.replace("    for r in range(1, NRUN + 1):\n        im = get(","    for r in range(1, 2 if align_only else NRUN + 1):\n        im = get(")
s=s.replace("        # grid points of a box around","        if align_only:\n            return dict(log=log, Mb=Mb, t1b=t1b.numpy(), und=und)\n        # grid points of a box around")
s=s.replace("runs.append(data.astype(np.int16) if False else data.astype(np.float16) if False else data)","runs.append(None)")
open(P,"w").write(s)
E
python3 patch.py; cat > al.py <<'E'
import sys,time,logging; sys.path.insert(0,"entries/mcguire-2014")
logging.disable(50)
import prep,numpy as np,hashlib,warnings; warnings.filterwarnings("ignore")
f=prep.snapshot_files(); t=prep.templates(f); m=prep.on_grid(t["mask"],t["affine"])>0
r=prep.participant(sys.argv[1],f,t,m,True); l=r["log"]; M=r["Mb"]
R=np.degrees(np.arccos((np.trace(M[:3,:3])-1)/2))
print(sys.argv[1],"mi",l["mi_move"],"bbr",l["bbr"],l["bbr_move"],"total rot %.1f deg"%R,hashlib.md5(r["t1b"].tobytes()).hexdigest()[:6],l["t_syn"],l["t_bbr"])
E
for s in fp878 ug71 id926 ug71; do v/bin/python al.py $s 2>&1 | grep -v Warn & done; wait; date -u
```

```
id926 mi [4.03, 0.73, 0.89, -0.19, -4.69, 1.84] bbr [0.739, 0.225] [-0.19, -3.5, -1.03, 5.27, -5.18, -1.11] total rot 5.4 deg 50c444 69.3 75.3
ug71 mi [10.06, 0.12, -0.96, 0.48, -9.29, 8.0] bbr [0.744, 0.439] [3.13, 5.56, 2.03, -2.83, -5.99, 0.49] total rot 16.3 deg e4c9a2 69.5 76.3
ug71 mi [8.9, 0.22, -1.49, 0.86, -9.06, 7.85] bbr [0.74, 0.391] [-5.32, 5.99, -1.22, -2.82, -4.27, -1.23] total rot 8.6 deg 1d3cce 71.2 77.2
fp878 mi [-3.56, 3.82, -0.35, 1.6, 5.76, 7.63] bbr [0.753, 0.41] [2.91, -0.33, 2.69, -0.46, -3.56, -0.72] total rot 5.0 deg c96ac2 72.9 77.9
Fri Jan  1 00:38:43 UTC 2027
Shell cwd was reset to
```

**Agent**

The two fits still disagree with each other by several millimetres. I'll cache the intermediate images and look at them instead of guessing.

**Agent calls Bash**

```bash
cd $TMPDIR/w; P=entries/mcguire-2014/prep.py
sed -i 's/return dict(log=log, Mb=Mb, t1b=t1b.numpy(), und=und)/return dict(log=log, Mb=Mb, M0=M0, t1b=t1b.numpy(), t1=t1.numpy(), und=und, seg=seg, bm=bm.numpy(), t1aff=t1aff, refaff=refaff, mag=fm["magnitude1"])/' $P
cat >> al.py <<'E'
import pickle; pickle.dump(r,open(f"al_{sys.argv[1]}.pkl","wb"))
E
for s in fp878 ug71 id926 kz838; do v/bin/python al.py $s 2>&1 | grep -v Warn & done; wait
cat > look2.py <<'E'
import pickle,numpy as np,sys; from scipy import ndimage as ndi; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig,ax=plt.subplots(4,6,figsize=(18,14))
for r,s in enumerate(["ug71","fp878"]):
    d=pickle.load(open(f"al_{s}.pkl","rb")); A=d["t1aff"]; sh=d["t1"].shape
    ijk=np.indices(sh).reshape(3,-1); p=A[:3,:3]@ijk+A[:3,3:]
    for k,(nm,M) in enumerate([("identity",np.eye(4)),("bbr",d["Mb"])]):
        E=np.linalg.inv(d["refaff"])@M; e=ndi.map_coordinates(d["und"],E[:3,:3]@p+E[:3,3:],order=1).reshape(sh)
        for c,(ax_,i) in enumerate([(0,sh[0]//2),(0,sh[0]//2+20),(1,sh[1]//2),(1,sh[1]//2-25),(2,sh[2]//2),(2,sh[2]//2+15)]):
            a=ax[2*r+k,c]; a.imshow(np.take(e,i,ax_).T,origin="lower",cmap="gray"); a.contour(np.take(ndi.gaussian_filter((d["seg"]==3)*1.,.5),i,ax_).T,[.5],colors="y",linewidths=.6); a.contour(np.take(d["bm"],i,ax_).T,[.5],colors="r",linewidths=.8); a.set_title(f"{s} {nm}"); a.axis("off")
plt.tight_layout(); plt.savefig("look2.png",dpi=60)
E
v/bin/python look2.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/look2.png"
}
```

```
ug71 mi [-9.84, -2.35, 0.11, -0.08, 9.97, 11.0] bbr [0.918, 0.418] [5.28, -5.82, 3.59, 4.34, -1.42, 0.4] total rot 11.3 deg 6c1fb2 65.9 72.4
id926 mi [3.99, 0.33, 0.58, -0.09, -4.74, 1.45] bbr [0.705, 0.241] [3.45, -5.6, -3.15, 4.65, -5.17, 0.09] total rot 10.7 deg 98ede2 68.4 74.3
fp878 mi [-3.45, 3.13, 0.17, 1.44, 5.21, 7.63] bbr [0.7, 0.309] [-2.07, 3.12, 1.2, 1.45, -5.73, -3.38] total rot 9.7 deg 2eab79 68.8 74.6
kz838 mi [-8.55, 1.57, -0.59, -0.59, 13.92, 9.89] bbr [1.144, 0.729] [-5.99, -3.97, -3.5, -1.33, -1.62, 2.41] total rot 17.6 deg 794ada 70.7 75.5
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > patch2.py <<'E'
P="entries/mcguire-2014/prep.py"; s=open(P).read()
a=s.index("def _search("); b=s.index("def bbr(")
new='''def _search(cost, limit, rounds, starts):
    """Powell from each start; rotations are in units of 1/50 rad, so that one unit moves the cortex about 1 mm."""
    best = None
    for st in starts:
        r = minimize(cost, st, method="Powell", options=dict(xtol=.02, ftol=1e-5, maxiter=rounds),
                     bounds=[(-limit, limit)] * 6)
        if best is None or r.fun < best.fun:
            best = r
    return best


def tissue(t1b, mask):
    """Three intensity classes of the bias-corrected brain (CSF, grey, white) by k-means on clipped intensities."""
    v = ndi.gaussian_filter(t1b, .5)[mask]; v = np.clip(v, *np.percentile(v, [1, 99]))
    c = np.percentile(v, [10, 40, 80]).astype(float)
    for _ in range(100):
        k = np.abs(v[:, None] - c).argmin(1); n = np.array([v[k == i].mean() for i in range(3)])
        if np.abs(n - c).max() < 1e-3 * c[2]: break
        c = n
    seg = np.zeros(mask.shape, int); seg[mask] = k + 1
    return seg


'''
s=s[:a]+new+s[b:]
i=s.index('        seg = ants.atropos('); j=s.index('        t1aff = np.asarray'); s=s[:i]+"        seg = tissue(t1b.numpy(), bm.numpy() > 0)\n"+s[j:]
i=s.index("        M0, mx = mi_rigid("); j=s.index("        Mb, c0, c1, px = bbr("); s=s[:i]+s[j:]
s=s.replace("bbr(und, refaff, wm, seg == 2, t1aff, M0)","bbr(und, refaff, wm, seg == 2, t1aff, np.eye(4))").replace("Mb=Mb, M0=M0,","Mb=Mb,")
s=s.replace("mutual-information rigid start from scanner coordinates, then BBR","BBR from the scanner coordinates, as both come from one session").replace("started from a mutual-information rigid fit","started from the scanner coordinates of the one session")
open(P,"w").write(s)
E
python3 patch2.py
cat > t3.py <<'E'
import sys,pickle,time,numpy as np; sys.path.insert(0,"entries/mcguire-2014"); import prep; from scipy import ndimage as ndi
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig,ax=plt.subplots(4,5,figsize=(18,16))
for r,s in enumerate(["ug71","fp878","id926","kz838"]):
    d=pickle.load(open(f"al_{s}.pkl","rb")); seg=prep.tissue(d["t1b"],d["bm"]>0); wm=ndi.binary_opening(seg==3); t=time.time()
    M,c0,c1,x=prep.bbr(d["und"],d["refaff"],wm,seg==2,d["t1aff"],np.eye(4)); print(s,[round((seg==k).sum()/(seg>0).sum(),2) for k in(1,2,3)],round(c0,3),round(c1,3),x.round(2),round(time.time()-t,1))
    A=d["t1aff"]; sh=d["t1"].shape; p=A[:3,:3]@np.indices(sh).reshape(3,-1)+A[:3,3:]; E=np.linalg.inv(d["refaff"])@M
    e=ndi.map_coordinates(d["und"],E[:3,:3]@p+E[:3,3:],order=1).reshape(sh)
    for c,(im,a_,i) in enumerate([(e,0,sh[0]//2+20),(e,1,sh[1]//2),(e,2,sh[2]//2+15),(d["t1b"],2,sh[2]//2+15),(d["t1b"],0,sh[0]//2+20)]):
        a=ax[r,c]; a.imshow(np.take(im,i,a_).T,origin="lower",cmap="gray",vmax=np.percentile(im,99.8)); a.contour(np.take(wm*1.,i,a_).T,[.5],colors="y",linewidths=.6); a.set_title(s); a.axis("off")
plt.tight_layout(); plt.savefig("t3.png",dpi=60)
E
v/bin/python t3.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/t3.png"
}
```

```
ug71 [np.float64(0.13), np.float64(0.42), np.float64(0.45)] 0.301 0.287 [ 0.37 -0.17 -0.53 -0.22 -0.12  0.44] 1.9
fp878 [np.float64(0.11), np.float64(0.47), np.float64(0.42)] 0.513 0.429 [ 0.44  0.31 -1.04  0.44 -1.23 -1.05] 2.3
id926 [np.float64(0.11), np.float64(0.44), np.float64(0.45)] 0.926 0.464 [ 0.6   0.4   0.18 -0.19 -0.76 -4.46] 3.0
kz838 [np.float64(0.15), np.float64(0.41), np.float64(0.44)] 0.273 0.264 [ 0.35  0.35 -0.54 -0.1  -0.31  0.11] 2.3
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import ants,inspect; print([p for p in inspect.signature(ants.registration).parameters])
E
cat > patch3.py <<'E'
P="entries/mcguire-2014/prep.py"; s=open(P).read()
s=s.replace('random_seed=1)','random_seed=1, singleprecision=False,\n                               aff_random_sampling_rate=1.0)')
s=s.replace("        w = ants.registration(Tb, t1b,","        hi = float(np.percentile(t1b.numpy()[bm.numpy() > 0], 99.5)); t1b = ants.threshold_image(t1b, hi, 1e9) * hi + t1b * ants.threshold_image(t1b, -1e9, hi)\n        w = ants.registration(Tb, t1b,")
s=s.replace('        log["bbr"] = [','        log["bbr_other_sign"] = round(float(bbr(undistort(-tmpl["fmap_sign"], shift), refaff, wm, seg == 2, t1aff, np.eye(4))[2]), 3)\n        log["bbr"] = [')
open(P,"w").write(s)
E
python3 patch3.py
sed -i 's/,l\["t_syn"\]/,l["t1_mni_corr"],l["bbr_other_sign"],l["t_syn"]/' al.py
for s in fp878 fp878 pv536 us2142; do v/bin/python al.py $s 2>&1 | grep -v Warn & done; wait; date -u
```

```
['fixed', 'moving', 'type_of_transform', 'initial_transform', 'outprefix', 'mask', 'moving_mask', 'mask_all_stages', 'grad_step', 'flow_sigma', 'total_sigma', 'aff_metric', 'aff_sampling', 'aff_random_sampling_rate', 'syn_metric', 'syn_sampling', 'reg_iterations', 'aff_iterations', 'aff_shrink_factors', 'aff_smoothing_sigmas', 'write_composite_transform', 'verbose', 'multivariate_extras', 'restrict_transformation', 'smoothing_in_mm', 'singleprecision', 'use_legacy_histogram_matching', 'kwargs']
Traceback (most recent call last):
  File "/tmp/claude-1001/w/al.py", line 7, in <module>
    print(sys.argv[1],"mi",l["mi_move"],"bbr",l["bbr"],l["bbr_move"],"total rot %.1f deg"%R,hashlib.md5(r["t1b"].tobytes()).hexdigest()[:6],l["t1_mni_corr"],l["bbr_other_sign"],l["t_syn"],l["t_bbr"])
                           ~^^^^^^^^^^^
KeyError: 'mi_move'
Traceback (most recent call last):
  File "/tmp/claude-1001/w/al.py", line 7, in <module>
    print(sys.argv[1],"mi",l["mi_move"],"bbr",l["bbr"],l["bbr_move"],"total rot %.1f deg"%R,hashlib.md5(r["t1b"].tobytes()).hexdigest()[:6],l["t1_mni_corr"],l["bbr_other_sign"],l["t_syn"],l["t_bbr"])
                           ~^^^^^^^^^^^
KeyError: 'mi_move'
Traceback (most recent call last):
  File "/tmp/claude-1001/w/al.py", line 7, in <module>
    print(sys.argv[1],"mi",l["mi_move"],"bbr",l["bbr"],l["bbr_move"],"total rot %.1f deg"%R,hashlib.md5(r["t1b"].tobytes()).hexdigest()[:6],l["t1_mni_corr"],l["bbr_other_sign"],l["t_syn"],l["t_bbr"])
                           ~^^^^^^^^^^^
KeyError: 'mi_move'
Traceback (most recent call last):
  File "/tmp/claude-1001/w/al.py", line 7, in <module>
    print(sys.argv[1],"mi",l["mi_move"],"bbr",l["bbr"],l["bbr_move"],"total rot %.1f deg"%R,hashlib.md5(r["t1b"].tobytes()).hexdigest()[:6],l["t1_mni_corr"],l["bbr_other_sign"],l["t_syn"],l["t_bbr"])
                           ~^^^^^^^^^^^
[... 3 more lines not kept]
```

**Agent**

The seed argument is no longer part of ANTsPy's signature, so I'll set ANTs' own seed variable. While that retest runs I'll write the model, GLM and permutation code.

**Agent calls Bash**

```bash
cd $TMPDIR/w; P=entries/mcguire-2014/prep.py
python3 - <<'E'
P="entries/mcguire-2014/prep.py"; s=open(P).read()
s=s.replace('    os.environ.setdefault(_v, "1")\n','    os.environ.setdefault(_v, "1")\nos.environ["ANTS_RANDOM_SEED"] = "1"   # the affine stage is then the same on every run\n')
s=s.replace("random_seed=1, ","")
open(P,"w").write(s)
E
sed -i 's/"mi",l\["mi_move"\],//' al.py
for s in fp878 fp878 pv536 us2142; do v/bin/python al.py $s 2>&1 | grep -v Warn & done; wait; date -u
```

**Agent calls Write**

```json
{
 "file_path": "entries/mcguire-2014/model.py",
 "content": "\"\"\"Behaviour, the normative model, first-level designs and group statistics for McGuire et al. (2014), ds003772.\n\nLetters M1 to M9 and O1 to O9 are those of the header of claims/mcguire-2014.yaml. A parameter with no other source\nnamed is from the criterion of the claim that uses it. Choices made here, none of them in the paper:\n  - rows left out of the behavioural regression under O4a: those where trial t or trial t+1 is invalid, since the update\n    of row t ends at the prediction of trial t+1;\n  - RU of the first trial of a run is 0.5 under O1a (it is multiplied by 1 - CPP = 0 there);\n  - the edge term is -sign(q) (q/150)^2, with q the position less 150, so that it is positive towards the centre;\n  - the cluster-defining t is that of one-sided p = 0.001 (the usual randomise input), and the null is the largest mass\n    of either sign, which makes the corrected p two-tailed; the two-sided threshold is run as a variant.\n\"\"\"\nimport io, itertools, re\nimport numba as nb\nimport numpy as np\nimport pandas as pd\nfrom concurrent.futures import ThreadPoolExecutor\nfrom numpy.polynomial import legendre\nfrom scipy import ndimage as ndi, stats\nfrom scipy.stats import gamma\n\nimport prep\n\nKEYS = {\"outcome noise\": \"noise\", \"outcome value\": \"rew\", \"isChangeTrial\": \"cp\", \"current state\": \"mu\",\n        \"current outcome\": \"X\", \"current prediction\": \"B\"}\n\n\ndef load_events(files):\n    names = sorted(n for n in files if n.endswith(\"_events.tsv\"))\n    def one(n):\n        d = pd.read_csv(io.BytesIO(prep.fetch(files[n][\"urls\"][0])), sep=\"\\t\").rename(columns=KEYS)\n        return d.assign(sub=re.search(r\"sub-(\\w+?)/\", n)[1], run=int(re.search(r\"run-(\\d)\", n)[1]))\n    with ThreadPoolExecutor(8) as p:\n        d = pd.concat(list(p.map(one, names)))\n    return d.sort_values([\"sub\", \"run\", \"onset\"]).reset_index(drop=True)\n\n\n# --- M1 ------------------------------------------------------------------------\ndef normative(X, sigma, start, H=0.1):\n    \"\"\"Equations 2 to 6 on one run. Returns belief before each outcome, CPP and RU. start is O1: 'a' or 'b'.\"\"\"\n    n = len(X); belief, cpp, ru = np.zeros(n), np.zeros(n), np.zeros(n)\n    B, r = 150., .5\n    for t in range(n):\n        s2 = sigma ** 2 / (1 - r); d = X[t] - B\n        belief[t], ru[t] = B, r\n        u = H / 300\n        c = 1. if (t == 0 and start == \"a\") else u / (u + (1 - H) * np.exp(-d * d / 2 / s2) / np.sqrt(2 * np.pi * s2))\n        cpp[t] = c\n        B = B + (c + r * (1 - c)) * d\n        V = c * sigma ** 2 + (1 - c) * r * sigma ** 2 + c * (1 - c) * (d * (1 - r)) ** 2\n        r = V / (V + sigma ** 2)\n    return belief, cpp, ru\n\n\ndef add_model(d):\n    \"\"\"Adds the normative variables for both starts and three hazard rates, the update, delta and the invalid flags (M4).\"\"\"\n    d = d.copy(); g = d.groupby([\"sub\", \"run\"], sort=False)\n    for st in \"ab\":\n        for H in (.1, .05, .2):\n            o = [normative(x.X.to_numpy(float), float(x.noise.iloc[0]), st, H) for _, x in g]\n            tag = \"\" if H == .1 else f\"_{H}\"\n            for i, k in enumerate((\"belief\", \"cpp\", \"ru\")):\n                d[f\"{k}_{st}{tag}\"] = np.concatenate([q[i] for q in o])\n    pB, pX = g.B.shift(), g.X.shift()\n    d[\"err\"] = (d.B < np.minimum(pB, pX) - 30) | (d.B > np.maximum(pB, pX) + 30)\n    d[\"invalid\"] = d.err | g.err.shift(fill_value=False).astype(bool) if \"err\" in d else d.err\n    d[\"invalid\"] = d.err | d.groupby([\"sub\", \"run\"], sort=False).err.shift(fill_value=False).astype(bool)\n    nxt = d.groupby([\"sub\", \"run\"], sort=False).invalid.shift(-1)\n    d[\"skip_row\"] = d.invalid | (nxt == True)\n    d[\"update\"] = g.B.shift(-1) - d.B\n    d[\"delta\"] = d.X - d.B\n    d[\"trial\"] = g.cumcount(); d[\"n\"] = g.B.transform(\"size\")\n    return d\n\n\n# --- M2, M3 --------------------------------------------------------------------\nTERMS = [\"intercept\", \"fixed\", \"cpp\", \"ru\", \"reward\", \"edge\"]\nBEH_READINGS = [\"\".join(o) for o in itertools.product(\"ab\", repeat=4)]      # O1, O2, O3, O4\n\n\ndef rows(x, o4):\n    return x[x[\"update\"].notna() & ~(x.skip_row if o4 == \"a\" else False)]\n\n\ndef design(x, o):\n    D, C, R = x.delta.to_numpy(), x[\"cpp_\" + o[0]].to_numpy(), x[\"ru_\" + o[0]].to_numpy()\n    q = (x.X if o[1] == \"a\" else x.B).to_numpy(float) - 150\n    r = x.rew.to_numpy(float) if o[2] == \"a\" else 2. * x.rew.to_numpy() - 1\n    return np.column_stack([np.ones(len(x)), D, C * D, R * (1 - C) * D, r * D, -np.sign(q) * (q / 150) ** 2])\n\n\ndef ols(A, y):\n    b = np.linalg.lstsq(A, y, rcond=None)[0]; e = y - A @ b\n    return b, e\n\n\ndef fit_behaviour(d, o):\n    \"\"\"M2 per participant under reading o. Returns coefficients with r2, and the residual aligned to d's rows.\"\"\"\n    res = pd.Series(np.nan, index=d.index); out = {}\n    for s, x in d.groupby(\"sub\"):\n        x = rows(x, o[3]); y = x[\"update\"].to_numpy(); b, e = ols(design(x, o), y)\n        res[x.index] = e; out[s] = [*b, 1 - e @ e / ((y - y.mean()) @ (y - y.mean()))]\n    return pd.DataFrame(out, index=TERMS + [\"r2\"]).T, res\n\n\ndef signed_rank(x):\n    x = np.asarray(x, float); x = x[np.isfinite(x)]\n    return stats.wilcoxon(x).pvalue if np.any(x != 0) else 1.\n\n\ndef iqr(x):\n    return \"%.3f [%.3f, %.3f]\" % tuple(np.percentile(x, [50, 25, 75]))\n\n\ndef nested_z(A, extra, y):\n    \"\"\"z-transformed F of adding `extra` to A, and the last coefficient.\"\"\"\n    _, e0 = ols(A, y); b, e1 = ols(np.column_stack([A, extra]), y)\n    df = len(y) - A.shape[1] - 1\n    F = (e0 @ e0 - e1 @ e1) / (e1 @ e1 / df)\n    return -stats.norm.ppf(np.clip(stats.f.sf(F, 1, df), 1e-15, 1 - 1e-15)), b[-1]\n\n\n# --- M6 ------------------------------------------------------------------------\n_t = np.arange(0, 40, .01)\ndef _box(h):\n    \"\"\"A 1 s event convolved with h, scaled to a peak of 1.\"\"\"\n    y = np.convolve(h, np.ones(100))[:len(_t)]; return y / y.max()\nHRF = {\"BLOCK\": _box(_t ** 4 * np.exp(-_t)),                                             # O5a, AFNI BLOCK(1,1)\n       \"GAM\": _box(_t ** 8.6 * np.exp(-_t / .547)),                                      # O5a, AFNI GAM\n       \"DG\": _box(gamma.pdf(_t, 6) - gamma.pdf(_t, 16) / 6)}                             # O5b, double gamma\n\n\ndef kernel(onsets, hrf):\n    \"\"\"(226, trials): response to each trial at the middle of each acquisition, the time slices were aligned to.\"\"\"\n    lag = (np.arange(prep.NVOL) * prep.TR + prep.TR / 2)[:, None] - np.asarray(onsets)[None]\n    return np.interp(lag, _t, HRF[hrf], left=0, right=0)\n\n\ndef zscore(v, use):\n    m = use & np.isfinite(v); z = (v - v[m].mean()) / v[m].std(ddof=1)\n    return np.where(np.isfinite(v), z, 0.)\n\n\nclass First:\n    \"\"\"First-level pieces of one participant: kernels, baseline and nuisance regressors, and design columns.\"\"\"\n    def __init__(self, x, motion):\n        self.x = x.reset_index(drop=True); self.motion = motion\n        x = self.x\n        self.nuis = ((x.trial == 0) | (x.trial == x.n - 1) | x.invalid).to_numpy()\n        T = prep.NVOL\n        L = legendre.legvander(np.linspace(-1, 1, T), 4)\n        self.base = np.zeros((4 * T, 44))\n        for r in range(4):\n            m = motion[r] - motion[r].mean(0)\n            self.base[r * T:(r + 1) * T, r * 11:(r + 1) * 11] = np.column_stack([L, m / (m.std(0) + 1e-12)])\n        self.K, self.Q = {}, {}\n        for h in HRF:\n            K = np.zeros((4 * T, len(x)))\n            for r in range(4):\n                i = np.flatnonzero(x.run == r + 1); K[r * T:(r + 1) * T, i] = kernel(x.onset[i], h)\n            self.K[h] = K\n            self.Q[h] = np.linalg.qr(np.column_stack([self.base, K[:, self.nuis]]))[0]\n\n    def clean(self, A, h):\n        return A - self.Q[h] @ (self.Q[h].T @ A)\n\n    def reg(self, v, h, o9):\n        \"\"\"A modulator, z-scored over all trials (O9a) or the valid ones (O9b), on the trials the main regressor holds.\"\"\"\n        z = zscore(np.asarray(v, float), np.ones(len(self.x), bool) if o9 == \"a\" else ~self.nuis)\n        return self.K[h][:, ~self.nuis] @ z[~self.nuis]\n\n    def main(self, h):\n        return self.K[h][:, ~self.nuis].sum(1)\n\n\ndef residual_reading(res, delta, o6):\n    \"\"\"O6: residual times sign of delta, residual over delta (0 where delta is 0), or the residual itself.\"\"\"\n    res, delta = np.asarray(res, float), np.asarray(delta, float)\n    return {\"a\": res * np.sign(delta), \"b\": np.divide(res, delta, out=np.where(np.isnan(res), np.nan, 0.), where=delta != 0),\n            \"c\": res}[o6]\n\n\nMAP_READINGS = list(itertools.product(\"ab\", HRF, \"abc\", \"ab\"))                          # O1, O5, O6, O9\nRES_READINGS = list(itertools.product(\"ab\", HRF, \"abc\", \"ab\", \"ab\", \"ab\"))              # the same, with O2 and O4\n\n\ndef first_level(x, motion, resid, Y):\n    \"\"\"Coefficient maps of M6 for every reading. resid: {(O1, O2, O4): residual aligned to x}; Y (904, voxels).\n    Returns CPP, RU and reward maps per MAP_READINGS (with O2a and O4a) and the residual map per RES_READINGS.\"\"\"\n    f = First(x, motion); d = f.x\n    cols, index = [], {}\n    def col(key, v):\n        if key not in index:\n            index[key] = len(cols); cols.append(v())\n        return index[key]\n    def need(o1, h, o6, o9, o2, o4):\n        return [col((\"main\", h), lambda: f.clean(f.main(h), h)),\n                col((\"X\", h, o9), lambda: f.clean(f.reg(d.X, h, o9), h)),\n                col((\"cpp\", o1, h, o9), lambda: f.clean(f.reg(d[\"cpp_\" + o1], h, o9), h)),\n                col((\"ru\", o1, h, o9), lambda: f.clean(f.reg(d[\"ru_\" + o1], h, o9), h)),\n                col((\"rew\", h, o9), lambda: f.clean(f.reg(d.rew, h, o9), h)),\n                col((\"res\", o1, h, o6, o9, o2, o4),\n                    lambda: f.clean(f.reg(residual_reading(resid[o1, o2, o4], d.delta, o6), h, o9), h))]\n    plan = {r: need(*r) for r in RES_READINGS}\n    A = np.array(cols).T\n    XY = A.T.astype(np.float32) @ Y; G = A.T @ A\n    main = np.empty((len(MAP_READINGS), 3, Y.shape[1]), np.float32); res = np.empty((len(RES_READINGS), Y.shape[1]), np.float32)\n    for i, r in enumerate(RES_READINGS):\n        k = plan[r]; iG = np.linalg.inv(G[np.ix_(k, k)]).astype(np.float32)\n        res[i] = iG[5] @ XY[k]\n        if r[4:] == (\"a\", \"a\"):\n            main[MAP_READINGS.index(r[:4])] = iG[2:5] @ XY[k]\n    return main, res\n\n\ndef roi_glm(f, y, mods, h, o9):\n    \"\"\"Coefficients of the modulators in `mods` (trial vectors) for time courses y (904, regions), with the main effect.\"\"\"\n    A = f.clean(np.column_stack([f.main(h)] + [f.reg(v, h, o9) for v in mods]), h)\n    return np.linalg.lstsq(A, y, rcond=None)[0][1:]\n\n\ndef single_trials(f, y, h, o1, o9, method, remove=True):\n    \"\"\"M9: amplitudes per trial from time courses y (904, regions). `remove` takes out baseline, CPP, RU and reward first\n    (baseline alone when False). LSS fits one model per trial (that trial, all others); LSA one model with every trial.\"\"\"\n    N = f.base\n    if remove:\n        N = np.column_stack([N] + [f.reg(v, h, o9) for v in (f.x[\"cpp_\" + o1], f.x[\"ru_\" + o1], f.x.rew)])\n    Q = np.linalg.qr(N)[0]; K = f.K[h]; K = K - Q @ (Q.T @ K); y = y - Q @ (Q.T @ y)\n    if method == \"LSA\":\n        return np.linalg.lstsq(K, y, rcond=None)[0]\n    tot = K.sum(1); kk = (K * K).sum(0); kt = K.T @ tot; tt = tot @ tot\n    ko = kt - kk; oo = tt - 2 * kt + kk                      # with the sum of the other trials\n    ky = K.T @ y; oy = tot @ y - ky\n    return (oo[:, None] * ky - ko[:, None] * oy) / (kk * oo - ko ** 2)[:, None]\n\n\n# --- M7 ------------------------------------------------------------------------\ndef neighbours(mask):\n    \"\"\"(voxels, 13): indices of the earlier half of the 26 neighbours inside the mask, -1 where there is none.\"\"\"\n    idx = -np.ones(np.array(mask.shape) + 2, np.int64); idx[1:-1, 1:-1, 1:-1][mask] = np.arange(mask.sum())\n    v = np.array(np.nonzero(mask)) + 1\n    off = [o for o in itertools.product((-1, 0, 1), repeat=3) if o < (0, 0, 0)]\n    return np.column_stack([idx[v[0] + a, v[1] + b, v[2] + c] for a, b, c in off])\n\n\n@nb.njit(parallel=True, fastmath=True)\ndef _max_mass(S, Z, ss, nbr, thr):\n    \"\"\"Largest cluster mass of either sign for each row of sign flips S; Z (subjects, voxels), ss their sums of squares.\"\"\"\n    P, n = S.shape; V = Z.shape[1]; out = np.zeros(P); rt = np.sqrt(n * (n - 1.)); blk = 50\n    # |t| > thr exactly where |sum| exceeds a per-voxel bound\n    bound = np.empty(V, np.float32)\n    for v in range(V):\n        bound[v] = np.sqrt(ss[v] * thr * thr * n / (n - 1. + thr * thr))\n    for b in nb.prange((P + blk - 1) // blk):\n        lo = b * blk; hi = min(P, lo + blk)\n        M = np.dot(S[lo:hi], Z)\n        par = np.full(V, -1, np.int64); mass = np.zeros(V); hit = np.empty(V, np.int64)\n        for p in range(hi - lo):\n            k = 0\n            for v in range(V):\n                if abs(M[p, v]) > bound[v]:\n                    s = M[p, v]; par[v] = v; hit[k] = v; k += 1\n                    mass[v] = abs(s) * np.sqrt((n - 1.) / (n * ss[v] - s * s))\n                    for j in range(nbr.shape[1]):\n                        u = nbr[v, j]\n                        if u >= 0 and par[u] >= 0 and (M[p, u] > 0) == (s > 0):\n                            a = v\n                            while par[a] != a: a = par[a]\n                            while par[u] != u: u = par[u]\n                            if a != u:\n                                if a < u: par[u] = a; mass[a] += mass[u]\n                                else: par[a] = u; mass[u] += mass[a]\n            m = 0.\n            for i in range(k):\n                v = hit[i]\n                if mass[v] > m: m = mass[v]\n            for i in range(k):\n                par[hit[i]] = -1; mass[hit[i]] = 0.\n            out[lo + p] = m\n    return out\n\n\ndef tmap(Z):\n    return Z.mean(0) / (Z.std(0, ddof=1) / np.sqrt(len(Z)) + 1e-20)\n\n\nclass Group:\n    def __init__(self, mask, n=32):\n        self.mask, self.n, self.nbr = mask, n, neighbours(mask)\n        self.ijk = np.array(np.nonzero(mask)); self.xyz = (prep.GRID_AFFINE[:3, :3] @ self.ijk + prep.GRID_AFFINE[:3, 3:]).T\n        self.flips = {}\n\n    def signs(self, seed, nperm=5000):\n        if (seed, nperm) not in self.flips:\n            self.flips[seed, nperm] = np.random.default_rng(seed).choice(np.array([-1., 1.], np.float32), (nperm, self.n))\n        return self.flips[seed, nperm]\n\n    def label(self, keep):\n        v = np.zeros(self.mask.shape, bool); v[self.mask] = keep\n        lab, n = ndi.label(v, np.ones((3, 3, 3))); return lab[self.mask], n\n\n    def corrected(self, Z, seed, thr=None, nperm=5000):\n        \"\"\"t map, and the map kept at corrected two-tailed p < 0.05 by cluster mass (0 elsewhere).\"\"\"\n        Z = np.ascontiguousarray(Z, np.float32)\n        thr = stats.t.isf(.001, self.n - 1) if thr is None else thr\n        t = tmap(Z)\n        null = _max_mass(self.signs(seed, nperm), Z, (Z.astype(float) ** 2).sum(0) + 1e-20, self.nbr, thr)\n        kept = np.zeros_like(t); ps = []\n        for sg in (1, -1):\n            lab, n = self.label(sg * t > thr)\n            if n:\n                m = np.bincount(lab, np.abs(t), n + 1)[1:]\n                p = (1 + (null[:, None] >= m[None]).sum(0)) / (nperm + 1)\n                k = np.r_[False, p < .05][lab]; kept[k] = t[k]; ps += list(p[p < .2])\n        return t, kept, sorted(ps)\n\n    def conjunction(self, maps, sign, extent=10):\n        \"\"\"Voxels that survive with the given sign in every map, in clusters of `extent` or more; minimum |t| there.\"\"\"\n        m = np.min([sign * k for k in maps], 0); keep = m > 0\n        lab, n = self.label(keep)\n        size = np.bincount(lab, minlength=n + 1); size[0] = 0\n        keep = size[lab] >= extent\n        return np.where(keep, sign * m, 0.)\n\n    def near(self, kept, peak, sign, radius=15., side=None):\n        \"\"\"Surviving voxels of the right sign within `radius` mm of a printed peak: number, distance of the nearest, top t.\"\"\"\n        d = np.linalg.norm(self.xyz - np.array(peak, float), axis=1); k = sign * kept > 0\n        if side:\n            k &= (self.xyz[:, 0] > 0) if side == \"R\" else (self.xyz[:, 0] < 0)\n        i = k & (d <= radius)\n        return int(i.sum()), float(d[k].min()) if k.any() else np.inf, float(sign * (sign * kept[i]).max()) if i.any() else np.nan\n\n    def clusters(self, kept, minimum=1):\n        \"\"\"Table of clusters: size, peak t, peak position, and the label map.\"\"\"\n        out = []\n        full = np.zeros(len(kept), int); c = 0\n        for sg in (1, -1):\n            lab, n = self.label(sg * kept > 0)\n            for i in range(1, n + 1):\n                w = np.flatnonzero(lab == i)\n                if len(w) >= minimum:\n                    c += 1; full[w] = c; k = w[np.abs(kept[w]).argmax()]\n                    out.append((c, len(w), round(float(kept[k]), 2), *self.xyz[k].astype(int)))\n        return pd.DataFrame(out, columns=[\"label\", \"voxels\", \"peak_t\", \"x\", \"y\", \"z\"]), full\n"
}
```

```
fp878 bbr [0.508, 0.426] [0.59, 0.35, -1.04, 0.38, -1.1, -0.99] total rot 1.4 deg e7e26c 0.811 0.437 93.2 102.2
fp878 bbr [0.508, 0.426] [0.59, 0.35, -1.04, 0.38, -1.1, -0.99] total rot 1.4 deg e7e26c 0.811 0.437 92.4 102.4
pv536 bbr [0.326, 0.29] [-0.99, 0.72, 0.11, 0.07, -0.27, -0.98] total rot 1.4 deg 3486a9 0.768 0.325 92.8 103.4
us2142 bbr [0.464, 0.439] [0.18, -0.93, 0.44, -0.39, -0.13, -0.73] total rot 1.2 deg 558820 0.742 0.46 97.3 105.1
Fri Jan  1 00:45:06 UTC 2027
Shell cwd was reset to
```

```
File created successfully at: entries/mcguire-2014/model.py (file state is current in your context — no need to Read it back)
```

**Agent**

Registration is now identical across repeated runs, and the boundary cost also prefers sign −1. I'll rerun all participants in two halves and unit-test the GLM and permutation code alongside.

**Agent calls Bash**

```bash
cd $TMPDIR/w; P=entries/mcguire-2014/model.py
sed -i '/if "err" in d else d.err/d' $P
sed -i 's/^import prep,numpy as np$/import prep,numpy as np,logging; logging.disable(50)/; s/"bbr","bbr_move"/"bbr","bbr_other_sign","bbr_move"/; s/("t_motion","t_syn","t_all",/("t_all",/' batch.py
v/bin/python batch.py 0 2>&1 | grep -v Warn; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ut.py <<'E'
import sys,time,pickle,numpy as np; sys.path.insert(0,"entries/mcguire-2014")
import prep,model as M
from scipy import stats
f=prep.snapshot_files(); d=M.add_model(M.load_events(f)); print(d.shape,d.invalid.sum())
t=time.time(); R={o:M.fit_behaviour(d,o) for o in M.BEH_READINGS}; print("beh",time.time()-t); print(R["aaaa"][0].median().round(3).to_dict())
r=pickle.load(open("one_kz838.pkl","rb")); x=d[d["sub"]=="kz838"]
res={(o[0],o[1],o[3]):R[o][1][x.index].to_numpy() for o in M.BEH_READINGS if o[2]=="a"}
Y=np.concatenate(r["Y"]).astype(np.float32); t=time.time(); a,b=M.first_level(x,r["motion"],res,Y); print("first",a.shape,b.shape,time.time()-t)
# check one reading against a direct least-squares fit
F=M.First(x,r["motion"]); k=M.MAP_READINGS.index(("a","DG","a","a")); v=12345
A=np.column_stack([F.base,F.K["DG"][:,F.nuis],F.main("DG"),F.reg(x.X,"DG","a"),F.reg(x.cpp_a,"DG","a"),F.reg(x.ru_a,"DG","a"),F.reg(x.rew,"DG","a"),F.reg(M.residual_reading(res["a","a","a"],x.delta,"a"),"DG","a")])
print(np.linalg.lstsq(A,Y[:,v],rcond=None)[0][-4:-1],a[k,:,v])
# LSS against direct
y=Y[:,[v]]; l=M.single_trials(F,y,"DG","a","a","LSS"); N=np.column_stack([F.base,F.reg(x.cpp_a,"DG","a"),F.reg(x.ru_a,"DG","a"),F.reg(x.rew,"DG","a")]); K=F.K["DG"]; i=50
print(l[i],np.linalg.lstsq(np.column_stack([N,K[:,i],np.delete(K,i,1).sum(1)]),y,rcond=None)[0][-2])
# permutation test: false positives on smooth noise, and brute-force check of the largest mass
from scipy import ndimage as ndi
m=np.zeros(prep.GRID_SHAPE,bool); m[12:48,12:60,12:48]=True; G=M.Group(m); rng=np.random.default_rng(0)
Z=np.array([ndi.gaussian_filter(rng.standard_normal(m.shape),.85)[m] for _ in range(32)],np.float32)
S=G.signs(1,200); thr=stats.t.isf(.001,31); t=time.time(); n=M._max_mass(S,Z,(Z.astype(float)**2).sum(0),G.nbr,thr); print("compile+",time.time()-t)
def brute(s):
    q=M.tmap(s[:,None]*Z); best=0
    for g in(1,-1):
        lab,k=G.label(g*q>thr); best=max(best,np.bincount(lab,np.abs(q),k+1)[1:].max() if k else 0)
    return best
print("max mass diff",max(abs(brute(S[j])-n[j]) for j in range(40)),n[:5])
t=time.time(); G.corrected(Z,3); print("5000 perms, %d voxels: %.1f s"%(m.sum(),time.time()-t))
fp=0
for s in range(40):
    Z=np.array([ndi.gaussian_filter(rng.standard_normal(m.shape),.85)[m] for _ in range(32)],np.float32); fp+=np.any(G.corrected(Z,s,nperm=500)[1])
print("family-wise false positives",fp,"of 40")
E
v/bin/python ut.py 2>&1 | grep -v Warn
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python batch.py 1 2>&1 | grep -v Warn; date -u
```

```
158 bb914 0.997 {"t_all": 155.5, "fmap_corr": {"-1": 0.8534, "0": 0.8475, "1": 0.816}, "t1_mni_corr": 0.816, "bbr": [0.39, 0.381], "bbr_other_sign": 0.414, "bbr_move": [0.7, 0.12, 0.01, -0.3, -0.13, 0.4], "point_corr": 0.971, "max_step_mm": 0.27, "range_mm": 1.14}
160 bh2044 0.9975 {"t_all": 157.0, "fmap_corr": {"-1": 0.7783, "0": 0.7769, "1": 0.733}, "t1_mni_corr": 0.821, "bbr": [0.351, 0.335], "bbr_other_sign": 0.398, "bbr_move": [-0.54, 0.14, 0.21, -0.45, -0.8, 0.04], "point_corr": 0.974, "max_step_mm": 0.23, "range_mm": 1.22}
160 bd484 0.9982 {"t_all": 157.5, "fmap_corr": {"-1": 0.8318, "0": 0.8279, "1": 0.7867}, "t1_mni_corr": 0.834, "bbr": [0.444, 0.378], "bbr_other_sign": 0.426, "bbr_move": [1.91, -0.02, 0.91, -0.75, -0.77, 0.5], "point_corr": 0.974, "max_step_mm": 0.26, "range_mm": 1.58}
164 bi933 0.9984 {"t_all": 161.5, "fmap_corr": {"-1": 0.8167, "0": 0.8092, "1": 0.7676}, "t1_mni_corr": 0.784, "bbr": [0.381, 0.344], "bbr_other_sign": 0.372, "bbr_move": [-0.61, -0.89, 0.34, -0.82, -0.28, 0.45], "point_corr": 0.972, "max_step_mm": 0.41, "range_mm": 1.3}
312 cc528 0.9967 {"t_all": 148.6, "fmap_corr": {"-1": 0.8877, "0": 0.878, "1": 0.8307}, "t1_mni_corr": 0.82, "bbr": [0.436, 0.416], "bbr_other_sign": 0.446, "bbr_move": [0.19, -0.28, -0.97, 0.58, 0.06, -0.3], "point_corr": 0.973, "max_step_mm": 0.42, "range_mm": 1.93}
315 bn968 0.9979 {"t_all": 152.9, "fmap_corr": {"-1": 0.8462, "0": 0.8384, "1": 0.7877}, "t1_mni_corr": 0.824, "bbr": [0.408, 0.363], "bbr_other_sign": 0.414, "bbr_move": [0.87, -0.63, 0.4, -0.6, -0.86, 0.87], "point_corr": 0.976, "max_step_mm": 0.37, "range_mm": 1.38}
316 cs928 0.988 {"t_all": 151.3, "fmap_corr": {"-1": 0.8576, "0": 0.8466, "1": 0.7965}, "t1_mni_corr": 0.823, "bbr": [0.421, 0.313], "bbr_other_sign": 0.387, "bbr_move": [1.9, 0.66, -0.4, 0.35, -0.77, 0.82], "point_corr": 0.976, "max_step_mm": 1.75, "range_mm": 3.75}
322 dt1017 0.9959 {"t_all": 154.5, "fmap_corr": {"-1": 0.8019, "0": 0.8025, "1": 0.7627}, "t1_mni_corr": 0.807, "b
[... 11 more lines not kept]
```

```
(15358, 36) 86
beh 0.3749661445617676
{'intercept': 0.305, 'fixed': 0.393, 'cpp': 0.529, 'ru': 0.31, 'reward': 0.021, 'edge': 1.828, 'r2': 0.969}
first (36, 3, 67676) (144, 67676) 0.1773824691772461
[ 0.01944768  0.07160986 -0.02039467] [ 0.01944769  0.07160986 -0.02039467]
[-0.06739232] [-0.06739232]
compile+ 2.014688730239868
max mass diff 2.06300772731538e-06 [22.35562721 18.94656169 23.47084137 24.53748848 16.3797077 ]
5000 perms, 62208 voxels: 0.2 s
family-wise false positives 5 of 40
Shell cwd was reset to
```

```
147 ku966 0.9943 {"t_all": 144.4, "fmap_corr": {"-1": 0.7607, "0": 0.7645, "1": 0.7168}, "t1_mni_corr": 0.788, "bbr": [0.313, 0.297], "bbr_other_sign": 0.363, "bbr_move": [0.18, 0.43, 0.37, -0.33, -0.58, 0.58], "point_corr": 0.97, "max_step_mm": 0.12, "range_mm": 1.42}
153 kz838 0.9967 {"t_all": 149.8, "fmap_corr": {"-1": 0.8527, "0": 0.844, "1": 0.7948}, "t1_mni_corr": 0.806, "bbr": [0.286, 0.277], "bbr_other_sign": 0.336, "bbr_move": [0.47, 0.24, -0.75, 0.06, -0.14, 0.17], "point_corr": 0.972, "max_step_mm": 0.18, "range_mm": 1.86}
156 lh2143 0.998 {"t_all": 153.0, "fmap_corr": {"-1": 0.7794, "0": 0.7876, "1": 0.7534}, "t1_mni_corr": 0.827, "bbr": [0.369, 0.355], "bbr_other_sign": 0.404, "bbr_move": [-0.38, -0.48, 0.37, -0.31, -0.41, 0.42], "point_corr": 0.975, "max_step_mm": 1.17, "range_mm": 2.16}
164 lb2136 0.9965 {"t_all": 161.0, "fmap_corr": {"-1": 0.8621, "0": 0.8537, "1": 0.8178}, "t1_mni_corr": 0.793, "bbr": [0.34, 0.329], "bbr_other_sign": 0.373, "bbr_move": [-0.68, 0.07, 0.14, -0.22, -0.04, 0.66], "point_corr": 0.969, "max_step_mm": 0.55, "range_mm": 1.83}
302 ll2026 0.9974 {"t_all": 151.1, "fmap_corr": {"-1": 0.8662, "0": 0.8629, "1": 0.8252}, "t1_mni_corr": 0.829, "bbr": [0.376, 0.358], "bbr_other_sign": 0.396, "bbr_move": [-0.78, 0.8, -0.22, 0.26, -0.19, -0.11], "point_corr": 0.975, "max_step_mm": 0.17, "range_mm": 1.29}
306 nh935 0.9988 {"t_all": 146.6, "fmap_corr": {"-1": 0.8282, "0": 0.8243, "1": 0.7893}, "t1_mni_corr": 0.787, "bbr": [0.337, 0.329], "bbr_other_sign": 0.359, "bbr_move": [0.43, -0.08, 0.17, -0.21, -0.72, 0.07], "point_corr": 0.969, "max_step_mm": 0.19, "range_mm": 1.8}
306 nb2042 0.9971 {"t_all": 149.9, "fmap_corr": {"-1": 0.8207, "0": 0.8202, "1": 0.7781}, "t1_mni_corr": 0.825, "bbr": [0.449, 0.358], "bbr_other_sign": 0.414, "bbr_move": [1.29, -0.87, 0.84, -0.64, -1.24, 0.28], "point_corr": 0.974, "max_step_mm": 0.25, "range_mm": 1.09}
327 ns968 0.9949 {"t_all": 159.3, "fmap_corr": {"-1": 0.7387, "0": 0.7518, "1": 0.6802}, "t1_mni_c
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > g1.py <<'E'
import sys,time,pickle,numpy as np,glob; sys.path.insert(0,"entries/mcguire-2014")
import prep,model as M
from concurrent.futures import ThreadPoolExecutor
f=prep.snapshot_files(); d=M.add_model(M.load_events(f)); d.to_pickle("d.pkl")
t=prep.templates(f); mask=prep.on_grid(t["mask"],t["affine"])>0
R={o:M.fit_behaviour(d,o) for o in M.BEH_READINGS}; pickle.dump(R,open("R.pkl","wb"))
subs=sorted(d["sub"].unique()); t0=time.time()
good=np.ones(mask.sum(),bool)
mot={}
def one(s):
    r=pickle.load(open(f"cache/{s}.pkl","rb")); x=d[d["sub"]==s]
    res={(o[0],o[1],o[3]):R[o][1][x.index].to_numpy() for o in M.BEH_READINGS if o[2]=="a"}
    a,b=M.first_level(x,r["motion"],res,np.concatenate(r["Y"]).astype(np.float32)); return s,a,b,r["good"],r["motion"],r["mean"]
with ThreadPoolExecutor(3) as p: o=list(p.map(one,subs))
good=np.all([x[3] for x in o],0); gm=mask.copy(); gm[mask]=good
np.save("main.npy",np.array([x[1][:,:,good] for x in o])); np.save("res.npy",np.array([x[2][:,good] for x in o])); np.save("gm.npy",gm); np.save("good.npy",good)
pickle.dump({x[0]:x[4] for x in o},open("motion.pkl","wb")); np.save("meanimg.npy",np.array([x[5] for x in o]))
print(good.sum(),mask.sum(),time.time()-t0)
E
v/bin/python g1.py 2>&1 | grep -v Warn
cat > g2.py <<'E'
import sys,time,numpy as np,zlib; sys.path.insert(0,"entries/mcguire-2014")
import prep,model as M
main=np.load("main.npy",mmap_mode="r"); gm=np.load("gm.npy"); G=M.Group(gm); sd=lambda c: zlib.crc32(f"mcguire-2014/{c}".encode())
T1={"CPP+":dict(Lcalc=(-12,-81,6),Rcalc=(21,-60,6),PCC=(-6,-42,48),Locc=(-12,-96,24)),"CPP-":dict(L=(-27,-96,-6),R=(33,-93,-3)),
"RU+":dict(PPC=(6,-60,66),Lcb=(-27,-42,-42),Rcb=(30,-45,-48),RaPFC=(33,60,18),RlOcc=(33,-90,6),LlOcc=(-30,-93,12),LaPFC=(-36,57,18),RSFG=(30,3,66),ROT=(57,-60,-3),LOT=(-48,-63,-3),RIFJ=(54,12,39)),
"RU-":dict(vmPFC=(0,60,0),LMTL=(-21,-24,-12),RMTL=(24,-21,-15),PCC=(-3,-48,36)),"REW+":dict(R=(6,9,0),L=(-6,12,-3))}
T2=dict(ROP=(33,-69,30),LOP=(-30,-93,15),RAI=(33,21,6),DMFC=(3,18,51),LAI=(-30,18,6),RIFJ=(48,12,33),PCC=(3,-27,27)); T2n=dict(a=(48,-6,-6),b=(63,0,6))
t0=time.time()
def show(k,P,sg): return " ".join(f"{n}:{G.near(k,p,sg)[0]}/{G.near(k,p,sg)[1]:.0f}" for n,p in P.items())
for i,r in enumerate(M.MAP_READINGS):
    if r[2]!="a": continue
    c,u,w=[np.ascontiguousarray(main[:,i,j]) for j in range(3)]
    C={k:G.corrected(z,sd("fig3-cpp-bold")) for k,z in dict(c=c,u=u,w=w,cu=c-u,cw=c-w,uw=u-w).items()}
    k={a:b[1] for a,b in C.items()}
    print("".join(r),{a:(int((v>0).sum()),int((v<0).sum()),round(float(C[a][0].max()),1)) for a,v in k.items()})
    cj={("CPP+"):G.conjunction([k["c"],k["cu"],k["cw"]],1),"CPP-":G.conjunction([k["c"],k["cu"],k["cw"]],-1),"RU+":G.conjunction([k["u"],-k["cu"],k["uw"]],1),"RU-":G.conjunction([k["u"],-k["cu"],k["uw"]],-1),"REW+":G.conjunction([k["w"],-k["cw"],-k["uw"]],1)}
    for n,v in cj.items(): print("  ",n,int((v!=0).sum()),show(v,T1[n],1 if n[-1]=="+" else -1))
    print("   REW-",int((G.conjunction([k["w"],-k["cw"],-k["uw"]],-1)!=0).sum()))
    v=G.conjunction([k["c"],k["u"],k["w"]],1); print("   3way+",int((v!=0).sum()),show(v,T2,1)); 
    if r==("a","DG","a","a") or r==("a","GAM","a","a"): print(G.clusters(v)[0].to_string())
    v=G.conjunction([k["c"],k["u"],k["w"]],-1); print("   3way-",int((v!=0).sum()),show(v,T2n,-1))
print(time.time()-t0)
E
v/bin/python g2.py 2>&1 | grep -v Warn; date -u
```

```
65667 67676 12.474781274795532
aBLOCKaa {'c': (7500, 4291, 11.8), 'u': (7976, 7874, 10.3), 'w': (1435, 185, 8.9), 'cu': (4733, 5405, 10.2), 'cw': (5624, 1152, 10.1), 'uw': (4484, 3392, 9.4)}
   CPP+ 2600 Lcalc:390/0 Rcalc:301/0 PCC:88/0 Locc:89/3
   CPP- 200 L:66/0 R:74/0
   RU+ 2279 PPC:83/3 Lcb:216/0 Rcb:186/0 RaPFC:25/0 RlOcc:79/0 LlOcc:0/30 LaPFC:0/66 RSFG:0/45 ROT:0/29 LOT:0/25 RIFJ:0/49
   RU- 856 vmPFC:223/0 LMTL:57/0 RMTL:42/0 PCC:0/23
   REW+ 91 R:66/0 L:43/0
   REW- 0
   3way+ 260 ROP:65/0 LOP:57/3 RAI:0/89 DMFC:0/85 LAI:0/90 RIFJ:0/77 PCC:0/46
   3way- 67 a:25/0 b:19/0
aBLOCKab {'c': (7517, 4261, 11.8), 'u': (7994, 7881, 10.3), 'w': (1435, 185, 8.9), 'cu': (4940, 5567, 10.1), 'cw': (5472, 1059, 10.0), 'uw': (4449, 3256, 9.4)}
   CPP+ 2530 Lcalc:388/0 Rcalc:298/0 PCC:85/0 Locc:89/3
   CPP- 186 L:62/0 R:69/0
   RU+ 2410 PPC:91/3 Lcb:220/0 Rcb:191/0 RaPFC:24/0 RlOcc:82/0 LlOcc:0/30 LaPFC:0/66 RSFG:66/0 ROT:0/29 LOT:0/25 RIFJ:0/27
   RU- 933 vmPFC:233/0 LMTL:66/0 RMTL:45/0 PCC:0/23
   REW+ 95 R:68/0 L:44/0
   REW- 0
   3way+ 260 ROP:65/0 LOP:57/3 RAI:0/89 DMFC:0/85 LAI:0/90 RIFJ:0/77 PCC:0/46
   3way- 67 a:25/0 b:19/0
aGAMaa {'c': (8225, 6184, 12.6), 'u': (8376, 7144, 10.0), 'w': (2021, 261, 9.4), 'cu': (4794, 5630, 10.9), 'cw': (6137, 2316, 11.3), 'uw': (4867, 3021, 9.5)}
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > g3.py <<'E'
import sys,numpy as np,zlib; sys.path.insert(0,"entries/mcguire-2014")
import prep,model as M; from scipy import stats
main=np.load("main.npy",mmap_mode="r"); gm=np.load("gm.npy"); G=M.Group(gm)
T2=dict(ROP=(33,-69,30),LOP=(-30,-93,15),RAI=(33,21,6),DMFC=(3,18,51),LAI=(-30,18,6),RIFJ=(48,12,33),PCC=(3,-27,27))
for r in [("a","BLOCK","a","a"),("a","GAM","a","a"),("a","DG","a","a"),("a","DG","c","a"),("a","DG","b","a")]:
    i=M.MAP_READINGS.index(r); print(r)
    Z=[np.ascontiguousarray(main[:,i,j]) for j in range(3)]; T=[M.tmap(z) for z in Z]
    K=[G.corrected(z,1) for z in Z]
    for n,p in T2.items():
        q=np.linalg.norm(G.xyz-np.array(p),axis=1)<=15; m=np.min([t[q] for t in T],0); a=m.argmax()
        print("  ",n,"printed-peak t %s | max in 15 mm %s | best min-t %.2f at %s (%s)"%([round(float(t[(G.xyz==p).all(1)][0]),2) if (G.xyz==p).all(1).any() else None for t in T],[round(float(t[q].max()),2) for t in T],m[a],G.xyz[q][a].astype(int).tolist(),[round(float(t[q][a]),1) for t in T]), "kept",[int((k[1][q]>0).sum()) for k in K])
    print(G.clusters(K[2][1],5)[0].to_string()); print("reward cluster p",np.round(K[2][2],3)[:12])
    th=stats.t.isf(.001,31); lab,n=G.label(T[2]>th); ms=np.bincount(lab,T[2],n+1)[1:]; print("reward supra clusters mass",np.sort(ms)[::-1][:10].round(0),"null95",np.percentile(M._max_mass(G.signs(1),Z[2],(Z[2].astype(float)**2).sum(0),G.nbr,th),95).round(0))
E
v/bin/python g3.py
```

```
('a', 'BLOCK', 'a', 'a')
   ROP printed-peak t [4.07, 4.5, 4.01] | max in 15 mm [10.87, 7.32, 4.58] | best min-t 4.58 at [33, -72, 36] ([5.7, 5.7, 4.6]) kept [292, 309, 79]
   LOP printed-peak t [2.89, 4.94, 2.93] | max in 15 mm [8.13, 7.55, 4.68] | best min-t 4.68 at [-30, -81, 21] ([7.4, 6.3, 4.7]) kept [167, 198, 79]
   RAI printed-peak t [5.04, 5.47, 3.83] | max in 15 mm [5.62, 5.62, 4.45] | best min-t 4.44 at [33, 18, 9] ([4.9, 4.4, 4.5]) kept [92, 67, 0]
   DMFC printed-peak t [5.48, 3.88, 3.09] | max in 15 mm [6.04, 4.66, 4.26] | best min-t 3.76 at [3, 21, 48] ([4.0, 4.7, 3.8]) kept [197, 0, 0]
   LAI printed-peak t [4.12, 4.01, 3.91] | max in 15 mm [5.5, 4.32, 5.63] | best min-t 3.91 at [-30, 18, 6] ([4.1, 4.0, 3.9]) kept [0, 0, 0]
   RIFJ printed-peak t [3.46, 3.52, 2.73] | max in 15 mm [4.3, 4.49, 5.03] | best min-t 3.09 at [42, 6, 30] ([3.5, 3.1, 3.3]) kept [60, 55, 56]
   PCC printed-peak t [3.68, 2.91, 2.8] | max in 15 mm [6.05, 4.93, 3.81] | best min-t 3.13 at [3, -30, 30] ([3.8, 3.1, 3.1]) kept [110, 6, 0]
    label  voxels  peak_t   x   y   z
0       1     570    6.04  54 -39  51
1       2      72    5.03  51  12  24
2       3      82    5.10  42 -60  -3
3       4      64    6.38  42  39  18
4       5      73    8.91   9  12   0
5       6     130    6.22   6 -15 -15
6       7     150    5.59  -9  36  36
7       8      67    6.53  -6  12   0
8       9     140    4.70 -39 -81  21
9      10      87    5.03 -42 -69 -12
10     11     107   -5.70  51  -3   6
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > clk.py <<'E'
import sys,numpy as np,pandas as pd,pickle; sys.path.insert(0,"entries/mcguire-2014")
import prep,model as M; from concurrent.futures import ThreadPoolExecutor
d=pd.read_pickle("d.pkl"); gm=np.load("gm.npy"); G=M.Group(gm); good=np.load("good.npy"); main=np.load("main.npy",mmap_mode="r")
i=M.MAP_READINGS.index(("a","DG","a","a")); T=[M.tmap(np.asarray(main[:,i,j])) for j in range(3)]
# anatomical masks, not picked from these maps: calcarine and parietal spheres at printed peaks
S={"calc":[(-12,-81,6),(21,-60,6)],"par":[(33,-69,30),(6,-60,66)],"AI+DMFC":[(33,21,6),(-30,18,6),(3,18,51)],"VS":[(6,9,0),(-6,12,-3)]}
W={k:np.min([np.linalg.norm(G.xyz-np.array(p),axis=1) for p in v],0)<=9 for k,v in S.items()}
subs=sorted(d["sub"].unique()); sh=np.arange(-4,4.1,.5)
def one(s):
    r=pickle.load(open(f"cache/{s}.pkl","rb")); Y=np.concatenate(r["Y"])[:,good].astype(np.float32); y=np.column_stack([Y[:,w].mean(1) for w in W.values()]); x=d[d["sub"]==s]
    out=np.zeros((len(sh),4,len(W),4))   # per run sse reduction of main effect, and betas
    for k,o in enumerate(sh):
        F=M.First(x.assign(onset=x.onset+o),r["motion"])
        A=F.clean(np.column_stack([F.main("DG")]+[F.reg(v,"DG","a") for v in (x.X,x.cpp_a,x.ru_a,x.rew)]),"DG")
        yc=F.clean(y,"DG"); b=np.linalg.lstsq(A,yc,rcond=None)[0]; e=yc-A@b
        for run in range(4):
            sl=slice(run*226,(run+1)*226); 
            out[k,run,:,0]=1-(e[sl]**2).sum(0)/(yc[sl]**2).sum(0)
        out[k,0,:,1:]=b[2:5].T
    return out
with ThreadPoolExecutor(4) as p: O=np.array(list(p.map(one,subs)))
np.save("clk.npy",O)
print("shift",sh)
for j,k in enumerate(W):
    print(k,"R2",O[:,:,:,j,0].mean((0,2)).round(4)); 
    for q,n in enumerate(("cpp","ru","rew")): print("    t",n,M.tmap(O[:,:,0,j,1+q]).round(1))
b=O[:,:,:,0,0].mean(2); print("best shift per participant (calc)",dict(zip(subs,sh[b.argmax(1)])))
print("best per run",pd.Series(sh[O[:,:,:,0,0].argmax(1)].ravel()).value_counts().sort_index().to_dict())
E
v/bin/python clk.py; date -u
```

```
shift [-4.  -3.5 -3.  -2.5 -2.  -1.5 -1.  -0.5  0.   0.5  1.   1.5  2.   2.5
  3.   3.5  4. ]
calc R2 [0.0903 0.0954 0.1012 0.1068 0.1111 0.1133 0.1133 0.1109 0.1062 0.0996
 0.0919 0.0835 0.0746 0.0657 0.0574 0.0501 0.0441]
    t cpp [5.7 6.8 7.6 8.2 8.6 8.8 8.9 8.8 8.5 8.  7.4 6.6 5.7 4.8 3.8 2.9 2.1]
    t ru [ 4.6  3.9  3.2  2.4  1.6  0.8  0.1 -0.5 -0.9 -1.3 -1.7 -2.1 -2.4 -2.8
 -3.3 -3.7 -4.1]
    t rew [ 0.  -0.  -0.1 -0.2 -0.3 -0.4 -0.3 -0.3 -0.2 -0.2 -0.3 -0.3 -0.4 -0.5
 -0.7 -0.8 -0.9]
par R2 [0.0585 0.061  0.0625 0.0631 0.0627 0.062  0.0617 0.0618 0.0622 0.0626
 0.0627 0.0625 0.0615 0.0595 0.0566 0.0533 0.0499]
    t cpp [-1.   0.1  1.3  2.6  3.9  5.1  6.2  7.2  7.9  8.6  9.   9.4  9.8 10.
 10.1 10.1 10. ]
    t ru [9.2 9.5 9.6 9.6 9.5 9.3 9.  8.6 8.1 7.4 6.8 6.  5.2 4.4 3.6 2.8 2. ]
    t rew [0.2 0.6 1.  1.5 1.9 2.3 2.6 2.9 3.2 3.3 3.5 3.5 3.6 3.5 3.3 3.  2.7]
AI+DMFC R2 [0.0296 0.0288 0.0278 0.0268 0.0263 0.0261 0.0264 0.0271 0.028  0.0285
 0.0283 0.0276 0.0264 0.0248 0.0232 0.0217 0.0205]
    t cpp [0.8 1.5 2.2 2.9 3.6 4.1 4.6 5.  5.3 5.4 5.4 5.4 5.4 5.4 5.4 5.2 4.9]
    t ru [ 5.6  5.6  5.4  5.2  4.9  4.5  4.   3.4  2.8  2.1  1.5  0.9  0.3 -0.3
 -0.9 -1.5 -2. ]
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > g4.py <<'E'
import sys,numpy as np,zlib,time; sys.path.insert(0,"entries/mcguire-2014")
import prep,model as M; from scipy import stats, ndimage as ndi
main=np.load("main.npy",mmap_mode="r"); gm=np.load("gm.npy"); G=M.Group(gm)
T2=dict(ROP=(33,-69,30),LOP=(-30,-93,15),RAI=(33,21,6),DMFC=(3,18,51),LAI=(-30,18,6),RIFJ=(48,12,33),PCC=(3,-27,27))
T1=dict(PPC=(6,-60,66),Lcb=(-27,-42,-42),Rcb=(30,-45,-48),RaPFC=(33,60,18),RlOcc=(33,-90,6),LlOcc=(-30,-93,12),LaPFC=(-36,57,18))
w=np.zeros(gm.shape); w[gm]=1
def sm(Z,fw):
    s=fw/2.3548/3; o=np.empty_like(Z); ww=ndi.gaussian_filter(w,s)[gm]
    for i in range(len(Z)):
        v=np.zeros(gm.shape,np.float32); v[gm]=Z[i]; o[i]=ndi.gaussian_filter(v,s)[gm]/ww
    return o
mode=sys.argv[1]
for r in M.MAP_READINGS:
    i=M.MAP_READINGS.index(r); Z=[np.ascontiguousarray(main[:,i,j]) for j in range(3)]
    if mode=="smooth":
        if r[0]=="b" or r[3]=="b": continue
        Z=[sm(z,4.08) for z in Z]
    thr=None if mode!="two" else stats.t.isf(.0005,31)
    Z+= [Z[0]-Z[1],Z[1]-Z[2]]
    K=[G.corrected(z,1,thr)[1] for z in Z]
    v=G.conjunction(K[:3],1); u=G.conjunction([K[1],-K[3],K[4]],1)
    f={n:G.near(v,p,1)[0] for n,p in T2.items()}
    print(mode,"".join(r),"3way",sum(x>0 for x in f.values()),f,"| at each peak CPP/RU/rew ok:",{n:"".join("y" if G.near(k,p,1)[0] else "-" for k in K[:3]) for n,p in T2.items()},"| RUsel",[n for n,p in T1.items() if G.near(u,p,1)[0]])
E
for m in main smooth two; do v/bin/python g4.py $m > g4_$m.txt & done; wait; cat g4_smooth.txt; cut -c1-240 g4_main.txt; cut -c1-110 g4_two.txt | sort | uniq | head -40; date -u
```

```
smooth aBLOCKaa 3way 2 {'ROP': 74, 'LOP': 80, 'RAI': 0, 'DMFC': 0, 'LAI': 0, 'RIFJ': 0, 'PCC': 0} | at each peak CPP/RU/rew ok: {'ROP': 'yyy', 'LOP': 'yyy', 'RAI': 'y--', 'DMFC': 'yy-', 'LAI': '---', 'RIFJ': 'yy-', 'PCC': 'yy-'} | RUsel ['PPC', 'Lcb', 'Rcb', 'RaPFC', 'RlOcc']
smooth aBLOCKba 3way 2 {'ROP': 73, 'LOP': 75, 'RAI': 0, 'DMFC': 0, 'LAI': 0, 'RIFJ': 0, 'PCC': 0} | at each peak CPP/RU/rew ok: {'ROP': 'yyy', 'LOP': 'yyy', 'RAI': 'y--', 'DMFC': 'yy-', 'LAI': '---', 'RIFJ': 'yy-', 'PCC': 'yy-'} | RUsel ['PPC', 'Lcb', 'Rcb', 'RaPFC', 'RlOcc']
smooth aBLOCKca 3way 2 {'ROP': 81, 'LOP': 81, 'RAI': 0, 'DMFC': 0, 'LAI': 0, 'RIFJ': 0, 'PCC': 0} | at each peak CPP/RU/rew ok: {'ROP': 'yyy', 'LOP': 'yyy', 'RAI': 'y--', 'DMFC': 'yy-', 'LAI': '---', 'RIFJ': 'yyy', 'PCC': 'yy-'} | RUsel ['PPC', 'Lcb', 'Rcb', 'RaPFC', 'RlOcc']
smooth aGAMaa 3way 2 {'ROP': 117, 'LOP': 97, 'RAI': 0, 'DMFC': 0, 'LAI': 0, 'RIFJ': 0, 'PCC': 0} | at each peak CPP/RU/rew ok: {'ROP': 'yyy', 'LOP': 'yyy', 'RAI': 'yy-', 'DMFC': 'yy-', 'LAI': '---', 'RIFJ': 'yyy', 'PCC': 'yy-'} | RUsel ['PPC', 'Lcb', 'Rcb', 'RaPFC', 'RlOcc']
smooth aGAMba 3way 2 {'ROP': 114, 'LOP': 100, 'RAI': 0, 'DMFC': 0, 'LAI': 0, 'RIFJ': 0, 'PCC': 0} | at each peak CPP/RU/rew ok: {'ROP': 'yyy', 'LOP': 'yyy', 'RAI': 'y--', 'DMFC': 'yy-', 'LAI': 'y--', 'RIFJ': 'yyy', 'PCC': 'yy-'} | RUsel ['PPC', 'Lcb', 'Rcb', 'RaPFC', 'RlOcc']
smooth aGAMca 3way 2 {'ROP': 127, 'LOP': 102, 'RAI': 0, 'DMFC': 0, 'LAI': 0, 'RIFJ': 0, 'PCC': 0} | at each peak CPP/RU/rew ok: {'ROP': 'yyy', 'LOP': 'yyy', 'RAI': 'y--', 'DMFC': 'yy-', 'LAI': '---', 'RIFJ': 'yyy', 'PCC': 'yy-'} | RUsel ['PPC', 'Lcb', 'Rcb', 'RaPFC', 'RlOcc']
smooth aDGaa 3way 2 {'ROP': 114, 'LOP': 89, 'RAI': 0, 'DMFC': 0, 'LAI': 0, 'RIFJ': 0, 'PCC': 0} | at each peak CPP/RU/rew ok: {'ROP': 'yyy', 'LOP': 'yyy', 'RAI': 'y--', 'DMFC': 'yy-', 'LAI': '---', 'RIFJ': 'yy-', 'PCC': 'y--'} | RUsel ['Lcb', 'Rcb', 'RaPFC', 'RlOcc']
smooth aDGba 3way 2 {'ROP': 108, 'LOP': 91, 'RAI': 0, 'DMFC': 0, 'LAI':
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > g5.py <<'E'
import sys,numpy as np,zlib,pickle,time; sys.path.insert(0,"entries/mcguire-2014")
import prep,model as M
res=np.load("res.npy",mmap_mode="r"); gm=np.load("gm.npy"); G=M.Group(gm)
files={}
H,a=prep.template_file("atlas-HOCPAL_desc-th25_dseg.nii.gz"); import io,json,pandas as pd
lab=pd.read_csv(io.BytesIO(prep.fetch("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOCPAL_dseg.tsv")),sep="\t"); print(lab.to_string()[:5200])
S,a2=prep.template_file("atlas-HOSPA_desc-th25_dseg.nii.gz"); ls=pd.read_csv(io.BytesIO(prep.fetch("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOSPA_dseg.tsv")),sep="\t"); print(ls.to_string())
h=prep.on_grid(H,a)[gm]; nm=dict(zip(lab.iloc[:,0],lab.iloc[:,1]))
t0=time.time()
for i,r in enumerate(M.RES_READINGS):
    if r[0]=="b" or r[3]=="b": continue
    t,k,p=G.corrected(res[:,i],zlib.crc32(b"mcguire-2014/fig6a-residual-update-dmfc"))
    c,full=G.clusters(k)
    print("".join(r),"n",int((k>0).sum()),int((k<0).sum()),"p",np.round(p[:4],3),[(int(x.voxels),x.peak_t,int(x.x),int(x.y),int(x.z),nm.get(h[(G.xyz==(x.x,x.y,x.z)).all(1)][0],"-")[:28]) for x in c.head(7).itertuples()])
print(time.time()-t0)
E
v/bin/python g5.py; date -u
```

```
index                                                                       name         xyz
0       1                                                          Left Frontal Pole  27, 86, 49
1       2                                                         Right Frontal Pole  69, 86, 33
2       3                                                        Left Insular Cortex  26, 69, 32
3       4                                                       Right Insular Cortex  64, 70, 32
4       5                                                Left Superior Frontal Gyrus  43, 75, 66
5       6                                               Right Superior Frontal Gyrus  47, 80, 61
6       7                                                  Left Middle Frontal Gyrus  25, 78, 55
7       8                                                 Right Middle Frontal Gyrus  64, 77, 59
8       9                             Left Inferior Frontal Gyrus, pars triangularis  18, 77, 41
9      10                            Right Inferior Frontal Gyrus, pars triangularis  73, 77, 38
10     11                              Left Inferior Frontal Gyrus, pars opercularis  17, 70, 42
11     12                             Right Inferior Frontal Gyrus, pars opercularis  74, 71, 43
12     13                                                      Left Precentral Gyrus  17, 62, 56
13     14                                                     Right Precentral Gyrus  76, 65, 50
14     15                                                         Left Temporal Pole  33, 67, 19
15     16                                                        Right Temporal Pole  57, 68, 19
16     17                            Left Superior Temporal Gyrus, anterior division  16, 63, 32
17     18                           Right Superior Temporal Gyrus, anterior division  75, 64, 32
18     19                           Left Superior Temporal Gyrus, posterior division  12, 51, 37
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/mcguire-2014/regions.py <<'E'
"""Regions, map claims and region-level analyses for McGuire et al. (2014), ds003772. Peaks are those printed in Tables 1
and 2 (MNI, mm); the 15 mm matching distance is that of the header of claims/mcguire-2014.yaml."""
import io, zlib
import numpy as np
import pandas as pd
from concurrent.futures import ThreadPoolExecutor
from scipy import ndimage as ndi, stats

import model as M
import prep

KEY = "mcguire-2014"
def seed(claim, k=0):
    return zlib.crc32(f"{KEY}/{claim}".encode()) + k

CPP_POS = {"L calcarine": (-12, -81, 6), "R calcarine": (21, -60, 6), "PCC": (-6, -42, 48), "L occipital": (-12, -96, 24)}
CPP_NEG = {"L lat. occipital": (-27, -96, -6), "R lat. occipital": (33, -93, -3)}
RU_POS = {"posterior parietal": (6, -60, 66), "L cerebellum": (-27, -42, -42), "R cerebellum": (30, -45, -48),
          "R aPFC": (33, 60, 18), "R SFG": (30, 3, 66), "R lat. occipital": (33, -90, 6), "R occipitotemporal": (57, -60, -3),
          "L lat. occipital": (-30, -93, 12), "L occipitotemporal": (-48, -63, -3), "R IFJ": (54, 12, 39), "L aPFC": (-36, 57, 18)}
RU_NEG = {"vmPFC": (0, 60, 0), "L MTL": (-21, -24, -12), "R MTL": (24, -21, -15), "PCC": (-3, -48, 36)}
REW_POS = {"R ventral striatum": (6, 9, 0), "L ventral striatum": (-6, 12, -3)}
COMMON = {"R parietal": (33, -69, 30), "L parietal": (-30, -93, 15), "R insula": (33, 21, 6), "DMFC": (3, 18, 51),
          "L insula": (-30, 18, 6), "R lat. PFC": (48, 12, 33), "PCC": (3, -27, 27)}
COMMON_NEG = {"R post. insula 1": (48, -6, -6), "R post. insula 2": (63, 0, 6)}
NAMES = list(COMMON)
RANK = {"reproduced": 2, "partially_reproduced": 1, "not_reproduced": 0}


def atlases(G):
    """Harvard-Oxford labels (25% threshold, left and right apart) on the group mask, as named boolean masks."""
    tsv = lambda n: pd.read_csv(io.BytesIO(prep.fetch(prep.TF.replace("_res-02_", "_") + n)), sep="\t").set_index("index")["name"]
    out = {}
    for a in ("HOCPAL", "HOSPA"):
        v, aff = prep.template_file(f"atlas-{a}_desc-th25_dseg.nii.gz"); g = prep.on_grid(v, aff)[G.mask]
        for i, n in tsv(f"atlas-{a}_dseg.tsv").items():
            out[n] = g == i
    def pick(*keys, side=""):
        return np.any([m for n, m in out.items() if n.startswith(side) and any(k in n for k in keys)], 0)
    near = lambda a, mm=6: _dilate(G, a, mm)
    sfg = {s: pick("Superior Frontal Gyrus", side=s) for s in ("Left", "Right")}
    mfg = {s: pick("Middle Frontal Gyrus", side=s) for s in ("Left", "Right")}
    return {"visual": pick("Intracalcarine", "Occipital Pole", "Lateral Occipital", "Occipital Fusiform", "Lingual", "Cuneal"),
            # the atlas has no sulci; the superior frontal sulcus is where its two gyri come within 6 mm of each other
            "SFS L": (sfg["Left"] & near(mfg["Left"])) | (mfg["Left"] & near(sfg["Left"])),
            "SFS R": (sfg["Right"] & near(mfg["Right"])) | (mfg["Right"] & near(sfg["Right"])),
            "ventral striatum": pick("Accumbens"), "MTL": pick("Hippocampus", "Amygdala", "Parahippocampal"),
            "STG": pick("Superior Temporal Gyrus"), "L lat. PFC": pick("Middle Frontal Gyrus", "Inferior Frontal Gyrus", side="Left"),
            "DMFC": pick("Juxtapositional", "Paracingulate", "Cingulate Gyrus, anterior") |
                    (pick("Superior Frontal Gyrus") & (np.abs(G.xyz[:, 0]) <= 15)),
            "cingulate": pick("Paracingulate", "Cingulate Gyrus, anterior"), "all": out}


def _dilate(G, a, mm):
    v = np.zeros(G.mask.shape, bool); v[G.mask] = a
    return (ndi.distance_transform_edt(~v) * 3 <= mm)[G.mask]


def sphere(G, peak, mm):
    return np.linalg.norm(G.xyz - np.array(peak, float), axis=1) <= mm + 1e-6


# --- map claims ----------------------------------------------------------------
def found(G, k, peaks, sign, names=None):
    return {n: G.near(k, p, sign)[0] > 0 for n, p in peaks.items() if names is None or n in names}


def _inside(k, mask, sign):
    return bool((sign * k[mask] > 0).any())


def judge_fig3_cpp(G, A, K):
    k = K["cpp"]; f = found(G, k, COMMON, 1)
    r = {"visual": _inside(k, A["visual"], 1), "DMFC": f["DMFC"], "PCC": f["PCC"],
         "SFS": _inside(k, A["SFS L"], 1) and _inside(k, A["SFS R"], 1), "insulae": f["R insula"] and f["L insula"],
         "-VS": _inside(k, A["ventral striatum"], -1), "-MTL": _inside(k, A["MTL"], -1), "-STG": _inside(k, A["STG"], -1),
         "-L PFC": _inside(k, A["L lat. PFC"], -1)}
    n = sum(r.values()); return ("reproduced" if n == 9 else "partially_reproduced" if r["visual"] and n > 4.5 else "not_reproduced"), r


def judge_fig3_ru(G, A, K):
    k = K["ru"]; f = found(G, k, COMMON, 1); p = found(G, k, RU_POS, 1); m = found(G, k, RU_NEG, -1)
    r = {"parietal": p["posterior parietal"], "cerebellum": p["L cerebellum"] and p["R cerebellum"], "DMFC": f["DMFC"],
         "ant.+lat. PFC": (p["R aPFC"] or p["L aPFC"]) and (p["R IFJ"] or f["R lat. PFC"]),
         "SFS": p["R SFG"] and _inside(k, A["SFS L"], 1), "insulae": f["R insula"] and f["L insula"],
         "-vmPFC": m["vmPFC"], "-MTL": m["L MTL"] and m["R MTL"]}
    n = sum(r.values()); return ("reproduced" if n == 8 else "partially_reproduced" if r["parietal"] and n > 4 else "not_reproduced"), r


def judge_fig3_rew(G, A, K):
    k = K["rew"]; f = found(G, k, COMMON, 1); v = {s: G.near(k, REW_POS[s + " ventral striatum"], 1, side=s)[0] > 0 for s in "LR"}
    r = {"VS": v["L"] and v["R"], "DMFC": f["DMFC"], "insulae": f["R insula"] and f["L insula"], "parietal": f["R parietal"] and f["L parietal"]}
    n = sum(r.values()); return ("reproduced" if n == 4 else "partially_reproduced" if r["VS"] and n > 1 else "not_reproduced"), r


def conj(G, K, name):
    s = {"cpp": [(1, "cpp"), (1, "cpp-ru"), (1, "cpp-rew")], "ru": [(1, "ru"), (-1, "cpp-ru"), (1, "ru-rew")],
         "rew": [(1, "rew"), (-1, "cpp-rew"), (-1, "ru-rew")], "all": [(1, "cpp"), (1, "ru"), (1, "rew")]}[name[:-1]]
    return G.conjunction([g * K[m] for g, m in s], 1 if name[-1] == "+" else -1)


def judge_cpp_pos(G, A, K):
    r = found(G, conj(G, K, "cpp+"), CPP_POS, 1); c = r["L calcarine"] or r["R calcarine"]
    return ("reproduced" if c and r["PCC"] else "partially_reproduced" if c else "not_reproduced"), r


def judge_cpp_neg(G, A, K):
    r = found(G, conj(G, K, "cpp-"), CPP_NEG, -1); n = sum(r.values())
    return ["not_reproduced", "partially_reproduced", "reproduced"][n], r


def judge_ru_pos(G, A, K):
    r = found(G, conj(G, K, "ru+"), RU_POS, 1)
    cb = r["L cerebellum"] and r["R cerebellum"]; lo = r["R lat. occipital"] or r["L lat. occipital"]; ap = r["R aPFC"] or r["L aPFC"]
    o = "reproduced" if r["posterior parietal"] and cb and lo and ap else \
        "partially_reproduced" if r["posterior parietal"] and (r["L cerebellum"] or r["R cerebellum"] or lo or ap) else "not_reproduced"
    return o, r


def judge_ru_neg(G, A, K):
    r = found(G, conj(G, K, "ru-"), RU_NEG, -1)
    return ("reproduced" if all(r.values()) else "partially_reproduced" if r["vmPFC"] or (r["L MTL"] and r["R MTL"]) else "not_reproduced"), r


def judge_rew(G, A, K):
    k = conj(G, K, "rew+"); r = {n: G.near(k, p, 1, side=n[0])[0] > 0 for n, p in REW_POS.items()}
    r["negative cluster"] = bool((conj(G, K, "rew-") != 0).any()); n = r["R ventral striatum"] + r["L ventral striatum"]
    return ("reproduced" if n == 2 and not r["negative cluster"] else "partially_reproduced" if n else "not_reproduced"), r


def judge_three(G, A, K):
    r = found(G, conj(G, K, "all+"), COMMON, 1); n = sum(r.values())
    return ("reproduced" if n == 7 else "partially_reproduced" if n >= 4 and r["DMFC"] else "not_reproduced"), r


def judge_three_neg(G, A, K):
    r = found(G, conj(G, K, "all-"), COMMON_NEG, -1)
    return ("reproduced" if any(r.values()) else "not_reproduced"), r


def judge_residual(G, A, k):
    """fig6a: positive clusters in DMFC; two separate ones, one superior and one rostral, inferior and cingulate."""
    t, full = G.clusters(np.where(k > 0, k, 0)); cl = []
    for c in t.itertuples():
        w = (full == c.label) & A["DMFC"]
        if w.any():
            q = w & (k == k[w].max())
            cl.append(dict(voxels=int(c.voxels), in_dmfc=int(w.sum()), peak_t=round(float(k[w].max()), 2), xyz=G.xyz[q][0].astype(int).tolist(),
                           com=G.xyz[w].mean(0), cing=bool((w & A["cingulate"]).any())))
    two = any(a["com"][2] > b["com"][2] and b["com"][1] > a["com"][1] and b["cing"] for a in cl for b in cl if a is not b)
    for c in cl: c["com"] = c["com"].round().astype(int).tolist()
    return ("reproduced" if two else "partially_reproduced" if cl else "not_reproduced"), cl


CONTRASTS = {"cpp": (1, 0, 0), "ru": (0, 1, 0), "rew": (0, 0, 1), "cpp-ru": (1, -1, 0), "cpp-rew": (1, 0, -1), "ru-rew": (0, 1, -1)}


def corrected_maps(G, main, reading, need, sd, thr=None):
    i = M.MAP_READINGS.index(reading)
    return {n: G.corrected(np.tensordot(np.array(CONTRASTS[n], np.float32), main[:, i], (0, 1)), sd, thr)[1] for n in need}


def run_maps(G, A, main, claim, need, judge, base, show=True):
    """One map claim: every reading under the claim's seed, four more seeds for the readings with O1a and O9a, and the
    two-sided cluster-defining threshold as a variant for the same readings."""
    res = {}
    for r in M.MAP_READINGS:
        res[r] = judge(G, A, corrected_maps(G, main, r, need, seed(claim)))
    t = pd.DataFrame([dict(reading=" ".join(r), outcome=o, **{k: ("yes" if v else "-") for k, v in f.items()}) for r, (o, f) in res.items()])
    sub = [r for r in M.MAP_READINGS if r[0] == "a" and r[3] == "a"]
    best = lambda rs, sd, thr=None: {r: judge(G, A, corrected_maps(G, main, r, need, sd, thr))[0] for r in rs}
    top = max((o for o, _ in res.values()), key=RANK.get)
    seeds = [max((res[r][0] for r in sub), key=RANK.get)] + [max(best(sub, seed(claim, k)).values(), key=RANK.get) for k in (1000, 2000, 3000, 4000)]
    strict = best(sub, seed(claim), stats.t.isf(.0005, G.n - 1))
    adopted = base if res[base][0] == top else next(r for r in M.MAP_READINGS if res[r][0] == top)
    if show:
        # readings that give the same row are printed once
        g = t.drop(columns="reading").assign(n=1).groupby(list(t.columns[1:]), sort=False).n.sum().reset_index()
        print("readings (O1 HRF O6 O9) by what they find, n = number of the", len(t), "readings\n" + g.to_string(index=False))
        print("outcome counts:", t.outcome.value_counts().to_dict()); print("base reading", " ".join(base), "->", res[base][0])
        print("best outcome:", top, "| adopted reading:", " ".join(adopted))
        print("best outcome over the", len(sub), "readings with O1a and O9a, five seeds:", seeds)
        print("the same readings with a two-sided cluster-defining p < 0.001:", pd.Series(strict).value_counts().to_dict())
    return dict(outcome=top, adopted=adopted, table=t, seeds=seeds)


def peak_table(G, main, reading, k, peaks, sign, columns=("cpp", "ru", "rew")):
    """For printed peaks: t of each effect at the peak itself, and the surviving voxels of map k within 15 mm."""
    i = M.MAP_READINGS.index(reading); T = [M.tmap(main[:, i, j]) for j in range(3)]; out = []
    for n, p in peaks.items():
        at = np.flatnonzero((G.xyz == np.array(p)).all(1)); v, d, t = G.near(k, p, sign)
        out.append(dict(region=n, peak=p, **{"t_" + c: (round(float(T[j][at[0]]), 2) if len(at) else None) for j, c in enumerate(columns)},
                        surviving_within_15mm=v, nearest_mm=round(d, 1), top_t=t))
    return pd.DataFrame(out).round(2)


# --- region-level --------------------------------------------------------------
class Regions:
    """Mean time courses of regions, and first-level pieces kept per participant."""
    def __init__(self, d, Y, motion, G):
        self.G, self.Y, self.subs = G, Y, sorted(Y)
        self.F = {s: M.First(d[d["sub"] == s], motion[s]) for s in self.subs}
        self.index = {s: d.index[d["sub"] == s] for s in self.subs}

    def each(self, fn):
        with ThreadPoolExecutor(4) as p:
            return list(p.map(fn, self.subs))

    def series(self, masks):
        """{participant: (904, regions)}; masks is a list, or a function of the participant that gives one."""
        def one(s):
            m = masks(s) if callable(masks) else masks
            return np.column_stack([self.Y[s][:, w].astype(np.float32).mean(1) for w in m]).astype(float)
        return dict(zip(self.subs, self.each(one)))


def best_reading(table, base):
    """Outcome of a claim judged 'under one reading': the best over the rows; adopted is the base row when it attains it."""
    top = max(table.outcome, key=RANK.get)
    ok = table[table.outcome == top]
    return top, (base if (ok.reading == base).any() else ok.reading.iloc[0])


def ppi(f, target, physio, o1="a", standard=True):
    """Figure S5 regression for one participant. target (trials, regions); physio (trials, 2): CPP region, RU region.
    Returns coefficients of CPPxCPPregion, CPPxRUregion, RUxCPPregion, RUxRUregion per target region."""
    k = ~f.nuis; x = f.x[k]; z = lambda v: (v - v.mean(0)) / v.std(0, ddof=1)
    c, u = z(x["cpp_" + o1].to_numpy()), z(x["ru_" + o1].to_numpy()); P = z(physio[k]); T = target[k]
    T = z(T) if standard else T
    A = np.column_stack([c * P[:, 0], c * P[:, 1], u * P[:, 0], u * P[:, 1], c, u, P, np.ones(len(x)), x.rew, x.X, np.abs(x.X - 150), x.delta])
    return np.linalg.lstsq(A, T, rcond=None)[0][:4]


def tents(f, large):
    """Movie S1: 13 tent functions every 2.5 s from 0 to 30 s for the trials in `large`, 13 for the other valid trials."""
    lag = np.concatenate([(np.arange(prep.NVOL) * prep.TR + prep.TR / 2)[:, None] - np.where(f.x.run == r + 1, f.x.onset, np.inf)[None] for r in range(4)])
    use = [large & ~f.nuis, ~large & ~f.nuis]
    return np.column_stack([np.clip(1 - np.abs(lag[:, w] - 2.5 * j) / 2.5, 0, None).sum(1) for w in use for j in range(13)])
E
cd $TMPDIR/w; cat > r1.py <<'E'
import sys,time,pickle,numpy as np,pandas as pd; sys.path.insert(0,"entries/mcguire-2014")
import prep,model as M,regions as R
d=pd.read_pickle("d.pkl"); gm=np.load("gm.npy"); G=M.Group(gm); main=np.load("main.npy"); A=R.atlases(G)
base=("a","DG","a","a"); allc=list(R.CONTRASTS)
for c,need,j in [("fig3-cpp-bold",["cpp"],R.judge_fig3_cpp),("fig3-ru-bold",["ru"],R.judge_fig3_ru),("fig3-reward-bold",["rew"],R.judge_fig3_rew),("fig4a-cpp-selective-positive",["cpp","cpp-ru","cpp-rew"],R.judge_cpp_pos),("fig4a-cpp-selective-negative",["cpp","cpp-ru","cpp-rew"],R.judge_cpp_neg),("fig4b-ru-selective-positive",["ru","cpp-ru","ru-rew"],R.judge_ru_pos),("fig4b-ru-selective-negative",["ru","cpp-ru","ru-rew"],R.judge_ru_neg),("fig4e-reward-selective",["rew","cpp-rew","ru-rew"],R.judge_rew),("fig5a-three-way-conjunction",["cpp","ru","rew"],R.judge_three),("fig5a-negative-conjunction",["cpp","ru","rew"],R.judge_three_neg)]:
    t=time.time(); print("=====",c); R.run_maps(G,A,main,c,need,j,base); print(round(time.time()-t,1),"s")
E
v/bin/python r1.py; date -u
```

```
===== fig3-cpp-bold
readings (O1 HRF O6 O9) by what they find, n = number of the 36 readings
             outcome visual DMFC PCC SFS insulae -VS -MTL -STG -L PFC  n
partially_reproduced    yes  yes yes yes       - yes  yes  yes    yes 12
          reproduced    yes  yes yes yes     yes yes  yes  yes    yes 24
outcome counts: {'reproduced': 24, 'partially_reproduced': 12}
base reading a DG a a -> reproduced
best outcome: reproduced | adopted reading: a DG a a
best outcome over the 9 readings with O1a and O9a, five seeds: ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
the same readings with a two-sided cluster-defining p < 0.001: {'reproduced': 9}
24.3 s
===== fig3-ru-bold
readings (O1 HRF O6 O9) by what they find, n = number of the 36 readings
             outcome parietal cerebellum DMFC ant.+lat. PFC SFS insulae -vmPFC -MTL  n
partially_reproduced      yes        yes    -           yes yes       -    yes  yes 34
partially_reproduced      yes        yes  yes           yes yes       -    yes  yes  2
outcome counts: {'partially_reproduced': 36}
base reading a DG a a -> partially_reproduced
best outcome: partially_reproduced | adopted reading: a DG a a
best outcome over the 9 readings with O1a and O9a, five seeds: ['partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced']
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/for the readings with O1a and O9a, and the/for the three HRFs with O1a, O6a and O9a, and the/; s/if r\[0\] == "a" and r\[3\] == "a"\]/if r[0] + r[2] + r[3] == "aaa"]/; s/readings with O1a and O9a, five seeds/readings with O1a, O6a and O9a, five seeds/' entries/mcguire-2014/regions.py
cat > r2.py <<'E'
import sys,time,pickle,itertools,numpy as np,pandas as pd; sys.path.insert(0,"entries/mcguire-2014")
import prep,model as M,regions as R; from scipy import stats
d=pd.read_pickle("d.pkl"); gm=np.load("gm.npy"); good=np.load("good.npy"); G=M.Group(gm); main=np.load("main.npy",mmap_mode="r"); res=np.load("res.npy",mmap_mode="r"); A=R.atlases(G)
mot=pickle.load(open("motion.pkl","rb")); B=pickle.load(open("R.pkl","rb")); subs=sorted(mot)
t0=time.time()
Y={s:np.concatenate(pickle.load(open(f"cache/{s}.pkl","rb"))["Y"])[:,good] for s in subs}
RG=R.Regions(d,Y,mot,G); print("load",time.time()-t0)
sph=[R.sphere(G,p,6) for p in R.COMMON.values()]; print("sphere sizes",[int(w.sum()) for w in sph])
def conjrois(h,p=.01):
    i=M.MAP_READINGS.index(("a",h,"a","a")); t=np.min([M.tmap(main[:,i,j]) for j in range(3)],0); return [R.sphere(G,q,15)&(t>stats.t.isf(p,31)) for q in R.COMMON.values()]
sets={"S":sph,**{"C-"+h:conjrois(h) for h in M.HRF}}
for k,v in sets.items(): print(k,[int(w.sum()) for w in v])
TS={k:RG.series(v) for k,v in sets.items()}; print("series",time.time()-t0)
# ROI betas per reading
def betas(ts,r):
    o1,h,o6,o9,o2,o4=r; key=o1+o2+"a"+o4
    def one(s):
        f=RG.F[s]; x=f.x; e=M.residual_reading(B[key][1][RG.index[s]].to_numpy(),x.delta,o6)
        return M.roi_glm(f,ts[s],[x.X,x["cpp_"+o1],x["ru_"+o1],x.rew,e],h,o9)[1:]
    return np.array(RG.each(one))   # sub, 4, roi
rows=[]; rew=[]
for st in ("S","C"):
    for r in M.RES_READINGS:
        ts=TS["S"] if st=="S" else TS["C-"+r[1]]; b=betas(ts,r); beh=B[r[0]+r[4]+"a"+r[5]][0]
        X=b[:,0]+b[:,1]; y=(beh.cpp+beh.ru).to_numpy(); 
        def mreg(X,y):
            Z=np.column_stack([np.ones(32),X]); _,e=M.ols(Z,y); r2=1-e@e/((y-y.mean())@(y-y.mean())); F=r2/7/((1-r2)/24); return r2,F,stats.f.sf(F,7,24)
        r2,F,p=mreg(X,y); c=[stats.pearsonr(X[:,j],y) for j in range(7)]
        r2w,Fw,pw=mreg(b[:,2],beh.reward.to_numpy()); cw=[stats.pearsonr(b[:,2,j],beh.reward) for j in range(7)]
        rows.append((st," ".join(r),r2,F,p,*[q[0] for q in c],c[3][1],sum(q[1]<.05/7 for q in c),r2w,pw,min(q[1] for q in cw),sum(q[0]>0 for q in cw),*[M.signed_rank(b[:,3,j]) for j in range(7)],*np.median(b[:,3],0)))
T=pd.DataFrame(rows,columns=["set","reading","r2","F","p",*["r_"+n for n in R.NAMES],"pDMFC","nsig","r2rew","prew","minprew","nposrew",*["pres_"+n for n in R.NAMES],*["mres_"+n for n in R.NAMES]])
pd.set_option("display.width",250); pd.set_option("display.max_columns",40)
for st in "SC":
    q=T[T.set==st]; print(st,"r2 range",q.r2.min().round(3),q.r2.max().round(3),"p",q.p.min().round(4),q.p.max().round(3),"DMFC r",q.r_DMFC.min().round(3),q.r_DMFC.max().round(3)); print(q[q.reading.isin(["a DG a a a a","a BLOCK a a a a","a GAM a a a a","a DG c a a a"])].round(3).T.to_string())
print("time",time.time()-t0); T.to_pickle("T.pkl")
# predicted bold correlation
for o1,h,o9 in itertools.product("ab",M.HRF,"ab"):
    c=[np.corrcoef(RG.F[s].reg(RG.F[s].x["cpp_"+o1],h,o9),RG.F[s].reg(RG.F[s].x["ru_"+o1],h,o9))[0,1] for s in subs]
    z=lambda v:(v-v.mean())/v.std(); c2=[np.corrcoef(RG.F[s].K[h]@z(RG.F[s].x["cpp_"+o1]),RG.F[s].K[h]@z(RG.F[s].x["ru_"+o1]))[0,1] for s in subs]
    print("pred corr",o1,h,o9,M.iqr(c),"all trials",M.iqr(c2))
E
v/bin/python r2.py; date -u
```

```
load 4.539875507354736
sphere sizes [33, 30, 33, 33, 33, 33, 33]
S [33, 30, 33, 33, 33, 33, 33]
C-BLOCK [163, 123, 53, 33, 27, 50, 15]
C-GAM [198, 142, 76, 36, 29, 65, 29]
C-DG [194, 144, 61, 40, 16, 60, 25]
series 4.673192977905273
S r2 range 0.207 0.351 p 0.1226 0.526 DMFC r 0.213 0.284
                              0              24            48            64
set                            S              S             S             S
reading          a BLOCK a a a a  a GAM a a a a  a DG a a a a  a DG c a a a
r2                         0.265          0.237         0.218         0.217
F                          1.238          1.068         0.958         0.948
p                          0.321          0.413         0.483          0.49
r_R parietal               0.057          0.046         0.052         0.051
r_L parietal               0.207          0.194         0.204         0.205
r_R insula                 0.344          0.335         0.317         0.329
r_DMFC                      0.22           0.24          0.22         0.223
r_L insula                 0.195          0.166         0.155         0.167
r_R lat. PFC               0.017           0.01         0.019         0.017
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > r3.py <<'E'
import sys,time,pickle,itertools,numpy as np,pandas as pd; sys.path.insert(0,"entries/mcguire-2014")
import prep,model as M,regions as R; from scipy import stats
d=pd.read_pickle("d.pkl"); gm=np.load("gm.npy"); good=np.load("good.npy"); G=M.Group(gm); main=np.load("main.npy",mmap_mode="r"); res=np.load("res.npy",mmap_mode="r"); A=R.atlases(G)
mot=pickle.load(open("motion.pkl","rb")); B=pickle.load(open("R.pkl","rb")); subs=sorted(mot); t0=time.time()
Y={s:np.concatenate(pickle.load(open(f"cache/{s}.pkl","rb"))["Y"])[:,good] for s in subs}
RG=R.Regions(d,Y,mot,G); sph=[R.sphere(G,p,6) for p in R.COMMON.values()]; TS=RG.series(sph); tt=lambda x: stats.ttest_1samp(x,0).pvalue; np.set_printoptions(linewidth=200,precision=4,suppress=True)
# S4
for h in M.HRF:
  for pe,nu in itertools.product("ab",("i","ii")):
    def one(s):
        f=RG.F[s]; x=f.x; a=np.abs(x.delta if pe=="a" else x.X-x.belief_a).to_numpy(); lr=(x.cpp_a+x.ru_a*(1-x.cpp_a)).to_numpy(); Z=np.column_stack([np.ones(len(a)),a]); lo=M.ols(Z,lr)[1]
        m=[a,lo]+([x.X,M.residual_reading(B["aaaa"][1][RG.index[s]].to_numpy(),x.delta,"a")] if nu=="ii" else []); return M.roi_glm(f,TS[s],m,h,"a")[:2]
    b=np.array(RG.each(one)); print("S4",h,pe,nu,"t",M.tmap(b[:,0]).round(1),M.tmap(b[:,1]).round(1),"sr p*7",np.array([[M.signed_rank(b[:,k,j])*7 for j in range(7)] for k in(0,1)]).round(4).tolist())
# FIR
def maps(h): 
    return R.corrected_maps(G,main,("a",h,"a","a"),list(R.CONTRASTS),R.seed("fig4cd-timecourses"))
K=maps("BLOCK"); cp,ru=R.conj(G,K,"cpp+"),R.conj(G,K,"ru+"); print(G.clusters(cp)[0]); print(G.clusters(ru)[0])
pk={"printed":(list(R.CPP_POS.values()),list(R.RU_POS.values())),"computed":tuple([tuple(x) for x in G.clusters(k)[0][["x","y","z"]].to_numpy()] for k in(cp,ru))}
for n,(a,b) in pk.items():
    ts=RG.series([R.sphere(G,p,6) for p in [*a,*b]])
    def one(s):
        f=RG.F[s]; X=f.clean(R.tents(f,(f.x.cpp_a>.5).to_numpy()),"BLOCK"); q=np.linalg.lstsq(X,ts[s],rcond=None)[0]; return q[:13]-q[13:]
    o=np.array(RG.each(one)).mean(0); print(n,"CPP",o[:,:len(a)].mean(1),"peak",2.5*o[:,:len(a)].mean(1).argmax()); print(n,"RU",o[:,len(a):].mean(1),"peak",2.5*o[:,len(a):].mean(1).argmax()); print("each",2.5*o.argmax(0))
# PPI
def clus(k,peak):
    t,full=G.clusters(k); dd=np.linalg.norm(G.xyz-np.array(peak),axis=1); w=(k>0)&(dd<=15); return (full==np.bincount(full[w]).argmax()) if w.any() else None
occ=clus(cp,(-12,-81,6)); ap=clus(ru,(33,60,18)); par=clus(ru,(6,-60,66)); lc=clus(ru,(-27,-42,-42)); rc=clus(ru,(30,-45,-48)); print("phys sizes",[None if w is None else int(w.sum()) for w in(occ,ap,par,lc,rc)])
P=RG.series([occ,ap,par,lc|rc,lc,rc]); AM={}
for meth,rem in itertools.product(("LSS","LSA"),(True,False)):
    am=dict(zip(subs,RG.each(lambda s: M.single_trials(RG.F[s],np.column_stack([TS[s],P[s]]),"BLOCK","a","a",meth,rem)))); AM[meth,rem]=am
    for std in(True,False):
      out=[]
      for q,nm in ((1,"aPFC"),(2,"par"),(3,"cb"),(4,"Lcb"),(5,"Rcb")):
        b=np.array([R.ppi(RG.F[s],am[s][:,:7],am[s][:,[7,7+q]],standard=std) for s in subs])  # sub,4,7
        c=b[:,0]+b[:,3]-b[:,1]-b[:,2]; m=c.mean(1); out.append(m); print(meth,"regressed" if rem else "raw","std" if std else "pct",nm,"contrast",M.iqr(m),"p %.4f"%M.signed_rank(m),"| RUxR %.3f p%.3f CPPxR %.3f p%.3f"%(np.median(b[:,3].mean(1)),M.signed_rank(b[:,3].mean(1)),np.median(b[:,1].mean(1)),M.signed_rank(b[:,1].mean(1))),"byROI p",np.array([M.signed_rank(c[:,j]) for j in range(7)]).round(3) if q==1 else "", np.median(c,0).round(3) if q==1 else "")
# common ROI bold in behaviour
def added(am,o="aaaa"):
    Z=[];Bt=[]
    for s in subs:
        x=d.loc[RG.index[s]]; a=pd.DataFrame(am[s],index=x.index); r=M.rows(x,o[3]); D=M.design(r,o); y=r["update"].to_numpy(); v=a.loc[r.index].to_numpy(); v=(v-v.mean(0))/v.std(0,ddof=1)
        q=[M.nested_z(D,v[:,j]*r.delta.to_numpy(),y) for j in range(v.shape[1])]; Z.append([i[0] for i in q]); Bt.append([i[1] for i in q])
    return np.array(Z),np.array(Bt)
for meth in("LSS","LSA"):
    z,b=added({s:v[:,:7] for s,v in AM[meth,True].items()}); print(meth,"z med",np.median(z,0).round(2),"p",np.array([M.signed_rank(z[:,j]) for j in range(7)]).round(3),"| b med",np.median(b,0).round(4),"p",np.array([M.signed_rank(b[:,j]) for j in range(7)]).round(3))
# DMFC LOO
i=M.RES_READINGS.index(("a","BLOCK","a","a","a","a")); Z=np.array(res[:,i]); mid=np.abs(G.xyz[:,0])<=15
inf=A["DMFC"]&A["cingulate"]; sup=A["DMFC"]&~A["cingulate"]
t=M.tmap(Z); 
for nm,m in(("sup",sup),("inf",inf)):
    k=np.flatnonzero(m)[np.argsort(-t[m])[:6]]; print(nm,[(G.xyz[q].astype(int).tolist(),round(float(t[q]),2)) for q in k])
def peaks(s):
    j=[q for q in range(32) if subs[q]!=s]; t=M.tmap(Z[j]); return [G.xyz[np.flatnonzero(m)[t[m].argmax()]] for m in(inf,sup)]
PK={s:peaks(s) for s in subs}; print(pd.Series([tuple(v[0].astype(int)) for v in PK.values()]).value_counts().to_dict(),pd.Series([tuple(v[1].astype(int)) for v in PK.values()]).value_counts().to_dict())
ts=RG.series(lambda s:[R.sphere(G,p,15) for p in PK[s]])
for meth in("LSS","LSA"):
    am=dict(zip(subs,RG.each(lambda s: M.single_trials(RG.F[s],ts[s],"BLOCK","a","a",meth)))); z,b=added(am); print(meth,"inf,sup z",np.median(z,0).round(2),[round(M.signed_rank(z[:,j]),3) for j in(0,1)],"b",np.median(b,0).round(4),[round(M.signed_rank(b[:,j]),3) for j in(0,1)])
print(time.time()-t0)
E
v/bin/python r3.py; date -u
```

```
S4 BLOCK a i t [4.7 3.2 4.8 5.8 3.5 2.3 2.6] [6.  4.4 4.5 2.3 3.9 3.9 3.6] sr p*7 [[0.0, 0.0352, 0.0003, 0.0, 0.0046, 0.4168, 0.0875], [0.0, 0.0006, 0.0006, 0.2894, 0.0023, 0.0018, 0.0101]]
S4 BLOCK a ii t [4.7 2.9 4.7 5.8 3.5 2.3 2.4] [5.9 4.7 4.4 2.2 4.  4.  3.8] sr p*7 [[0.0, 0.0483, 0.0003, 0.0, 0.0046, 0.2894, 0.1595], [0.0, 0.0002, 0.0004, 0.4168, 0.0026, 0.0015, 0.008]]
S4 BLOCK b i t [4.8 3.1 4.8 5.6 3.7 2.6 3.4] [5.7 4.6 4.6 2.8 3.8 3.8 3.3] sr p*7 [[0.0, 0.0289, 0.0005, 0.0, 0.0039, 0.2165, 0.0108], [0.0, 0.0003, 0.0004, 0.1222, 0.0033, 0.0026, 0.0221]]
S4 BLOCK b ii t [4.8 3.1 4.7 5.8 3.7 2.7 3.3] [5.7 4.8 4.5 2.7 3.9 3.9 3.5] sr p*7 [[0.0, 0.0253, 0.0005, 0.0, 0.0036, 0.1436, 0.0193], [0.0, 0.0002, 0.0004, 0.1361, 0.0028, 0.0026, 0.0206]]
S4 GAM a i t [5.  4.  5.1 5.9 3.7 2.7 2.6] [6.2 4.5 4.5 2.3 4.  4.1 3.8] sr p*7 [[0.0, 0.0039, 0.0001, 0.0, 0.0021, 0.098, 0.0926], [0.0, 0.0006, 0.0007, 0.276, 0.0026, 0.0009, 0.0074]]
S4 GAM a ii t [4.9 3.6 5.1 5.8 3.7 2.7 2.4] [6.1 4.8 4.4 2.2 4.1 4.2 4. ] sr p*7 [[0.0, 0.0093, 0.0002, 0.0, 0.0018, 0.0926, 0.1595], [0.0, 0.0003, 0.0005, 0.2894, 0.0016, 0.0006, 0.0042]]
S4 GAM b i t [5.1 3.9 5.1 5.9 4.  3.  3.4] [5.9 4.7 4.8 2.8 4.1 4.  3.4] sr p*7 [[0.0, 0.0042, 0.0002, 0.0, 0.0009, 0.04, 0.0126], [0.0, 0.0003, 0.0002, 0.098, 0.0021, 0.0015, 0.0253]]
S4 GAM b ii t [5.1 3.8 5.1 6.  4.  3.1 3.3] [5.8 4.9 4.7 2.7 4.2 4.1 3.6] sr p*7 [[0.0, 0.0054, 0.0002, 0.0, 0.0009, 0.0253, 0.0167], [0.0, 0.0002, 0.0002, 0.1157, 0.002, 0.0009, 0.0145]]
S4 DG a i t [5.7 5.5 5.3 6.3 4.1 2.7 2.9] [5.9 4.3 3.9 2.1 3.5 4.2 3.6] sr p*7 [[0.0, 0.0001, 0.0001, 0.0, 0.0009, 0.0513, 0.0616], [0.0, 0.0011, 0.0036, 0.3814, 0.0086, 0.001, 0.0086]]
S4 DG a ii t [5.6 5.1 5.2 6.3 4.1 2.7 2.7] [5.8 4.5 3.7 2.  3.5 4.3 3.8] sr p*7 [[0.0, 0.0002, 0.0001, 0.0, 0.0009, 0.0375, 0.0694], [0.0, 0.0006, 0.008, 0.4549, 0.008, 0.0006, 0.0059]]
S4 DG b i t [5.8 5.1 5.3 6.5 4.4 3.  3.6] [5.6 4.5 4.1 2.6 3.5 4.  3.3] sr p*7 [[0.0, 0.0001, 0.0002, 0.0, 0.0004, 0.02
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 60,80p tools/entry.py; sed -n 689,731p tools/entry.py; python3 - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json")); print(list(s["properties"]),s.get("required"))
print(json.dumps(s["properties"]["outcomes"]["items"],indent=0)[:3500]); print(json.dumps(s["properties"]["findings"]["items"],indent=0)[:3800]); print(json.dumps(s["properties"]["inputs"],indent=0)[:600]);print(json.dumps(s["properties"]["provenance"],indent=0)[:1500])
e=json.load(open("schemas/entry.schema.json")); print(json.dumps(e["properties"],indent=0)[:3000])
E
ls questions | head -3; ls transcripts | grep -i mcguire; git status --short | head
```

```
Fri Jan  1 01:23:22 UTC 2027
from jsonschema import Draft202012Validator

sys.path.insert(0, str(Path(__file__).resolve().parent))
from roots import PROTOCOL, REGISTRY  # noqa: E402

ROOT = REGISTRY   # the records (tools/roots.py)
PYTHON_VERSION = "3.13"
HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
RUN_VERSION = 1                           # raise when `run` changes in a way that changes what a run produces
REUSE_DAYS = 30                           # executed copies older than this are made again
MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"

EMBEDDED_IMAGE = re.compile(r"data:image/|iVBORw0KGgo|/9j/4AAQ")
READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)


[... 501 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
P="entries/mcguire-2014/prep.py"; s=open(P).read()
s=s.replace('''# Template and atlases: TemplateFlow tpl-MNI152NLin6Asym (FSL's MNI152), S3 object versions found with `template_file`.''','''# Template and atlases: TemplateFlow tpl-MNI152NLin6Asym (FSL's MNI152 and the Harvard-Oxford atlases). Its addresses
# carry no version, so each file is pinned by its MD5, which `template_file` requires.''')
s=s.replace('''TEMPLATE_MD5 = {}          # name -> md5 of the file read, filled as files are read and printed by the notebook''','''TEMPLATE_MD5 = {"T1w.nii.gz": "b28139dd120e83da003d717b5ef51f42", "desc-brain_T1w.nii.gz": "6071a87fd702e99ffc0347b0b1a1f796",
                "desc-brain_mask.nii.gz": "0bb024a75b8529860417c57ea806a0e2",
                "atlas-HOCPAL_desc-th25_dseg.nii.gz": "@A", "atlas-HOSPA_desc-th25_dseg.nii.gz": "@B"}''')
s=s.replace('''    TEMPLATE_MD5[name] = hashlib.md5(raw).hexdigest()
''','''    got = hashlib.md5(raw).hexdigest()
    if got != TEMPLATE_MD5[name]:
        raise ValueError(f"{name} has changed: {got}")
''')
import urllib.request,hashlib
for k,n in (("@A","atlas-HOCPAL_desc-th25_dseg.nii.gz"),("@B","atlas-HOSPA_desc-th25_dseg.nii.gz")):
    s=s.replace(k,hashlib.md5(urllib.request.urlopen("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"+n).read()).hexdigest())
s=s.replace('''def templates(files):''','''def quiet():
    """Pool initialiser: nibabel and ANTs warn about the units of every image made in memory."""
    import logging, warnings
    logging.disable(logging.CRITICAL); warnings.filterwarnings("ignore")


def one(args):
    """One participant, for a process pool; a failed read is tried once more."""
    try:
        return participant(*args)
    except Exception:
        time.sleep(5); return participant(*args)


def templates(files):''')
open(P,"w").write(s)
E
cat > build.py <<'E'
import nbformat as nbf,yaml,sys,json,os
RT=" C=yaml.safe_load(open(RT+"/claims/mcguire-2014.yaml")); CL={c["id"]:c for c in C["claims"]}
exec(open("text.py").read())     # HEADER, RES, SUMMARY, FINDTEXT
cells=[]
def md(t): cells.append(nbf.v4.new_markdown_cell(t.strip()))
def code(t,tag=None): cells.append(nbf.v4.new_code_cell(t.strip("\n"),metadata={"tags":[tag]} if tag else {}))
def claim(c,src):
    q=CL[c]; md(f"### `{c}`\n\n{q['statement'].strip()}\n\n> {q['quote'].strip()}\n\n({q['source']})"); code(src,"claim:"+c); md("**Result: "+RES[c][0]+".** "+RES[c][1])
md(HEADER)
md("## Setup and data check")
code('''
import sys, time, itertools, warnings
import multiprocessing as mp
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
import prep, model as M, regions as R
warnings.filterwarnings("ignore")
np.set_printoptions(precision=3, suppress=True, linewidth=170)
pd.set_option("display.width", 220); pd.set_option("display.max_columns", 30); pd.set_option("display.max_rows", 200)
T0 = time.time()
files = prep.snapshot_files()                       # OpenNeuro ds003772, snapshot 1.0.1
OUT = {}                                            # outcome of each tested claim, from the code
def verdict(claim, outcome):
    OUT[claim] = outcome; print(f"--> {claim}: {outcome}")
''')
code('''
people = pd.read_csv(__import__("io").BytesIO(prep.fetch(files["participants.tsv"]["urls"][0])), sep="\\t")
d = M.add_model(M.load_events(files)); subs = sorted(d["sub"].unique())
print(f"ds003772 {prep.VERSION}: {len(files)} files, {sum(f['size'] for f in files.values())/1e9:.2f} GB; files read have the ids in the listing, for example")
for n in ("participants.tsv", f"sub-{subs[0]}/func/sub-{subs[0]}_task-changepoint_run-1_events.tsv", f"sub-{subs[0]}/func/sub-{subs[0]}_task-changepoint_run-1_bold.nii.gz"):
    print("  ", n, files[n]["id"])
print(f"participants {len(people)}, female {(people.sex=='f').sum()}, age mean {people.age.mean():.1f} SD {people.age.std():.1f} range {people.age.min()}-{people.age.max()} (paper: 32, 17, 22.4, 3.0, 18-30)")
print("runs", d.groupby(["sub", "run"]).ngroups, "| trials", len(d), "| trials per run", d.groupby(["sub", "run"]).size().value_counts().to_dict())
print(d[["onset", "duration", "noise", "rew", "cp", "mu", "X", "B", "delta", "update"]].describe().loc[["min", "50%", "mean", "max"]].round(2).to_string())
g = d.groupby(["sub", "run"])
print("first onset", g.onset.min().min(), "to", g.onset.min().max(), "s: the 3 s placing period comes before it, so onset is the bag drop; median trial spacing", round(g.onset.diff().median(), 3), "s (paper 4.6)")
e = d.X - d.mu
print("SD of outcome around state, pooled: low noise %.2f (10), high noise %.2f (25)" % (e[d.noise == 10].std(), e[d.noise == 25].std()))
sdr = g.apply(lambda x: pd.Series(dict(noise=x.noise.iloc[0], sd=(x.X - x.mu).std())))
print("per run, low", sdr[sdr.noise == 10].sd.min().round(1), "to", sdr[sdr.noise == 10].sd.max().round(1), "| high", sdr[sdr.noise == 25].sd.min().round(1), "to", sdr[sdr.noise == 25].sd.max().round(1), ": every noise label agrees with its data")
ch = g.mu.diff().fillna(0) != 0
print("state changes without isChangeTrial:", int((ch & (d.cp == 0)).sum()), "| isChangeTrial without a change of state:", int((~ch & (d.cp == 1)).sum()), "(the new state can equal the old)")
print("change points per trial %.3f (paper's H 0.1); fewest trials between change points:" % d.cp.mean(), int(d[d.cp == 1].groupby(["sub", "run"]).trial.diff().min()))
print("positive outcomes %.3f of trials; correlation of reward with |delta| %.3f" % (d.rew.mean(), np.corrcoef(d.rew, d.delta.abs())[0, 1]))
keys = g.X.apply(tuple); print("runs with the same outcome sequence:", int(keys.duplicated().sum()), "| with the same predictions:", int(g.B.apply(tuple).duplicated().sum()))
print("invalid trials by the placement rule:", int(d.invalid.sum()), "| trials with delta of exactly 0:", int((d.delta == 0).sum()))
''',"sanity")
md(FIND_INTRO)
code('''
seen = d[["onset", "duration"]].columns.tolist() + list(M.KEYS)
raw = pd.read_csv(files[f"sub-{subs[0]}/func/sub-{subs[0]}_task-changepoint_run-1_events.tsv"]["urls"][0], sep="\\t")
js = __import__("json").loads(prep.fetch(files["task-changepoint_events.json"]["urls"][0]))
print("columns:", list(raw.columns)); print("described in the sidecar:", list(js)); print("not described:", [c for c in raw.columns if c not in js])
err = d.groupby("sub")[["err", "invalid"]].sum(); pct = 100 * err.invalid / d.groupby("sub").size()
flag = 100 * err.err / d.groupby("sub").size()
print("participants without an invalid trial, placement rule only:", int((err.invalid == 0).sum()), "(paper 18, with the home-position rule)")
print("percentage of invalid trials, flagged and next: max %.2f; flagged only: max %.2f (paper 10.2)" % (pct.max(), flag.max()))
print("others, flagged and next:", sorted(pct[(pct > 0)].round(2))[:-1], "(paper 0.2 to 2.8)")
''',"finding-home-position")
code('''
order = d.groupby("sub").apply(lambda x: tuple(x.groupby("run").noise.first()))
print(order.value_counts().to_string())
odd = [s for s in subs if order[s] not in ((10, 25, 10, 25), (25, 10, 25, 10))]
print("not alternating:", {s: order[s] for s in odd})
print("SD of outcome around state in their runs:", {s: sdr.sd[s].round(1).tolist() for s in odd})
''',"finding-noise-order")
code('''
n = d.groupby(["sub", "run"]).size()
for s, r in n[n != 120].index:
    x = d[(d["sub"] == s) & (d.run == r)]; gap = x.onset.diff()
    print(s, "run", r, "trials", len(x), "first onset %.2f, last %.2f, longest gap %.2f s after trial %d" % (x.onset.iloc[0], x.onset.iloc[-1], gap.max(), gap.argmax()))
print("other runs: first onset median %.2f, last onset median %.2f" % (g.onset.min().median(), g.onset.max().median()))
''',"finding-missing-trials")
code('''
import zlib, urllib.request, io, nibabel as nib
def header(n):
    r = urllib.request.Request(files[n]["urls"][0], headers={"Range": "bytes=0-65535"})
    return nib.Nifti1Header.from_fileobj(io.BytesIO(zlib.decompressobj(31).decompress(urllib.request.urlopen(r).read(), 352)), check=False)
bold = [n for n in files if n.endswith("_bold.nii.gz")]
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(8) as p: H = list(p.map(header, bold))
print("BOLD shapes:", pd.Series([tuple(int(i) for i in h["dim"][1:5]) for h in H]).value_counts().to_dict(), "| zooms", {tuple(round(float(i), 2) for i in h["pixdim"][1:5]) for h in H})
tm = prep.templates(files); print("slice times in the sidecar:", len(tm["slice_times"]), "| paper: 42 slices, 226 images")
''',"finding-slices")
md("## Behaviour\n\n"+BEH_INTRO)
code('''
FITS = {o: M.fit_behaviour(d, o) for o in M.BEH_READINGS}      # M2 under every reading of O1, O2, O3, O4
BT = pd.DataFrame([dict(reading=o, **{k: c[k].median() for k in c.columns}, **{"p_" + k: M.signed_rank(c[k]) for k in M.TERMS},
                        r_cpp_ru=stats.pearsonr(c.cpp, c.ru)[0], p_r=stats.pearsonr(c.cpp, c.ru)[1]) for o, (c, _) in FITS.items()])
BASE = "aaaa"
print("medians\\n" + BT[["reading", *M.TERMS, "r2", "r_cpp_ru"]].round(3).to_string(index=False))
print("signed-rank p, two-sided\\n" + BT[["reading"] + ["p_" + k for k in M.TERMS]].to_string(index=False, float_format="%.1e"))
print("trials used, O4a", sum(len(M.rows(x, "a")) for _, x in d.groupby("sub")), "| O4b", sum(len(M.rows(x, "b")) for _, x in d.groupby("sub")), "of", len(d))
def coefficient(claim, term, value, tol):
    t = BT.assign(outcome=np.where((abs(BT[term] - value) <= tol) & (BT["p_" + term] < .001) & (BT[term] > 0), "reproduced",
                          np.where((BT[term] > 0) & (BT["p_" + term] < .05), "partially_reproduced", "not_reproduced")))
    top, ad = R.best_reading(t, BASE); print(f"{term}: expected {value} +/- {tol}; outcomes", t.outcome.value_counts().to_dict(), "| reading", ad)
    c = FITS[ad][0][term]; print("median [IQR]", M.iqr(c), "p = %.1e" % M.signed_rank(c), "| participants above 0:", int((c > 0).sum()), "of", len(c)); verdict(claim, top)
fig, ax = plt.subplots(figsize=(6, 3)); c = FITS[BASE][0]
for i, k in enumerate(["fixed", "cpp", "ru", "reward"]): ax.plot(i + np.linspace(-.2, .2, 32), np.sort(c[k]), "."); ax.plot(i, c[k].median(), "k_", ms=25)
ax.axhline(0, color="0.7"); ax.set_xticks(range(4), ["fixed", "CPP", "RU", "reward (not scaled)"]); ax.set_ylabel("coefficient"); plt.show()
print("plotted range", c[["fixed", "cpp", "ru", "reward"]].min().min().round(2), "to", c[["fixed", "cpp", "ru", "reward"]].max().max().round(2))
''')
claim("fig2c-cpp-learning",'coefficient("fig2c-cpp-learning", "cpp", .53, .18)')
claim("fig2c-ru-learning",'coefficient("fig2c-ru-learning", "ru", .32, .165)')
claim("fig2c-fixed-learning-rate",'coefficient("fig2c-fixed-learning-rate", "fixed", .39, .13)')
claim("fig2c-reward-learning",'coefficient("fig2c-reward-learning", "reward", .03, .025)')
claim("behavior-regression-fit",'''
ok = (BT.r2 - .967).abs() <= .015
print("median r2 by reading:", BT.r2.min().round(4), "to", BT.r2.max().round(4), "| within 0.967 +/- 0.015:", int(ok.sum()), "of 16"); print("base reading", M.iqr(FITS[BASE][0].r2), "(paper 0.967 [0.949, 0.979])")
verdict("behavior-regression-fit", "reproduced" if ok.any() else "not_reproduced")''')
claim("behavior-bias-and-edge",'''
both = (BT.intercept > 0) & (BT.p_intercept < .05) & (BT.edge > 0) & (BT.p_edge < .05); one = ((BT.intercept > 0) & (BT.p_intercept < .05)) | ((BT.edge > 0) & (BT.p_edge < .05))
t = BT.assign(outcome=np.where(both & ((BT.intercept - .32).abs() <= .385), "reproduced", np.where(one, "partially_reproduced", "not_reproduced")))
top, ad = R.best_reading(t, BASE); print(t.outcome.value_counts().to_dict(), "| reading", ad)
for r in ("aaaa", "abaa"): print(r, "intercept", M.iqr(FITS[r][0].intercept), "p = %.4f" % M.signed_rank(FITS[r][0].intercept), "| edge", M.iqr(FITS[r][0].edge), "p = %.1e" % M.signed_rank(FITS[r][0].edge))
print("paper: intercept 0.32 [-0.04, 0.73] p = 0.004; edge 1.37 [0.42, 3.22] (scale not given; here distance over 150, squared)"); verdict("behavior-bias-and-edge", top)''')
claim("behavior-variants-equivalent",'''
def variant(o, kind, noise=None):
    out = {}
    for s, x in d.groupby("sub"):
        x = M.rows(x, o[3]); x = x if noise is None else x[x.noise == noise]
        A = M.design(x, o); D = A[:, 1]; C, U = x["cpp_" + o[0]].to_numpy(), x["ru_" + o[0]].to_numpy(); w = x.rew.to_numpy(float) if o[2] == "a" else 2. * x.rew.to_numpy() - 1
        m = np.column_stack([C, U * (1 - C), w])
        if kind == "main effects": A = np.column_stack([A, m])
        if kind == "centred": A[:, 2:5] = (m - m.mean(0)) * D[:, None]
        out[s] = M.ols(A, x["update"].to_numpy())[0][:5]
    return pd.DataFrame(out, index=M.TERMS[:5]).T[["fixed", "cpp", "ru", "reward"]]
kinds = [("main effects", None), ("centred", None), ("low noise", 10), ("high noise", 25)]; rows = []
for o in M.BEH_READINGS:
    V = {k: variant(o, k, n) for k, n in kinds}; ok = {k: (v.median() > 0) & (v.apply(M.signed_rank) < .05) for k, v in V.items()}
    full = all(v.all() for v in ok.values()); norm = all(v.cpp and v.ru for v in ok.values())
    rows.append(dict(reading=o, outcome="reproduced" if full else "partially_reproduced" if norm else "not_reproduced", fails="; ".join(f"{k}: {c}" for k, v in ok.items() for c in v.index[~v])))
    if o == BASE: 
        for k, v in V.items(): print(f"{k:13s}", "  ".join(f"{c} {v[c].median():.3f} (p {M.signed_rank(v[c]):.1e})" for c in v))
t = pd.DataFrame(rows); print(t.to_string(index=False)); top, ad = R.best_reading(t, BASE); print("reading", ad); verdict("behavior-variants-equivalent", top)''')
claim("figs1a-trialwise-learning-rate",'''
def learning(o4, first):
    x = M.rows(d, o4); x = x[x.delta.abs() >= 5]; return x.assign(lr=x["update"] / x.delta, change=(x.cp == 1) | ((x.trial == 0) & first))
rows = []
for o4, first in itertools.product("ab", (False, True)):
    x = learning(o4, first); a = x.groupby("sub").lr.median(); c = x[x.change].groupby("sub").lr.median(); n = x[~x.change].groupby("sub").lr.median(); v = [a.median(), c.median(), n.median(), (c - n).median()]; p = M.signed_rank(c - n)
    ok = all(abs(i - j) <= k for i, j, k in zip(v, (.55, .94, .51, .34), (.165, .035, .165, .155)))
    rows.append(dict(reading=f"O4{o4}, first trial {'a' if first else 'not a'} change point", all=v[0], change=v[1], other=v[2], diff=v[3], p=p, trials=len(x), outcome="reproduced" if ok and p < .001 and v[3] > 0 else "partially_reproduced" if p < .05 and v[3] > 0 else "not_reproduced"))
t = pd.DataFrame(rows); print(t.round(12).to_string(index=False)); print("dropped for |delta| < 5:", int((M.rows(d, "a").delta.abs() < 5).sum()), "of", len(M.rows(d, "a")))
x = learning("a", False); print("IQR over participants: all", M.iqr(x.groupby("sub").lr.median()), "| change", M.iqr(x[x.change].groupby("sub").lr.median()), "| other", M.iqr(x[~x.change].groupby("sub").lr.median()))
verdict("figs1a-trialwise-learning-rate", R.best_reading(t, t.reading[0])[0])''')
claim("figs1a-learning-rate-decays",'''
rows = []
for o4, early in itertools.product("ab", ("counted from run start", "left out")):
    x = learning(o4, False); last = d.trial.where(d.cp == 1).groupby([d["sub"], d.run]).ffill()
    x = x.assign(lag=(d.trial - (last.fillna(0) if early[0] == "c" else last))[x.index]); x = x[(x.cp == 0) & x.lag.notna()]
    r = np.array([stats.spearmanr(q.lag, q.lr)[0] for _, q in x.groupby("sub")]); p = M.signed_rank(r); m = np.median(r)
    rows.append(dict(reading=f"O4{o4}, trials before the first change point {early}", rho=M.iqr(r), p=p, negative=int((r < 0).sum()), trials=len(x), outcome="reproduced" if abs(m + .11) <= .095 and m < 0 and p < .001 else "partially_reproduced" if m < 0 and p < .05 else "not_reproduced"))
t = pd.DataFrame(rows); print(t.to_string(index=False)); verdict("figs1a-learning-rate-decays", R.best_reading(t, t.reading[0])[0])''')
claim("figs1b-noise-sensitivity",'''
def cpp_of(delta, sigma, ru, H=.1):
    s2 = sigma ** 2 / (1 - ru); u = H / 300; return u / (u + (1 - H) * np.exp(-delta ** 2 / 2 / s2) / np.sqrt(2 * np.pi * s2))
rows, keep = [], {}
for o in M.BEH_READINGS:
    for terms in "ab":
        out = []
        for s, x in d.groupby("sub"):
            ru = x["ru_" + o[0]].median(); x = M.rows(x, o[3]); D = x.delta.to_numpy(); A = M.design(x, o); lo, hi = cpp_of(D, 10, ru), cpp_of(D, 25, ru); n = x.noise.to_numpy()
            new = np.column_stack([D * (lo + hi) / 2, D * (lo - hi) * (n == 10), D * (lo - hi) * (n == 25)])
            out.append(M.ols(np.column_stack([new, A[:, [0, 1, 3, 4, 5]] if terms == "a" else A[:, [0, 5]]]), x["update"].to_numpy())[0][:3])
        out = np.array(out); m = np.median(out, 0); p = [M.signed_rank(out[:, j]) for j in range(3)]; sg = m[0] > 0 and m[1] > 0 and m[2] < 0; keep[o + terms] = out
        ok = all(abs(i - j) <= k for i, j, k in zip(m, (.48, .11, -.20), (.195, .075, .09)))
        rows.append(dict(reading=o + terms, average=m[0], low=m[1], high=m[2], p_avg=p[0], p_low=p[1], p_high=p[2], outcome="reproduced" if ok and sg and max(p) < .001 else "partially_reproduced" if sg and max(p) < .05 else "not_reproduced"))
t = pd.DataFrame(rows); print(t.to_string(index=False, float_format="%.3g")); top, ad = R.best_reading(t, BASE + "a"); print("reading", ad, [M.iqr(keep[ad][:, j]) for j in range(3)], "(paper 0.48, 0.11, -0.20)"); verdict("figs1b-noise-sensitivity", top)''')
claim("behavior-cpp-ru-correlated",'''
r2 = BT.r_cpp_ru ** 2; t = BT.assign(r2c=r2, outcome=np.where(((r2 - .64).abs() <= .064) & (BT.p_r < .001) & (BT.r_cpp_ru > 0), "reproduced", np.where((BT.r_cpp_ru > 0) & (BT.p_r < .001), "partially_reproduced", "not_reproduced")))
print(t[["reading", "r2c", "p_r", "outcome"]].to_string(index=False, float_format="%.3g")); verdict("behavior-cpp-ru-correlated", R.best_reading(t, BASE)[0])''')
claim("motor-amplitude-decoupled",'''
rows = []
for o4 in "ab":
    r = np.array([np.corrcoef(x.B + x["update"], x["update"].abs())[0, 1] for _, x in M.rows(d, o4).groupby("sub")]); rows.append(np.median(r)); print("O4" + o4, M.iqr(r), "(paper 0.00 [-0.02, 0.04]); signed-rank p = %.3f" % M.signed_rank(r))
verdict("motor-amplitude-decoupled", "reproduced" if min(abs(np.array(rows))) <= .03 else "not_reproduced")''')
claim("hazard-rate-robust",'''
rows = []
for st in "ab":
    m = {f"{v} H={H}": np.median([np.corrcoef(x[f"{v}_{st}"], x[f"{v}_{st}_{H}"])[0, 1] for _, x in d.groupby("sub")]) for v in ("cpp", "ru") for H in (.05, .2)}
    n = sum(v >= .975 for v in m.values()); rows.append(dict(reading="O1" + st, **m, outcome="reproduced" if n == 4 else "partially_reproduced" if n >= 2 else "not_reproduced"))
t = pd.DataFrame(rows); print(t.round(4).to_string(index=False)); verdict("hazard-rate-robust", R.best_reading(t, "O1a")[0])''')
md("## Imaging: preprocessing\n\n"+PREP_INTRO)
code('''
mask0 = prep.on_grid(tm["mask"], tm["affine"]) > 0
print("brain mask on the 3 mm grid:", int(mask0.sum()), "voxels"); t0 = time.time(); P = {}
with mp.get_context("spawn").Pool(4, initializer=prep.quiet, maxtasksperchild=1) as pool:
    for r in pool.imap_unordered(prep.one, [(s, files, tm, mask0) for s in subs]):
        P[r["sub"]] = r
print("participants preprocessed:", len(P), "in %.1f min" % ((time.time() - t0) / 60))
''',"PREP")
code('''
L = pd.DataFrame({s: dict(t1_template_r=P[s]["log"]["t1_mni_corr"], bbr_scanner=P[s]["log"]["bbr"][0], bbr_final=P[s]["log"]["bbr"][1], bbr_opposite_sign=P[s]["log"]["bbr_other_sign"],
      moved_mm=round(float(np.abs(P[s]["log"]["bbr_move"][3:]).max()), 1), largest_step_mm=P[s]["log"]["max_step_mm"], range_mm=P[s]["log"]["range_mm"], spikes=max(P[s]["log"]["spikes"]), in_mask=round(float(P[s]["good"].mean()), 4)) for s in subs}).T
print(L.to_string()); print("fieldmap: the sign used gives the lower boundary cost in", int((L.bbr_final < L.bbr_opposite_sign).sum()), "of", len(L), "participants")
good = np.all([P[s]["good"] for s in subs], 0); gm = mask0.copy(); gm[mask0] = good; G = M.Group(gm); A = R.atlases(G)
print("group mask, voxels with data in every participant:", G.mask.sum(), "of", int(mask0.sum()))
Y = {s: np.concatenate([y[:, good] for y in P[s].pop("Y")]) for s in subs}; motion = {s: P[s]["motion"] for s in subs}
T = prep.on_grid(tm["brain"], tm["affine"], 1); avg = np.zeros(prep.GRID_SHAPE); avg[mask0] = np.mean([P[s]["mean"] for s in subs], 0)
fig, ax = plt.subplots(1, 6, figsize=(15, 3))
for a, z in zip(ax, (-30, -6, 6, 21, 36, 51)):
    k = (z + 72) // 3; a.imshow(avg[::-1, :, k].T, origin="lower", cmap="gray"); a.contour(T[::-1, :, k].T, [np.percentile(T[gm], 12), np.percentile(T[gm], 60)], colors=["r", "c"], linewidths=.5); a.set_title(f"z = {z}"); a.axis("off")
plt.suptitle("mean EPI of 32 participants, outlines from the template"); plt.show()
''')
md(CLOCK_INTRO)
code('''
RG = R.Regions(d, Y, motion, G); shifts = np.arange(-4, 4.1, 1.)
W = {"calcarine": [R.CPP_POS["L calcarine"], R.CPP_POS["R calcarine"]], "ventral striatum": list(R.REW_POS.values())}
ts = RG.series([np.any([R.sphere(G, p, 9) for p in v], 0) for v in W.values()])
def shifted(s):
    out = []
    for o in shifts:
        f = M.First(RG.F[s].x.assign(onset=RG.F[s].x.onset + o), motion[s]); X = np.column_stack([f.main("BLOCK")] + [f.reg(v, "BLOCK", "a") for v in (f.x.X, f.x.cpp_a, f.x.ru_a, f.x.rew)]); X = f.clean(X, "BLOCK"); y = f.clean(ts[s], "BLOCK")
        b = np.linalg.lstsq(X, y, rcond=None)[0]; out.append([1 - ((y[:, 0] - X @ b[:, 0]) ** 2).sum() / (y[:, 0] ** 2).sum(), b[2, 0], b[4, 1]])
    return out
Q = np.array(RG.each(shifted))
print(pd.DataFrame({"events shifted by (s)": shifts, "calcarine R2": Q[:, :, 0].mean(0).round(4), "calcarine CPP, t": M.tmap(Q[:, :, 1]).round(2), "ventral striatum reward, t": M.tmap(Q[:, :, 2]).round(2)}).to_string(index=False))
b = Q[:, :, 0].argmax(1); print("participants whose best calcarine shift is within 3 s of 0:", int((abs(shifts[b]) <= 3).sum()), "of 32")
''')
md("## Imaging: first-level models\n\n"+GLM_INTRO)
code('''
def resid(s, o2=None):
    return {(o[0], o[1], o[3]): FITS[o][1][RG.index[s]].to_numpy() for o in M.BEH_READINGS if o[2] == "a"}
main = np.empty((len(subs), len(M.MAP_READINGS), 3, G.mask.sum()), np.float32); resm = np.empty((len(subs), len(M.RES_READINGS), G.mask.sum()), np.float32)
def fit(i):
    s = subs[i]; main[i], resm[i] = M.first_level(d.loc[RG.index[s]], motion[s], resid(s), Y[s].astype(np.float32))
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(3) as p: list(p.map(fit, range(len(subs))))
print("maps: CPP, RU, reward", main.shape, "| residual update", resm.shape)
print("single-trial nuisance regressors per participant:", pd.Series([int(RG.F[s].nuis.sum()) for s in subs]).value_counts().sort_index().to_dict())
''')
claim("cpp-ru-bold-predictors-uncorrelated",'''
rows = []
for o1, h, o9 in itertools.product("ab", M.HRF, "ab"):
    c = np.array([np.corrcoef(RG.F[s].reg(RG.F[s].x["cpp_" + o1], h, o9), RG.F[s].reg(RG.F[s].x["ru_" + o1], h, o9))[0, 1] for s in subs]); m = np.median(c)
    rows.append(dict(reading=f"{o1} {h} {o9}", r=M.iqr(c), outcome="reproduced" if abs(m - .1) <= .025 else "partially_reproduced" if abs(m) < .2 else "not_reproduced"))
t = pd.DataFrame(rows); print(t.to_string(index=False)); print("paper 0.10 [0.08, 0.13]"); verdict("cpp-ru-bold-predictors-uncorrelated", R.best_reading(t, "a BLOCK a")[0])
MB = ("a", "BLOCK", "a", "a")       # base reading for the maps''')
md("## Imaging: whole-brain maps\n\n"+MAP_INTRO)
code('''
K0 = R.corrected_maps(G, main, MB, list(R.CONTRASTS), R.seed("fig3-cpp-bold")); i0 = M.MAP_READINGS.index(MB)
for n in ("cpp", "ru", "rew"): print(n, "positive voxels", int((K0[n] > 0).sum()), "negative", int((K0[n] < 0).sum()), "| t of surviving voxels", K0[n].min().round(1), "to", K0[n].max().round(1))
fig, ax = plt.subplots(4, 8, figsize=(16, 8)); show = dict(CPP=K0["cpp"], RU=K0["ru"], reward=K0["rew"], conjunction=R.conj(G, K0, "all+"))
for r, (n, k) in enumerate(show.items()):
    v = np.full(prep.GRID_SHAPE, np.nan); v[gm] = np.where(k != 0, k, np.nan)
    for c, z in enumerate((-42, -15, 0, 9, 27, 36, 51, 66)):
        i = (z + 72) // 3; a = ax[r, c]; a.imshow(T[::-1, :, i].T, origin="lower", cmap="gray"); a.imshow(v[::-1, :, i].T, origin="lower", cmap="RdBu_r", vmin=-8, vmax=8); a.axis("off"); a.set_title(f"{n} z={z}", fontsize=8)
plt.suptitle("corrected maps, base reading, left on the left; colour limits -8 to 8"); plt.show()
print("surviving voxels beyond the colour limits:", {n: int((np.abs(k) > 8).sum()) for n, k in show.items()})
def maps(claim, need, judge, peaks=None, name=None, sign=1):
    r = R.run_maps(G, A, main, claim, need, judge, MB)
    if peaks:
        K = R.corrected_maps(G, main, r["adopted"], need, R.seed(claim)); print(R.peak_table(G, main, r["adopted"], R.conj(G, K, name) if name in ("cpp+", "cpp-", "ru+", "ru-", "rew+", "all+", "all-") else K[name], peaks, sign).to_string(index=False))
    verdict(claim, r["outcome"]); return r
''')
claim("fig3-cpp-bold",'r = maps("fig3-cpp-bold", ["cpp"], R.judge_fig3_cpp, {k: R.COMMON[k] for k in ("DMFC", "PCC", "R insula", "L insula")}, "cpp")')
claim("fig3-ru-bold",'r = maps("fig3-ru-bold", ["ru"], R.judge_fig3_ru, {**R.RU_POS, **{k + " (Table 2)": R.COMMON[k] for k in ("DMFC", "R insula", "L insula")}}, "ru")')
claim("fig3-reward-bold",'r = maps("fig3-reward-bold", ["rew"], R.judge_fig3_rew, {**R.REW_POS, **R.COMMON}, "rew")')
claim("fig4a-cpp-selective-positive",'r = maps("fig4a-cpp-selective-positive", ["cpp", "cpp-ru", "cpp-rew"], R.judge_cpp_pos, R.CPP_POS, "cpp+")')
claim("fig4a-cpp-selective-negative",'r = maps("fig4a-cpp-selective-negative", ["cpp", "cpp-ru", "cpp-rew"], R.judge_cpp_neg, R.CPP_NEG, "cpp-", -1)')
claim("fig4b-ru-selective-positive",'r = maps("fig4b-ru-selective-positive", ["ru", "cpp-ru", "ru-rew"], R.judge_ru_pos, R.RU_POS, "ru+")')
claim("fig4b-ru-selective-negative",'r = maps("fig4b-ru-selective-negative", ["ru", "cpp-ru", "ru-rew"], R.judge_ru_neg, R.RU_NEG, "ru-", -1)')
claim("fig4e-reward-selective",'r = maps("fig4e-reward-selective", ["rew", "cpp-rew", "ru-rew"], R.judge_rew, R.REW_POS, "rew+")')
claim("fig4cd-timecourses",'''
K = R.corrected_maps(G, main, MB, list(R.CONTRASTS), R.seed("fig4cd-timecourses")); pos = {k: R.conj(G, K, k + "+") for k in ("cpp", "ru")}
peaks = {"printed peaks": (R.CPP_POS, R.RU_POS), "peaks of these maps": tuple({f"{tuple(x)}": tuple(x) for x in G.clusters(pos[k])[0][["x", "y", "z"]].to_numpy()} for k in ("cpp", "ru"))}
lag = np.arange(13) * 2.5; fig, ax = plt.subplots(1, 2, figsize=(10, 3)); rows = []
for a, (n, (c, u)) in zip(ax, peaks.items()):
    ts = RG.series([R.sphere(G, p, 6) for p in [*c.values(), *u.values()]])
    def fir(s):
        f = RG.F[s]; X = f.clean(R.tents(f, (f.x.cpp_a > .5).to_numpy()), "BLOCK"); b = np.linalg.lstsq(X, ts[s], rcond=None)[0]; return b[:13] - b[13:]
    o = np.array(RG.each(fir)); m = o.mean(0); cc, uu = o[:, :, :len(c)].mean(2), o[:, :, len(c):].mean(2); pc, pu = lag[cc.mean(0).argmax()], lag[uu.mean(0).argmax()]
    for v, l in ((cc, "CPP selective"), (uu, "RU selective")): a.errorbar(lag, v.mean(0), v.std(0, ddof=1) / np.sqrt(32), label=l)
    a.set_title(n); a.set_xlabel("s after the bag drop"); a.legend()
    print(n, "| CPP", cc.mean(0).round(3), "peak", pc, "s | RU", uu.mean(0).round(3), "peak", pu, "s"); print("   each region:", dict(zip([*c, *u], lag[m.argmax(0)])))
    rows.append(dict(reading=n, outcome="reproduced" if abs(pc - 5) <= 2.5 and abs(pu - 10) <= 2.5 and pu > pc else "partially_reproduced" if pu > pc else "not_reproduced"))
plt.show(); print("large change points per participant:", M.iqr([int((RG.F[s].x.cpp_a[~RG.F[s].nuis] > .5).sum()) for s in subs])); verdict("fig4cd-timecourses", R.best_reading(pd.DataFrame(rows), "printed peaks")[0])''')
claim("fig5a-three-way-conjunction",'''
r = maps("fig5a-three-way-conjunction", ["cpp", "ru", "rew"], R.judge_three, R.COMMON, "all+")
t3 = [M.tmap(main[:, i0, j]) for j in range(3)]; low = np.min(t3, 0); print("without cluster correction: the voxel within 15 mm of each printed peak with the highest minimum t, and which corrected maps have a voxel there")
for n, p in R.COMMON.items():
    w = np.flatnonzero(R.sphere(G, p, 15)); k = w[low[w].argmax()]; print(f"  {n:11s} min t {low[k]:.2f} at {G.xyz[k].astype(int).tolist()}, {np.linalg.norm(G.xyz[k]-p):.0f} mm away; CPP, RU, reward t", [round(float(q[k]), 1) for q in t3], "| corrected", [bool((K0[c][w] > 0).any()) for c in ("cpp", "ru", "rew")])''')
claim("fig5a-negative-conjunction",'r = maps("fig5a-negative-conjunction", ["cpp", "ru", "rew"], R.judge_three_neg, R.COMMON_NEG, "all-", -1)')
claim("fig6a-residual-update-dmfc",'''
c6 = "fig6a-residual-update-dmfc"; RB = MB + ("a", "a"); rows = []
def residual(r, sd, thr=None): return G.corrected(resm[:, M.RES_READINGS.index(r)], sd, thr)
for r in M.RES_READINGS:
    t_, k, p = residual(r, R.seed(c6)); o, cl = R.judge_residual(G, A, k)
    rows.append(dict(reading=" ".join(r), outcome=o, dmfc_clusters=len(cl), first=str([(c["voxels"], c["peak_t"], c["xyz"]) for c in cl][:2]), elsewhere=len(G.clusters(np.where(k > 0, k, 0))[0]) - len(cl), negative=len(G.clusters(np.where(k < 0, k, 0))[0])))
t = pd.DataFrame(rows); q = t.assign(O6=[r[2] for r in M.RES_READINGS], O4=[r[5] for r in M.RES_READINGS]); print(q.groupby(["O6", "O4"]).outcome.value_counts().unstack(fill_value=0).to_string()); print(t[t.outcome != "not_reproduced"].to_string(index=False))
top, ad6 = R.best_reading(t, " ".join(RB)); ad6 = tuple(ad6.split()); print("adopted reading (O1 HRF O6 O9 O2 O4):", ad6)
t_, kres, p = residual(ad6, R.seed(c6)); print("all clusters, adopted reading\\n" + G.clusters(kres)[0].to_string(index=False)); print("smallest corrected p:", np.round(p[:5], 4))
print("five seeds, adopted reading:", [R.judge_residual(G, A, residual(ad6, R.seed(c6, k))[1])[0] for k in (0, 1000, 2000, 3000, 4000)], "| p of the DMFC cluster", [np.round(residual(ad6, R.seed(c6, k))[2][:3], 3).tolist() for k in (0, 1000, 2000, 3000, 4000)])
print("two-sided cluster-defining threshold:", R.judge_residual(G, A, residual(ad6, R.seed(c6), stats.t.isf(.0005, 31))[1])[0])
inf, sup = A["DMFC"] & A["cingulate"], A["DMFC"] & ~A["cingulate"]; ki = np.flatnonzero(inf)[t_[inf].argmax()]; print("highest t in the cingulate part of DMFC %.2f at" % t_[ki], G.xyz[ki].astype(int).tolist(), "(not in a surviving cluster)" if kres[ki] == 0 else "")
dm = (kres > 0) & A["DMFC"]; w = R.sphere(G, R.COMMON["DMFC"], 15); print("cluster voxels shared with the corrected maps of CPP, RU, reward:", [int((dm & (K0[n] != 0)).sum()) for n in ("cpp", "ru", "rew")], "| distance of its nearest voxel to the common DMFC peak %.0f mm" % np.linalg.norm(G.xyz[dm] - R.COMMON["DMFC"], axis=1).min() if dm.any() else "")
verdict(c6, top)''')
md("## Imaging: regions\n\n"+ROI_INTRO)
code('''
h, o1, o9 = ad6[1], ad6[0], ad6[3]
low = {hh: np.min([M.tmap(main[:, M.MAP_READINGS.index(("a", hh, "a", "a")), j]) for j in range(3)], 0) for hh in M.HRF}
SETS = {"spheres": {hh: [R.sphere(G, p, 6) for p in R.COMMON.values()] for hh in M.HRF}, "overlap": {hh: [R.sphere(G, p, 15) & (low[hh] > stats.t.isf(.01, 31)) for p in R.COMMON.values()] for hh in M.HRF}}
for k, v in SETS.items(): print(k, dict(zip(R.NAMES, [int(w.sum()) for w in v["BLOCK"]])), "voxels")
sp = RG.series(SETS["spheres"]["BLOCK"]); TS = {("spheres", hh): sp for hh in M.HRF} | {("overlap", hh): RG.series(SETS["overlap"][hh]) for hh in M.HRF}
def roi_betas(ts, r):
    """(participants, [CPP, RU, reward, residual], regions) for a reading in the order of RES_READINGS."""
    a, hh, o6, z, o2, o4 = r
    def one(s):
        f = RG.F[s]; x = f.x; e = M.residual_reading(FITS[a + o2 + "a" + o4][1][RG.index[s]].to_numpy(), x.delta, o6)
        return M.roi_glm(f, ts[s], [x.X, x["cpp_" + a], x["ru_" + a], x.rew, e], hh, z)[1:]
    return np.array(RG.each(one))
def regress(X, y):
    Z = np.column_stack([np.ones(len(y)), X]); e = M.ols(Z, y)[1]; r2 = 1 - e @ e / ((y - y.mean()) @ (y - y.mean())); F = r2 / X.shape[1] / ((1 - r2) / (len(y) - X.shape[1] - 1)); return r2, F, stats.f.sf(F, X.shape[1], len(y) - X.shape[1] - 1)
BET = {(k, r): roi_betas(TS[k, r[1]], r) for k in SETS for r in M.RES_READINGS}
b = BET["spheres", RB]; print("t of CPP, RU, reward and residual in the spheres, base reading\\n" + pd.DataFrame(M.tmap(b), index=["CPP", "RU", "reward", "residual"], columns=R.NAMES).round(2).to_string())
''')
claim("figs5-ppi-matched",'''
KP = R.corrected_maps(G, main, MB, list(R.CONTRASTS), R.seed("figs5-ppi-matched")); cp, rp = R.conj(G, KP, "cpp+"), R.conj(G, KP, "ru+")
def cluster_at(k, peak):
    full = G.clusters(k)[1]; w = (k > 0) & R.sphere(G, peak, 15); return full == np.bincount(full[w]).argmax() if w.any() else R.sphere(G, peak, 6)
PH = dict(occipital=cluster_at(cp, R.CPP_POS["L calcarine"]), aPFC=cluster_at(rp, R.RU_POS["R aPFC"]), parietal=cluster_at(rp, R.RU_POS["posterior parietal"]), Lcb=cluster_at(rp, R.RU_POS["L cerebellum"]), Rcb=cluster_at(rp, R.RU_POS["R cerebellum"])); PH["cerebellum"] = PH["Lcb"] | PH["Rcb"]
PN = list(PH); print("physiological regions, voxels:", {k: int(v.sum()) for k, v in PH.items()}, "| trials used per participant", M.iqr([int((~RG.F[s].nuis).sum()) for s in subs])); tp = RG.series([PH[k] for k in PN])
AMP = {(k, me, rem): dict(zip(subs, RG.each(lambda s: M.single_trials(RG.F[s], np.column_stack([TS[k, "BLOCK"][s], tp[s]]), "BLOCK", "a", "a", me, rem)))) for k in SETS for me in ("LSS", "LSA") for rem in (True, False)}
def ppi(k, me, rem, std, region):
    """(participants, 4 terms, 7 regions)"""
    return np.array([R.ppi(RG.F[s], AMP[k, me, rem][s][:, :7], AMP[k, me, rem][s][:, [7, 7 + PN.index(region)]], standard=std) for s in subs])
contrast = lambda b: b[:, 0] + b[:, 3] - b[:, 1] - b[:, 2]
PR = [(me, rem, std) for std in (False, True) for me in ("LSS", "LSA") for rem in (True, False)]; name = lambda q: f"{q[0]}, {'CPP, RU, reward removed' if q[1] else 'baseline removed only'}, amplitudes {'z-scored' if q[2] else 'as measured'}"; rows = []
for k in SETS:
    for q in PR:
        b = ppi(k, *q, "aPFC"); c = contrast(b).mean(1); p = M.signed_rank(c); m = np.median(c); ok = m > 0 and p < .05
        rows.append(dict(regions=k, reading=name(q), total=M.iqr(c), p=p, halved=m / 2, RUxaPFC=np.median(b[:, 3].mean(1)), p_RU=M.signed_rank(b[:, 3].mean(1)), CPPxaPFC=np.median(b[:, 1].mean(1)), p_CPP=M.signed_rank(b[:, 1].mean(1)), outcome="reproduced" if ok and min(abs(m - .031), abs(m / 2 - .031)) <= .0335 else "partially_reproduced" if ok else "not_reproduced"))
t = pd.DataFrame(rows); print(t.round(4).to_string(index=False)); PB = PR[0]; top, _ = R.best_reading(t[t.regions == "spheres"], name(PB)); print("paper: 0.031 [0.001, 0.068] p = 0.002; RU x aPFC 0.009 p = 0.043; CPP x aPFC -0.011 p = 0.002"); verdict("figs5-ppi-matched", top)''')
claim("figs5-ppi-other-ru-regions",'''
rows = []
for k in SETS:
    for q in PR:
        c = {n: contrast(ppi(k, *q, n)).mean(1) for n in ("aPFC", "parietal", "cerebellum", "Lcb", "Rcb")}
        rows.append(dict(regions=k, reading=name(q), **{n: np.median(v) for n, v in c.items() if n != "aPFC"}, **{"p_" + n: M.signed_rank(v) for n, v in c.items() if n != "aPFC"}, p_aPFC_vs_parietal=M.signed_rank(c["aPFC"] - c["parietal"])))
t = pd.DataFrame(rows); print(t.round(3).to_string(index=False)); a = t.iloc[0]; print("adopted reading:", a.regions + ",", a.reading, "| parietal p = %.3f, cerebellum p = %.3f (paper 0.184 and 0.067)" % (a.p_parietal, a.p_cerebellum)); print("rows in which both are above 0.05:", int(((t.p_parietal > .05) & (t.p_cerebellum > .05)).sum()), "of", len(t))
verdict("figs5-ppi-other-ru-regions", "reproduced" if a.p_parietal > .05 and a.p_cerebellum > .05 else "not_reproduced")''')
claim("figs5b-ppi-by-region",'''
rows = []
for k in SETS:
    for q in PR:
        c = contrast(ppi(k, *q, "aPFC")); m = np.median(c, 0); p = np.array([M.signed_rank(c[:, j]) for j in range(7)]); n = int(((m > 0) & (p < .05)).sum()); s = [R.NAMES[j] for j in range(7) if p[j] < .05 / 7]
        rows.append(dict(regions=k, reading=name(q), **dict(zip(R.NAMES, p)), n_sig=n, survive="; ".join(s), outcome="not_reproduced" if n < 4 else "reproduced" if s == ["R parietal"] else "partially_reproduced"))
t = pd.DataFrame(rows); print("signed-rank p of the contrast in each region\\n" + t.round(4).to_string(index=False)); print("paper: below 0.05 in all but DMFC (0.197) and PCC (0.304); only the right parietal region survives"); top, ad = R.best_reading(t[t.regions == "spheres"], name(PB)); print("reading", ad); verdict("figs5b-ppi-by-region", top)''')
claim("fig5b-individual-differences-normative",'''
rows = []
for (k, r), b in BET.items():
    c = FITS[r[0] + r[4] + "a" + r[5]][0]; y = (c.cpp + c.ru).to_numpy(); X = b[:, 0] + b[:, 1]; r2, F, p = regress(X, y); q = [stats.pearsonr(X[:, j], y) for j in range(7)]
    rows.append(dict(regions=k, reading=" ".join(r), r2=r2, F=F, p=p, **{n: v[0] for n, v in zip(R.NAMES, q)}, **{"p_" + n: v[1] for n, v in zip(R.NAMES, q)}, outcome="reproduced" if p < .05 and abs(r2 - .44) <= .044 else "partially_reproduced" if p < .05 else "not_reproduced"))
ND = pd.DataFrame(rows)
for k in SETS:
    t = ND[ND.regions == k]; print(k, "| r2", t.r2.min().round(3), "to", t.r2.max().round(3), "| F", t.F.min().round(2), "to", t.F.max().round(2), "| p", t.p.min().round(3), "to", t.p.max().round(3), "over", len(t), "readings")
print(ND[ND.reading == " ".join(RB)][["regions", "r2", "F", "p"]].round(3).to_string(index=False)); print("paper: r2 = 0.44, F = 2.74, p < 0.030"); top, ad5 = R.best_reading(ND[ND.regions == "spheres"], " ".join(RB)); print("adopted reading", ad5); verdict("fig5b-individual-differences-normative", top)''')
claim("fig5b-dmfc-correlation",'''
t = ND.copy(); pos = (t[R.NAMES] > 0).sum(1); sg = (t[["p_" + n for n in R.NAMES]] < .05 / 7); others = sg.drop(columns="p_DMFC").any(axis=1)
t["positive"] = pos; t["outcome"] = np.where((pos >= 5) & sg.p_DMFC & ((t.DMFC - .47).abs() <= .047) & ~others, "reproduced", np.where((pos >= 5) & sg.p_DMFC, "partially_reproduced", "not_reproduced"))
print(t[t.reading == " ".join(RB)][["regions", *R.NAMES, "p_DMFC", "positive"]].round(3).to_string(index=False))
for k in SETS: q = t[t.regions == k]; print(k, "| DMFC r", q.DMFC.min().round(3), "to", q.DMFC.max().round(3), "smallest p", q.p_DMFC.min().round(3), "| positive regions", q.positive.min(), "to", q.positive.max(), "| any region at 0.05/7:", bool(sg[t.regions == k].any().any()))
print("95% interval of r = 0.47 with n = 32:", np.tanh(np.arctanh(.47) + np.array([-1.96, 1.96]) / np.sqrt(29)).round(2)); verdict("fig5b-dmfc-correlation", R.best_reading(t[t.regions == "spheres"], " ".join(RB))[0])''')
claim("fig5c-individual-differences-reward",'''
rows = []
for (k, r), b in BET.items():
    for o3 in "ab":
        y = FITS[r[0] + r[4] + o3 + r[5]][0].reward.to_numpy(); r2, F, p = regress(b[:, 2], y); q = [stats.pearsonr(b[:, 2, j], y) for j in range(7)]
        rows.append(dict(regions=k, reading=" ".join(r), O3=o3, r2=r2, F=F, p=p, smallest_p=min(v[1] for v in q), positive=sum(v[0] > 0 for v in q)))
t = pd.DataFrame(rows); print(t[t.reading.isin([" ".join(RB), "a DG a a a a", "a GAM a a a a"])].round(4).to_string(index=False)); a = t[(t.regions == "spheres") & (t.reading == ad5) & (t.O3 == "a")].iloc[0]
for k in SETS: q = t[t.regions == k]; print(k, "| p of the F test", q.p.min().round(4), "to", q.p.max().round(3), "| above 0.05 in", int((q.p > .05).sum()), "of", len(q), "| smallest correlation p", q.smallest_p.min().round(4))
print("adopted reading", ad5, "r2 = %.3f F = %.2f p = %.3f, smallest correlation p %.3f (paper 0.40, 2.31, 0.060)" % (a.r2, a.F, a.p, a.smallest_p)); verdict("fig5c-individual-differences-reward", "reproduced" if a.p > .05 and a.smallest_p > .05 / 7 else "not_reproduced")''')
claim("fig6a-residual-clusters-not-model-factors",'''
full = G.clusters(np.where(kres > 0, kres, 0))[1]; lab = np.unique(full[(kres > 0) & A["DMFC"]]); CL6 = {"superior cluster": (full == lab[0])} if len(lab) else {}
CL6["inferior, 15 mm sphere at the highest t"] = R.sphere(G, G.xyz[ki], 15); ts = RG.series(list(CL6.values())); ps = []
for rr in [ad6]:
    b = roi_betas(ts, rr)
    for j, n in enumerate(CL6):
        for i, v in enumerate(("CPP", "RU", "reward")):
            p = M.signed_rank(b[:, i, j]); ps.append((n, v, np.median(b[:, i, j]), M.tmap(b[:, i, j]), p, stats.ttest_1samp(b[:, i, j], 0).pvalue, min(1, 6 * p)))
t = pd.DataFrame(ps, columns=["region", "factor", "median", "t", "p signed-rank", "p t-test", "signed-rank x6"]); print(t.round(4).to_string(index=False)); print("voxels", {n: int(w.sum()) for n, w in CL6.items()}, "| shared with corrected CPP, RU, reward maps", {n: [int((w & (K0[c] != 0)).sum()) for c in ("cpp", "ru", "rew")] for n, w in CL6.items()})
verdict("fig6a-residual-clusters-not-model-factors", "reproduced" if (t["p signed-rank"] > .05).all() else "not_reproduced")''')
claim("fig6b-residual-in-common-rois",'''
rows = []
for k in SETS:
    for o6 in "abc":
        b = BET[k, (ad6[0], ad6[1], o6, ad6[3], ad6[4], ad6[5])][:, 3]; m = np.median(b, 0)
        for te in ("signed-rank", "t-test"):
            p = np.array([M.signed_rank(b[:, j]) if te[0] == "s" else stats.ttest_1samp(b[:, j], 0).pvalue for j in range(7)]); s = [R.NAMES[j] for j in range(7) if p[j] < .05 / 7]; five = (m > 0).sum() >= 5
            rows.append(dict(regions=k, reading=f"O6{o6}, {te}", positive=int((m > 0).sum()), **dict(zip(R.NAMES, p)), survive="; ".join(s), outcome="reproduced" if five and s == ["L parietal"] else "partially_reproduced" if five and (not s or "L parietal" in s) else "not_reproduced"))
t = pd.DataFrame(rows); print("p of the residual coefficient in each region\\n" + t.round(4).to_string(index=False)); print("threshold 0.05/7 = 0.0071; paper: left parietal alone, corrected p = 0.030"); top, ad = R.best_reading(t[t.regions == "spheres"], "O6a, signed-rank"); print("reading", ad); verdict("fig6b-residual-in-common-rois", top)''')
claim("fig6c-dmfc-bold-model-fit",'''
def added(am, o=ad6[0] + ad6[4] + "a" + ad6[5]):
    """Nested comparison per participant and region: z-transformed F, and the coefficient of amplitude (z-scored) x delta."""
    Z, Bt = [], []
    for s in subs:
        x = d.loc[RG.index[s]]; r = M.rows(x, o[3]); D = M.design(r, o); v = pd.DataFrame(am[s], index=x.index).loc[r.index].to_numpy(); v = (v - v.mean(0)) / v.std(0, ddof=1)
        q = [M.nested_z(D, v[:, j] * r.delta.to_numpy(), r["update"].to_numpy()) for j in range(v.shape[1])]; Z.append([i[0] for i in q]); Bt.append([i[1] for i in q])
    return np.array(Z), np.array(Bt)
LOO, rows = {}, []
for o6 in "abc":
    Zr = resm[:, M.RES_READINGS.index((ad6[0], ad6[1], o6, ad6[3], ad6[4], ad6[5]))]; pk = {}
    for j, s in enumerate(subs):
        t_ = M.tmap(np.delete(Zr, j, 0)); pk[s] = [G.xyz[np.flatnonzero(m)[t_[m].argmax()]] for m in (inf, sup)]
    if o6 == "a": print("left-out peaks, inferior:", pd.Series([str(v[0].astype(int).tolist()) for v in pk.values()]).value_counts().to_dict(), "\\n                superior:", pd.Series([str(v[1].astype(int).tolist()) for v in pk.values()]).value_counts().to_dict())
    ts = RG.series(lambda s: [R.sphere(G, p, 15) for p in pk[s]])
    for me in ("LSS", "LSA"):
        z, bt = added(dict(zip(subs, RG.each(lambda s: M.single_trials(RG.F[s], ts[s], ad6[1], ad6[0], ad6[3], me))))); m = np.median(z, 0); p = [M.signed_rank(z[:, j]) for j in (0, 1)]; LOO[f"O6{o6}, {me}"] = bt; pat = p[0] < .05 and m[0] > 0 and p[1] >= .05
        rows.append(dict(reading=f"O6{o6}, {me}", z_inferior=m[0], p_inferior=p[0], z_superior=m[1], p_superior=p[1], outcome="reproduced" if pat and abs(m[0] - .68) <= .068 and abs(m[1] - .34) <= .034 else "partially_reproduced" if pat else "not_reproduced"))
t = pd.DataFrame(rows); print(t.round(4).to_string(index=False)); print("paper: inferior 0.68, p = 0.002; superior 0.34, p = 0.096"); top, ad = R.best_reading(t, "O6a, LSS"); print("reading", ad); verdict("fig6c-dmfc-bold-model-fit", top)''')
claim("fig6c-dmfc-bold-coefficients",'''
rows = []
for k, b in LOO.items():
    p = [M.signed_rank(b[:, j]) for j in (0, 1)]; m = np.median(b, 0); n = sum(q < .05 and v > 0 for q, v in zip(p, m)); rows.append(dict(reading=k, inferior=M.iqr(b[:, 0]), p_inferior=p[0], superior=M.iqr(b[:, 1]), p_superior=p[1], outcome=["not_reproduced", "partially_reproduced", "reproduced"][n]))
t = pd.DataFrame(rows); print("coefficient of amplitude (z-scored) x delta\\n" + t.round(4).to_string(index=False)); top, ad = R.best_reading(t, "O6a, LSS"); print("reading", ad); verdict("fig6c-dmfc-bold-coefficients", top)''')
claim("common-rois-bold-model-fit",'''
CM, rows = {}, []
for k in SETS:
    for me in ("LSS", "LSA"):
        z, bt = added({s: v[:, :7] for s, v in AMP[k, me, True].items()}); CM[k, me] = bt; m = np.median(z, 0); p = np.array([M.signed_rank(z[:, j]) for j in range(7)]); s = p < .05; lat = R.NAMES.index("R lat. PFC")
        for what, v in (("median z", m), ("p", p)): print(f"{k:8s} {me} {what:9s}", dict(zip(R.NAMES, v.round(3).tolist())))
        rows.append(dict(regions=k, reading=me, above=int((m > .297).sum()), significant=int(s.sum()), outcome="reproduced" if (m > .297).all() and np.delete(s, lat).all() else "partially_reproduced" if (m > 0).all() and s.sum() >= 4 else "not_reproduced"))
t = pd.DataFrame(rows); print(t.to_string(index=False)); verdict("common-rois-bold-model-fit", R.best_reading(t[t.regions == "spheres"], "LSS")[0])''')
claim("common-rois-bold-coefficients",'''
rows = []
for (k, me), b in CM.items():
    m = np.median(b, 0); p = np.array([M.signed_rank(b[:, j]) for j in range(7)]); s = {R.NAMES[j] for j in range(7) if p[j] < .05}; three = {"R parietal", "L parietal", "PCC"}
    for what, v in (("median", m), ("p", p)): print(f"{k:8s} {me} {what:7s}", dict(zip(R.NAMES, v.round(4).tolist())))
    rows.append(dict(regions=k, reading=me, positive=int((m > 0).sum()), significant="; ".join(sorted(s)), outcome="not_reproduced" if not (m > 0).all() else "reproduced" if s == three else "partially_reproduced" if s & three else "not_reproduced"))
t = pd.DataFrame(rows); print(t.to_string(index=False)); verdict("common-rois-bold-coefficients", R.best_reading(t[t.regions == "spheres"], "LSS")[0])''')
claim("figs4-common-rois-beyond-error-size",'''
rows = []
for k, hh, pe, nu in itertools.product(SETS, M.HRF, "ab", ("i", "ii")):
    def one(s):
        f = RG.F[s]; x = f.x; a = np.abs(x.delta if pe == "a" else x.X - x.belief_a).to_numpy(); lr = (x.cpp_a + x.ru_a * (1 - x.cpp_a)).to_numpy(); lo = M.ols(np.column_stack([np.ones(len(a)), a]), lr)[1]
        extra = [x.X, M.residual_reading(FITS[BASE][1][RG.index[s]].to_numpy(), x.delta, "a")] if nu == "ii" else []
        return M.roi_glm(f, TS[k, hh][s], [a, lo] + extra, hh, "a")[:2]
    b = np.array(RG.each(one)); m = np.median(b, 0)
    for te in ("signed-rank", "t-test"):
        p = 7 * np.array([[M.signed_rank(b[:, i, j]) if te[0] == "s" else stats.ttest_1samp(b[:, i, j], 0).pvalue for j in range(7)] for i in (0, 1)]); both = ((m > 0) & (p < .05)).all(0); strong = ((m > 0) & (p < .01)).all(0)
        rows.append(dict(regions=k, reading=f"{hh} {pe} {nu} {te}", positive=int((m > 0).sum()), both_05=int(both.sum()), both_01=int(strong.sum()), fails_05="; ".join(f"{R.NAMES[j]} ({'error' if p[0, j] >= .05 else ''}{'+' if p[0, j] >= .05 and p[1, j] >= .05 else ''}{'rate' if p[1, j] >= .05 else ''})" for j in range(7) if not both[j]), outcome="reproduced" if strong.all() else "partially_reproduced" if both.sum() >= 4 else "not_reproduced"))
t = pd.DataFrame(rows); print(t.to_string(index=False)); print("positive: of 14 medians; both_05, both_01: regions with both terms at Bonferroni-corrected p < 0.05 and < 0.01"); verdict("figs4-common-rois-beyond-error-size", R.best_reading(t[t.regions == "spheres"], "BLOCK a i signed-rank")[0])''')
md(SUMMARY)
code('''
print(pd.Series(OUT, name="outcome").to_string()); print(pd.Series(OUT).value_counts().to_dict()); print("total run time %.1f min" % ((time.time() - T0) / 60))
''')
nb=nbf.v4.new_notebook(cells=cells,metadata={"kernelspec":{"name":"python3","display_name":"Python 3","language":"python"},"language_info":{"name":"python"}})
for i,c in enumerate(nb.cells): c["id"]=f"c{i:03d}"
if sys.argv[1]=="dev":
    for c in nb.cells:
        if "PREP" in c.metadata.get("tags",[]): c.source='mask0 = prep.on_grid(tm["mask"], tm["affine"]) > 0\nimport pickle\nP={s: pickle.load(open(f"/tmp/claude-1001/w/cache/{s}.pkl","rb")) for s in subs}'
    nbf.write(nb,"dev.ipynb")
else:
    for c in nb.cells:
        if c.metadata.get("tags")==["PREP"]: c.metadata["tags"]=["preprocess"]
    nbf.write(nb,RT+"/entries/mcguire-2014/reproduce_mcguire_2014.ipynb")
E
cat > text.py <<'E'
from collections import defaultdict
HEADER="# x"; FIND_INTRO=BEH_INTRO=PREP_INTRO=CLOCK_INTRO=GLM_INTRO=MAP_INTRO=ROI_INTRO="x"; SUMMARY="## Summary"
RES=defaultdict(lambda:("tbd","tbd"))
E
uv pip install -q --python v/bin/python nbconvert ipykernel; v/bin/python build.py dev && cp entries/mcguire-2014/*.py . ; time v/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3000 --output dev_out.ipynb dev.ipynb 2>&1 | tail -n 15; date -u
```

```
[NbConvertApp] Converting notebook dev.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 978568 bytes to dev_out.ipynb

real	22m38.808s
user	87m40.941s
sys	0m8.065s
Fri Jan  1 01:48:55 UTC 2027
Shell cwd was reset to
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user's (single) message made me the **author of a reproduction attempt** in the reproduction registry (repo ` branch `attempt/mcguire-2014`). Essentials, kept close to verbatim:

- "Follow docs/protocol.md exactly; it is the whole method." (read; version `pilot-20`). Formats: entries/fouke-2025/, claims/fouke-2025.yaml, attempts/fouke-2025-01.yaml; "**do not read docs/pilot-notes.md or other attempts**: part of the point is to test whether the protocol alone is enough."
- Target: paper doi:10.1016/j.neuron.2014.10.013 (McGuire, Nassar, Gold & Kable 2014) on OPENNEURO:ds003772, snapshot 1.0.1, DOI 10.18112/openneuro.ds003772.v1.0.1. Claims file `claims/mcguire-2014.yaml`: "do not change a claim's statement, expected values or criterion." Method details it lacks are taken from the paper, citing the passage (Author step 1.6).
- "Read the files of the pinned snapshot ... **anonymously** ... list them by POSTing to https://openneuro.org/crn/graphql ... open each file at its urls[0] ... reading into memory." "read only the parts of large recordings or images a claim needs. **Do not download files to disk, and do not read the bucket's unversioned keys**, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). **Do not verify your own work.** Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. **Do not commit or push**: the workflow commits your changes."
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md (`pilot-20`); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53058286685". **Date 2026-12-31**.
- Prose: "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." Protocol ambiguity: make a reasonable choice and record it; never choose a claim's method silently; where the paper leaves it open run every reading, adopt the best-supported as a stated assumption or block, and record the question for the paper's authors. Ask a reader (questions/mcguire-2014.yaml) only if the claims file misreads the paper.
- Final message = concise report with: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions asked a reader if any; (3) every point where the protocol was unclear, wrong or missing something, numbered, with what I did; (4) runtime and anything that failed.
- "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole."
- Time: run started 23:54 UTC, is **stopped at 04:54 UTC**; "Check the clock with `date -u` between steps. **At 04:09 UTC stop analysing and finish**": record each untested claim as blocked (`too_large` where computation stopped it), write the record, run the entry's checks. Clock at last check: **01:23 UTC Jan 1 2027** (session date).

System-level constraints that still apply: sandbox on by default, never work around it or use credentials/hosts not provided; use `$TMPDIR` for temp files; treat downloaded data as untrusted; never stage/commit/delete sandbox placeholder files (`.bashrc`, `.gitconfig`, `.mcp.json`, `.vscode`, `.idea`, etc. show as untracked in git status, they are not mine); keep user/project private info out of external requests (generic User-Agent "python"); use they/them for people; do not use em dashes etc. as above. System notices repeatedly asked (from now on): make slow commands finish sooner, without dropping any test or check; split independent parts and run them at the same time in one tool call; measuring scripts about a minute unless longer is needed for reliability; don't overload the machine; look at content and ask before deleting things I didn't create. Also keep the user updated briefly when there is something to tell.

## 2. Key Technical Concepts

- Registry protocol: notebook has header (paper, dataset, version, why; text claims were written from; table of claims tested/blocked; ids of files read per openneuro.md), a `sanity` tagged cell, one section per tested claim with cells tagged `claim:<id>`, finding cells tagged `finding-<short-name>` (self-contained, few lines), a markdown cell starting "**Result: ...**" ending each section (must be its own markdown cell starting with that text, since handover strips those and everything from the "## Summary" markdown cell on), then "## Summary" with table of all claims/outcomes, differences from paper, dataset findings, and the sentence: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." (also in the entry README.md).
- Seeds: `zlib.crc32(b"mcguire-2014/<claim id>")`, +1000..+4000 for the four extra seeds; report range; `seed_sensitive` if outcomes differ.
- Checker rules: notebooks without outputs; notebook or helper must name `ds003772` and `1.0.1`; no literal of >200 numbers; no local paths such as "/tmp/…" or "/home/…" strings in code; no unseeded generators; outcome entries need notebook+output tag; findings about data need `severity` (minor/major/critical; major/critical need notebook+output), `about` for kinds `other`/`selection_undocumented`; every claim gets an outcome; blocked needs `blocked_by` and notes; `assumed: true` needs deviations.
- Notebook must be <60 min in my run (nbconvert, cell timeout 3600 s); 16 GB memory, 4 CPUs.
- Readings O1 to O9 (claims header); M1 to M9 methods.

## 3. Files and Code Sections

**Created by me in `entries/mcguire-2014/`** (no other repo files changed; nothing committed):
- `prep.py` (done, working): loading + preprocessing. `snapshot_files()`, `fetch`, `nifti`, `template_file(name)` (TemplateFlow tpl-MNI152NLin6Asym res-02 from S3; md5s in `TEMPLATE_MD5`: T1w b28139dd120e83da003d717b5ef51f42, desc-brain_T1w 6071a87fd702e99ffc0347b0b1a1f796, desc-brain_mask 0bb024a75b8529860417c57ea806a0e2), `on_grid`, `Aligner`, `slice_time`, `despike`, `fieldmap_shift`, `tissue`, `bbr`, `participant(sub, files, tmpl, mask, align_only=False)` -> dict(sub, Y=[4 float16 arrays (226, 67676)], motion (4,226,6), mean, good, log), `templates(files)` (fmap_sign=-1). Env: threads=1, ANTS_RANDOM_SEED=1. The docstring lists software substitutions (FSL/AFNI not installable from PyPI). TEMPLATE comment says "S3 object versions found with `template_file`": templateflow URLs are unversioned; record md5s.
- `model.py` (done, tested): `load_events`, `normative`, `add_model` (columns belief_/cpp_/ru_{a,b}[_0.05,_0.2], err, invalid, skip_row, update, delta, trial, n), `BEH_READINGS` (16, O1O2O3O4), `rows`, `design`, `ols`, `fit_behaviour(d,o)`->(coef DataFrame intercept,fixed,cpp,ru,reward,edge,r2; residual Series), `signed_rank`, `iqr`, `nested_z`, `HRF` {BLOCK,GAM,DG}, `First`, `residual_reading`, `MAP_READINGS` (36: O1,HRF,O6,O9), `RES_READINGS` (144: + O2,O4), `first_level(x,motion,resid,Y)`->(36,3,vox),(144,vox), `roi_glm`, `single_trials(f,y,h,o1,o9,method,remove)`, `_max_mass`, `tmap`, `Group` (signs,label,corrected,conjunction,near,clusters). Cluster-defining t = one-sided p<.001; null = largest mass of either sign.
- `regions.py` (done, run): peaks dicts (CPP_POS, CPP_NEG, RU_POS, RU_NEG, REW_POS, COMMON, COMMON_NEG), `seed(claim,k)`, `RANK`, `atlases(G)`, `sphere`, judges (`judge_fig3_cpp/ru/rew`, `judge_cpp_pos/neg`, `judge_ru_pos/neg`, `judge_rew`, `judge_three`, `judge_three_neg`, `judge_residual(G,A,k)`), `conj(G,K,name)`, `corrected_maps`, `run_maps(G,A,main,claim,need,judge,base)` (36 readings under claim seed; 4 extra seeds and two-sided threshold for the three HRFs with O1a,O6a,O9a after my sed edit; that edited version has not been re-run), `peak_table`, `Regions(d,Y,motion,G)` with `.each`, `.series(masks)`, `.F[s]`, `.index[s]`, `best_reading`, `ppi(f,target,physio,o1,standard)` (returns CPPxCPPreg, CPPxRUreg, RUxCPPreg, RUxRUreg), `tents`.

**Still to create**: `entry.yaml`, `requirements.in` (numpy, scipy, pandas, nibabel, numba, antspyx, scikit-image, matplotlib), `README.md`, notebook (e.g. `reproduce_mcguire_2014.ipynb`), `attempts/mcguire-2014-01.yaml`, then lock/all/handover. entry.yaml format: schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks [{path,title,runtime_minutes}], helpers [prep.py, model.py, regions.py], related [{id: openneuro:ds003772/1.0.1, relation: uses_data},{id: doi:10.1016/j.neuron.2014.10.013, relation: reproduces}]. Attempt format: schema_version 3, id mcguire-2014-01, datasets [{archive: openneuro, id: ds003772, version: 1.0.1, doi, relation: primary}], paper, date, entry, provenance{kind,accountable{name},agent{harness,model,protocol},runner{platform,url}}, inputs[{what,source}], outcomes, findings. No papers/author-notes for this paper. questions/ has no mcguire file (none needed so far).

**Dev files in `$TMPDIR/w` (= /tmp/claude-1001/w)**: venv `v/bin/python`; `cache/<sub>.pkl` (all 32 preprocessed with final prep.py; 3.7 GB), `d.pkl`, `R.pkl` (behaviour fits by reading), `main.npy` (32,36,3,65667), `res.npy` (32,144,65667), `gm.npy`, `good.npy`, `motion.pkl`, `meanimg.npy`, `T.pkl`, `files.json`, `ev.pkl`; scripts batch.py, g1–g5.py, r1–r3.py, ut.py, clk.py (reusable code for notebook cells). Planned: a build script there writing the ipynb from a cell list, with a dev harness that replaces the preprocessing cell by the cache load.

## 4. Errors and fixes

- ANTsPy API names: `from_nibabel_nifti`/`to_nibabel_nifti`; `random_seed` not in signature -> env ANTS_RANDOM_SEED=1, `aff_random_sampling_rate=1.0`, `singleprecision=False`; then identical t1b hash and BBR across two fp878 runs.
- First alignment was wrong (atropos WM segmentation nearly empty, MI start unstable; fp878 rotated 17 deg). Found by viewing overlays; replaced by own clipped k-means `tissue()` and BBR started from scanner coordinates. All 32 re-run.
- Fieldmap sign was +1, changed to -1 on evidence (local displacement slope -0.51 to -0.72 in 4 participants; BBR cost lower with -1 in 32 of 32; magnitude correlation higher for -1 than +1 in 31 of 32, tq315 the exception).
- add_model had a faulty `invalid` line, removed by sed.
- beh.py/first scripts had minor crashes, irrelevant. `tail -8 a b` unsupported here.

## 5. Checks run and results

- Unit tests (ut.py): first_level equals direct OLS; LSS equals direct fit; max cluster mass equals brute force (diff 2e-6); 5000 perms about 0.2 s; family-wise false positives on smooth noise 5 of 40 at 500 perms (expected 2; slightly high, could be rechecked with more simulations).
- Prep: about 150 s/participant with 4 in parallel, 10.5 min per 16, **about 21 min for all 32**; 1.9 GB per worker. Final BBR cost 0.266 to 0.486; bbr_move mostly <2 mm, id926 4.4 mm; dt1017 repositioned between runs (range 14.6 mm); group mask 65667 of 67676 voxels.
- Clock check (clk.py, shifts -4 to 4 s, DG HRF): ventral striatum reward t peaks at 0 to 0.5 s (4.5), calcarine main-effect R2 peaks near -1.25 s, calcarine CPP t near -1 s; consistent with a shared clock within about 1 s.
- Headers: all 128 BOLD 64x64x44x226, TR 2.5; paper says 42 slices; JSON lists 44 slice times. Onset = bag drop (first onset 3.2 to 3.4 s, duration 1.6).
- Events: 15358 trials, 32 participants x 4 runs; 119 trials in bd484 run 1 (starts 4.24 s) and bh2044 run 3 (one gap 6.05 s). Noise order: 15 (25,10,25,10), 15 (10,25,10,25), one (25,25,10,10), one (25,25,10,25) which do not alternate (identify which, check X-mu SD there; per-run SD overall 9.76 and 23.7). isChangeTrial is 0 on every first trial; 3 change trials with unchanged state. qb2027 has shorter trial spacing (last onset 521 s versus about 552). No column for home-position collection; no follow-up/eye-tracking data; events.json does not describe onset/duration/trial_type; coin colour assignment not given. participants.tsv 32 (verify 17 f, mean 22.4). Snapshots 1.0.0 and 1.0.1 (1.0.1 only updates references).

**Behaviour (reading aaaa; all 16 similar):** intercept .305 p .005; fixed .393 p 2e-8; CPP .529 p 5e-10; RU .310 p 1e-6; reward .021 p 6e-4; edge 1.828 p 5e-8 (O2b 1.43); r2 .969; r2(CPP,RU) .653, r .81. -> fig2c x4, regression-fit, bias-and-edge, cpp-ru-correlated look **reproduced**. figs1a: all .519, CP .925, other .482, diff .398, p 9e-10 -> reproduced. motor r .014 to .018 -> reproduced. Hazard: CPP .996/.992, RU .982/.974 (<.975) -> partially (3 of 4). Invalid trials by the error rule only: 20 participants at 0, max 7.5% (pv536) versus paper 18 and 10.2% -> **blocked, data_missing** (home-position collection not recorded), give partial numbers. Predicted BOLD corr: BLOCK .107 [.080,.134], DG .082, GAM .022 (paper .10 [.08,.13]) -> reproduced; this supports BLOCK, so **base reading = (O1a, BLOCK, O6a, O9a), O2a, O3a, O4a**. Not yet run: behavior-variants-equivalent, figs1a-learning-rate-decays, figs1b-noise-sensitivity (32 readings).

**Map claims (36 readings, 5 seeds all same outcome):** fig3-cpp reproduced (24 of 36; others lack left insula); fig3-ru partially (insulae bilateral and mostly DMFC missing); fig3-reward partially (VS and parietal yes, DMFC and bilateral insula no); fig4a-pos reproduced (36/36); fig4a-neg reproduced (36/36); fig4b-pos reproduced (23/36, base BLOCK yes; 11 DG not); fig4b-neg partially (PCC missing, 36/36); fig4e reproduced (36/36); fig5a three-way **not reproduced** (only R and L parietal, plus R insula in 8 readings; DMFC never; also with two-sided threshold or 7.3 mm effective smoothness emulating FSL trilinear); uncorrected minimum-t peaks sit at the printed peaks: BLOCK DMFC 3.76, L insula 3.91, R insula 4.44, PCC 3.13, IFJ 3.09; fig5a-negative reproduced.
**fig6a residual:** with O4a and O6a: superior DMFC cluster at (6,21,63), t 5.45, 80 voxels, corrected p about .03 to .044 (near threshold, check seeds), plus posterior cingulate/white matter cluster; no inferior cluster (subthreshold peaks (6,42,9) t 3.81, (3,33,21) 3.73); nothing with O4b or O6b; -> partially_reproduced.
**Region level** (ROIs: 33-voxel spheres at Table 2 peaks = S adopted assumption because the conjunction gives only 2 to 3 clusters; C = voxels within 15 mm with all three t > p<.01 as variant): fig5b r2 .265 p .32 (range .21 to .37, never p<.05) -> not reproduced; DMFC r .22 (range .21 to .37), none significant -> not reproduced; fig5c reward r2 .357 p .113 base BLOCK (GAM .018, DG .016), no single r significant, 7 of 7 positive -> reproduced at the base reading, variants differ (assumed/fragile); fig6b residual: 6 of 7 medians positive, none <.05/7 with S (L parietal .014), with C-BLOCK L parietal .004 and PCC .006 -> partially; S4: both terms corrected p<.05 in at least 4 ROIs (BLOCK a/i: R par, L par, R ins, L ins), DMFC LR term and IFJ/PCC error term fail -> partially; fig4cd: peaks 5.0 s and 10.0 s for both printed and computed peaks -> reproduced; PPI (BLOCK; occipital cluster 2361 vox, aPFC 25, parietal 588, cerebellum 674 and 438): LSS regressed std .039 p .0026, unscaled percent .017 p .0093 -> reproduced; other regions parietal p .26, cerebellum both .084 (pct)/.074 (std) -> reproduced (absence; right cerebellum alone .029; LSA raw pct cerebellum .036); by region: std 3 of 7 p<.05, pct LSS regressed p [.000,.224,.21,.010,.011,.05,.144] (check whether IFJ <.05; 4 of 7 with only R parietal below .05/7 would be reproduced; borderline). Literal reading adopts unscaled target since only PPI inputs are said to be z-scored; std as variant. common-rois model fit: LSS z medians [.02,.67,.95,.61,1.24,.56,.44], 4 ROIs p<.05 -> partially; coefficients: LSS all medians positive, L parietal .002, PCC <.001 -> partially. fig6c model fit (LOO 15 mm spheres; inferior = paracingulate/anterior cingulate labels, superior = other DMFC labels, |x|<=15 only for SFG): LSS inferior z .42 p .036, superior .04 p .197; LSA 1.23 p<.001, .54 p .071 -> partially; coefficients: LSS superior p .036, inferior .254 -> partially. Not yet run: fig6a-residual-clusters-not-model-factors (superior cluster, plus sphere at the inferior subthreshold peak as assumption; signed-rank, t and Bonferroni variants), O6b/c for LOO.
Blocked data_missing: figs3-followup-behavior, figs4-saccades-track-error-size.

## 6. All user messages

- The one task message described in section 1 (author role for mcguire-2014 with protocol, target, data access, provenance, prose, final report and time rules). Everything else in user turns was system reminders/tool notices (incl. the speed notices above), plus this summary request.

## 7. Pending Tasks

1. Write the notebook (all sections, findings cells, sanity cell, Result cells, Summary), entry.yaml, requirements.in, README.md.
2. Run the not-yet-run analyses; verify numbers in the executed notebook.
3. `python tools/entry.py lock entries/mcguire-2014`, then `all` (needs pyyaml/jsonschema/nbformat; installed in `$TMPDIR/w/v`, system python may lack them), expected about 30 to 35 min; confirm conclusions against `executed/mcguire-2014/`.
4. Write `attempts/mcguire-2014-01.yaml` (one outcome for each claim in the claims file, including blocked; findings with severity; inputs TemplateFlow template and Harvard-Oxford atlases with md5), `methods_unavailable` findings asking the authors: HRF, edge-term equation, O1 start, residual form/sign, single-trial estimator, PPI scaling, ROI averaging; candidate data findings: home-position missing (major), follow-up session missing, 44 vs 42 slices, non-alternating run order in two participants, two 119-trial runs, undocumented onset/trial_type.
5. Re-run `check`, then `handover entries/mcguire-2014`. Do not commit/push. Final report.

## 8. Current Work

I had just finished developing all region-level claims (r3.py) and checked tools/entry.py conventions (strip_conclusions, patterns) and the attempt/entry schemas, in order to write the notebook. Design decided: notebook preprocesses 32 participants with `multiprocessing.get_context("spawn").Pool(4, maxtasksperchild=1)` calling prep.participant (suppress ANTs "Warning: NIftI" output), keeps Y float16 on the group mask in memory (about 4 GB), runs first_level in threads, then run_maps per claim (base ("a","BLOCK","a","a")), region analyses, FIR, PPI, LOO; estimated 21 min prep + about 6 min maps + 2 min others.

## 9. Optional Next Step

Write the build script in `$TMPDIR/w` that generates the notebook cells (claim statement/quote pulled from the claims YAML at build time), run it in the dev harness with the cached data, fill in Result conclusions, then lock and run. My last statement of the task: "I have what I need to write the notebook. First I'll check the tool's conventions for conclusions and the record schema."; that check is done, so writing the notebook is next, watching the 04:09 UTC stop.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3b09897-7edb-483a-b3a8-d54768a9ccee.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The whole notebook ran in 22.6 min without preprocessing, and about 21 min more with it. That fits the 60 min limit but is tight, so next I'll check the outputs and the slow cells.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > show.py <<'E'
import nbformat,sys,datetime as D
nb=nbformat.read(sys.argv[1],4); a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb.cells):
    if c.cell_type!="code" or not a<=i<b: continue
    e=c.metadata.get("execution",{}); t=""
    try: f=lambda k:D.datetime.fromisoformat(e[k].replace("Z","+00:00")); t="%.0fs"%(f("shell.execute_reply")-f("iopub.execute_input")).total_seconds()
    except Exception: pass
    print(f"=== {i} {c.metadata.get('tags')} {t}")
    for o in c.outputs:
        if o.output_type=="stream": print(o.text.rstrip())
        elif o.output_type=="error": print("ERROR",o.ename,o.evalue)
        elif "text/plain" in o.get("data",{}): print("[",o.data["text/plain"][:60],"]")
E
v/bin/python show.py dev_out.ipynb 0 400 > dev.txt; grep "^===" dev.txt; wc dev.txt
```

```
=== 2 None 1s
=== 3 ['sanity'] 4s
=== 5 ['finding-home-position'] 0s
=== 6 ['finding-noise-order'] 0s
=== 7 ['finding-missing-trials'] 0s
=== 8 ['finding-slices'] 6s
=== 10 None 0s
=== 12 ['claim:fig2c-cpp-learning'] 0s
=== 15 ['claim:fig2c-ru-learning'] 0s
=== 18 ['claim:fig2c-fixed-learning-rate'] 0s
=== 21 ['claim:fig2c-reward-learning'] 0s
=== 24 ['claim:behavior-regression-fit'] 0s
=== 27 ['claim:behavior-bias-and-edge'] 0s
=== 30 ['claim:behavior-variants-equivalent'] 2s
=== 33 ['claim:figs1a-trialwise-learning-rate'] 0s
=== 36 ['claim:figs1a-learning-rate-decays'] 0s
=== 39 ['claim:figs1b-noise-sensitivity'] 1s
=== 42 ['claim:behavior-cpp-ru-correlated'] 0s
=== 45 ['claim:motor-amplitude-decoupled'] 0s
=== 48 ['claim:hazard-rate-robust'] 0s
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python show.py dev_out.ipynb 0 48 | cut -c1-420
```

```
=== 2 None 1s
=== 3 ['sanity'] 4s
ds003772 1.0.1: 491 files, 6.88 GB; files read have the ids in the listing, for example
   participants.tsv 02f80e26aa98c88a9641f6f60fd94520d3802695
   sub-bb914/func/sub-bb914_task-changepoint_run-1_events.tsv ab9deaecd25e6d98b40236d8a24eb498dd674b54
   sub-bb914/func/sub-bb914_task-changepoint_run-1_bold.nii.gz MD5E-s49346670--ff74e0e8a6ffd8c08ec13a15a6fb8b86.nii.gz
participants 32, female 17, age mean 22.4 SD 3.0 range 18-30 (paper: 32, 17, 22.4, 3.0, 18-30)
runs 128 | trials 15358 | trials per run {120: 126, 119: 2}
       onset  duration  noise  rew   cp      mu       X       B   delta  update
min     3.21       1.6  10.00  0.0  0.0    0.00    0.00    0.00 -281.97 -274.34
50%   275.70       1.6  25.00  0.0  0.0  148.00  147.00  148.82   -0.92    0.00
mean  277.17       1.6  17.62  0.5  0.1  148.51  148.42  149.68   -1.26   -0.15
max   560.27       1.6  25.00  1.0  1.0  300.00  300.00  300.00  278.58  288.16
first onset 3.2101 to 4.2449 s: the 3 s placing period comes before it, so onset is the bag drop; median trial spacing 4.615 s (paper 4.6)
SD of outcome around state, pooled: low noise 9.78 (10), high noise 23.89 (25)
per run, low 8.6 to 11.3 | high 19.5 to 27.1 : every noise label agrees with its data
state changes without isChangeTrial: 0 | isChangeTrial without a change of state: 3 (the new state can equal the old)
change points per trial 0.096 (paper's H 0.1); fewest trials between change points: 3
positive outcomes 0.499 of trials; correlation of reward with |delta| 0.004
runs with the same outcome sequence: 0 | with the same predictions: 0
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python show.py dev_out.ipynb 48 88 | cut -c1-330
```

```
=== 48 ['claim:hazard-rate-robust'] 0s
reading  cpp H=0.05  cpp H=0.2  ru H=0.05  ru H=0.2              outcome
    O1a      0.9961     0.9916     0.9824    0.9743 partially_reproduced
    O1b      0.9955     0.9914     0.9824    0.9740 partially_reproduced
--> hazard-rate-robust: partially_reproduced
=== 51 ['PREP'] 1s
=== 52 None 3s
        t1_template_r  bbr_scanner  bbr_final  bbr_opposite_sign  moved_mm  largest_step_mm  range_mm  spikes  in_mask
bb914           0.816        0.390      0.381              0.414       0.4             0.27      1.14  0.0200   0.9970
bd484           0.834        0.444      0.378              0.426       0.8             0.26      1.58  0.0169   0.9982
bh2044          0.821        0.351      0.335              0.398       0.8             0.23      1.22  0.0164   0.9975
bi933           0.784        0.381      0.344              0.372       0.8             0.41      1.30  0.0171   0.9984
bn968           0.824        0.408      0.363              0.414       0.9             0.37      1.38  0.0172   0.9979
cc528           0.820        0.436      0.416              0.446       0.6             0.42      1.93  0.0186   0.9967
cs928           0.823        0.421      0.313              0.387       0.8             1.75      3.75  0.0706   0.9880
dt1017          0.807        0.500      0.424              0.457       0.8             0.84     14.60  0.0385   0.9959
ee924           0.811        0.338      0.301              0.355       0.9             0.33      1.53  0.0184   0.9991
fd967           0.827        0.557      0.415              0.446       1.5             0.20      1.03  0.0202   0.9957
ff2134          0.797        0.453      0.362              0.437       0.9             0.27      1.73  0.0196   0.9967
fp878           0.811        0.527      0.452              0.459       1.1             0.53      2.90  0.0212   0.9989
[... 213 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python show.py dev_out.ipynb 88 100 | cut -c1-330
```

```
=== 90 ['claim:fig5a-three-way-conjunction'] 135s
readings (O1 HRF O6 O9) by what they find, n = number of the 36 readings
       outcome R parietal L parietal R insula DMFC L insula R lat. PFC PCC  n
not_reproduced        yes        yes        -    -        -          -   - 28
not_reproduced        yes        yes      yes    -        -          -   -  8
outcome counts: {'not_reproduced': 36}
base reading a BLOCK a a -> not_reproduced
best outcome: not_reproduced | adopted reading: a BLOCK a a
best outcome over the 3 readings with O1a, O6a and O9a, five seeds: ['not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
the same readings with a two-sided cluster-defining p < 0.001: {'not_reproduced': 3}
    region           peak  t_cpp  t_ru  t_rew  surviving_within_15mm  nearest_mm  top_t
R parietal  (33, -69, 30)   4.07  4.50   4.01                     65         0.0   4.58
L parietal (-30, -93, 15)   2.89  4.94   2.93                     57         3.0   4.68
  R insula    (33, 21, 6)   5.04  5.47   3.83                      0        89.5    NaN
      DMFC    (3, 18, 51)   5.48  3.88   3.09                      0        84.7    NaN
  L insula   (-30, 18, 6)   4.12  4.01   3.91                      0        89.5    NaN
R lat. PFC   (48, 12, 33)   3.46  3.52   2.73                      0        77.4    NaN
       PCC   (3, -27, 27)   3.68  2.91   2.80                      0        45.8    NaN
--> fig5a-three-way-conjunction: not_reproduced
without cluster correction: the voxel within 15 mm of each printed peak with the highest minimum t, and which corrected maps have a voxel there
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python show.py dev_out.ipynb 100 150 | cut -c1-400
```

```
=== 101 ['claim:figs5-ppi-matched'] 15s
physiological regions, voxels: {'occipital': 2361, 'aPFC': 25, 'parietal': 588, 'Lcb': 674, 'Rcb': 438, 'cerebellum': 1112} | trials used per participant 472.000 [469.500, 472.000]
regions                                              reading                 total      p  halved  RUxaPFC   p_RU  CPPxaPFC  p_CPP        outcome
spheres LSS, CPP, RU, reward removed, amplitudes as measured  0.017 [0.007, 0.027] 0.0093  0.0083   0.0044 0.0228   -0.0041 0.2100     reproduced
spheres   LSS, baseline removed only, amplitudes as measured  0.020 [0.007, 0.029] 0.0054  0.0102   0.0074 0.0073   -0.0036 0.2618     reproduced
spheres LSA, CPP, RU, reward removed, amplitudes as measured 0.016 [-0.005, 0.036] 0.0088  0.0079   0.0054 0.0622   -0.0034 0.1491     reproduced
spheres   LSA, baseline removed only, amplitudes as measured 0.018 [-0.007, 0.035] 0.0118  0.0091   0.0056 0.0341   -0.0045 0.0984     reproduced
spheres    LSS, CPP, RU, reward removed, amplitudes z-scored  0.039 [0.016, 0.056] 0.0026  0.0193   0.0098 0.0570   -0.0124 0.0294     reproduced
spheres      LSS, baseline removed only, amplitudes z-scored  0.042 [0.015, 0.067] 0.0022  0.0208   0.0161 0.0118   -0.0099 0.0433     reproduced
spheres    LSA, CPP, RU, reward removed, amplitudes z-scored 0.029 [-0.006, 0.066] 0.0148  0.0144   0.0093 0.1064   -0.0059 0.0945     reproduced
spheres      LSA, baseline removed only, amplitudes z-scored 0.025 [-0.011, 0.069] 0.0165  0.0124   0.0095 0.0739   -0.0075 0.0837     reproduced
overlap LSS, CPP, RU, reward removed, amplitudes as measured  0.019 [0.001, 0.039] 0.0054  0.0097   0.0052 0.0309   -0.0083 0.0118     reproduced
overlap   LSS, baseline removed only, amplitudes as measured  0.021 [0.003, 0.038] 0.0039  0.0106   0.0064 0.0118   -0.0071 0.0309     reproduced
overlap LSA, CPP, RU, reward removed, amplitudes as measured 0.014 [-0.016, 0.041] 0.0770  0.0070   0.0045 0.1386   -0.0053 0.0908 not_reproduced
overlap   LSA, baseline rem
[... 261 more lines not kept]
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
 "file_path": "claims/mcguire-2014.yaml"
}
```

```
1	# Claims for McGuire, Nassar, Gold & Kable (2014), "Functionally Dissociable Influences on Learning
2	# Rate in a Dynamic Environment", Neuron, doi:10.1016/j.neuron.2014.10.013, on OpenNeuro ds003772.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the accepted author manuscript as served by PubMed Central (PMC4437663, JATS XML
7	# flattened), with the main text, the Experimental procedures, Tables 1 and 2, and the legends of
8	# Figures S1 to S5, Table S1 and Movie S1. It is not the copyedited version of record. Not supplied:
9	# the contents of Table S1 (clusters of each single GLM term) and every figure image, including the
10	# regression equation printed inside Figure 2C. No PDF was supplied. The Results name in words the
11	# regions Table S1 lists, and the claims rest on those words; no claim gives a number from Table S1.
12	# Code: the paper links no analysis code. It links two display toolboxes (MGL, SnowDots) and names
13	# FSL, AFNI, Matlab, Freesurfer and Paraview, which are general tools. No open detail is settled by
14	# code.
15	# Seen of the dataset: no data and no file listing. The registry's record of the match between paper
16	# and dataset (papers/match/openneuro-ds003772.yaml) was read. It says the dataset holds the scans
17	# and task events of the 32 participants, four 120-trial runs each, and has no files of the
18	# follow-up eye-tracking session. No criterion was changed for that.
19	#
20	# Data the paper used (Experimental procedures).
[... 1001 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "def best_reading" -A14 entries/mcguire-2014/regions.py; grep -n "def run_maps" -A45 entries/mcguire-2014/regions.py
```

```
217:def best_reading(table, base):
218-    """Outcome of a claim judged 'under one reading': the best over the rows; adopted is the base row when it attains it."""
219-    top = max(table.outcome, key=RANK.get)
220-    ok = table[table.outcome == top]
221-    return top, (base if (ok.reading == base).any() else ok.reading.iloc[0])
222-
223-
224-def ppi(f, target, physio, o1="a", standard=True):
225-    """Figure S5 regression for one participant. target (trials, regions); physio (trials, 2): CPP region, RU region.
226-    Returns coefficients of CPPxCPPregion, CPPxRUregion, RUxCPPregion, RUxRUregion per target region."""
227-    k = ~f.nuis; x = f.x[k]; z = lambda v: (v - v.mean(0)) / v.std(0, ddof=1)
228-    c, u = z(x["cpp_" + o1].to_numpy()), z(x["ru_" + o1].to_numpy()); P = z(physio[k]); T = target[k]
229-    T = z(T) if standard else T
230-    A = np.column_stack([c * P[:, 0], c * P[:, 1], u * P[:, 0], u * P[:, 1], c, u, P, np.ones(len(x)), x.rew, x.X, np.abs(x.X - 150), x.delta])
231-    return np.linalg.lstsq(A, T, rcond=None)[0][:4]
163:def run_maps(G, A, main, claim, need, judge, base, show=True):
164-    """One map claim: every reading under the claim's seed, four more seeds for the three HRFs with O1a, O6a and O9a, and the
165-    two-sided cluster-defining threshold as a variant for the same readings."""
166-    res = {}
167-    for r in M.MAP_READINGS:
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; RT= grep -n "class Group" -A75 $RT/entries/mcguire-2014/model.py; v/bin/python - <<'E'
import nbformat,base64
nb=nbformat.read("dev_out.ipynb",4); n=0
for i,c in enumerate(nb.cells):
    for o in c.get("outputs",[]):
        if "image/png" in o.get("data",{}): open(f"im{i}.png","wb").write(base64.b64decode(o.data["image/png"])); print(i)
E
```

```
285:class Group:
286-    def __init__(self, mask, n=32):
287-        self.mask, self.n, self.nbr = mask, n, neighbours(mask)
288-        self.ijk = np.array(np.nonzero(mask)); self.xyz = (prep.GRID_AFFINE[:3, :3] @ self.ijk + prep.GRID_AFFINE[:3, 3:]).T
289-        self.flips = {}
290-
291-    def signs(self, seed, nperm=5000):
292-        if (seed, nperm) not in self.flips:
293-            self.flips[seed, nperm] = np.random.default_rng(seed).choice(np.array([-1., 1.], np.float32), (nperm, self.n))
294-        return self.flips[seed, nperm]
295-
296-    def label(self, keep):
297-        v = np.zeros(self.mask.shape, bool); v[self.mask] = keep
298-        lab, n = ndi.label(v, np.ones((3, 3, 3))); return lab[self.mask], n
299-
300-    def corrected(self, Z, seed, thr=None, nperm=5000):
301-        """t map, and the map kept at corrected two-tailed p < 0.05 by cluster mass (0 elsewhere)."""
302-        Z = np.ascontiguousarray(Z, np.float32)
303-        thr = stats.t.isf(.001, self.n - 1) if thr is None else thr
304-        t = tmap(Z)
[... 43 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/im61.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/im52.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/im87.png"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd  cat entries/fouke-2025/entry.yaml; head -c 2500 entries/fouke-2025/README.md; head -c 6000 attempts/fouke-2025-01.yaml; cat entries/fouke-2025/requirements.in; grep -n "papers/datasets" -r docs/archives.md | head -3; cat papers/datasets/mcguire-2014.yaml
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
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -60 entries/mcguire-2014/prep.py; head -50 entries/mcguire-2014/model.py; head -30 entries/mcguire-2014/regions.py; ls paper schemas schema 2>/dev/null; ls $TMPDIR/w/*.txt
```

```
"""Loading and preprocessing for McGuire et al. (2014) on OpenNeuro ds003772, snapshot 1.0.1.

Everything is read into memory from the pinned addresses that OpenNeuro's API gives for the snapshot.

The steps and their order are those of the paper (MRI data acquisition and preprocessing, paragraph 2): slice timing to
the midpoint of each acquisition, rigid motion correction, fieldmap undistortion with boundary-based registration to the
structural image, nonlinear registration to MNI, one concatenated resampling, despiking, 6 mm FWHM smoothing and scaling by
one grand mean per run. The paper used FSL and AFNI, which cannot be installed from PyPI into a locked environment. Each
step is replaced here:
  3dTshift        Fourier interpolation after removing a linear trend (the AFNI default method)
  MCFLIRT         Gauss-Newton least-squares rigid alignment of every volume to one reference (middle of run 1)
  FLIRT + FNIRT   ANTs affine + SyN (antspyx) to FSL's own template, MNI152NLin6Asym (TemplateFlow), 2 mm
  BBR             the cost of Greve & Fischl (2009), started from the scanner coordinates of the one session
  3dDespike       the 3dDespike -NEW procedure (smooth curve fit, then tanh squashing with c1=2.5, c2=4)
  randomise       see stats.py
Output voxels are 3 mm, the acquired size, on the grid that holds the paper's peak coordinates (multiples of 3 mm).
These are substitutions of software, not choices between readings of the paper.
"""
import gzip, io, json, os, re, tempfile, time, urllib.request
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n -i "header\|ids\b\|\bid\b" docs/archives/openneuro.md | head -20
sed -i 's/  randomise       see stats.py/  randomise       sign-flipping cluster-mass test, `Group` in model.py/' entries/mcguire-2014/prep.py; cp entries/mcguire-2014/prep.py .
v/bin/python - <<'E'
s=open("build.py").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep('''print("described in the sidecar:", list(js));''','''print("described in the sidecar:", list(js)); print("trial_type holds", raw.trial_type.unique().tolist(), "| duration holds", raw.duration.unique().tolist());''')
rep('''''',"finding-slices")
md("## Behaviour''','''''',"finding-slices")
code(\'\'\'
import re
names = list(files); part = lambda p: sorted({m[0] for n in names for m in [re.search(p, n.split("/")[-1])] if m})
print("sessions:", part(r"ses-[a-zA-Z0-9]+"), "| tasks:", part(r"task-[a-zA-Z0-9]+"), "| runs:", part(r"run-[0-9]+"))
print("top-level entries:", sorted({n.split("/")[0] for n in names if not n.startswith("sub-")})); print("data types:", sorted({n.split("/")[-2] for n in names if n.startswith("sub-")}))
print("names with eye, pupil, gaze, saccade, physio or beh:", [n for n in names if re.search("eye|pupil|gaze|sacc|physio|_beh", n.lower())])
print("columns of participants.tsv:", list(people.columns))
\'\'\',"finding-follow-up")
md("## Behaviour''')
rep('''dict(zip([*c, *u], lag[m.argmax(0)])))''','''dict(zip([*c, *u], lag[m.argmax(0)].tolist())))''')
rep('''({f"{tuple(x)}": tuple(x) for x in G.clusters(pos[k])[0][["x", "y", "z"]].to_numpy()} for k in ("cpp", "ru"))''','''({str(tuple(x)): tuple(x) for x in G.clusters(pos[k])[0][["x", "y", "z"]].to_numpy().tolist()} for k in ("cpp", "ru"))''')
rep('''| corrected", [bool((K0[c][w] > 0).any()) for c in ("cpp", "ru", "rew")])\'\'\')''','''| corrected", [bool((K0[c][w] > 0).any()) for c in ("cpp", "ru", "rew")])
print("cluster with the largest mass within 15 mm of each printed peak, before correction: voxels (corrected p)"); thr, tab = stats.t.isf(.001, 31), {}
for j, n in enumerate(("CPP", "RU", "reward")):
    Z = np.ascontiguousarray(main[:, i0, j], np.float32); null = M._max_mass(G.signs(R.seed("fig5a-three-way-conjunction")), Z, (Z.astype(float) ** 2).sum(0) + 1e-20, G.nbr, thr); lab, nl = G.label(t3[j] > thr); mass = np.bincount(lab, t3[j], nl + 1); mass[0] = 0; size = np.bincount(lab, minlength=nl + 1)
    at = {k: max(np.unique(lab[R.sphere(G, p, 15)]), key=lambda q: mass[q]) for k, p in R.COMMON.items()}; tab[n] = {k: f"{size[q]} ({(1 + (null >= mass[q]).sum()) / 5001:.4f})" if q else "none" for k, q in at.items()}
    print(n, "smallest mass that survives:", round(float(np.quantile(null, .95)), 1))
print(pd.DataFrame(tab).to_string())\'\'\')''')
rep('''tp = RG.series([PH[k] for k in PN])
''','''tp = RG.series([PH[k] for k in PN])
for k in (1000, 2000, 3000, 4000):
    KK = R.corrected_maps(G, main, MB, list(R.CONTRASTS), R.seed("figs5-ppi-matched", k)); c2, r2 = R.conj(G, KK, "cpp+"), R.conj(G, KK, "ru+"); print("seed +%d, same five regions:" % k, [bool((cluster_at(*a) == PH[n]).all()) for n, a in dict(occipital=(c2, R.CPP_POS["L calcarine"]), aPFC=(r2, R.RU_POS["R aPFC"]), parietal=(r2, R.RU_POS["posterior parietal"]), Lcb=(r2, R.RU_POS["L cerebellum"]), Rcb=(r2, R.RU_POS["R cerebellum"])).items()])
''')
rep('''print("voxels", {n: int(w.sum()) for n, w in CL6.items()}''','''print("clusters of the residual map the same under the four other seeds:", [bool((residual(ad6, R.seed(c6, k))[1] == kres).all()) for k in (1000, 2000, 3000, 4000)]); print("voxels", {n: int(w.sum()) for n, w in CL6.items()}''')
# fast dev mode
rep('''if sys.argv[1]=="dev":''','''if sys.argv[1]=="fast":
    for c in nb.cells:
        if c.cell_type=="code" and c.source.startswith("r = maps("): c.source=c.source.split("\\n",1)[1] if "\\n" in c.source else "pass"
        if "MB, list(R.CONTRASTS), R.seed(\\"fig3-cpp" in c.source: pass
        if c.source.startswith("\\nc6 =") or c.source.startswith("c6 ="): c.source=c.source.replace("for r in M.RES_READINGS:\\n    t_, k, p","for r in M.RES_READINGS[:1]+[x for x in M.RES_READINGS if x==RB]:\\n    t_, k, p").replace("t = pd.DataFrame(rows); q = t.assign(O6=[r[2] for r in M.RES_READINGS], O4=[r[5] for r in M.RES_READINGS]); print(q.groupby([\\"O6\\", \\"O4\\"]).outcome.value_counts().unstack(fill_value=0).to_string());","t = pd.DataFrame(rows);")
if sys.argv[1] in ("dev","fast"):''')
open("build.py","w").write(s)
E
cat > fwe.py <<'E'
import numpy as np,model as M,time
from scipy import ndimage as ndi
g=np.load("good.npy") if 0 else None
m=np.zeros((61,73,61),bool); m[12:50,12:62,12:50]=1; G=M.Group(m); rng=np.random.default_rng(1); hit=0; t=time.time(); n=0
while time.time()-t<100:
    Z=np.array([ndi.gaussian_filter(rng.standard_normal(m.shape),1.1)[m] for _ in range(32)],np.float32); G.flips={}
    hit+=(G.corrected(Z,n,nperm=500)[1]!=0).any(); n+=1
print("FWE",hit,n,hit/n)
E
v/bin/python build.py fast && (v/bin/python fwe.py & v/bin/jupyter nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.timeout=3000 --output fast_out.ipynb dev.ipynb >/dev/null 2>&1; wait); v/bin/python show.py fast_out.ipynb 0 400 > fast.txt; grep -n ERROR fast.txt; tail -3 fast.txt; grep -n "finding-follow" -A6 fast.txt; grep -n "trial_type holds" fast.txt; grep -n "largest mass within" -A12 fast.txt; grep -n "same five regions" fast.txt; grep -n "clusters of the residual map" fast.txt; date -u
```

```
5:  `openneuro-ds002778`. Every dataset is in BIDS, mostly human MRI, EEG, MEG
9:  records its layout (how many files of each BIDS kind, with their sizes),
10:  the BIDS validator's errors, whether it has events files and derivatives,
18:  citations. The builder reads DOIs, PubMed ids and Nature links from all of
19:  them; otherwise give the paper's DOI to the builder (`<id>=<paper DOI>`).
22:  `10.18112/openneuro.<id>.v<tag>`, and a git commit (`git_commit` in the
24:  `OpenNeuroDatasets/<id>` with a tag per snapshot. The tag is
37:      files(recursive: true) { filename size annexed directory id urls } } }
42:  `https://s3.amazonaws.com/openneuro.org/<id>/<path>?versionId=<version>`,
45:  `https://openneuro.org/crn/datasets/<id>/objects/<git blob>?filename=<path>`.
49:  version, and read only what a claim needs (`mne` reads EDF and BDF headers,
50:  `nibabel` NIfTI headers). The git object addresses answer no range
56:- **Checksums.** A file's `id` is its checksum: for an annexed file, a
59:  `git hash-object`). Give in the notebook header the snapshot's tag and the
60:  `id` of each file read. (The S3 ETag is an MD5 only for objects uploaded in
62:- **BIDS.** Start from `dataset_description.json`, the `README`,
65:  which a BIDS inheritance rule lets sit at the top level for all subjects.
71:  always in BIDS. The BIDS validator's warnings are common and usually
74:- **In an entry.** The entry names the dataset as `openneuro:<id>/<tag>`
75:  under `related`, and gives in the notebook header the `id` of each file read.
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; set -e
cat > patch.py <<'E'
Q="'"*3
s=open("build.py").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep('print("described in the sidecar:", list(js));','print("described in the sidecar:", list(js)); print("trial_type holds", raw.trial_type.unique().tolist(), "| duration holds", raw.duration.unique().tolist());')
rep('"finding-slices")\n','"finding-slices")\ncode('+Q+r'''
import re
names = list(files); part = lambda p: sorted({m[0] for n in names for m in [re.search(p, n.split("/")[-1])] if m})
print("sessions:", part(r"ses-[a-zA-Z0-9]+"), "| tasks:", part(r"task-[a-zA-Z0-9]+"), "| runs:", part(r"run-[0-9]+"))
print("top-level entries:", sorted({n.split("/")[0] for n in names if not n.startswith("sub-")})); print("data types:", sorted({n.split("/")[-2] for n in names if n.startswith("sub-")}))
print("names with eye, pupil, gaze, saccade, physio or beh:", [n for n in names if re.search("eye|pupil|gaze|sacc|physio|_beh", n.lower())])
print("columns of participants.tsv:", list(people.columns))
'''+Q+',"finding-follow-up")\n')
rep('md("## Setup and data check")\n','md("## Setup and data check")\n')
rep("OUT = {}   ","READ = {n: f['id'] for n, f in files.items() if re.search(r'_(bold|events)\\.(nii\\.gz|tsv|json)$|_T1w\\.nii\\.gz$|/fmap/|^participants\\.tsv$', n)}\nOUT = {}   ")
rep("import sys, time, itertools, warnings","import re, sys, time, itertools, warnings")
rep('print("people"','print("people"') if 0 else None
rep('zip([*c, *u], lag[m.argmax(0)])))','zip([*c, *u], lag[m.argmax(0)].tolist())))')
rep('({f"{tuple(x)}": tuple(x) for x in G.clusters(pos[k])[0][["x", "y", "z"]].to_numpy()} for k in ("cpp", "ru"))','({str(tuple(x)): tuple(x) for x in G.clusters(pos[k])[0][["x", "y", "z"]].to_numpy().tolist()} for k in ("cpp", "ru"))')
rep('| corrected", [bool((K0[c][w] > 0).any()) for c in ("cpp", "ru", "rew")])'+Q+')','''| corrected", [bool((K0[c][w] > 0).any()) for c in ("cpp", "ru", "rew")])
print("cluster with the largest mass within 15 mm of each printed peak, before correction: voxels (corrected p)"); thr, tab = stats.t.isf(.001, 31), {}
for j, n in enumerate(("CPP", "RU", "reward")):
    Z = np.ascontiguousarray(main[:, i0, j], np.float32); null = M._max_mass(G.signs(R.seed("fig5a-three-way-conjunction")), Z, (Z.astype(float) ** 2).sum(0) + 1e-20, G.nbr, thr); lab, nl = G.label(t3[j] > thr); mass = np.bincount(lab, t3[j], nl + 1); mass[0] = 0; size = np.bincount(lab, minlength=nl + 1)
    at = {k: max(np.unique(lab[R.sphere(G, p, 15)]), key=lambda q: mass[q]) for k, p in R.COMMON.items()}; tab[n] = {k: f"{size[q]} ({(1 + (null >= mass[q]).sum()) / 5001:.4f})" if q else "none" for k, q in at.items()}
print(pd.DataFrame(tab).to_string())'''+Q+')')
rep('tp = RG.series([PH[k] for k in PN])\n','''tp = RG.series([PH[k] for k in PN])
for k in (1000, 2000, 3000, 4000):
    KK = R.corrected_maps(G, main, MB, list(R.CONTRASTS), R.seed("figs5-ppi-matched", k)); c2, r2 = R.conj(G, KK, "cpp+"), R.conj(G, KK, "ru+")
    print("seed +%d, occipital, aPFC, parietal, left and right cerebellum the same as above:" % k, [bool((cluster_at(m, p) == PH[n]).all()) for n, m, p in (("occipital", c2, R.CPP_POS["L calcarine"]), ("aPFC", r2, R.RU_POS["R aPFC"]), ("parietal", r2, R.RU_POS["posterior parietal"]), ("Lcb", r2, R.RU_POS["L cerebellum"]), ("Rcb", r2, R.RU_POS["R cerebellum"]))])
''')
rep('print("voxels", {n: int(w.sum()) for n, w in CL6.items()}','print("residual map the same under the four other seeds:", [bool((residual(ad6, R.seed(c6, k))[1] == kres).all()) for k in (1000, 2000, 3000, 4000)]); print("voxels", {n: int(w.sum()) for n, w in CL6.items()}')
rep('if sys.argv[1]=="dev":','''if sys.argv[1]=="fast":
    for c in nb.cells:
        if c.cell_type=="code" and c.source.startswith("r = maps("): c.source=c.source.split("\\n",1)[1] if "\\n" in c.source else "pass"
        if 'c6 = "fig6a' in c.source: c.source=c.source.replace("for r in M.RES_READINGS:\\n    t_, k, p","for r in [RB]:\\n    t_, k, p").replace("t = pd.DataFrame(rows); q = t.assign(","t = pd.DataFrame(rows); '(").replace("t = pd.DataFrame(rows); '(","t = pd.DataFrame(rows)\\n#")+"\\n"
        if 'c6 = "fig6a' in c.source:
            c.source=c.source.replace("top, ad6 = R.best_reading","top, ad6 = R.best_reading",1)
if sys.argv[1] in ("dev","fast"):''')
open("build.py","w").write(s)
E
grep -q finding-follow-up build.py || v/bin/python patch.py
v/bin/python build.py fast
time timeout 420 v/bin/jupyter nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.timeout=400 --output fast_out.ipynb dev.ipynb >/dev/null 2>&1
v/bin/python show.py fast_out.ipynb 0 400 > fast.txt; grep -n ERROR fast.txt || true; grep -n "finding-follow" -A7 fast.txt; grep -n "trial_type holds" fast.txt; grep -n "largest mass within" -A10 fast.txt; grep -n "same as above" fast.txt; grep -n "same under the four" fast.txt; grep -n "peaks of these maps" -A2 fast.txt | cut -c1-900; date -u
```

**Agent calls Bash**

```bash
cd  grep -n -i "HRF\|hemodynamic\|edge\|home position\|Mumford\|randomise\|residual update\|33-voxel\|33 voxel\|15 mm\|15-mm\|standardized\|z-scor\|slices\|alternat\|three-way\|averag" paper/*.txt | cut -c1-700 | head -60
```

**Agent calls Bash**

```bash
cd  v=$TMPDIR/w/v/bin/python; $v - <<'E'
import json;s=json.load(open("schemas/attempt.schema.json"));print(json.dumps(s)[:9000])
E
```

```
/tmp/claude-1001/w/build.py:23: SyntaxWarning: invalid escape sequence '\.'
  READ = {n: f['id'] for n, f in files.items() if re.search(r'_(bold|events)\.(nii\.gz|tsv|json)$|_T1w\.nii\.gz$|/fmap/|^participants\.tsv$', n)}

real	2m6.959s
user	6m34.475s
sys	0m4.701s
44:=== 9 ['finding-follow-up'] 0s
45-sessions: [] | tasks: ['task-changepoint'] | runs: ['run-1', 'run-2', 'run-3', 'run-4']
46-top-level entries: ['.datalad', '.gitattributes', 'CHANGES', 'README', 'T1w.json', 'dataset_description.json', 'participants.json', 'participants.tsv', 'task-changepoint_bold.json', 'task-changepoint_events.json']
47-data types: ['anat', 'fmap', 'func']
48-names with eye, pupil, gaze, saccade, physio or beh: []
49-columns of participants.tsv: ['participant_id', 'age', 'sex']
50-=== 11 None 0s
51-medians
25:trial_type holds ['dynamic'] | duration holds [1.6]
320:cluster with the largest mass within 15 mm of each printed peak, before correction: voxels (corrected p)
321-                      CPP             RU        reward
322-R parietal  5781 (0.0002)  4912 (0.0002)  570 (0.0004)
323-L parietal  5781 (0.0002)  4912 (0.0002)  140 (0.0138)
324-R insula     103 (0.0228)    75 (0.0458)   37 (0.1086)
[... 16 more lines not kept]
```

Result: not kept, because it reads the paper's text.

```
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "enum": ["primary", "reuses"]}}, "if": {"properties": {"archive": {"const": "dandi"}}}, "then": {"prop
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > text.py <<'E'
R_,P_,N_="Reproduced","Partially reproduced","Not reproduced"
D_PRE="The preprocessing follows the paper's steps with other software, because FSL and AFNI cannot be installed from PyPI into a locked environment. prep.py lists each substitution (ANTs SyN for FNIRT, own code for MCFLIRT, boundary-based registration, 3dTshift and 3dDespike). randomise is replaced by an own sign-flipping cluster-mass test with 5000 flips."
D_HRF="Assumption (O5). The paper says only 'an HRF'. AFNI's BLOCK shape is adopted, because with it the predicted CPP and RU time courses correlate at a median of 0.107, next to the printed 0.10, and the paper used AFNI. GAM and the double gamma are run as well."
D_O4="Assumption (O4). Invalid trials are left out of the behavioural regression. The paper gives the rule for the fMRI analysis only. Trials flagged because the bucket was not collected from the home position cannot be found in the files, so only the placement rule is applied."
D_ROI="Assumption. The seven common regions are 33-voxel spheres at the peaks printed in Table 2, the sphere size of the Figure 4 legend, because the conjunction computed here does not give the seven clusters. Voxels within 15 mm of each peak at which all three effects have p < 0.01 are the variant; that set is chosen on the same data, so it favours an effect of CPP, RU and reward."
D_RES="Assumption (O6). The residual update is multiplied by the sign of the prediction error, so that a positive value means more learning than predicted, as the Results describe it. The residual divided by the error and the signed residual are run as well."
D_LSS="Assumption (O7). One GLM per trial (LSS), which the cited Mumford et al. (2012) recommend, is the base reading. One GLM with a regressor per trial (LSA) is run as well."
D_PPI="Assumption. Only the psychological and physiological terms are z-scored before the products, as the Figure S5 legend says; the amplitudes of the common regions are in percent of the run mean. Amplitudes that are z-scored too are the variant."
D_EDGE="The edge term's equation is in an image that was not supplied (O2). Both readings are run, with the distance from the centre divided by 150."
D_MANY="The criterion asks for a match under one reading, and the readings do not all give it, so the outcome rests on the reading adopted."
# claim -> (outcome, text, deviations, assumed, measured)
T={
"fig2c-cpp-learning":(R_,"The median coefficient is 0.529 (paper 0.53), signed-rank p = 4.7e-10, positive in 32 of 32 participants. All 16 readings meet the criterion.",[D_EDGE],0,.529),
"fig2c-ru-learning":(R_,"The median coefficient is 0.310 (paper 0.32), p = 1.5e-06, positive in 29 of 32 participants. All 16 readings meet the criterion.",[D_EDGE],0,.310),
"fig2c-fixed-learning-rate":(R_,"The median coefficient is 0.393 (paper 0.39), p = 1.5e-08, positive in 30 of 32 participants. All 16 readings meet the criterion.",[D_EDGE],0,.393),
"fig2c-reward-learning":(R_,"The median coefficient is 0.021 (paper 0.03), p = 6.1e-04, positive in 25 of 32 participants. The 8 readings without invalid trials meet the criterion. The 8 that keep them give p between 0.0018 and 0.005, which would be a partial reproduction.",[D_EDGE,D_O4,D_MANY],1,.021),
"behavior-regression-fit":(R_,"The median r2 is 0.969 [0.955, 0.979], against 0.967 [0.949, 0.979] in the paper. All 16 readings are within tolerance.",[D_EDGE],0,.969),
"behavior-bias-and-edge":(R_,"The median intercept is 0.305 (paper 0.32), p = 0.0054, and the edge term is positive (p = 5.1e-08). All 16 readings meet the criterion. The edge coefficient is 1.83 with the edge term on the outcome and 1.43 on the prediction; the paper prints 1.37, on a scale the text does not give.",[D_EDGE],0,.305),
"behavior-variants-equivalent":(R_,"With main effects added, with centred predictors, and in low-noise and high-noise runs alone, all four coefficients are positive with p < 0.05. The largest p at the base reading is 0.0061, for reward in high-noise runs. All 16 readings agree.",[D_EDGE],0,None),
"figs1a-trialwise-learning-rate":(R_,"The median learning rate is 0.519 over all trials, 0.925 after change points and 0.485 otherwise, with a median difference of 0.398 (p = 9.3e-10). The paper has 0.55, 0.94, 0.51 and 0.34. All four readings meet the criterion. The rule on small errors drops 3042 of 15104 trials.",["Two details are open, whether invalid trials are kept and whether the first trial of a run counts as a change point. All four combinations are run and agree."],0,[.519,.925,.485,.398]),
"figs1a-learning-rate-decays":(R_,"The median Spearman correlation is -0.120 (p = 9.5e-07), negative in 28 of 32 participants, against -0.11 in the paper. The four readings give -0.104 to -0.121 and all meet the criterion.",["Trials before the first change point of a run are counted from the run's start or left out. Both are run and agree."],0,-.120),
"figs1b-noise-sensitivity":(R_,"The three medians are 0.455, 0.117 and -0.202, against 0.48, 0.11 and -0.20 in the paper, each with p < 0.001. This holds in all 16 readings in which the three terms replace the CPP term and the other terms stay. When only the intercept and the edge term stay, the third term is near zero (0.018 to 0.036) and the claim fails in all 16.",["Assumption. The three terms replace CPP times the prediction error, and the fixed rate, RU and reward terms stay. The Figure S1B legend calls them '3 terms of interest', which implies others, and this reading gives the printed values.",D_EDGE,D_MANY],1,[.455,.117,-.202]),
"behavior-cpp-ru-correlated":(R_,"The coefficients correlate positively with r2 = 0.653 (p = 2.3e-08), against 0.64 in the paper. The 8 readings without invalid trials are within tolerance (0.648 to 0.694). The 8 that keep them give 0.712 to 0.741, above it.",[D_EDGE,D_O4,D_MANY],1,.653),
"motor-amplitude-decoupled":(R_,"The median correlation of bucket position and update size is 0.014 [-0.022, 0.030], against 0.00 [-0.02, 0.04] in the paper. It does not differ from zero (p = 0.76).",[],0,.014),
"hazard-rate-robust":(P_,"Three of the four median correlations round to at least 0.98 (CPP 0.996 and 0.992, RU with the rate halved 0.982). RU with the rate doubled gives 0.974, just under the 0.975 that the criterion asks for. Both ways of starting a run give the same.",[],0,None),
"cpp-ru-bold-predictors-uncorrelated":(R_,"With AFNI's BLOCK shape the median correlation is 0.107 [0.080, 0.134], against 0.10 [0.08, 0.13] in the paper. The double gamma gives 0.082, also within tolerance, and GAM 0.022, outside it. The other open details change nothing.",[D_HRF,D_MANY],1,.107),
"fig3-cpp-bold":(R_,"All nine named regions are found with the right sign in 24 of 36 readings, those with the GAM or double-gamma HRF. With BLOCK, the HRF adopted for the other imaging claims, every region but the left insula is found, which alone would be a partial reproduction. There the cluster at the left insula has 57 voxels and a corrected p of 0.057 (printed under fig5a-three-way-conjunction). Five seeds and a two-sided cluster-defining threshold give the same outcome.",[D_PRE,"Assumption (O5). The outcome rests on an HRF of GAM or double-gamma shape. The criterion asks for a match under one reading; with the BLOCK shape adopted elsewhere the outcome would be partially reproduced."],1,None),
"fig3-ru-bold":(P_,"Parietal cortex, cerebellum, anterior and lateral PFC, superior frontal sulci, vmPFC and the medial temporal lobes are found in every reading. The insula is found on the right only, and DMFC only in 2 of 36 readings. At the base reading the cluster at the DMFC peak has 20 voxels (corrected p = 0.24) and the one at the left insula 10 (p = 0.47), as printed under fig5a-three-way-conjunction. Five seeds agree.",[D_PRE],0,None),
"fig3-reward-bold":(P_,"Ventral striatum and parietal cortex are found in all 36 readings, DMFC and the bilateral insula in none. At the printed peaks the uncorrected t is 3.09 in DMFC, 3.83 in the right insula and 3.91 in the left, but the clusters there have 21 to 37 voxels and do not survive correction (p = 0.11 to 0.24, printed under fig5a-three-way-conjunction). Five seeds agree.",[D_PRE],0,None),
"fig4a-cpp-selective-positive":(R_,"The calcarine cluster (both sides) and the posterior cingulate are CPP selective in all 36 readings and under five seeds, with surviving voxels at the printed peaks.",[D_PRE],0,None),
"fig4a-cpp-selective-negative":(R_,"Lateral occipital cortex shows selective negative effects of CPP on both sides, in all 36 readings and under five seeds, with surviving voxels at the printed peaks.",[D_PRE],0,None),
"fig4b-ru-selective-positive":(R_,"At the base reading the parietal cluster, both cerebellar clusters, right anterior PFC and right lateral occipital cortex are RU selective. 23 of 36 readings meet the criterion. In 11 the parietal cluster is missing, which would be not reproduced, and in 2 anterior PFC is. Left lateral occipital cortex, left anterior PFC and the right inferior frontal junction of Table 1 are not found. Five seeds agree.",[D_PRE,D_HRF,D_MANY],1,None),
"fig4b-ru-selective-negative":(P_,"vmPFC and both medial temporal clusters are found in all 36 readings. The posterior cingulate cluster is found in none; at its printed peak the t of RU is -4.06, and the nearest surviving voxel is 23 mm away. Five seeds agree.",[D_PRE],0,None),
"fig4e-reward-selective":(R_,"Ventral striatum is reward selective on both sides, with surviving voxels at both printed peaks, and there is no cluster with a selective negative effect. All 36 readings and five seeds agree.",[D_PRE],0,None),
"fig4cd-timecourses":(R_,"The mean response after large change points peaks at 5.0 s in the CPP-selective regions and at 10.0 s in the RU-selective ones, both at the printed peaks and at the peaks of the maps computed here. The median participant has 32 large change points.",[D_PRE,"The time courses are sampled every 2.5 s, so each peak is known to about one step."],0,[5.0,10.0]),
"fig5a-three-way-conjunction":(N_,"Only the two parietal regions survive in the three corrected maps, and the right insula as well in 8 of 36 readings. DMFC is found in none, and the criterion needs it for a partial reproduction. Without cluster correction all three effects are positive near every printed peak, with a smallest t of 3.09 (right lateral PFC) to 4.68 (left parietal). In DMFC the clusters of RU and reward are too small (20 and 21 voxels, corrected p = 0.24). The overlap is therefore weaker here than in the paper, not absent. Five seeds and a two-sided cluster-defining threshold agree.",[D_PRE],0,None),
"fig5a-negative-conjunction":(R_,"Overlapping negative effects are found at both printed peaks in right posterior insula at the base reading, and at one or both in all 36 readings. Five seeds agree.",[D_PRE],0,None),
"fig6a-residual-update-dmfc":(P_,"With the residual signed by the error and invalid trials left out, all 24 readings show a positive superior DMFC cluster (80 voxels, peak t 5.45 at (6, 21, 63), corrected p = 0.032 at the base reading). Its nearest voxel is 9 mm from the printed common DMFC peak. The rostral and inferior cluster is not found; the highest t in the cingulate part of DMFC is 3.81 at (6, 42, 9). A second cluster, centred in the posterior cingulate, reaches into the DMFC labels. The other 120 readings show nothing in DMFC. Over five seeds the p of the superior cluster is 0.028 to 0.033.",[D_PRE,D_RES,D_O4,D_HRF],1,None),
"fig6a-residual-clusters-not-model-factors":(N_,"The superior cluster shows a positive effect of CPP (signed-rank p = 0.023, t-test p = 0.028), so the absence does not hold on the test the criterion names. With Bonferroni correction for six tests the p is 0.14, and this cluster alone would agree with the paper. It has no effect of RU (p = 0.72) or reward (p = 0.89). The inferior cluster is not found here; a 15 mm sphere at the highest t in its place has effects of RU (p = 0.0001) and reward (p = 0.0014), but it is not the paper's region and does not decide the outcome. The residual map is the same under five seeds.",[D_PRE,"Assumption. The signed-rank test without correction, as the criterion says. The paper does not name the test.","Assumption. The inferior cluster is replaced by a 15 mm sphere at the highest t of the residual effect in the paracingulate and cingulate labels, as no such cluster survives.",D_RES,D_O4,D_HRF],1,None),
"figs5-ppi-matched":(R_,"The contrast of matched and mismatched terms is 0.017 [0.007, 0.027] as a sum and 0.008 as a mean, p = 0.0093, against 0.031 [0.001, 0.068], p = 0.002, in the paper. With z-scored amplitudes it is 0.039 (p = 0.0026). All 8 readings in the spheres meet the criterion, and 4 of 8 in the overlap variant; the other 4 use LSA and have p = 0.057 to 0.091. RU by aPFC is positive (p = 0.023), and CPP by aPFC is negative but not significant (p = 0.21; p = 0.029 with z-scored amplitudes). The physiological regions are the same under five seeds.",[D_PRE,D_ROI,D_LSS,D_PPI,D_HRF],1,.017),
"figs5-ppi-other-ru-regions":(R_,"At the adopted reading the contrast is not significant with the parietal region (p = 0.26; paper 0.184) or with the cerebellum (p = 0.084; paper 0.067). The medians are 0.012 and 0.019. Both stay above 0.05 in 12 of 16 readings. The right cerebellum alone is significant (p = 0.029), so the absence is a narrow one.",[D_PRE,D_ROI,D_LSS,D_PPI,D_HRF,"The two cerebellar clusters are taken together, as the criterion says. Each alone is a variant."],1,None),
"figs5b-ppi-by-region":(R_,"At the adopted reading four of seven regions have p < 0.05 (right parietal, DMFC, left insula and right lateral PFC) and only the right parietal region survives correction (p = 0.0004). This is fragile. Right lateral PFC is at p = 0.0498, and only 2 of the 16 readings meet the criterion; the others mostly have too few regions below 0.05. The exceptions also differ from the paper's. DMFC is significant here (p = 0.0099) and PCC is not (p = 0.14), as left parietal (p = 0.22) and right insula (p = 0.21) are not. The right parietal region alone survives in all LSS readings but one.",[D_PRE,D_ROI,D_LSS,D_PPI,D_HRF,D_MANY],1,None),
"fig5b-individual-differences-normative":(N_,"The seven regions explain r2 = 0.265 of the variance (F = 1.24, p = 0.32), against 0.44 (F = 2.74, p < 0.030) in the paper. Over 144 readings r2 is 0.207 to 0.351 in the spheres and 0.278 to 0.371 in the overlap variant, and p is never below 0.094.",[D_PRE,D_ROI,D_HRF],1,.265),
"fig5b-dmfc-correlation":(N_,"Six of seven correlations are positive, as in the paper, but DMFC has r = 0.220 (p = 0.23), against 0.47. Its highest value in any reading is 0.369 (p = 0.038), which does not reach 0.05/7. The 95% interval of a true r of 0.47 with 32 participants is 0.15 to 0.70, so the two values are compatible.",[D_PRE,D_ROI,D_HRF],1,.220),
"fig5c-individual-differences-reward":(R_,"At the reading adopted for the normative factors the F test gives r2 = 0.357, F = 1.91, p = 0.11, against 0.40, 2.31 and 0.060, and no single correlation is significant at 0.05/7 (smallest p 0.035). All seven correlations are positive. The absence depends on the HRF. With GAM or the double gamma the F test is significant (p = 0.018 and 0.016), and it is above 0.05 in 72 of 288 readings in the spheres and in none in the overlap variant.",[D_PRE,D_ROI,D_HRF],1,None),
"fig6b-residual-in-common-rois":(P_,"Six of seven medians are positive, but no region survives correction; left parietal has p = 0.014 and PCC p = 0.015, against a threshold of 0.0071. In the overlap variant left parietal (p = 0.0039) and PCC (p = 0.0061) both survive, which is also a partial reproduction. With the signed residual the effects are mostly negative and none is significant.",[D_PRE,D_ROI,D_RES,D_HRF],1,None),
"fig6c-dmfc-bold-model-fit":(P_,"The pattern holds at the base reading. Amplitudes from the inferior region improve the model (median z = 0.42, p = 0.036) and those from the superior one do not (0.04, p = 0.20). The medians are outside the tolerance around 0.68 and 0.34. Three of six readings show this pattern. In the other three the superior region is significant too.",[D_PRE,D_RES,D_LSS,D_HRF,"Inferior DMFC is taken as the paracingulate and anterior cingulate labels, superior DMFC as the other medial frontal labels, to find the left-out peaks. The paper does not say how the two were told apart. No inferior cluster survives in the group map."],1,[.42,.04]),
"fig6c-dmfc-bold-coefficients":(P_,"The coefficient of the superior region is positive (p = 0.036), that of the inferior one is not significant (median 0.001, p = 0.25). One region is significant in three of six readings, both in none. The medians are 0.001 and 0.003 for amplitudes in standard deviations.",[D_PRE,D_RES,D_LSS,D_HRF,"The left-out peaks are found as in fig6c-dmfc-bold-model-fit."],1,None),
"common-rois-bold-model-fit":(P_,"All seven medians are positive and four regions have p < 0.05 (left parietal, both insulae and right lateral PFC). Six medians are above 0.297; right parietal is at 0.015. The paper has six significant regions, all but right lateral PFC. All four combinations of estimator and region definition give a partial reproduction.",[D_PRE,D_ROI,D_LSS,D_HRF],1,None),
"common-rois-bold-coefficients":(P_,"All seven medians are positive, and left parietal (p = 0.0021) and PCC (p = 0.0002) are significant, as in the paper. Right parietal is not (p = 0.16). The other combinations of estimator and region definition also give a partial reproduction; in the overlap variant with LSS right parietal is significant (p = 0.048), with both insulae.",[D_PRE,D_ROI,D_LSS,D_HRF],1,None),
"figs4-common-rois-beyond-error-size":(P_,"Both terms are positive in all seven regions. At the base reading both have corrected p < 0.05 in four regions and p < 0.01 in three. The learning-rate term fails in DMFC, and the error term in right lateral PFC and PCC. All 24 readings in the spheres are partial. In the overlap variant, which is selected on effects of CPP and RU in the same data, 2 of 24 readings meet the full criterion.",[D_PRE,D_ROI,D_HRF],1,None),
}
B={
"invalid-trial-rates":("data_missing","The files do not record whether the bucket was collected from the home position, one of the two rules for an invalid trial. By the other rule alone (placement more than 30 units outside the allowed range), 20 participants have no invalid trial, against 18 in the paper, and the highest rate is 7.5% counting the next trial and 3.75% without it, against 10.2%. The missing rule can only add trials, so these numbers do not contradict the paper.","finding-home-position"),
"figs3-followup-behavior":("data_missing","The dataset holds one scanning session per participant. The follow-up session of 13 participants is not in it, and the paper names no other archive.","finding-follow-up"),
"figs4-saccades-track-error-size":("data_missing","The dataset has no eye-tracking data and no follow-up session, and the paper names no other archive.","finding-follow-up"),
}
import collections
order=[c for c in CL]
SHORT=lambda c: CL[c]["statement"].strip().replace("\n"," ")
state=lambda c: T[c][0] if c in T else "Blocked ("+B[c][0].replace("_"," ")+")"
RES={c:(v[0],v[1]) for c,v in T.items()}
cnt=collections.Counter(v[0] for v in T.values())
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
HEADER=f"""# McGuire, Nassar, Gold & Kable (2014) on OpenNeuro ds003772

**Paper.** McGuire, Nassar, Gold and Kable (2014), "Functionally Dissociable Influences on Learning Rate in a Dynamic Environment", Neuron, [doi:10.1016/j.neuron.2014.10.013](https://doi.org/10.1016/j.neuron.2014.10.013).

**Dataset.** [OpenNeuro ds003772](https://openneuro.org/datasets/ds003772/versions/1.0.1), snapshot 1.0.1, doi:10.18112/openneuro.ds003772.v1.0.1. The paper cites no version, so the most recent published snapshot is used. The only other one is 1.0.0, and 1.0.1 changes the references only. Files are read anonymously at the version-pinned addresses of the OpenNeuro API. Each file's `id`, its checksum, is printed by the first cell below.

**Text.** The claims were written from the accepted author manuscript in PubMed Central (PMC4437663), without Table S1 and without the figures' images. The letters M1 to M9 (methods) and O1 to O9 (details the paper leaves open, each with its readings) are defined in the header of `claims/mcguire-2014.yaml`.

**Outside inputs.** FSL's MNI152 template and the Harvard-Oxford atlases, from TemplateFlow (tpl-MNI152NLin6Asym, 2 mm), pinned by MD5 in `prep.py`.

| Claim | Status |
|---|---|
"""+"\n".join(f"| `{c}` | {'tested' if c in T else 'blocked, '+B[c][0].replace('_',' ')} |" for c in order)
FIND_INTRO="""## Problems found in the data

Each cell shows one point where the files lack something, or differ from the paper's description. The first two are why three claims are blocked."""
BEH_INTRO="""M1 gives CPP and RU from each run's outcomes. M2 is an ordinary regression of each participant's updates. Every claim is run under the readings of O1 (start of a run), O2 (edge term), O3 (reward coding) and O4 (invalid trials). A reading is written as four letters in that order, and `aaaa` is the base reading. Where a criterion says "under one reading", the outcome is the best one over the readings, and the counts of all outcomes are printed."""
PREP_INTRO="""`prep.participant` follows the order of the paper (MRI data acquisition and preprocessing, paragraph 2): slice timing, motion correction, fieldmap undistortion and boundary-based registration, registration to MNI, one resampling, despiking, 6 mm smoothing, and scaling by one grand mean per run. FSL and AFNI are replaced as listed in `prep.py`. The result is held in memory on a 3 mm grid."""
CLOCK_INTRO="""**Shared clock.** The events are shifted in time against the images. If both share a clock, the response in calcarine cortex and the response to reward in ventral striatum fit best near a shift of zero. With the BLOCK response, a small offset of the best fit from zero can be a difference in the shape of the response."""
GLM_INTRO="""M6, for every reading of O1 (start), the HRF (O5: AFNI BLOCK, AFNI GAM, double gamma `DG`), O6 (residual: `a` times the sign of the error, `b` divided by the error, `c` signed) and O9 (z-scoring over all trials or valid trials). The residual term also takes O2 and O4. The base reading is `a BLOCK a a`. BLOCK is adopted because the next claim's printed value fits it best."""
MAP_INTRO="""M7: cluster-defining p < 0.001, cluster mass, 5000 sign flips, corrected p < 0.05 two-tailed. Every map claim is run under 36 readings. A printed cluster counts as found when a surviving voxel of the right sign lies within 15 mm of its peak, and a region named only in words when one lies in its Harvard-Oxford label. In the tables, `t_cpp`, `t_ru` and `t_rew` are the uncorrected t at the printed peak itself, empty where the peak lies outside the group mask."""
ROI_INTRO="""The conjunction does not give the seven common regions, so they are taken at the peaks printed in Table 2. `spheres` are 33-voxel spheres, the size the Figure 4 legend uses, and are the adopted definition. `overlap` holds the voxels within 15 mm of each peak at which all three effects have p < 0.01. It is a variant only, as it is selected on the effects it is then used to test. Values are means over voxels (O8)."""
SUMMARY=f"""## Summary

{len(T)} of {len(order)} claims are tested: {cnt[R_]} reproduced, {cnt[P_]} partially reproduced, {cnt[N_]} not reproduced. {len(B)} are blocked.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| `{c}` | {state(c)} |" for c in order)+f"""

{SENT}

**In short.** The behavioural results come out with nearly the paper's numbers. So do the regions selective for CPP, RU and reward, and the 5 s and 10 s time courses. The three-way overlap in DMFC, insula, lateral PFC and PCC is present without cluster correction but does not survive it here. The correlation of brain and behaviour across participants is positive but weaker than printed.

**Differences from the paper.**
- FSL and AFNI are replaced by other software (`prep.py`), which can change which weak clusters survive.
- The common regions are spheres at the printed peaks, as the conjunction does not give them.
- The HRF, the form of the residual term, the single-trial estimator and the scaling of the PPI are assumptions, with every reading shown.
- Invalid trials are found by the placement rule only.

**The dataset.**
- It does not record whether the bucket was collected from the home position, so the paper's rule for invalid trials cannot be applied in full.
- The follow-up session with eye tracking is not in it.
- In two participants the noise levels do not alternate between runs, as the paper says they do. Their labels agree with their data.
- Two runs have 119 trials, not 120.
- The images have 44 slices, where the paper says 42.
- `onset`, `duration` and `trial_type` are not described. The onset is the bag drop, not the start of the trial."""
E
cat > write.py <<'E'
import yaml,textwrap,sys
RT=" C=yaml.safe_load(open(RT+"/claims/mcguire-2014.yaml")); CL={c["id"]:c for c in C["claims"]}
exec(open("text.py").read()); NB="reproduce_mcguire_2014.ipynb"; K={R_:"reproduced",P_:"partially_reproduced",N_:"not_reproduced"}
q=lambda s:s
outs=[]
Q={ # questions for the authors, added to the notes
"cpp-ru-bold-predictors-uncorrelated":"Question for the authors, which HRF was used.",
"fig3-cpp-bold":"Question for the authors, which HRF was used.",
"fig4b-ru-selective-positive":"Question for the authors, which HRF was used.",
"fig2c-reward-learning":"Question for the authors, whether invalid trials were left out of the behavioural regression.",
"behavior-cpp-ru-correlated":"Question for the authors, whether invalid trials were left out of the behavioural regression.",
"figs1b-noise-sensitivity":"Question for the authors, which other terms the Figure S1B model kept.",
"fig6a-residual-update-dmfc":"Question for the authors, how the residual update entered the GLM (signed, by the sign of the error, or as a rate).",
"fig6a-residual-clusters-not-model-factors":"Question for the authors, which test was used on the two regions and whether it was corrected.",
"fig6b-residual-in-common-rois":"Question for the authors, how the residual update entered the GLM and which test was used.",
"figs5-ppi-matched":"Question for the authors, which single-trial estimator was used and whether the amplitudes of the target regions were z-scored.",
"figs5-ppi-other-ru-regions":"The same question as for figs5-ppi-matched applies.",
"figs5b-ppi-by-region":"The same question as for figs5-ppi-matched applies.",
"fig5b-individual-differences-normative":"Question for the authors, how the values of a region were combined and which HRF was used.",
"fig5b-dmfc-correlation":"The same question as for fig5b-individual-differences-normative applies.",
"fig5c-individual-differences-reward":"Question for the authors, which HRF was used, as the outcome depends on it.",
"fig6c-dmfc-bold-model-fit":"Question for the authors, which single-trial estimator was used and how inferior and superior peaks were told apart.",
"fig6c-dmfc-bold-coefficients":"The same question as for fig6c-dmfc-bold-model-fit applies.",
"common-rois-bold-model-fit":"Question for the authors, which single-trial estimator was used.",
"common-rois-bold-coefficients":"Question for the authors, which single-trial estimator was used.",
"figs4-common-rois-beyond-error-size":"Question for the authors, whether the prediction error was the participant's or the model's, which HRF was used and which test."}
assert all(c in Q for c in T if T[c][3])
for c in order:
    if c in B: o=dict(claim=c,outcome="blocked",blocked_by=B[c][0],notebook=NB,output=B[c][2],notes=B[c][1])
    else:
        r,t,dv,a,m=T[c]; o=dict(claim=c,outcome=K[r],notebook=NB,output="claim:"+c)
        if m is not None: o["measured"]=m
        if a: o["assumed"]=True
        o["notes"]=t+(" "+Q[c] if c in Q else "")
        if dv: o["deviations"]=dv
    outs.append(o)
F=[
dict(kind="data_missing",severity="major",statement="The events files do not record whether the bucket was collected from the home position. The paper counts a trial without it as invalid and models it, and the next trial, with regressors of their own. By the files' other rule 20 participants have no invalid trial, where the paper has 18. A column with this flag would allow the paper's first-level model to be repeated.",output="finding-home-position"),
dict(kind="data_missing",severity="major",statement="The follow-up session of 13 participants outside the scanner (four runs, with eye tracking in 10) is not in the dataset, and the paper names no other archive for it. Figures S3 and S4 cannot be tested.",output="finding-follow-up"),
dict(kind="other",about="data",severity="minor",statement="The paper says runs alternate between low and high noise. In two participants they do not (hu2138 has SD 25, 25, 10, 10 and ll2026 has 25, 25, 10, 25). The spread of the outcomes agrees with the labels in every run, so the labels are right. ll2026 has three high-noise runs and one low-noise run.",output="finding-noise-order"),
dict(kind="other",about="data",severity="minor",statement="Two of 128 runs have 119 trials, where the paper says 120. In bd484 run 1 the first onset is 4.24 s, about 0.8 s later than usual, and in bh2044 run 3 there is a gap of 6.05 s after trial 25. Nothing in the files explains either.",output="finding-missing-trials"),
dict(kind="other",about="data",severity="minor",statement="The functional images have 44 slices, and the sidecar lists 44 slice times, where the paper says 42.",output="finding-slices"),
dict(kind="metadata_insufficient",severity="minor",statement="task-changepoint_events.json does not describe onset, duration or trial_type. The onset is the time of the bag drop, not the start of the trial 3 s before it, as the first onsets (from 3.21 s) and the response in visual cortex show. The duration is 1.6 s in every row and trial_type holds one value, so neither marks the events of a trial.",output="finding-home-position"),
dict(kind="methods_unavailable",statement="The paper does not say which HRF was used in the GLM ('an HRF', and 'a canonical HRF' in the Figure S2 legend). The outcomes of five claims differ between AFNI's BLOCK, AFNI's GAM and the double gamma. Which one was it, and with which parameters?"),
dict(kind="methods_unavailable",statement="It is not clear how the residual update entered the GLM. The Methods say the residual of the behavioural regression, the Results describe a learning rate higher or lower than predicted. Effects in DMFC appear only when the residual is multiplied by the sign of the prediction error. Was this done, or was the residual divided by the error, or used as it stands?"),
dict(kind="methods_unavailable",statement="The single-trial amplitudes cite Mumford et al. (2012), who compare several estimators. Was one GLM fitted per trial (LSS) or one with a regressor per trial (LSA)? The PPI by region and the fits of Figure 6C differ between them."),
dict(kind="methods_unavailable",statement="The Figure S5 legend does not say whether the amplitudes of the common regions were z-scored, or whether the matched and mismatched terms were summed or averaged. The printed contrast of 0.031 depends on both."),
dict(kind="methods_unavailable",statement="The behavioural regression leaves open whether invalid trials were left out. The printed p < 0.001 for reward and r2 of 0.64 between the CPP and RU coefficients come out only without them. Were they left out?"),
dict(kind="methods_unavailable",statement="The Figure S1B legend names three terms of interest but not the other terms of the model. The printed values come out when the fixed rate, RU and reward terms are kept, and not when only the intercept and edge term are. Were they kept?"),
dict(kind="methods_unavailable",statement="The paper does not say how the values in a region of interest were combined over voxels, which test was used for the regions of Figure 6A and 6B, or how the inferior and superior DMFC peaks were told apart when one participant was left out. The text of the accepted manuscript also gives no coordinates for the two DMFC clusters."),
]
five=[c for c in T if "HRF" in " ".join(Q.get(c,"")) ]
for f in F:
    if "output" in f: f["notebook"]=NB; f["output"]=f.pop("output")
A=dict(schema_version=3,id="mcguire-2014-01",datasets=[dict(archive="openneuro",id="ds003772",version="1.0.1",doi="10.18112/openneuro.ds003772.v1.0.1",relation="primary")],paper="doi:10.1016/j.neuron.2014.10.013",date="@DATE@",entry="mcguire-2014",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/53058286685")),
 inputs=[dict(what="FSL's MNI152 template at 2 mm (T1w.nii.gz, desc-brain_T1w.nii.gz and desc-brain_mask.nii.gz), the target of the registration, as the paper registers to MNI with FSL. Pinned by the MD5 of each file in prep.py, as the addresses carry no version.",source="TemplateFlow, https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/"),
  dict(what="Harvard-Oxford cortical and subcortical atlases at 2 mm, 25% threshold (atlas-HOCPAL_desc-th25_dseg.nii.gz and atlas-HOSPA_desc-th25_dseg.nii.gz), used to locate the regions the paper gives in words only. Pinned by MD5 in prep.py.",source="TemplateFlow, https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/")],outcomes=outs,findings=F)
txt=yaml.safe_dump(A,sort_keys=False,width=100,allow_unicode=True).replace("'@DATE@'","2026-12-31")
open(RT+"/attempts/mcguire-2014-01.yaml","w").write(txt)
E_=dict(schema_version=1,name="mcguire-2014",type="reproduction",title="Influences on learning rate in a changing environment (McGuire et al. 2014)",
 description="Tests the findings of McGuire, Nassar, Gold and Kable (2014) on OpenNeuro ds003772, which holds the scans and task events of 32 participants in a predictive inference task. It fits the behavioural model, preprocesses the fMRI data from the raw images, maps the effects of change-point probability, relative uncertainty and reward value, and tests the common regions, the residual learning rate, connectivity and individual differences. The follow-up eye-tracking session is not in the dataset.",
 license="Apache-2.0",notebooks=[dict(path=NB,title="Reproducing McGuire et al. (2014) from OpenNeuro ds003772",runtime_minutes=46)],helpers=["prep.py","model.py","regions.py"],
 related=[dict(id="openneuro:ds003772/1.0.1",relation="uses_data"),dict(id="doi:10.1016/j.neuron.2014.10.013",relation="reproduces")])
import os
p=RT+"/entries/mcguire-2014/entry.yaml"; old=yaml.safe_load(open(p)) if os.path.exists(p) else {}
if "python" in old: E_["python"]=old["python"]
open(p,"w").write(yaml.safe_dump(E_,sort_keys=False,width=100))
open(RT+"/entries/mcguire-2014/requirements.in","w").write("antspyx\nmatplotlib\nnibabel\nnumba\nnumpy\npandas\nscikit-image\nscipy\n")
open(RT+"/entries/mcguire-2014/README.md","w").write(f"""# McGuire, Nassar, Gold & Kable (2014) from OpenNeuro ds003772

Tests the findings of [McGuire et al. (2014)](https://doi.org/10.1016/j.neuron.2014.10.013) on
[OpenNeuro ds003772](https://openneuro.org/datasets/ds003772/versions/1.0.1), which holds the scans
and task events of 32 participants in a predictive inference task.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| {SHORT(c)} | {state(c)} |" for c in order)+f"""

{SENT}

Checks made on the data: counts of participants, runs and trials; age and sex against the paper; the
noise label of each run against the spread of its outcomes; change points against changes of the
state; repeated runs; image shapes and slice times; and the clock of the events against the images.

The paper used FSL and AFNI, which cannot be installed from PyPI into a locked environment, so the
preprocessing steps are done with other software, listed in `prep.py`. The attempt record, with the
reasons and the differences from the paper's method, is
[`attempts/mcguire-2014-01.yaml`](../../attempts/mcguire-2014-01.yaml).

- `reproduce_mcguire_2014.ipynb`: the analysis. It takes about 45 minutes, half of it preprocessing
  the raw images, and about 12 GB of memory.
- `prep.py`: reading the snapshot and preprocessing one participant in memory.
- `model.py`: the normative model, the behavioural regression, the first-level designs and the
  cluster-mass permutation test.
- `regions.py`: the printed peaks, the rules for a region being found, and the region analyses.
""")
all_=open("text.py").read()+txt
import re
print("dashes",[x for x in "—–" if x in all_],"rather",len(re.findall(r"\brather\b",all_)))
def walk(o,p=""):
    if isinstance(o,dict): [walk(v,p+"/"+k) for k,v in o.items()]
    elif isinstance(o,list): [walk(v,p) for v in o]
    elif isinstance(o,str) and ": " in o: print("colon",p,o[:80])
walk(A); walk(E_); import collections as cc; print(cc.Counter(o["outcome"] for o in outs),len(outs))
E
python3 - <<'E'
s=open("build.py").read()
a='md(HEADER)\n'
assert s.count(a)==1
s=s.replace(a,a+"code('''\nimport re, prep\nfiles = prep.snapshot_files()                       # OpenNeuro ds003772, snapshot 1.0.1\nread = {n: f['id'] for n, f in files.items() if re.search('_(bold|events)[.](nii[.]gz|tsv|json)$|_T1w[.]nii[.]gz$|/fmap/|^participants[.]tsv$', n)}\nprint(len(read), 'files read, with the id of each'); print(chr(10).join(f'{n}  {i}' for n, i in read.items()))\n''')\n")
i=s.index("READ = {n:"); j=s.index("\n",i); s=s[:i]+s[j+1:]
s=s.replace("files = prep.snapshot_files()                       # OpenNeuro ds003772, snapshot 1.0.1\nOUT","OUT")
open("build.py","w").write(s)
E
v/bin/python write.py && v/bin/python build.py final && cd  && PATH=$TMPDIR/w/v/bin:$PATH python tools/entry.py lock entries/mcguire-2014 2>&1 | tail -5; PATH=$TMPDIR/w/v/bin:$PATH python tools/entry.py check entries/mcguire-2014 2>&1 | tail -20; git status --short | grep -v "^?? \.\(b\|g\|m\|v\|i\|z\|p\|r\)"; date -u
```

**Agent calls Bash**

```bash
cd  sed -n 30,60p docs/archives/openneuro.md; free -g | head -2; df -h $TMPDIR | tail -1; grep -n "fmap" entries/mcguire-2014/prep.py | head
```

```
dashes [] rather 0
Counter({'reproduced': 24, 'partially_reproduced': 11, 'not_reproduced': 4, 'blocked': 3}) 42
wrote mcguire-2014/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
?? attempts/mcguire-2014-01.yaml
?? entries/mcguire-2014/
?? scripts
Fri Jan  1 02:19:42 UTC 2027
```

````
`snapshot_size_gb` does not).
- **Reading.** Everything is public, with no account. List a snapshot's files
  by POSTing a query to `https://openneuro.org/crn/graphql`:

  ```graphql
  { snapshot(datasetId: "ds002778", tag: "1.0.5") {
      description { Name ReferencesAndLinks HowToAcknowledge }
      files(recursive: true) { filename size annexed directory id urls } } }
  ```

  Each file's `urls[0]` is pinned to that snapshot: a large (git-annex) file is
  an S3 object version in the public bucket `openneuro.org` (us-east-1),
  `https://s3.amazonaws.com/openneuro.org/<id>/<path>?versionId=<version>`,
  sometimes under another dataset's prefix when the file is shared; a small
  file kept in git (TSV, JSON, README) may instead be
  `https://openneuro.org/crn/datasets/<id>/objects/<git blob>?filename=<path>`.
  Use the URL as given. Read TSV and JSON files whole
  (`pandas.read_csv(url, sep="\t")`, `json.load`); open large files with
  `fsspec.open(url, block_size=2**20)`, which reads ranges of the S3 object
  version, and read only what a claim needs (`mne` reads EDF and BDF headers,
[... 23 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/w; set -e; cat > patch2.py <<'E'
s=open("build.py").read()
def after(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,a+b)
def before(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b+a)
# PPI and single-trial amplitudes with the two other HRFs
after('CPP x aPFC -0.011 p = 0.002");','''
AMPH = {(hh, me): dict(zip(subs, RG.each(lambda s: M.single_trials(RG.F[s], np.column_stack([TS["spheres", hh][s], tp[s]]), hh, "a", "a", me, True)))) for hh in ("GAM", "DG") for me in ("LSS", "LSA")}
print("variant, the other HRFs (spheres, CPP, RU and reward removed, amplitudes as measured): contrast of matched and mismatched terms"); CH = {}
for (hh, me), am in AMPH.items():
    for n in ("aPFC", "parietal", "cerebellum"): CH[hh, me, n] = contrast(np.array([R.ppi(RG.F[s], am[s][:, :7], am[s][:, [7, 7 + PN.index(n)]], standard=False) for s in subs]))
    print("  ", hh, me, {n: f"{np.median(CH[hh, me, n].mean(1)):.3f} (p {M.signed_rank(CH[hh, me, n].mean(1)):.4f})" for n in ("aPFC", "parietal", "cerebellum")})
''')
after('only the right parietal region survives");',''' print("variant, the other HRFs:", *[f"\\n   {hh} {me} " + str({n: round(M.signed_rank(CH[hh, me, 'aPFC'][:, j]), 4) for j, n in enumerate(R.NAMES)}) for hh, me in AMPH]);''')
after('print("threshold 0.05/7 = 0.0071; paper: left parietal alone, corrected p = 0.030");','''
for hh in ("GAM", "DG"): b = BET["spheres", (ad6[0], hh, *ad6[2:])][:, 3]; print("variant", hh, "O6a, medians above 0:", int((np.median(b, 0) > 0).sum()), "| signed-rank p", {n: round(M.signed_rank(b[:, j]), 4) for j, n in enumerate(R.NAMES)})
''')
before('verdict("fig6a-residual-clusters-not-model-factors"','''for hh in ("GAM", "DG"): b = roi_betas(ts, (ad6[0], hh, *ad6[2:])); print("variant", hh, "signed-rank p of CPP, RU, reward:", {n: [round(M.signed_rank(b[:, i, j]), 4) for i in range(3)] for j, n in enumerate(CL6)})
''')
before('verdict("common-rois-bold-model-fit"','''for (hh, me), am in AMPH.items():
    z, bt = added({s: v[:, :7] for s, v in am.items()}); CMH = globals().setdefault("CMH", {}); CMH[hh, me] = bt; print("variant", hh, me, "| median z", np.median(z, 0).round(3).tolist(), "| p", [round(M.signed_rank(z[:, j]), 4) for j in range(7)])
''')
before('verdict("common-rois-bold-coefficients"','''for k, b in CMH.items(): print("variant", *k, "| medians", np.median(b, 0).round(4).tolist(), "| p", [round(M.signed_rank(b[:, j]), 4) for j in range(7)])
''')
before('verdict("fig6c-dmfc-bold-model-fit"','''print("variant, the other HRFs, O6a:")
for hh in ("GAM", "DG"):
    Zr = resm[:, M.RES_READINGS.index((ad6[0], hh, *ad6[2:]))]; pk = {s: [G.xyz[np.flatnonzero(m)[t_[m].argmax()]] for m in (inf, sup)] for j, s in enumerate(subs) for t_ in [M.tmap(np.delete(Zr, j, 0))]}; ts = RG.series(lambda s: [R.sphere(G, p, 15) for p in pk[s]])
    for me in ("LSS", "LSA"): z, bt = added(dict(zip(subs, RG.each(lambda s: M.single_trials(RG.F[s], ts[s], hh, ad6[0], ad6[3], me))))); print("  ", hh, me, "| z inferior %.3f (p %.4f), superior %.3f (p %.4f)" % (np.median(z[:, 0]), M.signed_rank(z[:, 0]), np.median(z[:, 1]), M.signed_rank(z[:, 1])), "| coefficient p, inferior %.4f, superior %.4f" % (M.signed_rank(bt[:, 0]), M.signed_rank(bt[:, 1])))
''')
open("build.py","w").write(s)
E
cp build.py build_bak.py; v/bin/python patch2.py; v/bin/python build.py fast
time timeout 500 v/bin/jupyter nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.timeout=400 --output fast_out.ipynb dev.ipynb >/dev/null 2>&1
v/bin/python show.py fast_out.ipynb 0 400 > fast.txt; grep -n ERROR fast.txt || true; grep -n "variant" -A4 fast.txt | cut -c1-330 | grep -v "^--"; tail -2 fast.txt; cd  ls -la scripts | head; date -u
```

```
real	0m55.637s
user	1m45.165s
sys	0m5.007s
837:ERROR IndentationError unindent does not match any outer indentation level (<string>, line 25)
839:ERROR NameError name 'PR' is not defined
841:ERROR SyntaxError unterminated f-string literal (detected at line 6) (4160830421.py, line 6)
891:ERROR IndentationError unexpected indent (1053469334.py, line 10)
922:ERROR SyntaxError invalid syntax (603949107.py, line 7)
924:ERROR SyntaxError invalid syntax (2314144941.py, line 6)
601:=== 32 ['claim:behavior-variants-equivalent'] 1s
602-main effects  fixed 0.391 (p 2.0e-08)  cpp 0.527 (p 4.7e-10)  ru 0.296 (p 3.5e-06)  reward 0.020 (p 9.8e-04)
603-centred       fixed 0.519 (p 4.7e-10)  cpp 0.529 (p 4.7e-10)  ru 0.310 (p 1.5e-06)  reward 0.021 (p 6.1e-04)
604-low noise     fixed 0.468 (p 1.4e-07)  cpp 0.468 (p 4.7e-10)  ru 0.214 (p 1.5e-03)  reward 0.010 (p 6.6e-04)
605-high noise    fixed 0.418 (p 8.8e-09)  cpp 0.508 (p 4.7e-10)  ru 0.189 (p 6.8e-06)  reward 0.021 (p 6.1e-03)
624:--> behavior-variants-equivalent: reproduced
625-=== 35 ['claim:figs1a-trialwise-learning-rate'] 0s
626-                            reading      all   change    other     diff            p  trials    outcome
627-O4a, first trial not a change point 0.518954 0.924711 0.484841 0.398213 9.310000e-10   12062 reproduced
628-    O4a, first trial a change point 0.518954 0.925432 0.478049 0.405197 9.310000e-10   12062 reproduced
887:variant GAM signed-rank p of CPP, RU, reward: {'superior cluster': [np.float64(0.0205), np.float64(0.8465), np.float64(0.8177)], 'inferior, 15 mm sphere at the highest t': [np.float64(0.1386), np.float64(0.0001), np.float64(0.0002)]}
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; set -e; python3 - <<'E'
s=open("patch2.py").read()
s=s.replace("s=s.replace(a,a+b)","i=s.index(a)+len(a); s=s[:i].rstrip(';')+'\\n'+b.strip('\\n')+'\\n'+s[i:].lstrip(' ')")
s=s.replace("s=s.replace(a,b+a)","i=s.index(a); h=s[:i].rstrip(' ;\\n'); s=h+'\\n'+b.strip('\\n')+'\\n'+s[i:]")
i=s.index("after('only the right parietal"); j=s.index("\n",i)
s=s[:i]+"""after('only the right parietal region survives");','''for hh, me in AMPH: print("variant", hh, me, {n: round(M.signed_rank(CH[hh, me, "aPFC"][:, j]), 4) for j, n in enumerate(R.NAMES)})''')"""+s[j:]
s=s.replace("[round(M.signed_rank(b[:, i, j]), 4) for i in range(3)]","[round(float(M.signed_rank(b[:, i, j])), 4) for i in range(3)]")
s=s.replace("n: round(M.signed_rank(b[:, j]), 4)","n: round(float(M.signed_rank(b[:, j])), 4)").replace("[round(M.signed_rank(z[:, j]), 4)","[round(float(M.signed_rank(z[:, j])), 4)").replace("[round(M.signed_rank(b[:, j]), 4)","[round(float(M.signed_rank(b[:, j])), 4)").replace('{n: round(M.signed_rank(CH[hh, me, "aPFC"][:, j]), 4)','{n: round(float(M.signed_rank(CH[hh, me, "aPFC"][:, j])), 4)')
open("patch2.py","w").write(s)
E
cp build_bak.py build.py; v/bin/python patch2.py; v/bin/python build.py fast
timeout 500 v/bin/jupyter nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.timeout=400 --output fast_out.ipynb dev.ipynb >/dev/null 2>&1
v/bin/python show.py fast_out.ipynb 0 400 > fast.txt; grep -n ERROR fast.txt || true; grep -n "^variant\|^   GAM\|^   DG" fast.txt | cut -c1-360; tail -2 fast.txt; date -u
```

```
860:variant, the other HRFs (spheres, CPP, RU and reward removed, amplitudes as measured): contrast of matched and mismatched terms
861:   GAM LSS {'aPFC': '0.017 (p 0.0083)', 'parietal': '0.005 (p 0.4768)', 'cerebellum': '0.017 (p 0.0708)'}
862:   GAM LSA {'aPFC': '0.019 (p 0.0011)', 'parietal': '0.006 (p 0.2951)', 'cerebellum': '0.017 (p 0.0280)'}
863:   DG LSS {'aPFC': '0.008 (p 0.0708)', 'parietal': '0.005 (p 0.4883)', 'cerebellum': '0.013 (p 0.1024)'}
864:   DG LSA {'aPFC': '0.004 (p 0.0708)', 'parietal': '0.007 (p 0.3498)', 'cerebellum': '0.002 (p 0.3794)'}
907:variant GAM LSS {'R parietal': 0.0, 'L parietal': 0.1438, 'R insula': 0.4429, 'DMFC': 0.0125, 'L insula': 0.0216, 'R lat. PFC': 0.1024, 'PCC': 0.0945}
908:variant GAM LSA {'R parietal': 0.0069, 'L parietal': 0.057, 'R insula': 0.0678, 'DMFC': 0.0475, 'L insula': 0.115, 'R lat. PFC': 0.0184, 'PCC': 0.3794}
909:variant DG LSS {'R parietal': 0.0216, 'L parietal': 0.775, 'R insula': 0.6511, 'DMFC': 0.0156, 'L insula': 0.1195, 'R lat. PFC': 0.1658, 'PCC': 0.2865}
910:variant DG LSA {'R parietal': 0.1545, 'L parietal': 0.5119, 'R insula': 0.1336, 'DMFC': 0.4653, 'L insula': 0.3694, 'R lat. PFC': 0.0253, 'PCC': 0.5119}
958:variant GAM signed-rank p of CPP, RU, reward: {'superior cluster': [0.0205, 0.8465, 0.8177], 'inferior, 15 mm sphere at the highest t': [0.1386, 0.0001, 0.0002]}
959:variant DG signed-rank p of CPP, RU, reward: {'superior cluster': [0.0148, 0.5239, 0.678], 'inferior, 15 mm sphere at the highest t': [0.2699, 0.0001, 0.0008]}
977:variant GAM O6a, medians above 0: 6 | signed-rank p {'R parietal': 0.1838, 'L parietal': 0.0175, 'R insula': 0.1491, 'DMFC': 0.1106, 'L insula': 0.21, 'R lat. PFC': 0.8609, 'PCC': 0.0069}
978:variant DG O6a, medians above 0: 7 | signed-rank p {'R parietal': 0.2618, 'L parietal': 0.0036, 'R insula': 0.4653, 'DMFC': 0.2539, 'L insula': 0.2539, 'R lat. PFC': 0.9339, 'PCC': 0.0044}
993:variant, the other HRFs, O6a:
994:   GAM LSS | z inferior 0.724 (p 0.0088), superior 0.
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; set -e; cat > p3.py <<'E'
s=open("text.py").read()
def add(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,a+b)
add("negative but not significant (p = 0.21; p = 0.029 with z-scored amplitudes)."," The result depends on the HRF. With GAM the contrast is significant (p = 0.0083), and with the double gamma it is not (0.008, p = 0.071).")
add("so the absence is a narrow one."," With LSS the other two HRFs agree (parietal p = 0.48 and 0.49, cerebellum 0.071 and 0.10).")
add("survives in all LSS readings but one."," With GAM or the double gamma at most three regions are below 0.05.")
add("The residual map is the same under five seeds."," With the other two HRFs the effect of CPP in the superior cluster is there too (p = 0.021 and 0.015).")
add("mostly negative and none is significant."," With GAM only PCC survives (p = 0.0069), and with the double gamma left parietal and PCC do (p = 0.0036 and 0.0044).")
add("In the other three the superior region is significant too."," With GAM and the double gamma the inferior median is 0.69 to 0.75 (p < 0.012), near the printed 0.68, and the superior region is significant only with the double gamma and LSA.")
add("One region is significant in three of six readings, both in none."," With the other two HRFs the inferior region is never significant either (p = 0.10 to 0.62).")
add("All four combinations of estimator and region definition give a partial reproduction."," With the other HRFs and LSS four and five... ")
s=s.replace(" With the other HRFs and LSS four and five... "," With LSS the other two HRFs give five and four significant regions.")
add("in the overlap variant with LSS right parietal is significant (p = 0.048), with both insulae."," With LSS the other two HRFs also give left parietal and PCC but not right parietal.")
open("text.py","w").write(s)
w=open("write.py").read()
a="The outcomes of five claims differ between AFNI's BLOCK, AFNI's GAM and the double gamma."
assert a in w; w=w.replace(a,"The outcomes of several claims, such as fig3-cpp-bold, fig5c-individual-differences-reward and figs5-ppi-matched, differ between AFNI's BLOCK, AFNI's GAM and the double gamma."); open("write.py","w").write(w)
E
cp text.py text_bak.py; python3 p3.py; v/bin/python write.py; v/bin/python build.py final
cd  export PATH=$TMPDIR/w/v/bin:$PATH; python tools/entry.py lock entries/mcguire-2014 2>&1|tail -1; python - <<'E'
import nbformat; nb=nbformat.read("entries/mcguire-2014/reproduce_mcguire_2014.ipynb",4); print(len(nb.cells)); print(nb.cells[1].source[:900])
import ast
for c in nb.cells:
    if c.cell_type=="code": ast.parse(c.source)
E
date -u; time python tools/entry.py all entries/mcguire-2014 2>&1 | tail -25; date -u
```

```
dashes [] rather 0
Counter({'reproduced': 24, 'partially_reproduced': 11, 'not_reproduced': 4, 'blocked': 3}) 42
wrote mcguire-2014/requirements.lock.txt (Python 3.13, with hashes)
143
import re, prep
files = prep.snapshot_files()                       # OpenNeuro ds003772, snapshot 1.0.1
read = {n: f['id'] for n, f in files.items() if re.search('_(bold|events)[.](nii[.]gz|tsv|json)$|_T1w[.]nii[.]gz$|/fmap/|^participants[.]tsv$', n)}
print(len(read), 'files read, with the id of each'); print(chr(10).join(f'{n}  {i}' for n, i in read.items()))
Fri Jan  1 02:22:34 UTC 2027
Installed kernelspec registry-mcguire-2014 in executed/mcguire-2014/.venv/share/jupyter/kernels/registry-mcguire-2014
0 error(s)
pass  reproduce_mcguire_2014.ipynb  (1518 s)

real	25m33.064s
user	91m0.492s
sys	2m8.953s
Fri Jan  1 02:48:07 UTC 2027
```

**Agent**

The full run from raw data passed in 25.3 min. Now I'll compare every output with the development run and check each number in the conclusions against the executed outputs.

**Agent calls Bash**

```bash
cd $TMPDIR/w; X=executed/mcguire-2014; ls $X; v/bin/python show.py $X/reproduce_mcguire_2014.ipynb 0 400 > ex.txt; v/bin/python - <<'E'
import re
g=lambda f:[l for l in open(f).read().split("\n") if not l.startswith("===")]
a,b=set(g("dev.txt")),g("ex.txt")
new=[l for l in b if l not in a]; fast=set(g("fast.txt")); new=[l for l in new if l not in fast]
print(len(new)); print("\n".join(l[:200] for l in new if not re.match(r"sub-\w+/",l))[:6000])
# numbers in text
T={}; B={}; import yaml
C=yaml.safe_load(open("claims/mcguire-2014.yaml")); CL={c["id"]:c for c in C["claims"]}
exec(open("text.py").read())
txt=open("ex.txt").read()
secs={m[1]:m[2] for m in re.finditer(r"=== \d+ \['claim:([\w-]+)'\][^\n]*\n(.*?)(?=\n=== |\Z)",txt,re.S)}
print("sections",len(secs))
def nums(t): return [float(x) for x in re.findall(r"(?<![\w.])-?\d+\.?\d*(?:e-?\d+)?",t)]
for c,v in T.items():
    have=nums(secs[c]); bad=[]
    paper=nums(CL[c]["quote"]+str(CL[c].get("expected",""))+CL[c]["criterion"])
    for m in re.finditer(r"(?<![\w.])-?\d+\.\d+(?:e-?\d+)?",v[1]):
        s=m[0]; x=float(s); d=len(s.split(".")[1].split("e")[0]); tol=(0.5001*10**-d)*(10**int(s.split("e")[1]) if "e" in s else 1)
        if not any(abs(abs(h)-abs(x))<=tol+1e-12 for h in have): bad.append(s+("(paper)" if any(abs(abs(p)-abs(x))<1e-9 for p in paper) else ""))
    if bad: print(c,bad)
E
tail -50 ex.txt | head -48 >/dev/null; tail -2 ex.txt; grep -n "participants preprocessed" ex.txt
```

```
reproduce_mcguire_2014.ipynb
result.json
259
brain mask on the 3 mm grid: 67676 voxels
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; set -e; RT= cat > p4.py <<'E'
RT=""
def ed(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(f,"w").write(s)
ed(RT+"entries/mcguire-2014/prep.py",[('''    """Pool initialiser: nibabel and ANTs warn about the units of every image made in memory."""
    import logging, warnings
    logging.disable(logging.CRITICAL); warnings.filterwarnings("ignore")''','''    """Pool initialiser. ANTs prints a warning about the units of every image made in memory, so a worker's output is
    dropped. An error in a worker is still raised in the notebook."""
    null = os.open(os.devnull, os.O_WRONLY)
    os.dup2(null, 1); os.dup2(null, 2)''')])
ed(RT+"entries/mcguire-2014/regions.py",[('''print("outcome counts:", t.outcome.value_counts().to_dict());''','''print("outcome counts:", t.outcome.value_counts().to_dict(), "| by HRF:", {h: pd.Series([res[r][0] for r in res if r[1] == h]).value_counts().to_dict() for h in M.HRF});''')])
ed("text.py",[
("Left lateral occipital cortex, left anterior PFC and the right inferior frontal junction of Table 1 are not found.","The other six positive clusters of Table 1 are not found at the base reading, left lateral occipital cortex and left anterior PFC among them."),
("In 11 the parietal cluster is missing, which would be not reproduced,","In 11, all with the double gamma, the parietal cluster is missing, which would be not reproduced,"),
("With LSS the other two HRFs agree (parietal p = 0.48 and 0.49, cerebellum 0.071 and 0.10).","With LSS the other two HRFs agree (parietal p = 0.48 and 0.49, cerebellum 0.071 and 0.10, printed under figs5-ppi-matched), and with GAM and LSA the cerebellum is significant (p = 0.028)."),
("never significant either (p = 0.10 to 0.62).","never significant either (p = 0.10 to 0.62, printed under fig6c-dmfc-bold-model-fit)."),
("give five and four significant regions.","give five and four significant regions, and with LSA two and four."),
("also give left parietal and PCC but not right parietal.","also give left parietal and PCC but not right parietal. With the double gamma and LSA one median is negative."),
("Six medians are above 0.297;","Six medians are above 0.297 (0.33 less 10%);"),
])
ed("write.py",[("runtime_minutes=46","runtime_minutes=26"),("It takes about 45 minutes, half of it preprocessing\n  the raw images, and about 12 GB of memory.","It takes about 25 minutes, most of it preprocessing\n  the raw images, and about 12 GB of memory.")])
E
python3 p4.py; v/bin/python write.py; v/bin/python build.py final; cp $RT/entries/mcguire-2014/*.py .
cd $RT; export PATH=$TMPDIR/w/v/bin:$PATH; date -u
( m=0; while sleep 5; do u=$(free -m | awk '/Mem:/{print $3}'); [ $u -gt $m ] && m=$u && echo $m > $TMPDIR/w/peak.txt; done ) & MP=$!
time python tools/entry.py all entries/mcguire-2014 2>&1 | tail -8; kill $MP; cat $TMPDIR/w/peak.txt; date -u
cd $TMPDIR/w; v/bin/python show.py $RT/executed/mcguire-2014/reproduce_mcguire_2014.ipynb 0 400 > ex2.txt; diff <(grep -v "^===\|Warning: NIf" ex.txt) <(grep -v "^===\|Warning: NIf" ex2.txt) | cut -c1-300; grep -n "by HRF" ex2.txt | cut -c1-300; grep -c "Warning: NIf" ex2.txt || true
```

```
dashes [] rather 0
Counter({'reproduced': 24, 'partially_reproduced': 11, 'not_reproduced': 4, 'blocked': 3}) 42
Fri Jan  1 02:48:48 UTC 2027
Installed kernelspec registry-mcguire-2014 in executed/mcguire-2014/.venv/share/jupyter/kernels/registry-mcguire-2014
0 error(s)
pass  reproduce_mcguire_2014.ipynb  (1575 s)

real	26m33.077s
user	93m50.739s
sys	2m11.599s
10539
Fri Jan  1 03:15:21 UTC 2027
684c684
< participants preprocessed: 32 in 19.2 min
---
> participants preprocessed: 32 in 19.7 min
758c758
< outcome counts: {'reproduced': 24, 'partially_reproduced': 12}
---
> outcome counts: {'reproduced': 24, 'partially_reproduced': 12} | by HRF: {'BLOCK': {'partially_reproduced': 12}, 'GAM': {'reproduced': 12}, 'DG': {'reproduced': 12}}
[... 52 more lines not kept]
```

**Agent**

Both full runs gave identical results, with a memory peak of 10.5 GB. Last steps: confirm the record's outcomes match what the code printed, then run the check and the handover.

**Agent calls Bash**

```bash
cd  export PATH=$TMPDIR/w/v/bin:$PATH; python - <<'E'
import os,re,yaml
a=yaml.safe_load(open("attempts/mcguire-2014-01.yaml")); out={o["claim"]:o["outcome"] for o in a["outcomes"]}
t=open(os.environ["TMPDIR"]+"/w/ex2.txt").read(); v=dict(re.findall(r"--> ([\w-]+): (\w+)",t))
print(len(v),[k for k in v if v[k]!=out[k]],[k for k in out if k not in v]); print(a["date"],a["provenance"])
n=open("entries/mcguire-2014/README.md").read()+open("attempts/mcguire-2014-01.yaml").read(); print("**" in n, "—" in n)
E
grep -rn "—\|\brather\b" entries/mcguire-2014/*.py entries/mcguire-2014/*.ipynb entries/mcguire-2014/*.yaml | head
python tools/entry.py check entries/mcguire-2014 | tail -4; python tools/entry.py handover entries/mcguire-2014 | tail -5; ls -la executed/mcguire-2014/handover; git status --short | grep -v "^?? \."; git diff --stat; date -u
```

```
39 [] ['invalid-trial-rates', 'figs3-followup-behavior', 'figs4-saccades-track-error-size']
2026-12-31 {'kind': 'agent', 'accountable': {'name': 'CatalystNeuro'}, 'agent': {'harness': 'Claude Code', 'model': 'claude-opus-5-6', 'protocol': 'pilot-20'}, 'runner': {'platform': 'GitHub Actions', 'url': 'https://github.com/encorescience/encore-registry/actions/runs/53058286685'}}
False False
0 error(s)
wrote executed/mcguire-2014/handover
total 1152
drwxr-xr-x 2 runner runner    4096 Jan  1 03:16 .
drwxr-xr-x 4 runner runner    4096 Jan  1 03:15 ..
-rw-r--r-- 1 runner runner   63637 Jan  1 03:16 mcguire-2014.yaml
-rw-r--r-- 1 runner runner   16533 Jan  1 03:15 model.py
-rw-r--r-- 1 runner runner   22313 Jan  1 03:15 prep.py
-rw-r--r-- 1 runner runner   14021 Jan  1 03:15 regions.py
-rw-r--r-- 1 runner runner 1044167 Jan  1 03:15 reproduce_mcguire_2014.ipynb
?? attempts/mcguire-2014-01.yaml
?? entries/mcguire-2014/
?? scripts
Fri Jan  1 03:16:04 UTC 2027
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; set -e; RT= python3 - <<'E'
import re
s=open("text.py").read()
s=re.sub(r"\*\*([^*\n]+)\*\*",r"\1",s)
a="The first two are why three claims are blocked."; assert a in s
s=s.replace(a,"The missing home-position flag and the missing follow-up session are why three claims are blocked.")
open("text.py","w").write(s)
E
v/bin/python write.py; v/bin/python build.py final
v/bin/python - <<'E'
import nbformat,re
nb=nbformat.read("entries/mcguire-2014/reproduce_mcguire_2014.ipynb",4)
for i,c in enumerate(nb.cells):
    if c.cell_type=="markdown" and "**" in c.source and not c.source.startswith("**Result: "): print("bold",i,c.source[:80])
    if c.cell_type=="markdown" and i in (0,5) or c.source.startswith("## "): print(c.source[:700],"\n--")
E
cd $RT; export PATH=$TMPDIR/w/v/bin:$PATH
python tools/entry.py all entries/mcguire-2014 2>&1 | tail -3
python tools/entry.py handover entries/mcguire-2014 | tail -1
cd $TMPDIR/w; v/bin/python show.py $RT/executed/mcguire-2014/reproduce_mcguire_2014.ipynb 0 400 > ex3.txt; diff <(grep -v "^===" ex2.txt) <(grep -v "^===" ex3.txt) || true
cd $RT; python tools/entry.py check entries/mcguire-2014 | tail -1; grep -c "Result: " executed/mcguire-2014/handover/*.ipynb || true; git status --short | grep -v "^?? \."; date -u
```

```
dashes [] rather 0
Counter({'reproduced': 24, 'partially_reproduced': 11, 'not_reproduced': 4, 'blocked': 3}) 42
# McGuire, Nassar, Gold & Kable (2014) on OpenNeuro ds003772

Paper. McGuire, Nassar, Gold and Kable (2014), "Functionally Dissociable Influences on Learning Rate in a Dynamic Environment", Neuron, [doi:10.1016/j.neuron.2014.10.013](https://doi.org/10.1016/j.neuron.2014.10.013).

Dataset. [OpenNeuro ds003772](https://openneuro.org/datasets/ds003772/versions/1.0.1), snapshot 1.0.1, doi:10.18112/openneuro.ds003772.v1.0.1. The paper cites no version, so the most recent published snapshot is used. The only other one is 1.0.0, and 1.0.1 changes the references only. Files are read anonymously at the version-pinned addresses of the OpenNeuro API. Each file's `id`, its checksum, is printed by the fi 
--
## Setup and data check 
--
## Problems found in the data

Each cell shows one point where the files lack something, or differ from the paper's description. The missing home-position flag and the missing follow-up session are why three claims are blocked. 
--
## Behaviour

M1 gives CPP and RU from each run's outcomes. M2 is an ordinary regression of each participant's updates. Every claim is run under the readings of O1 (start of a run), O2 (edge term), O3 (reward coding) and O4 (invalid trials). A reading is written as four letters in that order, and `aaaa` is the base reading. Where a criterion says "under one reading", the outcome is the best one over the readings, and the counts of all outcomes are printed. 
--
## Imaging: preprocessing

[... 53 more lines not kept]
```

**Agent**

The attempt on `mcguire-2014` is finished and handed over for verification, with nothing committed. Of 42 claims, 24 are reproduced, 11 partially reproduced, 4 not reproduced and 3 blocked. I haven't verified my own work, as instructed.

## 1. Outcomes

"(A)" marks the 20 outcomes that rest on an assumption about a detail the paper leaves open.

| Claim | Outcome | Main numbers (paper in brackets) |
|---|---|---|
| fig2c-cpp-learning | Reproduced | 0.529 (0.53) |
| fig2c-ru-learning | Reproduced | 0.310 (0.32) |
| fig2c-fixed-learning-rate | Reproduced | 0.393 (0.39) |
| fig2c-reward-learning | Reproduced (A) | 0.021 (0.03); partial if invalid trials are kept |
| behavior-regression-fit | Reproduced | r2 0.969 (0.967) |
| behavior-bias-and-edge | Reproduced | intercept 0.305 (0.32) |
| behavior-variants-equivalent | Reproduced | all 16 readings |
| figs1a-trialwise-learning-rate | Reproduced | 0.52, 0.93, 0.48 (0.55, 0.94, 0.51) |
| figs1a-learning-rate-decays | Reproduced | rho -0.12 (-0.11) |
| figs1b-noise-sensitivity | Reproduced (A) | 0.46, 0.12, -0.20 (0.48, 0.11, -0.20) |
| behavior-cpp-ru-correlated | Reproduced (A) | r2 0.653 (0.64) |
| motor-amplitude-decoupled | Reproduced | r 0.014 (0.00) |
| invalid-trial-rates | Blocked, data_missing | home-position flag not in the files |
| hazard-rate-robust | Partial | 3 of 4 correlations; the fourth is 0.974 |
| cpp-ru-bold-predictors-uncorrelated | Reproduced (A) | r 0.107 (0.10) |
| fig3-cpp-bold | Reproduced (A) | partial with the HRF used for the other imaging claims |
| fig3-ru-bold | Partial | DMFC and left insula missing |
| fig3-reward-bold | Partial | DMFC and insula missing |
| fig4a-cpp-selective-positive | Reproduced | all 36 readings |
| fig4a-cpp-selective-negative | Reproduced | all 36 readings |
| fig4b-ru-selective-positive | Reproduced (A) | 23 of 36 readings |
| fig4b-ru-selective-negative | Partial | posterior cingulate missing |
| fig4e-reward-selective | Reproduced | all 36 readings |
| fig4cd-timecourses | Reproduced | peaks at 5 s and 10 s (5 and 10) |
| fig5a-three-way-conjunction | Not reproduced | only the parietal regions survive, plus right insula in 8 of 36 readings |
| fig5a-negative-conjunction | Reproduced | all 36 readings |
| figs5-ppi-matched | Reproduced (A) | 0.017, p 0.009 (0.031, p 0.002); p 0.071 with a double-gamma HRF |
| figs5-ppi-other-ru-regions | Reproduced (A) | p 0.26 and 0.084 (0.184 and 0.067) |
| figs5b-ppi-by-region | Reproduced (A), fragile | 2 of 16 readings |
| fig5b-individual-differences-normative | Not reproduced (A) | r2 0.265, p 0.32 (0.44, p < 0.030) |
| fig5b-dmfc-correlation | Not reproduced (A) | r 0.22 (0.47) |
| fig5c-individual-differences-reward | Reproduced (A) | p 0.11 (0.060); significant with the other two HRFs |
| fig6a-residual-update-dmfc | Partial (A) | superior cluster only |
| fig6a-residual-clusters-not-model-factors | Not reproduced (A) | CPP effect in the superior cluster, p 0.023 uncorrected |
| fig6b-residual-in-common-rois | Partial (A) | 6 of 7 positive, none survives correction |
| fig6c-dmfc-bold-model-fit | Partial (A) | right pattern, smaller values |
| fig6c-dmfc-bold-coefficients | Partial (A) | superior region only |
| common-rois-bold-model-fit | Partial (A) | 4 of 7 regions (6 of 7) |
| common-rois-bold-coefficients | Partial (A) | left parietal and PCC; right parietal missing |
| figs4-common-rois-beyond-error-size | Partial (A) | both terms in 4 of 7 regions |
| figs3-followup-behavior | Blocked, data_missing | follow-up session not in the dataset |
| figs4-saccades-track-error-size | Blocked, data_missing | no eye tracking in the dataset |

In the failed three-way conjunction, all three effects are positive near every printed peak before cluster correction (smallest t 3.09). The RU and reward clusters in DMFC have about 20 voxels and don't survive it. The overlap is weaker here than in the paper, not absent.

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Major:** the files don't record whether the bucket was collected from the home position.
- **Major:** the follow-up session, including eye tracking, is not in the dataset.
- **Minor:** noise levels don't alternate between runs in hu2138 and ll2026, although their labels agree with their data.
- **Minor:** two runs have 119 trials, not 120 (bd484 run 1 and bh2044 run 3).
- **Minor:** the images have 44 slices; the paper says 42.
- **Minor:** `onset`, `duration` and `trial_type` are undocumented. The onset is the bag drop, not the trial start.

**Main assumptions**
- FSL and AFNI are replaced by other software, listed in `prep.py`. This could change which weak clusters survive.
- The HRF is AFNI's BLOCK shape.
- The residual update is multiplied by the sign of the prediction error.
- Single-trial amplitudes come from one GLM per trial.
- The seven common regions are 33-voxel spheres at the Table 2 peaks.
- Invalid trials are left out of the behavioural regression.

**Questions for the paper's authors** (recorded as findings)
1. Which HRF was used?
2. In what form did the residual update enter the GLM?
3. Which single-trial estimator was used?
4. How were the PPI amplitudes and contrast scaled?
5. Were invalid trials left out of the behavioural regression?
6. Which other terms did the Figure S1B model keep?
7. How were voxels combined within a region, which tests were used, and how were the two DMFC peaks told apart?

I asked a reader nothing, because I found no misreading in the claims file.

## 3. Where the protocol was unclear

1. **Several readings.** The protocol gives two rules: a match under any reading, or the reading the paper best supports. Most criteria say "under one reading", so I took the best outcome, marked it as assumed where readings disagree, and reported the counts. This favours "reproduced", most clearly for `fig3-cpp-bold` and `figs5b-ppi-by-region`.
2. **Failed dependencies.** It covers claims that depend on a blocked claim, but not on one that is not reproduced. Nine claims need the seven common regions, so I used the printed peaks.
3. **Absence claims on a missing region.** The inferior DMFC cluster doesn't survive here. I tested a sphere in its place and didn't let it decide the outcome.
4. **Uninstallable software.** `not_runnable` could have blocked every imaging claim. I replaced the software and recorded it as a deviation.
5. **Seeds.** It doesn't say how five seeds combine with many readings. I ran all 36 map readings under the claim's seed, and three main ones under the other four.
6. **Unversioned outside files.** It asks for a DOI or a commit, but TemplateFlow addresses have neither. I pinned the files by MD5.
7. **File ids in the header.** There are several hundred, so the first code cell prints them instead.
8. **Severity of paper mismatches.** Nothing in the ratings fits a harmless difference such as the slice count. I rated these minor.

## 4. Runtime and failures

- The final run from raw data took 25 minutes, 19 of them preprocessing. Memory peaked at 10.5 GB for the whole machine in the previous run.
- Three full runs gave identical results, and `check` reports 0 errors.
- No claim was blocked for time.
- During development, the first image alignment was wrong in at least one participant and the fieldmap sign was reversed. I fixed both and reprocessed all 32 participants before any result reported here.

The record is `attempts/mcguire-2014-01.yaml`, the entry is `entries/mcguire-2014/`, and the verifier's files are in `executed/mcguire-2014/handover/`.

## End of run

82 turns, 214 minutes, $9.77 at API prices, result: success.
