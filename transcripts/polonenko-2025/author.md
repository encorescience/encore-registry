# polonenko-2025 · author · run 52688705271

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries entries/* docs docs/archives; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/polonenko-2025.yaml; cat README.md docs/design.md docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (156.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6578fbee-c899-4044-9763-d1b9ac26ff2c/tool-results/b0fqhx838.txt

Preview (first 2KB):
Wed Dec 30 06:05:48 UTC 2026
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
[... 149 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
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
 "file_path": "claims/polonenko-2025.yaml"
}
```

```
1	# Claims for Polonenko & Maddox (2025), eNeuro 12(4), ENEURO.0561-24.2025.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
3	# protocol as stated in docs/protocol.md.
4	#
5	# Text read: the paper as served by PubMed Central (PMC11974362, open access JATS, flattened to
6	# paper/10.1523-eneuro.0561-24.2025.txt), with main text, Methods, all figure legends, the reviewers'
7	# synthesis and the authors' response. The extended data are four figures (3-1 to 3-4). Their legends
8	# are in the text and their images were not supplied; no claim's value rests on them. No PDF was
9	# supplied, so no figure was seen and no value below is read off a figure.
10	#
11	# Code read: github.com/polonenkolab/peaky_snr at commit
12	# 0973db8833a380bb4ee626446bdc406e1cb03210. It holds the stimulus, experiment and analysis scripts and
13	# the raw behavioral files (data_beh_crm, not opened). It does not hold the script of the linear
14	# mixed models (a comment says they were run with lmer in R), its output, the picked peaks or the
15	# derived responses. Files used below: analysis_peaky_snr_eeg_regressors.py (preprocessing, ABRs),
16	# analysis_peaky_snr_plotting.py (peak picking, waveform SNR, slopes, correlations, figures; called
17	# "the plotting code"), analysis_peaky_snr_crm.py (behavior), convert_eeg_bids.py (layout of the
18	# deposit). The dataset's files were not looked at.
19	#
20	# Data the paper used. 25 participants (19 to 37 years, mean 23.4, SD 5.5; 16 female, 9 male), normal
[... 714 more lines not kept]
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

**Agent calls Glob**

```json
{
 "pattern": "paper/**"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Glob**

```json
{
 "pattern": "entries/fouke-2025/*"
}
```

```
entries/fouke-2025/README.md
entries/fouke-2025/reproduce_fouke_2025.ipynb
entries/fouke-2025/requirements.lock.txt
entries/fouke-2025/omr.py
entries/fouke-2025/entry.yaml
entries/fouke-2025/requirements.in
```

**Agent calls Bash**

```bash
date -u; wc paper/*; python3 -c "
t=open('paper/10.1523-eneuro.0561-24.2025.txt').read()
i=t.lower().find('materials and methods'); print(i,len(t)); print(t[i-200:i+34000])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat entry.yaml requirements.in README.md omr.py; cat ../../attempts/fouke-2025-01.yaml; ls ../../tools ../../schemas ../../papers/datasets/polonenko* ../../questions/polonenko* ../../papers/author-notes; cat ../../papers/datasets/polonenko*; nproc; free -g
```

```
<persisted-output>
Output too large (56.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6578fbee-c899-4044-9763-d1b9ac26ff2c/tool-results/bi1xt23n5.txt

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

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; cat > ls.py <<'E'
import json,urllib.request
q='{ snapshot(datasetId:"ds005408",tag:"1.0.1"){ created hexsha description{Name DatasetDOI ReferencesAndLinks HowToAcknowledge} files(recursive:true){filename size annexed id directory urls} } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r)); json.dump(d,open("ls.json","w"))
s=d["data"]["snapshot"]; f=[x for x in s["files"] if not x["directory"]]
print(s["description"],s["created"],len(f),sum(x["size"] for x in f)/1e9)
for x in f:
    n=x["filename"]
    if "/" not in n or "sub-01" in n: print(n,x["size"],x["id"])
import collections
print(collections.Counter((n["filename"].split("/")[0] if not n["filename"].startswith("sub") else "sub")+" "+n["filename"].split("_")[-1] for n in f if not n["filename"].startswith("stimuli")).most_common(60))
print([ (x["filename"],x["size"]) for x in f if x["filename"].startswith("stimuli")][:40])
q='{ dataset(id:"ds005408"){ snapshots{tag created} } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
print(urllib.request.urlopen(r).read())
E
python3 ls.py
```

```
{'Name': 'The effect of speech masking on the human subcortical response to continuous speech', 'DatasetDOI': 'doi:10.18112/openneuro.ds005408.v1.0.1', 'ReferencesAndLinks': ['Polonenko, M. J., & Maddox, R. K. (2025). The effect of speech masking on the human subcortical response to continuous speech. eNeuro 24 March 2025, 12 (4) ENEURO.0561-24.2025; https://doi.org/10.1523/ENEURO.0561-24.2025'], 'HowToAcknowledge': None} 2026-04-07T15:26:48.000Z 2248 40.639242571
CHANGES 89 89f75aa93a2cc45159a53dca1e0bbd61731eb632
README 4633 7f6283f283af2558a346ea524f923eb7413e9149
dataset_description.json 748 09715515882c851c0392248eb232a5edf107611d
.gitattributes 427 a8599a8e5fdb959624a4c8684c1aa55fb69f5522
participants.json 1721 168a9b5c691802cbe251e321660f285c80eb3f9b
participants.tsv 2010 b32a49cac3ee4cc1eff5f47aff1f01193042a213
task-peakysnr_eeg.json 612 579b5105cd9b131fb0ea12730b14bb1d7b1e4313
task-peakysnr_events.json 2079 4d9e166a1175cd00ee8bbedc4de1940da5aee55d
sub-01/sub-01_scans.tsv 92 c08090faae6cbb5bfa1eeb703f7f92d82077ec7a
sub-01/eeg/sub-01_task-peakysnr_run-01_channels.tsv 222 afe330436795affa00b526691789e3fc9ba63f1a
sub-01/eeg/sub-01_task-peakysnr_run-01_eeg.eeg 670568000 SHA256E-s670568000--d867dbc1c9f0c5ae1d8e237b33a658f33c1d1b7dc0cdf415ac724f39e48d958c.eeg
sub-01/eeg/sub-01_task-peakysnr_run-01_eeg.json 649 585a7b0047777fb1a08cbde1be2c9fdc3e0796b8
sub-01/eeg/sub-01_task-peakysnr_run-01_eeg.vhdr 1194 SHA256E-s1194--67405b8b2ac80248124907e8e27e7877c3e4cde6a6ece3c2f68cdfbd9bfd051b.vhdr
sub-01/eeg/sub-01_task-peakysnr_run-01_eeg.vmrk 1390388 SHA256E-s1390388--24d1d738277aafe2a4a9e5fdfab9196789e94c41fa88b437c93121080b551001.vmrk
sub-01/eeg/sub-01_task-peakysnr_run-01_events.tsv 158587 07d3a77ce4daa73323fa3ab531aca6b9118d4a66
[('sub channels.tsv', 29), ('sub eeg.eeg', 29), ('sub eeg.json', 29), ('sub eeg.vhdr', 29), ('sub eeg.vmrk', 29), ('sub events.tsv', 29), ('sub scans.tsv', 25), ('CHANGES CHANGES', 1), ('README README', 1), ('dataset_description.json description
[... 3 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6578fbee-c899-4044-9763-d1b9ac26ff2c/tool-results/bt2hudnq0.txt"
}
```

```
1	Wed Dec 30 06:05:55 UTC 2026
2	  260  8727 53345 paper/10.1523-eneuro.0561-24.2025.txt
3	6038 53102
4	king) increased. We also assessed how quickly those masking effects could be ascertained in individual listeners, which is critical for any measure that is a potential candidate for clinical use.
5	
6	## Materials and Methods
7	
8	## Human participants
9	
10	All experimental methods were approved by the University of Rochester Research Subjects Review Board. Participants gave informed consent before participating, were paid for their time, and had confirmed hearing thresholds of 20 dB HL or better at octave frequencies from 500 to 8,000 Hz in both ears. Twenty-five participants were recruited with ages from 19 to 37 years (mean ± SD of 23.4 ± 5.5 years) with 16 identifying as female and 9 as male.
11	
12	## Behavioral task
13	
14	While peaky speech preserves natural speech’s spectrotemporal structure and subjectively sounds very similar, it was important to confirm that masking effects were also similar (see next section for details of peaky speech construction). We conducted a listening task with speech-on-speech masking so that we could compare the speech reception thresholds of natural and peaky speech.
15	
16	We used the standard coordinate response measure (CRM) sentences as target speech ( Brungart, 2001 ), in a task based on Gallun et al. (2013) . Sentences were randomly chosen from any of the male talkers and had the call sign “Charlie.” The targets were presented at 65 dB SPL over Etymotic ER-2 earphones. The masker sounds were speech randomly selected from 150 ten-second segments from the five stories used as stimuli in the EEG task (described in the next section). They were then shortened to be the same length as the CRM sentence. Each masker was a combination of segments from three distinct talkers from the set of five added together. The sound level was limited to 80 dB SPL, which meant that the minimum (most difficult) target-to-masker ratio (TMR) te
[... 143 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6578fbee-c899-4044-9763-d1b9ac26ff2c/tool-results/bi1xt23n5.txt"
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
[... 1089 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > a.py <<'E'
import json,urllib.request,collections
f=json.load(open("ls.json"))["data"]["snapshot"]["files"]
U={x["filename"]:x["urls"][0] for x in f if not x["directory"]}
S={x["filename"]:x["size"] for x in f}
get=lambda n: urllib.request.urlopen(U[n]).read().decode()
for n in ["CHANGES","README","dataset_description.json","participants.json","participants.tsv","task-peakysnr_eeg.json","task-peakysnr_events.json"]: print("==",n); print(get(n))
p="sub-01/eeg/sub-01_task-peakysnr_run-01_"
for e in ["channels.tsv","eeg.json","eeg.vhdr"]: print("==",e); print(get(p+e))
print(get(p+"events.tsv")[:3500]); print(get(p+"eeg.vmrk")[:1500])
print([(n,S[n]/1e6) for n in U if n.endswith(".eeg")])
c=collections.defaultdict(lambda:[0,0])
import re
for n in U:
    if n.startswith("stimuli"):
        k=re.sub(r"\d+","#",n); c[k][0]+=1; c[k][1]+=S[n]/1e6
print(dict(c))
E
python3 a.py > a.txt; head -c 28000 a.txt
```

```
== CHANGES
1.0.1 2026-04-07
  - updated published citation
1.0.0 2024-12-10
  - initial data upload

== README

README
------
Details related to access to the data
-------------------------------------
Please contact the following authors for further information:
    Melissa Polonenko (email: [removed: an e-mail address]) [corresponding author]
    Ross Maddox (email: [removed: an e-mail address])

Overview
--------
This is the "peaky_snr" dataset for the paper by
Polonenko MJ & Maddox RK, with citation listed below.
[... 489 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; python3 - <<'E'
import json,urllib.request
C="0973db8833a380bb4ee626446bdc406e1cb03210"
d=json.load(urllib.request.urlopen(f"https://api.github.com/repos/polonenkolab/peaky_snr/git/trees/{C}?recursive=1"))
for x in d["tree"]: print(x["path"],x.get("size"),x["sha"])
import os
os.makedirs("code",exist_ok=True)
for x in d["tree"]:
    if x["path"].endswith((".py",".md")):
        open("code/"+x["path"].replace("/","__"),"wb").write(urllib.request.urlopen(f"https://raw.githubusercontent.com/polonenkolab/peaky_snr/{C}/"+urllib.parse.quote(x["path"])).read())
E
cat code/*regressors.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat code/*crm.py; cat code/*convert*.py | head -c 24000
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; wc code/*; head -c 29000 code/*plotting.py
```

```
<persisted-output>
Output too large (40.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6578fbee-c899-4044-9763-d1b9ac26ff2c/tool-results/bl29ajcuj.txt

Preview (first 2KB):
Wed Dec 30 06:06:22 UTC 2026
LICENSE 1500 a9e9d07acca7c5014f1b172f663613c3c2c3ab75
README.md 930 0dbe66a94b25e74cb3a683006b26869469183616
analysis_code None 6799f4183d197b207c60c19fc1c17f048dbe7403
analysis_code/analysis_peaky_snr_crm.py 5867 f3ae7d2dcc042eef8957835b6e6ced8f0384bbcb
analysis_code/analysis_peaky_snr_eeg_regressors.py 24836 e98b6932080d0512233a1436c4057664c2ce101a
analysis_code/analysis_peaky_snr_eeg_shuffled.py 11589 ef6ee13563bc341bc255c3a193df3eb249b8c5fc
analysis_code/analysis_peaky_snr_plotting.py 45786 66910686e0cc1d00010150726f2b94d1abe89379
analysis_code/compile_eeg_responses.py 4252 c274dd4e366ae014d83ca6d68bcdbd6ef77fa6f3
analysis_code/convert_eeg_bids.py 18435 58e97432f8ca117edd90c46beab95e046abedeb0
analysis_code/other_code_loops None c12b44bed37bb4d38c795e7767800427e6f6a6bd
analysis_code/other_code_loops/analysis_group_snr_eeg.py 4162 2e7ac6b736329bb3b7f180720aca989d971d385a
analysis_code/other_code_loops/analysis_peaky_snr_eeg_get_trials.py 7388 cfa5735b3fe4b018da8e125a6e9f85a19a29deff
analysis_code/other_code_loops/analysis_peaky_snr_eeg_regressors_loop.py 26567 57a6cb0de509669a5fcb5a75d3d449034f2930c0
analysis_code/other_code_loops/analysis_peaky_snr_eeg_shuffled_loop.py 11585 98d050648b74de7481dc4646752dffc01384377f
analysis_code/other_code_loops/compile_eeg_responses_all_regressors.py 4726 1c9563e343979ae6406e58e1aac70801745c19c6
[... 10 more lines not kept]
```

```
# -*- coding: utf-8 -*-
"""
Created on Tue May  7 14:11:28 2024

@author: mpolonen
"""

from expyfun.io import reconstruct_dealer, read_tab_raw, write_hdf5, read_hdf5
import numpy as np
import pathlib
from glob import glob
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
plt.ion()

# %% paths
src = pathlib.Path(__file__).parents[0].resolve().as_posix()
path_data = f'{src}/data/crm_beh/'
path_save = f'{src}/responses/crm/'
[... 616 more lines not kept]
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6578fbee-c899-4044-9763-d1b9ac26ff2c/tool-results/br4s661o3.txt

Preview (first 2KB):
    13    120    930 code/README.md
   177    529   5867 code/analysis_code__analysis_peaky_snr_crm.py
   637   2302  24836 code/analysis_code__analysis_peaky_snr_eeg_regressors.py
   334   1261  11589 code/analysis_code__analysis_peaky_snr_eeg_shuffled.py
  1178   4459  45786 code/analysis_code__analysis_peaky_snr_plotting.py
   127    397   4252 code/analysis_code__compile_eeg_responses.py
   458   2108  18435 code/analysis_code__convert_eeg_bids.py
   154    448   4162 code/analysis_code__other_code_loops__analysis_group_snr_eeg.py
   246    781   7388 code/analysis_code__other_code_loops__analysis_peaky_snr_eeg_get_trials.py
   656   2565  26567 code/analysis_code__other_code_loops__analysis_peaky_snr_eeg_regressors_loop.py
   334   1261  11585 code/analysis_code__other_code_loops__analysis_peaky_snr_eeg_shuffled_loop.py
   142    444   4726 code/analysis_code__other_code_loops__compile_eeg_responses_all_regressors.py
   183    763   6390 code/create_regressors__amp_models.py
    70    237   2174 code/create_regressors__create_regressors.py
    69    142   1853 code/create_regressors__ic_cn2018.py
   127    345   3989 code/create_regressors__stim_info.py
[... 32 more lines not kept]
```

**Agent**

The deposit looks complete: 25 participants, raw EEG, and all stimuli with pulse times. I'm now reading the paper's code for the exact processing.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6578fbee-c899-4044-9763-d1b9ac26ff2c/tool-results/bl29ajcuj.txt"
}
```

```
1	Wed Dec 30 06:06:22 UTC 2026
2	LICENSE 1500 a9e9d07acca7c5014f1b172f663613c3c2c3ab75
3	README.md 930 0dbe66a94b25e74cb3a683006b26869469183616
4	analysis_code None 6799f4183d197b207c60c19fc1c17f048dbe7403
5	analysis_code/analysis_peaky_snr_crm.py 5867 f3ae7d2dcc042eef8957835b6e6ced8f0384bbcb
6	analysis_code/analysis_peaky_snr_eeg_regressors.py 24836 e98b6932080d0512233a1436c4057664c2ce101a
7	analysis_code/analysis_peaky_snr_eeg_shuffled.py 11589 ef6ee13563bc341bc255c3a193df3eb249b8c5fc
8	analysis_code/analysis_peaky_snr_plotting.py 45786 66910686e0cc1d00010150726f2b94d1abe89379
9	analysis_code/compile_eeg_responses.py 4252 c274dd4e366ae014d83ca6d68bcdbd6ef77fa6f3
10	analysis_code/convert_eeg_bids.py 18435 58e97432f8ca117edd90c46beab95e046abedeb0
11	analysis_code/other_code_loops None c12b44bed37bb4d38c795e7767800427e6f6a6bd
12	analysis_code/other_code_loops/analysis_group_snr_eeg.py 4162 2e7ac6b736329bb3b7f180720aca989d971d385a
13	analysis_code/other_code_loops/analysis_peaky_snr_eeg_get_trials.py 7388 cfa5735b3fe4b018da8e125a6e9f85a19a29deff
14	analysis_code/other_code_loops/analysis_peaky_snr_eeg_regressors_loop.py 26567 57a6cb0de509669a5fcb5a75d3d449034f2930c0
15	analysis_code/other_code_loops/analysis_peaky_snr_eeg_shuffled_loop.py 11585 98d050648b74de7481dc4646752dffc01384377f
16	analysis_code/other_code_loops/compile_eeg_responses_all_regressors.py 4726 1c9563e343979ae6406e58e1aac70801745c19c6
17	create_regressors None 9595726137a2508620e3970d37acc0d11055d45f
18	create_regressors/amp_models.py 6390 ceaf2743af72169bb3aec31be76a78ad5aebb021
19	create_regressors/create_regressors.py 2174 257d96a3133e8e9300122de42f73708cb86b08bf
20	create_regressors/ic_cn2018.py 1853 57532305c05e28a4932eeb8ac8ba713ad17b9712
[... 925 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6578fbee-c899-4044-9763-d1b9ac26ff2c/tool-results/br4s661o3.txt"
}
```

```
1	    13    120    930 code/README.md
2	   177    529   5867 code/analysis_code__analysis_peaky_snr_crm.py
3	   637   2302  24836 code/analysis_code__analysis_peaky_snr_eeg_regressors.py
4	   334   1261  11589 code/analysis_code__analysis_peaky_snr_eeg_shuffled.py
5	  1178   4459  45786 code/analysis_code__analysis_peaky_snr_plotting.py
6	   127    397   4252 code/analysis_code__compile_eeg_responses.py
7	   458   2108  18435 code/analysis_code__convert_eeg_bids.py
8	   154    448   4162 code/analysis_code__other_code_loops__analysis_group_snr_eeg.py
9	   246    781   7388 code/analysis_code__other_code_loops__analysis_peaky_snr_eeg_get_trials.py
10	   656   2565  26567 code/analysis_code__other_code_loops__analysis_peaky_snr_eeg_regressors_loop.py
11	   334   1261  11585 code/analysis_code__other_code_loops__analysis_peaky_snr_eeg_shuffled_loop.py
12	   142    444   4726 code/analysis_code__other_code_loops__compile_eeg_responses_all_regressors.py
13	   183    763   6390 code/create_regressors__amp_models.py
14	    70    237   2174 code/create_regressors__create_regressors.py
15	    69    142   1853 code/create_regressors__ic_cn2018.py
16	   127    345   3989 code/create_regressors__stim_info.py
17	   451   1694  19478 code/exp_code__crm_beh_2stim.py
18	   419   1558  17801 code/exp_code__crm_beh_v2_used.py
19	   369   1232  13459 code/exp_code__exp_peaky_snr.py
20	   370   1229  13963 code/exp_code__exp_peaky_snr_v2.py
[... 752 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; tail -c +29000 code/*plotting.py
```

```
)
    fig.text(0.68, 0.98, 'C', fontweight='bold', va='top')
    # plt.savefig(f'{src}/plots/wave_v_lat&amp_%s.jpg' % regressors[ri], dpi=300)
    plt.savefig(f'{src}/plots/rkm/fig_wavevstats_normalized.tiff', dpi=dpi_export)

# %% SNR & CDF
snr_lims_ms = (4, 12)
r_noise, snrdb, t_to_0db, cdf = derive_cdf(w_speech_filt, *snr_lims_ms)

# snr
fig = plt.figure(figsize=(5, 2.5))
plt.subplot(122)
for ri, reg in enumerate(regressors[:1]):
    # plt.subplot(1, n_regress, ri + 1)
    plt.errorbar(snrs, snrdb.mean(0)[ri],
                 snrdb.std(0)[ri] / np.sqrt(n_subs),
                 marker=ms_v[0], color=colors_snr[-1], label='All talkers',
                 markeredgecolor='none')
    plt.errorbar(snrs, snrdb.mean(0)[ri] - 10 * np.log10(n_talkers),
                 snrdb.std(0)[ri] / np.sqrt(n_subs),
[... 409 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/entry.py | head -400; cat schemas/entry.schema.json; cat schemas/attempt.schema.json; cat entries/fouke-2025/reproduce_fouke_2025.ipynb | python3 -c "
import json,sys
nb=json.load(sys.stdin); print(nb['metadata'])
for c in nb['cells'][:8]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:2500]); print('---')"
```

```
<persisted-output>
Output too large (62.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6578fbee-c899-4044-9763-d1b9ac26ff2c/tool-results/b2zjw83a4.txt

Preview (first 2KB):
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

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
tied to the data:

[... 19 more lines not kept]
```

**Agent**

The code settles almost every processing detail. Next I check the stimulus files and behavioural logs, then the speed of the archive.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; which uv R; python3 -V; uv venv -q v 2>&1; uv pip install -q -p v numpy scipy pandas h5py fsspec aiohttp requests matplotlib statsmodels nbformat pyyaml 2>&1 | tail -3
cat > b.py <<'E'
import json,time,fsspec,h5py,requests,re,collections
f=json.load(open("ls.json"))["data"]["snapshot"]["files"]
U={x["filename"]:x["urls"][0] for x in f if not x["directory"]}
n="stimuli/speech/alice/alice_000_peaky_diotic_regress.hdf5"
print(U[n]); t=time.time()
with fsspec.open(U[n],block_size=2**17) as fh:
    h=h5py.File(fh); h.visititems(lambda k,o: print(k,getattr(o,'shape',''),getattr(o,'dtype',''),dict(o.attrs)))
    k=[k for k in h.keys()]; 
    p=[]; h.visititems(lambda k,o:p.append(o[:]) if 'pinds' in k and hasattr(o,'shape') else None); print(p[0][:10],p[0][-3:],len(p[0]))
print(time.time()-t)
u=U["sub-25/eeg/sub-25_task-peakysnr_run-01_eeg.eeg"]; t=time.time()
r=requests.get(u,headers={"Range":"bytes=0-104857599"}); print(r.status_code,len(r.content)/1e6/(time.time()-t),"MB/s")
import urllib.request,urllib.parse
C="0973db8833a380bb4ee626446bdc406e1cb03210"
s=urllib.request.urlopen(f"https://raw.githubusercontent.com/polonenkolab/peaky_snr/{C}/data_beh_crm/"+urllib.parse.quote("peaky_snr_crm_003_2021-06-23 09_51_46.385823.tab")).read().decode()
L=s.split("\n"); print(L[0]); c=collections.Counter(l.split("\t")[1] for l in L[1:] if "\t" in l); print(c)
for l in L:
    if "tracker" in l or "dealer" in l: print(l[:1500]); 
E
v/bin/python b.py | cut -c1-1500 | head -90
```

**Agent calls Bash**

```bash
sed -n 400,1200p tools/entry.py | grep -n "def \|errors.append\|problem" | head -80; ls entries | grep -i -E "polonenko|ds00" ; which python3; python3 -c "import nbformat,yaml,jsonschema"; cat schemas/attempt.schema.json | head -c 14000
```

```
Wed Dec 30 06:07:38 UTC 2026
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Python 3.13.18
https://s3.amazonaws.com/openneuro.org/ds005408/stimuli/speech/alice/alice_000_peaky_diotic_regress.hdf5?versionId=h6kE6Vn90I1jX8F1hKClNlj1bCwJsj3s
expyfun   {'TITLE': 'dict'}
expyfun/key_anm (2, 480000) float64 {'TITLE': 'ndarray'}
expyfun/key_audio (480000,) float64 {'TITLE': 'ndarray'}
expyfun/key_f0 (1,) float64 {'TITLE': 'float'}
expyfun/key_pinds (528,) int64 {'TITLE': 'ndarray'}
[12043 12448 12853 13259 13664 14068 14473 14876 15279 15680] [477695 478100 478498] 528
0.804539680480957
206 40.15383660559599 MB/s
# {"exp_name": "CRM", "audio_controller": {"TYPE": "sound_card", "SOUND_CARD_API": "ASIO", "SOUND_CARD_BACKEND": "rtmixer", "SOUND_CARD_NAME": "ASIO Fireface USB", "SOUND_CARD_FS": 48000, "SOUND_CARD_TRIGGER_ID_AFTER_ONSET": true, "SOUND_CARD_FIXED_DELAY": 0.0, "SOUND_CARD_TRIGGER_CHANNELS": 2}, "response_device": "keyboard", "stim_rms": 0.01, "stim_fs": 48000, "stim_db": 65, "noise_db": -Infinity, "output_dir": "C:[removed: a home directory path]/Code/Experiments/pip_speech_snr/data/", "window_size": [1920, 1080], "screen_num": 0, "full_screen": true, "force_quit": ["q"], "participant": "peaky_snr_crm_003", "monitor": null, "trigger_controller": "sound_card", "session": "001", "check_rms": null, "suppress_resamp": true, "version": "dev", "enable_video": false, "safe_flipping": null, "n_channels": 2, "trigger_duration": 0.01, "joystick": false, "verbose": true, "date": "2021-06-23 09_51_46.385823", "file": "C:\\Users\\Maddox\\Code\\Experiments\\pip_speech_snr\\crm_beh_v2.py", "version_used": "2.0.0.dev0"}
Counter({'screen_text': 12452, 'flip': 5104, 'Drift triggers were stamped at the folowing times: ': 520, 'mouseclick': 284, 'stop': 264, 'trial_id': 263, 'play': 263, 'crm_menu': 263, 'crm_response': 263, 'trial_ok': 263, 'tracker_3357280968-1624458503737622_respond': 28, 'tracker_1182428688-1624458073668622_respond': 27, 'tracker_3357238048-1624458503737622_respond': 27, 'tracker_
[... 80 more lines not kept]
```

```
76:def _local_data(code: str, start: int) -> bool:
89:def _derivation_checks(report: Report, where, code: str) -> None:
108:def python_of(entry_dir: Path) -> str:
122:def set_python(entry_dir: Path, version: str) -> None:
136:def lock(entry_dir: Path, version: str | None = None) -> int:
147:def tagged_outputs(notebook: Path) -> dict[str, str]:
162:def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
197:def file_hash(path: Path) -> str:
202:def entry_hash(entry_dir: Path) -> str:
216:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
234:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
292:def strip_conclusions(nb):
306:def handover(entry_dir: Path, output_dir: Path) -> int:
333:def main() -> int:
polonenko-2024
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "One attempt at reproducing the claims of a target",
  "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.",
[... 459 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; grep -n -i "stim\b\|stimuli\|broadband\|unaltered\|TrackerUD\|n_blocks\|alpha\|tmr\|db_" code/exp_code__crm_beh_v2_used.py | head -70; grep -n -i "flip\|stamp" code/exp_code__exp_peaky_snr_v2.py | head -40
```

```
Wed Dec 30 06:07:53 UTC 2026
11:from expyfun.stimuli import (crm_prepare_corpus, crm_info, crm_response_menu,
13:                             TrackerBinom, TrackerDealer, TrackerUD)
22:crm_path = 'C:[removed: a home directory path]/Code/Experiments/pip_speech_snr/stimuli/'
34:stimuli = ['unaltered', 'broadband']
35:n_stimuli = len(stimuli)
76:       for si in stimuli]  # note: took out crm_path +
80:#maskers = np.zeros((n_stimuli, len(stories), n_trials_stories,
83:#for si, stimulus in enumerate(stimuli):
86:#            if stimulus == 'unaltered':
87:#                stim = 'x'
89:#                stim = 'x_play_single'
91:#                    crm_path + masker_root.format(story, story, ti))[stim]
105:# MAIN EXPERIMENT (SNR/TMR) TRACKER PARAMETERS
117:start_value = [10] * n_stimuli  # Note: TMR in dB (with 2 maskers, SNR = TMR-3)
131:alpha = 0.01
138:# passed_train = n_stimuli * [False]
153:instructions_tmr = '''You will hear {} talkers.
232:    ec.screen_prompt(instructions_tmr, max_wait=max_wait, wrap=wrap,
234:    # training for TMR experiment
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd  mkdir -p entries/polonenko-2025; cat > entries/polonenko-2025/peaky.py <<'E'
"""Loading, response derivation and wave V measures for OpenNeuro ds005408 (snapshot 1.0.1).

Polonenko & Maddox (2025), eNeuro 12(4), ENEURO.0561-24.2025, doi:10.1523/eneuro.0561-24.2025.

The dataset holds two-channel EEG at 10 kHz (FCz to each earlobe) of 25 participants listening to
"peaky" speech from 1, 2, 3 or 5 talkers, and each 10 s stimulus file with the sample indices of its
glottal pulses (`pinds`, at 48 kHz). Everything is streamed into memory; nothing is written to disk.

Where the parameters come from. "Claims" is claims/polonenko-2025.yaml, whose opening comment gives
the methods common to the claims (A, B, C). "Code" is github.com/polonenkolab/peaky_snr at commit
0973db8833a380bb4ee626446bdc406e1cb03210 (`CODE_COMMIT`).

- EEG filters, epochs, deconvolution, trial weights, clock correction: claims A (Methods,
  "Preprocessing and ABR TRF calculation"; code, analysis_peaky_snr_eeg_regressors.py).
- Tube delay 0.9 ms: Methods, "Recording". The code uses 0.8 ms, as do the onsets in the dataset's
  events.tsv files. Raw triggers are used here, so that the delay is applied once.
- Files of one participant are joined before filtering, each less its own first sample: code.
- ABR bandpass 150 to 2000 Hz, causal, first order: claims A. Variant 1500 Hz: code (claims B3).
- Wave V picking from 6.8 to 11.5 ms on the ABR low-passed at 500 Hz, zero phase, first order run
  forward and backward: claims B. Both ends of the window are included, a standard choice; no pick
  can move by more than one sample for it.
- Waveform SNR and its extrapolation to 0 dB: claims, fig5b-waveform-snr and
  fig5a-fast-recording-clean-to-minus3 (Methods, "ABR analysis"; code, derive_cdf).
- Mixed models: claims C. `Lmm` follows the definitions of lme4 (REML, relative covariance factor)
  and lmerTest (Satterthwaite degrees of freedom, type III and type I tests), which the locked
  Python environment cannot install, as they are R packages.
- Behavioural thresholds: claims, fig2-peaky-thresholds-same (Methods, "Behavioral task"; code,
  analysis_peaky_snr_crm.py).
"""

from __future__ import annotations

import io
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote

import fsspec
import h5py
import numpy as np
import pandas as pd
import requests
import scipy.fft as sfft
import scipy.signal as sig
from scipy import optimize, stats

DATASET = "ds005408"
SNAPSHOT = "1.0.1"
CODE_COMMIT = "0973db8833a380bb4ee626446bdc406e1cb03210"
CODE_REPO = "polonenkolab/peaky_snr"

STORIES = ["alice", "peterpan", "pinocchio", "timemachine", "wizardofoz"]
SNRS = ["clean", "0 dB", "-3 dB", "-6 dB"]
N_TALKERS = np.array([1, 2, 3, 5])
LOG2N = np.log2(N_TALKERS)

FS = 10_000            # EEG sampling rate, Hz
FS_STIM = 48_000       # stimulus sampling rate, Hz
DUR = 10               # trial length, s
STAMP_DUR = 9.98       # nominal time from start to end trigger, s (code)
N_PRE = N_POST = FS    # 1 s before the stimulus and 1 s after it (Methods)
N_EPOCH = DUR * FS + N_PRE + N_POST
TUBE_SAMPLES = 9       # 0.9 ms (Methods)
T_MS = np.arange(-N_PRE, N_POST) / FS * 1e3

V_WINDOW = (6.8, 11.5)     # ms (Methods)
V_WINDOW_CODE = (7.0, 10.8)
SNR_WINDOW = (4.0, 12.0)   # ms (Methods)
NOISE_SPAN = (-480.0, -20.0)  # ms (code, derive_cdf)
MIN_PER_CONDITION = 30.0


# ---------------------------------------------------------------- archive

def _get(url: str, headers: dict | None = None, tries: int = 6) -> bytes:
    for attempt in range(tries):
        try:
            r = requests.get(url, headers=headers or {}, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if attempt == tries - 1:
                raise
            time.sleep(2 ** attempt)


def list_files() -> pd.DataFrame:
    """Every file of the pinned snapshot: size, id (checksum) and the URL pinned to it."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, SNAPSHOT))
    for attempt in range(6):
        try:
            r = requests.post("https://openneuro.org/crn/graphql", json={"query": query}, timeout=120)
            r.raise_for_status()
            files = r.json()["data"]["snapshot"]["files"]
            break
        except (requests.RequestException, KeyError, TypeError):
            if attempt == 5:
                raise
            time.sleep(2 ** attempt)
    rows = [{"filename": f["filename"], "size": int(f["size"]), "id": f["id"], "url": f["urls"][0]}
            for f in files if not f["directory"]]
    return pd.DataFrame(rows).set_index("filename").sort_index()


def read_tsv(files: pd.DataFrame, name: str) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(_get(files.url[name])), sep="\t", keep_default_na=False,
                       encoding="utf-8-sig")


def read_text(files: pd.DataFrame, name: str) -> str:
    return _get(files.url[name]).decode("utf-8-sig")


def load_pulses(files: pd.DataFrame, workers: int = 24) -> dict[str, np.ndarray]:
    """Glottal pulse indices (48 kHz samples from trial onset) of every speech file, by file name."""
    names = [n for n in files.index if n.startswith("stimuli/speech/") and n.endswith(".hdf5")]

    def one(name):
        for attempt in range(6):
            try:
                with fsspec.open(files.url[name], block_size=2 ** 16) as fh, h5py.File(fh, "r") as h:
                    return name.removeprefix("stimuli/"), h["expyfun/key_pinds"][:]
            except Exception:
                if attempt == 5:
                    raise
                time.sleep(2 ** attempt)

    with ThreadPoolExecutor(workers) as pool:
        return dict(pool.map(one, names))


# ---------------------------------------------------------------- EEG

def eeg_filter() -> np.ndarray:
    """1 to 2000 Hz first-order Butterworth, then notches at 60, 180 ... 1740 Hz, 5 Hz wide."""
    sos = [sig.butter(1, [1.0, 2000.0], btype="bandpass", fs=FS, output="sos")]
    for f in np.arange(60, 1801, 120):
        b, a = sig.iirnotch(f, f / 5.0, fs=FS)
        sos.append(np.r_[b, a][None])
    return np.concatenate(sos)


def bandpass(w: np.ndarray, high: float = 2000.0, low: float = 150.0) -> np.ndarray:
    b, a = sig.butter(1, [low, high], btype="bandpass", fs=FS)
    return sig.lfilter(b, a, w, axis=-1)


def lowpass500(w: np.ndarray) -> np.ndarray:
    b, a = sig.butter(1, 500.0, btype="lowpass", fs=FS)
    return sig.filtfilt(b, a, w, axis=-1)


def read_triggers(text: str) -> np.ndarray:
    """(0-based sample, value) of every trigger in a .vmrk file; values are 1, 2, 4 and 8."""
    found = re.findall(r"^Mk\d+=Stimulus,S\s*(\d+),(\d+),", text, flags=re.M)
    return np.array([(int(pos) - 1, int(value)) for value, pos in found], dtype=np.int64)


def decode_triggers(trig: np.ndarray, flip: bool) -> pd.DataFrame:
    """Trial information in the triggers after each start (code, convert_eeg_bids.py).

    One bit says clicks or speech, two the condition, then nine per story its file number (511 for
    none). From participant 7 on a last bit says whether the audio's polarity was inverted.
    """
    rows = []
    n_bits = 1 + 2 + 9 * 5 + int(flip)
    for i in np.flatnonzero(trig[:, 1] == 1):
        bits = trig[i + 1:i + 1 + n_bits, 1]
        ok = len(bits) == n_bits and np.isin(bits, [4, 8]).all()
        row = {"sample": trig[i, 0], "complete": ok}
        if ok:
            b = (bits >> 3).astype(int)
            num = lambda x: int("".join(map(str, x)), 2)
            row.update(speech=b[0], cond=num(b[1:3]), flip=b[-1] if flip else -1,
                       **{f"tok{s}": num(b[3 + 9 * s:12 + 9 * s]) for s in range(5)})
        rows.append(row)
    return pd.DataFrame(rows)


def read_eeg(url: str, size: int, workers: int = 4, block: int = 2 ** 25) -> np.ndarray:
    """A .eeg file (little-endian float32, two channels interleaved, microvolts) as samples x 2."""
    out = np.empty(size // 4, dtype="<f4")
    view = memoryview(out).cast("B")

    def fetch(start):
        stop = min(start + block, size)
        data = _get(url, {"Range": f"bytes={start}-{stop - 1}"})
        assert len(data) == stop - start
        view[start:stop] = data

    with ThreadPoolExecutor(workers) as pool:
        list(pool.map(fetch, range(0, size, block)))
    return out.reshape(-1, 2)


def filter_in_place(eeg: np.ndarray, zi: np.ndarray | None, block: int = 2 ** 21):
    """Causal filtering of one run, less its first sample, carrying the filter state across runs."""
    sos = eeg_filter()
    if zi is None:
        zi = np.zeros((len(sos), 2, 2))
    first = eeg[0].astype(float)
    for start in range(0, len(eeg), block):
        y, zi = sig.sosfilt(sos, eeg[start:start + block].astype(float) - first, axis=0, zi=zi)
        eeg[start:start + block] = y
    return zi


def pulse_spectrum(pinds: np.ndarray, clock_adjust: float) -> np.ndarray:
    x = np.zeros(N_EPOCH)
    x[((pinds / FS_STIM / clock_adjust + N_PRE / FS) * FS).astype(int)] = 1.0
    return sfft.rfft(x)


class Accumulator:
    """Weighted sums over trials for one response: sum of conj(X) Y / var(Y), and mean |X|^2."""

    def __init__(self):
        nf = N_EPOCH // 2 + 1
        self.num, self.den = np.zeros((2, nf), complex), np.zeros(nf)
        self.weight, self.n = np.zeros(2), 0

    def add(self, X, Y, w):
        self.num += np.conj(X) * Y * w[:, None]
        self.den += X.real ** 2 + X.imag ** 2
        self.weight += w
        self.n += 1

    def response(self) -> np.ndarray:
        """-1 to 1 s response, averaged over the two channels, in microvolts."""
        W = self.num / self.weight[:, None] / (self.den / self.n)
        w = sfft.irfft(W, n=N_EPOCH, axis=-1).mean(0)
        return np.r_[w[-N_PRE:], w[:N_POST]]


def process_participant(sub: int, files: pd.DataFrame, pulses: dict, step: int = 3) -> dict:
    """Stream one participant's EEG and derive the responses of the four speech conditions.

    Responses are not yet bandpass filtered. `w`: one per condition, averaged over talker slots
    (main). `w_story`: one per condition and story. `w_shuffled`: as `w`, with each trial's pulses
    taken from the trial two before it in the condition (code), a noise reference. `growing`: the
    waveform SNR in dB after every `step` trials, in the order they were presented.
    """
    prefix = f"sub-{sub:02d}/eeg/sub-{sub:02d}_task-peakysnr_run-"
    names = sorted(n for n in files.index if n.startswith(prefix) and n.endswith("_eeg.eeg"))
    runs, zi, offset = [], None, 0
    trig_all, events_all, info = [], [], {"sub": sub, "runs": len(names)}
    for name in names:
        base = name.removesuffix("_eeg.eeg")
        ev = read_tsv(files, base + "_events.tsv")
        trig = read_triggers(read_text(files, base + "_eeg.vmrk"))
        eeg = read_eeg(files.url[name], files["size"][name])
        info.setdefault("raw_sd_uv", []).append(eeg[:: 1000].std(0).round(1).tolist())
        if offset == 0:
            info["head"] = eeg[200_000:260_000, 0].copy()
        zi = filter_in_place(eeg, zi)
        ev["sample_in_run"], ev["run_offset"] = ev["sample"].astype(int), offset
        trig_run = trig.copy()
        trig[:, 0] += offset
        trig_all.append(trig)
        dec = decode_triggers(trig_run, flip=sub >= 7)
        events_all.append(pd.concat([ev.reset_index(drop=True), dec.add_prefix("trig_")], axis=1))
        info.setdefault("n_starts", []).append(len(dec))
        info.setdefault("n_events", []).append(len(ev))
        offset += len(eeg)
        runs.append(eeg)
    eeg = runs[0] if len(runs) == 1 else np.concatenate(runs)
    del runs
    trig, ev = np.concatenate(trig_all), pd.concat(events_all, ignore_index=True)

    # Clock correction from the start and end triggers (code).
    starts, ends = trig[trig[:, 1] == 1, 0], trig[trig[:, 1] == 2, 0]
    diff = (ends[:, None] - starts[None]).ravel()
    lengths = diff[(diff > 0) & (diff < np.median(np.diff(starts)))]
    clock_adjust = float(np.mean(STAMP_DUR * FS / lengths))
    info.update(n_lengths=len(lengths), length_range=(int(lengths.min()), int(lengths.max())),
                clock_ppm=(clock_adjust - 1) * 1e6, minutes=len(eeg) / FS / 60)

    # events.tsv against the triggers
    speech = (ev.trial_type == "speech").to_numpy()
    tsv_tok = np.array([[511 if f in ("n/a", "") else int(f.split("_")[-4]) for f in ev[f"file_story{s + 1}"]]
                        for s in range(5)]).T
    trig_tok = ev[[f"trig_tok{s}" for s in range(5)]].to_numpy()
    info["tsv_minus_trigger"] = np.unique(ev.sample_in_run - ev.trig_sample).tolist()
    info["mismatched_trials"] = int(((tsv_tok != trig_tok).any(1) | (ev.snr != np.array(SNRS)[
        ev.trig_cond.astype(int)]) | (ev.trig_speech != speech))[speech].sum())
    info["incomplete_triggers"] = int((~ev.trig_complete.astype(bool)).sum())
    info["n_clicks"] = int((~speech).sum())

    w = np.zeros((4, N_PRE + N_POST))
    w_shuffled, w_story = np.zeros_like(w), np.zeros((4, 5, N_PRE + N_POST))
    n_trials, growing, story_minutes, dropped = [], [], np.zeros((4, 5)), 0
    weight_share = []
    for c, snr in enumerate(SNRS):
        rows = ev[speech & (ev.snr == snr).to_numpy()]
        tokens = [[f for f in r if f not in ("n/a", "")] for r in
                  rows[[f"file_story{s + 1}" for s in range(5)]].to_numpy()]
        onset = (rows.trig_sample + rows.run_offset).to_numpy().astype(int) + TUBE_SAMPLES
        keep = (onset - N_PRE >= 0) & (onset - N_PRE + N_EPOCH <= len(eeg))
        dropped += int((~keep).sum())
        tokens, onset = [t for t, k in zip(tokens, keep) if k], onset[keep]
        assert all(len(t) == N_TALKERS[c] for t in tokens)
        slots = [Accumulator() for _ in range(N_TALKERS[c])]
        shuffled = [Accumulator() for _ in range(N_TALKERS[c])]
        story = [Accumulator() for _ in range(5)]
        recent, first_two, snr_curve, weights = [], [], [], []
        last_two = [[pulse_spectrum(pulses[f], clock_adjust) for f in t] for t in tokens[-2:]]
        recent = list(last_two)
        for i, (t, on) in enumerate(zip(tokens, onset)):
            y = eeg[on - N_PRE:on - N_PRE + N_EPOCH].T.astype(float)
            tw = 1.0 / y.var(-1)
            Y = sfft.rfft(y, axis=-1)
            Y[:, 0] = 0
            X = [pulse_spectrum(pulses[f], clock_adjust) for f in t]
            for k in range(len(t)):
                slots[k].add(X[k], Y, tw)
                shuffled[k].add(recent[0][k], Y, tw)
                s = STORIES.index(t[k].split("/")[1])
                story[s].add(X[k], Y, tw)
                story_minutes[c, s] += DUR / 60
            recent = [recent[1], X]
            weights.append(tw)
            if (i + 1) % step == 0:
                now = np.mean([a.response() for a in slots], 0)
                snr_curve.append(waveform_snr(bandpass(now))[0])
        w[c] = np.mean([a.response() for a in slots], 0)
        w_shuffled[c] = np.mean([a.response() for a in shuffled], 0)
        w_story[c] = [a.response() for a in story]
        weights = np.array(weights)
        weight_share.append(float((weights.max(0) / weights.sum(0)).max()))
        n_trials.append(len(tokens))
        growing.append(np.array(snr_curve))
    info.update(n_trials=n_trials, dropped=dropped, max_weight_share=max(weight_share),
                story_minutes=story_minutes, flips=int((ev.trig_flip[speech] == 1).sum()))
    return {"info": info, "w": w, "w_shuffled": w_shuffled, "w_story": w_story, "growing": growing}


# ---------------------------------------------------------------- measures

def ms_index(ms: float) -> int:
    return N_PRE + int(round(ms * FS / 1e3))


def pick_wave_v(abr: np.ndarray, picked_on: np.ndarray, window=V_WINDOW) -> dict[str, np.ndarray]:
    """Peak (maximum) and trough (minimum) in the window of `picked_on`, for arrays of responses.

    `amp_b1` is peak minus trough of `picked_on`; `amp_b2` reads `abr` at the same two latencies.
    """
    a, b = ms_index(window[0]), ms_index(window[1]) + 1
    ip = a + picked_on[..., a:b].argmax(-1)
    it = a + picked_on[..., a:b].argmin(-1)
    at = lambda x, i: np.take_along_axis(x, i[..., None], -1)[..., 0]
    return {"lat": T_MS[ip], "lat_trough": T_MS[it],
            "amp_b1": at(picked_on, ip) - at(picked_on, it), "amp_b2": at(abr, ip) - at(abr, it),
            "at_edge": (ip == a) | (ip == b - 1), "trough_first": it < ip}


def waveform_snr(abr: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Waveform SNR in dB (floored at -10 dB, as the code does) and minutes to reach 0 dB.

    Minutes to 0 dB are 30 min over the linear SNR (code, derive_cdf); a response whose variance does
    not exceed the noise gets a very long time.
    """
    n = int(round((SNR_WINDOW[1] - SNR_WINDOW[0]) * FS / 1e3))
    a, b = ms_index(NOISE_SPAN[0]), ms_index(NOISE_SPAN[1])
    segs = np.round(np.linspace(a, b - n, (b - a) // n)).astype(int)
    noise = np.mean([abr[..., s:s + n].var(-1) for s in segs], 0)
    i = ms_index(SNR_WINDOW[0])
    linear = np.maximum((abr[..., i:i + n].var(-1) - noise) / noise, 1e-6)
    return np.maximum(10 * np.log10(linear), -10), MIN_PER_CONDITION / linear


def slopes(values: np.ndarray, x: np.ndarray = LOG2N) -> np.ndarray:
    """Least-squares slope and intercept per participant (rows) against log2 of the talkers."""
    return np.array([np.polyfit(x, v, 1) for v in values])


# ---------------------------------------------------------------- mixed models

class Lmm:
    """value ~ x * male + (1 + x | participant), REML, as lme4 and lmerTest define it.

    `values` is participants x conditions. With `correlated=False` the random terms are
    (1 + x || participant). Coefficients are intercept, slope, male change of intercept, male change
    of slope, with female participants as the reference.
    """

    names = ["intercept", "slope", "male intercept", "male slope"]

    def __init__(self, values, male, x=LOG2N, correlated=True):
        values, male, x = np.asarray(values, float), np.asarray(male, float), np.asarray(x, float)
        self.scale = values.std()
        self.y = values / self.scale
        self.X = np.stack([np.stack([np.ones_like(x), x, m * np.ones_like(x), m * x], 1) for m in male])
        self.Z = np.stack([np.ones_like(x), x], 1)
        self.n, self.p, self.male = values.size, 4, male
        self.correlated = correlated
        starts = ([[1, 0, 1], [0.5, -0.2, 0.2], [1, -0.4, 0.05], [2, 0, 0.5]] if correlated
                  else [[1, 1], [0.5, 0.2], [1, 0.05], [2, 0.5]])
        lower = [0, None, 0] if correlated else [0, 0]
        fits = [optimize.minimize(self._profiled, s, method="L-BFGS-B", bounds=[(b, None) for b in lower],
                                  options={"ftol": 1e-14, "gtol": 1e-9, "maxiter": 5000}) for s in starts]
        fits += [optimize.minimize(self._profiled, f.x, method="Nelder-Mead",
                                   bounds=[(b, None) for b in lower],
                                   options={"xatol": 1e-9, "fatol": 1e-12, "maxiter": 8000}) for f in fits]
        best = min(fits, key=lambda f: f.fun)
        self.theta, self.deviance = best.x, best.fun
        diag = self.theta[[0, 2]] if correlated else self.theta
        self.singular = bool((diag < 1e-4).any())
        rss, _, XtX, beta, blup = self._solve(self.theta)
        self.sigma2 = rss / (self.n - self.p)
        self.beta_s, self.vcov_s = beta, self.sigma2 * np.linalg.inv(XtX)
        self.beta = beta * self.scale
        self.se = np.sqrt(np.diag(self.vcov_s)) * self.scale
        L = self._factor(self.theta)
        self.random_sd = np.sqrt(np.diag(L @ L.T) * self.sigma2) * self.scale
        self.participant_slope_column = self.beta[1] + blup[:, 1] * self.scale
        self.participant_slope = self.participant_slope_column + male * self.beta[3]
        self._satterthwaite_setup()

    def _factor(self, theta):
        return (np.array([[theta[0], 0], [theta[1], theta[2]]]) if self.correlated
                else np.diag(theta))

    def _solve(self, theta):
        L = self._factor(theta)
        V = np.eye(len(self.Z)) + self.Z @ L @ L.T @ self.Z.T     # same for every participant
        Vi = np.linalg.inv(V)
        XtX = np.einsum("ija,jk,ikb->ab", self.X, Vi, self.X)
        beta = np.linalg.solve(XtX, np.einsum("ija,jk,ik->a", self.X, Vi, self.y))
        r = self.y - self.X @ beta
        rss = np.einsum("ij,jk,ik->", r, Vi, r)
        blup = r @ Vi @ self.Z @ L @ L.T
        logdet = len(self.y) * np.linalg.slogdet(V)[1] + np.linalg.slogdet(XtX)[1]
        return rss, logdet, XtX, beta, blup

    def _profiled(self, theta):
        rss, logdet, *_ = self._solve(theta)
        df = self.n - self.p
        return logdet + df * (1 + np.log(2 * np.pi * rss / df))

    def _deviance(self, par):
        """REML deviance as a function of theta and sigma (lmerTest, devfun_vp)."""
        rss, logdet, *_ = self._solve(par[:-1])
        s2 = par[-1] ** 2
        return logdet + rss / s2 + (self.n - self.p) * np.log(2 * np.pi * s2)

    def _satterthwaite_setup(self):
        par = np.r_[self.theta, np.sqrt(self.sigma2)]
        k, h = len(par), 1e-4
        f, E = self._deviance, np.eye(len(par)) * h
        H = np.array([[(f(par + E[i] + E[j]) - f(par + E[i] - E[j]) - f(par - E[i] + E[j])
                        + f(par - E[i] - E[j])) / (4 * h * h) for j in range(k)] for i in range(k)])
        val, vec = np.linalg.eigh((H + H.T) / 2)
        pos = val > 1e-6 * val.max()
        self.par_vcov = 2 * (vec[:, pos] / val[pos]) @ vec[:, pos].T

        def vcov(p):
            return p[-1] ** 2 * np.linalg.inv(self._solve(p[:-1])[2])
        self.jac = np.array([(vcov(par + E[i]) - vcov(par - E[i])) / (2 * h) for i in range(k)])

    def test(self, contrast) -> dict:
        """F test of one contrast of the coefficients, with 1 and Satterthwaite degrees of freedom."""
        c = np.asarray(contrast, float)
        var = c @ self.vcov_s @ c
        g = np.array([c @ J @ c for J in self.jac])
        df = 2 * var ** 2 / (g @ self.par_vcov @ g)
        F = (c @ self.beta_s) ** 2 / var
        return {"F": F, "df": df, "p": stats.f.sf(F, 1, df), "eta2p": F / (F + df)}

    def anova(self, kind=3) -> pd.DataFrame:
        """Type III (lmerTest's default) or type I tests of SNR, gender and their interaction.

        Type III: the slope averaged evenly over the genders, the gender difference at x = 0 (one
        talker), and the interaction. lmerTest treats gender as not contained in its interaction with
        a covariate, so its type II test of gender is the type III one, and its type II test of SNR
        is the type I one.
        """
        if kind == 3:
            L = {"SNR": [0, 1, 0, .5], "gender": [0, 0, 1, 0], "interaction": [0, 0, 0, 1]}
        else:
            A = np.einsum("ija,ijb->ab", self.X, self.X)
            U = np.linalg.cholesky(A).T
            U = U / np.diag(U)[:, None]
            L = {"SNR": U[1], "gender": U[2], "interaction": U[3]}
        return pd.DataFrame({k: self.test(v) for k, v in L.items()}).T

    def table(self) -> pd.DataFrame:
        return pd.DataFrame({"estimate": self.beta, "SEM": self.se}, index=self.names)


# ---------------------------------------------------------------- behaviour

def list_behaviour() -> list[dict]:
    """The behavioural files of the paper's code repository at the pinned commit."""
    url = f"https://api.github.com/repos/{CODE_REPO}/git/trees/{CODE_COMMIT}?recursive=1"
    tree = json.loads(_get(url))["tree"]
    return [{"path": t["path"], "sha": t["sha"], "sub": int(re.search(r"crm_(\d{3})_", t["path"])[1])}
            for t in tree if t["path"].startswith("data_beh_crm/") and t["path"].endswith(".tab")]


def read_thresholds(path: str) -> dict:
    """Thresholds of the adaptive tracks in one behavioural file (tracks x [unaltered, peaky]).

    Each pair of tracks is one dealer; its first tracker is unaltered speech and its second peaky
    (code: the stimuli are listed as 'unaltered', 'broadband'). A track's threshold is the mean of the
    levels at its reversals after the first three.
    """
    text = _get(f"https://raw.githubusercontent.com/{CODE_REPO}/{CODE_COMMIT}/{quote(path)}").decode()
    kinds, stops, dealers, header = {}, {}, [], json.loads(text.split("\n", 1)[0].lstrip("# "))
    for line in text.split("\n")[1:]:
        parts = line.split("\t", 2)
        if len(parts) < 3:
            continue
        key, value = parts[1], parts[2]
        if key == "tracker_identify":
            v = json.loads(value)
            kinds[str(v["tracker_id"])] = v["tracker_type"]
        elif m := re.fullmatch(r"tracker_(.+)_stop", key):
            stops[m[1]] = json.loads(value)
        elif m := re.fullmatch(r"dealer_(.+)_init", key):
            dealers.append([str(t) for t in json.loads(value)["trackers"]])
    out, n_rev = [], []
    for pair in dealers:
        if all(kinds.get(t) == "TrackerUD" and t in stops for t in pair):
            row = []
            for t in pair:
                rev, x = np.array(stops[t]["reversals"]), np.array(stops[t]["x"], float)
                at = np.flatnonzero(rev > 0)
                n_rev.append(len(at))
                row.append(x[at[3:]].mean())
            out.append(row)
    return {"participant": header.get("participant"), "date": header.get("date"),
            "tracks": np.array(out).reshape(-1, 2), "n_dealers": len(dealers), "n_reversals": n_rev}
E
cat > $TMPDIR/w/t1.py <<'E'
import sys,time,resource,pickle,os
sys.path.insert(0,"entries/polonenko-2025")
import peaky as P, numpy as np
t=time.time(); F=P.list_files(); print(len(F),time.time()-t)
t=time.time(); pul=P.load_pulses(F); print(len(pul),"pulses",time.time()-t)
pickle.dump((F,pul),open("pul.pkl","wb"))
for s in map(int,sys.argv[1:]):
    t=time.time(); r=P.process_participant(s,F,pul); print(s,time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB")
    i=r["info"]; print({k:v for k,v in i.items() if k!="head"})
    abr=P.bandpass(r["w"]); lp=P.lowpass500(abr); v=P.pick_wave_v(abr,lp); print(v); print(P.waveform_snr(abr)); print([g[::10].round(1) for g in r["growing"]])
    print(P.pick_wave_v(P.bandpass(r["w_shuffled"]),P.lowpass500(P.bandpass(r["w_shuffled"]))))
E
cd $TMPDIR/w; OMP_NUM_THREADS=1 v/bin/python t1.py 25 23; date -u
```

```
2248 1.7015564441680908
1980 pulses 468.9959783554077
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t1.py", line 8, in <module>
    t=time.time(); r=P.process_participant(s,F,pul); print(s,time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB")
                     ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
  File "entries/polonenko-2025/peaky.py", line 288, in process_participant
    ev.trig_cond.astype(int)]) | (ev.trig_speech != speech))[speech].sum())
    ~~~~~~~~~~~~~~~~~~~^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/core/generic.py", line 6781, in astype
    new_data = self._mgr.astype(dtype=dtype, errors=errors)
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/core/internals/managers.py", line 632, in astype
    return self.apply("astype", dtype=dtype, errors=errors)
           ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/core/internals/managers.py", line 456, in apply
    applied = getattr(b, f)(**kwargs)
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/core/internals/blocks.py", line 623, in astype
    new_values = astype_array_safe(values, dtype, errors=errors)
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/core/dtypes/astype.py", line 245, in astype_array_safe
    new_values = astype_array(values, dtype, copy=copy)
[... 11 more lines not kept]
```

**Agent**

Loading pulse times took 8 minutes because h5py serialises threads. I'll fetch only the bytes that hold them, and fix the trigger decoding for click trials, which carry no polarity bit.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > c.py <<'E'
import pickle,time,requests,h5py,io
F,pul=pickle.load(open("pul.pkl","rb"))
class Log:
    def __init__(s,u,n): s.u,s.n,s.p,s.log=u,n,0,[]
    def seek(s,o,w=0): s.p=o if w==0 else (s.p+o if w==1 else s.n+o); return s.p
    def tell(s): return s.p
    def read(s,k=-1):
        k=s.n-s.p if k<0 else k; s.log.append((s.p,k)); r=requests.get(s.u,headers={"Range":f"bytes={s.p}-{s.p+k-1}"}).content; s.p+=len(r); return r
    def readinto(s,b): d=s.read(len(b)); b[:len(d)]=d; return len(d)
for n in ["stimuli/speech/alice/alice_000_peaky_diotic_regress.hdf5","stimuli/speech/wizardofoz/wizardofoz_300_peaky_diotic_regress.hdf5","stimuli/speech/peterpan/peterpan_100_peaky_diotic_regress.hdf5"]:
    f=Log(F.url[n],int(F["size"][n])); h=h5py.File(f,"r"); d=h["expyfun/key_pinds"][:]; print(n,F["size"][n],f.log,h["expyfun/key_pinds"].id.get_offset(),len(d))
E
v/bin/python c.py
```

```
Exit code 139
Wed Dec 30 06:17:27 UTC 2026
stimuli/speech/alice/alice_000_peaky_diotic_regress.hdf5 11532424 [(0, 8), (0, 48), (48, 48), (96, 512), (680, 512), (136, 544), (1504, 328), (800, 512), (1832, 96), (1384, 512), (840, 544), (6416, 328), (7016, 512), (11528192, 4224)] 11528192 528
stimuli/speech/wizardofoz/wizardofoz_300_peaky_diotic_regress.hdf5 11533320 [(0, 8), (0, 48), (48, 48), (96, 512), (680, 512), (136, 544), (1504, 328), (800, 512), (1832, 96), (1384, 512), (840, 544), (6416, 328), (7016, 512), (11528192, 5120)] 11528192 640
stimuli/speech/peterpan/peterpan_100_peaky_diotic_regress.hdf5 11533312 [(0, 8), (0, 48), (48, 48), (96, 512), (680, 512), (136, 544), (1504, 328), (800, 512), (1832, 96), (1384, 512), (840, 544), (6416, 328), (7016, 512), (11528192, 5112)] 11528192 639
/bin/bash: line 14:     6 Segmentation fault         (core dumped) v/bin/python c.py
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p="entries/polonenko-2025/peaky.py"; s=open(p).read()
a=s.index("def load_pulses"); b=s.index("# ---------------------------------------------------------------- EEG")
s=s[:a]+'''class _HeadAndTail(io.RawIOBase):
    """The first and last bytes of a remote file as a seekable file; reading between them fails."""

    def __init__(self, url: str, size: int, part: int = 2 ** 14):
        self.size, self.pos, self.tail_start = size, 0, size - part
        self.head = _get(url, {"Range": f"bytes=0-{part - 1}"})
        self.tail = _get(url, {"Range": f"bytes={self.tail_start}-{size - 1}"})

    def readable(self):
        return True

    def seekable(self):
        return True

    def seek(self, offset, whence=0):
        self.pos = offset + (0, self.pos, self.size)[whence]
        return self.pos

    def tell(self):
        return self.pos

    def readinto(self, buffer):
        n = min(len(buffer), self.size - self.pos)
        if self.pos + n <= len(self.head):
            data = self.head[self.pos:self.pos + n]
        elif self.pos >= self.tail_start:
            data = self.tail[self.pos - self.tail_start:self.pos - self.tail_start + n]
        else:
            raise OSError("bytes outside the parts fetched")
        buffer[:n] = data
        self.pos += n
        return n


def load_pulses(files: pd.DataFrame, workers: int = 32) -> dict[str, np.ndarray]:
    """Glottal pulse indices (48 kHz samples from trial onset) of every speech file, by file name.

    A file is 11.5 MB of audio and model regressor with the pulse indices at its end, so only its
    first and last 16 kB are fetched.
    """
    names = [n for n in files.index if n.startswith("stimuli/speech/") and n.endswith(".hdf5")]
    with ThreadPoolExecutor(workers) as pool:
        parts = list(pool.map(lambda n: _HeadAndTail(files.url[n], files["size"][n]), names))
    out = {}
    for name, part in zip(names, parts):
        with h5py.File(part, "r") as h:
            out[name.removeprefix("stimuli/")] = h["expyfun/key_pinds"][:]
    return out


'''+s[b:]
s=s.replace('import fsspec\n','')
s=s.replace('''    rows = []
    n_bits = 1 + 2 + 9 * 5 + int(flip)
''','''    rows = []
    n_bits = 1 + 2 + 9 * 5
''').replace('''        row = {"sample": trig[i, 0], "complete": ok}
''','''        row = {"sample": trig[i, 0], "complete": ok, "flip": -1}
''').replace('''flip=b[-1] if flip else -1,
                       **{''','''**{''').replace('''for s in range(5)})
        rows.append(row)''','''for s in range(5)})
            last = trig[i + 1 + n_bits, 1] if i + 1 + n_bits < len(trig) else 0
            if flip and b[0] == 1 and last in (4, 8):
                row["flip"] = int(last >> 3)
        rows.append(row)''').replace("none). From participant 7 on a last bit says","none). In speech trials from participant 7 on a last bit says")
s=s.replace("Trial information in the triggers after each start (code, convert_eeg_bids.py).","Trial information in the triggers after each start (code, convert_eeg_bids.py; 4 is 0, 8 is 1).")
open(p,"w").write(s)
t="/tmp/claude-1001/w/t1.py"
import os
t=os.environ.get("TMPDIR","/tmp/claude")+"/w/t1.py"; q=open(t).read()
q=q.replace('''t=time.time(); F=P.list_files(); print(len(F),time.time()-t)
t=time.time(); pul=P.load_pulses(F); print(len(pul),"pulses",time.time()-t)
pickle.dump((F,pul),open("pul.pkl","wb"))
''','F,pul=pickle.load(open("pul.pkl","rb"))\n').replace('    i=r["info"]','    pickle.dump(r,open(f"r{s}.pkl","wb"))\n    i=r["info"]')
open(t,"w").write(q)
E
cd $TMPDIR/w; cat > t0.py <<'E'
import sys,time,pickle
sys.path.insert(0,"entries/polonenko-2025")
import peaky as P, numpy as np
F,pul=pickle.load(open("pul.pkl","rb")); t=time.time(); q=P.load_pulses(F); print(len(q),time.time()-t, all(np.array_equal(q[k],pul[k]) for k in pul))
E
export OMP_NUM_THREADS=1
v/bin/python t0.py & v/bin/python t1.py 25 > o25 2>&1 & v/bin/python t1.py 23 > o23 2>&1 & wait; cat o25 o23; date -u
```

```
1980 31.434897661209106 True
25 30.915412187576294 0.935728 GB
{'sub': 25, 'runs': 1, 'raw_sd_uv': [[37.79999923706055, 35.599998474121094]], 'n_starts': [780], 'n_events': [780], 'n_lengths': 780, 'length_range': (99800, 99803), 'clock_ppm': -25.17790219724869, 'minutes': 131.42333333333332, 'tsv_minus_trigger': [8], 'mismatched_trials': 0, 'incomplete_triggers': 0, 'n_clicks': 60, 'n_trials': [180, 180, 180, 180], 'dropped': 0, 'max_weight_share': 0.020027669809527207, 'story_minutes': array([[ 6.,  6.,  6.,  6.,  6.],
       [12., 12., 12., 12., 12.],
       [18., 18., 18., 18., 18.],
       [30., 30., 30., 30., 30.]]), 'flips': 360}
{'lat': array([7.1, 7.2, 7.2, 7.2]), 'lat_trough': array([8.8, 8.8, 8.7, 8.7]), 'amp_b1': array([0.15765582, 0.11578781, 0.07694931, 0.05125045]), 'amp_b2': array([0.202388  , 0.15157513, 0.10564347, 0.07080503]), 'at_edge': array([False, False, False, False]), 'trough_first': array([False, False, False, False])}
(array([17.10497553, 16.90288111, 15.79962986, 13.57845122]), array([0.58428361, 0.61211517, 0.78914765, 1.31606134]))
[array([-10. ,   9.6,  14.9,  16.3,  17.7,  17.7]), array([ 0.7,  9.4, 12.2, 15.1, 16.8, 16. ]), array([-10. ,   8.6,  11. ,  13.1,  15.1,  14.4]), array([-2. ,  7.8, 10.4, 12.2, 13.9, 13.2])]
{'lat': array([6.8, 7.1, 6.8, 8.8]), 'lat_trough': array([11.5,  9.5,  9.5, 10.4]), 'amp_b1': array([0.00548729, 0.00659619, 0.00599953, 0.00243668]), 'amp_b2': array([0.00509001, 0.00817183, 0.00766402, 0.00415785]), 'at_edge': array([ True, False,  True, False]), 'trough_first': array([False, False, False, False])}
23 31.751286029815674 1.630536 GB
{'sub': 23, 'runs': 2, 'raw_sd_uv': [[26.799999237060547, 27.799999237060547], [17.399999618530273, 17.0]], 'n_starts': [8, 772], 'n_events': [8, 772], 'n_lengths': 780, 'length_range': (99762, 99803), 'clock_ppm': -23.738956971497416, 'minutes': 133.6275, 'tsv_minus_trigger': [8], 'mismatched_trials': 0, 'incomplete_triggers': 0, 'n_clicks': 60, 'n_trials': [180, 180, 180
[... 9 more lines not kept]
```

**Agent**

Derivation works: clear wave V in both participants, about 30 s each. Running the remaining 23 with four workers, and the behavioural files alongside.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; export OMP_NUM_THREADS=1
cat > beh.py <<'E'
import sys,pickle
sys.path.insert(0,"entries/polonenko-2025")
import peaky as P, numpy as np
from concurrent.futures import ThreadPoolExecutor
L=P.list_behaviour()
with ThreadPoolExecutor(8) as p: R=list(p.map(lambda x:P.read_thresholds(x["path"]),L))
pickle.dump((L,R),open("beh.pkl","wb"))
th=[]
for l,r in zip(L,R): print(l["sub"],r["participant"],r["date"][:16],r["tracks"].shape,r["n_dealers"],set(r["n_reversals"]),r["tracks"][-6:].mean(0).round(2) if len(r["tracks"]) else None)
E
v/bin/python beh.py > obeh 2>&1 &
seq 1 24 | grep -v '^23$' | xargs -P 4 -I{} sh -c 'v/bin/python t1.py {} > o{} 2>&1'; wait; cat obeh; for i in $(seq 1 25); do head -2 o$i; done; grep -l Error o*; date -u
```

```
Wed Dec 30 06:18:34 UTC 2026
1 peaky_snr_crm_001 2021-06-18 17_49 (0, 2) 1 set() None
1 peaky_snr_crm_001 2021-06-18 17_51 (6, 2) 7 {11} [2.06 2.52]
1 peaky_snr_crm_001 2021-06-23 11_20 (6, 2) 7 {11} [1.9  2.58]
2 peaky_snr_crm_002 2021-06-21 09_41 (6, 2) 7 {11} [1.79 2.4 ]
2 peaky_snr_crm_002 2021-06-23 10_44 (6, 2) 7 {11} [-2.74 -2.85]
3 peaky_snr_crm_003 2021-06-23 09_51 (6, 2) 7 {11} [1.11 0.44]
4 peaky_snr_crm_004 2021-06-22 09_17 (6, 2) 7 {11} [-0.3   0.05]
5 peaky_snr_crm_005 2021-06-23 16_45 (6, 2) 7 {11} [1.73 2.58]
6 peaky_snr_crm_006 2021-06-24 16_45 (6, 2) 7 {11} [1.4  1.87]
7 peaky_snr_crm_007 2021-06-25 12_32 (6, 2) 7 {11} [0.83 0.58]
8 peaky_snr_crm_008 2021-06-26 09_30 (6, 2) 7 {11} [1.38 3.33]
9 peaky_snr_crm_009 2021-06-28 08_45 (6, 2) 7 {11} [3.12 3.73]
10 peaky_snr_crm_010 2021-06-28 18_04 (6, 2) 7 {11} [-0.64 -1.26]
11 peaky_snr_crm_011 2021-06-29 16_50 (6, 2) 7 {11} [0.92 1.96]
12 peaky_snr_crm_012 2021-06-30 08_48 (6, 2) 7 {11} [ 1.24 -1.06]
13 peaky_snr_crm_013 2021-07-01 18_06 (6, 2) 7 {11} [3.75 3.06]
14 peaky_snr_crm_014 2021-07-02 09_46 (6, 2) 7 {11} [2.38 2.59]
15 peaky_snr_crm_015 2021-07-02 17_19 (6, 2) 7 {11} [ 0.51 -0.11]
16 peaky_snr_crm_016 2021-07-03 09_19 (6, 2) 7 {11} [2.98 1.79]
[... 61 more lines not kept]
```

**Agent**

All 25 participants derived in under 4 minutes. Now the claims, computed on the kept results, plus the EEG recording dates that could tie behavioural files to participants.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > an.py <<'E'
import sys,pickle,itertools
sys.path.insert(0,"entries/polonenko-2025")
import peaky as P, numpy as np, pandas as pd
from scipy import stats
np.set_printoptions(precision=4,suppress=True,linewidth=160)
F,pul=pickle.load(open("pul.pkl","rb")); R=[pickle.load(open(f"r{s}.pkl","rb")) for s in range(1,26)]
part=P.read_tsv(F,"participants.tsv"); male=(part.Gender=="Male").to_numpy(); age=part.Age.astype(int).to_numpy()
W=np.array([r["w"] for r in R]); abr=P.bandpass(W); lp=P.lowpass500(abr); v=P.pick_wave_v(abr,lp)
print("mean lat",v["lat"].mean(0)); print("B1",v["amp_b1"].mean(0)); print("B2",v["amp_b2"].mean(0)); print("edge",v["at_edge"].sum(0),"trough first",v["trough_first"].sum(0))
abr15=P.bandpass(W,1500.); b,a=P.sig.butter(1,[150,500],btype="bandpass",fs=P.FS); v3=P.pick_wave_v(abr15,P.sig.filtfilt(b,a,abr15),P.V_WINDOW_CODE)
print("B3 lat",v3["lat"].mean(0),"amp",v3["amp_b2"].mean(0),"amp_lp",v3["amp_b1"].mean(0),v3["at_edge"].sum())
S=np.array([r["w_story"] for r in R]).mean(2); vs=P.pick_wave_v(P.bandpass(S),P.lowpass500(P.bandpass(S))); print("story avg",vs["amp_b1"].mean(0),vs["amp_b2"].mean(0),vs["lat"].mean(0))
A={"B1":v["amp_b1"],"B2":v["amp_b2"],"B3":v3["amp_b2"],"B3lp":v3["amp_b1"],"LAT":v["lat"],"LATB3":v3["lat"]}
for k,x in A.items():
    sl=P.slopes(x); print("\n==",k,"slopes sign neg",(sl[:,0]<0).sum(),"monotone falls",(np.diff(x)<0).all(1).sum())
    ex=P.slopes(x[:,[0,3]],P.LOG2N[[0,3]]); inn=P.slopes(x[:,[1,2]],P.LOG2N[[1,2]])
    print("r2 ext",stats.pearsonr(sl[:,0],ex[:,0])[0]**2,"inner",stats.pearsonr(sl[:,0],inn[:,0])[0]**2)
    for corr in (True,False):
        m=P.Lmm(x,male,correlated=corr); print("corr",corr,"sing",m.singular,"theta",m.theta,m.random_sd); print(m.table().T.round(4)); print(m.anova().round(5)); print(m.anova(1).round(4).iloc[:2])
    if "B" in k and "LAT" not in k:
        nm=x/x[:,[0]]; print("reduction",1-x.mean(0)[3]/x.mean(0)[0],1-nm[:,3].mean())
        o=np.argsort(age)[-3:]; print("oldest",o+1,"rank clean",stats.rankdata(x[:,0])[o],"mean",stats.rankdata(x.mean(1))[o])
        for corr in (True,False):
            m=P.Lmm(nm[:,1:],male,P.LOG2N[1:],correlated=corr); print("NORM3",corr,m.singular,m.theta); print(m.table().T.round(4)); print(m.anova().round(5))
        m=P.Lmm(nm,male); print("NORM4",m.table().T.round(4))
        mm=P.Lmm(x,male); print("clean vs slope",stats.pearsonr(x[:,0],mm.participant_slope),stats.pearsonr(x[:,0],sl[:,0]))
sdb,t0=P.waveform_snr(abr); print("SNR",sdb.mean(0),sdb.min(0)); print("t90",np.sort(t0,0)[22],"max",t0.max(0),"med",np.median(t0,0),"pooled",np.sort(t0[:,:3].ravel())[67])
sdb,t0=P.waveform_snr(abr15); print("SNR15",sdb.mean(0)); print("t90",np.sort(t0,0)[22],"max",t0.max(0),"med",np.median(t0,0))
g=abr.mean(0); 
for c in range(4):
    i=P.ms_index(0); seg=g[c,i:i+161]; print(P.SNRS[c],"peak",P.T_MS[i+seg.argmax()],seg.max()); print(np.round(1e3*g[c,i+20:i+90:1],1))
L,B=pickle.load(open("beh.pkl","rb"))
c={1:[],2:[]}; th=np.full((25,2),np.nan)
for l,b in zip(L,B):
    if len(b["tracks"])>=6:
        m=b["tracks"][-6:].mean(0)
        if l["sub"] in c: c[l["sub"]].append(m)
        if np.isnan(th[l["sub"]-1,0]): th[l["sub"]-1]=m
for i,j in itertools.product(range(2),range(2)):
    q=th.copy(); q[0]=c[1][i]; q[1]=c[2][j]; print(i,j,q.mean(0),q.std(0,ddof=1)/5,stats.ttest_rel(q[:,0],q[:,1]))
    for k in ("B1","B2","B3","LAT"):
        x=A[k]; s=P.slopes(x); n=P.slopes(x/x[:,[0]]); f=lambda y: tuple(round(float(z),3) for z in stats.pearsonr(q[:,1],y))
        print("   ",k,"slope",f(s[:,0]),"norm slope",f(n[:,0]),"norm icpt",f(n[:,1]),"lmm",f(P.Lmm(x,male).participant_slope))
E
v/bin/python an.py > oan 2>&1; head -c 26000 oan
```

```
Wed Dec 30 06:22:21 UTC 2026
mean lat [7.348 7.416 7.452 7.664]
B1 [0.1205 0.0847 0.0639 0.0385]
B2 [0.1441 0.1028 0.0787 0.0488]
edge [2 2 0 0] trough first [0 0 0 1]
B3 lat [7.504 7.54  7.584 7.756] amp [0.146  0.1041 0.0797 0.0496] amp_lp [0.1026 0.0741 0.057  0.0363] 7
story avg [0.1175 0.0831 0.0624 0.0385] [0.1414 0.1014 0.0771 0.0488] [7.348 7.42  7.46  7.664]

== B1 slopes sign neg 25 monotone falls 25
r2 ext 0.9956556926812044 inner 0.3784200610059126
Traceback (most recent call last):
  File "/tmp/claude-1001/w/an.py", line 19, in <module>
    m=P.Lmm(x,male,correlated=corr); print("corr",corr,"sing",m.singular,"theta",m.theta,m.random_sd); print(m.table().T.round(4)); print(m.anova().round(5)); print(m.anova(1).round(4).iloc[:2])
  File "entries/polonenko-2025/peaky.py", line 436, in __init__
    fits = [optimize.minimize(self._profiled, s, method="L-BFGS-B", bounds=[(b, None) for b in lower],
            ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                              options={"ftol": 1e-14, "gtol": 1e-9, "maxiter": 5000}) for s in starts]
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/optimize/_minimize.py", line 784, in minimize
    res = _minimize_lbfgsb(fun, x0, args, jac, bounds,
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > d.py <<'E'
import sys,pickle,re
sys.path.insert(0,"entries/polonenko-2025")
import peaky as P, numpy as np
from concurrent.futures import ThreadPoolExecutor
F,_=pickle.load(open("pul.pkl","rb"))
N=[n for n in F.index if n.endswith(".vmrk")]
g=lambda n:(n[:6],n[-17:-12],re.search(r"New Segment.*,(\d{20})",P.read_text(F,n))[1][:12],re.findall(r"New Segment",P.read_text(F,n)).__len__())
L,B=pickle.load(open("beh.pkl","rb")); bd={}
for l,b in zip(L,B): bd.setdefault(l["sub"],[]).append((b["date"][:16],len(b["tracks"])))
with ThreadPoolExecutor(8) as p:
    for r in p.map(g,N): print(r,bd[int(r[0][4:])])
s=[n for n in F.index if n.endswith("scans.tsv")]
print(P.read_text(F,s[0]),P.read_text(F,s[3]))
v=P.read_text(F,"sub-23/eeg/sub-23_task-peakysnr_run-01_eeg.vmrk"); print(v[-400:])
h=[pickle.load(open(f"r{s}.pkl","rb"))["info"]["head"] for s in range(1,26)]
c=np.corrcoef(np.array([np.diff(x) for x in h])); print("max |r| heads",np.abs(c-np.eye(25)).max())
T=P.read_tsv(F,"participants.tsv"); q=T.iloc[:,5:15]; print("same audiogram",T[q.duplicated(keep=False)].to_string())
E
v/bin/python d.py
```

```
('sub-01', 'r_run', '202106181836', 1) [('2021-06-18 17_49', 0), ('2021-06-18 17_51', 6), ('2021-06-23 11_20', 6)]
('sub-02', 'r_run', '202106211030', 1) [('2021-06-21 09_41', 6), ('2021-06-23 10_44', 6)]
('sub-03', 'r_run', '202106211502', 1) [('2021-06-23 09_51', 6)]
('sub-04', 'r_run', '202106221043', 1) [('2021-06-22 09_17', 6)]
('sub-04', 'r_run', '202106221130', 1) [('2021-06-22 09_17', 6)]
('sub-05', 'r_run', '202106231755', 1) [('2021-06-23 16_45', 6)]
('sub-06', 'r_run', '202106241754', 1) [('2021-06-24 16_45', 6)]
('sub-07', 'r_run', '202106251352', 1) [('2021-06-25 12_32', 6)]
('sub-08', 'r_run', '202106261031', 1) [('2021-06-26 09_30', 6)]
('sub-08', 'r_run', '202106261214', 1) [('2021-06-26 09_30', 6)]
('sub-09', 'r_run', '202106280938', 1) [('2021-06-28 08_45', 6)]
('sub-10', 'r_run', '202106281846', 1) [('2021-06-28 18_04', 6)]
('sub-11', 'r_run', '202106291748', 1) [('2021-06-29 16_50', 6)]
('sub-12', 'r_run', '202106300949', 1) [('2021-06-30 08_48', 6)]
('sub-13', 'r_run', '202107011914', 1) [('2021-07-01 18_06', 6)]
('sub-14', 'r_run', '202107021041', 1) [('2021-07-02 09_46', 6)]
('sub-15', 'r_run', '202107021815', 1) [('2021-07-02 17_19', 6)]
('sub-16', 'r_run', '202107031020', 1) [('2021-07-03 09_19', 6)]
('sub-17', 'r_run', '202107061351', 1) [('2021-07-06 12_29', 6)]
('sub-18', 'r_run', '202107071741', 1) [('2021-07-07 16_37', 6)]
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; python3 - <<'E'
p="entries/polonenko-2025/peaky.py"; s=open(p).read()
s=s.replace("bounds=[(b, None) for b in lower]","bounds=bounds")
s=s.replace("        lower = [0, None, 0] if correlated else [0, 0]\n","        # Relative standard deviations up to 1000; a larger one makes the covariance numerically singular.\n        bounds = [(0, 1e3), (-1e3, 1e3), (0, 1e3)] if correlated else [(0, 1e3), (0, 1e3)]\n")
s=s.replace('''"L-BFGS-B", bounds=bounds,
                                  options''','''"L-BFGS-B", bounds=bounds,
                                  options''')
open(p,"w").write(s)
E
(v/bin/python an.py > oan 2>&1) &
cat > e.py <<'E'
import sys,pickle
sys.path.insert(0,"entries/polonenko-2025")
import peaky as P, numpy as np
np.set_printoptions(precision=3,suppress=True,linewidth=170)
R=[pickle.load(open(f"r{s}.pkl","rb")) for s in range(1,26)]; W=np.array([r["w"] for r in R])
def lpf(x,o=1): b,a=P.sig.butter(o,500,fs=P.FS); return P.sig.filtfilt(b,a,x)
def bpf(x): b,a=P.sig.butter(1,[150,500],btype="bandpass",fs=P.FS); return P.sig.filtfilt(b,a,x)
for hf in (1500.,2000.):
    abr=P.bandpass(W,hf)
    for nm,f in dict(none=lambda x:x,lp1=lpf,lp2=lambda x:lpf(x,2),bp=bpf).items():
        for win in ((6.8,11.5),(7,10.8)):
            v=P.pick_wave_v(abr,f(abr),win); print(hf,nm,win,"lat+0.1",v["lat"].mean(0)+.1,"b1",v["amp_b1"].mean(0),"b2",v["amp_b2"].mean(0),"edge",v["at_edge"].sum(0),"up",(P.slopes(v["lat"])[:,0]>0).sum())
abr=P.bandpass(W); v=P.pick_wave_v(abr,lpf(abr)); 
b=P.pick_wave_v(P.bandpass(W,1500.),bpf(P.bandpass(W,1500.)),(7,10.8))
print(np.c_[np.arange(1,26),v["lat"],b["lat"],v["lat_trough"],P.slopes(v["lat"])[:,0]])
E
v/bin/python e.py; wait; head -c 24000 oan; date -u
```

```
Wed Dec 30 06:22:55 UTC 2026
1500.0 none (6.8, 11.5) lat+0.1 [7.552 7.612 7.672 7.756] b1 [0.147 0.105 0.08  0.05 ] b2 [0.147 0.105 0.08  0.05 ] edge [0 1 0 0] up 25
1500.0 none (7, 10.8) lat+0.1 [7.564 7.624 7.672 7.756] b1 [0.147 0.105 0.08  0.05 ] b2 [0.147 0.105 0.08  0.05 ] edge [3 4 4 1] up 25
1500.0 lp1 (6.8, 11.5) lat+0.1 [7.48  7.528 7.568 7.792] b1 [0.121 0.085 0.064 0.039] b2 [0.145 0.104 0.079 0.049] edge [1 2 0 0] up 24
1500.0 lp1 (7, 10.8) lat+0.1 [7.496 7.548 7.58  7.788] b1 [0.121 0.085 0.064 0.039] b2 [0.145 0.104 0.079 0.049] edge [5 4 4 4] up 24
1500.0 lp2 (6.8, 11.5) lat+0.1 [7.484 7.54  7.568 7.784] b1 [0.136 0.096 0.072 0.044] b2 [0.145 0.104 0.079 0.049] edge [1 1 0 0] up 23
1500.0 lp2 (7, 10.8) lat+0.1 [7.5   7.556 7.58  7.78 ] b1 [0.136 0.096 0.072 0.044] b2 [0.145 0.104 0.079 0.049] edge [5 4 3 4] up 23
1500.0 bp (6.8, 11.5) lat+0.1 [7.6   7.64  7.684 8.008] b1 [0.103 0.074 0.057 0.036] b2 [0.146 0.104 0.08  0.05 ] edge [0 0 0 1] up 23
1500.0 bp (7, 10.8) lat+0.1 [7.604 7.64  7.684 7.856] b1 [0.103 0.074 0.057 0.036] b2 [0.146 0.104 0.08  0.05 ] edge [2 2 2 1] up 22
2000.0 none (6.8, 11.5) lat+0.1 [7.524 7.6   7.636 7.736] b1 [0.147 0.104 0.08  0.05 ] b2 [0.147 0.104 0.08  0.05 ] edge [0 1 0 0] up 24
2000.0 none (7, 10.8) lat+0.1 [7.536 7.612 7.64  7.736] b1 [0.146 0.104 0.08  0.05 ] b2 [0.146 0.104 0.08  0.05 ] edge [3 4 4 1] up 23
2000.0 lp1 (6.8, 11.5) lat+0.1 [7.448 7.516 7.552 7.764] b1 [0.12  0.085 0.064 0.039] b2 [0.144 0.103 0.079 0.049] edge [2 2 0 0] up 24
2000.0 lp1 (7, 10.8) lat+0.1 [7.472 7.54  7.564 7.76 ] b1 [0.12  0.085 0.064 0.039] b2 [0.144 0.103 0.079 0.049] edge [6 4 4 4] up 24
2000.0 lp2 (6.8, 11.5) lat+0.1 [7.464 7.528 7.556 7.76 ] b1 [0.135 0.095 0.072 0.044] b2 [0.144 0.103 0.079 0.049] edge [1 1 0 0] up 24
2000.0 lp2 (7, 10.8) lat+0.1 [7.48  7.544 7.568 7.756] b1 [0.135 0.095 0.072 0.044] b2 [0.144 0.103 0.079 0.049] edge [5 4 4 4] up 24
2000.0 bp (6.8, 11.5) lat+0.1 [7.572 7.624 7.66  7.996] b1 [0.102 0.073 0.056 0
[... 312 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/444ff3e33f8990d2767fb2614f0e7a1d/dataviz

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
date -u; cat schemas/claims.schema.json | head -c 9000; sed -n 1,75p tools/run_entry.py; sed -n 76,107p tools/entry.py; sed -n 292,332p tools/entry.py; tail -c 1500 entries/fouke-2025/reproduce_fouke_2025.ipynb; grep -n "LITERAL\|literal\|startswith(\"\*\*Result\|tag" tools/entry.py | head -40
```

```
Wed Dec 30 06:24:09 UTC 2026
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
[... 476 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > f.py <<'E'
import sys,pickle,re
sys.path.insert(0,"entries/polonenko-2025")
import peaky as P, numpy as np
F,pul=pickle.load(open("pul.pkl","rb"))
for n in ["sub-23/eeg/sub-23_task-peakysnr_run-01_eeg.vmrk","sub-23/eeg/sub-23_task-peakysnr_run-02_eeg.vmrk","sub-19/eeg/sub-19_task-peakysnr_run-01_eeg.vmrk","sub-19/eeg/sub-19_task-peakysnr_run-02_eeg.vmrk"]:
    t=P.read_text(F,n); print(n,re.findall(r"New Segment,,(\d+),\d+,\d+,(\d+)",t)); g=P.read_triggers(t); s=g[g[:,1]==1,0]; e=g[g[:,1]==2,0]; print(len(s),len(e),"first/last starts",s[:3],s[-3:],"ends",e[-3:],F["size"][n.replace("vmrk","eeg")]/8)
    if "23" in n[:7]: print("trial spacing",np.diff(s)[:10], [int(e[e>x][0]-x) for x in s[:9]])
print(P.STORIES,"clicks")
import inspect
print(int(7*1e-3*P.FS+P.N_PRE),int(10.8*1e-3*P.FS+P.N_PRE),int(6.8*1e-3*P.FS+P.N_PRE),int(11.5*1e-3*P.FS+P.N_PRE))
R=[pickle.load(open(f"r{s}.pkl","rb")) for s in range(1,26)]; W=np.array([r["w"] for r in R]); a15=P.bandpass(W,1500.); b,a=P.sig.butter(1,[150,500],btype="bandpass",fs=P.FS); pk=P.sig.filtfilt(b,a,a15)
i0,i1=10070,int(10.8*1e-3*P.FS+P.N_PRE); ip=i0+pk[...,i0:i1].argmax(-1); lat=P.T_MS[ip]; print("code window lat",lat.mean(0)+.1,lat[5],(P.slopes(lat)[:,0]>0).sum())
l2=lat.copy(); print("sub06 waveform -6dB",np.round(1e3*pk[5,3,10060:10116:2],1)); 
seg=pk[5,3,10068:10095]; l2[5,3]=P.T_MS[10068+seg.argmax()]; print(l2[5],l2.mean(0)+.1,(P.slopes(l2)[:,0]>0).sum()); part=P.read_tsv(F,"participants.tsv"); male=(part.Gender=="Male").to_numpy()
m=P.Lmm(l2+.1,male); print(m.table(),m.anova()); s=P.slopes(l2)[:,0]
for c in ([0,3],[1,2]): print(c,np.corrcoef(s,P.slopes(l2[:,c],P.LOG2N[c])[:,0])[0,1]**2)
v=P.pick_wave_v(P.bandpass(W),P.lowpass500(P.bandpass(W)))["lat"].copy(); x=P.lowpass500(P.bandpass(W))[5,3]; v[5,3]=P.T_MS[10068+x[10068:10095].argmax()]; print("methods, sub06 fixed",v[5],v.mean(0)); m=P.Lmm(v,male); print(m.table(),m.anova(),(P.slopes(v)[:,0]>1e-9).sum()); s=P.slopes(v)[:,0]
for c in ([0,3],[1,2]): print(c,np.corrcoef(s,P.slopes(v[:,c],P.LOG2N[c])[:,0])[0,1]**2)
E
v/bin/python f.py
```

```
sub-23/eeg/sub-23_task-peakysnr_run-01_eeg.vmrk [('1', '20210723135225150000'), ('1325703', '20210723135437720400'), ('1333993', '20210723135438549600')]
8 8 first/last starts [604350 705045 805741] [1107616 1208308 1308997] ends [1207414 1308103 1408789] 2005000.0
trial spacing [100695 100696 100696 100696 100483 100692 100689] [99802, 99803, 99803, 99803, 99803, 99798, 99795, 99792]
sub-23/eeg/sub-23_task-peakysnr_run-02_eeg.vmrk [('1', '20210723135918493000'), ('216254', '20210723135940118500')]
772 772 first/last starts [ 27130 127825 228519] [77746558 77847254 77947950] ends [77846361 77947057 78047752] 78171500.0
trial spacing [100695 100694 100483 100695 100695 100693 100696 100483 100695 100692] [99802, 99801, 99803, 99801, 99802, 99800, 99803, 99803, 99801]
sub-19/eeg/sub-19_task-peakysnr_run-01_eeg.vmrk [('1', '20210709133233092000')]
650 649 first/last starts [1079457 1180153 1280849] [67247309 67348004 67448914] ends [67246202 67347111 67447807] 67504000.0
sub-19/eeg/sub-19_task-peakysnr_run-02_eeg.vmrk [('1', '20210709153006992000')]
129 129 first/last starts [ 39592 140288 241197] [12739002 12839698 12940607] ends [12838804 12939500 13040409] 13204500.0
['alice', 'peterpan', 'pinocchio', 'timemachine', 'wizardofoz'] clicks
10070 10108 10068 10115
code window lat [7.604 7.64  7.684 7.852] [ 7.6  7.6  7.7 10.7] 22
sub06 waveform -6dB [  2.6   0.6  -0.9  -1.4  -0.2   2.6   6.6  10.5  13.2  13.4  10.5   4.8
  -2.5  -9.8 -15.6 -18.8 -19.1 -17.  -12.9  -7.4  -1.2   4.8   9.8  13.2
  14.8  14.2  11.9   8.5]
[7.6 7.6 7.7 7.7] [7.604 7.64  7.684 7.732] 22
                estimate       SEM
intercept       7.463264  0.081854
slope           0.057968  0.011588
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; python3 - <<'E'
p="entries/polonenko-2025/peaky.py"; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''        trig = read_triggers(read_text(files, base + "_eeg.vmrk"))
        eeg = read_eeg(''','''        vmrk = read_text(files, base + "_eeg.vmrk")
        trig = read_triggers(vmrk)
        info.setdefault("recorded", []).append(re.search(r"New Segment.*,(\\d{14})", vmrk)[1])
        eeg = read_eeg(''')
r('''        offset += len(eeg)
''','''        cut = dec["sample"] + DUR * FS > len(eeg)
        info.setdefault("cut_short", []).extend(
            f"run {len(runs) + 1}, {snr}, {(len(eeg) - at) / FS:.1f} s recorded"
            for snr, at in zip(ev.snr[cut], dec["sample"][cut]))
        offset += len(eeg)
''')
r('''    info.update(n_lengths=len(lengths), length''','''    info.update(n_lengths=len(lengths), lengths=lengths, length''')
r('''- Files of one participant are joined before filtering, each less its own first sample: code.
''','''- Files of one participant are joined before filtering, each less its own first sample: code. A trial
  cut short by the end of a file is kept, as the code keeps it; its epoch runs into the next file.
''')
r('''def waveform_snr(abr''','''def pick_as_code(w: np.ndarray, end_ms: float | None = None) -> dict[str, np.ndarray]:
    """Variant B3: wave V as the deposited plotting code picks it (analysis_peaky_snr_plotting.py).

    ABR bandpass 150 to 1500 Hz; picks on a further zero-phase 150 to 500 Hz bandpass, from 7 ms up to
    but not including 10.8 ms; amplitude read from the ABR. `end_ms` shortens the window.
    """
    abr = bandpass(w, 1500.0)
    b, a = sig.butter(1, [150.0, 500.0], btype="bandpass", fs=FS)
    end = V_WINDOW_CODE[1] - 1e3 / FS if end_ms is None else end_ms
    return pick_wave_v(abr, sig.filtfilt(b, a, abr, axis=-1), (V_WINDOW_CODE[0], end))


def early_wave(w: np.ndarray, window: tuple[float, float], shoulder: bool) -> tuple[float, str]:
    """Latency and kind of an early wave in one response: the highest local maximum in the window or,
    with `shoulder`, else the point of least slope between two steeper ones (claims,
    fig3-waves-i-and-iii-visible). NaN and 'none' when there is neither."""
    i = np.arange(ms_index(window[0]), ms_index(window[1]) + 1)
    peaks = i[(w[i] > w[i - 1]) & (w[i] >= w[i + 1])]
    if len(peaks):
        return float(T_MS[peaks[w[peaks].argmax()]]), "maximum"
    if shoulder:
        d = (w[2:] - w[:-2]) / 2        # d[k] is the slope at sample k + 1
        dips = i[(d[i - 1] < d[i - 2]) & (d[i - 1] <= d[i])]
        if len(dips):
            return float(T_MS[dips[d[dips - 1].argmin()]]), "shoulder"
    return np.nan, "none"


def waveform_snr(abr''')
open(p,"w").write(s)
E
export OMP_NUM_THREADS=1; mkdir -p old; mv r*.pkl old/
seq 1 25 | xargs -P 4 -I{} sh -c 'v/bin/python t1.py {} > o{} 2>&1'; grep -l Error o[0-9]*
v/bin/python - <<'E'
import sys,pickle
sys.path.insert(0,"entries/polonenko-2025")
import peaky as P, numpy as np
R=[pickle.load(open(f"r{s}.pkl","rb")) for s in range(1,26)]
for r in R:
    i=r["info"]; o=i["lengths"][(i["lengths"]<99801)|(i["lengths"]>99804)]; print(i["sub"],i["recorded"],i["cut_short"],i["n_starts"],i["n_lengths"],len(o),o[:12])
g=P.bandpass(np.array([r["w"] for r in R])).mean(0)
for c in range(4): print(P.early_wave(g[c],(2.7,3.9),False),P.early_wave(g[c],(5.0,6.6),True))
E
date -u
```

```
Wed Dec 30 06:24:49 UTC 2026
1 ['20210618183612'] [] [780] 780 0 []
2 ['20210621103029'] [] [780] 780 0 []
3 ['20210621150249'] [] [780] 780 0 []
4 ['20210622104327', '20210622113019'] [] [234, 546] 780 0 []
5 ['20210623175509'] [] [780] 780 0 []
6 ['20210624175402'] [] [780] 780 0 []
7 ['20210625135244'] [] [780] 780 0 []
8 ['20210626103105', '20210626121444'] [] [496, 284] 780 0 []
9 ['20210628093802'] [] [780] 780 0 []
10 ['20210628184613'] [] [780] 780 0 []
11 ['20210629174811'] [] [780] 780 0 []
12 ['20210630094928'] [] [780] 780 0 []
13 ['20210701191427'] [] [780] 780 0 []
14 ['20210702104150'] [] [780] 780 0 []
15 ['20210702181517'] [] [780] 780 0 []
16 ['20210703102034'] [] [780] 780 0 []
17 ['20210706135150'] [] [780] 780 0 []
18 ['20210707174135'] [] [780] 780 0 []
19 ['20210709133233', '20210709153006'] ['run 1, -6 dB, 5.5 s recorded'] [650, 129] 778 0 []
[... 12 more lines not kept]
```

**Agent**

Data are confirmed: one missing and one truncated trial in participant 19, irregular trigger spacing in 23. Now the link claim and the notebook.

**Agent calls Bash**

```bash
cd  date -u; python3 - <<'E'
p="claims/polonenko-2025.yaml"; s=open(p).read()
n=s.count("  depends_on:\n  - fig2-peaky-thresholds-same\n"); assert n==3
s=s.replace("  depends_on:\n  - fig2-peaky-thresholds-same\n","  depends_on:\n  - fig2-peaky-thresholds-same\n  - behavior-participant-link\n")
link='''- id: behavior-participant-link
  kind: link
  statement: The behavioral files in the paper's code repository and the EEG recordings in the dataset
    carry the same participant numbers for the same people.
  source: Registry check, written by the attempt's author. Results, Exploratory analyses find no
    correlation between ABR and behavioral speech-in-noise thresholds, paragraph 1 (thresholds were
    tested before the ABR experiment)
  data: with_inputs
  criterion: Records are matched by participant number (file names peaky_snr_crm_NNN in data_beh_crm,
    sub-NN in the dataset), the only identifier both have. What both describe is the time of recording,
    in the name of each behavioral file and in the first marker of each EEG file. Reproduced when each
    of the 25 numbers has a usable behavioral file (six track pairs) and at least 90% of the
    participants have one from the day of their EEG. Partially reproduced when at least half do. The
    same share with the behavioral numbers shifted by 1 to 24 is given as the chance level.
'''
s=s.replace("checks:\n- date",link+"checks:\n- date",1)
open(p,"w").write(s)
q="entries/polonenko-2025/peaky.py"; s=open(q).read()
s=s.replace("from concurrent.futures import ThreadPoolExecutor\n","from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor\n")
s=s.replace("# ---------------------------------------------------------------- measures\n",'''def process_all(files: pd.DataFrame, pulses: dict, workers: int = 4) -> list[dict]:
    """`process_participant` for all 25 participants, four at a time (about 1.7 GB each at most)."""
    with ProcessPoolExecutor(workers) as pool:
        jobs = [pool.submit(process_participant, sub, files, pulses) for sub in range(1, 26)]
        return [j.result() for j in jobs]


# ---------------------------------------------------------------- measures
''',1)
open(q,"w").write(s)
E
mkdir -p $TMPDIR/w/nb; cat > $TMPDIR/w/nb/code.py <<'E'
#%% setup
import os
os.environ["OMP_NUM_THREADS"] = "1"      # many small fits, four processes
import re
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import peaky as P

pd.set_option("display.width", 170, "display.max_columns", 30, "display.max_rows", 200)
INK, MUTED, GRID = "#0b0b0b", "#898781", "#e1e0d9"
SNR_COLORS = ["#86b6ef", "#5598e7", "#256abf", "#0d366b"]     # one hue, light to dark: clean to -6 dB
plt.rcParams.update({"figure.facecolor": "white", "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
                     "font.size": 9, "legend.frameon": False})

t0 = time.time()
files = P.list_files()                    # OpenNeuro ds005408, snapshot 1.0.1
pulses = P.load_pulses(files)
print(f"{len(files)} files in {P.DATASET} {P.SNAPSHOT}; pulse times of {len(pulses)} speech files, {time.time() - t0:.0f} s")
results = P.process_all(files, pulses)
print(f"25 participants' EEG streamed and responses derived, {(time.time() - t0) / 60:.1f} min")
#%% sanity
people = P.read_tsv(files, "participants.tsv")
age, male = people.Age.astype(int).to_numpy(), (people.Gender == "Male").to_numpy()
info = pd.DataFrame([r["info"] for r in results])
print(f"participants {len(people)}: {(~male).sum()} female, {male.sum()} male; age {age.min()} to {age.max()}, "
      f"mean {age.mean():.1f}, SD {age.std(ddof=1):.1f} (paper: 16 and 9, 19 to 37, 23.4, 5.5)")
table = pd.DataFrame({
    "sub": info["sub"], "files": info.runs, "minutes": info.minutes.round(1), "click trials": info.n_clicks,
    "speech trials (clean, 0, -3, -6 dB)": info.n_trials, "raw SD (uV, per file and channel)": info.raw_sd_uv,
    "event minus trigger (samples)": info.tsv_minus_trigger, "wrong labels": info.mismatched_trials,
    "clock (ppm)": info.clock_ppm.round(1), "largest trial weight": info.max_weight_share.round(3)})
print(table.to_string(index=False))
minutes = np.array(info.story_minutes.tolist())
print("\nminutes of each story per condition, over participants (min, max):")
for c, snr in enumerate(P.SNRS):
    print(f"  {snr:6s} {minutes[:, c].min():.2f} to {minutes[:, c].max():.2f}")
n_pulses = np.array([len(p) for p in pulses.values()])
last = max(p.max() for p in pulses.values()) / P.FS_STIM
print(f"pulses per 10 s file {n_pulses.min()} to {n_pulses.max()}; latest pulse at {last:.3f} s; files per story "
      f"{pd.Series([k.split('/')[1] for k in pulses]).value_counts().to_dict()}")
hdr = {re.sub(r'\s', '', m) for n in files.index if n.endswith(".vhdr")
       for m in re.findall(r"^(?:SamplingInterval|BinaryFormat|DataOrientation|Ch\d)=.*$", P.read_text(files, n), re.M)}
print("header fields, over all .vhdr files:", sorted(hdr))
heads = np.corrcoef(np.array([np.diff(r["info"]["head"]) for r in results]))
print(f"largest |correlation| of the EEG of two participants (6 s, first differences): {np.abs(heads - np.eye(25)).max():.3f}")
#%% clock
W = np.array([r["w"] for r in results])                  # participants x conditions x samples, microvolts
ABR = P.bandpass(W)                                      # 150 to 2000 Hz, causal, first order
LP = P.lowpass500(ABR)                                   # 500 Hz low-pass, zero phase, for picking
SHUF = P.bandpass(np.array([r["w_shuffled"] for r in results]))
snr_db, to_0db = P.waveform_snr(ABR)
shuf_db, _ = P.waveform_snr(SHUF)
print("waveform SNR (dB), true pulse times against pulse times of another trial")
for c, snr in enumerate(P.SNRS):
    print(f"  {snr:6s} true: mean {snr_db[:, c].mean():5.1f}, lowest participant {snr_db[:, c].min():5.1f};   "
          f"shuffled: mean {shuf_db[:, c].mean():5.1f}, highest {shuf_db[:, c].max():5.1f}")
#%% finding-behavior-not-deposited
print("files whose name suggests behavior:", [n for n in files.index if re.search(r"beh|crm|\.tab$", n, re.I)])
print("kinds of files:", sorted({n.rsplit("_", 1)[-1] for n in files.index if n.startswith("sub-")}))
print("columns of participants.tsv:", list(people.columns))
#%% finding-sub19-trials
i19 = results[18]["info"]
print("participant 19, trials per condition:", dict(zip(P.SNRS, i19["n_trials"])), "(others 180 each)")
print("trials the end of a file cuts short:", {r["info"]["sub"]: r["info"]["cut_short"] for r in results if r["info"]["cut_short"]})
print("start triggers per file", i19["n_starts"], "; start-to-end intervals found", i19["n_lengths"])
#%% finding-sub23-triggers
for r in results:
    lengths = r["info"]["lengths"]
    odd = lengths[(lengths < 99801) | (lengths > 99804)]
    if len(odd):
        print(f"participant {r['info']['sub']}: {len(odd)} of {len(lengths)} start-to-end intervals outside 99801 to 99804 samples: {odd.tolist()}")
text = P.read_text(files, "sub-23/eeg/sub-23_task-peakysnr_run-01_eeg.vmrk")
print("New Segment markers in sub-23 run 1 (sample, time):", re.findall(r"New Segment,,(\d+),\d+,\d+,(\d{17})", text))
#%% finding-polarity-not-in-events
ev = P.read_tsv(files, "sub-25/eeg/sub-25_task-peakysnr_run-01_events.tsv")
print("columns of events.tsv:", list(ev.columns))
print("speech trials with inverted audio, decoded from the triggers, by participant:", dict(zip(info["sub"], info.flips)))
print("README mentions inversion:", bool(re.search("polarity|invert|flip", P.read_text(files, "README"), re.I)))
#%% finding-tube-delay
print("events.tsv onset minus start trigger, all participants (samples at 10 kHz):", sorted({x for v in info.tsv_minus_trigger for x in v}))
#%% finding-same-audiogram
hl = [c for c in people.columns if c.endswith("Hz")]
print(people[people.duplicated(hl, keep=False)][["participant_id", "Age", "Gender", *hl]].to_string(index=False))
#%% finding-ages
print("ages:", np.sort(age).tolist())
print("participants aged 19 to 25:", int(((age >= 19) & (age <= 25)).sum()), "(paper: 20)")
#%% claim:fig2-peaky-thresholds-same
beh_files = P.list_behaviour()
with ThreadPoolExecutor(8) as pool:
    beh = list(pool.map(lambda f: P.read_thresholds(f["path"]), beh_files))
usable = {}
for f, b in zip(beh_files, beh):
    if len(b["tracks"]) >= 6:
        usable.setdefault(f["sub"], []).append({**b, "th": b["tracks"][-6:].mean(0)})
    else:
        print(f"not usable: participant {f['sub']}, {b['date'][:16]}, {len(b['tracks'])} complete track pairs")
print("usable files per participant:", {s: len(u) for s, u in usable.items() if len(u) != 1}, "and 1 for the others;",
      "reversals per track:", sorted({n for u in usable.values() for b in u for n in b["n_reversals"]}))

def thresholds(second_file_for=()):
    return np.array([usable[s][1 if s in second_file_for else 0]["th"] for s in range(1, 26)])

rows = []
for second in [(), (1,), (2,), (1, 2)]:
    th = thresholds(second)
    t = stats.ttest_rel(th[:, 0], th[:, 1])
    rows.append({"second file for": str(second), "unaltered": th[:, 0].mean(), "peaky": th[:, 1].mean(),
                 "SEM unaltered": th[:, 0].std(ddof=1) / 5, "SEM peaky": th[:, 1].std(ddof=1) / 5,
                 "peaky minus unaltered": np.diff(th, axis=1).mean(), "t(24)": t.statistic, "p": t.pvalue})
print(pd.DataFrame(rows).round(3).to_string(index=False))
crm = thresholds()                      # first usable file, as the criterion says
peaky_th = crm[:, 1]
print("participants 1 and 2, every usable file:", {s: [(b["date"][:16], b["th"].round(2).tolist()) for b in usable[s]] for s in (1, 2)})
#%% claim:behavior-participant-link
when = lambda s, fmt: datetime.strptime(s, fmt)
eeg_day = [when(r["info"]["recorded"][0], "%Y%m%d%H%M%S") for r in results]
beh_day = [[when(b["date"][:19], "%Y-%m-%d %H_%M_%S") for b in usable[s]] for s in range(1, 26)]
same = np.array([[any(b.date() == e.date() for b in beh_day[(i + k) % 25]) for i, e in enumerate(eeg_day)] for k in range(25)])
print(f"participants with a usable file {len(usable)} of 25; with one from the day of their EEG {same[0].sum()} of 25")
for i in np.flatnonzero(~same[0]):
    print(f"  participant {i + 1}: EEG {eeg_day[i]}, behavior {[str(b) for b in beh_day[i]]}")
gap = [min((e - b).total_seconds() / 3600 for b in bs if b.date() == e.date()) for e, bs, ok in zip(eeg_day, beh_day, same[0]) if ok]
print(f"on the shared days behavior started {min(gap):.2f} to {max(gap):.2f} h before the EEG")
print(f"numbers shifted by 1 to 24: {same[1:].sum(1).min()} to {same[1:].sum(1).max()} of 25, mean {same[1:].sum(1).mean():.1f}")
#%% measures
V = P.pick_wave_v(ABR, LP)                      # the Methods
VC = P.pick_as_code(W)                          # variant B3, the deposited plotting code
AMP = {"B1": V["amp_b1"], "B2": V["amp_b2"], "B3 (code)": VC["amp_b2"]}
READINGS = ["B1", "B2"]
by_story = P.bandpass(np.array([r["w_story"] for r in results]).mean(2))
VS = P.pick_wave_v(by_story, P.lowpass500(by_story))
VN = P.pick_wave_v(SHUF, P.lowpass500(SHUF))
print("latency (ms) by participant and condition; picks at the edge of the window:", int(V["at_edge"].sum()),
      "of 100; trough before peak:", int(V["trough_first"].sum()))
print(pd.DataFrame(np.c_[V["lat"], VC["lat"]], index=range(1, 26),
                   columns=[*P.SNRS, *[f"code {s}" for s in P.SNRS]]).round(1).to_string())
print("edge picks (participant, condition):", [(int(a) + 1, P.SNRS[b]) for a, b in np.argwhere(V["at_edge"])])

def within(value, expected, tol):
    return np.abs(np.asarray(value) - np.asarray(expected)) <= np.asarray(tol) + 1e-12

def by_gender(x):
    return f"female {np.round(x[~male].mean(0), 3)}, male {np.round(x[male].mean(0), 3)}"
#%% claim:fig3-clear-abr-all-conditions
grand = ABR.mean(0)
span = slice(P.ms_index(0), P.ms_index(16) + 1)
peak = np.array([P.T_MS[span][g[span].argmax()] for g in grand])
for c, snr in enumerate(P.SNRS):
    print(f"{snr:6s} largest peak at {peak[c]:.1f} ms, {1e3 * grand[c][span].max():.1f} nV; waveform SNR lowest "
          f"{snr_db[:, c].min():.1f} dB, participants above 0 dB {(snr_db[:, c] > 0).sum()} of 25; "
          f"shuffled pulses {(shuf_db[:, c] > 0).sum()} of 25")
print("all peaks within 6.75 to 8.25 ms:", within(peak, 7.5, 0.75).all(), "; all waveforms above 0 dB:", (snr_db > 0).all())
fig, ax = plt.subplots(figsize=(6.5, 3))
t = (P.T_MS >= -4) & (P.T_MS <= 16)
for c, snr in enumerate(P.SNRS):
    sem = ABR[:, c][:, t].std(0, ddof=1) / 5
    ax.fill_between(P.T_MS[t], grand[c][t] - sem, grand[c][t] + sem, color=SNR_COLORS[c], alpha=0.2, lw=0)
    ax.plot(P.T_MS[t], grand[c][t], color=SNR_COLORS[c], lw=2, label=snr)
ax.axhline(0, color=GRID, lw=1, zorder=0)
ax.set(xlabel="Latency (ms)", ylabel="Potential (µV)", title="Grand average ABR, 25 participants (band: SEM)")
ax.legend(title="Speech SNR")
plt.show()
print(f"plotted range {grand[:, t].min():.3f} to {grand[:, t].max():.3f} uV; all inside the axes")
#%% claim:fig3-waves-i-and-iii-visible
W1, W3 = (2.7, 3.9), (5.0, 6.6)
g_at = lambda w, ms: w[P.ms_index(ms)] if np.isfinite(ms) else np.nan
rows = []
for c, snr in enumerate(P.SNRS):
    one, three = P.early_wave(grand[c], W1, False), P.early_wave(grand[c], W3, True)
    maxima = [sum(P.early_wave(a[c], w, False)[1] == "maximum" for a in ABR) for w in (W1, W3)]
    noise = [sum(P.early_wave(a[c], w, False)[1] == "maximum" for a in SHUF) for w in (W1, W3)]
    rows.append({"SNR": snr, "wave I (ms)": one[0], "kind": one[1], "nV": 1e3 * g_at(grand[c], one[0]),
                 "wave III (ms)": three[0], "kind ": three[1], "nV ": 1e3 * g_at(grand[c], three[0]),
                 "wave V nV": 1e3 * grand[c][span].max(), "participants with a maximum, I and III": maxima,
                 "same, shuffled pulses": noise})
early = pd.DataFrame(rows)
print(early.round(2).to_string(index=False))
i1 = P.ms_index(early["wave I (ms)"][0])
print(f"clean wave I stands {1e3 * (grand[0][i1] - grand[0][i1 - 15:i1].min()):.1f} nV above the lowest point of the 1.5 ms "
      f"before it and {1e3 * (grand[0][i1] - grand[0][i1:i1 + 15].min()):.1f} nV above that of the 1.5 ms after it; "
      f"SD of the grand average from -480 to -20 ms {1e3 * grand[0][P.ms_index(-480):P.ms_index(-20)].std():.2f} nV")
#%% claim:fig3-wave-iii-amplitude-not-latency
lat3 = early["wave III (ms)"].to_numpy()
a = np.array([g_at(grand[c], lat3[c]) for c in range(4)])
b = np.array([a[c] - grand[c][P.ms_index(W1[0]):P.ms_index(lat3[c])].min() for c in range(4)])
v_amp = grand[:, span].max(1)
print("wave III latency (ms)", lat3.round(1), " wave V", peak.round(1))
for name, x in (("(a) voltage", a), ("(b) above the lowest point before", b), ("wave V voltage", v_amp)):
    print(f"{name:34s} nV {np.round(1e3 * x, 1)}  falls at each step {bool((np.diff(x) < 0).all())}  fall clean to -6 dB {100 * (1 - x[3] / x[0]):.0f}%")
print(f"latency change clean to -6 dB: wave III {lat3[3] - lat3[0]:+.1f} ms, wave V {peak[3] - peak[0]:+.1f} ms")
#%% claim:fig4a-amplitude-means
expected, tol = [0.15, 0.10, 0.08, 0.05], [0.015, 0.01, 0.008, 0.005]
for name, x in {**AMP, "B1, stories averaged": VS["amp_b1"], "B2, stories averaged": VS["amp_b2"],
                "B1, shuffled pulses": VN["amp_b1"], "B2, shuffled pulses": VN["amp_b2"]}.items():
    m = x.mean(0)
    print(f"{name:22s} mean {m.round(3)} SEM {(x.std(0, ddof=1) / 5).round(3)} within tolerance {within(m, expected, tol)} falls at each step {bool((np.diff(m) < 0).all())}")
print("B2,", by_gender(AMP["B2"]))
fig, axes = plt.subplots(1, 3, figsize=(9, 2.8))
for ax, x, label in zip(axes, (AMP["B2"], AMP["B2"] / AMP["B2"][:, [0]], V["lat"]),
                        ("Wave V amplitude, B2 (µV)", "Amplitude relative to clean, B2", "Wave V latency (ms)")):
    ax.plot(P.SNRS, x.T, color=MUTED, lw=0.8, alpha=0.5)
    ax.errorbar(P.SNRS, x.mean(0), x.std(0, ddof=1) / 5, color=SNR_COLORS[3], lw=2, marker="o", ms=5)
    ax.set(xlabel="Speech SNR", title=label)
fig.suptitle("Gray: participants. Blue: mean and SEM", y=1.04, fontsize=9)
fig.tight_layout()
plt.show()
print(f"ranges: amplitude {AMP['B2'].min():.3f} to {AMP['B2'].max():.3f} uV, relative {(AMP['B2'] / AMP['B2'][:, [0]]).min():.2f} to 1, latency {V['lat'].min():.1f} to {V['lat'].max():.1f} ms; all inside the axes")
#%% claim:fig4a-amplitude-falls-every-participant
for name, x in AMP.items():
    s = P.slopes(x)[:, 0]
    print(f"{name:10s} (a) negative slope {(s < 0).sum()} of 25 (steepest {s.min():.4f}, shallowest {s.max():.4f} uV per doubling); "
          f"(b) falls at each step {(np.diff(x) < 0).all(1).sum()} of 25")
#%% claim:fig4a-amplitude-snr-effect
def fit(values, x=P.LOG2N):
    return {"C1": P.Lmm(values, male, x), "C2": P.Lmm(values, male, x, correlated=False)}

def show(models, digits=4, type1=True):
    rows = []
    for name, m in models.items():
        an, one = m.anova(), m.anova(1)
        rows.append({"model": name, "singular": m.singular,
                     **{k: f"{b:.{digits}f} ± {s:.{digits}f}" for k, b, s in zip(m.names, m.beta, m.se)},
                     **{f"{k}: F(1, df), p": f"{an.F[k]:.2f} ({an.df[k]:.1f}), {an.p[k]:.2g}" for k in an.index},
                     **({"type I SNR, gender p": f"{one.p['SNR']:.2g}, {one.p['gender']:.2g}"} if type1 else {})})
    print(pd.DataFrame(rows).T.to_string(header=False))

M = {name: fit(x) for name, x in AMP.items()}
show({f"{b} {c}": m for b in M for c, m in M[b].items()})
print("\nSNR p < 0.05 under every reading:", all(M[b][c].anova().p["SNR"] < 0.05 for b in READINGS for c in M[b]))
for b in READINGS:
    for c, m in M[b].items():
        print(f"{b} {c}: intercept, slope within tolerance {within(m.beta[:2], [0.159, -0.046], [0.008, 0.002])}; partial eta squared {m.anova().eta2p['SNR']:.2f}")
# Check of the model code: for balanced data the C1 tests equal ordinary tests on each participant's own line.
s = P.slopes(AMP["B2"])
for name, col in (("slope", 0), ("intercept", 1)):
    t = stats.ttest_ind(s[male, col], s[~male, col])
    print(f"check, male minus female {name} from single fits: {s[male, col].mean() - s[~male, col].mean():.4f}, F = t^2 = {t.statistic ** 2:.3f}, p = {t.pvalue:.5f}; "
          f"mixed model F = {M['B2']['C1'].anova().F['interaction' if col == 0 else 'gender']:.3f}")
#%% claim:fig4a-amplitude-gender-effect
for b in READINGS:
    for c, m in M[b].items():
        an = m.anova()
        print(f"{b} {c}: gender F {an.F['gender']:.2f}, p {an.p['gender']:.4f}; interaction F {an.F['interaction']:.2f}, p {an.p['interaction']:.4f}; "
              f"male change of intercept {m.beta[2]:.4f} ± {m.se[2]:.4f}, of slope {m.beta[3]:.4f} ± {m.se[3]:.4f}; within tolerance {within(m.beta[2:], [-0.037, 0.012], [0.014, 0.004])}")
m = M["B3 (code)"]["C1"]; an = m.anova()
print(f"variant B3 C1: gender F {an.F['gender']:.2f}, p {an.p['gender']:.4f}; interaction F {an.F['interaction']:.2f}, p {an.p['interaction']:.4f}; {m.beta[2]:.4f}, {m.beta[3]:.4f}")
print("type I test of gender, p:", {f"{b} {c}": round(float(m.anova(1).p["gender"]), 4) for b in M for c, m in M[b].items()})
#%% claim:fig4a-oldest-have-small-responses
oldest = np.argsort(-age, kind="stable")[:3]
print("oldest:", [(f"sub-{i + 1:02d}", int(age[i])) for i in oldest], "; next oldest", np.sort(age)[-4])
for name, x in AMP.items():
    for label, y in (("(a) clean", x[:, 0]), ("(b) mean of four", x.mean(1))):
        print(f"{name:10s} {label:17s} ranks from the smallest {stats.rankdata(y)[oldest].astype(int)}; among the four smallest {(stats.rankdata(y)[oldest] <= 4).sum()} of 3")
#%% claim:fig4a-two-thirds-reduction
for name, x in AMP.items():
    r = [1 - x[:, 3].mean() / x[:, 0].mean(), 1 - (x[:, 3] / x[:, 0]).mean()]
    print(f"{name:10s} (a) from the means {r[0]:.3f}, (b) mean of normalized {r[1]:.3f}; within 0.600 to 0.734 {within(r, 0.667, 0.067)}")
#%% claim:fig4b-slope-proportional-to-clean-amplitude
for b in AMP:
    x, line = AMP[b][:, 0], P.slopes(AMP[b])[:, 0]
    readings = {"(a) model C1": M[b]["C1"].participant_slope, "(a) model C2": M[b]["C2"].participant_slope, "(b) line": line,
                "variant, model slope column alone, C1": M[b]["C1"].participant_slope_column}
    for label, y in readings.items():
        r = stats.pearsonr(x, y)
        print(f"{b:10s} {label:38s} r = {r.statistic:.3f}, p = {r.pvalue:.1e}")
x = AMP["B2"]
r = stats.pearsonr(x[:, 0], P.slopes(x[:, 1:], P.LOG2N[1:])[:, 0])
print(f"without the shared point, B2 clean amplitude against the line through the three masked conditions: r = {r.statistic:.3f}, p = {r.pvalue:.1e}")
r = stats.pearsonr(x[:, 0], P.slopes(x / x[:, [0]])[:, 0])
print(f"clean amplitude against the normalized slope (0 if exactly proportional), B2: r = {r.statistic:.3f}, p = {r.pvalue:.2f}")
#%% claim:fig4b-normalized-amplitude-snr-effect
NORM = {b: x / x[:, [0]] for b, x in AMP.items()}
MN = {b: fit(x[:, 1:], P.LOG2N[1:]) for b, x in NORM.items()}
show({f"{b} {c}": m for b in MN for c, m in MN[b].items()}, 3, type1=False)
for b in READINGS:
    for c, m in MN[b].items():
        print(f"{b} {c}: SNR p {m.anova().p['SNR']:.1e}; intercept, slope within tolerance {within(m.beta[:2], [0.997, -0.286], [0.022, 0.010])}")
print("variant, clean included, C1:", {b: P.Lmm(x, male).beta[:2].round(3).tolist() for b, x in NORM.items()}, "(paper 0.999, -0.287)")
#%% claim:fig4b-normalized-amplitude-no-gender-effect
for b in MN:
    for c, m in MN[b].items():
        an = m.anova()
        print(f"{b:10s} {c}: gender F {an.F['gender']:.3f}, p {an.p['gender']:.3f}, eta2p {an.eta2p['gender']:.1e}; interaction F {an.F['interaction']:.3f}, p {an.p['interaction']:.3f}, "
              f"eta2p {an.eta2p['interaction']:.1e}; male change {m.beta[2]:+.3f} ± {m.se[2]:.3f}, slope {m.beta[3]:+.3f} ± {m.se[3]:.3f}; singular {m.singular}")
#%% claim:fig4c-latency-means
expected_lat = [7.60, 7.64, 7.68, 7.73]
repick = lambda pick, w, end: np.where(np.arange(100).reshape(25, 4) == 5 * 4 + 3, pick(w, end)["lat"], pick(w, None)["lat"])
by_methods = lambda w, end: P.pick_wave_v(P.bandpass(w), P.lowpass500(P.bandpass(w)), (P.V_WINDOW[0], end or P.V_WINDOW[1]))
LAT = V["lat"]
LAT_FIXED = repick(by_methods, W, 9.5)            # participant 6 at -6 dB picked before 9.5 ms
CODE_08 = VC["lat"] + 0.1                         # the code's 0.8 ms delay
CODE_FIXED = repick(P.pick_as_code, W, 9.5) + 0.1
nofilter = P.pick_wave_v(ABR, ABR)["lat"]
variants = {"Methods (main)": LAT, "Methods, 0.8 ms delay": LAT + 0.1, "Methods, no 500 Hz low-pass": nofilter,
            "Methods, stories averaged": VS["lat"], "code's picking, 0.9 ms delay": VC["lat"], "code's picking and 0.8 ms delay": CODE_08,
            "Methods, sub-06 at -6 dB repicked": LAT_FIXED, "code and 0.8 ms, sub-06 at -6 dB repicked": CODE_FIXED}
for name, x in variants.items():
    m = x.mean(0)
    print(f"{name:43s} {m.round(3)} within 0.1 ms {within(m, expected_lat, 0.1)} rises at each step {bool((np.diff(m) > 0).all())}")
print("SEM, main:", (LAT.std(0, ddof=1) / 5).round(3), ";", by_gender(LAT))
print("sub-06:", {k: variants[k][5].round(1).tolist() for k in ("Methods (main)", "Methods, sub-06 at -6 dB repicked", "code and 0.8 ms, sub-06 at -6 dB repicked")})
w6 = LP[5, 3]
early6, late6 = (w6[P.ms_index(a):P.ms_index(b) + 1].max() for a, b in ((6.8, 9.5), (9.5, 11.5)))
print(f"sub-06 at -6 dB, low-passed ABR: maximum from 6.8 to 9.5 ms {1e3 * early6:.1f} nV, from 9.5 to 11.5 ms {1e3 * late6:.1f} nV")
#%% claim:fig4c-latency-rises-every-participant
def rising(x):
    s = P.slopes(x)[:, 0]
    return s, int((s > 1e-9).sum()), [(int(i) + 1, round(float(s[i]), 4) + 0.0) for i in np.flatnonzero(s <= 1e-9)]
for name in ("Methods (main)", "code's picking and 0.8 ms delay", "Methods, no 500 Hz low-pass", "Methods, sub-06 at -6 dB repicked", "code and 0.8 ms, sub-06 at -6 dB repicked"):
    s, n, rest = rising(variants[name])
    print(f"{name:43s} positive {n} of 25; not positive (participant, slope) {rest}; largest {s.max():.3f} ms per doubling")
print("sub-20 latencies, main:", LAT[19].round(1).tolist())
#%% claim:fig4c-latency-snr-effect
ML = fit(LAT)
others = {"no 6 dB repick: code, 0.8 ms": CODE_08, "sub-06 repicked: Methods": LAT_FIXED, "sub-06 repicked: code, 0.8 ms": CODE_FIXED}
MV = {k: P.Lmm(x, male) for k, x in others.items()}
show({"Methods C1": ML["C1"], "Methods C2": ML["C2"], **{f"C1, {k}": m for k, m in MV.items()}}, 3)
for c, m in ML.items():
    print(f"{c}: SNR p {m.anova().p['SNR']:.4f}; intercept, slope within tolerance {within(m.beta[:2], [7.458, 0.061], [0.083, 0.011])}")
print("with the code's 0.8 ms delay the intercept is", round(ML["C1"].beta[0] + 0.1, 3))
#%% claim:fig4c-latency-longer-in-males
for c, m in {**ML, **MV}.items():
    an = m.anova()
    print(f"{c:31s} gender F {an.F['gender']:.2f}, df {an.df['gender']:.1f}, p {an.p['gender']:.4f}; males {m.beta[2]:+.3f} ± {m.se[2]:.3f} ms, within tolerance {within(m.beta[2], 0.375, 0.138)}")
print("type I test of gender, p:", {c: round(float(m.anova(1).p["gender"]), 4) for c, m in ML.items()})
#%% claim:fig4c-latency-slope-no-gender-difference
for c, m in {**ML, **MV}.items():
    an = m.anova()
    print(f"{c:31s} interaction F {an.F['interaction']:.2f}, p {an.p['interaction']:.3f}; male change of slope {m.beta[3]:+.3f} ± {m.se[3]:.3f} ms per doubling (paper -0.009 ± 0.019)")
#%% claim:fig5b-waveform-snr
VARIANT_SNR, variant_time = P.waveform_snr(P.bandpass(W, 1500.0))
story_snr, _ = P.waveform_snr(by_story)
exp5, tol5 = [15.8, 15.5, 14.7, 11.8, 4], [1.58, 1.55, 1.47, 1.18, 0.4]
for name, x in (("main", snr_db), ("1500 Hz edge (code)", VARIANT_SNR), ("stories averaged", story_snr)):
    m = np.r_[x.mean(0), x.mean(0)[0] - x.mean(0)[3]]
    print(f"{name:20s} clean, 0, -3, -6 dB, difference {m.round(2)}  within tolerance {within(m, exp5, tol5)}")
print("SEM", (snr_db.std(0, ddof=1) / 5).round(2), "; range", snr_db.min().round(1), "to", snr_db.max().round(1), "dB; set to -10 dB:", int((snr_db <= -10).sum()))
print(by_gender(snr_db))
#%% claim:fig5a-fast-recording-clean-to-minus3
order = np.sort(to_0db, 0)
t90, longest = order[22], order[24]                       # 23 of 25 participants
pooled = np.sort(to_0db[:, :3].ravel())[67]               # 68 of 75 recordings
print("90% of recordings by (min): clean, 0, -3, -6 dB", t90.round(2), "; all by", longest.round(2))
print(f"readings: (a) each {within(t90[:3], 3, 0.3)}, (b) slowest {t90[:3].max():.2f} {within(t90[:3].max(), 3, 0.3)}, (c) taken together {pooled:.2f} {within(pooled, 3, 0.3)}; all under 5 min {bool((longest[:3] < 5).all())}")
vt = np.sort(variant_time, 0)
print("variant, 1500 Hz edge: 90%", vt[22].round(2), "all", vt[24].round(2))
grow = np.full((25, 4), np.nan)                          # variant: ABRs from growing numbers of trials
for i, r in enumerate(results):
    for c, curve in enumerate(r["growing"]):
        hit = np.flatnonzero(curve >= 0)
        grow[i, c] = (hit[0] + 1) * 3 * P.DUR / 60 if len(hit) else np.inf
gs = np.sort(grow, 0)
print("variant, first time the ABR of the trials so far is at 0 dB or more (every 3 trials): 90%", gs[22].round(2), "all", gs[24].round(2), "median", np.median(grow, 0).round(2))
fig, ax = plt.subplots(figsize=(5.5, 3))
for c, snr in enumerate(P.SNRS):
    ax.step(np.r_[0, order[:, c], 12], np.r_[0, np.arange(1, 26), 25] / 25, where="post", color=SNR_COLORS[c], lw=2, label=snr)
ax.set(xlabel="Recording time (min)", ylabel="Share of participants at 0 dB", xlim=(0, 12), title="Time for the ABR to reach a waveform SNR of 0 dB")
ax.legend(title="Speech SNR", loc="lower right")
plt.show()
print(f"plotted times {to_0db.min():.2f} to {to_0db.max():.2f} min; all inside the axes")
#%% claim:fig5a-recording-time-minus6
print(f"-6 dB: 90% by {t90[3]:.2f} min (7.2 to 8.8), {within(t90[3], 8, 0.8)}; all by {longest[3]:.2f} min (8.1 to 9.9), {within(longest[3], 9, 0.9)}")
print(f"participants still to come after 8 min: {(to_0db[:, 3] > 8).sum()}; variants, 1500 Hz edge {vt[22, 3]:.2f} and {vt[24, 3]:.2f}, growing trials {gs[22, 3]:.2f} and {gs[24, 3]:.2f}")
#%% claim:fig5a-median-under-2-min
med = np.median(to_0db, 0)
print("median (min)", med.round(2), "under 2 min", med < 2, "; 1500 Hz edge", np.median(variant_time, 0).round(2), "; growing trials", np.median(grow, 0).round(2))
#%% claim:extreme-snrs-amplitude-slope
def explained(x, cols):
    return 100 * stats.pearsonr(P.slopes(x)[:, 0], P.slopes(x[:, cols], P.LOG2N[cols])[:, 0]).statistic ** 2
EXT, INN = [0, 3], [1, 2]
for name, x in AMP.items():
    v = explained(x, EXT)
    print(f"{name:10s} {v:.1f}% within 89.7 to 109.7: {within(v, 99.7, 9.97)}")
rng_slope = P.LOG2N - P.LOG2N.mean()
print("weights of the four conditions in the full slope:", (rng_slope / (rng_slope ** 2).sum()).round(3))
#%% claim:extreme-snrs-latency-slope
for name in ("Methods (main)", "code's picking and 0.8 ms delay", "Methods, sub-06 at -6 dB repicked", "code and 0.8 ms, sub-06 at -6 dB repicked"):
    v = explained(variants[name], EXT)
    print(f"{name:43s} {v:.1f}% within 87.3 to 106.7: {within(v, 97, 9.7)}")
#%% claim:inner-snrs-predict-poorly
for name, x in AMP.items():
    v = explained(x, INN)
    print(f"amplitude {name:33s} {v:.1f}% within 32.4 to 39.6: {within(v, 36, 3.6)}; extremes {explained(x, EXT):.1f}%")
for name in ("Methods (main)", "code's picking and 0.8 ms delay", "Methods, sub-06 at -6 dB repicked", "code and 0.8 ms, sub-06 at -6 dB repicked"):
    v = explained(variants[name], INN)
    print(f"latency {name:43s} {v:.1f}% within 7.2 to 8.8: {within(v, 8, 0.8)}; extremes {explained(variants[name], EXT):.1f}%")
#%% claim:fig6a-amplitude-slope-no-correlation
second = thresholds((2,))[:, 1]
def relate(label, y):
    r, q = stats.pearsonr(peaky_th, y), stats.pearsonr(second, y)
    print(f"{label:43s} r = {r.statistic:+.3f}, p = {r.pvalue:.2f};   with participant 2's second file r = {q.statistic:+.3f}, p = {q.pvalue:.2f}")
for b in AMP:
    relate(f"{b}, line", P.slopes(AMP[b])[:, 0])
    relate(f"{b}, model C1", M[b]["C1"].participant_slope)
relate("B1, model C1, slope column alone", M["B1"]["C1"].participant_slope_column)
r = stats.pearsonr(peaky_th, P.slopes(AMP["B1"])[:, 0]).confidence_interval()
print(f"B1 line, 95% interval of r {r.low:.2f} to {r.high:.2f}")
#%% claim:fig6b-normalized-slope-no-correlation
for b in NORM:
    relate(f"{b}, slope", P.slopes(NORM[b])[:, 0])
    relate(f"{b}, intercept (as the code)", P.slopes(NORM[b])[:, 1])
r = stats.pearsonr(peaky_th, P.slopes(NORM["B1"])[:, 0]).confidence_interval()
print(f"B1 slope, 95% interval of r {r.low:.2f} to {r.high:.2f}")
#%% claim:fig6c-latency-slope-no-correlation
for name in ("Methods (main)", "code's picking and 0.8 ms delay", "Methods, sub-06 at -6 dB repicked", "code and 0.8 ms, sub-06 at -6 dB repicked"):
    relate(name, P.slopes(variants[name])[:, 0])
relate("Methods (main), model C1", ML["C1"].participant_slope)
r = stats.pearsonr(peaky_th, P.slopes(LAT)[:, 0]).confidence_interval()
print(f"main, 95% interval of r {r.low:.2f} to {r.high:.2f}")
E
cat > $TMPDIR/w/nb/dev.py <<'E'
import sys,pickle,re,os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["MPLBACKEND"]="agg"
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,"entries/polonenko-2025")
import peaky as P
F,pul=pickle.load(open(D+"/../pul.pkl","rb")); P.load_pulses=lambda f:pul
P.process_all=lambda a,b:[pickle.load(open(f"{D}/../r{s}.pkl","rb")) for s in range(1,26)]
import matplotlib.pyplot as plt; k=[0]
def sh(): k[0]+=1; plt.savefig(f"{D}/fig{k[0]}.png",dpi=80,bbox_inches="tight"); plt.close("all")
plt.show=sh
for part in re.split(r"^#%% ",open(D+"/code.py").read(),flags=re.M)[1:]:
    tag,code=part.split("\n",1); print("\n#####",tag); exec(compile(code,tag,"exec"),globals())
E
cd $TMPDIR/w/nb; ../v/bin/python dev.py > dev.txt 2>&1; date -u; head -c 28000 dev.txt
```

```
Wed Dec 30 06:30:33 UTC 2026
Wed Dec 30 06:30:50 UTC 2026

##### setup
2248 files in ds005408 1.0.1; pulse times of 1980 speech files, 0 s
25 participants' EEG streamed and responses derived, 0.0 min

##### sanity
participants 25: 16 female, 9 male; age 19 to 37, mean 23.4, SD 5.5 (paper: 16 and 9, 19 to 37, 23.4, 5.5)
 sub  files  minutes  click trials speech trials (clean, 0, -3, -6 dB)          raw SD (uV, per file and channel) event minus trigger (samples)  wrong labels  clock (ppm)  largest trial weight
   1      1    139.7            60                [180, 180, 180, 180]                   [[90.699997, 92.199997]]                           [8]             0        -24.5                 0.020
   2      1    136.3            60                [180, 180, 180, 180]                        [[17.700001, 17.0]]                           [8]             0        -25.3                 0.012
   3      1    133.0            60                [180, 180, 180, 180]                        [[27.4, 26.700001]]                           [8]             0        -25.1                 0.019
   4      2    133.9            60                [180, 180, 180, 180] [[1100.400024, 1128.5], [21.0, 19.200001]]                           [8]             0        -24.8                 0.015
   5      1    137.7            60                [180, 180, 180, 180]                   [[62.400002, 61.599998]]                           [8]             0        -24.5                 0.018
   6      1    135.3            60                [180, 180, 180, 180]                 [[267.700012, 265.100006]]                           [8]             0        -25.3                 0.016
   7      1    134.9            60                [180, 180, 180, 180]                             [[21.4, 15.1]]                           [8]             0        -25.4                 0.009
   8      2    148.2            60                [180, 180, 180, 180] [[1666.0, 1672.599976], [18.200001, 18.4]]                      
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; sed -i "s/no 6 dB repick: code, 0.8 ms/code's picking, 0.8 ms/" code.py; grep -n "claim:fig4c-latency-snr" dev.txt; sed -n '/##### claim:fig4c-latency-snr-effect/,$p' dev.txt | cut -c1-330; ls *.png
```

```
273:##### claim:fig4c-latency-snr-effect
##### claim:fig4c-latency-snr-effect
model                             Methods C1          Methods C2  C1, no 6 dB repick: code, 0.8 ms  C1, sub-06 repicked: Methods  C1, sub-06 repicked: code, 0.8 ms
singular                               False               False                             False                         False                              False
intercept                      7.176 ± 0.084       7.176 ± 0.087                     7.423 ± 0.084                 7.219 ± 0.083                      7.463 ± 0.082
slope                          0.151 ± 0.063       0.151 ± 0.065                     0.129 ± 0.058                 0.075 ± 0.010                      0.058 ± 0.012
male intercept                 0.383 ± 0.140       0.383 ± 0.144                     0.411 ± 0.139                 0.340 ± 0.138                      0.371 ± 0.136
male slope                    -0.065 ± 0.105      -0.065 ± 0.108                    -0.077 ± 0.097                 0.010 ± 0.017                     -0.006 ± 0.019
SNR: F(1, df), p          5.10 (23.0), 0.034  4.81 (28.3), 0.037                3.47 (23.0), 0.075         84.70 (23.0), 3.6e-09              32.25 (23.0), 8.8e-06
gender: F(1, df), p       7.45 (23.0), 0.012  7.04 (28.3), 0.013               8.72 (23.0), 0.0071            6.11 (23.0), 0.021                 7.38 (23.0), 0.012
interaction: F(1, df), p   0.39 (23.0), 0.54   0.37 (28.3), 0.55                 0.64 (23.0), 0.43             0.36 (23.0), 0.56                  0.11 (23.0), 0.75
type I SNR, gender p            0.019, 0.073         0.02, 0.064                       0.04, 0.052                2.4e-09, 0.016                       4e-06, 0.011
C1: SNR p 0.0337; intercept, slope within tolerance [False False]
C2: SNR p 0.0366; intercept, slope within tolerance [False False]
with the code's 0.8 ms delay the intercept is 7.276

##### claim:fig4c-latency-longer-in-males
C1                              gender F 7.45, df 23.0,
[... 85 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/fig1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/fig2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/fig3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  date -u; python3 - <<'E'
q="entries/polonenko-2025/peaky.py"; s=open(q).read()
s=s.replace('def list_files() -> pd.DataFrame:\n    """Every file of the pinned snapshot: size','def list_files(tag: str = SNAPSHOT) -> pd.DataFrame:\n    """Every file of a snapshot, by default the pinned one: size').replace("% (DATASET, SNAPSHOT))","% (DATASET, tag))")
open(q,"w").write(s)
import os
c=os.environ["TMPDIR"]+"/w/nb/code.py"; t=open(c).read()
t=t.replace("#%% sanity\n",'''#%% versions
import hashlib
older = P.list_files("1.0.0")             # the snapshot the paper cites
both = files.index.intersection(older.index)
print("only in 1.0.1:", sorted(set(files.index) - set(both)), "; only in 1.0.0:", sorted(set(older.index) - set(both)))
print("files whose checksum differs:", [n for n in both if files.id[n] != older.id[n]])
print("SHA-1 over the names and ids of all files of 1.0.1:", hashlib.sha1("".join(f"{n} {i};" for n, i in files.id.items()).encode()).hexdigest())
for n in files.index:
    if n.endswith("_eeg.eeg") or "/" not in n:
        print(f"  {n.split('/')[-1]:45s} {files.id[n]}")
#%% sanity
''',1)
open(c,"w").write(t)
E
cat > $TMPDIR/w/v.py <<'E'
import sys
sys.path.insert(0,"entries/polonenko-2025")
import peaky as P
a,b=P.list_files(),P.list_files("1.0.0"); k=a.index.intersection(b.index)
print(len(a),len(b),set(a.index)^set(b.index),[n for n in k if a.id[n]!=b.id[n]])
E
$TMPDIR/w/v/bin/python $TMPDIR/w/v.py
```

```
Wed Dec 30 06:31:17 UTC 2026
2248 2248 set() ['CHANGES', 'README', 'dataset_description.json']
```

**Agent**

The snapshots differ only in `CHANGES`, `README` and `dataset_description.json`. Writing the notebook text, README, entry and attempt record.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/nb/build.py <<'E'
import re,os,sys,yaml,nbformat as nbf
D=os.path.dirname(os.path.abspath(__file__)); ROOT="
claims={c["id"]:c for c in yaml.safe_load(open(ROOT+"/claims/polonenko-2025.yaml"))["claims"]}
code=dict(p.split("\n",1) for p in re.split(r"^#%% ",open(D+"/code.py").read(),flags=re.M)[1:])
OUT={k:"Reproduced" for k in claims}
for k in ("fig4c-latency-means","fig4c-latency-rises-every-participant","fig4c-latency-snr-effect","inner-snrs-predict-poorly"): OUT[k]="Partially reproduced"
ASSUMED={"fig3-clear-abr-all-conditions","fig3-wave-iii-amplitude-not-latency","fig4b-slope-proportional-to-clean-amplitude"}
def result(k): return f"**Result: {OUT[k].lower()}{', on an assumption' if k in ASSUMED else ''}.** "
CAVEAT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
rows="\n".join(f"| `{k}` | {c.get('data','dataset')} | tested |" for k,c in claims.items())
HEADER=f"""# The effect of speech masking on the human subcortical response (Polonenko & Maddox 2025)

**Paper.** Polonenko MJ, Maddox RK (2025), eNeuro 12(4), ENEURO.0561-24.2025, [doi:10.1523/eneuro.0561-24.2025](https://doi.org/10.1523/eneuro.0561-24.2025).

**Dataset.** OpenNeuro [ds005408](https://openneuro.org/datasets/ds005408/versions/1.0.1), snapshot 1.0.1, doi:10.18112/openneuro.ds005408.v1.0.1. The paper cites snapshot 1.0.0. The registry pinned 1.0.1, the newest; it differs from 1.0.0 only in `CHANGES`, `README` and `dataset_description.json`, which carry the updated citation (cell `versions` below compares the checksums), so every file analysed is the one the paper cites. The same cell prints the `id` of each recording and top-level file, and one digest over the ids of all files.

**Outside data.** The behavioral files are not in the dataset. They are read from the paper's code repository, [polonenkolab/peaky_snr](https://github.com/polonenkolab/peaky_snr) at commit `0973db8833a380bb4ee626446bdc406e1cb03210`, folder `data_beh_crm`.

**Claims.** Written by a reader from the paper's full text in PubMed Central (PMC11974362) and its code, before any analysis (`claims/polonenko-2025.yaml`). The link claim was added by the author of this attempt. No claim is blocked.

| Claim | Data | Status |
|---|---|---|
{rows}

**Methods in short.** Letters A, B and C are those of the claims file. The ABR of each condition comes from deconvolving the EEG with the glottal pulse trains, at the Methods' settings (A). Wave V is picked from 6.8 to 11.5 ms on the ABR low-passed at 500 Hz; its amplitude is read from that low-passed waveform (B1) or from the ABR itself at the same latencies (B2). B3 is a variant, the picking of the deposited code. Mixed models have correlated (C1) or uncorrelated (C2) random intercepts and slopes. Nothing here draws random numbers, so no seed is used. `peaky.py` says where each parameter comes from."""
SEC={}
def sec(tag,before,after=None): SEC[tag]=(before,after)
sec("setup","## Load\n\nThe EEG (16 GB) is streamed and reduced to one response per participant and condition as it loads. This takes about five minutes.")
sec("versions","Snapshot 1.0.1 against 1.0.0, and the checksums.")
sec("sanity","## Data check\n\nCounts, units, trigger decoding and clocks. `wrong labels` counts speech trials whose condition or story files in `events.tsv` differ from those decoded from the triggers in the raw marker file. The clock column is the correction between sound card and EEG clocks from the start and end triggers.",
"""Checks of the description against the data:

- 25 participants, 16 female and 9 male, with the paper's age range, mean and SD.
- Every participant has 180 speech trials per condition except participant 19 (179 at -3 dB). Each story fills the minutes the Methods state.
- Every speech trial's condition and files in `events.tsv` agree with the triggers in the raw file.
- Headers say 10 kHz, two channels, microvolts. The amplitudes below agree with the paper's in microvolts, which supports the scale.
- No two participants share a recording.""")
sec("clock","Do the pulse times share the EEG's clock? If they did not, the response to a trial's own pulses would be no better than the response to another trial's pulses (the code's shuffled regressor, shifted by two trials).",
"The pulse times and the EEG are aligned in every participant and condition: the lowest waveform SNR with true pulse times (5.4 dB) is above the highest with another trial's (4.0 dB).")
sec("finding-behavior-not-deposited","## Problems found in the data\n\nThe paper says that all experimental data are on OpenNeuro. The behavioral thresholds of Figures 2 and 6 are not in the dataset.")
sec("finding-sub19-trials","Participant 19 has one trial fewer at -3 dB, and the first file ends in the middle of a -6 dB trial. The code keeps that trial, with its epoch running into the next file, and so does this analysis (1 of 180 trials).")
sec("finding-sub23-triggers","Participant 23 has start-to-end trigger intervals up to 4 ms short, where every other recording holds to a few samples, and extra segment markers in the first file. One trial is 40 samples short; too little to matter here.")
sec("finding-polarity-not-in-events","From participant 7 on, half the speech trials were played with inverted polarity. The triggers record it; `events.tsv` and the README do not. The pulse regressor does not depend on it.")
sec("finding-tube-delay","The onsets in `events.tsv` are corrected for a tube delay of 0.8 ms, where the paper states 0.9 ms. This analysis starts from the raw triggers and applies 0.9 ms once.")
sec("finding-same-audiogram","Two pairs of participants have the same ten hearing thresholds. For participants 11 and 18, whose values vary across frequencies, this may be a copying error; the files cannot settle it. No claim uses the thresholds.")
sec("finding-ages","The paper counts 20 of 25 participants from 19 to 25 years; the dataset has 19.")
sec("measures","## Wave V\n\nLatency picks by the Methods and by the deposited code (B3), used by the claims on Figures 4 to 6.",
"Participant 6 at -6 dB stands out: 10.9 ms by the Methods and 10.7 ms by the code, against 7.5 to 7.7 ms in the other conditions. It drives the latency slopes below.")
def cl(tag,note,res): sec("claim:"+tag,note,result(tag)+res)
cl("fig2-peaky-thresholds-same","Participants 1 and 2 have two usable files each; the criterion takes the first. The other choices are shown.",
"Mean thresholds are 1.41 dB for unaltered and 1.57 dB for peaky speech, both within tolerance, and do not differ (difference 0.16 dB, t(24) = -0.75, p = 0.46). Every choice of file gives p of 0.44 or more. Participant 2's second file gives means of 1.23 and 1.36 dB with SEMs of 0.315 and 0.343, closer to the paper's 1.20 ± 0.31 and 1.38 ± 0.33.")
cl("behavior-participant-link","A check by the registry: do the behavioral files' participant numbers name the same people as the dataset's?",
"All 25 numbers have a usable behavioral file, and 24 of 25 have one from the day of their EEG, starting 0.70 to 3.04 h before it. With the numbers shifted, 0 to 4 of 25 agree. Participant 3's behavioral file is from two days after the EEG.")
cl("fig3-clear-abr-all-conditions","\"Clear\" is judged with the paper's 0 dB waveform SNR, an assumption of the criterion.",
"The largest peak of the grand average is at 7.3 to 7.5 ms in every condition and every participant's waveform SNR is above 0 dB (lowest 5.4 dB). The threshold is lenient: 2 or 3 of 25 responses to another trial's pulses pass it too.")
cl("fig3-waves-i-and-iii-visible","",
"In the clean grand average wave I is a maximum at 3.1 ms and wave III a shoulder at 5.8 ms, and both are lower than wave V (0.25 and 24.9 against 70.0 nV). Wave I stands 8.0 nV above the lowest point after it, about four times the 1.9 nV SD of the prestimulus period. \"Most participants\" is not confirmed: 24 and 18 of 25 have a maximum in the windows in the clean condition, but so do 20 and 24 of 25 for another trial's pulses, so the count does not tell waves from noise.")
cl("fig3-wave-iii-amplitude-not-latency","The paper names no measure; the criterion's two are used.",
"Wave III falls at each step under both measures, by 79% and 65% from clean to -6 dB (wave V voltage 69%). Its latency changes by -0.1 ms, wave V's by +0.2 ms. The difference is one sample, so the latency part is weak.")
cl("fig4a-amplitude-means","",
"Read from the ABR (B2), the means are 0.144, 0.103, 0.079 and 0.049 µV, all within tolerance. Read from the low-passed waveform (B1), they are 0.120, 0.085, 0.064 and 0.039 µV, none within tolerance. The paper's values are those of B2, as its code has it. Responses to another trial's pulses give 0.008 to 0.018 µV under B2, a noise floor included in every mean.")
cl("fig4a-amplitude-falls-every-participant","",
"All 25 participants have a negative slope, and in all 25 the amplitude falls at each of the three steps, under B1 and B2.")
cl("fig4a-amplitude-snr-effect","The first table also serves the gender claim. The last lines check the model code against ordinary tests on each participant's own line, which must agree for balanced data.",
"The effect of SNR has p below 1e-15 under all four readings. Under B2 the intercept is 0.158 µV and the slope -0.045 µV per doubling, both within tolerance; under B1 they are 0.131 and -0.039, outside it. The code's picking (B3, C1) gives F = 373 and an intercept of 0.159, close to the paper's F = 371.5 and 0.159.")
cl("fig4a-amplitude-gender-effect","",
"Main effect (p 0.006 to 0.008) and interaction (p 0.004 to 0.006) are significant under all four readings, and under each the male changes are within tolerance (B2, -0.038 µV and 0.012 µV per doubling). A type I ANOVA would give p of 0.09 to 0.10 for the main effect with uncorrelated random terms.")
cl("fig4a-oldest-have-small-responses","",
"The three oldest participants (37, 37 and 35 years) are all among the four smallest under every reading. Three participants make no test of age.")
cl("fig4a-two-thirds-reduction","",
"The reduction is 0.66 to 0.68 under every reading.")
cl("fig4b-slope-proportional-to-clean-amplitude","The paper names no test. Pearson's r, its tool for other relations, is the criterion's assumption.",
"r is -0.95 to -0.99 under all readings (p below 1e-12). The clean amplitude is part of the slope, so some of this is built in. A line through the three masked conditions alone still gives r = -0.88, and the normalized slope is unrelated to the clean amplitude (r = -0.09), as proportional slopes would be.")
cl("fig4b-normalized-amplitude-snr-effect","The model leaves out the clean condition, as the paper's does.",
"The effect of SNR has p below 1e-19 under all four readings. Under B2 the intercept is 0.999 and the slope -0.288, both within tolerance (F = 1105 under C1; the paper has 1115). Under B1 the slope is -0.298, just outside.")
cl("fig4b-normalized-amplitude-no-gender-effect","Judged with B1 and C1.",
"Gender has p = 0.58 and its interaction with SNR p = 0.26. The male changes are -0.024 ± 0.042 and 0.022 ± 0.019 per doubling. No other reading gives p below 0.20.")
cl("fig4c-latency-means","Variants: the tube delay, no low-pass filter, the code's picking, and participant 6 at -6 dB picked before 9.5 ms.",
"The mean latency rises at each step (7.35, 7.42, 7.45, 7.66 ms), but three of the four means are below the paper's by more than 0.1 ms. The difference is the method: the deposited code's picking with its 0.8 ms delay gives 7.60, 7.64, 7.68 and 7.85 ms, and with participant 6's -6 dB pick moved from the later to the earlier of two peaks it gives 7.60, 7.64, 7.68 and 7.73 ms, the paper's four values. That participant's two peaks are nearly equal in the Methods' waveform (14.9 and 15.6 nV).")
cl("fig4c-latency-rises-every-participant","A slope counts as positive above 1e-9, so that rounding does not decide.",
"24 of 25 participants have a positive slope. Participant 20 has the same latency, 7.2 ms, in all four conditions. The code's picking, which gives the paper's means, has 22 of 25 positive.")
cl("fig4c-latency-snr-effect","",
"Latency rises with SNR loss (p = 0.034 and 0.037), but the intercept (7.18 ms) and the slope (0.151 ± 0.063 ms per doubling) are outside tolerance. The slope is inflated by participant 6's -6 dB pick; without it the Methods' picking gives 0.075 ± 0.010, and the code's picking 0.058 ± 0.012 with an intercept of 7.463 and F = 32.3, near the paper's 0.061, 7.458 and 33.8.")
cl("fig4c-latency-longer-in-males","",
"Male participants have later waves V by 0.38 ± 0.14 ms (p = 0.012 and 0.013), within tolerance. A type I ANOVA would give p of 0.06 to 0.07; with participant 6 repicked the type III p is 0.021.")
cl("fig4c-latency-slope-no-gender-difference","",
"The interaction has p = 0.54 (C2, 0.55). The male change of slope, -0.065 ± 0.105 ms per doubling, is imprecise because of participant 6; repicked it is 0.010 ± 0.017.")
cl("fig5b-waveform-snr","",
"The means are 15.8, 15.5, 14.7 and 11.8 dB and the difference 4.0 dB, all within tolerance and equal to the paper's to 0.05 dB.")
cl("fig5a-fast-recording-clean-to-minus3","",
"90% of recordings reach 0 dB by 2.77, 3.10 and 2.99 min, within tolerance under all three readings, and all do by 4.64 min. These times are extrapolated from 30 min, as in the code. With ABRs from growing numbers of trials, 90% first reach 0 dB by 3.5 to 4.0 min and the slowest by 7.5 to 8.0 min.")
cl("fig5a-recording-time-minus6","",
"At -6 dB, 90% are done by 7.78 min and all by 8.66 min, both within tolerance. With growing numbers of trials the slowest needs 11.5 min.")
cl("fig5a-median-under-2-min","",
"The medians are 0.82, 0.72, 1.11 and 1.90 min. With growing numbers of trials they are 1.0, 1.5, 2.0 and 3.0 min, so the claim rests on the extrapolation.")
cl("extreme-snrs-amplitude-slope","",
"The slopes from the two extreme conditions explain 99.6% of the variance of the full slopes under B1 and B2. Much of this follows from the arithmetic: the two extremes carry most of the weight in the full slope.")
cl("extreme-snrs-latency-slope","",
"The value is 99.9%, within tolerance. Participant 6's outlying slope raises it; repicked, it is 95.7%, and 97.0% with the code's picking.")
cl("inner-snrs-predict-poorly","",
"The inner conditions explain 37.8% (B1) and 35.1% (B2) for amplitude, within tolerance, and 5.3% for latency, outside the 7.2 to 8.8% allowed. Both are below half and below the extremes. The latency value moves between 4.4 and 12.4% with the picking.")
cl("fig6a-amplitude-slope-no-correlation","Thresholds for peaky speech from the first usable file; participant 2's second file is shown beside it.",
"r = 0.02, p = 0.91, and no reading gives p below 0.6. The 95% interval of r, -0.37 to 0.41, does not exclude a moderate correlation. With participant 2's second file and the code's picking r is -0.085, near the paper's -0.09.")
cl("fig6b-normalized-slope-no-correlation","The code correlates the intercept of the fit, not the slope.",
"r = -0.06, p = 0.76 for the slope (95% interval -0.45 to 0.34). With participant 2's second file and the code's picking, the intercept gives r = 0.12 and the slope 0.10; the paper prints 0.13, so the two cannot be told apart with certainty.")
cl("fig6c-latency-slope-no-correlation","",
"r = 0.00, p = 0.99 (95% interval -0.39 to 0.40). With participant 6 repicked, r = -0.24, p = 0.25; the paper has 0.15, p = 0.47.")
srows="\n".join(f"| `{k}` | {OUT[k]}{' (assumption)' if k in ASSUMED else ''} |" for k in claims)
SUMMARY=f"""## Summary

| Claim | Outcome |
|---|---|
{srows}

{CAVEAT}

**How the analysis differs from the paper's.**

- Wave V is picked as the Methods say. The deposited code picks on another filter and window, uses a 1500 Hz filter edge and a 0.8 ms delay, and its latencies are the paper's. The four partial outcomes are about latency or, for the inner conditions, its latency half.
- The paper's -6 dB latency is matched only when participant 6's pick is moved to the earlier peak. The paper reports no changed pick.
- The mixed models are written in Python after lme4 and lmerTest; the paper's R script is not public.
- Behavioral thresholds use the first usable file of participants 1 and 2.
- Three outcomes rest on an assumption about what the paper leaves open: the threshold for a clear ABR, the measure of wave III, and the test of the relation between amplitude and slope.

**What was found about the dataset.**

- It holds complete EEG, stimuli and pulse times for all 25 participants, and its labels agree with the raw triggers.
- The behavioral data the paper says are there are not; they are in the code repository.
- Smaller problems: a missing and a cut trial in participant 19, irregular trigger intervals in participant 23, inverted trials not marked in `events.tsv`, onsets corrected by 0.8 ms and not 0.9, identical audiograms in two pairs of participants, and one participant fewer aged 19 to 25 than the paper counts."""
SUMMARY=SUMMARY.replace("**How the analysis differs from the paper's.**","### How the analysis differs from the paper's").replace("**What was found about the dataset.**","### What was found about the dataset")
for a in ("Paper","Dataset","Outside data","Claims","Methods in short"): HEADER=HEADER.replace(f"**{a}.**",f"{a}:")
nb=nbf.v4.new_notebook(); nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}}
C=nb.cells; md=lambda t: C.append(nbf.v4.new_markdown_cell(t)); md(HEADER)
assert set(code)==set(SEC),(set(code)^set(SEC)); assert {k[6:] for k in code if k.startswith("claim:")}==set(claims)
for tag,src in code.items():
    b,a=SEC[tag]
    if tag.startswith("claim:"):
        c=claims[tag[6:]]; b=f"## `{tag[6:]}`\n\n> {c['statement']}\n>\n> {c['source']}"+(f"\n\n{b}" if b else "")
    md(b); cell=nbf.v4.new_code_cell(src.rstrip()); cell.metadata["tags"]=[tag]; C.append(cell)
    if a: md(a)
md(SUMMARY)
for i,c in enumerate(C): c["id"]=f"c{i:03d}"
E_=ROOT+"/entries/polonenko-2025"; nbf.write(nb,E_+"/reproduce_polonenko_2025.ipynb")
open(E_+"/requirements.in","w").write("h5py\nmatplotlib\nnumpy\npandas\nrequests\nscipy\n")
open(E_+"/entry.yaml","w").write("""schema_version: 1
name: polonenko-2025
type: reproduction
title: Speech masking and the human auditory brainstem response (Polonenko and Maddox 2025)
description: Tests the findings of Polonenko and Maddox (2025) on OpenNeuro ds005408, EEG of 25
  participants listening to one to five simultaneous talkers. It derives the auditory brainstem
  response to peaky speech by deconvolution, measures wave V amplitude and latency and the waveform
  SNR across four masking conditions, fits the paper's mixed models, and relates the changes to
  speech reception thresholds from the paper's code repository.
license: Apache-2.0
notebooks:
- path: reproduce_polonenko_2025.ipynb
  title: Reproducing Polonenko and Maddox (2025) from OpenNeuro ds005408
  runtime_minutes: 6
helpers:
- peaky.py
related:
- id: openneuro:ds005408/1.0.1
  relation: uses_data
- id: doi:10.1523/eneuro.0561-24.2025
  relation: reproduces
""")
short="\n".join(f"| {re.split(r'(?<=[a-z0-9)])[.] ',claims[k]['statement'])[0].rstrip('.')} | {OUT[k]}{' (assumption)' if k in ASSUMED else ''} |" for k in claims)
open(E_+"/README.md","w").write(f"""# Polonenko & Maddox (2025) from OpenNeuro ds005408

Tests the findings of [Polonenko & Maddox (2025)](https://doi.org/10.1523/eneuro.0561-24.2025) on
[ds005408](https://openneuro.org/datasets/ds005408/versions/1.0.1), snapshot 1.0.1: two-channel EEG of 25
participants hearing one, two, three or five talkers, with the stimuli and their glottal pulse times.
The behavioral thresholds are not in the dataset and are read from the paper's code repository.

| Claim | Outcome |
|---|---|
{short}

{CAVEAT}

The three latency claims are partial because the paper's Methods and its deposited code pick wave V
differently. The code's picking gives the paper's latencies, once one pick (participant 6, -6 dB) is moved to
an earlier peak. The attempt record, with the reasons, the assumptions and the questions for the authors, is
[`attempts/polonenko-2025-01.yaml`](../../attempts/polonenko-2025-01.yaml).

Checks made on the data: participant counts and ages; trials and minutes per condition and story; condition
and story labels in `events.tsv` against the raw triggers; header units and sampling rate; the clock of the
pulse times against the EEG, with another trial's pulses as the reference; duplicate recordings; and the files
of snapshot 1.0.1 against those of 1.0.0, which the paper cites.

- `reproduce_polonenko_2025.ipynb`: the analysis. It streams 16 GB of EEG and takes about five minutes.
- `peaky.py`: loading, deconvolution, wave V picking, waveform SNR, mixed models and behavioral thresholds.
  Other notebooks on this dataset can import it.
""")
E
$TMPDIR/w/v/bin/python $TMPDIR/w/nb/build.py && grep -n "—\|\brather\b" entries/polonenko-2025/*; python3 tools/entry.py lock entries/polonenko-2025 2>&1 | tail -4; time python3 tools/entry.py all entries/polonenko-2025 2>&1 | tail -15; date -u
```

```
grep: entries/polonenko-2025/__pycache__: Is a directory
wrote polonenko-2025/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-polonenko-2025 in executed/polonenko-2025/.venv/share/jupyter/kernels/registry-polonenko-2025
0 error(s)
pass  reproduce_polonenko_2025.ipynb  (258 s)

real	4m35.895s
user	11m36.904s
sys	1m3.856s
Wed Dec 30 06:37:01 UTC 2026
```

**Agent**

The entry passes in 4.3 min of notebook time. I'm correcting a few sentences, then writing the attempt record, confirming outputs against the text and running the handover.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/nb/build.py"; s=open(p).read()
for a,b in [("Three participants make no test of age.","The paper makes no test of age, and neither does this."),
 ("no reading gives p below 0.6.","no reading gives p below 0.5."),("Every choice of file gives p of 0.44 or more.","Every choice of file gives p above 0.4."),
 ("under B2, a noise floor included in every mean.","under B2, the size noise alone gives by this measure."),
 ("The three latency claims are partial because","The four partial outcomes all concern latency, because")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,"w").write(s)
E
$TMPDIR/w/v/bin/python $TMPDIR/w/nb/build.py
cat > $TMPDIR/w/nb/att.py <<'E'
import yaml,re
NB="reproduce_polonenko_2025.ipynb"
src=open("claims/polonenko-2025.yaml").read(); ids=[c["id"] for c in yaml.safe_load(src)["claims"]]
O={}
def o(k,notes,measured=None,dev=(),out="reproduced",assumed=False):
    d={"claim":k,"outcome":out}
    if assumed: d["assumed"]=True
    d.update(notebook=NB,output="claim:"+k)
    if measured is not None: d["measured"]=measured
    d["notes"]=notes
    if dev: d["deviations"]=list(dev)
    O[k]=d
AMP="The amplitude is read two ways, as the paper does not say which (Methods, ABR analysis; the code exports both). B1 is from the 500 Hz low-passed waveform, B2 from the ABR at the same latencies."
LMM="The mixed models are a Python implementation of the definitions of lme4 and lmerTest (REML, Satterthwaite degrees of freedom), as these are R packages; for balanced data its tests equal ordinary tests on each participant's own line, which the notebook checks. The paper's R script is not public, so correlated (C1) and uncorrelated (C2) random terms are both run."
BEH="Participants 1 and 2 have two usable behavioral files each and the paper does not say which it used. The first is taken, as the criterion says."
TUBE="A tube delay of 0.9 ms is applied to the raw triggers (Methods, Recording). The dataset's events.tsv and the code use 0.8 ms, shown as a variant."
o("fig2-peaky-thresholds-same","Mean thresholds 1.409 dB (unaltered) and 1.567 dB (peaky), SEM 0.269 and 0.297; difference 0.158 dB, paired t(24) = -0.75, p = 0.46. Over the four choices of file for participants 1 and 2, p is 0.44 to 0.55. With participant 2's second file (-2.74 and -2.85 dB, against 1.79 and 2.40 in the first) the means are 1.228 and 1.357 dB, closer to the paper's.",[1.409,1.567],[BEH])
o("fig3-clear-abr-all-conditions","Largest peak of the grand average at 7.3, 7.4, 7.5 and 7.5 ms (clean to -6 dB). All 25 waveform SNRs are above 0 dB in every condition; the lowest are 9.5, 8.1, 9.4 and 5.4 dB. With the pulse times of another trial 2 or 3 of 25 also pass 0 dB. Open for the authors, how was an ABR judged clear? The paper gives no rule; 0 dB is its threshold for a complete recording.",[7.3,7.4,7.5,7.5],["Assumed that clear means a waveform SNR above 0 dB in every participant, the one threshold the paper sets for a complete recording (Results, Responses are quick to record across stimulus SNR conditions), as the criterion proposes."],assumed=True)
o("fig3-waves-i-and-iii-visible","Clean grand average, wave I a maximum at 3.1 ms (0.25 nV, 8.0 nV above the lowest point of the 1.5 ms after it; prestimulus SD 1.9 nV), wave III a shoulder at 5.8 ms (24.9 nV), wave V 70.0 nV. Both are found in the other three conditions too. The statement's most participants is not confirmed; 24 and 18 of 25 have a local maximum in the two windows in the clean condition, but 20 and 24 of 25 do for another trial's pulses.",None,["The paper gives no rule for a wave being present in a participant, so only the grand average decides, as the criterion says."])
o("fig3-wave-iii-amplitude-not-latency","Wave III at 5.8, 5.7, 5.9 and 5.7 ms. Its voltage is 24.8, 13.4, 10.7 and 5.2 nV (fall 79%), and above the lowest point before it 32.6, 19.4, 14.0 and 11.3 nV (fall 65%); wave V voltage falls 69%. Latency change from clean to -6 dB -0.1 ms for wave III and +0.2 ms for wave V, a difference of one sample in size. Open for the authors, how were wave III's amplitude and latency compared across conditions?",None,["Assumed that the impression from Figure 3 can be judged with the criterion's two amplitude measures, since the paper gives none; both agree."],assumed=True)
o("fig4a-amplitude-means","Means under B2 0.144, 0.103, 0.079 and 0.049 uV, all within tolerance. Under B1 0.120, 0.085, 0.064 and 0.039 uV, none within tolerance. The code's picking (B3) gives 0.146, 0.104, 0.080 and 0.050 uV. With another trial's pulses B2 gives 0.008 to 0.018 uV.",[0.144,0.103,0.079,0.049],[AMP+" The outcome is by B2; measured gives B2, as B1 does not match.","For participant 19 the -3 dB condition has 179 trials and one -6 dB trial is cut short by the end of a file; it is kept, as the code keeps it."])
o("fig4a-amplitude-falls-every-participant","25 of 25 participants have a negative slope and 25 of 25 fall at each step, under B1 and B2.",None,[AMP])
o("fig4a-amplitude-snr-effect","SNR p is 1.6e-16 to 4.3e-16 over the four readings (F 404 to 447). B2 intercept 0.1576 ± 0.0078 uV and slope -0.0454 ± 0.0023 uV per doubling, within tolerance; B1 0.1314 and -0.0390, outside. The code's picking with C1 gives F = 373, intercept 0.1592 and slope -0.0458.",[0.1576,-0.0454],[AMP,LMM])
o("fig4a-amplitude-gender-effect","Gender p 0.006 to 0.008 and interaction p 0.004 to 0.006 over the four readings. Male change of intercept -0.0377 ± 0.0129 uV and of slope 0.0121 ± 0.0039 under B2 C1 (B1, -0.0308 and 0.0102), all within tolerance. As a variant, a type I ANOVA gives p for the main effect of 0.014 and 0.015 (C1) and 0.100 and 0.093 (C2).",[-0.0308,0.0102],[AMP+" Both match, so measured gives B1.",LMM])
o("fig4a-oldest-have-small-responses","Participants 2, 1 and 7 (37, 37 and 35 years; next oldest 28) are all among the four smallest under both conditions of ranking and both B1 and B2.",None,[AMP,"The ranking condition is not stated; the clean amplitude and the mean of four are both run."])
o("fig4a-two-thirds-reduction","0.680 and 0.677 under B1 and 0.661 and 0.659 under B2, from the ratio of means and the mean of ratios.",0.680,[AMP])
o("fig4b-slope-proportional-to-clean-amplitude","r between clean amplitude and slope is -0.950 to -0.986 over the six readings (p below 1e-12). The clean amplitude is one of the points the slope is fitted to, so part of the relation is built in; against a line through the three masked conditions only, r = -0.883 (B2). The normalized slope is not related to the clean amplitude (r = -0.09, p = 0.67). Open for the authors, how was highly related assessed?",None,["Assumed that the relation is judged with Pearson's r, the paper's tool for relations across participants (Methods, ABR analysis); the paper names no test.",AMP,LMM],assumed=True)
o("fig4b-normalized-amplitude-snr-effect","SNR p below 1e-19 under all four readings. B2 intercept 0.999 ± 0.022 and slope -0.288 ± 0.010 (F = 1105 with C1), within tolerance; B1 1.004 and -0.298, slope outside. C2 fits are singular (no variance of slopes). With the clean condition included B2 gives 1.000 and -0.288.",[0.999,-0.288],[AMP,LMM])
o("fig4b-normalized-amplitude-no-gender-effect","B1 with C1, gender F = 0.31, p = 0.58; interaction F = 1.35, p = 0.26. Male change of intercept -0.024 ± 0.042 and of slope 0.022 ± 0.019. The other readings give p of 0.20 to 0.96.",None,[LMM])
o("fig4c-latency-means","Means 7.348, 7.416, 7.452 and 7.664 ms rise at each step, but the first three are 0.22 to 0.25 ms below the paper's. The picking explains it. The deposited code (150 to 500 Hz bandpass for picking, 7 to 10.8 ms, 1500 Hz edge, 0.8 ms delay) gives 7.604, 7.640, 7.684 and 7.852 ms, and 7.732 ms at -6 dB when participant 6 is picked before 9.5 ms; these are the paper's four values. By the Methods participant 6 is picked at 10.9 ms at -6 dB, on the later of two nearly equal peaks (14.9 and 15.6 nV), against 7.5 to 7.6 ms in the other conditions. With the 0.8 ms delay all means are 0.1 ms longer and the outcome is the same.",[7.348,7.416,7.452,7.664],[TUBE,"The picks were not inspected or changed by hand. The paper says both authors inspected them and reports no change."],"partially_reproduced")
o("fig4c-latency-rises-every-participant","24 of 25 slopes are positive; participant 20 is at 7.2 ms in all four conditions, a slope of zero. With the code's picking 22 of 25 are positive.",None,["A slope of zero is counted as not positive."],"partially_reproduced")
o("fig4c-latency-snr-effect","SNR p = 0.034 (C1, F = 5.10) and 0.037 (C2). Intercept 7.176 ± 0.084 ms and slope 0.151 ± 0.063 ms per doubling, both outside tolerance. The slope is inflated by participant 6's pick at -6 dB; with it moved to the earlier peak the Methods give 7.219 and 0.075 ± 0.010, and the code's picking 7.463 and 0.058 ± 0.012 with F = 32.3, close to the paper. With the code's picking and no change SNR has p = 0.075. A 0.8 ms delay moves the intercept to 7.276 ms.",[7.176,0.151],[LMM,TUBE],"partially_reproduced")
o("fig4c-latency-longer-in-males","Males 0.383 ± 0.140 ms later, p = 0.012 (C1) and 0.013 (C2). With participant 6 repicked 0.340 ms, p = 0.021. As a variant, a type I ANOVA gives p = 0.073 and 0.064.",0.383,[LMM])
o("fig4c-latency-slope-no-gender-difference","Interaction F = 0.39, p = 0.54 (C2, p = 0.55). Male change of slope -0.065 ± 0.105 ms per doubling; with participant 6 repicked 0.010 ± 0.017, p = 0.56.",None,[LMM])
EXT="Times are extrapolated from the waveform SNR after 30 min, as the plotting code does (derive_cdf); the paper's text does not say so."
o("fig5a-fast-recording-clean-to-minus3","90% of recordings by 2.77, 3.10 and 2.99 min (clean, 0, -3 dB), slowest 3.10, taken together 3.00; within tolerance under all three readings. All by 3.35, 4.64 and 3.44 min. In ABRs from growing numbers of trials 90% first reach 0 dB by 3.5, 3.5 and 4.0 min and all by 8.0, 7.5 and 7.5 min, so all under 5 min holds for the extrapolation only.",3.00,[EXT,"One number is printed for three conditions; three readings are run and all match. Measured is the value for the three taken together, as the first reading has three values."])
o("fig5a-recording-time-minus6","90% by 7.78 min and all by 8.66 min. In ABRs from growing numbers of trials 7.0 and 11.5 min.",[7.78,8.66],[EXT])
o("fig5a-median-under-2-min","Medians 0.82, 0.72, 1.11 and 1.90 min. In ABRs from growing numbers of trials 1.0, 1.5, 2.0 and 3.0 min.",None,[EXT])
o("fig5b-waveform-snr","Means 15.83, 15.48, 14.75 and 11.81 dB, difference 4.01 dB. Range over participants 5.4 to 22.1 dB. Averaging one response per story in place of one per talker slot gives 14.49, 14.48, 14.14 and 11.81 dB and a difference of 2.68.",[15.83,15.48,14.75,11.81,4.01],["The noise span (-480 to -20 ms, 57 segments) is from the code, as the Methods do not give it."])
o("extreme-snrs-amplitude-slope","99.6% under B1 and B2. The extremes carry most of the weight in the slope over four conditions (-0.425 and 0.380, against -0.079 and 0.124), so a high value is expected.",99.6,[AMP])
o("extreme-snrs-latency-slope","99.9%. It is raised by participant 6's outlying slope; repicked, 95.7%, and 97.0% with the code's picking.",99.9)
o("inner-snrs-predict-poorly","Amplitude 37.8% (B1) and 35.1% (B2), within tolerance. Latency 5.3%, outside 7.2 to 8.8%. The extremes explain 99.6% and 99.9%. With other picking the latency value is 4.4 to 12.4%.",[37.8,5.3],[AMP],"partially_reproduced")
o("fig6a-amplitude-slope-no-correlation","r = 0.024, p = 0.91 (95% interval -0.37 to 0.41). B2 r = 0.034; the model's slopes r = 0.020 and 0.023. With participant 2's second behavioral file r = -0.063 (B1) and -0.085 (code's picking); the paper has -0.09.",None,[BEH,AMP])
o("fig6b-normalized-slope-no-correlation","r = -0.064, p = 0.76 for the slope (95% interval -0.45 to 0.34). The intercept, which the code correlates, gives r = 0.056, p = 0.79. With participant 2's second file and the code's picking the slope gives 0.095 and the intercept 0.124; the paper has 0.13.",None,[BEH,AMP])
o("fig6c-latency-slope-no-correlation","r = 0.002, p = 0.99 (95% interval -0.39 to 0.40). With participant 6 repicked r = -0.24, p = 0.25. The paper has r = 0.15.",None,[BEH])
o("behavior-participant-link","25 of 25 participant numbers have a usable behavioral file and 24 of 25 have one from the day of their EEG, 0.70 to 3.04 h before it. With the numbers shifted by 1 to 24 positions 0 to 4 agree. Participant 3's behavioral file (2021-06-23) is two days after the EEG (2021-06-21). Files are matched by number, and no participant details are in them, so the link rests on the dates.",None,["Written by the author of this attempt after the dates had been listed, as the claims file had no link claim."])
assert set(O)==set(ids),set(O)^set(ids)
V=["1.0.0","1.0.1"]; f=lambda kind,st,sev=None,cell=None,about=None:{**dict(kind=kind),**({"about":about} if about else {}),**({"severity":sev} if sev else {}),"statement":st,**({"notebook":NB,"output":cell} if cell else {}),**({"versions":V} if sev else {})}
F=[f("data_missing","The behavioral speech reception thresholds of Figures 2 and 6 are not in the dataset, though the paper says all experimental data are there. The raw files are in the paper's code repository (polonenkolab/peaky_snr, data_beh_crm).","major","finding-behavior-not-deposited"),
f("data_missing","Participant 19 has 179 trials at -3 dB where the others have 180, and the last trial of the first file (-6 dB) is cut after 5.5 s by the end of the recording. Neither is noted in the dataset or the paper; the first is in a comment in the code.","minor","finding-sub19-trials"),
f("other","In participant 23, 10 of 780 start-to-end trigger intervals are outside 99801 to 99804 samples, one of them 40 samples (4 ms) short, and the first file has extra New Segment markers after its last start trigger. The dataset does not mention an interruption.","minor","finding-sub23-triggers","data"),
f("metadata_insufficient","From participant 7 on, 360 of the 720 speech trials were played with inverted polarity. The last trial trigger records it, but events.tsv has no column for it and the README does not mention it; the only hint is EEG_version in participants.tsv.","minor","finding-polarity-not-in-events"),
f("metadata_error","The onsets in events.tsv are 8 samples (0.8 ms) after the raw start triggers, where the paper states a tube delay of 0.9 ms. The README says that they are corrected but not by how much.","minor","finding-tube-delay"),
f("other","Participants 11 and 18 have identical hearing thresholds at all ten ear and frequency combinations, as do participants 2 and 25. For 11 and 18, whose values vary across frequencies, a copying error is possible; the files cannot settle it. Their EEG recordings are different.","minor","finding-same-audiogram","data"),
f("other","The paper counts 20 of 25 participants aged 19 to 25; participants.tsv has 19. The range, mean and SD agree with the paper.","minor","finding-ages","data"),
f("code_mismatch","The Methods and the deposited plotting code pick wave V differently. The Methods low-pass at 500 Hz, search 6.8 to 11.5 ms, filter ABRs at 150 to 2000 Hz and correct 0.9 ms; the code uses a 150 to 500 Hz bandpass, 7 to 10.8 ms, 150 to 1500 Hz and 0.8 ms. The paper's latencies are the code's (7.60, 7.64 and 7.68 ms for the first three conditions), where the Methods give 7.35, 7.42 and 7.45 ms. With the code's picking 22 of 25 participants have a positive latency slope, where the paper says all 25."),
f("methods_unavailable","Question for the authors. Was participant 6's wave V pick at -6 dB moved by hand from about 10.7 ms to about 7.7 ms? The code picks the later of two peaks, which gives a mean of 7.85 ms; with the earlier one the mean is 7.73 ms, the paper's value. The Methods say that both authors inspected the picks and report no change."),
f("methods_unavailable","Questions for the authors. Which amplitude did the paper's models use, that of the ABR (amp in the code's export) or of the low-passed waveform (amp_lp)? The printed values match the first. And what was the lmer formula (correlated or uncorrelated random intercept and slope) and the type of ANOVA? The R script is not in the repository."),
f("methods_unavailable","Questions for the authors on three findings stated without a rule or test. How was an ABR judged clear, and waves I and III present in most participants? How were wave III's amplitude and latency compared across conditions? How was the relation between clean amplitude and slope assessed? This attempt assumed a waveform SNR above 0 dB, two simple measures on the grand average, and Pearson's r."),
f("selection_undocumented","The behavioral data hold two complete files for each of participants 1 and 2, and neither the paper nor the repository says which was used. For participant 2 they differ by about 5 dB (peaky 2.40 and -2.85 dB). The paper's means and SEMs are closer to those with participant 2's second file.",about="paper"),
f("code_mismatch","For Figure 6B the plotting code correlates the intercept of the normalized fit with the thresholds (v_amp_norm_coeffs[:, 1]), where the text says the slope. Neither correlation is significant here."),
f("paper_inconsistency","The partial eta squared printed for gender in the normalized model (9 x 10^-14 and 7 x 10^-14) does not fit the printed F values, which give about 9 x 10^-4 and 8 x 10^-3. The printed error of the threshold difference (0.18 ± 0.02 dB) does not fit t(24) = -0.92. The paper says that thresholds were tested before the EEG; participant 3's behavioral file is from two days after it.")]
A={"schema_version":3,"id":"polonenko-2025-01","datasets":[{"archive":"openneuro","id":"ds005408","version":"1.0.1","doi":"10.18112/openneuro.ds005408.v1.0.1","relation":"primary"}],"paper":"doi:10.1523/eneuro.0561-24.2025","date":"2026-12-30","entry":"polonenko-2025",
"provenance":{"kind":"agent","accountable":{"name":"CatalystNeuro"},"agent":{"harness":"Claude Code","model":"claude-opus-5-6","protocol":"pilot-20"},"runner":{"platform":"GitHub Actions","url":"https://github.com/encorescience/encore-registry/actions/runs/52688705271"}},
"inputs":[{"what":"Behavioral files of the speech reception threshold task (data_beh_crm), from the paper's code repository. Its analysis scripts were read for the processing details that the claims file cites.","source":"https://github.com/polonenkolab/peaky_snr at commit 0973db8833a380bb4ee626446bdc406e1cb03210"}],
"outcomes":[O[i] for i in ids],"findings":F}
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a:True
D.add_representer(str,lambda d,s:d.represent_scalar("tag:yaml.org,2002:str",s,style='"' if s=="ds005408x" else None))
t=yaml.dump(A,Dumper=D,sort_keys=False,width=100,allow_unicode=True)
assert "—" not in t and not re.search(r"\brather\b",t)
open("attempts/polonenko-2025-01.yaml","w").write(t)
E
python3 $TMPDIR/w/nb/att.py; python3 tools/entry.py check entries/polonenko-2025; python3 tools/claims_check.py --help 2>&1 | head -8; sed -n 1,25p attempts/polonenko-2025-01.yaml
python3 - <<'E'
import nbformat,os,re
d=open(os.environ["TMPDIR"]+"/w/nb/dev.txt").read()
nb=nbformat.read("executed/polonenko-2025/reproduce_polonenko_2025.ipynb",4); n=0
for c in nb.cells:
    if c.cell_type!="code": continue
    for l in "".join(o.get("text","") for o in c.outputs if o.output_type=="stream").splitlines():
        if l.strip() and l.strip() not in d: n+=1; print(c.metadata.tags,l[:170])
print("lines not in dev output",n)
E
```

```
0 error(s)
Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
schema_version: 3
id: polonenko-2025-01
datasets:
- archive: openneuro
  id: ds005408
  version: 1.0.1
  doi: 10.18112/openneuro.ds005408.v1.0.1
  relation: primary
paper: doi:10.1523/eneuro.0561-24.2025
date: '2026-12-30'
entry: polonenko-2025
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u
cat > $TMPDIR/w/v2.py <<'E'
import sys,difflib
sys.path.insert(0,"entries/polonenko-2025")
import peaky as P
a,b=P.list_files(),P.list_files("1.0.0")
for n in ["CHANGES","README","dataset_description.json"]: print(n,*[l for l in difflib.unified_diff(P.read_text(b,n).split("\n"),P.read_text(a,n).split("\n"),lineterm="",n=0)],sep="\n")
E
$TMPDIR/w/v/bin/python $TMPDIR/w/v2.py & python3 tools/claims_check.py claims/polonenko-2025.yaml paper/*.txt | tail -5 &
python3 tools/entry.py all entries/polonenko-2025 2>&1 | tail -3; wait; python3 tools/entry.py handover entries/polonenko-2025; git status --short | head; git diff --stat; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

The attempt on Polonenko & Maddox (2025) is finished and handed over. All 29 claims were tested: 25 reproduced, 4 partially reproduced, none blocked. The checks pass with 0 errors, the final clean run passed, and nothing was committed.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| `fig2-peaky-thresholds-same` | reproduced | 1.41 and 1.57 dB, p = 0.46 |
| `fig3-clear-abr-all-conditions` | reproduced, assumed | peaks at 7.3 to 7.5 ms; lowest waveform SNR 5.4 dB |
| `fig3-waves-i-and-iii-visible` | reproduced | wave I at 3.1 ms, wave III at 5.8 ms; "most participants" not confirmed |
| `fig3-wave-iii-amplitude-not-latency` | reproduced, assumed | falls 79% and 65%; latency -0.1 ms (wave V +0.2 ms) |
| `fig4a-amplitude-means` | reproduced | 0.144, 0.103, 0.079, 0.049 µV |
| `fig4a-amplitude-falls-every-participant` | reproduced | 25 of 25 |
| `fig4a-amplitude-snr-effect` | reproduced | intercept 0.158, slope -0.045 |
| `fig4a-amplitude-gender-effect` | reproduced | p = 0.004 to 0.008 |
| `fig4a-oldest-have-small-responses` | reproduced | all 3 among the 4 smallest |
| `fig4a-two-thirds-reduction` | reproduced | 0.66 to 0.68 |
| `fig4b-slope-proportional-to-clean-amplitude` | reproduced, assumed | r = -0.95 to -0.99 |
| `fig4b-normalized-amplitude-snr-effect` | reproduced | 0.999 and -0.288 |
| `fig4b-normalized-amplitude-no-gender-effect` | reproduced | p = 0.58 and 0.26 |
| `fig4c-latency-means` | **partial** | 7.35, 7.42, 7.45, 7.66 ms; three are outside 0.1 ms |
| `fig4c-latency-rises-every-participant` | **partial** | 24 of 25; one slope is zero |
| `fig4c-latency-snr-effect` | **partial** | p = 0.034; intercept and slope outside tolerance |
| `fig4c-latency-longer-in-males` | reproduced | +0.38 ms, p = 0.012 |
| `fig4c-latency-slope-no-gender-difference` | reproduced | p = 0.54 |
| `fig5a-fast-recording-clean-to-minus3` | reproduced | 90% by 2.8 to 3.1 min, all by 4.6 min |
| `fig5a-recording-time-minus6` | reproduced | 7.8 and 8.7 min |
| `fig5a-median-under-2-min` | reproduced | highest median 1.90 min |
| `fig5b-waveform-snr` | reproduced | 15.8, 15.5, 14.7, 11.8 dB |
| `extreme-snrs-amplitude-slope` | reproduced | 99.6% |
| `extreme-snrs-latency-slope` | reproduced | 99.9% |
| `inner-snrs-predict-poorly` | **partial** | amplitude 38%; latency 5.3% (7.2 to 8.8% allowed) |
| `fig6a-amplitude-slope-no-correlation` | reproduced | r = 0.02 |
| `fig6b-normalized-slope-no-correlation` | reproduced | r = -0.06 |
| `fig6c-latency-slope-no-correlation` | reproduced | r = 0.00 |
| `behavior-participant-link` (added) | reproduced | 24 of 25 recorded on the same day as the EEG |

**Why latency is partial:** the paper's Methods and its deposited code pick wave V differently. The code's picking gives the paper's first three means exactly. The fourth matches only if participant 6's -6 dB pick is moved from 10.7 ms to an earlier peak.

The recording-time claims rest on the code's extrapolation from 30 min. Deriving the response from growing numbers of trials gives longer times, with a -6 dB median of 3.0 min.

## 2. Dataset, assumptions and questions

**Dataset:** EEG, stimuli and pulse times are there for all 25 participants, and the labels agree with the raw triggers. These problems were found:
- **Major:** the behavioral data are not in the dataset, though the paper says they are. They are in the paper's code repository.
- **Minor:**
  - Participant 19 has one missing trial and one cut short.
  - Participant 23 has irregular trigger intervals.
  - Inverted-polarity trials are not marked in `events.tsv`.
  - Onsets are corrected by 0.8 ms; the paper says 0.9 ms.
  - Two pairs of participants have identical audiograms.
  - 19 participants are aged 19 to 25; the paper says 20.

**Assumptions:**
- "Clear" means a waveform SNR above 0 dB.
- Wave III is judged by two measures on the grand average.
- "Highly related" is judged with Pearson's r.

**Questions for the paper's authors:**
- Was participant 6's -6 dB pick moved by hand?
- Which amplitude, mixed-model formula and ANOVA type were used?
- What rules lie behind the three assumptions above?

The record also notes that the paper does not say which behavioral file was used for participants 1 and 2.

**Questions for a reader:** none.

## 3. Points where the protocol was unclear

1. **Version to pin.** The protocol says to pin the version the paper cites (1.0.0), but the task pinned 1.0.1. I used 1.0.1 and showed by checksum that only `CHANGES`, `README` and `dataset_description.json` differ.
2. **Link claims.** The author must add them, but the protocol does not say how to handle a criterion written after seeing the data. I had already listed the dates, and the record says so.
3. **Tube delay.** The claims file makes 0.9 ms the main result but forbids a second correction, and the dataset is already corrected by 0.8 ms. I applied 0.9 ms once to the raw triggers.
4. **`measured` with several readings.** It is unclear what to record when only a later reading matches, or when the first reading has more values than expected. I recorded the matching reading, or the single pooled value, and said so.
5. **File ids in the header.** The OpenNeuro guide wants the `id` of every file read, which is about 2,000 here. A cell prints those of the recordings and top-level files, plus one digest over all files.
6. **R-only methods.** The protocol does not say whether an R method may be rewritten in Python. I rewrote the lme4/lmerTest tests and checked them against ordinary tests on balanced data.
7. **Severity of a suspicion that cannot be settled.** The protocol gives only an upper limit. I rated the identical audiograms minor.

## 4. Runtime and failures

- **Runtime:** the notebook takes 4.4 min and streams 16 GB. The work finished at 06:44 UTC, well inside the limit.
- **Fixed during development:**
  - Loading pulse times first took 8 min and now takes about 30 s.
  - Trigger decoding failed on click trials.
  - A mixed-model fit hit a singular matrix.
- **Not verified:** I did not verify my own work. The handover package is in `executed/polonenko-2025/handover/`.
- **For the commit:** `git status` lists untracked sandbox placeholders such as `.bashrc` and `.mcp.json`. The workflow should stage only `claims/polonenko-2025.yaml`, `attempts/polonenko-2025-01.yaml` and `entries/polonenko-2025/`.

## End of run

46 turns, 39 minutes, $5.36 at API prices, result: success.
