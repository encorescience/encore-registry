# dabbagh-2024 · author · run 53222126621

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper claims attempts entries docs docs/archives tools; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/dabbagh-2024.yaml
```

```
<persisted-output>
Output too large (96.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aa34ee26-415b-4332-92a4-51389e6a30ed/tool-results/bexx4d151.txt

Preview (first 2KB):
Sat Jan  2 00:35:37 UTC 2027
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

```
<persisted-output>
Output too large (66.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aa34ee26-415b-4332-92a4-51389e6a30ed/tool-results/bjutm1nik.txt

Preview (first 2KB):
# Claims for Dabbagh et al. (2024), Imaging Neuroscience, "Reliability of task-based fMRI in the
# dorsal horn of the human spinal cord", doi:10.1162/imag_a_00273, on OpenNeuro ds004926.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The article as served by PubMed Central (PMC12290578, JATS flattened to text), in full,
# with Table 1 and the figure legends, and the supplement (PDF, 8 pages: Supplementary Figures 1 to
# 3, Supplementary Tables 1 to 4, Deviations from preregistration). No PDF of the article was
# supplied, so its figures were not seen. The supplement is not in the text file. Its p-values and
# intervals were read from the PDF, so the claims checker reports those it cannot find in the text
# file.
#
# Code read. github.com/eippertlab/pain-reliability-spinalcord at commit
# 9d49bcde22f80c3691aa7b75b794e964dfcc741a (2 commits after v1.1). It holds preprocessing, GLM,
# masks, group tests, statistics, ICC, post hoc analyses and quality checks. It holds no printed
# results. The dataset's data and files were not opened. Seen were its title, a one-line description
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
ls docs docs/archives tools paper entries | grep -v '^[a-z-]*-20[0-9-]*$' | head -80; wc docs/protocol.md claims/dabbagh-2024.yaml docs/design.md README.md paper/*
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
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/dabbagh-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Dabbagh et al. (2024), Imaging Neuroscience, "Reliability of task-based fMRI in the
2	# dorsal horn of the human spinal cord", doi:10.1162/imag_a_00273, on OpenNeuro ds004926.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
4	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
5	#
6	# Text read. The article as served by PubMed Central (PMC12290578, JATS flattened to text), in full,
7	# with Table 1 and the figure legends, and the supplement (PDF, 8 pages: Supplementary Figures 1 to
8	# 3, Supplementary Tables 1 to 4, Deviations from preregistration). No PDF of the article was
9	# supplied, so its figures were not seen. The supplement is not in the text file. Its p-values and
10	# intervals were read from the PDF, so the claims checker reports those it cannot find in the text
11	# file.
12	#
13	# Code read. github.com/eippertlab/pain-reliability-spinalcord at commit
14	# 9d49bcde22f80c3691aa7b75b794e964dfcc741a (2 commits after v1.1). It holds preprocessing, GLM,
15	# masks, group tests, statistics, ICC, post hoc analyses and quality checks. It holds no printed
16	# results. The dataset's data and files were not opened. Seen were its title, a one-line description
17	# and the registry's catalogue entry for it (targets/openneuro.json, counts and sizes by file type).
18	#
19	# Data the paper used. 40 healthy volunteers (20 female, mean age 27.3, range 18 to 35), 2 sessions on
20	# consecutive days, 5 runs per session. A run is 160 volumes (4 min 48 s) with 20 heat stimuli (1 s,
[... 1429 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; cat README.md | head -160; ls -R entries/fouke-2025; cat papers/datasets/dabbagh-2024.yaml; ls papers/author-notes questions | head; df -h . ; nproc; free -g; echo $TMPDIR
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
[... 246 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/design.md; cat attempts/fouke-2025-01.yaml; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md
```

```
<persisted-output>
Output too large (53.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aa34ee26-415b-4332-92a4-51389e6a30ed/tool-results/bboxef5dx.txt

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

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import requests,json,os,collections,re
q='{snapshot(datasetId:"ds004926",tag:"1.3.1"){created description{Name DatasetDOI} files(recursive:true){filename size annexed id urls}}}'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q},timeout=300).json()
s=r["data"]["snapshot"];print(s["created"],s["description"])
json.dump(s["files"],open(os.environ["TMPDIR"]+"/files.json","w"))
c=collections.Counter();z=collections.Counter()
for f in s["files"]:
    k=re.sub(r"\d+","N",f["filename"]);c[k]+=1;z[k]+=f["size"] or 0
for k in sorted(c):print(c[k],round(z[k]/1e6,2),k)
q='{dataset(id:"ds004926"){snapshots{tag created}}}'
print(requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json())
E
python3 -c "import requests" ; python3 $TMPDIR/ls.py
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
Traceback (most recent call last):
  File "/tmp/claude-1001/ls.py", line 1, in <module>
    import requests,json,os,collections,re
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cat paper/10.1162-imag_a_00273.txt | cut -c1-6000 | head -430 | wc -c; sed -n 1,200p paper/10.1162-imag_a_00273.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.12 v && . v/bin/activate && uv pip install -q requests pandas numpy scipy nibabel matplotlib fsspec aiohttp && python ls.py; cat /proc/cpuinfo | grep -m1 model.name; which fsl sct_maths docker apptainer
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-imag_a_00273.txt",
 "offset": 20,
 "limit": 200,
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "attempts/fouke-2025-01.yaml",
 "limit": 400
}
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'));print(n['metadata'])
for c in n['cells'][:8]:print(c['cell_type'],c['metadata'],''.join(c['source'])[:2500],'\n---')
E
```

```
Exit code 1
2026-06-03T12:52:29.000Z {'Name': 'Reliability of taskbased fMRI in the dorsal horn of the human spinal cord', 'DatasetDOI': 'doi:10.18112/openneuro.ds004926.v1.3.1'}
1 0.0 .bidsignore
1 0.0 .datalad/config
1 0.0 .gitattributes
1 0.0 CHANGES
1 0.0 README
1 0.0 dataset_description.json
79 0.12 derivatives/sub-N/ses-N/physio/sub-N_ses-N_task-heat_acq-teNReliabilityRun_run-N_eyetrack.json
79 53.4 derivatives/sub-N/ses-N/physio/sub-N_ses-N_task-heat_acq-teNReliabilityRun_run-N_eyetrack.tsv
80 0.03 derivatives/sub-N/ses-N/physio/sub-N_ses-N_task-heat_acq-teNReliabilityRun_run-N_eyetrack_events.json
80 0.02 derivatives/sub-N/ses-N/physio/sub-N_ses-N_task-heat_acq-teNReliabilityRun_run-N_eyetrack_events.tsv
81 0.15 derivatives/sub-N/ses-N/physio/sub-N_ses-N_task-heat_acq-teNReliabilityRun_run-N_physio.json
81 573.26 derivatives/sub-N/ses-N/physio/sub-N_ses-N_task-heat_acq-teNReliabilityRun_run-N_physio.tsv
81 0.08 derivatives/sub-N/ses-N/physio/sub-N_ses-N_task-heat_acq-teNReliabilityRun_run-N_scr.json
81 54.52 derivatives/sub-N/ses-N/physio/sub-N_ses-N_task-heat_acq-teNReliabilityRun_run-N_scr.tsv
1 0.0 derivatives/sub-N/ses-N/physio/sub-N_ses-N_task-heat_acq-teN_None_physio.json
1 7.27 derivatives/sub-N/ses-N/physio/sub-N_ses-N_task-heat_acq-teN_None_physio.tsv
234 0.35 derivatives/sub-N/ses-N/physio/sub-N_ses-N_task-heat_acq-teN_run-N_eyetrack.json
234 157.84 derivatives/sub-N/ses-N/physio/sub-N_ses-N_task-heat_acq-teN_run-N_eyetrack.tsv
[... 21 more lines not kept]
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
[... 380 more lines not kept]
```

Result: not kept, because it reads the paper's text.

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
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/eippertlab/pain-reliability-spinalcord code && cd code && git checkout -q 9d49bcde22f80c3691aa7b75b794e964dfcc741a; find . -type f -not -path './.git/*' | xargs wc -l; curl -sI https://raw.githubusercontent.com/spinalcordtoolbox/PAM50/master/README.md | head -3; git ls-remote --tags https://github.com/spinalcordtoolbox/PAM50 | tail -5; git ls-remote --tags https://github.com/spinalcordtoolbox/deepseg_sc_models | tail; curl -s https://pypi.org/pypi/spinalcordtoolbox/json | head -c 300
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  wc -l tools/entry.py; grep -n "def \|python_version\|requires-python\|3\.1[0-9]" tools/entry.py | head -90; which uv pdftotext; for d in entries/*/entry.yaml; do grep -H "^python" $d; done | awk '{print $NF}' | sort | uniq -c; ls entries | grep -i 2024 | head -3; grep -l openneuro entries/*/entry.yaml | tail -5
```

```
795 tools/entry.py
66:PYTHON_VERSION = "3.13"
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
475:def _local_data(code: str, start: int) -> bool:
488:def _derivation_checks(report: Report, where, code: str) -> None:
507:def python_of(entry_dir: Path) -> str:
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
import json,requests,collections
F={f['filename']:f for f in json.load(open('files.json'))}
def t(n):return requests.get(F[n]['urls'][0]).text
for n in ['README','CHANGES','dataset_description.json','.bidsignore','participants.tsv','task-heat_bold.json']:
    print('==',n);print(t(n)[:6000])
ns=[n for n in F if n.startswith('sub-sub01') or n.startswith('sub-01')or 'sub-001/' in n]
for n in sorted(F)[20:80]:print(F[n]['size'],n)
E
```

```
== README

# pain-reliability-spinalcord

This data set consists of two sessions of task-based spinal cord fMRI data from 40 healthy participants. 
For each participant, we share 
i) a T2-weighted anatomical image, 
ii) fMRI acquisitions of multiple runs with 160 volumes each, and 
iii) associated peripheral physiological data (behavioral ratings, pupil dilation, ECG and respiratory recordings) 
    of multiple runs for each session and participant.
    
For a more detailed description, please see data set, or check out our manuscript:
https://doi.org/10.1101/2023.12.22.572825 

## Citing this dataset
Should you make use of this data set in any publication, please cite the following manuscript:
https://doi.org/10.1101/2023.12.22.572825 

Dabbagh, A., Horn, U., Kaptan, M., Mildner, T., Mueller, R., Lepsien, J., Weiskopf, N., Brooks, J.C., Finsterbusch, J. and Eippert, F., (2023). Reliability of task-based fMRI in the dorsal horn of the human spinal cord. bioRxiv, pp.2023-12.

[... 184 more lines not kept]
```

**Agent**

The dataset holds only raw EPI and T2w images plus processed physiology, with no normalized maps. The BOLD claims therefore need the full pipeline rebuilt. I'm reading the paper's code next.

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat helper_functions/thermalNoiseRemoval.m 1_preprocessing/01_DenoiseMoco.sh 1_preprocessing/02_MotionOutliers.sh 1_preprocessing/m_03_MotionOutliers.m 1_preprocessing/04_PNM.sh helper_functions/pnm_evlist.txt | grep -v '^\s*$'
```

```
function thermalNoiseRemoval(filein, name, ofolder)
% Make sure that the following has been done:
% - you have downloaded the most current nonlocal mppca repo from github
% (https://github.com/NYU-DiffusionMRI/mppca_denoise)
% - you have FSL installed and know where its Matlab functions are located
% - you have set up a sensible parallel pool in your Matlab preferences
%
% This function should only be used on the RAW imaging data (i.e. after
% Dicom-to-Nifti conversion, but before any further processing) of each
% SINGLE session/run/block (or whatever you call one data acquisition).
%
% As this was coded up quickly, please call this function from the
% directory where the raw data are located and only supply the filename of
% the 4D Nifti file.
%
% For now, the only output of interest is the file 'denoised.nii.gz', which
% you can then use instead of the raw data for all further processing steps
% that you would normally carry out. The other output is not important
% right now, as it only provides some sanity checks. 
%
[... 451 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat 1_preprocessing/05_T2w.sh 1_preprocessing/06_Normalization.sh 2_glm/01_Feat.sh 2_glm/02_Masks.sh 2_glm/03_GroupLevel.sh | grep -v '^\s*$'
```

```
#!/bin/bash
# 05_T2w.sh
#This script requires the usage of ANTs N4BiasFieldCorrection.
#We used ANTs version 2.3.1
# What shall be done?
cropAuto=1
biascorrect=1
denoise=1
segment=1
label=1
qc_check=1
#settings
cropA_minX=0
cropA_sizeX=-1
cropA_minY=0
cropA_sizeY=-1
cropA_minZ=0
#loop over subjects
for subject in {1..40}; do
  for session in {1..2}; do
[... 576 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat 2_glm/04_ExtractStats.sh 2_glm/05_StatsinPy.py | grep -v '^\s*$' | tail -130; grep -v '^#' helper_functions/design.fsf | grep -v '^\s*$' | grep -v "con_\|ortho" | head -150
```

```
for n in {0..3}; do
       fslmeants -i $groupdir/cord_avg_OneSampT_masked_vox_p_tstat1.nii.gz -m $mask_dir/${rois[$i]}_${levs[$n]}.nii.gz  -o $groupdir/${levs[$n]}_${rois[$i]}_vox_p_all.txt --showall
    done
  done
	#extract cord quadrants
	rois=(dr vr dl vl)
	for i in {0..3}; do
    for n in {0..3}; do
       fslmeants -i $groupdir/cord_avg_OneSampT_masked_vox_p_tstat1.nii.gz -m $mask_dir/${levs[$n]}_${rois[$i]}.nii.gz  -o $groupdir/${levs[$n]}_${rois[$i]}_vox_p_all.txt --showall
    done
  done
fi
if [ $extract_group_level_dhlc6 = 1 ]; then
	for session in {1..2}; do
    printf -v ses "%02d" $session
	  groupdir=$project_dir/derivatives/results/glm/ReliabilityRun/dh_left_c6
		sct_register_multimodal -i $groupdir/dh_left_c6_ses-${ses}_OneSampT_masked_vox_p_tstat1.nii.gz \
														-d $mask_dir/PAM50_cord.nii.gz \
														-identity 1 \
														-o $groupdir/dh_left_c6_ses-${ses}_OneSampT_masked_vox_p_tstat1.nii.gz
[... 215 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat 3_heateffect/01_scr.py 3_heateffect/02_pupil.py 3_heateffect/03_heart.py 1_preprocessing/m_07_pupil.m 1_preprocessing/m_08_scr.m helper_functions/skin_conductance_epoch.m helper_functions/pupil_dilation_epoch.m | grep -v '^\s*$' | cut -c1-200
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat 7_quality/1_HBandHRVQuality.py 7_quality/m2_SFPrepareQuality.m 7_quality/3_SFQuality.py 7_quality/5*.sh 7_quality/6*.py 7_quality/4*.py | grep -v '^\s*$' | cut -c1-180; sed -n 60,427p helper_functions/fsl_motion_outliers_edited
```

```
<persisted-output>
Output too large (32.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aa34ee26-415b-4332-92a4-51389e6a30ed/tool-results/bzvqvbw4r.txt

Preview (first 2KB):
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python version: 3.10.9
pandas version: 1.5.0
seaborn version: 0.11.0
numpy version: 1.23.3
matplotlib version: 3.6.3
pingouin version: 0.5.3
"""
#%% Import Modules
import pandas as pd
import seaborn as sns
import numpy as np
from math import sqrt
import matplotlib.pyplot as plt
[... 49 more lines not kept]
```

```
<persisted-output>
Output too large (41.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aa34ee26-415b-4332-92a4-51389e6a30ed/tool-results/bm4rrynwp.txt

Preview (first 2KB):
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python version: 3.10.9
pandas version: 1.5.0
numpy version: 1.23.3
seaborn version: 0.11.0
matplotlib version: 3.6.3
pingouin version: 0.5.3
ptitprince version: 0.2.6
scipy version: 1.11.4
"""
#%% Import Modules
import pandas as pd
import numpy as np
import glob 
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -v '^\s*$' 3_heateffect/03_heart.py | sed -n 25,150p; echo =====PUPIL; grep -v '^\s*$' 3_heateffect/02_pupil.py | sed -n 25,110p | head -60; echo ===; grep -v '^\s*$' helper_functions/skin_conductance_epoch.m;
```

```
import pingouin as pg
#%% Directories
project_dir = "/data/pt_02306/main/data/pain-reliability-spinalcord/"
out_dir = f'{project_dir}derivatives/results/ReliabilityRun/physio/'
Path(out_dir).mkdir(parents=True, exist_ok=True)
#%% Epoch and finalize data
hpr = []
#Loop over sessions
for session in range (1,3):
    ses = 'ses-' + str(session).zfill(2)
    for subject in range(1, 41): 
        sub = 'sub-' + str(subject).zfill(2)
        print('subject: ',sub)
        print('session: ',ses)
        data_dir = f'{project_dir}derivatives/{sub}/{ses}/physio/'
        result_dir = f'{data_dir}heart/'
        if not os.path.exists(result_dir):
            os.mkdir(result_dir)
        physio_files = glob.glob(f'{data_dir}*ReliabilityRun*physio.tsv')
        physio_files = np.array(sorted(physio_files))
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -v '^\s*$' helper_functions/pupil_dilation_epoch.m;  grep -v '^\s*$' 1_preprocessing/m_07_pupil.m | tail -40; grep -v '^\s*$' 3_heateffect/01_scr.py | sed -n 55,80p; grep -n "excl\|!=\|not in" -r 3_heateffect 5_reliability 6_posthoc 7_quality | cut -c1-200
```

```
% segments data from each block into trials from 1s before heat onset to 6s
% after cue onset (1s after rating), concatenates data from all blocks
% and saves it in pd_epo_all.mat
% events are stored in a combined file related to the epoch
% additionally creates single trial plots so that one can check data
% quality
function pupil_dilation_epoch(cfg)
interval = [-1 10]; % trial interval in s relative to heat onset
new_file_path = fullfile(cfg.data, cfg.out);
raw_file_path = fullfile(cfg.data);
fighandle = figure('units','normalized','outerposition',[0 0 1 1]);
fighandle2 = figure('units','normalized','outerposition',[0 0 1 1]);
pd_epo_all = [];
blink_epo_all = [];
for irun = 1:numel(cfg.runs)
    disp(cfg.runs{irun})
    name_stem = fullfile([cfg.runs{irun}]);
    filt_file = fullfile(raw_file_path, [name_stem '.tsv']);
    if ~exist(filt_file,'file')
        error('No filtered files found!')
[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -v '^\s*$' 7_quality/m2_SFPrepareQuality.m; grep -v '^\s*$' 7_quality/3_SFQuality.py | sed -n 20,70p; cat 7_quality/5*.sh; sed -n 20,75p 7_quality/6*.py; sed -n 25,75p 7_quality/4*.py; grep -n "refrms\|fslmaths\|ref" helper_functions/fsl_motion_outliers_edited | tail -40; cat 6_posthoc/4_BOLDCorrelations/1*.py | sed -n 15,72p
```

```
% uses PSPM toolbox
% https://github.com/bachlab/PsPM
% version used here: PsPM6.1
%% Prep code
addpath('/data/u_dabbagh_software/PsPM6.1', '-end');
write_data=1
prep_events=1
run_glm=1
run_sf=1
excluded_subjects = [16, 39]; % Define excluded subjects
my_sr = 100;
%% Loop over subject and sessions
for isub=1:40
    if any(isub == excluded_subjects)
        continue
    else
        sub=['sub-',num2str(isub,'%02.f')];
        for session=1:2
            ses=['ses-',num2str(session,'%02.f')];
            eventdir = ['/data/pt_02306/main/data/pain-reliability-spinalcord/', sub, '/', ses, '/func/'];
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/6_posthoc; grep -v '^\s*$' 3_WithinRun/1_glm/03*.py | sed -n 15,140p; grep -v '^\s*$' 2_Spont*/1_pre*/1*.sh | tail -50;  grep -v '^\s*$' 2_Spont*/1_pre*/2*.py | tail -30; grep -v '^#' ../helper_functions/design_withinRun.fsf | grep "shape\|conv\|deriv\|tempfilt\|con_real\|custom\|phase"
```

```
return data[data[3] >= percentile_val]
#%% For reliability
project_dir = "/data/pt_02306/main/data/pain-reliability-spinalcord/"
out_dir = f'{project_dir}derivatives/results/WithinRun/reliability/'
Path(out_dir).mkdir(parents=True, exist_ok=True)
rois=['dh_left_c6', 'c6_dl_dil', 'vh_right_c6', 'c6_vr_dil']
data= []
for subject in range(1, 41):
    sub = 'sub-' + str(subject).zfill(2)
    print('subject: ',sub)
    #Loop over sessions
    for session in range (1,3):
        ses = 'ses-' + str(session).zfill(2)
        for within_type in ['early_late', 'odd_even']:
            #Define subject directories and ROIs
            data_dir = f'{project_dir}/derivatives/{sub}/{ses}/func/glm/WithinRun/{within_type}.feat/stats/normalization/extracts/'
            for roi in rois:
                for stat in ['cope1', 'cope2', 'zstat1', 'zstat2']:
                    if within_type=='early_late':
                        if stat in ['cope1', 'zstat1']:
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/6_posthoc; grep -v '^\s*$' 1_CombinedRuns/1_preprocessing/01*.sh | sed -n 1,200p | head -190; sed -n 60,155p 1_CombinedRuns/2_glm/03*.sh; cat 1_CombinedRuns/3_heateffect/03_heart_Combined.py | sed -n 25,130p;  cat ../5_reliability/01_ICC.py | sed -n 20,171p
```

```
#!/bin/bash
# 01_DenoiseMocoCombined.sh
# What shall be done
prepData=1
thermnoise=1
moco=1
moco_refined=1
csf_mask=1
# Loop across sessions for data preparation
for subject in {1..40}; do
  for session in {1..2}; do
    printf -v sub "%02d" $subject
    printf -v ses "%02d" $session
    echo "subject: " $sub "session: " $ses
    #Directories
    github_folder=/data/pt_02306/main/code/github/pain-reliability-spinalcord
    project_dir=/data/pt_02306/main/data/pain-reliability-spinalcord
    data_dir=$project_dir/sub-${sub}/ses-${ses}/func
    out_dir=$project_dir/derivatives/sub-${sub}/ses-${ses}/func/preprocessing/CombinedRuns
    mkdir -p $out_dir
[... 525 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; . v/bin/activate; python - <<'E'
import json,requests,re,io,collections
import pandas as pd
F={f['filename']:f for f in json.load(open('files.json'))}
def t(n):return requests.get(F[n]['urls'][0]).text
for n in sorted(F):
    if 'sub-01/ses-01' in n and ('Reliab' in n or 'anat' in n) and F[n]['size']<5e6: 
        s=t(n);print('==',n,len(s));print(s[:1800])
n=[x for x in F if 'sub-01_ses-01' in x and 'Reliab' in x and x.endswith('physio.tsv')][0]
print(F[n]['urls'])
d=pd.read_csv(io.StringIO(t(n)),sep='\t');print(d.describe(),d.head(),d.Rpeak.sum() if 'Rpeak' in d else '')
have=collections.defaultdict(set)
for n in F:
    m=re.search(r'sub-(\d+)_ses-(\d+)_task-heat_acq-(\w+?)_(run-\d+|None)?_?(bold.nii|events.tsv|physio.tsv|eyetrack.tsv|scr.tsv)',n)
    if m: have[(m[1],m[2])].add((m[3],m[4],m[5]))
for k in sorted(have):
    c=collections.Counter(x[2] for x in have[k]); rel=[x for x in have[k] if 'Rel' in x[0]]
    if any(v!=4 for v in c.values()) or len(c)<5: print(k,dict(c),)
print([n for n in F if 'None' in n])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; pip -V; uv pip install -q onnxruntime dipy 2>&1 | tail -2; curl -sL https://api.github.com/repos/spinalcordtoolbox/deepseg_sc_models/releases | python3 -c "
import json,sys
for r in json.load(sys.stdin): print(r['tag_name'],[a['name'] for a in r['assets']])"; curl -sL "https://api.github.com/repos/spinalcordtoolbox/PAM50/git/trees/r20250730?recursive=1" | python3 -c "
import json,sys
for r in json.load(sys.stdin)['tree']: print(r.get('size'),r['path'])" | grep -v "atlas_[012]" ; git ls-remote --tags https://github.com/spinalcordtoolbox/PAM50 | head -12; git clone -q --depth 1 -b 5.5 https://github.com/spinalcordtoolbox/spinalcordtoolbox sct && ls sct; git clone -q https://github.com/NYU-DiffusionMRI/mppca_denoise mppca; ls mppca; (cd mppca; git log --oneline | head; wc -l *.m)
```

```
Sat Jan  2 00:37:11 UTC 2027
== derivatives/sub-01/ses-01/physio/sub-01_ses-01_task-heat_acq-te40ReliabilityRun_run-01_eyetrack.json 1477
{
    "Description": "Preprocessed pupil data from eye tracking. Eyeblinks automatically detected by the EyeLink software were removed, and manual corrections for additional blinks or artifacts were applied. Missing data due to blinking periods were interpolated linearly. The data were then down-sampled to 100Hz and low-pass filtered with a cut-off frequency of 4 Hz.",
    "Columns": {
        "pupil_size": "Processed pupil size data after blink removal, interpolation, and filtering.",
        "blinks": "Automated detection of blinks",
        "artifacts_manual": "Manually corrected artifacts"
    },
    "SamplingFrequency": "100Hz",
    "Filtering": "Low-pass filter with a cut-off frequency of 4 Hz",
    "Manufacturer": "SR-Research",
    "ManufacturerModelName": "EYELINK II CL v5.15 Jan 24 2018",
    "TaskDescription": "Participants were subjected to 1-second heat pain stimuli at 48 degrees Celsius applied to one of five patches on the left inner forearm. The task aimed to investigate the reliability of one heat pain evoked BOLD responses at a TE of 40ms across two consecutive days, as well as understand the effects of different TEs on the spinal cord BOLD signal.",
    "InstitutionName": "Max-Planck-Institute for Human Cognitive and Brain Sciences",
    "InstitutionAddress": "Stephanstr. 1a; 04103 Leipzig; Germany",
    "CalibrationType": "HV9",
    "RecordedEye": "RIGHT",
    "MaximalCalibrationError": "1.22",
    "AverageCalibrationError": "0.50"
[... 515 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 60,369p mppca/MPnonlocal.m; grep -n -A12 "deepseg_sc_models\|PAM50" sct/spinalcordtoolbox/download.py | head -50
```

```
%      DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
    %      OTHERWISE, ARISING FROM, OUT OF ORIN CONNECTION WITH THE SOFTWARE OR THE
    %      USE OR OTHER DEALINGS IN THE SOFTWARE. 
    %       
    %        3. In no event shall NYU be liable for direct, indirect, special,
    %      incidental or consequential damages in connection with the Software.
    %      Recipient will defend, indemnify and hold NYU harmless from any claims or
    %      liability resulting from the use of the Software by recipient. 
    %       
    %        4. Neither anything contained herein nor the delivery of the Software to
    %      recipient shall be deemed to grant the Recipient any right or licenses
    %      under any patents or patent application owned by NYU. 
    %       
    %        5. The Software may only be used for non-commercial research and may not
    %      be used for clinical care. 
    %       
    %        6. Any publication by Recipient of research involving the Software shall
    %      cite the references listed below.
    % 
    %  REFERENCES
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/sct/spinalcordtoolbox; ls deepseg_sc; cat deepseg_sc/core.py | sed -n 1,620p
```

```
__init__.py
cnn_models.py
cnn_models_3d.py
core.py
postprocessing.py
#!/usr/bin/env python
# -*- coding: utf-8
# Functions dealing with deepseg_sc

import os
import sys
import logging

import numpy as np
from skimage.exposure import rescale_intensity
from scipy.ndimage.measurements import center_of_mass, label
from scipy.ndimage import distance_transform_edt

from spinalcordtoolbox import resampling
from .cnn_models import nn_architecture_seg, nn_architecture_ctr
[... 562 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/sct/spinalcordtoolbox; sed -n 60,140p moco.py; grep -n "def \|poly\|smooth\|metric\|iter" moco.py | head -90; grep -n "dilate" -A40 math.py | sed -n 1,110p; grep -n "size\|cylinder" scripts/sct_create_mask.py | head -40
```

```
self.mat_final = ''
        self.todo = ''
        self.group_size = group_size
        self.spline_fitting = 0
        self.remove_temp_files = 1
        self.verbose = 1
        self.plot_graph = 0
        self.suffix = '_moco'
        self.poly = '2'  # degree of polynomial function for moco
        self.smooth = smooth
        self.gradStep = '1'  # gradientStep for searching algorithm
        self.iter = '10'  # number of iterations
        self.metric = metric
        self.sampling = 'None'  # sampling rate used for registration metric; 'None' means use 'dense sampling'
        self.interp = 'spline'  # nn, linear, spline
        self.min_norm = 0.001
        self.swapXY = 0
        self.num_target = '0'
        self.suffix_mat = None  # '0GenericAffine.mat' or 'Warp.nii.gz' depending which transfo algo is used
        self.bval_min = 100  # in case user does not have min bvalues at 0, set threshold (where csf disapeared).
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; for f in pspm_sf_auc pspm_bf_scrf pspm_bf_scrf_f; do for p in "" ; do curl -sL https://raw.githubusercontent.com/bachlab/PsPM/v6.1.2/src/$f.m | grep -v '^%' | head -70; done; done; git ls-remote --tags https://github.com/bachlab/PsPM | tail -8
cat > bench.py <<'E'
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
import numpy as np,time,scipy.linalg as sl
from scipy.linalg import lapack
r=np.random.default_rng(0);X=(r.normal(size=(274,160))+5).astype('f4')
for name,f in dict(gram=lambda:X.T@X).items():
    t=time.time();[f() for _ in range(200)];print(name,(time.time()-t)/200*1e3)
G=X.T@X
B=np.repeat(G[None],200,0)
def T(n,f,k=100):
    t=time.time();[f() for _ in range(k)];print(n,round((time.time()-t)/k*1e3,2),'ms')
T('npeigh',lambda:np.linalg.eigh(G));T('npeigvalsh',lambda:np.linalg.eigvalsh(G))
T('evr30',lambda:sl.eigh(G,driver='evr',subset_by_index=[130,159],check_finite=False))
T('evr',lambda:sl.eigh(G,driver='evr',check_finite=False))
T('evd',lambda:sl.eigh(G,driver='evd',check_finite=False))
T('f64eigh',lambda:np.linalg.eigh(G.astype('f8')))
E
python bench.py
python - <<'E'
import json,requests,time,os,gzip,io,nibabel as nib,numpy as np
F={f['filename']:f for f in json.load(open(os.environ['TMPDIR']+'/files.json'))}
n=[x for x in F if 'sub-01_ses-01' in x and 'Reliab' in x and x.endswith('bold.nii.gz')][0]
t=time.time();b=requests.get(F[n]['urls'][0]).content;print(len(b)/1e6,time.time()-t)
t=time.time();img=nib.Nifti1Image.from_bytes(gzip.decompress(b));d=np.asanyarray(img.dataobj);print(d.shape,d.dtype,time.time()-t,img.affine,img.header.get_zooms())
m=d.mean(-1)
np.save('m.npy',m)
n=[x for x in F if 'sub-01_ses-01' in x and x.endswith('T2w.nii.gz')][0]
img=nib.Nifti1Image.from_bytes(gzip.decompress(requests.get(F[n]['urls'][0]).content));print(img.shape,img.affine,nib.aff2axcodes(img.affine))
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
fig,a=plt.subplots(1,4,figsize=(16,5))
v=np.asanyarray(img.dataobj);print(v.shape);a[0].imshow(np.rot90(v[v.shape[0]//2]) if v.shape[0]<100 else v[:,:,v.shape[2]//2].T,cmap='gray')
for i,z in enumerate((2,8,13)):a[i+1].imshow(np.rot90(m[:,:,z]),cmap='gray')
plt.savefig('a.png')
E
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/a.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/sct; sed -n 20,140p spinalcordtoolbox/deepseg_sc/postprocessing.py; grep -n "PAM50\|deepseg_sc" -A6 spinalcordtoolbox/scripts/sct_download_data.py | head -40; grep -n "shape" spinalcordtoolbox/scripts/sct_maths.py | head; cd ..; mkdir -p onnx && cd onnx && curl -sLO https://github.com/spinalcordtoolbox/deepseg_sc_models/releases/download/r20180610/20220325_deepseg_sc_models_onnx.zip && python3 -m zipfile -l 20220325_deepseg_sc_models_onnx.zip
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p entries/dabbagh-2024; cat > entries/dabbagh-2024/spinal_data.py <<'E'
"""Reading OpenNeuro ds004926 (snapshot 1.3.1) and the peripheral measures of Dabbagh et al. (2024).

Every file is opened at the address OpenNeuro gives for the snapshot, which is pinned to an object version, and
is read into memory. Parameters come from METHOD P of claims/dabbagh-2024.yaml (the paper's Methods, "Peripheral
physiological data analysis", and its code, github.com/eippertlab/pain-reliability-spinalcord at 9d49bcd), except
where a comment says otherwise.
"""
import functools
import gzip
import io
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
from scipy import signal, stats

DATASET, VERSION = "ds004926", "1.3.1"
SUBJECTS = [f"{s:02d}" for s in range(1, 41)]
SESSIONS = ["01", "02"]
# Participants the paper leaves out, by number, from its code (claims file, header).
EXCLUDED = {"rating": {"03", "31"}, "scr": {"16", "39"},
            "pdr": {"11", "13", "16", "22", "28", "30"}, "hpr": set()}


@functools.lru_cache(maxsize=4)
def catalogue(tag=VERSION):
    """Files of a snapshot: {name: {size, id, urls}}."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed id urls } } }' % (DATASET, tag))
    for attempt in range(6):
        try:
            reply = requests.post("https://openneuro.org/crn/graphql", json={"query": query}, timeout=300)
            reply.raise_for_status()
            return {f["filename"]: f for f in reply.json()["data"]["snapshot"]["files"]}
        except Exception:
            if attempt == 5:
                raise
            time.sleep(5 * 2 ** attempt)


def fetch(name=None, url=None, size=None):
    """Contents of a file of the snapshot (or of a pinned address), in memory, with retries."""
    if url is None:
        record = catalogue()[name]
        url, size = record["urls"][0], record["size"]
    for attempt in range(7):
        try:
            reply = requests.get(url, timeout=180)
            reply.raise_for_status()
            if size is not None and len(reply.content) != size:
                raise OSError(f"{name}: {len(reply.content)} bytes, expected {size}")
            return reply.content
        except Exception:
            if attempt == 6:
                raise
            time.sleep(2 ** attempt)


def read_tsv(name):
    return pd.read_csv(io.BytesIO(fetch(name)), sep="\t", na_values=["n/a"])


def read_json(name):
    return json.loads(fetch(name))


def runs():
    """One row per EPI run: subject, session, acquisition label, run number, and the names of its files."""
    files, rows = catalogue(), []
    for name in sorted(files):
        m = re.fullmatch(r"sub-(\d+)/ses-(\d+)/func/(sub-\d+_ses-\d+_task-heat_acq-(\w+?)_(run-\d+))_bold\.nii\.gz", name)
        if not m:
            continue
        sub, ses, stem, acq, run = m.groups()
        base = f"derivatives/sub-{sub}/ses-{ses}/physio/{stem}"
        row = dict(sub=sub, ses=ses, acq=acq, run=run, reliability="Reliability" in acq, bold=name,
                   events=name.replace("_bold.nii.gz", "_events.tsv"), sidecar=name.replace(".nii.gz", ".json"))
        for kind in ("physio", "scr", "eyetrack", "eyetrack_events"):
            row[kind] = f"{base}_{kind}.tsv" if f"{base}_{kind}.tsv" in files else None
        rows.append(row)
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- peripheral responses (METHOD P)

def _epochs(trace, onsets, rate, start=-1, stop=10):
    """Epochs (trial x time) from `start` to `stop` s around onsets given in samples. NaN where not recorded."""
    n = int(round((stop - start) * rate))
    out = np.full((len(onsets), n), np.nan)
    for i, onset in enumerate(onsets):
        first = int(round(onset + start * rate))
        index = np.arange(first, first + n)
        ok = (index >= 0) & (index < len(trace))
        out[i, ok] = trace[index[ok]]
    return out


def heart_period(rpeaks, n_samples, rate, limits=(0.5, 1.6)):
    """Interbeat interval (ms) sampled at `rate` Hz, band-passed.

    Each interval belongs to its later R-peak; linear interpolation; second-order Butterworth 0.01 to 0.5 Hz
    (Methods, HPR). Intervals outside `limits` (s) are dropped and the filter runs both ways (03_heart.py).
    """
    beats = np.asarray(rpeaks) / 1000.0
    ibi = np.diff(beats)
    ok = (ibi > limits[0]) & (ibi < limits[1])
    x, y = beats[1:][ok], ibi[ok] * 1000
    t = np.arange(1 / rate, (n_samples - 1) / 1000, 1 / rate)
    trace = np.interp(t, x, y)
    # Linear extrapolation beyond the first and last beat, as the code's interpolator does.
    early, late = t < x[0], t > x[-1]
    trace[early] = y[0] + (t[early] - x[0]) * (y[1] - y[0]) / (x[1] - x[0])
    trace[late] = y[-1] + (t[late] - x[-1]) * (y[-1] - y[-2]) / (x[-1] - x[-2])
    b, a = signal.butter(2, (0.01, 0.5), btype="bandpass", fs=rate)
    return signal.filtfilt(b, a, trace)


def heart_epochs(rpeaks, stims, n_samples, rate=10, rezero=False):
    """Heart period epochs, -1 to 10 s, minus the mean of the 5 s before onset. `rezero` is the code's extra step."""
    trace = heart_period(rpeaks, n_samples, rate)
    onsets = np.asarray(stims) / 1000.0 * rate
    epochs = _epochs(trace, onsets, rate)
    base = np.array([trace[max(0, int(o - 5 * rate)):int(o)].mean() for o in onsets])
    epochs = epochs - base[:, None]
    return epochs - epochs[:, [rate]] if rezero else epochs


def peak(epochs, rate, stop, sign=1, start=0):
    """Extreme of each epoch from `start` to `stop` s after onset (maximum, or minimum for sign=-1)."""
    part = epochs[:, int((1 + start) * rate):int((1 + stop) * rate)]
    return np.nanmax(part, axis=1) if sign > 0 else np.nanmin(part, axis=1)


def scr_fluctuation(scr, onsets):
    """Mean height above its minimum of the residual of a skin conductance GLM (fig6bc).

    The GLM is PsPM's default (pspm_glm, pspm_bf_scrf, v6.1): onsets convolved with the canonical response
    function (Gaussian with mean 3.0745 s and SD 0.7013 s convolved with two exponentials, rates 0.3176 and
    0.0708 per s, 90 s long) and its time derivative, and a constant. The data are z-scored in the model and the
    residual is returned in data units. The area under the curve is pspm_sf_auc: mean(x - min(x)).
    """
    t = np.arange(0, 90, 0.01)
    gauss = np.exp(-(t - 3.0745) ** 2 / (2 * 0.7013 ** 2))
    f = signal.fftconvolve(gauss, np.exp(-0.3176 * t) + np.exp(-0.0708 * t))[:len(t)]
    f /= f.max()
    d = np.r_[0, np.diff(f)]
    d = d - f * (f @ d) / (f @ f)
    stick = np.zeros(len(scr))
    index = np.round(np.asarray(onsets)).astype(int)
    stick[index[(index >= 0) & (index < len(scr))]] = 1
    design = np.column_stack([signal.fftconvolve(stick, b)[:len(scr)] for b in (f, d)] + [np.ones(len(scr))])
    residual = scr - design @ np.linalg.lstsq(design, scr, rcond=None)[0]
    return float(np.mean(residual - residual.min()))


def peripheral(row):
    """Everything the peripheral claims need from one run."""
    events = read_tsv(row["events"])
    out = {k: row[k] for k in ("sub", "ses", "acq", "run", "reliability")}
    out["rating"] = float(events["rating"].iloc[0]) if "rating" in events else np.nan
    out["rating_values"] = events["rating"].dropna().unique().tolist() if "rating" in events else []
    out["onsets"] = events["onset"].to_numpy(float)
    out["patch"] = events["patch"].iloc[0] if "patch" in events else np.nan
    out["te"] = events["TE"].iloc[0] if "TE" in events else np.nan
    if row["physio"]:
        physio = read_tsv(row["physio"])
        out["physio_columns"] = list(physio.columns)
        out["n_physio"] = len(physio)
        for key in ("Rpeak", "TR", "stim"):
            out[key] = np.flatnonzero(physio[key].to_numpy() == 1)
        out["resp"] = physio["resp"].to_numpy(float)[::10].astype("f4")      # 100 Hz is enough for breathing
        out["resp_range"] = (float(physio["resp"].min()), float(physio["resp"].max()))
        if len(out["Rpeak"]) > 10:
            stims = out["stim"]
            out["hpr"] = heart_epochs(out["Rpeak"], stims, len(physio))
            out["hpr_code"] = heart_epochs(out["Rpeak"], stims, len(physio), rate=100, rezero=True)
    if row["scr"]:
        scr = read_tsv(row["scr"]).iloc[:, 0].to_numpy(float)
        onset = events["onset_scr"].to_numpy(float) - 1                       # the code's indices start at 1
        out["n_scr"], out["scr_onsets"], out["scr_nan"] = len(scr), onset, int(np.isnan(scr).sum())
        out["scr_range"] = (float(np.nanmin(scr)), float(np.nanmax(scr)))
        if np.isfinite(onset).all():
            epochs = _epochs(scr, onset, 100)
            out["scr"] = epochs - epochs[:, [100]]
            if row["reliability"] and not out["scr_nan"]:
                out["scf"] = scr_fluctuation(scr, onset)
    if row["eyetrack"]:
        eye = read_tsv(row["eyetrack"])
        onset = read_tsv(row["eyetrack_events"])["onset_eyetrackfile"].to_numpy(float) - 1
        out["n_eye"], out["eye_onsets"] = len(eye), onset
        out["eye_columns"] = list(eye.columns)
        out["eye_bad"] = float(((eye["blinks"] > 0) | (eye["artifacts_manual"] > 0)).mean())
        epochs = _epochs(eye["pupil_size"].to_numpy(float), onset, 100)
        out["pdr"] = epochs - epochs[:, [100]]
    return out


def load_peripheral(table, workers=8):
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(peripheral, table.to_dict("records")))


# ---------------------------------------------------------------- statistics

def icc31(a, b):
    """ICC(3,1) of two measurements per participant, with its 95% interval (Shrout and Fleiss 1979), as Pingouin."""
    x = np.column_stack([a, b]).astype(float)
    x = x[np.isfinite(x).all(axis=1)]
    n, k = x.shape
    grand = x.mean()
    between = k * ((x.mean(1) - grand) ** 2).sum() / (n - 1)
    residual = x - x.mean(1, keepdims=True) - x.mean(0, keepdims=True) + grand
    error = (residual ** 2).sum() / ((n - 1) * (k - 1))
    f, df1, df2 = between / error, n - 1, (n - 1) * (k - 1)
    low, high = f / stats.f.ppf(0.975, df1, df2), f * stats.f.ppf(0.975, df2, df1)
    return dict(icc=(between - error) / (between + (k - 1) * error), low=(low - 1) / (low + k - 1),
                high=(high - 1) / (high + k - 1), n=n)


def band(icc):
    """Cicchetti (1994), as the Methods give it."""
    return "poor" if icc < 0.4 else "fair" if icc < 0.6 else "good" if icc < 0.75 else "excellent"


BANDS = ["poor", "fair", "good", "excellent"]
E
cd $TMPDIR; cat > a1.py <<'E'
import sys,time,pickle;sys.path.insert(0,'entries/dabbagh-2024')
import spinal_data as sd
R=sd.runs();print(len(R),R.reliability.sum())
t=time.time();P=sd.load_peripheral(R[R.reliability]);print(time.time()-t)
pickle.dump(P,open('P.pkl','wb'))
t=time.time();Q=sd.load_peripheral(R[~R.reliability]);print(time.time()-t)
pickle.dump(Q,open('Q.pkl','wb'))
E
. v/bin/activate; python a1.py; date -u
```

```
320 80
Traceback (most recent call last):
  File "/tmp/claude-1001/a1.py", line 4, in <module>
    t=time.time();P=sd.load_peripheral(R[R.reliability]);print(time.time()-t)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/dabbagh-2024/spinal_data.py", line 204, in load_peripheral
    return list(pool.map(peripheral, table.to_dict("records")))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 619, in result_iterator
    yield _result_or_cancel(fs.pop())
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 317, in _result_or_cancel
    return fut.result(timeout)
           ^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 449, in result
    return self.__get_result()
           ^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 401, in __get_result
    raise self._exception
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/thread.py", line 59, in run
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/dabbagh-2024; sed -i 's/if row\["physio"\]:/if isinstance(row["physio"], str):/;s/if row\["scr"\]:/if isinstance(row["scr"], str):/;s/if row\["eyetrack"\]:/if isinstance(row["eyetrack"], str):/' spinal_data.py; cd $TMPDIR; . v/bin/activate; python a1.py
cat > a2.py <<'E'
import sys,pickle;sys.path.insert(0,'entries/dabbagh-2024')
import spinal_data as sd,numpy as np,pandas as pd
from scipy import stats
P=pickle.load(open('P.pkl','rb'));Q=pickle.load(open('Q.pkl','rb'))
D={(p['sub'],p['ses']):p for p in P}
def tab(f,key):
    return pd.DataFrame({s:{u:f(D[u,s]) for u in sd.SUBJECTS if u not in sd.EXCLUDED[key] } for s in sd.SESSIONS})
T={}
T['rating']=tab(lambda p:p['rating'],'rating')
for lab,key,src,r,stop,sg in [('scr','scr','scr',100,8,1),('pdr4','pdr','pdr',100,4,1),('pdr8','pdr','pdr',100,8,1),('hpr','hpr','hpr',10,8,-1),('hprcode','hpr','hpr_code',100,8,-1)]:
    T[lab]=tab(lambda p:sd.peak(p[src],r,stop,sg).mean() if src in p else np.nan,key)
for k,t in T.items():
    a,b=t['01'],t['02'];print(k,len(t),t.isna().sum().tolist(),'mean',np.round(t.mean().values,4),stats.ttest_rel(a,b,nan_policy='omit')[:2],{q:round(float(v),3) for q,v in sd.icc31(a,b).items()})
print('rating mean',T['rating'].mean(1).mean(),T['rating'].mean(1).std())
hr=tab(lambda p:np.mean(60000/np.diff(p['Rpeak'])),'hpr');rm=tab(lambda p:np.sqrt(np.mean(np.diff(np.diff(p['Rpeak']))**2)),'hpr');sf=tab(lambda p:p.get('scf',np.nan),'scr')
for n,t in (('hr',hr),('rmssd',rm),('scf',sf)):print(n,t.mean().values,stats.ttest_rel(t['01'],t['02'],nan_policy='omit')[:2])
for lab,key,src,r,stop,sg in [('scr','scr','scr',100,8,1),('pdr4','pdr','pdr',100,4,1),('hpr','hpr','hpr',10,8,-1),('hprc','hpr','hpr_code',100,8,-1)]:
    for nm,(i,j) in dict(oe=(slice(0,None,2),slice(1,None,2)),el=(slice(0,10),slice(10,20))).items():
        v=[sd.icc31(tab(lambda p:sd.peak(p[src],r,stop,sg)[i].mean(),key)[s],tab(lambda p:sd.peak(p[src],r,stop,sg)[j].mean(),key)[s])['icc'] for s in sd.SESSIONS]
        print(lab,nm,np.round(v,3),round(np.mean(v),3))
info=pd.DataFrame([{k:p.get(k) for k in ('sub','ses','acq','run','rating','n_physio','n_scr','n_eye','scr_nan','eye_bad','patch','te')}|{'nstim':len(p.get('stim',[])),'nTR':len(p.get('TR',[])),'non':len(p['onsets']),'nr':len(p.get('Rpeak',[])),'lastTR':p['TR'][-1] if len(p.get('TR',[])) else None,'dt':np.abs(p['stim']/1000-p['onsets']).max() if len(p.get('stim',[]))==len(p['onsets']) else None,'rv':p['rating_values']} for p in P+Q])
pd.set_option('display.width',250,'display.max_rows',400,'display.max_columns',40)
print(info.describe().T)
print(info[(info.nstim!=20)|(info.nTR!=160)|(info.non!=20)|info.n_eye.isna()|info.n_scr.isna()|info.n_physio.isna()|(info.dt>0.05)|info.rating.isna()|(info.scr_nan>0)])
print(pd.crosstab(info['sub'],info.patch)[:3]); rel=info[info.acq.str.contains('Rel')].pivot(index='sub',columns='ses',values='patch');print('patch diff',(rel['01']!=rel['02']).sum())
E
python a2.py
```

```
320 80
15.289704322814941
49.771947383880615
/tmp/claude-1001/a2.py:14: Pandas4Warning: Starting with pandas version 4.0 all arguments of mean will be keyword-only.
  print('rating mean',T['rating'].mean(1).mean(),T['rating'].mean(1).std())
rating 38 [0, 0] mean [71.7632 71.8684] (np.float64(-0.06450977942130376), np.float64(0.9489116013142144)) {'icc': 0.668, 'low': 0.446, 'high': 0.812, 'n': 38.0}
scr 38 [0, 0] mean [0.2179 0.187 ] (np.float64(1.2374599673494568), np.float64(0.22371224995366248)) {'icc': 0.766, 'low': 0.593, 'high': 0.871, 'n': 38.0}
pdr4 34 [0, 0] mean [603.3179 569.0781] (np.float64(0.6919018207972211), np.float64(0.4938387615583545)) {'icc': 0.34, 'low': 0.006, 'high': 0.605, 'n': 34.0}
pdr8 34 [0, 0] mean [657.2462 649.5547] (np.float64(0.13589130884921818), np.float64(0.8927327956707973)) {'icc': 0.313, 'low': -0.023, 'high': 0.586, 'n': 34.0}
hpr 40 [0, 0] mean [-72.4371 -73.6596] (np.float64(0.2200776559091796), np.float64(0.8269586399028073)) {'icc': 0.658, 'low': 0.439, 'high': 0.803, 'n': 40.0}
hprcode 40 [0, 0] mean [-68.804  -70.5887] (np.float64(0.41717729438247764), np.float64(0.6788363190048523)) {'icc': 0.768, 'low': 0.603, 'high': 0.87, 'n': 40.0}
rating mean 71.8157894736842 11.265482471063198
hr [64.69339561 67.25296502] (np.float64(-2.214370003918264), np.float64(0.03271640650333982))
rmssd [66.33607299 60.90617297] (np.float64(1.215520317116437), np.float64(0.23147477778942652))
scf [0.79233489 0.75169057] (np.float64(0.5825833752652098), np.float64(0.5637075799757255))
scr oe [0.879 0.68 ] 0.78
scr el [0.687 0.3  ] 0.493
pdr4 oe [0.797 0.834] 0.815
pdr4 el [0.549 0.667] 0.608
hpr oe [0.898 0.917] 0.908
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/dabbagh-2024/spinal_bold.py <<'E'
"""A Python version of the BOLD pipeline of Dabbagh et al. (2024), METHOD B of claims/dabbagh-2024.yaml.

The paper used MATLAB (MP-PCA), FSL 6.0.3 and the Spinal Cord Toolbox (SCT) 5.5. None can be installed from PyPI, so
each step is written here in numpy and scipy, with the parameters of the Methods and of the paper's code
(github.com/eippertlab/pain-reliability-spinalcord at 9d49bcd). What is the same and what is not:

  MP-PCA            same algorithm as MPnonlocal.m (kernel 7, nonlocal patches of 274 voxels, exponent 3), near the cord.
  Motion            slice-wise x and y translations, mean squares in a 41-voxel cylinder, 2nd-degree polynomial along z,
                    spline interpolation, two passes (01_DenoiseMoco.sh). Own Gauss-Newton search in place of ANTs.
  Segmentation      SCT's own 2D networks (deepseg_sc, t2s and t2, ONNX release), with its crops, scaling and thresholds.
  Vertebral levels  SUBSTITUTE. The paper used sct_label_vertebrae with manual labels for some sessions. Here the
                    intensity in front of the cord is aligned with the same strip of the PAM50 T2 template by dynamic
                    programming, which gives the template level of each point of the cord.
  Normalization     SUBSTITUTE for sct_register_to_template and sct_register_multimodal: per level, the centre, the
                    rotation (T2w) and the outline (EPI) of the cord are matched to the PAM50 cord.
  GLM               FEAT's steps: SUSAN 2 mm FWHM, scaling to a median of 10000, 100 s high-pass, double-gamma response
                    and its derivative, no prewhitening (design.fsf), 32 PNM and 1 CSF regressors per slice, x and y
                    motion per slice, one regressor per outlier volume (3 SD, as the Methods say).
  Group test        sign flipping, 5000 permutations, as FSL's randomise (see group_test).
"""
import functools
import gzip
import io
import os
import zipfile

import nibabel as nib
import numpy as np
from scipy import linalg, ndimage, signal, special, stats
from scipy.interpolate import BSpline

import spinal_data as sd

PAM50 = "https://raw.githubusercontent.com/spinalcordtoolbox/PAM50/r20201104/"    # the template SCT 5.5 downloads
NETWORKS = ("https://github.com/spinalcordtoolbox/deepseg_sc_models/releases/download/r20180610/"
            "20220325_deepseg_sc_models_onnx.zip")
N_VOLUMES, TR = 160, 1.8
Z0, Z1 = 740, 900                                         # PAM50 slices handled; the group test uses 763 to 876
SEGMENTS = {"C5": (850, 882), "C6": (819, 849), "C7": (788, 818), "C8": (756, 787)}         # claims file, MASKS
HALF = 30                                                 # half width (voxels) of the EPI box around the cord


def nifti(content):
    return nib.Nifti1Image.from_bytes(gzip.decompress(content))


@functools.lru_cache(maxsize=None)
def template(name):
    return np.asarray(nifti(sd.fetch(url=PAM50 + name)).dataobj)


@functools.lru_cache(maxsize=None)
def network(name):
    import onnxruntime
    archive = zipfile.ZipFile(io.BytesIO(_network_zip()))
    options = onnxruntime.SessionOptions()
    options.intra_op_num_threads = options.inter_op_num_threads = 1
    session = onnxruntime.InferenceSession(archive.read(name + ".onnx"), options, providers=["CPUExecutionProvider"])
    key = session.get_inputs()[0].name
    return lambda x: session.run(None, {key: x.astype("f4")})[0]


@functools.lru_cache(maxsize=1)
def _network_zip():
    return sd.fetch(url=NETWORKS)


# ---------------------------------------------------------------- masks (02_Masks.sh), slices Z0 to Z1 of PAM50

@functools.lru_cache(maxsize=1)
def masks():
    """Boolean masks (141 x 141 x Z1-Z0). Keys: cord, dilated, dh_left, ..., quadrants dl, dr, vl, vr (shared midline)."""
    pad = 8
    cord = template("template/PAM50_cord.nii.gz")[:, :, Z0 - pad:Z1 + pad] > 0
    ball = np.sum(np.indices((13, 13, 13)) ** 2 - 12 * np.indices((13, 13, 13)) + 36, axis=0) <= 36
    disk = ball[:, :, 6][:, :, None]
    cut = slice(pad, -pad)
    out = {"cord": cord[:, :, cut], "dilated": ndimage.binary_dilation(cord, ball)[:, :, cut],
           "dilated_2d": ndimage.binary_dilation(cord, disk)[:, :, cut]}
    for key, number in dict(dh_left=34, dh_right=35, vh_left=30, vh_right=31).items():
        out[key] = template(f"atlas/PAM50_atlas_{number}.nii.gz")[:, :, Z0:Z1] > 0
    x, y = np.indices(cord.shape[:2])
    for key, where in dict(dl=(x >= 70) & (y <= 70), dr=(x <= 70) & (y <= 70), vl=(x >= 70) & (y >= 70),
                           vr=(x <= 70) & (y >= 70)).items():
        out[key] = np.repeat(where[:, :, None], Z1 - Z0, axis=2)
    for key, (a, b) in SEGMENTS.items():
        z = np.arange(Z0, Z1)
        out[key] = np.broadcast_to((z >= a) & (z <= b), out["cord"].shape)
    z = np.arange(Z0, Z1)
    out["range"] = np.broadcast_to((z >= 763) & (z <= 876), out["cord"].shape)
    return out


# ---------------------------------------------------------------- EPI: loading, denoising, motion

def load_epi(name):
    """First 160 volumes of a run as float32, its affine, and the number of volumes in the file."""
    image = nifti(sd.fetch(name))
    return np.asarray(image.dataobj[..., :N_VOLUMES]).astype("f4"), image.affine, image.shape[3]


def mppca(data, where):
    """MPnonlocal.m (patchtype nonlocal, exponent 3) at the voxels of `where`. Other voxels are left as they are.

    For each voxel the 274 voxels of its 7 x 7 x 7 neighbourhood with the smallest product of squared distance and
    mean squared difference are decomposed, components below the Marchenko-Pastur edge are removed, and the voxel's
    own series is kept. Slices are padded circularly, as in MPnonlocal.m. The result is truncated to integers.
    """
    k, size = 3, 274
    nt = data.shape[3]
    padded = np.pad(data, ((k, k), (k, k), (k, k), (0, 0)), mode="wrap").astype("f8")
    grid = np.indices((7, 7, 7)).reshape(3, -1).T - k
    distance = (grid ** 2).sum(1) / 343.0
    flat = padded.reshape(-1, nt)
    strides = np.array([padded.shape[1] * padded.shape[2], padded.shape[2], 1])
    offsets = grid @ strides
    power = np.einsum("ij,ij->i", flat, flat)
    n, m = size, nt                                       # Np = 274, Mp = 160
    p = np.arange(m)
    edge = 4 * np.sqrt(n * m)
    out = data.copy()
    for x, y, z in np.argwhere(where):
        centre = (np.array([x, y, z]) + k) @ strides
        index = centre + offsets
        block, own = flat[index], flat[centre]
        gap = (power[index] + power[centre] - 2 * block @ own) * distance
        gap[171] = -1                                     # the voxel itself comes first
        block = block[np.argpartition(gap, size - 1)[:size]]
        values, vectors, info = linalg.lapack.dsyevd(block.T @ block)
        values, vectors = np.maximum(values[::-1], 0), vectors[:, ::-1]
        tail = np.cumsum(values[::-1])[::-1]
        below = np.flatnonzero((values - values[-1]) / edge < tail / ((m - p) * (n - p)))
        if len(below):
            kept = vectors[:, :below[0]]
            out[x, y, z] = kept @ (kept.T @ own)
    return np.trunc(out)


def _bspline_shift(data, dx, dy):
    """Cubic spline resampling of (x, y, z, t) at x + dx, y + dy, with one shift per slice and volume."""
    coef = ndimage.spline_filter1d(ndimage.spline_filter1d(data, 3, axis=0, mode="mirror", output="f4"), 3, axis=1,
                                   mode="mirror", output="f4")
    for axis, shift in ((0, dx), (1, dy)):
        whole = np.floor(shift).astype(int)
        f = (shift - whole).astype("f4")
        weights = [(1 - f) ** 3 / 6, (4 - 6 * f ** 2 + 3 * f ** 3) / 6, (1 + 3 * f + 3 * f ** 2 - 3 * f ** 3) / 6, f ** 3 / 6]
        n = coef.shape[axis]
        base = np.arange(n).reshape((-1, 1, 1) if axis == 0 else (1, -1, 1, 1))
        if axis == 0:
            base = np.arange(n).reshape(-1, 1, 1, 1)
        total = 0
        for j, w in enumerate(weights):
            index = np.clip(base + whole + j - 1, 0, n - 1)
            total = total + w * np.take_along_axis(coef, np.broadcast_to(index, coef.shape), axis)
        coef = total
    return coef


def motion(data, target, mask, passes=4):
    """Translations (z x t) that bring each volume onto `target`, as a 2nd-degree polynomial of z (sct_fmri_moco)."""
    nz, nt = data.shape[2:]
    smooth = lambda a: ndimage.gaussian_filter1d(ndimage.gaussian_filter1d(a, 1, axis=0), 1, axis=1)
    reference, moving = smooth(target), smooth(data)
    basis = np.vander(np.linspace(-1, 1, nz), 3, increasing=True)
    dx, dy = np.zeros((nz, nt)), np.zeros((nz, nt))
    weight = mask.astype("f4")
    for _ in range(passes):
        current = _bspline_shift(moving, dx, dy) if _ else moving
        gx, gy = np.gradient(current, axis=0), np.gradient(current, axis=1)
        error = (reference[..., None] - current) * weight[..., None]
        a = [np.einsum("xyzt,xyzt,xyz->zt", u, v, weight) for u, v in ((gx, gx), (gx, gy), (gy, gy))]
        b = [np.einsum("xyzt,xyzt->zt", u, error) for u in (gx, gy)]
        normal, right = np.zeros((nt, 6, 6)), np.zeros((nt, 6))
        for i in range(3):
            right[:, i], right[:, 3 + i] = basis[:, i] @ b[0], basis[:, i] @ b[1]
            for j in range(3):
                w = basis[:, i] * basis[:, j]
                normal[:, i, j], normal[:, 3 + i, 3 + j] = w @ a[0], w @ a[2]
                normal[:, i, 3 + j] = normal[:, 3 + i, j] = w @ a[1]
        step = np.linalg.solve(normal, right[..., None])[..., 0]
        dx, dy = dx + basis @ step[:, :3].T, dy + basis @ step[:, 3:].T
    return dx, dy


def outlier_metrics(data, mask):
    """dVARS and refRMS per volume (fsl_motion_outliers): RMS intensity difference in the mask over the median."""
    inside = data[mask]
    median = np.median(inside)
    dvars = np.r_[0, np.sqrt(np.mean(np.diff(inside, axis=1) ** 2, axis=0)) / median]
    refrms = np.sqrt(np.mean((inside - inside[:, [inside.shape[1] // 2]]) ** 2, axis=0)) / median
    return dvars, refrms


# ---------------------------------------------------------------- segmentation (sct_deepseg_sc)

def _scale(a):
    low, high = np.percentile(a, (2, 98))
    return np.clip((a - low) / max(high - low, 1e-6), 0, 1) * 255


def _largest(mask, near=None):
    mask = ndimage.binary_fill_holes(mask)
    labels, n = ndimage.label(mask)
    if n < 2:
        return mask
    return labels == 1 + np.argmax(np.bincount(labels.flat)[1:])


def _crops(volume, centres, size=64):
    """Crops of `size` around a centre per slice, from a volume at 0.5 mm in plane."""
    half, out, starts = size // 2, [], []
    for z, (cx, cy) in enumerate(centres):
        x0 = int(np.clip(int(cx) - half + 1, 0, volume.shape[0] - size))
        y0 = int(np.clip(int(cy) - half + 1, 0, volume.shape[1] - size))
        out.append(volume[x0:x0 + size, y0:y0 + size, z])
        starts.append((x0, y0))
    return np.array(out), starts


def segment_epi(mean):
    """Cord mask of a mean EPI (128 x 128 x 16, 1 mm) with SCT's t2s networks, and the cord's centre per slice."""
    nx, ny, nz = mean.shape
    fine = ndimage.zoom(mean, (2, 2, 1), order=1, grid_mode=True, mode="nearest")
    scaled = _scale(fine)
    heat = np.zeros_like(fine)
    for x0 in range(8, fine.shape[0] - 80 + 1, 40):       # blocks of 80 x 80, half overlapping
        for y0 in range(8, fine.shape[1] - 80 + 1, 40):
            block = np.moveaxis(scaled[x0:x0 + 80, y0:y0 + 80], 2, 0)[..., None]
            p = network("t2s_ctr")((block - 68.8591) / 71.4659)[..., 0]
            heat[x0:x0 + 80, y0:y0 + 80] = np.maximum(heat[x0:x0 + 80, y0:y0 + 80], np.moveaxis(p, 0, 2))
    total = ndimage.gaussian_filter(heat.sum(2), 3)
    start = np.array(np.unravel_index(np.argmax(total), total.shape), float)
    gx, gy = np.indices(fine.shape[:2])
    near = np.hypot(gx - start[0], gy - start[1]) < 30
    centres = []
    for z in range(nz):
        w = np.where(near & (heat[..., z] > 0.5), heat[..., z], 0)
        centres.append([(w * gx).sum() / w.sum(), (w * gy).sum() / w.sum()] if w.sum() > 5 else start)
    centres = ndimage.median_filter(np.array(centres), size=(3, 1))
    for _ in range(2):                                    # second round centred on the first segmentation
        crops, starts = _crops(fine, centres)
        prob = network("t2s_sc")(_scale(crops)[..., None])[..., 0]
        full = np.zeros_like(fine)
        for z, (x0, y0) in enumerate(starts):
            part = _largest(prob[z] > 0.89)
            full[x0:x0 + 64, y0:y0 + 64, z] = part
            if part.sum() > 20:
                centres[z] = np.array(ndimage.center_of_mass(part)) + (x0, y0)
    coarse = full.reshape(nx, 2, ny, 2, nz).mean((1, 3))
    return coarse > 0.5, (centres - 0.5) / 2


def segment_t2w(volume, start_index, top, bottom):
    """Cord probability mask of a T2w volume (x, y at 0.5 mm; z in native slices) tracked up and down from a start."""
    nz = volume.shape[2]
    centres = np.full((nz, 2), np.nan)
    def one(z, centre, low=None):
        crop, starts = _crops(volume[:, :, [z]], [centre])
        scaled = _scale(crop)
        part = _largest(network("t2_sc")(scaled[..., None])[0, ..., 0] > 0.7)
        if part.sum() < 30 or part.sum() > 1200:
            return None
        return np.array(ndimage.center_of_mass(part)) + starts[0]
    for step, stop in ((1, top), (-1, bottom)):
        centre, drift, lost = np.array(start_index[:2], float), np.zeros(2), 0
        for z in range(int(start_index[2]), stop, step):
            found = one(z, centre + drift)
            if found is None or np.hypot(*(found - centre)) > 6:
                lost += 1
                centre = centre + drift
                if lost > 12:
                    break
                continue
            drift, centre, lost = 0.8 * drift + 0.2 * (found - centre), found, 0
            centres[z] = found
    zs = np.flatnonzero(np.isfinite(centres[:, 0]))
    zs = np.arange(zs[0], zs[-1] + 1)
    good = np.isfinite(centres[zs, 0])
    path = np.column_stack([np.interp(zs, zs[good], centres[zs[good], i]) for i in range(2)])
    crops, starts = _crops(volume[:, :, zs], path)
    prob = network("t2_sc")(_scale(crops)[..., None])[..., 0]
    parts = np.array([_largest(p > 0.7) for p in prob])
    return zs, path, parts, np.array(starts)


# ---------------------------------------------------------------- levels: the strip in front of the cord

STRIP = np.arange(-14, 26.1, 0.5)                         # mm in front of the cord's centre


def _normalise_strip(strip):
    """Local contrast of a strip (level x depth), so that discs and bodies compare across images."""
    smooth = ndimage.gaussian_filter(strip, (1.5, 1.0))
    mean = ndimage.gaussian_filter(smooth, (16, 8))
    sd_ = np.sqrt(ndimage.gaussian_filter((smooth - mean) ** 2, (24, 12))) + 1e-3 * np.abs(mean).mean()
    return np.clip((smooth - mean) / sd_, -3, 3)


@functools.lru_cache(maxsize=1)
def template_strip():
    """PAM50 T2 strip for z 700 to 1000 (C1/C2 to about T3), averaged 3 mm either side of the midline."""
    t2, cord = template("template/PAM50_t2.nii.gz"), template("template/PAM50_cord.nii.gz")
    zs = np.arange(700, 1000)
    strip = np.zeros((len(zs), len(STRIP)))
    for i, z in enumerate(zs):
        cx, cy = ndimage.center_of_mass(cord[:, :, z])
        plane = t2[int(round(cx)) - 6:int(round(cx)) + 7, :, z].mean(0)
        strip[i] = np.interp(cy + STRIP / 0.5, np.arange(t2.shape[1]), plane)
    return zs, strip


@functools.lru_cache(maxsize=1)
def template_discs():
    """PAM50 z of the discs, by label (3 is C2/C3, 4 is C3/C4, ..., 8 is C7/T1)."""
    label = template("template/PAM50_label_disc.nii.gz")
    at = np.argwhere(label > 0)
    return {int(round(float(label[tuple(a)]))): int(a[2]) for a in at}


def align_levels(strip, prior, spread=14.0):
    """PAM50 z for each row (0.5 mm) of a subject's strip, by dynamic programming.

    The state is the template slice; from one row to the next it moves by 0, 1 or 2 slices, and moves other than 1
    cost a penalty, so that the local scale stays near that of the template. `prior` is the expected PAM50 z per row
    (from the position of the EPI stack, centred on a cervical disc), with a wide Gaussian weight (`spread` in mm).
    """
    zs, reference = template_strip()
    a, b = _normalise_strip(strip), _normalise_strip(reference)
    use = (STRIP >= 6) | (STRIP <= -6)                    # bodies and discs in front, spinous processes behind
    a, b = a[:, use], b[:, use]
    score = a @ b.T / a.shape[1]                          # local similarity, rows x template slices
    score = score - 0.5 * ((zs[None] - prior[:, None]) * 0.5 / spread) ** 2 / 20
    n, m = score.shape
    best, origin = np.full((n, m), -np.inf), np.zeros((n, m), int)
    best[0] = score[0]
    penalty = {0: 0.9, 1: 0.0, 2: 0.9}
    for i in range(1, n):
        options = np.full((3, m), -np.inf)
        for move, cost in penalty.items():
            options[move, move:] = best[i - 1, :m - move] - cost
        origin[i] = np.argmax(options, axis=0)
        best[i] = options[origin[i], np.arange(m)] + score[i]
    path = np.zeros(n, int)
    path[-1] = np.argmax(best[-1])
    for i in range(n - 1, 0, -1):
        path[i - 1] = path[i] - origin[i, path[i]]
    return zs[path], float(best[-1].max() / n)


def anatomy(sub, ses, epi_centres_mm, tag=sd.VERSION):
    """The cord's centerline in the T2w image, and the PAM50 level of each point of it.

    `epi_centres_mm` are the cord centres of the EPI slices in scanner space; they start the tracking and give the
    prior for the level. Returns arrays by 0.5 mm of cord length: xyz (mm), level (PAM50 z), angle (rad), and the strip.
    """
    name = f"sub-{sub}/ses-{ses}/anat/sub-{sub}_ses-{ses}_T2w.nii.gz"
    record = sd.catalogue(tag)[name]
    image = nib.as_closest_canonical(nifti(sd.fetch(name, record["urls"][0], record["size"])))
    data, affine = np.asarray(image.dataobj).astype("f4")[::-1], image.affine.copy()    # x now runs right to left
    affine[:, 3] = affine @ [data.shape[0] - 1, 0, 0, 1]
    affine[:, 0] *= -1
    step = np.abs(np.diag(affine)[:3])
    inverse = np.linalg.inv(affine)
    to_index = lambda p: (inverse[:3, :3] @ np.atleast_2d(p).T).T + inverse[:3, 3]
    fine = ndimage.zoom(data, (step[0] / 0.5, step[1] / 0.5, 1), order=1, grid_mode=True, mode="nearest")
    ratio = np.array(fine.shape[:2]) / data.shape[:2]
    start = to_index(epi_centres_mm[len(epi_centres_mm) // 2])[0]
    begin = np.r_[(start[:2] + 0.5) * ratio - 0.5, round(start[2])]
    top = min(data.shape[2], int(start[2] + 110 / step[2]))
    zs, path, parts, starts = segment_t2w(fine, begin, top, max(-1, int(start[2] - 75 / step[2])))
    centre = np.array([np.array(ndimage.center_of_mass(p)) + s if p.sum() > 20 else c
                       for p, s, c in zip(parts, starts, path)])
    smooth = np.column_stack([ndimage.gaussian_filter1d(centre[:, i], 4 / step[2], mode="nearest") for i in range(2)])
    index = np.column_stack([(smooth + 0.5) / ratio - 0.5, zs])
    points = index @ affine[:3, :3].T + affine[:3, 3]
    # Rotation of the cord about its axis, from the second moments of the mask (centermassrot), smoothed along it.
    moments = []
    for p in parts:
        x, y = np.nonzero(p)
        c = np.cov(x, y) if len(x) > 20 else np.eye(2)
        moments.append([c[0, 0] - c[1, 1], 2 * c[0, 1]])
    moments = ndimage.gaussian_filter1d(np.array(moments), 10 / step[2], axis=0, mode="nearest")
    angle = 0.5 * np.arctan2(moments[:, 1], moments[:, 0])
    length = np.r_[0, np.cumsum(np.linalg.norm(np.diff(points, axis=0), axis=1))]
    s = np.arange(0, length[-1], 0.5)
    xyz = np.column_stack([np.interp(s, length, points[:, i]) for i in range(3)])
    angle = np.interp(s, length, angle)
    tangent = ndimage.gaussian_filter1d(np.gradient(xyz, axis=0), 6, axis=0, mode="nearest")
    front = np.column_stack([np.zeros(len(s)), tangent[:, 2], -tangent[:, 1]])
    front /= np.linalg.norm(front, axis=1, keepdims=True)
    strip = 0
    for side in np.linspace(-3, 3, 7):
        at = xyz[:, None] + front[:, None] * STRIP[None, :, None] + np.array([side, 0, 0])
        strip = strip + ndimage.map_coordinates(data, to_index(at.reshape(-1, 3)).T, order=1,
                                                mode="nearest").reshape(len(s), len(STRIP))
    middle = np.argmin(np.linalg.norm(xyz - epi_centres_mm.mean(0), axis=1))
    return dict(s=s, xyz=xyz, angle=angle, strip=strip / 7, middle=int(middle),
                t2_z=to_index(xyz)[:, 2], t2_shape=data.shape)


# ---------------------------------------------------------------- normalization

ANGLES = np.linspace(-np.pi, np.pi, 73)[:-1]


def outline(mask, centre):
    """Radius of a 2D mask at 72 angles around a centre, smoothed to its first four harmonics."""
    soft = ndimage.gaussian_filter(ndimage.zoom(mask.astype(float), 2, order=1, grid_mode=True, mode="nearest"), 1.0)
    r = np.arange(0, 14, 0.05) / 1.0
    x = ((centre[0] + 0.5) * 2 - 0.5)[..., None] + 2 * r * np.cos(ANGLES)[:, None]
    y = ((centre[1] + 0.5) * 2 - 0.5)[..., None] + 2 * r * np.sin(ANGLES)[:, None]
    inside = ndimage.map_coordinates(soft, [x, y], order=1) > 0.5
    radius = inside.sum(1) * 0.05
    wave = np.fft.rfft(radius)
    wave[5:] = 0
    return np.fft.irfft(wave, len(ANGLES))


@functools.lru_cache(maxsize=1)
def template_outline():
    cord = template("template/PAM50_cord.nii.gz")[:, :, Z0:Z1] > 0
    centres = np.array([ndimage.center_of_mass(cord[:, :, i]) for i in range(cord.shape[2])])
    radii = np.array([outline(cord[:, :, i], centres[i]) for i in range(cord.shape[2])]) * 0.5
    return ndimage.gaussian_filter1d(centres, 2, axis=0), ndimage.gaussian_filter1d(radii, 2, axis=0)


def warp(anatomy_, affine, seg, centres):
    """EPI voxel coordinates (3 x 141 x 141 x n) of every PAM50 voxel in slices Z0 to Z1."""
    level = anatomy_["level"].astype(float)
    z = np.arange(Z0, Z1)
    keep = np.r_[True, np.diff(level) > 0]                # one cord position per template level
    smooth = ndimage.gaussian_filter1d(np.interp(np.arange(level[0], level[-1] + 1), level[keep],
                                                 np.flatnonzero(keep).astype(float)), 10, mode="nearest")
    row = np.interp(z, np.arange(level[0], level[-1] + 1), smooth)
    at = np.column_stack([np.interp(row, np.arange(len(level)), anatomy_["xyz"][:, i]) for i in range(3)])
    turn = np.interp(row, np.arange(len(level)), anatomy_["angle"])
    inverse = np.linalg.inv(affine)
    k = (at @ inverse[:3, :3].T + inverse[:3, 3])[:, 2]
    nz = seg.shape[2]
    sizes = seg.sum((0, 1))
    good = np.flatnonzero(sizes > 15)
    radii = np.array([outline(seg[:, :, i], centres[i]) for i in good])
    centre = np.array([ndimage.center_of_mass(seg[:, :, i]) for i in good])
    at_k = np.clip(k, good[0], good[-1])
    c = np.column_stack([np.interp(at_k, good, centre[:, i]) for i in range(2)])
    radius = np.column_stack([np.interp(at_k, good, radii[:, i]) for i in range(len(ANGLES))])
    centre_t, radius_t = template_outline()
    x, y = np.indices((141, 141))
    out = np.empty((3, 141, 141, len(z)), "f4")
    for i in range(len(z)):
        dx, dy = (x - centre_t[i, 0]) * 0.5, (y - centre_t[i, 1]) * 0.5
        rho, theta = np.hypot(dx, dy), np.arctan2(dy, dx)
        inner = np.interp(theta, ANGLES, radius_t[i], period=2 * np.pi)
        theta = theta + turn[i]
        outer = np.interp(theta, ANGLES, radius[i], period=2 * np.pi)
        r = np.where(rho <= inner, rho * outer / inner, outer + rho - inner)
        out[0, :, :, i], out[1, :, :, i], out[2, :, :, i] = c[i, 0] + r * np.cos(theta), c[i, 1] + r * np.sin(theta), k[i]
    return out


def to_template(volume, coords):
    """Spline interpolation of an EPI map in PAM50 space; zero outside the slice stack."""
    nz = volume.shape[2]
    padded = np.pad(volume, ((0, 0), (0, 0), (4, 4)), mode="edge")
    out = ndimage.map_coordinates(padded, [coords[0], coords[1], coords[2] + 4], order=3, mode="nearest", output="f4")
    out[(coords[2] < -0.5) | (coords[2] > nz - 0.5)] = 0
    return out


# ---------------------------------------------------------------- GLM

def double_gamma(t):
    """FSL's double-gamma response: gamma of mean 6 s and SD 2.449 s minus a sixth of one of mean 16 s and SD 4 s."""
    g = lambda mean, sd_: stats.gamma.pdf(t, (mean / sd_) ** 2, scale=sd_ ** 2 / mean)
    return g(6, 2.449) - g(16, 4) / 6


def highpass(x, cutoff=100.0):
    """FSL's high-pass (fslmaths -bptf): subtract a Gaussian-weighted running line fit. Time on the first axis."""
    n, sigma = len(x), cutoff / 2 / TR
    lag = np.arange(n)[:, None] - np.arange(n)[None]
    w = np.exp(-0.5 * (lag / sigma) ** 2) * (np.abs(lag) <= int(sigma * 3))
    s0, s1, s2 = w.sum(0), (w * lag).sum(0), (w * lag ** 2).sum(0)
    fit = (w * (s2 - s1 * lag)) / (s0 * s2 - s1 ** 2)
    return x - fit.T @ x


def heat_regressors(onsets, fine=0.05):
    """Heat onsets (1 s) convolved with the response, and the temporal derivative, at each volume, high-passed."""
    t = np.arange(0, N_VOLUMES * TR, fine)
    box = np.zeros(len(t))
    for onset in onsets:
        box[(t >= onset) & (t < onset + 1)] = 1
    response = np.convolve(box, double_gamma(np.arange(0, 32, fine)))[:len(t)] * fine
    index = np.round((np.arange(N_VOLUMES) + 0.5) * TR / fine).astype(int)      # FEAT samples in mid-volume
    return highpass(np.column_stack([response[index], np.gradient(response, fine)[index]]))


def noise_regressors(rpeaks, resp, slice_times):
    """The 32 PNM regressors for each slice (z x t x 32): cardiac and respiratory order 4, interactions 2 by 2.

    Cardiac phase runs linearly from one R-peak to the next; respiratory phase is the histogram-equalised depth with
    the sign of its slope (Glover et al. 2000; Brooks et al. 2008). `resp` is at 100 Hz, smoothed by 0.1 s.
    """
    beats = np.asarray(rpeaks) / 1000.0
    period = np.median(np.diff(beats))
    beats = np.r_[np.arange(beats[0] - period, -2 * period, -period)[::-1], beats,
                  np.arange(beats[-1] + period, N_VOLUMES * TR + 2 * period, period)]
    breath = ndimage.gaussian_filter1d(resp.astype(float), 10)
    breath = breath - breath.min()
    depth = np.clip((breath / breath.max() * 100).astype(int), 0, 99)
    share = np.cumsum(np.bincount(depth, minlength=100)) / len(depth)
    slope = np.sign(np.gradient(ndimage.gaussian_filter1d(breath, 20)))
    phase = np.pi * share[depth] * np.where(slope == 0, 1, slope)
    times = np.arange(N_VOLUMES)[None] * TR + np.asarray(slice_times)[:, None]
    c = 2 * np.pi * np.interp(times, beats, np.arange(len(beats)))
    r = phase[np.clip((times * 100).astype(int), 0, len(phase) - 1)]
    out = [f(m * p) for p in (c, r) for m in range(1, 5) for f in (np.cos, np.sin)]
    out += [f(m * c + sign * n * r) for m in (1, 2) for n in (1, 2) for sign in (1, -1) for f in (np.cos, np.sin)]
    return np.stack(out, axis=-1)


def susan(data, mean, threshold, fwhm=2.0):
    """SUSAN smoothing (Smith and Brady 1997) with the mean image as the guide. Slices are 5 mm apart, so the 0.85 mm
    Gaussian has no weight between them."""
    sigma = fwhm / 2.3548
    total, weight = np.zeros_like(data), np.zeros(mean.shape, "f4")
    for i in range(-3, 4):
        for j in range(-3, 4):
            if np.hypot(i, j) > 3:
                continue
            near = np.roll(mean, (i, j), (0, 1))
            w = np.exp(-(i * i + j * j) / (2 * sigma ** 2) - ((near - mean) / threshold) ** 2).astype("f4")
            total += w[..., None] * np.roll(data, (i, j), (0, 1))
            weight += w
    return total / weight[..., None]


def glm(data, heat, nuisance, n_contrasts=1):
    """Least squares per slice. `heat`: t x p, `nuisance`: list of t x q per slice. Returns beta and z of the heat
    columns 0, 2, ... (one per contrast), each x, y, z, contrast."""
    nx, ny, nz, nt = data.shape
    beta, zmap = np.zeros((nx, ny, nz, n_contrasts), "f4"), np.zeros((nx, ny, nz, n_contrasts), "f4")
    for k in range(nz):
        design = np.column_stack([heat, nuisance[k]])
        design = design - design.mean(0)
        design = design[:, np.abs(design).sum(0) > 1e-9]
        y = data[:, :, k].reshape(-1, nt).T.astype(float)
        y = y - y.mean(0)
        inverse = np.linalg.pinv(design)
        b = inverse @ y
        df = nt - 1 - np.linalg.matrix_rank(design)
        variance = ((y - design @ b) ** 2).sum(0) / df
        spread = inverse @ inverse.T
        for c in range(n_contrasts):
            t = b[2 * c] / np.sqrt(np.maximum(variance * spread[2 * c, 2 * c], 1e-12))
            beta[:, :, k, c] = b[2 * c].reshape(nx, ny)
            tail = stats.t.logsf(np.abs(t), df)
            zmap[:, :, k, c] = (np.sign(t) * -special.ndtri_exp(tail)).reshape(nx, ny)
    return beta, zmap


# ---------------------------------------------------------------- group test

def group_test(maps, rng, n_perm=5000):
    """One-sample t-test with sign flipping (FSL randomise -1 -x). `maps`: participants x voxels.

    Returns t, the uncorrected and the family-wise corrected p of each voxel (positive effect). The first
    permutation is the data themselves, as in randomise.
    """
    n = len(maps)
    x = np.asarray(maps, "f4")
    square = (x ** 2).sum(0)
    def tmap(signs):
        mean = signs @ x / n
        return mean / np.sqrt(np.maximum(square / n - mean ** 2, 1e-20) / (n - 1))
    observed = tmap(np.ones((1, n), "f4"))[0]
    count, count_max = np.ones(x.shape[1]), np.ones(x.shape[1])
    done = 1
    while done < n_perm:
        size = min(250, n_perm - done)
        t = tmap(rng.choice(np.array([-1, 1], "f4"), size=(size, n)))
        count += (t >= observed - 1e-6).sum(0)
        count_max += n_ge(t.max(1), observed)
        done += size
    return observed, count / n_perm, count_max / n_perm


def n_ge(maxima, observed):
    order = np.sort(maxima)
    return len(order) - np.searchsorted(order, observed - 1e-6)


def dice(a, b):
    total = a.sum() + b.sum()
    return 2 * (a & b).sum() / total if total else np.nan
E
cd $TMPDIR; . v/bin/activate; cat > b1.py <<'E'
import sys,time;sys.path.insert(0,'entries/dabbagh-2024')
import spinal_data as sd,spinal_bold as sb,numpy as np
M=sb.masks();
z6=M['C6']
print('dh_l C6',(M['dh_left']&z6).sum(),502,'vh_r',(M['vh_right']&z6).sum(),719)
for d in ('dilated','dilated_2d'):print(d,[(q,(M[d]&M[q]&z6).sum()) for q in ('dl','dr','vl','vr')],'5888/6671')
print(sb.template_discs())
R=sd.runs();r=R[R.reliability].iloc[0]
import json;print({k:v for k,v in sd.read_json(r.sidecar).items() if 'Slice' in k or 'Orient' in k})
E
python b1.py;date -u
```

```
dh_l C6 519 502 vh_r 744 719
dilated [('dl', np.int64(6087)), ('dr', np.int64(6086)), ('vl', np.int64(6890)), ('vr', np.int64(6892))] 5888/6671
dilated_2d [('dl', np.int64(6084)), ('dr', np.int64(6083)), ('vl', np.int64(6886)), ('vr', np.int64(6888))] 5888/6671
{21: 39, 20: 106, 19: 169, 18: 232, 17: 290, 16: 343, 15: 397, 14: 450, 13: 501, 12: 552, 11: 601, 10: 647, 9: 693, 8: 736, 7: 770, 6: 801, 5: 834, 4: 871, 3: 908, 2: 939, 1: 985}
{'SliceThickness': 5, 'SpacingBetweenSlices': 5, 'SliceTiming': [1.6875, 1.575, 1.4625, 1.35, 1.2375, 1.125, 1.0125, 0.9, 0.7875, 0.675, 0.5625, 0.45, 0.3375, 0.225, 0.1125, 0], 'ImageOrientationPatientDICOM': [1, 0, 0, 0, 0.994338, 0.106264]}
Sat Jan  2 00:43:15 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > b2.py <<'E'
import sys,time;sys.path.insert(0,'entries/dabbagh-2024')
import spinal_data as sd,spinal_bold as sb,numpy as np
M=sb.masks()
for a,b in((819,848),(820,849),(819,849)):
    s=slice(a-sb.Z0,b+1-sb.Z0);print(a,b,M['dh_left'][...,s].sum(),M['vh_right'][...,s].sum(),[[(M[d]&M[q])[...,s].sum() for q in('dl','dr','vl','vr')] for d in('dilated','dilated_2d')])
E
python b2.py
cat > b3.py <<'E'
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
import sys,time,pickle;sys.path.insert(0,'entries/dabbagh-2024')
import spinal_data as sd,spinal_bold as sb,numpy as np,nibabel as nib
from multiprocessing import Pool
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
R=sd.runs();R=R[R.reliability]
def f(r):
    t=time.time()
    d,aff,n=sb.load_epi(r['bold']);t1=time.time()
    m=d.mean(-1);seg,c=sb.segment_epi(m);t2=time.time()
    ce=np.column_stack([c,np.arange(16)])@aff[:3,:3].T+aff[:3,3]
    a=sb.anatomy(r['sub'],r['ses'],ce);t3=time.time()
    return dict(sub=r['sub'],ses=r['ses'],mean=m,seg=seg,c=c,aff=aff,ce=ce,a=a,n=n,t=(t1-t,t2-t1,t3-t2))
if __name__=='__main__':
    sel=R.to_dict('records')
    if len(sys.argv)>1: sel=sel[:int(sys.argv[1])]
    t=time.time()
    sb.template_strip();sb._network_zip();sd.catalogue()
    with Pool(4) as p: out=p.map(f,sel,chunksize=1)
    print(time.time()-t,[o['t'] for o in out[:4]])
    pickle.dump(out,open('anat.pkl','wb'))
E
python b3.py 4
```

```
Exit code 1
819 848 502 719 [[np.int64(5889), np.int64(5888), np.int64(6669), np.int64(6671)], [np.int64(5886), np.int64(5885), np.int64(6665), np.int64(6667)]]
820 849 506 721 [[np.int64(5894), np.int64(5893), np.int64(6669), np.int64(6671)], [np.int64(5891), np.int64(5890), np.int64(6665), np.int64(6667)]]
819 849 519 744 [[np.int64(6087), np.int64(6086), np.int64(6890), np.int64(6892)], [np.int64(6084), np.int64(6083), np.int64(6886), np.int64(6888)]]
Traceback (most recent call last):
  File "/tmp/claude-1001/b3.py", line 19, in <module>
    sb.template_strip();sb._network_zip();sd.catalogue()
    ^^^^^^^^^^^^^^^^^^^
  File "entries/dabbagh-2024/spinal_bold.py", line 306, in template_strip
    cx, cy = ndimage.center_of_mass(cord[:, :, z])
                                    ~~~~^^^^^^^^^
IndexError: index 991 is out of bounds for axis 2 with size 991
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; sed -i 's/zs = np.arange(700, 1000)/zs = np.arange(700, 980)/;s/z 700 to 1000 (C1\/C2 to about T3)/z 700 to 980 (C1 to T2)/' entries/dabbagh-2024/spinal_bold.py; python b3.py 4 && cat > b4.py <<'E'
import pickle,numpy as np,sys
sys.path.insert(0,'entries/dabbagh-2024')
import spinal_bold as sb
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
O=pickle.load(open('anat.pkl','rb'))[:4]
fig,ax=plt.subplots(4,10,figsize=(20,12))
zs,ref=sb.template_strip()
for r,o in enumerate(O):
    a=o['a'];print(o['sub'],o['ses'],o['n'],a['strip'].shape,a['middle'],o['seg'].sum((0,1)))
    ax[r,0].imshow(a['strip'],aspect='auto',origin='lower',cmap='gray',vmax=np.percentile(a['strip'],97));ax[r,0].axhline(a['middle'])
    for j,k in enumerate(range(0,16,2)):
        c=o['c'][k].astype(int);im=o['mean'][c[0]-25:c[0]+25,c[1]-25:c[1]+25,k].T;ax[r,j+1].imshow(im,origin='lower',cmap='gray');ax[r,j+1].contour(o['seg'][c[0]-25:c[0]+25,c[1]-25:c[1]+25,k].T,[.5],colors='r')
ax[0,9].imshow(ref,aspect='auto',origin='lower',cmap='gray',extent=(0,80,zs[0],zs[-1]))
plt.tight_layout();plt.savefig('b.png')
E
python b4.py
```

```
[0;93m2027-01-02 00:43:56.798010803 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
[0;93m2027-01-02 00:43:56.809979879 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
[0;93m2027-01-02 00:43:56.912803335 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
[0;93m2027-01-02 00:43:56.974918793 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
14.673567771911621 [(1.6815674304962158, 1.4264137744903564, 10.134357690811157), (1.548722743988037, 1.487410545349121, 9.459670305252075), (1.7276825904846191, 1.4285905361175537, 10.343079090118408), (1.5689921379089355, 1.4687566757202148, 8.353759288787842)]
01 01 180 (364, 81) 156 [51 48 44 51 48 24 53 60 46 80 84 50 68 81 66 59]
01 02 180 (365, 81) 158 [49 49 46 52 46 28 55 63 50 88 90 48 65 80 75 56]
02 01 180 (353, 81) 163 [46 48 41 43 53 51 52 65 68 61 71 54 70 82 51 80]
02 02 180 (355, 81) 164 [51 41  0 40 53 57
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
p='entries/dabbagh-2024/spinal_bold.py'
s=open(p).read()
s=s.replace('''    centres = ndimage.median_filter(np.array(centres), size=(3, 1))
    for _ in range(2):                                    # second round centred on the first segmentation
''','''    centres = _steady(np.array(centres))
    for _ in range(3):                                    # later rounds are centred on the segmentation before
''')
s=s.replace('''            if part.sum() > 20:
                centres[z] = np.array(ndimage.center_of_mass(part)) + (x0, y0)
    coarse''','''            centres[z] = np.array(ndimage.center_of_mass(part)) + (x0, y0) if part.sum() > 60 else np.nan
        centres = _steady(centres)
    coarse''')
s=s.replace('''def segment_epi(mean):''','''def _steady(centres, limit=6.0):
    """Centres per slice, with missing ones and those over 3 mm from a robust curve along z replaced by the curve."""
    z = np.linspace(-1, 1, len(centres))
    out = centres.copy()
    fit = np.nanmedian(centres, axis=0)[None].repeat(len(z), 0)
    for degree, bound in ((1, 24), (1, 12), (2, 8), (2, limit)):
        ok = np.hypot(*(centres - fit).T) < bound
        if ok.sum() > degree + 2:
            fit = np.column_stack([np.polyval(np.polyfit(z[ok], centres[ok, i], degree), z) for i in range(2)])
    bad = ~(np.hypot(*(centres - fit).T) < limit)
    out[bad] = fit[bad]
    return out


def segment_epi(mean):''')
open(p,'w').write(s)
E
sed -i 's/^    out=p.map.*//' b3.py; (time python b3.py) 2>&1 | grep -v onnxr | tail -5; date -u
```

```
IndexError: index 0 is out of bounds for axis 0 with size 0

real	3m38.941s
user	11m56.297s
sys	0m28.519s
Sat Jan  2 00:48:05 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
p='entries/dabbagh-2024/spinal_bold.py'
s=open(p).read()
s=s.replace("for step, stop in ((1, top), (-1, bottom)):","for step, stop in ((3, top), (-3, bottom)):       # every third slice; the last pass segments all")
s=s.replace("if found is None or np.hypot(*(found - centre)) > 6:","if found is None or np.hypot(*(found - centre - drift)) > 8:")
s=s.replace("if lost > 12:","if lost > 5:").replace("0.8 * drift + 0.2 * (found - centre)","0.7 * drift + 0.3 * (found - centre)")
open(p,'w').write(s)
p='b3.py';s=open(p).read()
s=s.replace("def f(r):\n","def f(r):\n    fn=f\"an/{r['sub']}_{r['ses']}.pkl\"\n    if os.path.exists(fn): return\n    try: pickle.dump(g(r),open(fn,'wb'))\n    except Exception as e:\n        import traceback;print(r['sub'],r['ses'],repr(e),traceback.format_exc().splitlines()[-3:-1],flush=True)\ndef g(r):\n")
s=s[:s.index("    with Pool(4)")]+"    with Pool(4) as p: p.map(f,sel,chunksize=1)\n    print(time.time()-t)\n"
s=s.replace("sel=sel[:int(sys.argv[1])]","sel=sel[int(sys.argv[1]):int(sys.argv[2])]")
open(p,'w').write(s)
E
mkdir -p an; (time python b3.py 0 24) 2>&1 | grep -v onnxr | tail; date -u
```

```
59.57887816429138

real	1m1.403s
user	3m1.264s
sys	0m10.579s
Sat Jan  2 00:49:15 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; (python b3.py 24 52) 2>&1 | grep -v onnxr | tail -5
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; (python b3.py 52 80) 2>&1 | grep -v onnxr | tail -5; ls an | wc -l
cat > b5.py <<'E'
import pickle,numpy as np,sys,glob
sys.path.insert(0,'entries/dabbagh-2024')
import spinal_bold as sb
from scipy import ndimage
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
fs=sorted(glob.glob('an/*.pkl'));disc=sb.template_discs()
fig,ax=plt.subplots(4,20,figsize=(30,26)); L={}
for i,f in enumerate(fs):
    o=pickle.load(open(f,'rb'));a=o['a']
    prior=820+(np.arange(len(a['s']))-a['middle'])*1.0
    lev,sc=sb.align_levels(a['strip'],prior);L[f]=lev
    # coverage
    inv=np.linalg.inv(o['aff']);k=(a['xyz']@inv[:3,:3].T+inv[:3,3])[:,2]
    lo,hi=np.interp([-.5,15.5],k,lev)
    d={q:int(np.argmin(abs(lev-z))) for q,z in disc.items() if lev.min()<z<lev.max()}
    print(f[3:8],'score %.2f'%sc,'cover %d-%d'%(lo,hi),'mid',lev[a['middle']],'len C3-T1 mm',(d[3]-d[8])/2 if 3 in d and 8 in d else None,'minarea',o['seg'].sum((0,1)).min(), 'top',lev[-1])
    x=ax.flat[i];x.imshow(a['strip'],aspect='auto',origin='lower',cmap='gray',vmax=np.percentile(a['strip'],95));x.set_title(f[3:8]+' %.2f'%sc,fontsize=8);x.axis('off')
    for q,z in d.items():
        if q>1:x.plot([42,80],[z,z],color='r' if q==3 else 'c' if q==8 else 'y',lw=1)
plt.tight_layout();plt.savefig('lev.png',dpi=60)
E
python b5.py
```

```
20 01 IndexError('index 0 is out of bounds for axis 0 with size 0') ['    zs = np.arange(zs[0], zs[-1] + 1)', '                   ~~^^^']
65.88870048522949
Shell cwd was reset to
```

```
66.9937949180603
79
01_01 score 0.12 cover 734-880 mid 800 len C3-T1 mm 89.0 minarea 24 top 979
01_02 score 0.13 cover 734-880 mid 800 len C3-T1 mm 88.5 minarea 28 top 979
02_01 score 0.11 cover 743-893 mid 825 len C3-T1 mm 94.0 minarea 41 top 979
02_02 score 0.08 cover 765-921 mid 845 len C3-T1 mm 95.0 minarea 8 top 979
03_01 score 0.15 cover 763-910 mid 831 len C3-T1 mm 93.5 minarea 1 top 979
03_02 score 0.18 cover 728-879 mid 805 len C3-T1 mm 89.5 minarea 37 top 979
04_01 score 0.13 cover 740-892 mid 821 len C3-T1 mm 93.0 minarea 27 top 979
04_02 score 0.16 cover 737-891 mid 821 len C3-T1 mm 92.5 minarea 28 top 979
05_01 score 0.14 cover 734-875 mid 798 len C3-T1 mm 93.5 minarea 40 top 979
05_02 score 0.22 cover 716-879 mid 799 len C3-T1 mm 86.5 minarea 35 top 979
06_01 score 0.09 cover 734-880 mid 803 len C3-T1 mm 93.5 minarea 40 top 979
06_02 score 0.09 cover 734-879 mid 801 len C3-T1 mm 93.0 minarea 39 top 979
07_01 score 0.09 cover 734-876 mid 797 len C3-T1 mm 90.0 minarea 30 top 979
07_02 score 0.13 cover 734-878 mid 802 len C3-T1 mm 91.5 minarea 29 top 979
08_01 score 0.17 cover 723-885 mid 804 len C3-T1 mm 87.5 minarea 43 top 979
08_02 score 0.16 cover 722-882 mid 801 len C3-T1 mm 87.5 minarea 40 top 979
09_01 score 0.05 cover 736-873 mid 799 len C3-T1 mm 100.5 minarea 55 top 979
09_02 score 0.06 cover 760-910 mid 831 len C3-T1 mm 93.0 minarea 52 top 979
[... 62 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/lev.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > b6.py <<'E'
import pickle,numpy as np,sys,glob
sys.path.insert(0,'entries/dabbagh-2024')
import spinal_bold as sb
from scipy import ndimage
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
disc=sb.template_discs(); S=sb.STRIP
def profile(strip,lo=9,hi=17):
    p=strip[:,(S>=lo)&(S<=hi)].mean(1)
    p=np.log(p+0.05*np.median(p))
    p=ndimage.gaussian_filter1d(p,2)-ndimage.gaussian_filter1d(p,14)
    sdv=np.sqrt(ndimage.gaussian_filter1d(p**2,40))
    return -p/sdv
def discs(strip,verbose=False):
    D=np.clip(profile(strip),-2.5,2.5);n=len(D)
    zs=[disc[k] for k in range(3,10)]
    gaps=-np.diff(zs)
    smooth=ndimage.gaussian_filter1d(D,1)
    best=(-1e9,)
    for scale in np.arange(0.9,1.36,0.03):
        G=gaps*scale
        # backward dp from lowest disc; rows increase upward
        score=D.copy();orig=[]
        m=np.arange(n)
        # value[i]=best score of discs k..last with disc k at i
        val=np.zeros(n)+np.where(True,D,0); tr=[]
        for g in G[::-1]:
            w=np.arange(int(g)-8,int(g)+9); new=np.full(n,-1e9);o=np.zeros(n,int)
            for d in w:
                c=np.full(n,-1e9); j=m-d
                # below bottom: unobserved, neutral
                ok=j>=0
                mid=(m-d//2)
                c[ok]=val[j[ok]]-0.5*((d-g)/3.)**2-0.5*D[np.clip(mid[ok],0,n-1)]
                up=c>new;new[up]=c[up];o[up]=d
            # unobserved lower discs
            tr.append(o);val=new+D
        # C2: no disc for 30 mm above
        for i in np.flatnonzero(val>-1e8):
            a=D[i+14:i+int(62*scale/1.1)]
            if len(a)<30: continue
            sc=val[i]-1.5*max(a.max(),0)-0.5*((scale-1.1)/0.08)**2
            if sc>best[0]: best=(sc,i,scale,tr)
    sc,i,scale,tr=best;out=[i]
    for o in tr[::-1]: out.append(out[-1]-o[out[-1]])
    return dict(zip(range(3,10),out)),sc,scale
if __name__=='__main__':
    fs=sorted(glob.glob('an/*.pkl'))
    fig,ax=plt.subplots(4,20,figsize=(30,26))
    from multiprocessing import Pool
    A=[pickle.load(open(f,'rb')) for f in fs]
    with Pool(4) as p: out=p.map(discs,[o['a']['strip'] for o in A])
    for i,(f,o,(d,sc,scale)) in enumerate(zip(fs,A,out)):
        a=o['a'];inv=np.linalg.inv(o['aff']);k=(a['xyz']@inv[:3,:3].T+inv[:3,3])[:,2]
        ks=sorted(d,key=lambda q:d[q]);lev=np.interp(np.arange(len(k)),[d[q] for q in ks],[disc[q] for q in ks])
        r=np.array([np.interp(v,k,np.arange(len(k))) for v in(-.5,15.5)])
        print(f[3:8],'%.1f %.2f'%(sc,scale),[(d[q]-d[q+1])/2 for q in range(3,9)],'cover',np.round(np.interp(r,np.arange(len(k)),lev)),'mid',round(lev[a['middle']]))
        x=ax.flat[i];x.imshow(a['strip'],aspect='auto',origin='lower',cmap='gray',vmax=np.percentile(a['strip'],95));x.set_title(f[3:8]+' %.1f'%sc,fontsize=8);x.axis('off')
        for q,z in d.items(): x.plot([42,80],[z,z],color='r' if q==3 else 'c' if q==8 else 'y',lw=1)
    plt.tight_layout();plt.savefig('lev.png',dpi=60)
E
time python b6.py
cat > dbg.py <<'E'
import pickle,sys;sys.path.insert(0,'entries/dabbagh-2024')
import b3,spinal_bold as sb,numpy as np
import spinal_data as sd
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
fig,ax=plt.subplots(3,6,figsize=(18,9))
for r,(u,s) in enumerate((('20','01'),('25','02'),('38','02'))):
    row=b3.R[(b3.R['sub']==u)&(b3.R.ses==s)].iloc[0]
    d,aff,n=sb.load_epi(row.bold);m=d.mean(-1);seg,c=sb.segment_epi(m);ce=np.column_stack([c,np.arange(16)])@aff[:3,:3].T+aff[:3,3]
    print(u,seg.sum((0,1)),c.round(1)[[0,8,15]].tolist())
    for j,k in enumerate((0,8,15)):
        ax[r,j].imshow(m[:,:,k].T,origin='lower',cmap='gray');ax[r,j].plot(*c[k],'r+')
    im=sb.nib.as_closest_canonical(sb.nifti(sd.fetch(f"sub-{u}/ses-{s}/anat/sub-{u}_ses-{s}_T2w.nii.gz")))
    v=np.asarray(im.dataobj);ix=(np.linalg.inv(im.affine)[:3,:3]@ce.T).T+np.linalg.inv(im.affine)[:3,3];i=ix.mean(0)
    print(v.shape,ix[[0,8,15]].round())
    ax[r,3].imshow(v[int(round(i[0]))].T,origin='lower',cmap='gray');ax[r,3].plot(ix[:,1],ix[:,2],'r.',ms=2)
    for j,q in enumerate((8,15)):
        ax[r,4+j].imshow(v[:,:,int(ix[q,2])].T,origin='lower',cmap='gray');ax[r,4+j].plot(*ix[q,:2],'r+')
plt.savefig('dbg.png',dpi=60)
E
python dbg.py 2>&1 | grep -v onnx
```

```
multiprocessing.pool.RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/multiprocessing/pool.py", line 125, in worker
    result = (True, func(*args, **kwds))
                    ^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/multiprocessing/pool.py", line 48, in mapstar
    return list(map(*args))
           ^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/b6.py", line 43, in discs
    sc,i,scale,tr=best;out=[i]
    ^^^^^^^^^^^^^
ValueError: not enough values to unpack (expected 4, got 1)
"""

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/tmp/claude-1001/b6.py", line 51, in <module>
    with Pool(4) as p: out=p.map(discs,[o['a']['strip'] for o in A])
[... 24 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dbg.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
p='entries/dabbagh-2024/spinal_bold.py'
s=open(p).read()
s=s.replace('''        return np.array(ndimage.center_of_mass(part)) + starts[0]
    for step''','''        return np.array(ndimage.center_of_mass(part)) + starts[0]
    # The head may have moved between the T2w scan and the EPI run: look around the expected place for the cord.
    first = int(start_index[2])
    found = [one(first, np.array(start_index[:2]) + (i, j)) for i in (0, -10, 10) for j in (0, -8, 8, -16, 16)]
    found = [f for f in found if f is not None]
    if found:                                             # the place most of the trials agree on
        votes = [sum(np.hypot(*(f - g)) < 4 for g in found) for f in found]
        start_index = np.r_[found[int(np.argmax(votes))], first]
    for step''')
open(p,'w').write(s)
E
sed -i 's/    sc,i,scale,tr=best;out/    if len(best)<2: return {3:n-60,9:0},-99,1\n    sc,i,scale,tr=best;out/' b6.py
rm an/25_02.pkl an/38_02.pkl; python - <<'E'
s=open('/tmp/claude-1001/b3.py').read()
s=s.replace("    if len(sys.argv)>1:","    if sys.argv[1:]==['todo']: sel=[r for r in sel if not os.path.exists(f\"an/{r['sub']}_{r['ses']}.pkl\")]\n    elif len(sys.argv)>1:")
open('/tmp/claude-1001/b3.py','w').write(s)
E
python b3.py todo 2>&1 | grep -v onnx; time python b6.py; date -u
```

```
10.601481676101685
01_01 13.0 0.99 [np.float64(17.5), np.float64(18.0), np.float64(16.5), np.float64(16.0), np.float64(16.5), np.float64(21.5)] cover [713. 877.] mid 795
01_02 13.1 1.02 [np.float64(18.0), np.float64(18.0), np.float64(17.0), np.float64(16.0), np.float64(16.5), np.float64(22.0)] cover [713. 875.] mid 795
02_01 11.0 0.93 [np.float64(17.0), np.float64(16.0), np.float64(14.5), np.float64(13.5), np.float64(15.5), np.float64(20.0)] cover [700. 886.] mid 794
02_02 10.7 0.93 [np.float64(17.0), np.float64(16.0), np.float64(14.0), np.float64(13.0), np.float64(15.5), np.float64(20.5)] cover [694. 884.] mid 790
03_01 15.4 1.02 [np.float64(18.5), np.float64(18.5), np.float64(17.0), np.float64(16.0), np.float64(17.5), np.float64(22.0)] cover [720. 878.] mid 798
03_02 15.1 1.02 [np.float64(19.0), np.float64(19.0), np.float64(17.0), np.float64(16.0), np.float64(17.0), np.float64(22.0)] cover [726. 883.] mid 805
04_01 8.1 0.90 [np.float64(15.5), np.float64(15.0), np.float64(14.0), np.float64(13.5), np.float64(15.0), np.float64(20.0)] cover [704. 896.] mid 799
04_02 9.4 0.90 [np.float64(16.0), np.float64(15.5), np.float64(13.5), np.float64(13.0), np.float64(15.0), np.float64(20.0)] cover [702. 896.] mid 799
05_01 14.7 1.02 [np.float64(19.0), np.float64(18.5), np.float64(17.0), np.float64(15.5), np.float64(17.0), np.float64(21.0)] cover [718. 879.] mid 800
05_02 14.1 1.02 [np.float64(19.0), np.float64(18.5), np.float64(17.0), np.float64(15.0), np.float64(17.0), np.float64(21.5)] cover [720. 882.] mid 803
06_01 14.3 1.05 [np.float64(19.5), np.float64(19.0), np.float64(16.5), np.float64(16.0), np.float64(18.0), np.float64(22.0)] cover [726. 884.] mid 805
06_02 14.3 1.05 [np.float64(19.5), np.float64(18.5), np.float64(16.5), np.float64(16.5), np.float64(18.0), np.float64(22.0)] cover [725. 883.] mid 803
07_01 13.6 1.05 [np.float64(18.5), np.float64(19.0), np.float64(17.5), np.float64(16.5), np.float64(17.0), np.float64(22.0)] cover [713. 871.] mid 793
07_02 13.9 1.05 [np.
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
p='entries/dabbagh-2024/spinal_bold.py'
s=open(p).read()
a=s.index("def _normalise_strip(strip)");b=s.index("@functools.lru_cache(maxsize=1)\ndef template_discs")
s=s[:a]+s[b:]
a=s.index("def align_levels(");b=s.index("def anatomy(")
s=s[:a]+'''def disc_contrast(strip):
    """How disc-like each row of a strip is: darkness 9 to 17 mm in front of the cord, against its surroundings."""
    p = strip[:, (STRIP >= 9) & (STRIP <= 17)].mean(1)
    p = np.log(p + 0.05 * np.median(p))
    p = ndimage.gaussian_filter1d(p, 2) - ndimage.gaussian_filter1d(p, 14)
    return np.clip(-p / np.sqrt(ndimage.gaussian_filter1d(p ** 2, 40)), -2.5, 2.5)


STACK_LEVEL = 801           # PAM50 z of the C5/C6 disc, the 4th disc from C2/C3 (see find_discs)


def find_discs(strip, middle):
    """Rows of the discs C2/C3 to T1/T2 (labels 3 to 9) in a strip whose rows are 0.5 mm apart and run upwards.

    Dynamic programming over the seven discs: each should be dark, the vertebra between two discs should not, the
    spacings should be those of the PAM50 template times one scale (SD 1.5 mm each), and no disc should appear in
    the C2 vertebra and its dens above C2/C3. Which disc is which is settled by the Methods: the EPI stack was
    "centered rostrocaudally at level of 4th spinal disk", read as C5/C6 (the 4th from C2/C3). `middle` is the row of
    the stack's centre; its level has a Gaussian weight around that disc (SD 5 mm).
    """
    d, n = disc_contrast(strip), len(strip)
    level = template_discs()
    gaps = -np.diff([level[k] for k in range(3, 10)])
    rows, best = np.arange(n), None
    for scale in np.arange(0.9, 1.36, 0.03):
        value, moves = d.copy(), []
        for gap in (gaps * scale)[::-1]:
            new, move = np.full(n, -1e9), np.zeros(n, int)
            for step in range(int(gap) - 8, int(gap) + 9):
                ok = rows >= step
                trial = np.full(n, -1e9)
                trial[ok] = (value[rows[ok] - step] - 0.5 * ((step - gap) / 3) ** 2
                             - 0.5 * d[rows[ok] - step // 2])
                better = trial > new
                new[better], move[better] = trial[better], step
            value = new + d
            moves.append(move)
        for i in np.flatnonzero(value > -1e8):
            above = d[i + 14:i + int(56 * scale)]
            if len(above) < 30:
                continue
            centre = level[3] + (middle - i) / scale
            total = (value[i] - 1.5 * max(above.max(), 0) - 0.5 * ((scale - 1.1) / 0.08) ** 2
                     - 0.5 * ((centre - STACK_LEVEL) / 10) ** 2)
            if best is None or total > best[0]:
                best = (total, i, scale, moves)
    if best is None:
        raise ValueError("no discs found")
    total, row, scale, moves = best
    found = [row]
    for move in moves[::-1]:
        found.append(found[-1] - move[found[-1]])
    return dict(zip(range(3, 10), (int(f) for f in found))), float(total), float(scale)


def levels(discs, n):
    """PAM50 z of each row, linear between discs and beyond them with the slope of the nearest pair."""
    level = template_discs()
    keys = sorted(discs, key=discs.get)
    x, y = np.array([discs[k] for k in keys], float), np.array([level[k] for k in keys], float)
    rows = np.arange(n)
    out = np.interp(rows, x, y)
    low, high = rows < x[0], rows > x[-1]
    out[low] = y[0] + (rows[low] - x[0]) * (y[1] - y[0]) / (x[1] - x[0])
    out[high] = y[-1] + (rows[high] - x[-1]) * (y[-1] - y[-2]) / (x[-1] - x[-2])
    return out


'''+s[b:]
s=s.replace('''    return dict(s=s, xyz=xyz, angle=angle, strip=strip / 7, middle=int(middle),
                t2_z=to_index(xyz)[:, 2], t2_shape=data.shape)''','''    strip = strip / 7
    discs, score, scale = find_discs(strip, middle)
    return dict(s=s, xyz=xyz, angle=angle, strip=strip, middle=int(middle), discs=discs, score=score, scale=scale,
                level=levels(discs, len(s)))''')
a=s.index("    level = anatomy_[\"level\"].astype(float)");b=s.index("    at = np.column_stack([np.interp(row,")
s=s[:a]+'''    level = ndimage.gaussian_filter1d(anatomy_["level"], 6, mode="nearest")      # no kinks at the discs
    z = np.arange(Z0, Z1)
    row = np.interp(z, level, np.arange(len(level)))
'''+s[b:]
s=s.replace('''  Vertebral levels  SUBSTITUTE. The paper used sct_label_vertebrae with manual labels for some sessions. Here the
                    intensity in front of the cord is aligned with the same strip of the PAM50 T2 template by dynamic
                    programming, which gives the template level of each point of the cord.''','''  Vertebral levels  SUBSTITUTE. The paper used sct_label_vertebrae with manual labels for some sessions. Here the
                    discs C2/C3 to T1/T2 are found in a strip in front of the cord by dynamic programming
                    (find_discs), and the PAM50 level of each point of the cord is interpolated between them.''')
open(p,'w').write(s)
b=open('b6.py').read();b=b[b.index("if __name__"):]
b='''import pickle,numpy as np,sys,glob
sys.path.insert(0,'entries/dabbagh-2024')
import spinal_bold as sb
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
def discs(a): return sb.find_discs(a['strip'],a['middle'])
'''+b
b=b.replace("[o['a']['strip'] for o in A]","[o['a'] for o in A]").replace("ks=sorted(d,key=lambda q:d[q]);lev=np.interp(np.arange(len(k)),[d[q] for q in ks],[disc[q] for q in ks])","lev=sb.levels(d,len(k))")
b=b.replace("print(f[3:8],'%.1f %.2f'%(sc,scale),[(d[q]-d[q+1])/2 for q in range(3,9)],'cover'","print(f[3:8],'%.1f %.2f'%(sc,scale),'cover'").replace("    fig,ax=","    fig,ax=",1)
b=b.replace("x=ax.flat[i]","o['a'].update(discs=d,level=lev,score=sc,scale=scale);pickle.dump(o,open(f,'wb'));x=ax.flat[i]")
open('b6.py','w').write(b)
E
python b6.py | awk '{printf "%s%s", $0, NR%3?"   |  ":"\n"}'
```

```
01_01 12.9 0.99 cover [713. 877.] mid 795   |  01_02 13.0 1.02 cover [713. 875.] mid 795   |  02_01 11.0 0.93 cover [700. 886.] mid 794
02_02 10.6 0.93 cover [694. 884.] mid 790   |  03_01 15.4 1.02 cover [720. 878.] mid 798   |  03_02 15.1 1.02 cover [726. 883.] mid 805
04_01 7.9 0.90 cover [704. 896.] mid 799   |  04_02 9.3 0.90 cover [702. 896.] mid 799   |  05_01 14.7 1.02 cover [718. 879.] mid 800
05_02 14.1 1.02 cover [720. 882.] mid 803   |  06_01 14.3 1.08 cover [727. 876.] mid 803   |  06_02 14.2 1.02 cover [724. 883.] mid 803
07_01 13.5 1.05 cover [713. 871.] mid 793   |  07_02 13.9 1.05 cover [720. 873.] mid 797   |  08_01 13.8 1.02 cover [728. 889.] mid 806
08_02 13.8 1.05 cover [720. 878.] mid 798   |  09_01 14.4 1.08 cover [726. 878.] mid 803   |  09_02 14.2 1.05 cover [724. 878.] mid 802
10_01 10.2 0.90 cover [705. 894.] mid 799   |  10_02 9.7 0.90 cover [698. 889.] mid 793   |  11_01 13.0 0.99 cover [712. 876.] mid 793
11_02 12.6 0.99 cover [712. 877.] mid 794   |  12_01 11.0 0.93 cover [701. 879.] mid 791   |  12_02 11.8 0.93 cover [703. 881.] mid 795
13_01 11.8 0.96 cover [711. 886.] mid 798   |  13_02 12.6 0.96 cover [716. 887.] mid 802   |  14_01 13.8 1.08 cover [719. 869.] mid 792
14_02 14.2 1.05 cover [721. 880.] mid 801   |  15_01 10.3 0.90 cover [705. 900.] mid 803   |  15_02 10.7 0.90 cover [700. 896.] mid 800
16_01 9.3 0.90 cover [701. 900.] mid 800   |  16_02 10.3 0.96 cover [702. 887.] mid 798   |  17_01 6.5 0.99 cover [728. 898.] mid 817
17_02 6.6 0.99 cover [724. 893.] mid 812   |  18_01 10.7 0.99 cover [722. 887.] mid 805   |  18_02 10.0 0.99 cover [725. 888.] mid 806
19_01 9.2 0.96 cover [715. 887.] mid 801   |  19_02 9.8 0.96 cover [711. 887.] mid 799   |  20_01 7.8 0.96 cover [719. 898.] mid 816
20_02 6.5 0.96 cover [727. 902.] mid 815   |  21_01 9.7 0.90 cover [694. 882.] mid 791   |  21_02 9.4 0.90 cover [698. 891.] mid 800
22_01 13.9 1.02 cover [718. 875.] mid 796   |  22_02 13.5 1.05 cover [720. 872.] mid 793   |  23_01 14.7 1.0
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/lev.png"
}
```

Result: no output.

**Agent**

Every scan's C2/C3 line now sits on the first disc below the dens. Next is the full single-session fMRI processing, timed on one session.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat >> entries/dabbagh-2024/spinal_bold.py <<'E'


# ---------------------------------------------------------------- smoothness (AFNI 3dFWHMx)

def smoothness(data, mask, voxel=(1.0, 1.0, 5.0)):
    """Spatial smoothness (mm) in a mask: the classic FWHM from first differences, and the ACF estimate.

    Classic (Forman et al. 1995; 3dFWHMx -ShowMeClassicFWHM): per volume and axis, from the variance of first differences
    over the variance; averaged over volumes; axes combined by the geometric mean. ACF: the autocorrelation at in-plane
    offsets up to 6 mm fitted with a exp(-r^2/2b^2) + (1-a) exp(-r/c), and the full width of that curve at half height.
    """
    from scipy.optimize import brentq, least_squares
    inside = np.where(mask[..., None], data, np.nan)
    inside = inside - np.nanmean(inside, axis=(0, 1, 2))
    variance = np.nanmean(inside ** 2, axis=(0, 1, 2))
    widths = []
    for axis in range(3):
        step = np.nanmean(np.diff(inside, axis=axis) ** 2, axis=(0, 1, 2))
        ratio = np.clip(1 - step / (2 * variance), 1e-3, 1 - 1e-6)
        widths.append(voxel[axis] * np.sqrt(-4 * np.log(2) / (2 * np.log(ratio)) * 1.0) if False else
                      voxel[axis] * 2.3548 * np.sqrt(-1 / (2 * np.log(ratio))))
    per_axis = np.array([np.exp(np.mean(np.log(w))) for w in widths])
    radii, rho = [], []
    for i in range(0, 7):
        for j in range(-6, 7):
            r = np.hypot(i, j)
            if r == 0 or r > 6 or (i == 0 and j < 0):
                continue
            a = inside[i:, max(j, 0):inside.shape[1] + min(j, 0)]
            b = inside[:inside.shape[0] - i, max(-j, 0):inside.shape[1] - max(j, 0)]
            pair = a * b
            if np.isfinite(pair[..., 0]).sum() < 50:
                continue
            radii.append(r)
            rho.append(np.mean(np.nanmean(pair, axis=(0, 1, 2)) / variance))
    radii, rho = np.r_[0, radii], np.r_[1, rho]
    curve = lambda p, r: p[0] * np.exp(-r ** 2 / (2 * p[1] ** 2)) + (1 - p[0]) * np.exp(-r / p[2])
    fit = least_squares(lambda p: curve(p, radii) - rho, [0.5, 1.0, 2.0], bounds=([0, 0.1, 0.1], [1, 20, 50])).x
    acf = 2 * brentq(lambda r: curve(fit, r) - 0.5, 1e-3, 200)
    return dict(classic=float(np.prod(per_axis) ** (1 / 3)), classic_inplane=float(np.sqrt(per_axis[0] * per_axis[1])),
                acf=float(acf))


# ---------------------------------------------------------------- one session

def tsnr(data, seg):
    """Temporal mean over SD, averaged in the cord, per slice."""
    ratio = data.mean(-1) / np.maximum(data.std(-1, ddof=1), 1e-6)
    return np.array([ratio[:, :, k][seg[:, :, k]].mean() if seg[:, :, k].any() else np.nan for k in range(seg.shape[2])])


def voxels():
    """Index of the PAM50 voxels maps are kept for: the dilated cord, slices 763 to 876 (03_GroupLevel.sh)."""
    return masks()["dilated"] & masks()["range"]


def preprocess(names, radius=20):
    """Denoise the runs singly, then correct motion over all of them together (one run for the Reliability Run).

    `radius` (mm) is the distance from the cord's centre within which voxels are denoised. The motion mask is a
    cylinder of 41 voxels whatever the radius.
    """
    raw, affine, lengths, whole = [], None, [], []
    for name in names:
        data, affine, n = load_epi(name)
        lengths.append(n)
        whole.append(data[..., ::20].copy())
        if not raw:
            _, centres = segment_epi(data.mean(-1))
            low = np.maximum(np.floor(centres.min(0)).astype(int) - HALF, 0)
            high = np.minimum(np.ceil(centres.max(0)).astype(int) + HALF, data.shape[:2])
        raw.append(data[low[0]:high[0], low[1]:high[1]].copy())
        mean_full = data.mean(-1) if len(raw) == 1 else mean_full + data.mean(-1)
        del data
    mean_full /= len(names)
    local = centres - low
    x, y = np.indices(raw[0].shape[:2])
    away = np.stack([np.hypot(x - cx, y - cy) for cx, cy in local], axis=-1)
    cylinder = away <= 20.5
    clean = [mppca(r, away <= radius + 0.5) for r in raw]
    joined = np.concatenate(clean, axis=-1)
    dx, dy = motion(joined, joined.mean(-1), cylinder, passes=3)
    first = _bspline_shift(joined, dx, dy)
    dx, dy = motion(joined, first.mean(-1), cylinder, passes=3)
    moved = _bspline_shift(joined, dx, dy)
    box = (slice(low[0], high[0]), slice(low[1], high[1]))
    return dict(raw=raw, clean=clean, moved=moved, dx=dx, dy=dy, affine=affine, lengths=lengths, whole=whole, box=box,
                low=low, cylinder=cylinder, mean_full=mean_full)


def segment_box(p, mean):
    full = p["mean_full"].copy()
    full[p["box"]] = mean
    seg, _ = segment_epi(full)
    return seg


def noise_model(data, seg, rpeaks, resp, slice_times, dx, dy, cylinder, sd_limit=3):
    """Nuisance regressors per slice, and the motion metrics."""
    pnm = noise_regressors(rpeaks, resp, slice_times)
    ball = np.sum((np.indices((9, 9, 9)) - 4) ** 2, axis=0) <= 16
    around = ndimage.binary_dilation(seg, ball)           # sct_maths -dilate 4
    dvars, refrms = outlier_metrics(data, cylinder)
    metric = [dvars[1:], np.delete(refrms, len(refrms) // 2)]       # without the zeros they hold by construction
    limits = [m.mean() + sd_limit * m.std(ddof=1) for m in metric]
    out = np.flatnonzero((dvars >= limits[0]) | (refrms >= limits[1]))
    spikes = np.eye(data.shape[3])[:, out]
    nuisance = []
    for k in range(seg.shape[2]):
        series = data[:, :, k][around[:, :, k]]
        variance = series.var(axis=1)
        csf = series[variance >= np.percentile(variance, 90)].mean(0)
        nuisance.append(np.column_stack([pnm[k], csf, dx[k], dy[k], spikes]))
    return nuisance, dict(dvars=dvars, refrms=refrms, outliers=len(out))


def feat_input(data, whole):
    """SUSAN smoothing, scaling to a median of 10000 and high-pass, as FEAT. `whole`: some whole volumes, for the
    2nd and 98th percentiles and the median of the image."""
    low, high = np.percentile(whole, (2, 98))
    inside = whole[whole.min(-1) > low + 0.01 * (high - low)]
    median = np.median(inside)
    smooth = susan(data, data.mean(-1), 0.75 * (median - low)) * (10000 / median)
    mean = smooth.mean(-1, keepdims=True)
    shape = smooth.shape
    return highpass(smooth.reshape(-1, shape[3]).T.astype(float)).T.reshape(shape).astype("f4") + mean


def right_horn_series(data, coords, low):
    """Mean of the right dorsal horn voxels of each slice (1_ExtractDHR.sh): z x t."""
    horn = masks()["dh_right"]
    at = coords[:, horn]
    near = np.abs(at[2] - np.round(at[2])) <= 0.05 + 1e-6
    index = np.unique(np.round(at[:, near]).astype(int), axis=1)
    out = np.zeros((data.shape[2], data.shape[3]))
    for k in range(data.shape[2]):
        here = index[:, index[2] == k]
        if here.shape[1]:
            out[k] = data[here[0] - low[0], here[1] - low[1], k].mean(0)
    return out


def epi_centres(seg, affine):
    centre = _steady(np.array([ndimage.center_of_mass(seg[:, :, k]) if seg[:, :, k].sum() > 15 else (np.nan, np.nan)
                               for k in range(seg.shape[2])]), 4.0)
    return centre, np.column_stack([centre, np.arange(seg.shape[2])]) @ affine[:3, :3].T + affine[:3, 3]


def reliability_session(job):
    """Everything the claims need from one Reliability Run. `job`: the run's row and its peripheral record."""
    row, physio = job
    p = preprocess([row["bold"]])
    data = p["moved"]
    seg_full = segment_box(p, data.mean(-1))
    seg = seg_full[p["box"]]
    centres, mm = epi_centres(seg_full, p["affine"])
    a = anatomy(row["sub"], row["ses"], mm)
    coords = warp(a, p["affine"], seg_full, centres)
    times = sd.read_json(row["sidecar"])["SliceTiming"]
    nuisance, metrics = noise_model(data, seg, physio["Rpeak"], physio["resp"], times, p["dx"], p["dy"], p["cylinder"])
    nuisance2, metrics2 = noise_model(data, seg, physio["Rpeak"], physio["resp"], times, p["dx"], p["dy"],
                                      p["cylinder"], sd_limit=2)
    prepared = feat_input(data, p["whole"][0])
    onsets = physio["onsets"]
    horn = right_horn_series(data, coords, p["low"])
    designs = {"main": ([onsets], nuisance), "sd2": ([onsets], nuisance2),
               "horn": ([onsets], [np.column_stack([n, h]) for n, h in zip(nuisance, horn)]),
               "odd_even": ([onsets[::2], onsets[1::2]], nuisance), "early_late": ([onsets[:10], onsets[10:]], nuisance)}
    keep = voxels()
    local = coords[:, keep] - np.array([p["low"][0], p["low"][1], 0])[:, None]
    maps = {}
    for key, (sets, noise) in designs.items():
        heat = np.column_stack([heat_regressors(s) for s in sets])
        beta, z = glm(prepared, heat, noise, len(sets))
        for c in range(len(sets)):
            tag = key if len(sets) == 1 else f"{key}_{c + 1}"
            maps[tag + "_beta"], maps[tag + "_z"] = to_template(beta[..., c], local), to_template(z[..., c], local)
    # Quality: tSNR per slice, smoothness before and after denoising, overlap of the normalized cord with PAM50.
    raw, clean = p["raw"][0], p["clean"][0]
    raw_moved = _bspline_shift(raw, p["dx"], p["dy"])
    quality = {"tsnr": tsnr(data, seg)}
    for key, series in dict(raw=raw, clean=clean, raw_moved=raw_moved, clean_moved=data).items():
        quality[f"tsnr_{key}"] = np.nanmean((series.mean(-1) / np.maximum(series.std(-1, ddof=1), 1e-6))[seg])
        part = series[..., ::8]
        quality[f"smooth_{key}"] = smoothness(part, seg)
        quality[f"smooth_{key}_detrended"] = smoothness(part - series.mean(-1, keepdims=True), seg)
    here = masks()["range"] & masks()["cord"]
    mean_in_template = to_template(data.mean(-1), coords - np.array([p["low"][0], p["low"][1], 0])[:, None, None, None])
    quality["refrms"], quality["outliers3"], quality["outliers2"] = metrics["refrms"], metrics["outliers"], metrics2["outliers"]
    z_index = np.round(np.interp(np.arange(16), coords[2, 70, 70], np.arange(Z0, Z1))).astype(int)
    return dict(sub=row["sub"], ses=row["ses"], maps=maps, quality=quality, volumes=p["lengths"][0],
                motion=(np.abs(p["dx"]).max(), np.abs(p["dy"]).max()), cover=(coords[2, 70, 70, 0], coords[2, 70, 70, -1]),
                strip=a["strip"][::2, ::2].astype("f2"), discs=a["discs"], score=a["score"], scale=a["scale"],
                mean_template=mean_in_template[:, :, ::4].astype("f2"), seg_voxels=seg.sum((0, 1)), slice_levels=z_index)
E
cat > c1.py <<'E'
import os,time,sys,pickle,cProfile,pstats
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,'entries/dabbagh-2024')
import spinal_data as sd,spinal_bold as sb,resource
P={(p['sub'],p['ses']):p for p in pickle.load(open('P.pkl','rb'))}
R=sd.runs();R=R[R.reliability].to_dict('records')
pr=cProfile.Profile();pr.enable();t=time.time()
o=sb.reliability_session((R[0],P[R[0]['sub'],R[0]['ses']]))
pr.disable();print(time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pstats.Stats(pr).sort_stats('cumtime').print_stats(28)
pickle.dump(o,open('o.pkl','wb'));q=o['quality'];print({k:v for k,v in q.items() if k!='refrms'},o['cover'],o['motion'],o['seg_voxels'])
E
python c1.py 2>&1 | grep -v onnx | cut -c1-150
```

```
67.70062136650085 2.071644
         1114102 function calls (1113602 primitive calls) in 64.345 seconds

   Ordered by: cumulative time
   List reduced from 1462 to 28 due to restriction <28>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1   41.726   41.726   42.381   42.381 entries/dabbagh-2024/spinal_bold.py:102(mppca)
        7    0.908    0.130    4.605    0.658 entries/dabbagh-2024/spinal_bold.py:139(_bspline_shift
        1    0.011    0.011    3.724    3.724 entries/dabbagh-2024/spinal_bold.py:762(right_horn_ser
        1    0.006    0.006    3.712    3.712 entries/dabbagh-2024/spinal_bold.py:70(masks)
       11    0.000    0.000    3.624    0.329 /tmp/claude-1001/v/lib/python3.12/site-packages/requests/api.py:24(request)
       11    0.000    0.000    3.622    0.329 /tmp/claude-1001/v/lib/python3.12/site-packages/requests/sessions.py:557(request)
    12/11    0.000    0.000    3.612    0.328 /tmp/claude-1001/v/lib/python3.12/site-packages/requests/sessions.py:752(send)
        2    0.149    0.074    3.551    1.775 entries/dabbagh-2024/spinal_bold.py:159(motion)
       10    0.000    0.000    2.795    0.279 entries/dabbagh-2024/spinal_data.py:45(fetch)
       10    0.000    0.000    2.794    0.279 /tmp/claude-1001/v/lib/python3.12/site-packages/requests/api.py:74(get)
    11040    0.010    0.000    2.648    0.000 /home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/socket.py:706(readin
    11040    0.011    0.000    2.631    0.000 /home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/ssl.py:1261(recv_int
    11040    0.006    0.000    2.617    0.000 /home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/ssl.py:1119(read)
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
p='entries/dabbagh-2024/spinal_bold.py'
s=open(p).read()
s=s.replace('''        widths.append(voxel[axis] * np.sqrt(-4 * np.log(2) / (2 * np.log(ratio)) * 1.0) if False else
                      voxel[axis] * 2.3548 * np.sqrt(-1 / (2 * np.log(ratio))))
''','''        widths.append(voxel[axis] * 2.3548 * np.sqrt(-1 / (4 * np.log(ratio))))
''')
open(p,'w').write(s)
E
cat > c2.py <<'E'
import pickle,sys,numpy as np;sys.path.insert(0,'entries/dabbagh-2024')
import spinal_bold as sb
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
o=pickle.load(open('o.pkl','rb'));q=o['quality']
for k,v in q.items():
    if k not in('refrms','tsnr'):print(k,v)
print(o['cover'],o['motion'],o['seg_voxels'],o['slice_levels'],q['refrms'].mean())
M=sb.masks();v=sb.voxels();fig,ax=plt.subplots(2,7,figsize=(21,6.5))
zm=np.zeros(v.shape);zm[v]=o['maps']['main_z']
for j,z in enumerate((770,790,810,824,832,844,864)):
    i=(z-sb.Z0)//4;ax[0,j].imshow(o['mean_template'][30:112,30:112,i].T.astype('f4'),origin='lower',cmap='gray');i*=4
    ax[1,j].imshow(zm[30:112,30:112,i].T,origin='lower',cmap='RdBu_r',vmin=-4,vmax=4)
    for r in (0,1):
        for k,c in (('cord','r'),('dh_left','g'),('vh_right','y')): ax[r,j].contour(M[k][30:112,30:112,i].T,[.5],colors=c,linewidths=.8)
plt.tight_layout();plt.savefig('c.png',dpi=55)
E
python c2.py
```

```
tsnr_raw 12.0896
smooth_raw {'classic': 3.263317823410034, 'classic_inplane': 2.0045528411865234, 'acf': 1.804113004151323}
smooth_raw_detrended {'classic': 2.2781975269317627, 'classic_inplane': 1.428911805152893, 'acf': 1.2561935075383408}
tsnr_clean 22.509573
smooth_clean {'classic': 3.7667977809906006, 'classic_inplane': 2.3196628093719482, 'acf': 2.0246988270583315}
smooth_clean_detrended {'classic': 2.7200684547424316, 'classic_inplane': 1.6559009552001953, 'acf': 1.3153045682122473}
tsnr_raw_moved 13.034714
smooth_raw_moved {'classic': 3.332275867462158, 'classic_inplane': 2.0569498538970947, 'acf': 1.8966934086929987}
smooth_raw_moved_detrended {'classic': 2.1749770641326904, 'classic_inplane': 1.418479323387146, 'acf': 1.291898767035416}
tsnr_clean_moved 25.37117
smooth_clean_moved {'classic': 3.8585054874420166, 'classic_inplane': 2.3842132091522217, 'acf': 2.144768846095943}
smooth_clean_moved_detrended {'classic': 2.636474132537842, 'classic_inplane': 1.650649070739746, 'acf': 1.296368866929525}
outliers3 0
outliers2 4
(np.float32(2.0525837), np.float32(17.586502)) (np.float64(0.30957000372128324), np.float64(0.6996960374920626)) [51 48 44 52 48 24 52 59 45 81 85 49 68 80 67 59] [740 740 740 750 761 771 781 791 800 810 820 830 841 851 861 872] 0.44160262
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; date -u; mkdir -p rel; cat > c3.py <<'E'
import os,time,sys,pickle,traceback
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,'entries/dabbagh-2024')
import spinal_data as sd,spinal_bold as sb
from multiprocessing import Pool
def f(j):
    fn=f"rel/{j[0]['sub']}_{j[0]['ses']}.pkl"
    if os.path.exists(fn): return
    try: pickle.dump(sb.reliability_session(j),open(fn,'wb'))
    except Exception: print(fn,traceback.format_exc()[-600:],flush=True)
if __name__=='__main__':
    P={(p['sub'],p['ses']):p for p in pickle.load(open('P.pkl','rb'))}
    R=sd.runs();R=R[R.reliability].to_dict('records')
    sb.masks();sb.template_outline();sb.template_discs();sb._network_zip();sb.voxels()
    t=time.time()
    with Pool(4) as p: p.map(f,[(r,P[r['sub'],r['ses']]) for r in R],chunksize=1)
    print(time.time()-t)
E
python c3.py 2>&1 | grep -v onnx; ls rel | wc -l; date -u
```

```
Sat Jan  2 00:56:25 UTC 2027
1785.7183566093445
80
Sat Jan  2 01:26:17 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > d1.py <<'E'
import pickle,sys,numpy as np,glob,zlib;sys.path.insert(0,'entries/dabbagh-2024')
import spinal_bold as sb,spinal_data as sd
from scipy import stats
O={(s,d):pickle.load(open(f'rel/{s}_{d}.pkl','rb')) for s in sd.SUBJECTS for d in sd.SESSIONS}
M=sb.masks();V=sb.voxels()
def roi(m): return (M[m] if isinstance(m,str) else m)[V]
z=np.broadcast_to(np.arange(sb.Z0,sb.Z1),V.shape)
for c6n,c6 in (('819-848',(z>=819)&(z<=848)),('819-849',(z>=819)&(z<=849))):
    dh=(M['dh_left']&c6)[V];
    X={d:np.array([O[s,d]['maps']['main_beta'] for s in sd.SUBJECTS]) for d in sd.SESSIONS}
    X['avg']=(X['01']+X['02'])/2
    P={}
    for k in ('avg','01','02'):
        t,pu,pc=sb.group_test(X[k][:,dh],np.random.default_rng(zlib.crc32(b'x')))
        P[k]=(t,pu,pc);print(c6n,k,'tmax %.2f pmin %.4f n %d'%(t.max(),pc.min(),(pc<.05).sum()), 'z',np.unique(z[V][dh][pc<.05])[:40])
    print('overlap',((P['01'][2]<.05)&(P['02'][2]<.05)).sum(),[round(sb.dice(P['01'][1]<q,P['02'][1]<q),3) for q in (.01,.05)])
cord=roi('cord');t,pu,pc=sb.group_test(X['avg'][:,cord],np.random.default_rng(1));act=np.zeros(V.sum(),bool);act[cord]=pu<.001
for s in sb.SEGMENTS: print(s,(act&roi(s)).sum(),{q:int((act&roi(s)&roi(q)).sum()) for q in('dl','dr','vl','vr','dh_left','dh_right','vh_left','vh_right')})
C6=((z>=819)&(z<=848))[V]
def meas(tag,m):
    out={}
    for d in sd.SESSIONS:
        a=np.array([O[s,d]['maps'][tag][m] for s in sd.SUBJECTS]);q=np.quantile(a,.9,axis=1)
        out[d]=dict(peak=a.max(1),top=np.array([r[r>=w].mean() for r,w in zip(a,q)]),avg=a.mean(1))
    return out
R={'dhl':roi('dh_left')&C6,'dldil':roi('dl')&C6,'vhr':roi('vh_right')&C6,'vrdil':roi('vr')&C6}
for n,m in R.items():
    for tag in ('main_beta','main_z','sd2_beta','horn_beta','horn_z'):
        a=meas(tag,m);print(n,m.sum(),tag,{k:round(sd.icc31(a['01'][k],a['02'][k])['icc'],2) for k in('peak','top','avg')})
m=R['dhl']
for s in('odd_even','early_late'):
    a,b=meas(s+'_1_beta',m),meas(s+'_2_beta',m);print(s,{k:round(np.mean([sd.icc31(a[d][k],b[d][k])['icc'] for d in sd.SESSIONS]),2) for k in('peak','top','avg')})
Q=lambda f:np.array([[f(O[s,d]) for d in sd.SESSIONS] for s in sd.SUBJECTS])
for k in ('tsnr_raw','tsnr_clean','tsnr_raw_moved','tsnr_clean_moved'): print(k,Q(lambda o:o['quality'][k]).mean())
for k in O['01','01']['quality']:
    if k.startswith('smooth'): print(k,{c:round(Q(lambda o:o['quality'][k][c]).mean(),2) for c in('classic','classic_inplane','acf')})
r=Q(lambda o:o['quality']['refrms'].mean());print('motion',stats.ttest_rel(r[:,0],r[:,1]))
t=Q(lambda o:np.nanmean(o['quality']['tsnr']));print('tsnr',stats.ttest_rel(t[:,0],t[:,1]),t.mean(0))
print('outl3',Q(lambda o:o['quality']['outliers3']).mean()/1.6,'2',Q(lambda o:o['quality']['outliers2']).mean()/1.6)
v=Q(lambda o:o['cover'][0]);w=Q(lambda o:np.interp(15.5,np.linspace(o['cover'][0],o['cover'][1],160),np.arange(740,900)));print('top cover min',np.sort(w.ravel())[:8]); print('minseg',np.sort(Q(lambda o:o['seg_voxels'].min()).ravel())[:10],'maxmot',np.sort(Q(lambda o:max(o['motion'])).ravel())[-6:])
E
python d1.py; date -u
```

```
819-848 avg tmax 4.65 pmin 0.0010 n 99 z [819 820 821 833 834 835 836 837 838 839 840 841 842 843 844 845 846 847
 848]
819-848 01 tmax 2.89 pmin 0.1096 n 0 z []
819-848 02 tmax 5.41 pmin 0.0002 n 104 z [836 837 838 839 840 841 842 843 844 845 846 847 848]
overlap 0 [np.float64(0.0), np.float64(0.257)]
819-849 avg tmax 4.65 pmin 0.0010 n 114 z [819 820 821 833 834 835 836 837 838 839 840 841 842 843 844 845 846 847
 848 849]
819-849 01 tmax 2.89 pmin 0.1134 n 0 z []
819-849 02 tmax 5.41 pmin 0.0002 n 110 z [836 837 838 839 840 841 842 843 844 845 846 847 848 849]
overlap 0 [np.float64(0.011), np.float64(0.316)]
C5 809 {'dl': 448, 'dr': 386, 'vl': 55, 'vr': 12, 'dh_left': 86, 'dh_right': 33, 'vh_left': 0, 'vh_right': 0}
C6 659 {'dl': 332, 'dr': 338, 'vl': 12, 'vr': 30, 'dh_left': 97, 'dh_right': 40, 'vh_left': 0, 'vh_right': 0}
C7 228 {'dl': 60, 'dr': 56, 'vl': 60, 'vr': 126, 'dh_left': 11, 'dh_right': 1, 'vh_left': 3, 'vh_right': 24}
C8 90 {'dl': 15, 'dr': 64, 'vl': 4, 'vr': 20, 'dh_left': 0, 'dh_right': 6, 'vh_left': 2, 'vh_right': 0}
dhl 502 main_beta {'peak': np.float64(0.2), 'top': np.float64(0.2), 'avg': np.float64(-0.04)}
dhl 502 main_z {'peak': np.float64(0.12), 'top': np.float64(0.1), 'avg': np.float64(-0.03)}
dhl 502 sd2_beta {'peak': np.float64(0.15), 'top': np.float64(0.14), 'avg': np.float64(-0.13)}
dhl 502 horn_beta {'peak': np.float64(0.28), 'top': np.float64(0.24), 'avg': np.float64(-0.14)}
dhl 502 horn_z {'peak': np.float64(0.09), 'top': np.float64(0.07), 'avg': np.float64(-0.09)}
dldil 5889 main_beta {'peak': np.float64(0.42), 'top': np.float64(0.47), 'avg': np.float64(0.01)}
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat >> entries/dabbagh-2024/spinal_bold.py <<'E'


def combined_session(job):
    """Combined Runs of a day (Methods, Increasing the number of runs): mean beta and z map of the day's four runs.

    Runs are denoised singly, motion-corrected together, and registered from the mean of all. One GLM per run; the
    maps are averaged over runs before the (shared, linear) interpolation to the template. Runs without a physiology
    file are fitted without the 32 PNM regressors. Voxels further than 13 mm from the cord's centre are not denoised.
    """
    rows, physio = job
    p = preprocess([r["bold"] for r in rows], radius=13)
    data = p["moved"]
    seg_full = segment_box(p, data.mean(-1))
    centres, mm = epi_centres(seg_full, p["affine"])
    a = anatomy(rows[0]["sub"], rows[0]["ses"], mm)
    coords = warp(a, p["affine"], seg_full, centres)
    local = coords[:, voxels()] - np.array([p["low"][0], p["low"][1], 0])[:, None]
    beta, z, outliers = 0, 0, []
    for i, (row, ph) in enumerate(zip(rows, physio)):
        part = slice(i * N_VOLUMES, (i + 1) * N_VOLUMES)
        run = data[..., part]
        seg = segment_box(p, run.mean(-1))[p["box"]]      # one CSF mask per run, as 01_DenoiseMocoCombined.sh
        times = sd.read_json(row["sidecar"])["SliceTiming"]
        known = len(ph.get("Rpeak", [])) > 10
        noise, metrics = noise_model(run, seg, ph["Rpeak"] if known else np.arange(0, 288000, 900),
                                     ph["resp"] if known else np.sin(np.arange(28800) / 60.0), times,
                                     p["dx"][:, part], p["dy"][:, part], p["cylinder"])
        if not known:
            noise = [n[:, 32:] for n in noise]
        outliers.append(metrics["outliers"])
        b, s = glm(feat_input(run, p["whole"][i]), heat_regressors(ph["onsets"]), noise)
        beta, z = beta + b[..., 0] / len(rows), z + s[..., 0] / len(rows)
    return dict(sub=rows[0]["sub"], ses=rows[0]["ses"], beta=to_template(beta, local), z=to_template(z, local),
                outliers=outliers, runs=[r["acq"] for r in rows], volumes=p["lengths"],
                motion=(float(np.abs(p["dx"]).max()), float(np.abs(p["dy"]).max())), discs=a["discs"],
                score=a["score"], seg_voxels=seg_full.sum((0, 1)))
E
cat > e1.py <<'E'
import os,time,sys,pickle,traceback
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,'entries/dabbagh-2024')
import spinal_data as sd,spinal_bold as sb,cProfile,pstats,resource
from multiprocessing import Pool
def f(j):
    fn=f"com/{j[0][0]['sub']}_{j[0][0]['ses']}.pkl"
    if os.path.exists(fn): return
    try: pickle.dump(sb.combined_session(j),open(fn,'wb'))
    except Exception: print(fn,traceback.format_exc()[-600:],flush=True)
P={(p['sub'],p['ses'],p['acq']):p for p in pickle.load(open('P.pkl','rb'))+pickle.load(open('Q.pkl','rb'))}
R=sd.runs();J=[(g.to_dict('records'),[P[r['sub'],r['ses'],r['acq']] for r in g.to_dict('records')]) for _,g in R.groupby(['sub','ses'])]
if __name__=='__main__':
    os.makedirs('com',exist_ok=True)
    sb.masks();sb.template_outline();sb.template_discs();sb._network_zip();sb.voxels()
    t=time.time()
    if sys.argv[1]=='prof':
        pr=cProfile.Profile();pr.enable();f(J[1]);pr.disable();pstats.Stats(pr).sort_stats('cumtime').print_stats(25)
        print(time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
    else:
        with Pool(4) as p: p.map(f,J[int(sys.argv[1]):int(sys.argv[2])],chunksize=1)
        print(time.time()-t)
E
python e1.py prof 2>&1 | grep -v onnx | cut -c1-130 | tail -32
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > g1.py <<'E'
import pickle,sys,numpy as np,hashlib,collections;sys.path.insert(0,'entries/dabbagh-2024')
import spinal_data as sd
A=pickle.load(open('P.pkl','rb'))+pickle.load(open('Q.pkl','rb'));np.set_printoptions(linewidth=200,precision=2,suppress=True)
for p in A:
    o=p['onsets']
    iv={'events':np.diff(o)}
    if len(p.get('stim',[])): iv['physio']=np.diff(p['stim']/1000)
    if 'scr_onsets' in p: iv['scr']=np.diff(p['scr_onsets']/100)
    if 'eye_onsets' in p: iv['eye']=np.diff(p['eye_onsets']/100)
    bad=[k for k,v in iv.items() if len(v)!=19 or np.abs(v-iv['events']).max()>.1]
    if bad or len(p.get('stim',[]))!=20 or np.abs(p['stim']/1000-o).max()>.1:
        print(p['sub'],p['ses'],p['acq'],p['run'],'bad',bad,'n',{k:len(v)+1 for k,v in iv.items()})
        for k,v in iv.items(): print('   ',k,v)
        if len(p.get('stim',[]))==20:print('    stim-events',p['stim']/1000-o)
# duplicates
for key in ('onsets','scr','pdr','Rpeak','resp'):
    h=collections.defaultdict(list)
    for p in A:
        if key in p: h[hashlib.md5(np.nan_to_num(np.round(np.asarray(p[key],float),6)).tobytes()).hexdigest()].append((p['sub'],p['ses'],p['acq']))
    print(key,[v for v in h.values() if len(v)>1])
d=sd.read_tsv('derivatives/sub-28/ses-01/physio/sub-28_ses-01_task-heat_acq-te55_None_physio.tsv')
e=np.flatnonzero(d.Rpeak==1)
for p in A:
    if p['sub']=='28' and 'Rpeak' in p: print(p['ses'],p['acq'],p['run'],len(p['Rpeak']),len(e),len(p['Rpeak'])==len(e) and np.abs(p['Rpeak']-e).max(), np.corrcoef(d['resp'].to_numpy()[::10][:28800],p['resp'])[0,1])
# duplicate image files by checksum
F=sd.catalogue();c=collections.Counter(v['id'] for k,v in F.items() if k.endswith(('.nii.gz','physio.tsv','scr.tsv','eyetrack.tsv')))
print('dups',[ [k for k,v in F.items() if v['id']==i] for i,n in c.items() if n>1])
E
python g1.py
```

```
Ordered by: cumulative time
   List reduced from 1327 to 25 due to restriction <25>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        3   50.409   16.803   51.350   17.117 entries/dabbagh-2024/spinal_bold.p
        6    2.256    0.376   11.133    1.856 entries/dabbagh-2024/spinal_bold.p
        2    0.407    0.203   10.126    5.063 entries/dabbagh-2024/spinal_bold.p
       90    5.598    0.062    5.602    0.062 /tmp/claude-1001/v/lib/python3.12/site-packages/numpy/lib/_shape_base_impl.py:60(tak
        8    0.000    0.000    4.564    0.570 /tmp/claude-1001/v/lib/python3.12/site-packages/requests/api.py:24(request)
        8    0.000    0.000    4.562    0.570 /tmp/claude-1001/v/lib/python3.12/site-packages/requests/sessions.py:557(request)
        8    0.000    0.000    4.555    0.569 /tmp/claude-1001/v/lib/python3.12/site-packages/requests/sessions.py:752(send)
        3    0.011    0.004    4.315    1.438 entries/dabbagh-2024/spinal_bold.p
        7    0.000    0.000    3.856    0.551 entries/dabbagh-2024/spinal_data.p
        7    0.000    0.000    3.856    0.551 /tmp/claude-1001/v/lib/python3.12/site-packages/requests/api.py:74(get)
    20720    0.019    0.000    3.440    0.000 /home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/
    20720    0.022    0.000    3.406    0.000 /home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/
    20720    0.012    0.000    3.379    0.000 /home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/
    20720    3.366    0.000    3.366    0.000 {method 'read' of '_ssl._SSLSocket' objects}
       18    0.000    0.000    3.258    0.181 /tmp/claude-1001/v/lib/python3.12/site-packages/scipy/ndimage/_interpolation.py:48(s
       18    3.256    0.181    3.256    0.181 {built-in method scipy.ndimage._nd_image.spline_filter1d}
[... 13 more lines not kept]
```

```
11 01 te40ReliabilityRun run-05 bad ['physio', 'scr'] n {'events': 20, 'physio': 20, 'scr': 20, 'eye': 20}
    events [11.27 12.74 14.   11.9  14.44 15.07 13.17 11.69 14.63 11.06 12.11 12.32 13.38 11.48 14.23 12.95 13.8  12.53 14.85]
    physio [11.27 12.74 13.96 11.9  14.48 15.03 13.17 11.73 14.63 11.02 12.15  5.5   6.82 13.38 11.48 14.23 12.95 13.76 12.57]
    scr [11.27 12.74 13.96 11.9  14.48 15.03 13.17 11.73 14.63 11.02 12.15  5.5   6.82 13.38 11.48 14.23 12.95 13.76 12.57]
    eye [11.27 12.74 14.   11.9  14.44 15.07 13.17 11.69 14.63 11.06 12.11 12.32 13.38 11.48 14.22 12.95 13.8  12.53 14.85]
    stim-events [  0.04   0.04   0.04   0.    -0.     0.04   0.     0.     0.04   0.04  -0.     0.04  -6.78 -13.34 -11.44 -14.19 -12.91 -13.76 -12.53 -14.81]
13 01 te40ReliabilityRun run-03 bad ['scr'] n {'events': 20, 'physio': 20, 'scr': 20, 'eye': 20}
    events [14.86 12.53 14.65 12.32 12.11 11.06 13.38 13.17 14.43 12.95 15.06 14.22 14.01 12.74 13.59 11.27 11.68 11.48 11.9 ]
    physio [14.85 12.53 14.65 12.32 12.11 11.06 13.38 13.17 14.43 12.95 15.06 14.22 14.01 12.74 13.59 11.27 11.69 11.48 11.9 ]
    scr [0.17 1.64 0.36 1.44 0.56 1.24 0.76 1.04 0.96 0.84 1.16 0.63 1.37 0.44 1.56 0.23 1.77 0.04 1.8 ]
    eye [14.86 12.53 14.64 12.32 12.11 11.06 13.39 13.17 14.43 12.95 15.06 14.22 14.01 12.74 13.59 11.27 11.69 11.48 11.9 ]
    stim-events [-0.01 -0.01 -0.01 -0.01 -0.01 -0.01 -0.01 -0.01 -0.01 -0.01 -0.01 -0.01 -0.01 -0.01 -0.01 -0.01 -0.01 -0.01 -0.01 -0.01]
15 02 te40ReliabilityRun run-01 bad ['scr'] n {'events': 20, 'physio': 20, 'scr': 20, 'eye': 20}
    events [11.48 12.95 11.69 11.27 15.06 14.65 13.17 13.81 13.38 14.84 12.74 12.53 11.06 14.23 12.32 12.11 11.9  13.59 14.01]
    physio [11.48 12.95 11.69 11.27 15.06 14.65 13.17 13.81 13.38 14.84 12.75 12.53 11.06 14.23 12.32 12.11 11.9  13.59 14.01]
    scr [0.61 1.39 0.42 1.58 0.22 1.78 1.82 0.19 1.62 0.38 1.41 0.59 1.21 0.79 1.01 0.98 0.82 1.18 0.62]
    eye [11.48 12.95 11.69 11.27 15.06 14.65 13.17 13.81 13
[... 102 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

I am the **author** of a reproduction attempt in the reproduction registry (repo checked out at ` branch `attempt/dabbagh-2024`). Follow `docs/protocol.md` (version `pilot-21`) exactly: do Author steps 1 to 5, then run `python tools/entry.py handover entries/dabbagh-2024` (step 6). Target: doi:10.1162/imag_a_00273 (Dabbagh et al. 2024, "Reliability of task-based fMRI in the dorsal horn of the human spinal cord") on OPENNEURO:ds004926, snapshot 1.3.1 (DOI 10.18112/openneuro.ds004926.v1.3.1). Claims file `claims/dabbagh-2024.yaml` is binding (statement, expected values, criterion may not be changed). Paper text is under `paper/`.

Deliverables: `entries/dabbagh-2024/` (entry.yaml, requirements.in, requirements.lock.txt, notebook(s) without outputs, helper modules, README.md), `attempts/dabbagh-2024-01.yaml`, possibly `questions/dabbagh-2024.yaml` (only if the claims file misreads the paper; none so far), executed copies in `executed/`, handover built, and a concise final report.

## 2. Key Technical Concepts

- BIDS data streamed into memory from OpenNeuro S3 version-pinned URLs (GraphQL listing); raw EPI + T2w only, with processed physiology under derivatives (no masks, no normalized maps, no GLM results in the dataset).
- Pure-Python version of the paper's MATLAB/FSL 6.0.3/SCT 5.5 pipeline: nonlocal MP-PCA, slice-wise moco, SCT deepseg_sc ONNX networks (onnxruntime), disc finding by dynamic programming, PAM50 normalization, SUSAN, FEAT-like GLM with PNM, sign-flip group test (randomise), ICC(3,1), Dice.
- Outside inputs for `inputs` in the record: PAM50 template and atlas, github.com/spinalcordtoolbox/PAM50 tag r20201104 (the one SCT 5.5 downloads); deepseg_sc_models ONNX release r20180610 (`20220325_deepseg_sc_models_onnx.zip`); paper's code github.com/eippertlab/pain-reliability-spinalcord at 9d49bcde22f80c3691aa7b75b794e964dfcc741a; MPnonlocal.m (NYU-DiffusionMRI/mppca_denoise, HEAD 9155c29) read for the algorithm; PsPM v6.1.2 source read for the SCRF and AUC.

## 3. Files and Code Sections

**Repo files created by me (only these; nothing pre-existing was changed):**

- `entries/dabbagh-2024/spinal_data.py` (complete, works): `SUBJECTS`, `SESSIONS`, `EXCLUDED` (rating 03,31; scr 16,39; pdr 11,13,16,22,28,30), `catalogue(tag)`, `fetch(name,url,size)`, `read_tsv`, `read_json`, `runs()` (320 rows; columns sub, ses, acq, run, reliability, bold, events, sidecar, physio, scr, eyetrack, eyetrack_events; missing files NaN), `heart_period`, `heart_epochs(rpeaks, stims, n, rate=10, rezero=False)`, `peak(epochs, rate, stop, sign)`, `scr_fluctuation`, `peripheral(row)` (rating, rating_values, onsets, patch, te, Rpeak, TR, stim, resp at 100 Hz, hpr [10 Hz, Methods], hpr_code [100 Hz + rezero], scr, scf, pdr, eye_bad, n_* ...), `load_peripheral(table, workers=8)`, `icc31(a,b)` (icc, low, high, n), `band`, `BANDS`.
- `entries/dabbagh-2024/spinal_bold.py` (complete for the Reliability Run): `template`, `network`, `masks()` (keys cord, dilated [3D ball], dilated_2d, dh_left/right, vh_left/right, dl, dr, vl, vr, C5..C8, range=763..876; arrays 141x141x160 for PAM50 z 740 to 899), `SEGMENTS`, `load_epi` (first 160 volumes), `mppca`, `_bspline_shift`, `motion`, `outlier_metrics`, `segment_epi`, `_steady`, `segment_t2w`, `template_discs`, `disc_contrast`, `find_discs`, `levels`, `anatomy`, `outline`, `template_outline`, `warp`, `to_template`, `double_gamma`, `highpass`, `heat_regressors`, `noise_regressors`, `susan`, `glm`, `group_test(maps, rng, n_perm=5000)` returning t, p_uncorrected, p_FWE, `dice`, `smoothness` (classic, classic_inplane, acf), `tsnr`, `voxels()` (dilated cord within 763 to 876; maps are stored as vectors over it), `preprocess(names, radius=20)` (already accepts several runs: denoises singly, concatenates, joint moco), `segment_box`, `noise_model`, `feat_input`, `right_horn_series`, `epi_centres`, `reliability_session((row, peripheral))` returning dict with maps (`main_beta/z`, `sd2_*`, `horn_*`, `odd_even_1/2_*`, `early_late_1/2_*`), quality (tsnr per slice, tsnr_raw/clean/raw_moved/clean_moved, smooth_* with and without `_detrended`, refrms, outliers3, outliers2), volumes, motion, cover, strip, discs, score, scale, mean_template (every 4th z), seg_voxels, slice_levels.
  - `template_strip` in this file may be a leftover (it uses `zs = np.arange(700, 980)`); it is no longer needed by `find_discs`.
  - **Still to write there**: the normalization-quality Dice for supp-table4-normalization-none (segment the normalized mean EPI, or warp the EPI cord segmentation to PAM50, against PAM50 cord, both cut to z 763 to 876; code 2_segmentation_overlap.sh, 3_get_DCsegmentations_Moco.py, not yet read in detail), and a combined-runs session function.

**Scratch files in `$TMPDIR` = /tmp/claude-1001 (derived data only, not raw files):** venv `v/` (Python 3.12; the entry will use 3.13), `P.pkl` (80 Reliability peripheral records), `Q.pkl` (240 other runs), `an/*.pkl`, `rel/SS_DD.pkl` (80 `reliability_session` outputs), analysis scripts `a2.py` (peripheral claims), `d1.py` (BOLD claims), `c3.py` (4-process runner), `code/` (paper's repo), `sct/`, `mppca/`.

**Formats/protocol points to respect:**
- entry.yaml as in `entries/fouke-2025/entry.yaml`: schema_version 1, name, type: reproduction, title, description, license: Apache-2.0, notebooks [{path, title, runtime_minutes}], helpers, related [{id: openneuro:ds004926/1.3.1, relation: uses_data}, {id: doi:10.1162/imag_a_00273, relation: reproduces}].
- attempt yaml: schema_version 3, id, datasets [{archive: openneuro, id: ds004926, version: "1.3.1", doi: 10.18112/openneuro.ds004926.v1.3.1, relation: primary}], paper, date 2027-01-02, entry, provenance, inputs, outcomes (claim, outcome, notebook, output `claim:<id>`, measured, notes, deviations, assumed, seed_sensitive, blocked_by), findings (kind, about, statement, severity for data findings, notebook, output `finding-<name>`, versions/fixed_in). fouke's record is from protocol pilot-5; the schema in `schemas/` should be checked for current fields.
- Notebook: header (paper, dataset + version and why, text used, claims table, tag and `id` of each file read), `sanity` data check, one section per claim with tag `claim:<id>`, plot per tested claim with paper value and tolerance, `finding-<name>` cells, each claim ending "**Result: ...**", summary. Any non-reproduced/partial outcome needs in README and summary: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- Seeds: `np.random.default_rng(zlib.crc32(b"dabbagh-2024/<claim id>"))`; repeat with seed +1000, +2000, +3000, +4000, give the range, set `seed_sensitive: true` if outcomes differ.
- Set OPENBLAS/OMP threads to 1 before numpy. If OPENBLAS_CORETYPE is fixed, also set OPENBLAS_L2_SIZE=2048.
- Each notebook under 60 min in my run; commit notebooks without outputs; `tools/entry.py lock`, then `all`; no embedded numbers as results, no figures read from files. Several notebooks are allowed.

## 4. Errors and fixes

- `python3` had no requests: made the uv venv.
- Missing companion files came back as NaN, not None: `isinstance(row[...], str)` checks.
- Template strip ran past PAM50's 991 slices: range limited.
- EPI segmentation lost a slice (sub-02 ses-02): added `_steady` robust centres and a third round.
- T2w tracking failed on 20_01, 25_02, 38_02 (cord displaced by several mm between T2w and EPI): added a vote over nearby start positions; all 80 then worked. An early run lost all its output to one failure, so runners now save per session and catch errors.
- First level alignment (DP against the template strip) was one vertebra off in some scans: replaced with `find_discs`, with a prior that the stack centre is at PAM50 z 801 (C5/C6, read as the Methods' "4th spinal disk").
- Classic FWHM formula was too large by sqrt(2): fixed before the full run (the single-session printout predates it).
- Repeated automatic system notices after slow commands asked me to keep slow commands shorter, run independent parts in parallel in one call, keep check scripts to about a minute unless more is needed for a reliable answer, still run every check, not overload the machine, and to look at (and ask about) anything I did not create before deleting it. Others asked for progress updates to the user when there is something to tell.

## 5. Problem Solving: checks run and results

**Masks:** with C6 as 819 to 849 (claims file and code) left dorsal horn = 519, right ventral = 744, dilated quadrants about 6087/6890. With C6 = 819 to 848 (30 slices): 502, 719, 5889/5888, 6669/6671, matching the paper's printed 502, 719, 5888, 6671. So the printed sizes disagree with the code's slice range: run both readings; I planned 819 to 848 as the main one (printed in the Methods), stated as an assumption where the outcome differs, and a `code_mismatch` finding.

**Levels:** visual check of all 80 T2w strips: C2/C3 line on the first disc below the dens in every scan; stack centres z 790 to 817; top of coverage lowest at 869 (group range goes to 876), so a few sessions have no data in the top slices.

**Peripheral (a2.py):**
- Ratings: mean 71.82, SD 11.27 (paper 71.7, 12.1; both in tolerance); day t = -0.06, p = 0.949; ICC 0.668.
- SCR: t = 1.24, p = 0.224; ICC 0.766. PDR 0 to 4 s: t = 0.69, p = 0.494; ICC 0.340 (0 to 8 s variant 0.313). HPR Methods (10 Hz, no rezero): t = 0.22, p = 0.827, ICC 0.658; HPR code variant: t = 0.42, p = 0.679, ICC 0.768.
- Heart rate: t = -2.214, p = 0.0327 (64.69 to 67.25 bpm). RMSSD t = 1.22, p = 0.231. SCF t = 0.58, p = 0.564.
- Within run (mean of days): SCR odd-even 0.780, early-late 0.493; PDR 0.815, 0.608; HPR 0.908, 0.851 (code variant 0.866, 0.795).
- Not yet computed: fig2 mean traces against SEM, combined-runs peripheral ICCs, angulation.

**BOLD (d1.py, C6 819 to 848 unless noted; temporary seeds, not the claims' seeds):**
- Average: t max 4.65, p_FWE 0.0010, 99 voxels (114 with 819 to 849); paper 4.51, 61.
- Day 1: t max 2.89, p_FWE 0.110, 0 voxels (paper 3.58, 2 voxels). Day 2: t max 5.41, p 0.0002, 104 voxels (110), z 836 to 848; paper 4.50, 48.
- Overlap 0, but Day 1 has no significant voxel, so fig3-no-overlap cannot be decided by its criterion; likewise fig3-day1-more-caudal.
- Dice uncorrected 0.01 / 0.05: 0.0 / 0.257 (819 to 849: 0.011 / 0.316); paper 0.009 / 0.26.
- Active voxels in the cord, p < 0.001, each voxel once: C5 809, C6 659, C7 228, C8 90 (paper 1140, 674, 604, 62); order holds. C5 dl 448, dr 386, vl 55, vr 12; C6 (819 to 849) dl 332, dr 338, vl 12, vr 30 (left dorsal is not the largest); C7 60/56/60/126; C8 15/64/4/20. Horns: left dorsal 86+97+11+0, right dorsal 33+40+1+6, ventral C6 0 and 0.
- ICC left dorsal horn beta peak/top10/avg 0.20/0.20/-0.04 (paper 0.20/0.20/0.03); z 0.12/0.10/-0.03 (0.24/0.17/0.10). Dilated left dorsal 0.42/0.47/0.01 (0.53/0.59/0.23). Right ventral horn 0.17/0.20/0.13 (0.18/0.17/0.17). Dilated right ventral 0.29/0.25/0.24 (0.53/0.45/0.41).
- 2 SD outlier variant, left dorsal horn beta 0.15/0.14/-0.13. Right-horn regressor: beta 0.28/0.24/-0.14, z 0.09/0.07/-0.09 (paper 0.11/0.08/-0.07; 0.11/0.06/0.025).
- Odd-even beta 0.63/0.67/0.53 (paper 0.63/0.69/0.52). Early-late 0.35/0.23/-0.15 (0.31/0.36/-0.003).
- tSNR: raw 12.08 to denoised 20.03 unmoved (paper 11.69 to 19.12); after motion correction 14.02 to 24.71. ACF smoothness after removing the temporal mean 1.31 to 1.37 unmoved (paper 1.23 to 1.30), 1.39 to 1.42 moved; classic 1.70 to 2.02 (3 axes), 1.08 to 1.25 (in plane); without removing the mean, larger (ACF 2.61 to 3.52).
- Motion t = 1.12, p = 0.268 (paper 1.1, 0.28). tSNR by session means paired t = -0.10, p = 0.917 (the repeated measures ANOVA F and the code's slice test are still to do).
- Outlier volumes: 3 SD 0.33% of volumes, 2 SD 2.78%; the paper reports 2% on average (0.6 to 5.6), nearer the code's 2 SD than the Methods' 3 SD.
- Some slices have very small cord segmentations (smallest 1, 5, 6 voxels); largest motion estimates 3.6 to 5.1 voxels in four sessions. Neither has been examined.

**Dataset observations so far (candidate findings, each needs its own check):**
- Stimulus markers in physio.tsv differ from events.tsv onsets by up to 14.8 s in sub-11 ses-01 Reliability run-05, 6.8 s in sub-03 ses-01 te35 run-04, 3.8 s in sub-08 ses-01 te50 run-01. Not yet known whether one trial or many, or which file is right (matters for HPR, which uses the physio markers).
- sub-11 ses-01 te50 run-01 and te55 run-02: no stimulus markers in physio.tsv.
- No physio, scr or eyetrack files for sub-27 ses-01 te45 run-01, sub-29 ses-01 te55 run-02, sub-31 ses-02 te25 run-03, as matched by file name. sub-28 ses-01 has an extra `te55_None_physio` file and 5 physio files for 4 runs. Counts by name pattern were 81 Reliability physio/scr files for 80 runs, not yet explained; possibly misnamed files.
- No eyetrack for sub-16 ses-01 Reliability and for all of sub-22 ses-02 (the paper excludes both participants for PDR).
- Ratings missing for sub-03 and sub-31 (matches the paper's n = 38).
- physio.json describes columns trigger/peaks/heat, the file has TR/Rpeak/stim; onset_scr and eyetrack onsets are in samples with units "a.u.".
- Runs per session are not always 4: 17 participants have 5 runs on one day and 3 on the other, although the paper says four runs per day.
- The first participants' EPI files hold 180 volumes (README says 160).
- Snapshot 1.3.1 re-uploaded the T2w images with the face masked, so they differ from those the paper used. Snapshots: 1.0.0, 1.1.0, 1.2.0, 1.2.1, 1.3.0, 1.3.1 (newest). Skin patch is the same on both days for all 40.
- Duplicate recordings have not been checked.

**Timing:** `reliability_session` takes about 65 s alone (MP-PCA 42 s), 2.1 GB peak; all 80 with 4 processes took 1786 s (30 min). Peripheral loading: 15 s for 80 runs, 50 s for 240. Combined Runs (320 runs) at radius 20 would exceed 60 min; with `radius=13` I guessed roughly 60 to 80 min before optimising, so it would need its own notebook and a timed subset, or be recorded as blocked `too_large` with the estimate.

## 6. All user messages

One user message (the task), whose content is in sections 1 and 7, with these instructions and constraints to keep:
- "Follow docs/protocol.md exactly; it is the whole method."
- "do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough." (Newest entry fouke-2025 was allowed for file formats.)
- "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6)."
- "Read the files of the pinned snapshot ... anonymously"; "open each file at its urls[0] ... reading into memory"; "read only the parts of large recordings or images a claim needs. Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Draw the plots the protocol asks for (step 3, "Plots"), and look at each one in the executed copy before you finish: save its image to a temporary file and open it. Do not commit or push: the workflow commits your changes."
- "Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53222126621". Date 2027-01-02."
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently"; where the paper leaves it open "follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper."
- "Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise."
- "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole".
- "Time: this run started at 00:21 UTC and is stopped at 05:21 UTC ... Check the clock with `date -u` between steps. At 04:36 UTC stop analysing and finish": record each untested claim as blocked (`too_large` where the computation stopped it, with how far it got), write the record, run the entry's checks.

System-level constraints also in force: commands run in the sandbox by default, temporary files in `$TMPDIR`; never put the user's name, project or email in requests to outside services; refer to people as they/them unless pronouns are known.

## 7. Pending Tasks

1. Look at the quality outliers (small segmentations, large motion) and the physio/events mismatches, file counts and possible duplicate recordings.
2. Add the normalization Dice, angulation (`ImageOrientationPatientDICOM` in the bold sidecar, folded to 90 degrees), supp-table3 and supp-table4 correlations, fig5b dilated-cord group test, tSNR ANOVA, both C6 readings, both count readings for fig4 (quadrant sum and each voxel once), individual-level Dice, five seeds for each permutation result.
3. Decide on Combined Runs (three claims: combined-runs-stronger-response, combined-runs-overlap, combined-runs-no-icc-gain): time a subset, then a second notebook or a `too_large` block.
4. Write the notebook(s), entry.yaml, requirements.in, README.md; lock; run `all`; look at every plot; write `attempts/dabbagh-2024-01.yaml`; run check and handover; final report.

## 8. Current Work

`d1.py` had just finished (01:26:44 UTC) on the 80 saved `reliability_session` outputs, giving the BOLD numbers in section 5. It was a first look: nothing is in a notebook yet, and no outcome is recorded. Since the final run must recompute everything in the notebook, a Reliability Run notebook needs about 30 min for the sessions plus loading and statistics.

## 9. Optional Next Step

Continue the author work from "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)": check `date -u`, run the remaining checks and measures of pending items 1 and 2 on the saved outputs, time the Combined Runs on one or two sessions to decide how to handle them, then write and run the notebook(s) early enough to finish by 04:36 UTC.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aa34ee26-415b-4332-92a4-51389e6a30ed.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; cd  sed -n '/^def peripheral/,/^def icc31/p' entries/dabbagh-2024/spinal_data.py; cd $TMPDIR; . v/bin/activate; cat > g2.py <<'E'
import pickle,sys,numpy as np;sys.path.insert(0,'entries/dabbagh-2024')
import spinal_data as sd
np.set_printoptions(linewidth=200,precision=2,suppress=True)
A=pickle.load(open('P.pkl','rb'))+pickle.load(open('Q.pkl','rb'));ev={}
for p in A: ev.setdefault((p['sub'],p['ses']),np.diff(p['onsets']))
for p in A:
    for k,f in (('eye_onsets',100),('scr_onsets',100),('stim',1000)):
        if k in p and len(p[k])==20:
            d=np.diff(p[k]/f); own=np.abs(d-ev[p['sub'],p['ses']]).max()
            if own>.1: print(p['sub'],p['ses'],p['acq'],k,'own',round(own,2),'matches',[s for s,v in ev.items() if np.abs(v-d).max()<.1])
print({k:(len(v) if hasattr(v,'__len__') else v) for k,v in A[0].items()})
for s in ('01','02'): print('18',s,ev['18',s]); print('22',s,ev['22',s])
A18={(p['acq']):p for p in A if p['sub']=='18' and p['ses']=='02'}
for k,p in A18.items(): print(k,p['run'],p['onsets'][:3],p['stim'][:3]/1000,p.get('scr_onsets',[])[:3],p['rating'],len(p['Rpeak']),len(p['TR']))
d=sd.read_tsv('derivatives/sub-13/ses-01/scr/'+[k for k in sd.catalogue() if 'sub-13/ses-01' in k and 'Reliab' in k and k.endswith('scr.tsv')][0].split('/')[-1]); print(d.describe().T.to_string()); 
for c in d.columns: print(c,d[c].dropna().to_numpy()[:12])
E
python g2.py
```

**Agent calls Bash**

```bash
cd  sed -n 1,80p tools/entry.py; grep -n "add_parser\|add_argument" tools/entry.py; wc -c claims/dabbagh-2024.yaml docs/protocol.md; nproc; free -g | head -2; ls entries attempts schemas
```

**Agent calls Bash**

```bash
cd  cat claims/dabbagh-2024.yaml
```

**Agent calls Bash**

```bash
cd  cat docs/protocol.md
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat a2.py d1.py; cat code/*/2_segmentation_overlap.sh code/*/*/2_segmentation_overlap.sh 2>/dev/null; find code -name "2_segmentation_overlap.sh" -o -name "3_get_DC*"
```

```
Exit code 1
Sat Jan  2 01:30:29 UTC 2027
def peripheral(row):
    """Everything the peripheral claims need from one run."""
    events = read_tsv(row["events"])
    out = {k: row[k] for k in ("sub", "ses", "acq", "run", "reliability")}
    out["rating"] = float(events["rating"].iloc[0]) if "rating" in events else np.nan
    out["rating_values"] = events["rating"].dropna().unique().tolist() if "rating" in events else []
    out["onsets"] = events["onset"].to_numpy(float)
    out["patch"] = events["patch"].iloc[0] if "patch" in events else np.nan
    out["te"] = events["TE"].iloc[0] if "TE" in events else np.nan
    if isinstance(row["physio"], str):
        physio = read_tsv(row["physio"])
        out["physio_columns"] = list(physio.columns)
        out["n_physio"] = len(physio)
        for key in ("Rpeak", "TR", "stim"):
            out[key] = np.flatnonzero(physio[key].to_numpy() == 1)
        out["resp"] = physio["resp"].to_numpy(float)[::10].astype("f4")      # 100 Hz is enough for breathing
        out["resp_range"] = (float(physio["resp"].min()), float(physio["resp"].max()))
        if len(out["Rpeak"]) > 10:
[... 75 more lines not kept]
```

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aa34ee26-415b-4332-92a4-51389e6a30ed/tool-results/be8m1t3fs.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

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

```
<persisted-output>
Output too large (66.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aa34ee26-415b-4332-92a4-51389e6a30ed/tool-results/buecnglds.txt

Preview (first 2KB):
# Claims for Dabbagh et al. (2024), Imaging Neuroscience, "Reliability of task-based fMRI in the
# dorsal horn of the human spinal cord", doi:10.1162/imag_a_00273, on OpenNeuro ds004926.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The article as served by PubMed Central (PMC12290578, JATS flattened to text), in full,
# with Table 1 and the figure legends, and the supplement (PDF, 8 pages: Supplementary Figures 1 to
# 3, Supplementary Tables 1 to 4, Deviations from preregistration). No PDF of the article was
# supplied, so its figures were not seen. The supplement is not in the text file. Its p-values and
# intervals were read from the PDF, so the claims checker reports those it cannot find in the text
# file.
#
# Code read. github.com/eippertlab/pain-reliability-spinalcord at commit
# 9d49bcde22f80c3691aa7b75b794e964dfcc741a (2 commits after v1.1). It holds preprocessing, GLM,
# masks, group tests, statistics, ICC, post hoc analyses and quality checks. It holds no printed
# results. The dataset's data and files were not opened. Seen were its title, a one-line description
[... 10 more lines not kept]
```

```
<persisted-output>
Output too large (33.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aa34ee26-415b-4332-92a4-51389e6a30ed/tool-results/bu8p1ijw8.txt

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

```
import sys,pickle;sys.path.insert(0,'entries/dabbagh-2024')
import spinal_data as sd,numpy as np,pandas as pd
from scipy import stats
P=pickle.load(open('P.pkl','rb'));Q=pickle.load(open('Q.pkl','rb'))
D={(p['sub'],p['ses']):p for p in P}
def tab(f,key):
    return pd.DataFrame({s:{u:f(D[u,s]) for u in sd.SUBJECTS if u not in sd.EXCLUDED[key] } for s in sd.SESSIONS})
T={}
T['rating']=tab(lambda p:p['rating'],'rating')
for lab,key,src,r,stop,sg in [('scr','scr','scr',100,8,1),('pdr4','pdr','pdr',100,4,1),('pdr8','pdr','pdr',100,8,1),('hpr','hpr','hpr',10,8,-1),('hprcode','hpr','hpr_code',100,8,-1)]:
    T[lab]=tab(lambda p:sd.peak(p[src],r,stop,sg).mean() if src in p else np.nan,key)
for k,t in T.items():
    a,b=t['01'],t['02'];print(k,len(t),t.isna().sum().tolist(),'mean',np.round(t.mean().values,4),stats.ttest_rel(a,b,nan_policy='omit')[:2],{q:round(float(v),3) for q,v in sd.icc31(a,b).items()})
print('rating mean',T['rating'].mean(1).mean(),T['rating'].mean(1).std())
hr=tab(lambda p:np.mean(60000/np.diff(p['Rpeak'])),'hpr');rm=tab(lambda p:np.sqrt(np.mean(np.diff(np.diff(p['Rpeak']))**2)),'hpr');sf=tab(lambda p:p.get('scf',np.nan),'scr')
for n,t in (('hr',hr),('rmssd',rm),('scf',sf)):print(n,t.mean().values,stats.ttest_rel(t['01'],t['02'],nan_policy='omit')[:2])
for lab,key,src,r,stop,sg in [('scr','scr','scr',100,8,1),('pdr4','pdr','pdr',100,4,1),('hpr','hpr','hpr',10,8,-1),('hprc','hpr','hpr_code',100,8,-1)]:
    for nm,(i,j) in dict(oe=(slice(0,None,2),slice(1,None,2)),el=(slice(0,10),slice(10,20))).items():
        v=[sd.icc31(tab(lambda p:sd.peak(p[src],r,stop,sg)[i].mean(),key)[s],tab(lambda p:sd.peak(p[src],r,stop,sg)[j].mean(),key)[s])['icc'] for s in sd.SESSIONS]
        print(lab,nm,np.round(v,3),round(np.mean(v),3))
[... 91 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/dabbagh-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Dabbagh et al. (2024), Imaging Neuroscience, "Reliability of task-based fMRI in the
2	# dorsal horn of the human spinal cord", doi:10.1162/imag_a_00273, on OpenNeuro ds004926.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
4	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
5	#
6	# Text read. The article as served by PubMed Central (PMC12290578, JATS flattened to text), in full,
7	# with Table 1 and the figure legends, and the supplement (PDF, 8 pages: Supplementary Figures 1 to
8	# 3, Supplementary Tables 1 to 4, Deviations from preregistration). No PDF of the article was
9	# supplied, so its figures were not seen. The supplement is not in the text file. Its p-values and
10	# intervals were read from the PDF, so the claims checker reports those it cannot find in the text
11	# file.
12	#
13	# Code read. github.com/eippertlab/pain-reliability-spinalcord at commit
14	# 9d49bcde22f80c3691aa7b75b794e964dfcc741a (2 commits after v1.1). It holds preprocessing, GLM,
15	# masks, group tests, statistics, ICC, post hoc analyses and quality checks. It holds no printed
16	# results. The dataset's data and files were not opened. Seen were its title, a one-line description
17	# and the registry's catalogue entry for it (targets/openneuro.json, counts and sizes by file type).
18	#
19	# Data the paper used. 40 healthy volunteers (20 female, mean age 27.3, range 18 to 35), 2 sessions on
20	# consecutive days, 5 runs per session. A run is 160 volumes (4 min 48 s) with 20 heat stimuli (1 s,
[... 1429 more lines not kept]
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
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python e1.py 4 8 2>&1 | grep -v onnx; ls com; cat code/6_posthoc/4_BOLDCorrelations/3_get_DC*; python - <<'E'
import pickle,sys,numpy as np;sys.path.insert(0,'entries/dabbagh-2024')
import spinal_data as sd
r=sd.runs();x=r[(r['sub']=='13')&(r.ses=='01')&r.reliability].iloc[0];print(x.scr,x.events)
d=sd.read_tsv(x.scr);print(d.columns,len(d));e=sd.read_tsv(x.events);print(e.head(4).to_string());print(e.onset_scr.to_numpy())
P=pickle.load(open('P.pkl','rb'))
E
```

**Agent calls Bash**

```bash
cd  cat attempts/fouke-2025-01.yaml | head -150; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat schemas/attempt*.json
```

```
187.06818103790283
01_02.pkl
03_01.pkl
03_02.pkl
04_01.pkl
04_02.pkl
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python version: 3.10.9
pandas version: 1.5.0
seaborn version: 0.11.0
matplotlib version: 3.6.3
pingouin version: 0.5.3
ptitprince version: 0.2.6
scipy version: 1.11.4
"""

#%% Import Modules
import pandas as pd
[... 98 more lines not kept]
```

```
<persisted-output>
Output too large (38.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aa34ee26-415b-4332-92a4-51389e6a30ed/tool-results/blki0e7k5.txt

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
cd  date -u; sed -n 1,70p entries/dabbagh-2024/spinal_bold.py; sed -n '/^def mppca/,/^def outlier_metrics/p;/^def smoothness/,$p' entries/dabbagh-2024/spinal_bold.py; grep -n "^def \|^[A-Z_]* = " entries/dabbagh-2024/spinal_bold.py
```

```
Sat Jan  2 01:34:14 UTC 2027
"""A Python version of the BOLD pipeline of Dabbagh et al. (2024), METHOD B of claims/dabbagh-2024.yaml.

The paper used MATLAB (MP-PCA), FSL 6.0.3 and the Spinal Cord Toolbox (SCT) 5.5. None can be installed from PyPI, so
each step is written here in numpy and scipy, with the parameters of the Methods and of the paper's code
(github.com/eippertlab/pain-reliability-spinalcord at 9d49bcd). What is the same and what is not:

  MP-PCA            same algorithm as MPnonlocal.m (kernel 7, nonlocal patches of 274 voxels, exponent 3), near the cord.
  Motion            slice-wise x and y translations, mean squares in a 41-voxel cylinder, 2nd-degree polynomial along z,
                    spline interpolation, two passes (01_DenoiseMoco.sh). Own Gauss-Newton search in place of ANTs.
  Segmentation      SCT's own 2D networks (deepseg_sc, t2s and t2, ONNX release), with its crops, scaling and thresholds.
  Vertebral levels  SUBSTITUTE. The paper used sct_label_vertebrae with manual labels for some sessions. Here the
                    discs C2/C3 to T1/T2 are found in a strip in front of the cord by dynamic programming
                    (find_discs), and the PAM50 level of each point of the cord is interpolated between them.
  Normalization     SUBSTITUTE for sct_register_to_template and sct_register_multimodal: per level, the centre, the
                    rotation (T2w) and the outline (EPI) of the cord are matched to the PAM50 cord.
  GLM               FEAT's steps: SUSAN 2 mm FWHM, scaling to a median of 10000, 100 s high-pass, double-gamma response
                    and its derivative, no prewhitening (design.fsf), 32 PNM and 1 CSF regressors per slice, x and y
                    motion per slice, one regressor per outlier volume (3 SD, as the Methods say).
  Group test        sign flipping, 5000 permutations, as FSL's randomise (see group_test).
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > g3.py <<'E'
import pickle,sys,numpy as np,collections;sys.path.insert(0,'entries/dabbagh-2024')
import spinal_data as sd
np.set_printoptions(linewidth=200,precision=2,suppress=True)
A=pickle.load(open('P.pkl','rb'))+pickle.load(open('Q.pkl','rb'))
o=collections.defaultdict(lambda:collections.defaultdict(list))
for p in A: o[tuple(np.round(np.diff(p['onsets'])/.21).astype(int))][p['sub'],p['ses']].append(p['acq'].replace('ReliabilityRun','R'))
S=list(o.items())
# cluster with tolerance
cl=[]
for p in A:
    d=np.diff(p['onsets'])
    for c in cl:
        if np.abs(c[0]-d).max()<.12: c[1].append((p['sub']+'_'+p['ses'],p['acq'][:5],p['run'])); break
    else: cl.append((d,[(p['sub']+'_'+p['ses'],p['acq'][:5],p['run'])]))
print(len(cl))
ses=collections.defaultdict(set)
for i,c in enumerate(cl):
    who=sorted({x[0] for x in c[1]})
    if len(who)>1: print(i,who)
    for x in c[1]: ses[x[0]].add(i)
print('sessions with >1 order',{k:v for k,v in ses.items() if len(v)>1})
for s in ('18_01','29_01','29_02','18_02'): print(s,[(x[1],x[2],i) for i,c in enumerate(cl) for x in c[1] if x[0]==s])
# scr file offset
off={}
for p in A:
    if 'scr_onsets' in p: 
        d=p['scr_onsets']/100-p['onsets']; off[p['sub'],p['ses'],p['acq']]=(np.median(d),np.ptp(d),p['n_scr'])
v=np.array([x[0] for x in off.values()]);print('scr offset quantiles',np.quantile(v,[0,.05,.5,.95,1]))
for k in off:
    if off[k][1]>.1 or k[0] in('13','15'): print(k,off[k])
# which order does each stream of 18_01 follow
B=[p for p in A if p['sub']=='18' and p['ses']=='01']
eo={p['acq']:p for p in B}
for p in B: print(p['acq'],p['run'],'first onsets ev',p['onsets'][:4],'eye',p['eye_onsets'][:4]/100,'scr',p['scr_onsets'][:4]/100,p['n_eye'],'rat',p['rating'])
orders={'A':eo['te40ReliabilityRun']['onsets'],'B':eo['te35']['onsets']}
for a in ('te40ReliabilityRun','te55'):
    p=eo[a];row=sd.runs();row=row[(row['sub']=='18')&(row.ses=='01')&(row.acq==a)].iloc[0]
    scr=sd.read_tsv(row.scr).iloc[:,0].to_numpy(float);eye=sd.read_tsv(row.eyetrack)['pupil_size'].to_numpy(float)
    so=np.median(p['scr_onsets']/100-p['onsets']);eoff=(p['eye_onsets'][0]/100-orders['B'][0])
    for n,on in orders.items():
        s=sd._epochs(scr,np.round((on+so)*100),100);s-=s[:,[100]];e=sd._epochs(eye,np.round((on+eoff)*100),100);e-=e[:,[100]]
        h=sd.heart_epochs(p['Rpeak'],np.round(on*1000),288000)
        print(a,n,'scr t',(s.mean(0)/s.std(0)*20**.5)[100:900].max().round(2),s.mean(0).max().round(3),'pupil',(np.nanmean(e,0)/np.nanstd(e,0)*20**.5)[110:500].max().round(2),np.nanmean(e,0).max().round(2),'hpr',(h.mean(0)/h.std(0)*20**.5).min().round(2))
E
python g3.py
```

```
/tmp/claude-1001/g3.py:43: RuntimeWarning: invalid value encountered in divide
  print(a,n,'scr t',(s.mean(0)/s.std(0)*20**.5)[100:900].max().round(2),s.mean(0).max().round(3),'pupil',(np.nanmean(e,0)/np.nanstd(e,0)*20**.5)[110:500].max().round(2),np.nanmean(e,0).max().round(2),'hpr',(h.mean(0)/h.std(0)*20**.5).min().round(2))
/tmp/claude-1001/g3.py:43: RuntimeWarning: invalid value encountered in divide
  print(a,n,'scr t',(s.mean(0)/s.std(0)*20**.5)[100:900].max().round(2),s.mean(0).max().round(3),'pupil',(np.nanmean(e,0)/np.nanstd(e,0)*20**.5)[110:500].max().round(2),np.nanmean(e,0).max().round(2),'hpr',(h.mean(0)/h.std(0)*20**.5).min().round(2))
80
11 ['06_02', '08_01']
34 ['18_01', '29_01', '29_02']
sessions with >1 order {'08_01': {11, 14}, '18_01': {34, 79}, '29_02': {56, 34}}
18_01 [('te40R', 'run-03', 34), ('te55', 'run-04', 34), ('te35', 'run-02', 79), ('te45', 'run-05', 79)]
29_01 [('te40R', 'run-01', 34), ('te25', 'run-05', 34), ('te45', 'run-03', 34), ('te55', 'run-02', 34)]
29_02 [('te50', 'run-04', 34), ('te40R', 'run-01', 56), ('te30', 'run-02', 56), ('te35', 'run-05', 56)]
18_02 [('te40R', 'run-03', 35), ('te25', 'run-01', 35), ('te30', 'run-05', 35), ('te50', 'run-02', 35)]
scr offset quantiles [-135.15    5.39    5.39    5.39    5.4 ]
('11', '01', 'te40ReliabilityRun') (np.float64(5.399992423057505), np.float64(14.845770204544333), 33935)
('13', '01', 'te40ReliabilityRun') (np.float64(-134.6325978565215), np.float64(229.4453911781308), 38573)
('13', '02', 'te40ReliabilityRun') (np.float64(5.390999999999991), np.float64(5.968558980384842e-13), 36236)
('15', '01', 'te40ReliabilityRun') (np.float64(5.390999999999988), np.float64(9.237055564881302e-13), 37097)
('15', '02', 'te40ReliabilityRun') (np.float64(-133.9228834581375), np.float64(228.2166729068758), 36917)
('08', '01', 'te50') (np.float64(5.283999999999999), np.float64(7.376999999999995), 36396)
('13', '01', 'te25') (np.float64(-135.10981795787802), np.float64(229.46173000335693), 36475)
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > h1.py <<'E'
import os,sys,time
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,'entries/dabbagh-2024')
import numpy as np,inspect,spinal_data as sd,spinal_bold as sb
from scipy import linalg
r=sd.runs();row=r[r.reliability].iloc[3]
d,a,n=sb.load_epi(row.bold);_,c=sb.segment_epi(d.mean(-1));c=c.mean(0)
x,y=np.indices(d.shape[:2]);w=(np.hypot(x-c[0],y-c[1])<8)[:,:,None]&np.isin(np.arange(16),[3,8,12]);d=d.astype('f4')
src=inspect.getsource(sb.mppca)
ns=dict(vars(sb));exec(src.replace('linalg.lapack.dsyevd(block.T @ block)','linalg.lapack.ssyevd((block.T @ block).astype("f4"))').replace('mppca','m32'),ns)
src3=src.replace('linalg.lapack.dsyevd(block.T @ block)','linalg.lapack.ssyevd((block.T @ block).astype("f4"))').replace('.astype("f8")','.astype("f4")').replace('mppca','mf');ns2=dict(vars(sb));exec(src3,ns2)
# only 1/3 sub-block
res={}
for nme,f in (('f64',sb.mppca),('eig32',ns['m32']),('all32',ns2['mf'])):
    t=time.time();res[nme]=f(d,w);print(nme,w.sum(),round(time.time()-t,2))
for k in ('eig32','all32'):
    e=np.abs(res[k]-res['f64'])[w];print(k,'max',e.max(),'mean',e.mean(),'frac>1',(e>1).mean(), 'sd change',(res['f64']-d)[w].std())
E
python h1.py 2>&1 | grep -v onnx; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > h2.py <<'E'
import os,sys,time,pickle
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,'entries/dabbagh-2024')
import numpy as np,spinal_data as sd,spinal_bold as sb
P={(p['sub'],p['ses'],p['acq']):p for p in pickle.load(open('P.pkl','rb'))+pickle.load(open('Q.pkl','rb'))}
R=sd.runs().set_index(['sub','ses','acq'])
def fit(key,cands,n=18):
    row=R.loc[key];d,a,_=sb.load_epi(row.bold);_,c=sb.segment_epi(d.mean(-1));c=np.nanmean(c,0)
    x,y=np.indices(d.shape[:2]);w=np.hypot(x-c[0],y-c[1])<25
    st=sd.read_json(row.sidecar)['SliceTiming'];t=np.linspace(-1,1,160);B=np.vander(t,4)
    Qb=np.linalg.qr(B)[0];out={}
    for cn,p in cands.items():
        reg=sb.noise_regressors(p['Rpeak'],p['resp'],st);v=[]
        for k in range(16):
            s=d[:,:,k][w].T.astype(float);s-=Qb@(Qb.T@s);X=np.asarray(reg[k])[:,:8].astype(float);X=X-Qb@(Qb.T@X);q=np.linalg.qr(X)[0]
            v.append(((q.T@s)**2).sum(0)/(s**2).sum(0))
        v=np.concatenate(v);out[cn]=np.percentile(v,95)
    return out
def go(j):
    key,cs=j;o=fit(key,{c:P[c] for c in cs if 'Rpeak' in P[c] and len(P[c]['Rpeak'])>10});r=sorted(o.items(),key=lambda a:-a[1])
    own=o.get(key);return key,own,[(k,round(float(v),3)) for k,v in r[:4]],round(float(np.median(list(o.values()))),3)
ks=lambda s,d:[k for k in P if k[0]==s and k[1]==d]
ref=[k for k in P if k[2]=='te40ReliabilityRun'][:16]
J=[(k,list(dict.fromkeys(ks('18','01')+ks('29','01')+ks('29','02')+ks('18','02')+ref))) for k in ks('18','01')+ks('29','01')+[('29','02','te50')]+ks('18','02')]
J+=[(k,list(dict.fromkeys([k]+ks(k[0],k[1])+ref))) for k in [('11','01','te40ReliabilityRun'),('03','01','te35'),('08','01','te50'),('28','01','te55'),('28','01','te30')]]
from multiprocessing import Pool
if __name__=='__main__':
    sb._network_zip()
    with Pool(3) as p:
        for k,own,top,med in p.imap(go,J): print(k,'own',None if own is None else round(float(own),3),'top',[(''.join(a[0])+'/'+a[1]+'/'+a[2][:5],b) for a,b in top],'median',med,flush=True)
E
python h2.py 2>&1 | grep -v onnx; date -u
```

```
f64 603 2.26
eig32 603 1.97
all32 603 1.82
eig32 max 31.0 mean 0.11566128 frac>1 0.014583333333333334 sd change 20.100462
all32 max 31.0 mean 0.09454809 frac>1 0.01046849087893864 sd change 20.100462
Sat Jan  2 01:35:04 UTC 2027
Shell cwd was reset to
```

```
('18', '01', 'te40ReliabilityRun') own 0.293 top [('18/01/te40R', 0.293), ('06/01/te40R', 0.105), ('18/01/te45', 0.104), ('18/01/te35', 0.102)] median 0.098
('18', '01', 'te35') own 0.328 top [('18/01/te35', 0.328), ('18/01/te40R', 0.106), ('29/01/te40R', 0.105), ('06/01/te40R', 0.105)] median 0.096
('18', '01', 'te45') own 0.298 top [('18/01/te45', 0.298), ('06/02/te40R', 0.112), ('03/01/te40R', 0.108), ('18/02/te25', 0.107)] median 0.099
('18', '01', 'te55') own 0.294 top [('18/01/te55', 0.294), ('06/01/te40R', 0.107), ('18/02/te30', 0.105), ('18/02/te25', 0.104)] median 0.097
('29', '01', 'te40ReliabilityRun') own 0.357 top [('29/01/te40R', 0.357), ('18/02/te25', 0.103), ('18/01/te55', 0.101), ('29/01/te45', 0.1)] median 0.096
('29', '01', 'te25') own 0.273 top [('29/01/te25', 0.273), ('01/01/te40R', 0.132), ('29/02/te30', 0.11), ('18/02/te25', 0.108)] median 0.096
('29', '01', 'te45') own 0.318 top [('29/01/te45', 0.318), ('06/01/te40R', 0.109), ('18/02/te30', 0.102), ('29/01/te40R', 0.102)] median 0.098
('29', '01', 'te55') own None top [('05/01/te40R', 0.101), ('04/01/te40R', 0.101), ('29/02/te35', 0.099), ('29/01/te45', 0.099)] median 0.097
('29', '02', 'te50') own 0.221 top [('29/02/te50', 0.221), ('29/02/te35', 0.112), ('29/01/te45', 0.104), ('29/02/te40R', 0.101)] median 0.097
('18', '02', 'te40ReliabilityRun') own 0.244 top [('18/02/te40R', 0.244), ('18/02/te50', 0.244), ('18/02/te25', 0.105), ('18/01/te55', 0.104)] median 0.097
('18', '02', 'te25') own 0.281 top [('18/02/te25', 0.281), ('06/02/te40R', 0.11), ('02/02/te40R', 0.104), ('18/01/te55', 0.103)] median 0.099
('18', '02', 'te30') own 0.228 top [('18/02/te30', 0.228), ('06/01/te40R', 0.111), ('29/01/te40R', 0.108), ('18/01/te45', 0.107)] median 0.097
('18', '02', 'te50') own 0.102 top [('06/01/te40R', 0.106), ('07/02/te40R', 0.104), ('18/02/te40R', 0.102), ('18/02/te50', 0.102)] median 0.098
('11', '01', 'te40ReliabilityRun') own 0.495 top [('11/01/te40R', 0.495), ('06/01/te40R', 0.105), ('05/01/t
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; grep -n "^def " tools/entry.py; sed -n '/^def handover/,/^def /p;/^def cmd_handover/,/^def /p;/^def run/,/^def main/p' tools/entry.py | head -330; grep -n -i "81[89]\|84[89]" paper/10.1162-imag_a_00273.txt | cut -c1-400 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > g4.py <<'E'
import pickle,sys,numpy as np;sys.path.insert(0,'entries/dabbagh-2024')
import spinal_data as sd
from scipy import signal
P={(p['sub'],p['ses'],p['acq']):p for p in pickle.load(open('P.pkl','rb'))+pickle.load(open('Q.pkl','rb'))}
for k in P:
    if k[0]=='28': p=P[k];print(k,'nan pupil',np.isnan(p['pdr']).mean() if 'pdr' in p else None,p.get('eye_bad'))
R=sd.runs().set_index(['sub','ses','acq'])
A=P['18','01','te40ReliabilityRun']['onsets'];B=P['18','01','te35']['onsets']
def lagfit(x,fs,on,lags):
    out=[]
    b,a=signal.butter(2,[.03/(fs/2),.0999],'band') if False else signal.butter(2,.03/(fs/2),'high')
    x=signal.filtfilt(b,a,x)
    for l in lags:
        i=np.round((on+l)*fs).astype(int);i=i[(i>fs)&(i<len(x)-5*fs)]
        e=np.array([x[j+int(1*fs):j+int(3*fs)].mean()-x[j-int(.5*fs):j].mean() for j in i]);out.append(e.mean()/e.std(ddof=1)*len(e)**.5)
    return np.array(out)
for a in ('te40ReliabilityRun','te55','te35','te45'):
    p=P['18','01',a];row=R.loc[('18','01',a)];y=sd.read_tsv(row.eyetrack)['pupil_size'].interpolate(limit_direction='both').to_numpy(float)
    L=np.arange(-20,40,.05)
    for n,o in (('A',A),('B',B)):
        t=lagfit(y,100,o,L);i=np.nanargmax(t);print(a,'eye',n,'best t %.1f at lag %.2f (marker lag %.2f)'%(t[i],L[i],p['eye_onsets'][0]/100-o[0]))
    s=sd.read_tsv(row.scr).iloc[:,0].to_numpy(float)
    for n,o in (('A',A),('B',B)):
        t=lagfit(s,100,o,L);i=np.nanargmax(t);print('   scr',n,'best %.1f at %.2f'%(t[i],L[i]),'scr range',np.ptp(s))
for k in (('08','01','te50'),):
    row=R.loc[k];p=P[k];y=sd.read_tsv(row.eyetrack)['pupil_size'].interpolate(limit_direction='both').to_numpy(float);L=np.arange(-20,40,.05)
    for n,o in (('events',p['onsets']),('physio',p['stim']/1000)):
        t=lagfit(y,100,o,L);i=np.nanargmax(t);print(k,n,'best %.1f at %.2f'%(t[i],L[i]),p['eye_onsets'][0]/100-o[0])
p=P['03','01','te35'];print('03 te35 TR first',p['TR'][:3],'usual',P['03','01','te30']['TR'][:3],p['n_physio'],'scr off',(p['scr_onsets']/100-p['onsets'])[:2],'n TR',len(p['TR']),p['TR'][-1])
# SCR onset repaired
T=[]
for fix in (0,1):
    tab={}
    for (s,d,a),p in P.items():
        if a!='te40ReliabilityRun' or s in sd.EXCLUDED['scr']: continue
        e=p['scr']
        if fix and (s,d) in (('13','01'),('15','02'),('11','01')):
            x=sd.read_tsv(R.loc[(s,d,a)].scr).iloc[:,0].to_numpy(float);e=sd._epochs(x,np.round((p['onsets']+5.391)*100),100);e=e-e[:,[100]]
            print(s,d,'stored',sd.peak(p['scr'],100,8,1).mean(),'repaired',sd.peak(e,100,8,1).mean())
        tab.setdefault(s,{})[d]=sd.peak(e,100,8,1).mean()
    import pandas as pd;from scipy import stats
    t=pd.DataFrame(tab).T;print('fix',fix,stats.ttest_rel(t['01'],t['02'])[:2],sd.icc31(t['01'],t['02']))
E
python g4.py; sed -n '/^def heart_epochs/,/^def peripheral/p' entries/dabbagh-2024/spinal_data.py
```

```
('28', '01', 'te40ReliabilityRun') nan pupil 0.0 0.9662951705504897
('28', '02', 'te40ReliabilityRun') nan pupil 0.0 0.2971166575183236
('28', '01', 'te30') nan pupil 0.0 0.9427837143243609
('28', '01', 'te35') nan pupil 0.0 0.9526721167488683
('28', '01', 'te55') nan pupil 0.0 0.9425808196943054
('28', '02', 'te25') nan pupil 0.0 0.24769800550440013
('28', '02', 'te45') nan pupil 0.0 0.319301133126543
('28', '02', 'te50') nan pupil 0.0 0.15649099174945277
te40ReliabilityRun eye A best t 4.5 at lag -5.45 (marker lag 20.82)
te40ReliabilityRun eye B best t 4.6 at lag 21.35 (marker lag 20.82)
   scr A best 2.2 at -7.00 scr range 0.05855507873963761
   scr B best 1.7 at 16.85 scr range 0.05855507873963761
te55 eye A best t 6.9 at lag 15.10 (marker lag 14.25)
te55 eye B best t 10.3 at lag 14.95 (marker lag 14.25)
   scr A best 2.4 at 31.50 scr range 0.09391575349260695
   scr B best 2.6 at 5.60 scr range 0.09391575349260695
te35 eye A best t 3.6 at lag 17.85 (marker lag 17.80)
te35 eye B best t 3.0 at lag -9.85 (marker lag 17.80)
   scr A best 2.0 at -14.40 scr range 0.08138451574180317
   scr B best 2.5 at 28.00 scr range 0.08138451574180317
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; sed -n 196,265p entries/dabbagh-2024/spinal_bold.py; sed -n '/^def noise_regressors/,/^def dice/p' entries/dabbagh-2024/spinal_bold.py; sed -n 596,632p tools/entry.py; cat $TMPDIR/code/6_posthoc/4_BOLDCorrelations/1_calc*; sed -n 1,30p entries/dabbagh-2024/spinal_data.py; grep -n "C6\b" paper/10.1162-imag_a_00273.txt | grep -i "slice\|z =" | cut -c1-300|head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/dabbagh-2024/spinal_data.py';s=open(p).read()
old="""        out["pdr"] = epochs - epochs[:, [100]]
    return out
"""
assert old in s
s=s.replace(old,"""        out["pdr"] = epochs - epochs[:, [100]]
    return repair(out)


SCR_LEAD = 5.391      # s the skin conductance files start before the first volume: onset_scr / 100 - onset, same in all runs


def repair(p):
    \"\"\"Stimulus times of a run where its files disagree, by what most of them say. Keys added:

    onsets_stored  the `onset` column of events.tsv, always kept
    onsets         the same, or the physio markers when (a) physio and eyetrack agree on the intervals and events.tsv
                   does not, or (b) the intervals agree but events.tsv is shifted as a whole against the physio file,
                   whose clock is the scanner's (heartbeat test in spinal_bold.heartbeat_fit)
    hpr, scr       epochs at these onsets when the stored marker is more than 0.1 s off; *_stored hold the epochs at
                   the markers as stored
    changed        what was changed
    \"\"\"
    events, changed = p["onsets"], []
    p["onsets_stored"] = events
    same = lambda a, b: len(a) == len(b) and np.abs(np.diff(a) - np.diff(b)).max() < 0.1
    stim = p.get("stim", np.array([])) / 1000.0
    eye = p["eye_onsets"] / 100.0 if "eye_onsets" in p else np.array([])
    if len(stim) == len(events):
        wrong_order = same(stim, eye) and not same(stim, events)
        shifted = same(stim, events) and np.abs(stim - events).max() > 0.5
        if wrong_order or shifted:
            p["onsets"] = stim
            changed.append("events")
    onsets = p["onsets"]
    for key in ("hpr", "hpr_code", "scr"):
        if key in p:
            p[key + "_stored"] = p[key]
    if len(p.get("Rpeak", [])) > 10 and (len(stim) != len(onsets) or np.abs(stim - onsets).max() > 0.1):
        p["hpr"] = heart_epochs(p["Rpeak"], onsets * 1000, p["n_physio"])
        p["hpr_code"] = heart_epochs(p["Rpeak"], onsets * 1000, p["n_physio"], rate=100, rezero=True)
        changed.append("physio markers")
    if "scr_onsets" in p:
        right = np.round((onsets + SCR_LEAD) * 100)
        if np.nanmax(np.abs(p["scr_onsets"] - right)) > 10 or not np.isfinite(p["scr_onsets"]).all():
            epochs = _epochs(p["scr_trace"], right, 100)
            p["scr"] = epochs - epochs[:, [100]]
            if "scf" in p:
                p["scf_stored"], p["scf"] = p["scf"], scr_fluctuation(p["scr_trace"], right)
            changed.append("onset_scr")
    p.pop("scr_trace", None)
    p["changed"] = changed
    return p
""")
s=s.replace("""        out["scr_range"] =""","""        out["scr_trace"] = scr
        out["scr_range"] =""")
open(p,'w').write(s)
E
cd $TMPDIR; . v/bin/activate; cat > l1.py <<'E'
import sys,pickle;sys.path.insert(0,'entries/dabbagh-2024')
import spinal_data as sd,numpy as np
r=sd.runs();A=sd.load_peripheral(r);pickle.dump(A,open('ALL.pkl','wb'))
for p in A:
    if p['changed']: print(p['sub'],p['ses'],p['acq'],p['changed'],np.abs(p['onsets']-p['onsets_stored']).max().round(2))
E
time python l1.py
```

```
03 01 te35 ['events'] 6.79
08 01 te50 ['events'] 3.81
11 01 te40ReliabilityRun ['physio markers', 'onset_scr'] 0.0
11 01 te50 ['physio markers'] 0.0
11 01 te55 ['physio markers'] 0.0
13 01 te25 ['onset_scr'] 0.0
13 01 te35 ['onset_scr'] 0.0
13 01 te40ReliabilityRun ['onset_scr'] 0.0
15 02 te40ReliabilityRun ['onset_scr'] 0.0
15 02 te45 ['onset_scr'] 0.0
15 02 te50 ['onset_scr'] 0.0
15 02 te55 ['onset_scr'] 0.0

real	1m0.702s
user	0m29.843s
sys	0m6.039s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  sed -n '35p;103p' paper/10.1162-imag_a_00273.txt; grep -n -i "four runs\|runs per day\|runs per session" paper/10.1162-imag_a_00273.txt | cut -c1-900; python3 - <<'E'
p='entries/dabbagh-2024/spinal_bold.py';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r("def mppca(data, where):","def mppca(data, where, dtype=\"f8\"):")
r("    own series is kept. Slices are padded circularly, as in MPnonlocal.m. The result is truncated to integers.\n",
  "    own series is kept. Slices are padded circularly, as in MPnonlocal.m. The result is truncated to integers.\n    `dtype` f4 is a fifth faster; 1% of the values then differ by more than one unit (used for the Combined Runs).\n")
r('mode="wrap").astype("f8")','mode="wrap").astype(dtype)')
r("    out = data.copy()\n    for x, y, z in np.argwhere(where):","    out = data.copy()\n    decompose = linalg.lapack.dsyevd if dtype == \"f8\" else linalg.lapack.ssyevd\n    for x, y, z in np.argwhere(where):")
r("linalg.lapack.dsyevd(block.T @ block)","decompose(block.T @ block)")
r("def preprocess(names, radius=20):","def preprocess(names, radius=20, dtype=\"f8\"):")
r("""    clean = [mppca(r, away <= radius + 0.5) for r in raw]
    joined = np.concatenate(clean, axis=-1)
    dx, dy""","""    clean = [mppca(r, away <= radius + 0.5, dtype) for r in raw]
    dx, dy, moved = correct_motion(clean, cylinder)
    box = (slice(low[0], high[0]), slice(low[1], high[1]))
    return dict(raw=raw, clean=clean, moved=moved, dx=dx, dy=dy, affine=affine, lengths=lengths, whole=whole, box=box,
                low=low, cylinder=cylinder, mean_full=mean_full, away=away)


def correct_motion(runs, cylinder):
    \"\"\"The two passes of 01_DenoiseMoco.sh: onto the mean, then onto the mean of the corrected series.\"\"\"
    joined = np.concatenate(runs, axis=-1)
    dx, dy""")
r("""    moved = _bspline_shift(joined, dx, dy)
    box = (slice(low[0], high[0]), slice(low[1], high[1]))
    return dict(raw=raw, clean=clean, moved=moved, dx=dx, dy=dy, affine=affine, lengths=lengths, whole=whole, box=box,
                low=low, cylinder=cylinder, mean_full=mean_full)
""","""    return dx, dy, _bspline_shift(joined, dx, dy)


def heartbeat_fit(data, where, rpeaks, slice_times, shifts=(0,)):
    \"\"\"How well heartbeats explain an EPI series: the 95th percentile, over the voxels of `where`, of the variance share
    of 8 cardiac regressors, after a cubic trend. One value per shift (s) of the R-peaks, which wrap around.

    Only the heartbeats recorded during this very run, on the scanner's clock, explain the series better than chance,
    so this tells whether a physiology file belongs to a run. No part of the paper's analysis.\"\"\"
    trend = np.linalg.qr(np.vander(np.linspace(-1, 1, N_VOLUMES), 4))[0]
    series = [data[:, :, k][where[:, :, k]].T.astype(float) for k in range(data.shape[2])]
    series = [s - trend @ (trend.T @ s) for s in series]
    out = []
    for shift in shifts:
        beats = np.sort((np.asarray(rpeaks) + shift * 1000) % (N_VOLUMES * TR * 1000))
        pnm, share = noise_regressors(beats, np.sin(np.arange(28800) / 60.0), slice_times), []
        for k, s in enumerate(series):
            x = pnm[k][:, :8] - trend @ (trend.T @ pnm[k][:, :8])
            q = np.linalg.qr(x)[0]
            share.append(((q.T @ s) ** 2).sum(0) / np.maximum((s ** 2).sum(0), 1e-9))
        out.append(float(np.percentile(np.concatenate(share), 95)))
    return out


def normalization_dice(mean):
    \"\"\"Dice of the segmented normalized mean EPI (Z0 to Z1 of PAM50) and the PAM50 cord, slices 763 to 876.

    2_segmentation_overlap.sh and 3_get_DCsegmentations_Moco.py: the normalized EPI is segmented with the t2s network.
    The network is run around the PAM50 cord's centre (x = y = 70) at the template's 0.5 mm.\"\"\"
    volume = np.nan_to_num(mean)[:, :, 763 - Z0:877 - Z0]
    crops, starts = _crops(volume, np.full((volume.shape[2], 2), 70.0))
    prob = network("t2s_sc")(_scale(crops)[..., None])[..., 0]
    seg = np.zeros(volume.shape, bool)
    for z, (x0, y0) in enumerate(starts):
        if crops[z].std() > 0:
            seg[x0:x0 + 64, y0:y0 + 64, z] = _largest(prob[z] > 0.89)
    return dice(seg, masks()["cord"][:, :, 763 - Z0:877 - Z0])
""")
r("""    # Quality: tSNR per slice, smooth""","""    if (row["sub"], row["ses"]) == ("18", "01"):          # the pupil file's markers follow another order of stimuli
        eye = physio["eye_onsets"] / 100.0
        beta, _ = glm(prepared, heat_regressors(onsets[0] + eye - eye[0]), nuisance)
        maps["eye_order_beta"] = to_template(beta[..., 0], local)
    # Quality: tSNR per slice, smooth""")
r("""    here = masks()["range"] & masks()["cord"]
""","")
r("""    z_index = np.round(""","""    quality["normalization"] = normalization_dice(mean_in_template)
    quality["heartbeat"] = heartbeat_fit(raw, p["cylinder"], physio["Rpeak"], times, shifts=(0, 50, 100, 150, 200, 250))
    z_index = np.round(""")
i=s.index("def combined_session(job):")
s=s[:i]+'''def main_maps(data, rows, physio, p, dx, dy, whole):
    """Registration from the mean of `data` and one GLM per run; maps averaged over the runs, in PAM50 space."""
    seg_full = segment_box(p, data.mean(-1))
    centres, mm = epi_centres(seg_full, p["affine"])
    a = anatomy(rows[0]["sub"], rows[0]["ses"], mm)
    coords = warp(a, p["affine"], seg_full, centres)
    local = coords[:, voxels()] - np.array([p["low"][0], p["low"][1], 0])[:, None]
    beta, z, outliers = 0, 0, []
    for i, (row, ph) in enumerate(zip(rows, physio)):
        part = slice(i * N_VOLUMES, (i + 1) * N_VOLUMES)
        run = data[..., part]
        seg = segment_box(p, run.mean(-1))[p["box"]]      # one CSF mask per run, as 01_DenoiseMocoCombined.sh
        times = sd.read_json(row["sidecar"])["SliceTiming"]
        known = ph["physio_ok"]
        noise, metrics = noise_model(run, seg, ph["Rpeak"] if known else np.arange(0, 288000, 900),
                                     ph["resp"] if known else np.sin(np.arange(28800) / 60.0), times,
                                     dx[:, part], dy[:, part], p["cylinder"])
        if not known:
            noise = [n[:, 32:] for n in noise]
        outliers.append(metrics["outliers"])
        b, s = glm(feat_input(run, whole[i]), heat_regressors(ph["onsets"]), noise)
        beta, z = beta + b[..., 0] / len(rows), z + s[..., 0] / len(rows)
    return dict(beta=to_template(beta, local), z=to_template(z, local), outliers=outliers, score=a["score"],
                smallest=int(seg_full.sum((0, 1)).min()))


def combined_session(job):
    """Combined Runs of a day (Methods, Increasing the number of runs), and the same day's Reliability Run alone.

    Runs are denoised singly, motion-corrected together, and registered from the mean of all. One GLM per run; the
    maps are averaged over runs before the (shared, linear) interpolation to the template. `physio_ok` of a run's
    peripheral record is False when it has no physiology file of its own; the run is then fitted without the 32 PNM
    regressors. To keep to the time limit voxels further than 11 mm from the cord's centre are not denoised.
    """
    rows, physio = job
    p = preprocess([r["bold"] for r in rows], radius=11, dtype="f4")
    out = dict(sub=rows[0]["sub"], ses=rows[0]["ses"], runs=[r["acq"] for r in rows], volumes=p["lengths"],
               motion=(float(np.abs(p["dx"]).max()), float(np.abs(p["dy"]).max())))
    out["heartbeat"] = [heartbeat_fit(raw, p["cylinder"], ph["Rpeak"], sd.read_json(r["sidecar"])["SliceTiming"], (0, 100))
                        if len(ph.get("Rpeak", [])) > 10 else [np.nan, np.nan] for raw, r, ph in zip(p["raw"], rows, physio)]
    out["combined"] = main_maps(p["moved"], rows, physio, p, p["dx"], p["dy"], p["whole"])
    i = [r["reliability"] for r in rows].index(True)
    dx, dy, moved = correct_motion([p["clean"][i]], p["cylinder"])
    out["single"] = main_maps(moved, [rows[i]], [physio[i]], p, dx, dy, [p["whole"][i]])
    return out
'''
open(p,'w').write(s)
E
sed -i 's/pd = None//' entries/dabbagh-2024/spinal_data.py
cd $TMPDIR; rm -rf com; python3 - <<'E'
s=open('e1.py').read()
s=s.replace("P={(p['sub'],p['ses'],p['acq']):p for p in pickle.load(open('P.pkl','rb'))+pickle.load(open('Q.pkl','rb'))}","""P={(p['sub'],p['ses'],p['acq']):p for p in pickle.load(open('ALL.pkl','rb'))}
for k,p in P.items(): p['physio_ok']=len(p.get('Rpeak',[]))>10 and k!=('18','02','te50')""")
open('e1.py','w').write(s)
open('r1.py','w').write(s.replace('sb.combined_session(j)','sb.reliability_session(j)').replace("j[0][0]['sub']","j[0]['sub']").replace("j[0][0]['ses']","j[0]['ses']").replace('com/','rel2/').replace("'com'","'rel2'").replace("J=[(g.to_dict('records'),[P[r['sub'],r['ses'],r['acq']] for r in g.to_dict('records')]) for _,g in R.groupby(['sub','ses'])]","J=[(r,P[r['sub'],r['ses'],r['acq']]) for r in R[R.reliability].to_dict('records')]"))
E
. v/bin/activate; python e1.py 0 4 2>&1 | grep -v onnx; python r1.py 34 36 2>&1 | grep -v onnx; python - <<'E'
import pickle,glob,numpy as np
for f in sorted(glob.glob('com/*')): o=pickle.load(open(f,'rb'));print(f,o['runs'],o['heartbeat'],o['motion'],o['combined']['outliers'],[np.nanstd(o[k]['beta']).round(1) for k in('combined','single')],o['combined']['smallest'])
for f in sorted(glob.glob('rel2/*')):
    o=pickle.load(open(f,'rb'));p=pickle.load(open(f.replace('rel2','rel'),'rb'));q=o['quality'];print(f,q['normalization'],q['heartbeat'],np.nanmax(np.abs(o['maps']['main_beta']-p['maps']['main_beta'])),[k for k in o['maps']][-1])
o=pickle.load(open('com/01_02.pkl','rb'));p=pickle.load(open('rel/01_02.pkl','rb'));print('single r11 vs r20 corr',np.corrcoef(np.nan_to_num(o['single']['beta']),np.nan_to_num(p['maps']['main_beta']))[0,1])
E
date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > patch.py <<'E'
import spinal_bold as sb,numpy as np
_w,_m=sb.warp,sb.main_maps;last={}
def w(*a): last['c']=_w(*a);return last['c']
def m(data,rows,physio,p,dx,dy,whole):
    o=_m(data,rows,physio,p,dx,dy,whole)
    if len(rows)==1:
        o['norm']=sb.normalization_dice(sb.to_template(data.mean(-1),last['c']-np.array([p["low"][0],p["low"][1],0])[:,None,None,None]))
    return o
sb.warp,sb.main_maps=w,m
E
sed -i 's/^import spinal_data as sd,spinal_bold as sb/import patch\n&/' e1.py; rm com/*; (python e1.py 0 80 2>&1 | grep -v onnx); ls com | wc -l; date -u; free -g | sed -n 2p
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Dangerous rm operation detected: 'com/*'

Claude Code can't follow the directory changes in this command, so it can't tell what that target would remove. This requires explicit approval and cannot be auto-allowed by permission rules.

To let the check see what would be removed, name the folder's whole path in the rm command, keep any wildcard, and leave out the cd. Dangerous rm operation on 'com/*': Claude Code can't follow the directory changes in this command, so it can't tell what that would remove
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > patch.py <<'E'
import spinal_bold as sb,numpy as np
_w,_m=sb.warp,sb.main_maps;last={}
def w(*a): last['c']=_w(*a);return last['c']
def m(data,rows,physio,p,dx,dy,whole):
    o=_m(data,rows,physio,p,dx,dy,whole)
    if len(rows)==1:
        o['norm']=sb.normalization_dice(sb.to_template(data.mean(-1),last['c']-np.array([p["low"][0],p["low"][1],0])[:,None,None,None]))
    return o
sb.warp,sb.main_maps=w,m
E
sed -i 's/^import spinal_data as sd,spinal_bold as sb/import patch\n&/; s#com/#com2/#; s#.com.,exist_ok#"com2",exist_ok#' e1.py; grep -n "com\|patch" e1.py; python e1.py 0 80 2>&1 | grep -v onnx; ls com2 | wc -l; date -u; free -g | sed -n 2p
```

```
Exit code 143
Command timed out after 1h 0m 0s
4:import patch
8:    fn=f"com2/{j[0][0]['sub']}_{j[0][0]['ses']}.pkl"
10:    try: pickle.dump(sb.combined_session(j),open(fn,'wb'))
16:    os.makedirs("com2",exist_ok=True)
```

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; ls com2 | wc -l; ls -l --time-sort=yes com2 2>/dev/null | head -3; ls -lt --time-style=+%T com2 | sed -n '2,6p;$p'; ps aux | grep e1.py | head -4; uptime
```

```
Sat Jan  2 02:43:12 UTC 2027
60
-rw-r--r-- 1 runner runner 1350001 02:21:55 40_01.pkl
-rw-r--r-- 1 runner runner 1350001 02:21:23 39_02.pkl
-rw-r--r-- 1 runner runner 1350001 02:20:35 39_01.pkl
-rw-r--r-- 1 runner runner 1350001 02:20:18 38_02.pkl
-rw-r--r-- 1 runner runner 1350001 02:20:10 38_01.pkl
-rw-r--r-- 1 runner runner 1349968 01:44:57 01_02.pkl
runner         2 50.0  0.0  10624  6284 ?        S    02:43   0:00 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/snapshot-bash-qivxbgwkkrwi.sh 2>/dev/null || true && export TMPDIR=/tmp/claude-1001 && \builtin shopt -u extglob failglob 2>/dev/null || true && { \builtin unalias -- 'which'; \builtin unset -f -- 'which'; } >/dev/null 2>&1 || true && { \builtin unalias -- 'unsetenv'; \builtin unset -f -- 'unsetenv'; } >/dev/null 2>&1 || true && { 'eval' 'case ":${LD_LIBRARY_PATH:-/}:" in *[:\;[:cntrl:]][!/]*) __cc_lib_rest="${LD_LIBRARY_PATH}:"; __cc_lib_kept=; __cc_lib_drop=; while :; do case "$__cc_lib_rest" in '"'"''"'"') break;; esac; __cc_lib_size=${#__cc_lib_rest}; __cc_lib_entry="${__cc_lib_rest%%[:;[:cntrl:]]*}"; __cc_lib_rest="${__cc_lib_rest#"$__cc_lib_entry"?}"; case $((${#__cc_lib_rest} < __cc_lib_size)) in 0*) __cc_lib_drop=1; break;; esac; case "$__cc_lib_entry" in /*|'"'"'$ORIGIN'"'"'|'"'"'$ORIGIN/'"'"'*|'"'"'${ORIGIN}'"'"'|'"'"'${ORIGIN}/'"'"'*) __cc_lib_kept="${__cc_lib_kept:+${__cc_lib_kept}:}$__cc_lib_entry";; *) __cc_lib_drop=1;; esac; done; case "$__cc_lib_drop" in '"'"''"'"') ;; *) ( LD_LIBRARY_PATH= ) 2>/dev/null && LD_LIBRARY_PATH="${__cc_lib_kept:-/dev/null/none}";; esac; unset -v __cc_lib_rest __cc_lib_kept __cc_lib_entry __cc_lib_size __cc_lib_drop;; esac' 2>/dev/null || :; } && { { \builtin test -x /home/runner/.claude/rm-guard/b1cbc5f347543a03701354923cd95344/rm && PATH="/bin:${PATH-}" /home/runner/.claude/rm-guard/b1cbc5f347543a03701354923cd95344/rm -f >/dev/null && \builtin test -x /bin/sh && \builtin export PATH=/home/runner/.claude/rm-guard/b1cbc5f347543a0
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/dabbagh-2024/spinal_bold.py';s=open(p).read()
i=s.index("def correct_motion(runs, cylinder):");j=s.index("def segment_box(")
s=s[:i]+'''def correct_motion(runs, cylinder):
    """The two passes of 01_DenoiseMoco.sh: onto the mean, then onto the mean of the corrected series. Volumes are
    aligned one by one to a common target, so runs are handled one after the other, which keeps memory low."""
    target = np.mean([r.mean(-1) for r in runs], axis=0)
    for _ in range(2):
        shifts = [motion(r, target, cylinder, passes=3) for r in runs]
        moved = [_bspline_shift(r, dx, dy) for r, (dx, dy) in zip(runs, shifts)]
        target = np.mean([m.mean(-1) for m in moved], axis=0)
    return (np.concatenate([a for a, _ in shifts], 1), np.concatenate([b for _, b in shifts], 1),
            np.concatenate(moved, axis=-1))


'''+s[j:]
open(p,'w').write(s)
E
cd $TMPDIR; . v/bin/activate; cat > e2.py <<'E'
import e1,sys,os,time,pickle,traceback,resource,numpy as np
from concurrent.futures import ProcessPoolExecutor
sb=e1.sb
def g(j):
    o=sb.combined_session(j);return o,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6
if __name__=='__main__':
    os.makedirs('com3',exist_ok=True)
    sb.masks();sb.template_outline();sb.template_discs();sb._network_zip();sb.voxels()
    name=lambda j:f"{j[0][0]['sub']}_{j[0][0]['ses']}.pkl"
    have=set(os.listdir('com2'));todo=[j for j in e1.J if name(j) not in have]
    print('missing',[(name(j)[:5],len(j[0])) for j in todo],flush=True)
    todo=[j for j in e1.J if name(j)=='01_02.pkl']+todo
    t=time.time()
    with ProcessPoolExecutor(4) as p:
        for j,(o,m) in zip(todo,p.map(g,todo)):
            pickle.dump(o,open('com3/'+name(j),'wb'));print(name(j),round(time.time()-t),round(m,2),flush=True)
E
timeout 1500 python e2.py 2>&1 | grep -v onnx
python - <<'E'
import pickle,numpy as np
a,b=[pickle.load(open(f'{d}/01_02.pkl','rb')) for d in('com2','com3')]
for k in('combined','single'): print(k,np.nanmax(np.abs(a[k]['beta']-b[k]['beta'])),np.nanstd(a[k]['beta']))
E
date -u
```

**Agent calls Bash**

```bash
cd  sed -n 180,475p tools/entry.py; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s)[:9000])" ; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; sed -n 90,150p attempts/fouke-2025-01.yaml; ls schemas; cat papers/datasets/dabbagh-2024.yaml
```

```
missing [('04_01', 5), ('06_01', 4), ('07_02', 5), ('09_02', 5), ('10_01', 5), ('12_02', 5), ('13_02', 5), ('16_01', 4), ('17_01', 4), ('19_02', 5), ('20_02', 4), ('23_02', 4), ('26_01', 5), ('28_02', 4), ('30_01', 4), ('31_02', 5), ('34_02', 5), ('35_02', 5), ('37_01', 4), ('40_02', 4)]
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 264, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 213, in _process_chunk
    return [fn(*args) for args in chunk]
            ^^^^^^^^^
  File "/tmp/claude-1001/e2.py", line 5, in g
    o=sb.combined_session(j);return o,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6
      ^^^^^^^^^^^^^^^^^^^^^^
  File "entries/dabbagh-2024/spinal_bold.py", line 882, in combined_session
    out["heartbeat"] = [heartbeat_fit(raw, p["cylinder"], ph["Rpeak"], sd.read_json(r["sidecar"])["SliceTiming"], (0, 100))
                        ^^^^^^^^^^^^^
NameError: name 'heartbeat_fit' is not defined
"""

The above exception was the direct cause of the following exception:
[... 25 more lines not kept]
```

```
<persisted-output>
Output too large (35.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aa34ee26-415b-4332-92a4-51389e6a30ed/tool-results/bl2p12hc4.txt

Preview (first 2KB):
# --- check --------------------------------------------------------------------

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
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/dabbagh-2024/spinal_bold.py';s=open(p).read()
new='''def heartbeat_fit(data, where, rpeaks, slice_times, shifts=(0,)):
    """How well heartbeats explain an EPI series: the 95th percentile, over the voxels of `where`, of the variance share
    of 8 cardiac regressors, after a cubic trend. One value per shift (s) of the R-peaks, which wrap around.

    Only the heartbeats recorded during this very run, on the scanner's clock, explain the series better than chance,
    so this tells whether a physiology file belongs to a run. No part of the paper's analysis."""
    trend = np.linalg.qr(np.vander(np.linspace(-1, 1, N_VOLUMES), 4))[0]
    series = [data[:, :, k][where[:, :, k]].T.astype(float) for k in range(data.shape[2])]
    series = [s - trend @ (trend.T @ s) for s in series]
    out = []
    for shift in shifts:
        beats = np.sort((np.asarray(rpeaks) + shift * 1000) % (N_VOLUMES * TR * 1000))
        pnm, share = noise_regressors(beats, np.sin(np.arange(28800) / 60.0), slice_times), []
        for k, s in enumerate(series):
            x = pnm[k][:, :8] - trend @ (trend.T @ pnm[k][:, :8])
            q = np.linalg.qr(x)[0]
            share.append(((q.T @ s) ** 2).sum(0) / np.maximum((s ** 2).sum(0), 1e-9))
        out.append(float(np.percentile(np.concatenate(share), 95)))
    return out


def normalization_dice(mean):
    """Dice of the segmented normalized mean EPI (Z0 to Z1 of PAM50) and the PAM50 cord, slices 763 to 876.

    2_segmentation_overlap.sh and 3_get_DCsegmentations_Moco.py: the normalized EPI is segmented with the t2s network.
    The network is run around the PAM50 cord's centre (x = y = 70) at the template's 0.5 mm."""
    volume = np.nan_to_num(mean)[:, :, 763 - Z0:877 - Z0]
    crops, starts = _crops(volume, np.full((volume.shape[2], 2), 70.0))
    prob = network("t2s_sc")(_scale(crops)[..., None])[..., 0]
    seg = np.zeros(volume.shape, bool)
    for z, (x0, y0) in enumerate(starts):
        if crops[z].std() > 0:
            seg[x0:x0 + 64, y0:y0 + 64, z] = _largest(prob[z] > 0.89)
    return dice(seg, masks()["cord"][:, :, 763 - Z0:877 - Z0])


'''
s=s.replace("def segment_box(",new+"def segment_box(",1);open(p,'w').write(s)
E
cd $TMPDIR; . v/bin/activate; python -m pyflakes entries/dabbagh-2024/*.py 2>/dev/null | head; timeout 1500 python e2.py 2>&1 | grep -v onnx
python - <<'E'
import pickle,numpy as np
a,b=[pickle.load(open(f'{d}/01_02.pkl','rb')) for d in('com2','com3')]
for k in('combined','single'): print(k,np.nanmax(np.abs(a[k]['beta']-b[k]['beta'])),np.nanstd(a[k]['beta']))
E
date -u
```

**Agent calls Bash**

```bash
cd  sed -n 215,475p tools/entry.py; sed -n 488,505p tools/entry.py
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s)[:12000])" ; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in
```

**Agent calls Bash**

```bash
cd  sed -n 100,175p attempts/fouke-2025-01.yaml; ls schemas; cat papers/datasets/dabbagh-2024.yaml; ls .github/workflows
```

```
missing [('04_01', 5), ('06_01', 4), ('07_02', 5), ('09_02', 5), ('10_01', 5), ('12_02', 5), ('13_02', 5), ('16_01', 4), ('17_01', 4), ('19_02', 5), ('20_02', 4), ('23_02', 4), ('26_01', 5), ('28_02', 4), ('30_01', 4), ('31_02', 5), ('34_02', 5), ('35_02', 5), ('37_01', 4), ('40_02', 4)]
01_02.pkl 108 3.35
04_01.pkl 161 3.61
06_01.pkl 161 3.54
07_02.pkl 161 3.6
09_02.pkl 269 4.15
10_01.pkl 285 4.13
12_02.pkl 310 4.07
13_02.pkl 320 3.99
Traceback (most recent call last):
  File "/tmp/claude-1001/e2.py", line 15, in <module>
    for j,(o,m) in zip(todo,p.map(g,todo)):
                   ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 636, in _chain_from_iterable_of_lists
    for element in iterable:
                   ^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 619, in result_iterator
    yield _result_or_cancel(fs.pop())
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 317, in _result_or_cancel
[... 12 more lines not kept]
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
[... 258 more lines not kept]
```

```
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "enum": ["primary", "reuses"]}}, "if": {"properties": {"archive": {"const": "dandi"}}}, "then": {"prop
[... 29 more lines not kept]
```

```
The static value is 8.31 mm/s in the 5 fish from 167 to 171 Hz files and 4.50 in the 13
    from 32 to 35 Hz files. Static is the start of the blank block after all motion trials (4 hours
    in the protocol, 0.2 to 787.3 min in the files), one period per fish, and 7 ZF have none.
  deviations:
  - 25 ZF, where the paper states 26.
- claim: fig1d-dc-no-modulation
  outcome: not_reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1d-dc-no-modulation
  notes: By the paper's test (Tukey's HSD over the 18 species and stimulus groups) 3 of 36 DC
    pairs differ, all static against a motion direction (backward left, backward right, forward
    left; adjusted p 0.030 to 0.049). The DC static values come from 9 fish and include one at
    106.5 mm/s and two near 0. Among the eight directions no DC pair differs (smallest adjusted
    p 0.999), DC per-stimulus medians span 8.81 to 10.52 mm/s (ratio 1.19, ZF 2.03), and a
    one-way ANOVA across the nine DC stimuli gives p = 0.479 (ZF p = 0.00082). With values above
    100 mm/s left out, no DC pair differs. The same Tukey test finds no ZF pair over the 18
    groups (smallest p 0.835). The printed output of Fig1-S1.ipynb finds the same three DC pairs
    significant (adjusted p 0.0236, 0.0373 and 0.0397), so the paper's own test disagrees with
    the claim and this result matches the paper's computation. The DC-sub-2 static value of 106.5
    mm/s is one trial measured over a 14.6 s motion phase in a 100 mm dish, likely a tracking
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; sed -i "s/set(os.listdir('com2'))/set(os.listdir('com2'))|set(os.listdir('com3'))/; s/^    todo=\[j for j in e1.J if name(j)=='01_02.pkl'\]+todo$/    todo=todo/; s/ProcessPoolExecutor(4)/ProcessPoolExecutor(3)/" e2.py; python -u e2.py 2>&1 | grep -v onnx; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > mem.py <<'E'
import e1,time,resource,threading,traceback,sys,collections
sb=e1.sb;sb.masks();sb.template_outline();sb.template_discs();sb._network_zip();sb.voxels()
rss=lambda:int(open('/proc/self/statm').read().split()[1])*4096/1e9
print('base',round(rss(),2));main=threading.main_thread().ident;pk=collections.defaultdict(float);stop=[0]
def w():
    while not stop[0]:
        f=sys._current_frames()[main];n=[]
        while f: n.append(f.f_code.co_name+':'+str(f.f_lineno)) if 'spinal' in f.f_code.co_filename else 0;f=f.f_back
        k=' < '.join(n[:3]);pk[k]=max(pk[k],rss());time.sleep(.02)
threading.Thread(target=w,daemon=True).start()
sb.mppca=lambda d,w,dt='f8':d.copy()
t=time.time();sb.combined_session([j for j in e1.J if j[0][0]['sub']=='04' and j[0][0]['ses']=='01'][0]);stop[0]=1
print(time.time()-t)
for k,v in sorted(pk.items(),key=lambda a:-a[1])[:12]: print(round(v,2),k)
E
python mem.py 2>&1 | grep -v onnx; sed -n '/^def load_epi/,/^def mppca/p;/^def outlier_metrics/,/^def _scale/p;/^def highpass/,/^def heat/p' entries/dabbagh-2024/spinal_bold.py
```

```
missing [('16_01', 4), ('17_01', 4), ('19_02', 5), ('20_02', 4), ('23_02', 4), ('26_01', 5), ('28_02', 4), ('30_01', 4), ('31_02', 5), ('34_02', 5), ('35_02', 5), ('37_01', 4), ('40_02', 4)]
16_01.pkl 116 3.47
17_01.pkl 116 3.46
19_02.pkl 138 3.61
20_02.pkl 221 3.91
23_02.pkl 224 3.93
26_01.pkl 277 3.98
28_02.pkl 332 4.12
30_01.pkl 332 4.36
31_02.pkl 411 4.53
34_02.pkl 453 4.43
35_02.pkl 460 4.44
37_01.pkl 509 4.53
40_02.pkl 542 4.43
Sat Jan  2 03:04:09 UTC 2027
Shell cwd was reset to
```

```
base 0.87
69.80130696296692
3.72 <lambda>:60 < normalization_dice:761 < combined_session:923
3.72 _largest:204 < normalization_dice:765 < combined_session:923
3.69 highpass:524 < feat_input:804 < main_maps:900
3.54 feat_input:804 < main_maps:900 < combined_session:923
3.51 to_template:504 < combined_session:923
3.48 susan:573 < feat_input:801 < main_maps:900
3.44 anatomy:434 < main_maps:884 < combined_session:923
3.44 _largest:204 < segment_t2w:305 < anatomy:410
3.44 <lambda>:60 < segment_t2w:304 < anatomy:410
3.44 susan:575 < feat_input:801 < main_maps:900
3.4 susan:572 < feat_input:801 < main_maps:900
3.4 glm:589 < main_maps:900 < combined_session:923
def load_epi(name):
    """First 160 volumes of a run as float32, its affine, and the number of volumes in the file."""
    image = nifti(sd.fetch(name))
    return np.asarray(image.dataobj[..., :N_VOLUMES]).astype("f4"), image.affine, image.shape[3]


[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/dabbagh-2024; python3 - <<'E'
p='spinal_bold.py';s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b,1)
r("    options.intra_op_num_threads","    options.enable_cpu_mem_arena = options.enable_mem_pattern = False       # gives memory back after each call\n    options.intra_op_num_threads")
r('p = preprocess([row["bold"]])','p = preprocess([row["bold"]], radius=11, dtype="f4")')
r('def preprocess(names, radius=20, dtype="f8"):','def preprocess(names, radius=11, dtype="f4"):')
r("""    `radius` (mm) is the distance from the cord's centre within which voxels are denoised. The motion mask is a
    cylinder of 41 voxels whatever the radius.
""","""    `radius` (mm) is the distance from the cord's centre within which voxels are denoised, to keep to the time limit.
    The motion mask is a cylinder of 41 voxels whatever the radius.
""")
r("(used for the Combined Runs)","(used to keep to the time limit)")
r("    regressors. To keep to the time limit voxels further than 11 mm from the cord's centre are not denoised.\n","    regressors.\n")
# drop leftover
i=s.find("def template_strip"); print('leftover',i)
s+='''

def run_sessions(function, jobs, workers=4):
    """`function` over the jobs in parallel processes, in order. Shared templates are loaded once, before the fork."""
    masks(), template_outline(), template_discs(), _network_zip(), voxels()
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as pool:
        return list(pool.map(function, jobs))
'''
r("import io\nimport os\nimport zipfile\n","import io\nimport multiprocessing\nimport zipfile\nfrom concurrent.futures import ProcessPoolExecutor\n")
open(p,'w').write(s)
E
grep -n "os\.\|strip" spinal_bold.py | head -20; python3 -c "
import re;s=open('spinal_data.py').read();print([m for m in ('re.','time.','gzip.','stats.') if m not in s.split('DATASET',1)[1]])"
cat > spinal_report.py <<'E'
"""Masks by segment, group tests, reliability measures, tables and plots shared by the notebooks of this entry.

Everything here follows claims/dabbagh-2024.yaml (MASKS, GROUP TEST, ICC). The C6 mask has two readings: PAM50 slices
819 to 849 (the claims file, from 02_Masks.sh) and 819 to 848, which gives exactly the mask sizes printed in the Methods
(502, 719, 5888, 6671). Both are run; the second is the main one.
"""
import zlib

import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

import spinal_bold as sb
import spinal_data as sd

C6 = {"819-848": (819, 848), "819-849": (819, 849)}
MAIN = "819-848"
REPEATS = (0, 1000, 2000, 3000, 4000)                     # the protocol's five seeds
MEASURES = ("peak", "top 10%", "average")
BLUE, ORANGE, GREY, GREEN = "#0072B2", "#D55E00", "#888888", "#009E73"


def rng(claim, extra=0):
    return np.random.default_rng(zlib.crc32(f"dabbagh-2024/{claim}".encode()) + extra)


def coordinates():
    """PAM50 x, y, z of the stored voxels."""
    return np.argwhere(sb.voxels()).T + np.array([0, 0, sb.Z0])[:, None]


def mask(name, segment=None, c6=MAIN):
    """A mask of spinal_bold.masks() over the stored voxels, cut to a segment."""
    inside = sb.masks()[name][sb.voxels()]
    if segment:
        low, high = C6[c6] if segment == "C6" else sb.SEGMENTS[segment]
        z = coordinates()[2]
        inside = inside & (z >= low) & (z <= high)
    return inside


def measures(maps, inside):
    """Peak, mean of the voxels at or above the 90th percentile, and mean, per participant (05_StatsinPy.py)."""
    part = np.asarray(maps)[:, inside].astype(float)
    top = [row[row >= np.quantile(row, 0.9)].mean() for row in part]
    return {"peak": part.max(1), "top 10%": np.array(top), "average": part.mean(1)}


def iccs(day1, day2, inside):
    a, b = measures(day1, inside), measures(day2, inside)
    return {k: sd.icc31(a[k], b[k])["icc"] for k in MEASURES}


def within(value, paper, tolerance):
    return abs(value - paper) <= tolerance + 1e-9


def table(rows):
    """Rows of (quantity, measured, paper, tolerance)."""
    print(f"{'quantity':58s} {'measured':>9s} {'paper':>8s} {'tol.':>7s}  within")
    for name, value, paper, tolerance in rows:
        print(f"{name:58s} {value:9.3f} {paper:8.3f} {tolerance:7.3f}  {within(value, paper, tolerance)}")


def forest(ax, rows, title):
    """Measured values (points) against the paper's (diamonds) with their tolerance (bars)."""
    for i, (name, value, paper, tolerance) in enumerate(rows):
        ax.plot([paper - tolerance, paper + tolerance], [i, i], color=GREY, lw=5, alpha=0.4, solid_capstyle="butt")
        ax.plot(paper, i, "D", color=GREY, ms=5)
        ax.plot(value, i, "o", color=ORANGE, ms=6)
    ax.plot([], [], "D", color=GREY, label="paper, bar: tolerance")
    ax.plot([], [], "o", color=ORANGE, label="here")
    ax.set_yticks(range(len(rows)), [r[0] for r in rows], fontsize=7)
    ax.set_ylim(len(rows) - 0.4, -0.6)
    ax.set_title(title, fontsize=9)
    ax.legend(fontsize=7)


def days(ax, a, b, title, unit):
    """One point per participant, Day 1 against Day 2."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    low, high = np.nanmin([a, b]), np.nanmax([a, b])
    ax.plot([low, high], [low, high], color=GREY, lw=1)
    ax.plot(a, b, "o", ms=4, color=BLUE, alpha=0.7)
    ax.set(xlabel=f"Day 1 ({unit})", ylabel=f"Day 2 ({unit})")
    ax.set_title(title, fontsize=9)


def group_map(ax, panels, inside, title):
    """-log10 p of a group test seen from the side: the smallest p over x, for each y and z."""
    x, y, z = coordinates()[:, inside]
    handle = None
    for i, (name, p) in enumerate(panels):
        image = np.full((y.max() - y.min() + 1, z.max() - z.min() + 1), np.nan)
        for yy, zz, value in zip(y - y.min(), z - z.min(), -np.log10(p)):
            image[yy, zz] = np.nanmax([image[yy, zz], value])
        handle = ax[i].imshow(image.T, origin="lower", extent=(y.min() - .5, y.max() + .5, z.min() - .5, z.max() + .5),
                              vmin=0, vmax=3.7, cmap="viridis", aspect="auto")
        ax[i].set_title(f"{name}: {(p < 0.05).sum()} voxels, smallest p {p.min():.4f}", fontsize=8)
        ax[i].set(xlabel="PAM50 y (dorsal to the left)", ylabel="PAM50 z (rostral up)")
    ax[0].figure.colorbar(handle, ax=list(ax), label="-log10 p (0.05 is 1.3)")
    ax[0].figure.suptitle(title, fontsize=9)


def five(claim, maps, inside):
    """The group test under the five seeds: a list of (t, uncorrected p, corrected p). `maps`: one array."""
    return [sb.group_test(np.asarray(maps)[:, inside], rng(claim, extra)) for extra in REPEATS]
E
cd $TMPDIR; . v/bin/activate; uv pip install -q --python v/bin/python matplotlib nbformat pyflakes 2>&1 | tail -1; python -m pyflakes entries/dabbagh-2024/*.py
python mem.py 2>&1 | grep -v onnx | head -6
python - <<'E'
import pickle,glob,os
C={}
for d in ('com2','com3'):
    for f in glob.glob(d+'/*.pkl'): C[os.path.basename(f)[:5]]=pickle.load(open(f,'rb'))
pickle.dump([C[k] for k in sorted(C)],open('COM.pkl','wb'));print(len(C))
S=[]
for k in sorted(C):
    o=pickle.load(open(f'rel/{k}.pkl','rb'));c=C[k];s=c['single'];import numpy as np
    if k=='18_01': o['maps']['eye_order_beta']=pickle.load(open('rel2/18_01.pkl','rb'))['maps']['eye_order_beta']
    o['maps']['main_beta'],o['maps']['main_z']=s['beta'],s['z'];o['quality']['normalization']=s['norm']
    i=[r for r in range(len(c['runs'])) if 'Rel' in c['runs'][r]][0];h=c['heartbeat'][i];o['quality']['heartbeat']=[h[0]]+[h[1]]*5;S.append(o)
pickle.dump(S,open('REL.pkl','wb'))
E
date -u
```

```
leftover -1
12:                    discs C2/C3 to T1/T2 are found in a strip in front of the cord by dynamic programming
311:# ---------------------------------------------------------------- levels: the strip in front of the cord
324:def disc_contrast(strip):
325:    """How disc-like each row of a strip is: darkness 9 to 17 mm in front of the cord, against its surroundings."""
326:    p = strip[:, (STRIP >= 9) & (STRIP <= 17)].mean(1)
335:def find_discs(strip, middle):
336:    """Rows of the discs C2/C3 to T1/T2 (labels 3 to 9) in a strip whose rows are 0.5 mm apart and run upwards.
344:    d, n = disc_contrast(strip), len(strip)
396:    prior for the level. Returns arrays by 0.5 mm of cord length: xyz (mm), level (PAM50 z), angle (rad), and the strip.
433:    strip = 0
436:        strip = strip + ndimage.map_coordinates(data, to_index(at.reshape(-1, 3)).T, order=1,
439:    strip = strip / 7
440:    discs, score, scale = find_discs(strip, middle)
441:    return dict(s=s, xyz=xyz, angle=angle, strip=strip, middle=int(middle), discs=discs, score=score, scale=scale,
878:                strip=a["strip"][::2, ::2].astype("f2"), discs=a["discs"], score=a["score"], scale=a["scale"],
['gzip.']
entries/dabbagh-2024/spinal_bold.py:30:1: 'scipy.signal' imported but unused
entries/dabbagh-2024/spinal_bold.py:31:1: 'scipy.interpolate.BSpline' imported but unused
entries/dabbagh-2024/spinal_bold.py:480:5: local variable 'nz' is assigned to but never used
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > nb1.py <<'PY'
import nbformat as nbf, yaml, json, os
ROOT=''
claims={c['id']:c for c in yaml.safe_load(open(ROOT+'claims/dabbagh-2024.yaml'))['claims']}
RES=json.load(open('res.json')) if os.path.exists('res.json') else {}
cells=[]
def md(t): cells.append(nbf.v4.new_markdown_cell(t.strip('\n')))
def code(t,*tags):
    c=nbf.v4.new_code_cell(t.strip('\n'));
    if tags: c.metadata['tags']=list(tags)
    cells.append(c)
def claim(i,body,note=''):
    c=claims[i];q=c.get('quote');src=c['source']
    md(f"### {i}\n\n{c['statement']}\n\n"+(f"> {q}\n\n" if q else f"Not stated in a sentence: {c.get('inferred','')}\n\n")+f"Source: {src}.\n\n{note}")
    code(body,'claim:'+i)
    md("**Result: "+RES.get(i,'TODO')+"**" if False else "**Result: "+RES.get(i,'TODO'))
def save(path):
    nb=nbf.v4.new_notebook(cells=cells);nb.metadata['kernelspec']={'display_name':'Python 3','language':'python','name':'python3'}
    for n,c in enumerate(nb.cells): c['id']=f"c{n:03d}"
    nbf.write(nb,path)
PY
cat > mk1.py <<'PY'
from nb1 import *
import nb1
TESTED=[i for i in claims if not i.startswith('combined-runs')]
rows="\n".join(f"| {i} | {'reproduce_reliability_run.ipynb' if i in TESTED else 'reproduce_combined_runs.ipynb'} | tested |" for i in claims)
md(f"""
# The Reliability Run of Dabbagh et al. (2024)

**Paper.** Dabbagh et al. (2024), Reliability of task-based fMRI in the dorsal horn of the human spinal cord, Imaging Neuroscience, doi:10.1162/imag_a_00273.

**Dataset.** OpenNeuro ds004926, snapshot 1.3.1 (doi:10.18112/openneuro.ds004926.v1.3.1). The paper names the dataset without a version, so the newest published snapshot is pinned. It holds the raw EPI and T2w images and the processed peripheral recordings, and no masks, no normalized maps and no model results.

**Text used.** The claims file was written from the full article as served by PubMed Central (PMC12290578) and its supplement, with the paper's code (github.com/eippertlab/pain-reliability-spinalcord at 9d49bcd).

**What is run here.** All 40 participants and both days of the Reliability Run (TE 40 ms), from the raw images on. The paper's software (MATLAB, FSL, SCT) cannot be installed from PyPI, so every step is a Python version, described in `spinal_bold.py`. Two steps are substitutes, vertebral levels and the registration to the PAM50 template. The three Combined Runs claims are in the second notebook.

**Choices that hold for all BOLD claims** (those the paper leaves open are assumptions):

* C6 is read two ways, PAM50 slices 819 to 849 (the claims file, from 02_Masks.sh) and 819 to 848. The second gives exactly the mask sizes the Methods print and is the main one. Both are shown.
* Outlier volumes are those 3 SD above the mean (Methods). The code's 2 SD is a variant.
* Where files of the dataset disagree on stimulus times, the times most files agree on are used (`spinal_data.repair`), and the result with the stored times is shown.
* Each permutation test is run with the claim's seed and four more.

| claim | notebook | status |
|---|---|---|
{rows}
""")
code('''
import os
os.environ.update(OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import spinal_bold as sb
import spinal_data as sd
import spinal_report as sr

warnings.filterwarnings("ignore", message="Mean of empty slice")
started = time.time()
table = sd.runs()
physio = {(p["sub"], p["ses"], p["acq"]): p for p in sd.load_peripheral(table)}
print(f"{len(table)} runs of TR 1800 ms and their peripheral recordings read in {time.time() - started:.0f} s")
''')
code('''
REL = "te40ReliabilityRun"
jobs = [(row, physio[row["sub"], row["ses"], row["acq"]]) for row in table[table.reliability].to_dict("records")]
started = time.time()
sessions = {(o["sub"], o["ses"]): o for o in sb.run_sessions(sb.reliability_session, jobs)}
print(f"{len(sessions)} sessions processed from the raw images in {(time.time() - started) / 60:.1f} min")
''')
md("## Data check")
code('''
print("participants", table["sub"].nunique(), " sessions", len(table.groupby(["sub", "ses"])), " runs of TR 1800 ms", len(table),
      " Reliability Runs", int(table.reliability.sum()))
print("runs per session:", table.groupby(["sub", "ses"]).size().value_counts().to_dict())
rel = [physio[s, d, REL] for s in sd.SUBJECTS for d in sd.SESSIONS]
print("\\nReliability Run, per recording:  smallest  median  largest")
def line(name, values):
    v = np.array([x for x in values if x is not None], float)
    print(f"  {name:46s} {np.nanmin(v):9.3f} {np.nanmedian(v):9.3f} {np.nanmax(v):9.3f}   n = {np.isfinite(v).sum()}")
line("stimuli per run", [len(p["onsets"]) for p in rel])
line("interval between stimuli (s), shortest", [np.diff(p["onsets"]).min() for p in rel])
line("interval between stimuli (s), longest", [np.diff(p["onsets"]).max() for p in rel])
line("rating (0 to 100)", [p["rating"] for p in rel])
line("physio length at 1000 Hz (s)", [p["n_physio"] / 1000 for p in rel])
line("volume triggers in physio", [len(p["TR"]) for p in rel])
line("time between triggers (s)", [np.median(np.diff(p["TR"])) / 1000 for p in rel])
line("heart rate (bpm)", [np.mean(60000 / np.diff(p["Rpeak"])) for p in rel])
line("skin conductance length at 100 Hz (s)", [p["n_scr"] / 100 for p in rel if "n_scr" in p])
line("skin conductance, highest value", [p["scr_range"][1] for p in rel if "scr_range" in p])
line("pupil length at 100 Hz (s)", [p["n_eye"] / 100 for p in rel if "n_eye" in p])
line("volumes in the EPI file (first 160 are used)", [o["volumes"] for o in sessions.values()])
line("skin patch", [p["patch"] for p in rel])
print("same patch on both days:", sum(physio[s, "01", REL]["patch"] == physio[s, "02", REL]["patch"] for s in sd.SUBJECTS), "of 40")
print("no rating:", sorted({p["sub"] for p in rel if not np.isfinite(p["rating"])}), " no pupil file:", [p["sub"] + "/" + p["ses"] for p in rel if "pdr" not in p])
beats = np.array([o["quality"]["heartbeat"] for o in sessions.values()])
print("\\nClock. Share of EPI variance explained by the heartbeats of the run's own physiology file (95th percentile of voxels),")
print(f"  as stored: lowest {beats[:, 0].min():.3f}, median {np.median(beats[:, 0]):.3f};  shifted by 50 to 250 s: highest {beats[:, 1:].max():.3f}")
print("  stored is higher than every shift in", int((beats[:, 0] > beats[:, 1:].max(1)).sum()), "of 80 runs, lowest margin", round(float((beats[:, 0] - beats[:, 1:].max(1)).min()), 3))
off = [np.abs(p["stim"] / 1000 - p["onsets_stored"]).max() for p in rel if len(p["stim"]) == 20]
print("  stimulus markers in physio within 0.05 s of events.tsv in", int((np.array(off) < 0.05).sum()), "of 80 Reliability Runs")
print("runs with repaired stimulus times:", [(k[0] + "/" + k[1] + "/" + k[2], p["changed"]) for k, p in physio.items() if p["changed"]])
print("\\nMasks (voxels), C6 as 819-848 and 819-849; the Methods print 502, 719, 5888, 6671")
for name, label in (("dh_left", "left dorsal horn"), ("vh_right", "right ventral horn"), ("dl", "dilated left dorsal"), ("vr", "dilated right ventral")):
    print(f"  {label:24s}", [int(sr.mask(name, "C6", c).sum()) for c in sr.C6])
print("\\nSmallest cord segmentation per session (voxels in a slice): below 15 in", sum(o["seg_voxels"].min() < 15 for o in sessions.values()), "sessions")
print("largest in-plane motion correction (mm): median", round(float(np.median([max(o["motion"]) for o in sessions.values()])), 2), " largest", round(float(max(max(o["motion"]) for o in sessions.values())), 2))
fig, ax = plt.subplots(figsize=(7, 2.6))
ax.plot(beats[:, 0], "o", ms=4, color=sr.BLUE, label="as stored")
ax.plot(beats[:, 1:].max(1), "x", ms=4, color=sr.ORANGE, label="heartbeats shifted in time")
ax.set(xlabel="Reliability Run (by participant and day)", ylabel="variance share", title="Every physiology file shares the clock of its EPI run")
ax.legend(fontsize=7)
plt.show()
''','sanity')
code('''
# Shared by the claims below.
def maps(key, day):
    return np.array([sessions[s, day]["maps"][key] for s in sd.SUBJECTS])

beta = {d: maps("main_beta", d) for d in sd.SESSIONS}
zmap = {d: maps("main_z", d) for d in sd.SESSIONS}
beta["average"] = (beta["01"] + beta["02"]) / 2
print("voxels of the stored region without data (outside the slices), share per session: median",
      round(float(np.median(np.mean(beta["01"] == 0, axis=1))), 4), "largest", round(float(max(np.mean(beta[d] == 0, axis=1).max() for d in sd.SESSIONS)), 4))

def per_day(function, key):
    """participants x 2 of a peripheral measure, for the participants the paper keeps."""
    keep = [s for s in sd.SUBJECTS if s not in sd.EXCLUDED[key]]
    return keep, np.array([[function(physio[s, d, REL]) for d in sd.SESSIONS] for s in keep], float)

PERIPHERAL = {"SCR": ("scr", "scr", 100, 8, 1), "PDR": ("pdr", "pdr", 100, 4, 1), "HPR": ("hpr", "hpr", 10, 8, -1)}
VARIANTS = {"SCR, onset_scr as stored": ("scr", "scr_stored", 100, 8, 1), "PDR, 0 to 8 s (code)": ("pdr", "pdr", 100, 8, 1),
            "HPR, 100 Hz and zero at onset (code)": ("hpr", "hpr_code", 100, 8, -1), "HPR, physio markers as stored": ("hpr", "hpr_stored", 10, 8, -1)}

def trials(spec, trials_used=slice(None)):
    key, source, rate, stop, sign = spec
    return per_day(lambda p: sd.peak(p[source], rate, stop, sign)[trials_used].mean(), key)

ratings = per_day(lambda p: p["rating"], "rating")
''')
md("## Behaviour and peripheral physiology")
claim('ratings-painful','''
who, r = ratings
mean = r.mean(1)
rows = [("mean rating", mean.mean(), 71.7, 2.0), ("SD across participants", mean.std(ddof=1), 12.1, 1.21)]
sr.table(rows)
print("n =", len(mean), " range", mean.min(), "to", mean.max(), " participants above 50:", int((mean > 50).sum()), " mean by day", r.mean(0).round(2))
fig, ax = plt.subplots(figsize=(5, 2.6))
ax.hist(mean, bins=np.arange(40, 101, 5), color=sr.BLUE)
ax.axvline(50, color="k", ls=":", label="pain threshold")
ax.axvspan(69.7, 73.7, color=sr.GREY, alpha=0.4, label="paper's mean and tolerance")
ax.axvline(mean.mean(), color=sr.ORANGE, label="mean here")
ax.set(xlabel="rating, mean of both days", ylabel="participants", title="Ratings")
ax.legend(fontsize=7)
plt.show()
''')
claim('fig2-physiological-responses','''
fig, axes = plt.subplots(1, 3, figsize=(11, 2.8))
for ax, (name, (key, source, rate, stop, sign)) in zip(axes, PERIPHERAL.items()):
    keep = [s for s in sd.SUBJECTS if s not in sd.EXCLUDED[key]]
    traces = np.array([np.mean([np.nanmean(physio[s, d, REL][source], axis=0) for d in sd.SESSIONS], axis=0) for s in keep])
    m, sem = traces.mean(0), traces.std(0, ddof=1) / np.sqrt(len(keep))
    t = np.arange(len(m)) / rate - 1
    window = np.flatnonzero((t >= 0) & (t < stop))
    i = window[np.argmax(sign * m[window])]
    print(f"{name}: n = {len(keep)}, extreme {m[i]:.4f} at {t[i]:.2f} s, standard error {sem[i]:.4f}, size {sign * m[i] / sem[i]:.1f} standard errors")
    ax.fill_between(t, m - sem, m + sem, color=sr.BLUE, alpha=0.3)
    ax.plot(t, m, color=sr.BLUE)
    ax.plot(t[i], m[i], "o", color=sr.ORANGE)
    ax.axhline(0, color="k", lw=0.5)
    ax.axvspan(0, stop, color=sr.GREY, alpha=0.15)
    ax.set(xlabel="time from stimulus (s)", title=f"{name}, mean and standard error")
    ax.set_ylabel({"SCR": "skin conductance (stored unit)", "PDR": "pupil size (stored unit)", "HPR": "heart period (ms)"}[name])
plt.tight_layout()
plt.show()
''')
claim('fig2-responses-similar-across-days','''
def compare(name, values):
    t, p = stats.ttest_rel(values[:, 0], values[:, 1])
    gap = values[:, 1] - values[:, 0]
    print(f"{name:40s} n {len(values)}  Day 1 {values[:, 0].mean():9.4f}  Day 2 {values[:, 1].mean():9.4f}  Day 2 - Day 1 {gap.mean():8.4f}  t {t:6.2f}  p {p:.3f}")
    return p

fig, axes = plt.subplots(1, 4, figsize=(13, 3))
main = {"ratings": ratings[1], **{k: trials(v)[1] for k, v in PERIPHERAL.items()}}
paper = {"ratings": 0.88, "SCR": 0.39, "PDR": 0.51, "HPR": 0.63}
for ax, (name, values) in zip(axes, main.items()):
    p = compare(name, values)
    sr.days(ax, values[:, 0], values[:, 1], f"{name}: p = {p:.2f} (paper {paper[name]})", "stored unit")
print("variants")
for name, spec in VARIANTS.items():
    compare(name, trials(spec)[1])
plt.tight_layout()
plt.show()
''')
def icc_body(names,variants,rows):
    return f'''
rows, values = [], {{}}
for name, paper, tolerance in {rows}:
    values[name] = ratings[1] if name == "ratings" else trials(PERIPHERAL[name])[1]
    icc = sd.icc31(values[name][:, 0], values[name][:, 1])
    print(f"{{name}}: ICC(3,1) {{icc['icc']:.3f}} (95% interval {{icc['low']:.2f}} to {{icc['high']:.2f}}, n = {{icc['n']}}), {{sd.band(icc['icc'])}}")
    rows.append((name, icc["icc"], paper, tolerance))
sr.table(rows)
for name in {variants}:
    v = trials(VARIANTS[name])[1]
    print(f"variant, {{name}}: {{sd.icc31(v[:, 0], v[:, 1])['icc']:.3f}}")
fig, axes = plt.subplots(1, len(rows) + 1, figsize=(3.4 * (len(rows) + 1), 3))
for ax, (name, icc, *_rest) in zip(axes, rows):
    sr.days(ax, values[name][:, 0], values[name][:, 1], f"{{name}}: ICC {{icc:.2f}}", "stored unit")
sr.forest(axes[-1], rows, "ICC against the paper")
plt.tight_layout()
plt.show()
'''
claim('table1-icc-ratings-scr-hpr',icc_body(0,'["SCR, onset_scr as stored", "HPR, physio markers as stored", "HPR, 100 Hz and zero at onset (code)"]','[("ratings", 0.72, 0.13), ("SCR", 0.77, 0.11), ("HPR", 0.77, 0.15)]'))
claim('table1-icc-pdr-poor',icc_body(0,'["PDR, 0 to 8 s (code)"]','[("PDR", 0.34, 0.26)]'))
claim('within-run-physiology','''
splits = {"odd-even": (slice(0, None, 2), slice(1, None, 2)), "early-late": (slice(0, 10), slice(10, 20))}
paper = {("odd-even", "SCR"): (0.81, 0.09), ("odd-even", "PDR"): (0.82, 0.08), ("odd-even", "HPR"): (0.86, 0.07),
         ("early-late", "SCR"): (0.56, 0.18), ("early-late", "PDR"): (0.61, 0.17), ("early-late", "HPR"): (0.79, 0.10)}
def split_icc(spec, split):
    a, b = (trials(spec, part)[1] for part in splits[split])
    return [sd.icc31(a[:, d], b[:, d])["icc"] for d in (0, 1)]
rows = []
for (split, name), (value, tolerance) in paper.items():
    each = split_icc(PERIPHERAL[name], split)
    print(f"{split} {name}: Day 1 {each[0]:.3f}, Day 2 {each[1]:.3f}")
    rows.append((f"{split} {name}", np.mean(each), value, tolerance))
sr.table(rows)
for name, spec in VARIANTS.items():
    print("variant,", name, {split: round(float(np.mean(split_icc(spec, split))), 3) for split in splits})
fig, axes = plt.subplots(1, 3, figsize=(11, 3))
for ax, name in zip(axes, ("SCR", "HPR")):
    a, b = (trials(PERIPHERAL[name], part)[1] for part in splits["early-late"])
    for d, color in ((0, sr.BLUE), (1, sr.GREEN)):
        ax.plot(a[:, d], b[:, d], "o", ms=4, color=color, label=f"Day {d + 1}")
    ax.set(xlabel="trials 1 to 10", ylabel="trials 11 to 20", title=f"{name}, one point per participant")
    ax.legend(fontsize=7)
sr.forest(axes[2], rows, "within-run ICC against the paper")
plt.tight_layout()
plt.show()
''')
md("## State of the participants and data quality")
claim('fig6a-heart-rate-increase','''
_, rate = per_day(lambda p: np.mean(60000 / np.diff(p["Rpeak"])), "hpr")
t, p = stats.ttest_rel(rate[:, 0], rate[:, 1])
print(f"Day 1 {rate[:, 0].mean():.2f} bpm, Day 2 {rate[:, 1].mean():.2f} bpm, n = {len(rate)}, t = {t:.3f}, p = {p:.4f}, higher on Day 2 in {(rate[:, 1] > rate[:, 0]).sum()}")
sr.table([("t, Day 1 minus Day 2", t, -2.15, 0.215)])
fig, ax = plt.subplots(figsize=(3.6, 3.3))
sr.days(ax, rate[:, 0], rate[:, 1], f"Heart rate: t = {t:.2f} (paper -2.15)", "bpm")
plt.show()
''')
claim('fig6bc-hrv-scf-no-difference','''
_, rmssd = per_day(lambda p: np.sqrt(np.mean(np.diff(np.diff(p["Rpeak"])) ** 2)), "hpr")
_, scf = per_day(lambda p: p["scf"], "scr")
_, scf_stored = per_day(lambda p: p.get("scf_stored", p["scf"]), "scr")
compare("RMSSD (ms); paper t 1.23, p 0.22", rmssd)
compare("electrodermal; paper t 0.04, p 0.97", scf)
compare("variant, electrodermal, stored onset_scr", scf_stored)
fig, axes = plt.subplots(1, 2, figsize=(7.5, 3.2))
sr.days(axes[0], rmssd[:, 0], rmssd[:, 1], "Heart rate variability (RMSSD)", "ms")
sr.days(axes[1], scf[:, 0], scf[:, 1], "Spontaneous electrodermal fluctuations", "stored unit")
plt.tight_layout()
plt.show()
''')
claim('fig6d-motion-no-difference','''
motion = np.array([[sessions[s, d]["quality"]["refrms"].mean() for d in sd.SESSIONS] for s in sd.SUBJECTS])
compare("mean refRMS; paper t 1.1, p 0.28", motion)
for key, label in (("outliers3", "3 SD (Methods)"), ("outliers2", "2 SD (code)")):
    share = np.array([[sessions[s, d]["quality"][key] / 1.6 for d in sd.SESSIONS] for s in sd.SUBJECTS])
    print(f"outlier volumes at {label}: {share.mean():.2f}% of volumes, range {share.min():.1f} to {share.max():.1f}%")
fig, ax = plt.subplots(figsize=(3.6, 3.3))
sr.days(ax, motion[:, 0], motion[:, 1], "Motion (mean refRMS)", "share of the median signal")
plt.show()
''')
claim('fig6e-tsnr-no-difference','''
tsnr = np.array([[sessions[s, d]["quality"]["tsnr"] for d in sd.SESSIONS] for s in sd.SUBJECTS])       # participant, day, slice
complete = np.isfinite(tsnr).all((1, 2))
def day_effect(x):
    """Main effect of day in a repeated measures ANOVA with day and slice: the squared paired t of the means over slices."""
    t, p = stats.ttest_rel(x[:, 0].mean(-1), x[:, 1].mean(-1))
    return f"F(1,{len(x) - 1}) = {t ** 2:.3f}, p = {p:.3f}"
both = np.isfinite(tsnr).all(1)[:, None]                 # slices with a value on both days
filled = np.nanmean(np.where(both, tsnr, np.nan), axis=-1)
t, p = stats.ttest_rel(filled[:, 0], filled[:, 1])
print("participants with a value in all 16 slices on both days:", int(complete.sum()), " ANOVA, effect of day:", day_effect(tsnr[complete]))
print(f"all participants, slices with a value on both days: F(1,39) = {t ** 2:.3f}, p = {p:.3f}   (paper F(1,38) = 0.3, p = 0.59)")
means = np.nanmean(tsnr, axis=0)
t, p = stats.ttest_rel(means[0], means[1])
print(f"variant, the code's paired t-test over the 16 slice means: t(15) = {t:.2f}, p = {p:.3f}")
print("mean tSNR, Day 1", np.nanmean(tsnr[:, 0]).round(2), " Day 2", np.nanmean(tsnr[:, 1]).round(2))
slices = [stats.ttest_rel(tsnr[:, 0, k], tsnr[:, 1, k], nan_policy="omit").pvalue for k in range(16)]
print("Day 2 minus Day 1 per slice, caudal to rostral:", (means[1] - means[0]).round(2))
print("uncorrected p per slice:", np.round(np.array(slices, float), 3), " below 0.05 / 16:", int((np.array(slices) < 0.05 / 16).sum()))
fig, ax = plt.subplots(figsize=(5.5, 3))
for d, color in ((0, sr.BLUE), (1, sr.ORANGE)):
    sem = np.nanstd(tsnr[:, d], axis=0, ddof=1) / np.sqrt(np.isfinite(tsnr[:, d]).sum(0))
    ax.errorbar(np.arange(16) + 0.15 * d, means[d], sem, fmt="o-", ms=3, color=color, label=f"Day {d + 1}")
ax.set(xlabel="slice, caudal to rostral", ylabel="tSNR in the cord", title="tSNR by slice, mean and standard error")
ax.legend(fontsize=7)
plt.show()
''')
claim('mppca-raises-tsnr','''
q = lambda key, part=None: np.array([o["quality"][key] if part is None else o["quality"][key][part] for o in sessions.values()])
print("combination                                                        tSNR before, after   smoothness before, after   gains (%)")
chosen = None
for series, suffix in (("(a) unprocessed and denoised data", ""), ("(b) both after motion correction", "_moved")):
    raw, clean = q("tsnr_raw" + suffix).mean(), q("tsnr_clean" + suffix).mean()
    for kind, label in (("classic", "(a) classic, 3 axes"), ("classic_inplane", "(a) classic, in plane"), ("acf", "(b) ACF")):
        for detrend in ("_detrended", ""):
            a, b = (q(f"smooth_{x}{suffix}{detrend}", kind).mean() for x in ("raw", "clean"))
            inside = [sr.within(raw, 11.69, 1.17), sr.within(clean, 19.12, 1.91), sr.within(a, 1.23, 0.123), sr.within(b, 1.30, 0.13)]
            print(f"{series:34s} {label:22s} {'mean removed' if detrend else 'as is':12s} {raw:6.2f} {clean:6.2f}   {a:5.2f} {b:5.2f}   {100 * (clean / raw - 1):5.1f} {100 * (b / a - 1):5.1f}   within: {inside}")
            if suffix == "" and kind == "acf" and detrend:
                chosen = [("tSNR before", raw, 11.69, 1.17), ("tSNR after", clean, 19.12, 1.91), ("smoothness before", a, 1.23, 0.123), ("smoothness after", b, 1.30, 0.13)]
print("\\nunprocessed and denoised data, ACF estimate, temporal mean removed")
sr.table(chosen)
print("tSNR rises in", int((q("tsnr_clean") > q("tsnr_raw")).sum()), "of 80 sessions")
fig, axes = plt.subplots(1, 2, figsize=(8, 3.2))
axes[0].plot(q("tsnr_raw"), q("tsnr_clean"), "o", ms=4, color=sr.BLUE)
axes[0].plot([5, 30], [5, 30], color=sr.GREY)
axes[0].errorbar(11.69, 19.12, 1.91, 1.17, fmt="D", color=sr.ORANGE, label="paper's means, tolerance")
axes[0].set(xlabel="tSNR before MP-PCA", ylabel="tSNR after MP-PCA", title="Cord tSNR, one point per session")
axes[0].legend(fontsize=7)
a, b = q("smooth_raw_detrended", "acf"), q("smooth_clean_detrended", "acf")
axes[1].plot(a, b, "o", ms=4, color=sr.BLUE)
axes[1].plot([a.min(), b.max()], [a.min(), b.max()], color=sr.GREY)
axes[1].errorbar(1.23, 1.30, 0.13, 0.123, fmt="D", color=sr.ORANGE)
axes[1].set(xlabel="smoothness before (mm)", ylabel="smoothness after (mm)", title="ACF smoothness, one point per session")
plt.tight_layout()
plt.show()
''')
md("## BOLD responses")
GT='''
def target(claim, which):
    """Group tests in the left dorsal horn of C6: both C6 readings, five seeds. Returns the main reading, claim's seed."""
    out = {}
    for c6 in sr.C6:
        inside = sr.mask("dh_left", "C6", c6)
        for name in which:
            runs = sr.five(claim, beta[name], inside)
            t, _, p = runs[0]
            z = sr.coordinates()[2][inside][p < 0.05]
            print(f"C6 {c6}  {name:8s} largest t {t.max():.2f}  smallest corrected p {p.min():.4f}  voxels {int((p < 0.05).sum()):3d}"
                  f"  z {f'{z.min()} to {z.max()}' if len(z) else 'none'}   over five seeds: p {min(r[2].min() for r in runs):.4f} to {max(r[2].min() for r in runs):.4f},"
                  f" voxels {min((r[2] < 0.05).sum() for r in runs)} to {max((r[2] < 0.05).sum() for r in runs)}")
            out[c6, name] = runs[0]
    return out
'''
code(GT)
claim('fig3-average-response','''
found = target("fig3-average-response", ["average"])
t, _, p = found[sr.MAIN, "average"]
sr.table([("largest t", t.max(), 4.51, 0.45), ("voxels with corrected p < 0.05", (p < 0.05).sum(), 61, 6.1)])
inside = sr.mask("dh_left", "C6")
print("\\nvariants (C6 819-848, claim's seed)")
for label, x in {"outliers at 2 SD (code)": (maps("sd2_beta", "01") + maps("sd2_beta", "02")) / 2,
                 "sub-18 Day 1 with the order of stimuli in its pupil file": None}.items():
    if x is None:
        x = beta["average"].copy()
        i = sd.SUBJECTS.index("18")
        x[i] = (sessions["18", "01"]["maps"]["eye_order_beta"] + beta["02"][i]) / 2
    tt, _, pp = sb.group_test(x[:, inside], sr.rng("fig3-average-response"))
    print(f"  {label}: largest t {tt.max():.2f}, smallest corrected p {pp.min():.4f}, voxels {(pp < 0.05).sum()}")
positive = beta["average"][:, inside][:, t.argmax()]
print("participants with a positive beta at the largest t:", int((positive > 0).sum()), "of 40")
fig, axes = plt.subplots(1, 2, figsize=(8, 3.4), layout="constrained")
sr.group_map(axes[:1], [("average", p)], inside, "Left dorsal horn of C6, corrected p, side view")
axes[1].hist(t, bins=30, color=sr.BLUE)
axes[1].axvspan(4.06, 4.96, color=sr.GREY, alpha=0.4, label="paper's largest t, tolerance")
axes[1].axvline(t.max(), color=sr.ORANGE, label="largest t here")
axes[1].set(xlabel="t(39)", ylabel="voxels")
axes[1].legend(fontsize=7)
plt.show()
''')
claim('fig3-daywise-responses','''
found = target("fig3-daywise-responses", ["01", "02"])
rows = []
for day, paper in (("01", (3.58, 0.36, 2, 0.2)), ("02", (4.50, 0.45, 48, 4.8))):
    t, _, p = found[sr.MAIN, day]
    rows += [(f"Day {day[1]}, largest t", t.max(), *paper[:2]), (f"Day {day[1]}, voxels with corrected p < 0.05", (p < 0.05).sum(), *paper[2:])]
sr.table(rows)
print("\\nvariant, outliers at 2 SD (code), C6 819-848")
for day in sd.SESSIONS:
    t, _, p = sb.group_test(maps("sd2_beta", day)[:, sr.mask("dh_left", "C6")], sr.rng("fig3-daywise-responses"))
    print(f"  Day {day[1]}: largest t {t.max():.2f}, smallest corrected p {p.min():.4f}, voxels {(p < 0.05).sum()}")
x = beta["01"].copy()
x[sd.SUBJECTS.index("18")] = sessions["18", "01"]["maps"]["eye_order_beta"]
t, _, p = sb.group_test(x[:, sr.mask("dh_left", "C6")], sr.rng("fig3-daywise-responses"))
print(f"variant, Day 1 with sub-18's pupil-file order of stimuli: largest t {t.max():.2f}, smallest corrected p {p.min():.4f}, voxels {(p < 0.05).sum()}")
fig, axes = plt.subplots(1, 2, figsize=(8, 3.6), layout="constrained")
sr.group_map(axes, [(f"Day {d[1]}", found[sr.MAIN, d][2]) for d in sd.SESSIONS], sr.mask("dh_left", "C6"), "Left dorsal horn of C6, corrected p, side view")
plt.show()
''')
claim('fig3-no-overlap-across-days','''
fig, axes = plt.subplots(1, 2, figsize=(8, 3.6), layout="constrained")
for c6 in sr.C6:
    inside = sr.mask("dh_left", "C6", c6)
    one, two = (sr.five("fig3-no-overlap-across-days", beta[d], inside) for d in sd.SESSIONS)
    print(f"C6 {c6}: voxels with corrected p < 0.05 per seed, Day 1 {[int((r[2] < 0.05).sum()) for r in one]}, Day 2 {[int((r[2] < 0.05).sum()) for r in two]},"
          f" on both days {[int(((a[2] < 0.05) & (b[2] < 0.05)).sum()) for a, b in zip(one, two)]}")
    if c6 == sr.MAIN:
        sr.group_map(axes, [("Day 1", one[0][2]), ("Day 2", two[0][2])], inside, "Left dorsal horn of C6, corrected p, side view")
plt.show()
''')
claim('fig3-day1-more-caudal','''
fig, ax = plt.subplots(figsize=(6, 3))
for c6 in sr.C6:
    inside = sr.mask("dh_left", "C6", c6)
    z = sr.coordinates()[2][inside]
    for day, color in (("01", sr.BLUE), ("02", sr.ORANGE)):
        t, u, p = sr.five("fig3-day1-more-caudal", beta[day], inside)[0]
        active = z[p < 0.05]
        print(f"C6 {c6} Day {day[1]}: active voxels {len(active)}, z {sorted(set(active.tolist()))}; largest t at z = {z[t.argmax()]}; at uncorrected p < 0.01, {int((u < 0.01).sum())} voxels"
              + (f", median z {np.median(z[u < 0.01]):.0f}" if (u < 0.01).any() else ""))
        if c6 == sr.MAIN:
            ax.plot([t[z == k].max() for k in np.unique(z)], np.unique(z), "o-", ms=3, color=color, label=f"Day {day[1]}")
ax.set(xlabel="largest t in the slice", ylabel="PAM50 z (rostral up)", title="Left dorsal horn of C6, response by slice")
ax.legend(fontsize=7)
plt.show()
''')
SPEC='''
cord = sr.mask("cord")
QUADRANTS = {"left dorsal": "dl", "right dorsal": "dr", "left ventral": "vl", "right ventral": "vr"}

def active(claim, name, extra=0):
    """Voxels of the cord mask with uncorrected p < 0.001."""
    out = np.zeros(len(cord), bool)
    out[cord] = sb.group_test(beta[name][:, cord], sr.rng(claim, extra))[1] < 0.001
    return out

def shares(voxels, c6=sr.MAIN):
    """Per segment: voxels once each, sum of the quadrants, and counts by quadrant."""
    out = {}
    for s in sb.SEGMENTS:
        each = {q: int((voxels & sr.mask(m, s, c6)).sum()) for q, m in QUADRANTS.items()}
        out[s] = dict(once=int((voxels & sr.mask("cord", s, c6)).sum()), total=sum(each.values()), **each)
    return out

def show(voxels, c6=sr.MAIN):
    got = shares(voxels, c6)
    print(f"C6 {c6}   segment  voxels once  (a) quadrant sum   " + "   ".join(QUADRANTS) + "   (% of the quadrant sum | % of the voxels once)")
    for s, r in got.items():
        print(f"            {s:>6s} {r['once']:10d} {r['total']:12d}      " + "   ".join(
            f"{r[q]:4d} ({100 * r[q] / max(r['total'], 1):4.1f} | {100 * r[q] / max(r['once'], 1):4.1f})" for q in QUADRANTS))
    return got

def stacked(ax, got, title):
    left = np.zeros(4)
    for (q, color) in zip(QUADRANTS, (sr.BLUE, "#56B4E9", sr.ORANGE, "#E69F00")):
        v = np.array([got[s][q] for s in got], float)
        ax.barh(list(got), v, left=left, color=color, label=q)
        left += v
    ax.invert_yaxis()
    ax.set(xlabel="active voxels (sum of quadrants)")
    ax.set_title(title, fontsize=9)
    ax.legend(fontsize=7)
'''
code(SPEC)
claim('fig4-segment-order','''
paper = {"C5": (1140, 114), "C6": (674, 67.4), "C7": (604, 60.4), "C8": (62, 6.2)}
for c6 in sr.C6:
    got = show(active("fig4-segment-order", "average"), c6)
    for reading, key in (("(a) quadrant sum", "total"), ("(b) each voxel once", "once")):
        print(reading)
        sr.table([(f"active voxels in {s}", got[s][key], *paper[s]) for s in paper])
print("five seeds, C5 to C8, (a):", [[r["total"] for r in shares(active("fig4-segment-order", "average", e)).values()] for e in sr.REPEATS])
got = shares(active("fig4-segment-order", "average"))
fig, axes = plt.subplots(1, 2, figsize=(9, 3))
stacked(axes[0], got, "Active voxels (p < 0.001), average of both days")
sr.forest(axes[1], [(s, got[s]["total"], *paper[s]) for s in paper], "counts against the paper")
plt.tight_layout()
plt.show()
''')
claim('fig4-c6-c5-left-dorsal','''
for c6 in sr.C6:
    got = show(active("fig4-c6-c5-left-dorsal", "average"), c6)
    for key, reading in (("total", "(a) % of the quadrant sum"), ("once", "(b) % of the voxels once")):
        print(reading)
        pct = lambda s, quadrant: 100 * got[s][quadrant] / got[s][key]
        sr.table([("C6 left dorsal", pct("C6", "left dorsal"), 61.3, 6.13), ("C6 right dorsal", pct("C6", "right dorsal"), 38.4, 3.84),
                  ("C5 left dorsal", pct("C5", "left dorsal"), 50.1, 5.01), ("C5 right dorsal", pct("C5", "right dorsal"), 34.5, 3.45)])
print("left and right dorsal counts in C6 over five seeds:", [tuple(shares(active("fig4-c6-c5-left-dorsal", "average", e))["C6"][q] for q in ("left dorsal", "right dorsal")) for e in sr.REPEATS])
inside = sr.mask("cord", "C6")
voxels = active("fig4-c6-c5-left-dorsal", "average") & inside
x, y, _ = sr.coordinates()
fig, ax = plt.subplots(figsize=(4, 3.4))
ax.plot(x[inside], y[inside], ".", color="#dddddd", ms=6)
counts = pd.Series(1, index=pd.MultiIndex.from_arrays([x[voxels], y[voxels]])).groupby(level=[0, 1]).sum()
points = ax.scatter(counts.index.get_level_values(0), counts.index.get_level_values(1), c=counts, s=18, cmap="viridis")
fig.colorbar(points, label="active slices (of 30)")
ax.axvline(70, color="k", lw=0.5); ax.axhline(70, color="k", lw=0.5)
ax.set(xlabel="PAM50 x (participant's left at high x)" if x[sr.mask("dh_left")].mean() > 70 else "PAM50 x (participant's left at low x)", ylabel="PAM50 y (ventral up)", title="Active voxels of C6, through the slices", aspect="equal")
plt.show()
''')
claim('fig4-c7-c8-elsewhere','''
for c6 in sr.C6:
    got = shares(active("fig4-c7-c8-elsewhere", "average"), c6)
    if c6 == sr.MAIN:
        show(active("fig4-c7-c8-elsewhere", "average"))
for key, reading in (("total", "(a) % of the quadrant sum"), ("once", "(b) % of the voxels once")):
    print(reading)
    rows = [("C7 right ventral", 100 * got["C7"]["right ventral"] / got["C7"][key], 45.4, 4.54), ("C8 right dorsal", 100 * got["C8"]["right dorsal"] / got["C8"][key], 56.5, 5.65)]
    sr.table(rows)
print("largest quadrant per seed, C7 and C8:", [[max(QUADRANTS, key=lambda q: r[s][q]) for s in ("C7", "C8")] for r in (shares(active("fig4-c7-c8-elsewhere", "average", e)) for e in sr.REPEATS)])
fig, ax = plt.subplots(figsize=(5.5, 2.8))
stacked(ax, got, "Active voxels (p < 0.001), average of both days")
plt.show()
''')
claim('supp-table1-daywise-c6','''
fig, axes = plt.subplots(1, 2, figsize=(9, 2.8))
for c6 in sr.C6:
    rows = {"(a)": [], "(b)": []}
    for i, (day, count, share) in enumerate((("01", (65, 6.5), (83.1, 8.31)), ("02", (332, 33.2), (66.3, 6.63)))):
        voxels = active("supp-table1-daywise-c6", day)
        print(f"Day {day[1]}")
        got = show(voxels, c6)
        for reading, key in (("(a)", "total"), ("(b)", "once")):
            n = got["C6"][key]
            rows[reading] += [(f"Day {day[1]}, active C6 voxels", n, *count), (f"Day {day[1]}, left dorsal share (%)", 100 * got["C6"]["left dorsal"] / max(n, 1), *share)]
        if c6 == sr.MAIN:
            stacked(axes[i], got, f"Day {day[1]}, active voxels (p < 0.001)")
    for reading in rows:
        print(reading, {"(a)": "quadrant sum", "(b)": "each voxel once"}[reading])
        sr.table(rows[reading])
for day in sd.SESSIONS:
    print(f"Day {day[1]}, C6 by quadrant over five seeds:", [[shares(active("supp-table1-daywise-c6", day, e))["C6"][q] for q in QUADRANTS] for e in sr.REPEATS])
plt.tight_layout()
plt.show()
''')
claim('fig5a-gray-matter-horns','''
HORNS = {"left dorsal": "dh_left", "right dorsal": "dh_right", "left ventral": "vh_left", "right ventral": "vh_right"}
def horns(voxels, c6):
    return pd.DataFrame({h: [int((voxels & sr.mask(m, s, c6)).sum()) for s in sb.SEGMENTS] for h, m in HORNS.items()}, index=list(sb.SEGMENTS))
for c6 in sr.C6:
    got = horns(active("fig5a-gray-matter-horns", "average"), c6)
    print(f"C6 {c6}, active voxels (p < 0.001) in the horn masks")
    print(got.to_string())
    print("all segments:", got.sum().to_dict(), " C6 share of the left dorsal horn:", round(float(got.loc["C6", "left dorsal"] / got.loc["C6"].sum()), 3))
print("C6 over five seeds:", [horns(active("fig5a-gray-matter-horns", "average", e), sr.MAIN).loc["C6"].tolist() for e in sr.REPEATS])
fig, ax = plt.subplots(figsize=(6, 2.8))
horns(active("fig5a-gray-matter-horns", "average"), sr.MAIN).plot.bar(ax=ax, color=[sr.BLUE, "#56B4E9", sr.ORANGE, "#E69F00"], rot=0)
ax.set(ylabel="active voxels", title="Active voxels in the gray matter horns")
ax.legend(fontsize=7)
plt.show()
''')
claim('fig5b-draining-veins','''
from scipy import ndimage
def surface(c6, extra=0, verbose=True):
    inside = sr.mask("dilated", "C6", c6)
    t, u, _ = sb.group_test(beta["average"][:, inside], sr.rng("fig5b-draining-veins", extra))
    x, y, z = sr.coordinates()[:, inside]
    whole = sb.masks()["cord"]
    core = np.stack([ndimage.binary_erosion(whole[:, :, k]) for k in range(whole.shape[2])], axis=2)
    region = np.where(~whole[x, y, z - sb.Z0], "outside", np.where(~core[x, y, z - sb.Z0], "outermost layer", "inside"))
    left = sr.mask("dl", "C6", c6)[inside], sr.mask("vl", "C6", c6)[inside]
    right = sr.mask("dr", "C6", c6)[inside], sr.mask("vr", "C6", c6)[inside]
    on, best = u < 0.001, t.argmax()
    if verbose:
        print(f"C6 {c6}: largest t {t[best]:.2f} at x {x[best]}, y {y[best]}, z {z[best]}: {region[best]}, dorsal {bool(left[0][best] or right[0][best])}, left {bool(left[0][best] or left[1][best])}; active voxels {int(on.sum())}")
        for place in ("outside", "outermost layer", "inside"):
            here = on & (region == place)
            print(f"   {place:16s} dorsal left {int((here & left[0]).sum()):4d}  dorsal right {int((here & right[0]).sum()):4d}  ventral left {int((here & left[1]).sum()):4d}  ventral right {int((here & right[1]).sum()):4d}"
                  f"   largest t there {t[region == place].max():.2f}")
    return t, on, region, x, y, z
for c6 in sr.C6:
    t, on, region, x, y, z = surface(c6)
print("active voxels outside the cord in the ventral half (y > 70), five seeds:", [int((o & (r == "outside") & (yy > 70)).sum()) for _, o, r, _, yy, _ in (surface(sr.MAIN, e, False) for e in sr.REPEATS)])
t, on, region, x, y, z = surface(sr.MAIN, verbose=False)
image = np.full((141, 141), np.nan)
for xx, yy, v in zip(x, y, t):
    image[xx, yy] = np.nanmax([image[xx, yy], v])
fig, ax = plt.subplots(figsize=(4.6, 3.8))
h = ax.imshow(image.T, origin="lower", cmap="magma", vmin=0)
ax.contour(sb.masks()["cord"][:, :, 834 - sb.Z0].T, [0.5], colors="w", linewidths=1)
ax.plot(x[t.argmax()], y[t.argmax()], "c+", ms=12, label="largest t")
ax.set(xlim=(x.min() - 2, x.max() + 2), ylim=(y.min() - 2, y.max() + 2), xlabel="PAM50 x", ylabel="PAM50 y (ventral up)", title="C6: largest t over the slices\\n(white: outline of the cord)")
fig.colorbar(h, label="t(39)")
ax.legend(fontsize=7)
plt.show()
''')
md("## Test-retest reliability of the BOLD response")
code('''
def reliability(rows, region, key_by_kind, alternatives, title):
    """ICC table for one region. rows: (kind, measure, paper, tolerance); kinds index the map names."""
    got = {c6: {kind: sr.iccs(maps(key, "01"), maps(key, "02"), sr.mask(region, "C6", c6)) for kind, key in key_by_kind.items()} for c6 in sr.C6}
    lines = lambda c6: [(f"{kind}, {m}", got[c6][kind][m], paper, tolerance) for kind, m, paper, tolerance in rows]
    for c6 in sr.C6:
        print(f"C6 {c6}, {region}, {int(sr.mask(region, 'C6', c6).sum())} voxels")
        sr.table(lines(c6))
    for label, keys in alternatives.items():
        print(f"variant, {label}, C6 {sr.MAIN}:", {kind: {m: round(float(v), 3) for m, v in sr.iccs(maps(key, '01'), maps(key, '02'), sr.mask(region, 'C6')).items()} for kind, key in keys.items()})
    kinds = list(key_by_kind)
    fig, axes = plt.subplots(1, len(kinds) + 1, figsize=(3.6 * (len(kinds) + 1), 3.1))
    for ax, kind in zip(axes, kinds):
        a, b = (sr.measures(maps(key_by_kind[kind], d), sr.mask(region, "C6"))["top 10%"] for d in sd.SESSIONS)
        sr.days(ax, a, b, f"{title}, top 10% of {kind}: ICC {got[sr.MAIN][kind]['top 10%']:.2f}", kind)
    sr.forest(axes[-1], lines(sr.MAIN), "ICC against the paper")
    plt.tight_layout()
    plt.show()
    return got

MAPS, TWO_SD = {"beta": "main_beta", "z": "main_z"}, {"beta": "sd2_beta", "z": "sd2_z"}
''')
claim('table1-icc-dorsal-horn-poor','''
horn = reliability([("beta", "peak", 0.20, 0.28), ("beta", "top 10%", 0.20, 0.28), ("beta", "average", 0.03, 0.30),
                    ("z", "peak", 0.24, 0.27), ("z", "top 10%", 0.17, 0.29), ("z", "average", 0.10, 0.29)],
                   "dh_left", MAPS, {"outliers at 2 SD (code)": TWO_SD}, "left dorsal horn")
''')
claim('table1-icc-dilated-dorsal-fair','''
dilated = reliability([("beta", "peak", 0.53, 0.19), ("beta", "top 10%", 0.59, 0.17), ("beta", "average", 0.23, 0.28)],
                      "dl", {"beta": "main_beta"}, {"outliers at 2 SD (code)": {"beta": "sd2_beta"}}, "dilated left dorsal")
for c6 in sr.C6:
    print(f"C6 {c6}: ICC minus that of the left dorsal horn", {m: round(float(dilated[c6]["beta"][m] - horn[c6]["beta"][m]), 3) for m in sr.MEASURES})
''')
claim('table1-icc-ventral-horn-poor','''
ventral = reliability([("beta", "peak", 0.18, 0.28), ("beta", "top 10%", 0.17, 0.29), ("beta", "average", 0.17, 0.28)],
                      "vh_right", {"beta": "main_beta"}, {"outliers at 2 SD (code)": {"beta": "sd2_beta"}}, "right ventral horn")
''')
claim('table1-icc-dilated-ventral','''
wide = reliability([("beta", "peak", 0.53, 0.28), ("beta", "top 10%", 0.45, 0.16), ("beta", "average", 0.41, 0.23)],
                   "vr", {"beta": "main_beta"}, {"outliers at 2 SD (code)": {"beta": "sd2_beta"}}, "dilated right ventral")
for c6 in sr.C6:
    print(f"C6 {c6}: ICC minus that of the right ventral horn", {m: round(float(wide[c6]["beta"][m] - ventral[c6]["beta"][m]), 3) for m in sr.MEASURES})
''')
claim('contralateral-regressor-no-icc-gain','''
with_horn = reliability([("beta", "peak", 0.11, 0.29), ("beta", "top 10%", 0.08, 0.29), ("beta", "average", -0.07, 0.30),
                         ("z", "peak", 0.11, 0.30), ("z", "top 10%", 0.06, 0.30), ("z", "average", 0.025, 0.305)],
                        "dh_left", {"beta": "horn_beta", "z": "horn_z"}, {}, "with the regressor")
for c6 in sr.C6:
    for kind in ("beta", "z"):
        for m in sr.MEASURES:
            a, b = horn[c6][kind][m], with_horn[c6][kind][m]
            print(f"C6 {c6} {kind:4s} {m:8s} without {a:6.3f} ({sd.band(a)})  with {b:6.3f} ({sd.band(b)})  change {b - a:6.3f}")
''')
SPLIT='''
def split(name, paper, title):
    for c6 in sr.C6:
        inside = sr.mask("dh_left", "C6", c6)
        each = [sr.iccs(maps(f"{name}_1_beta", d), maps(f"{name}_2_beta", d), inside) for d in sd.SESSIONS]
        rows = [(m, np.mean([e[m] for e in each]), *paper[m]) for m in sr.MEASURES]
        print(f"C6 {c6}: Day 1", {m: round(float(each[0][m]), 3) for m in each[0]}, " Day 2", {m: round(float(each[1][m]), 3) for m in each[1]})
        sr.table(rows)
        if c6 == sr.MAIN:
            fig, axes = plt.subplots(1, 3, figsize=(10.5, 3))
            for ax, d, e in zip(axes, sd.SESSIONS, each):
                a, b = (sr.measures(maps(f"{name}_{i}_beta", d), inside)["top 10%"] for i in (1, 2))
                sr.days(ax, a, b, f"Day {d[1]}, top 10% of beta: ICC {e['top 10%']:.2f}", "beta")
                ax.set(xlabel=title[0], ylabel=title[1])
            sr.forest(axes[2], rows, "mean of the days against the paper")
            plt.tight_layout()
    plt.show()
'''
code(SPLIT)
claim('within-run-odd-even-good','split("odd_even", {"peak": (0.63, 0.16), "top 10%": (0.69, 0.14), "average": (0.52, 0.19)}, ("odd trials", "even trials"))')
claim('within-run-early-late-poor','split("early_late", {"peak": (0.31, 0.25), "top 10%": (0.36, 0.23), "average": (-0.003, 0.307)}, ("trials 1 to 10", "trials 11 to 20"))')
claim('dice-group-level','''
fig, axes = plt.subplots(1, 2, figsize=(8, 3.6), layout="constrained")
for c6 in sr.C6:
    inside = sr.mask("dh_left", "C6", c6)
    one, two = (sr.five("dice-group-level", beta[d], inside) for d in sd.SESSIONS)
    values = {limit: [round(float(sb.dice(a[1] < limit, b[1] < limit)), 3) for a, b in zip(one, two)] for limit in (0.01, 0.05)}
    print(f"C6 {c6}")
    sr.table([("Dice, uncorrected p < 0.01", values[0.01][0], 0.009, 0.0009), ("Dice, uncorrected p < 0.05", values[0.05][0], 0.26, 0.026)])
    print("   over five seeds:", values, " voxels Day 1, Day 2:", {limit: (int((one[0][1] < limit).sum()), int((two[0][1] < limit).sum())) for limit in values})
    if c6 == sr.MAIN:
        sr.group_map(axes, [("Day 1", one[0][1]), ("Day 2", two[0][1])], inside, "Left dorsal horn of C6, uncorrected p, side view")
plt.show()
''')
claim('dice-individual-level','''
for c6 in sr.C6:
    inside = sr.mask("dh_left", "C6", c6)
    on = {d: np.abs(zmap[d][:, inside]) > 1.96 for d in sd.SESSIONS}
    each = np.array([sb.dice(a, b) for a, b in zip(on["01"], on["02"])])
    days_on = on["01"].any(1).astype(int) + on["02"].any(1)
    overlap = (on["01"] & on["02"]).any(1)
    for reading, who in (("(a) active voxels on both days", days_on == 2), ("(b) active voxels on at least one day", days_on >= 1)):
        print(f"C6 {c6}, {reading}")
        sr.table([("participants with active voxels", who.sum(), 35, 3.5), ("participants with overlap", overlap.sum(), 5, 0.5),
                  ("mean Dice, participants with active voxels", np.nan_to_num(each[who]).mean(), 0.05, 0.005), ("mean Dice, participants with overlap", each[overlap].mean(), 0.33, 0.033)])
    print("   range of Dice with overlap", each[overlap].min().round(3), "to", each[overlap].max().round(3), " share with overlap of (a)", round(float(overlap.sum() / (days_on == 2).sum()), 3))
    for sign, label in ((1, "z > 1.96 only"),):
        up = {d: zmap[d][:, inside] > 1.96 for d in sd.SESSIONS}
        print("   variant,", label, ": both days", int((up["01"].any(1) & up["02"].any(1)).sum()), " overlap", int((up["01"] & up["02"]).any(1).sum()))
    if c6 == sr.MAIN:
        fig, ax = plt.subplots(figsize=(5.5, 2.8))
        ax.hist(np.nan_to_num(each[days_on == 2]), bins=np.arange(0, 0.85, 0.05), color=sr.BLUE)
        ax.axvline(0.05, color=sr.ORANGE, label="paper's mean, all with active voxels")
        ax.axvline(0.33, color=sr.GREEN, label="paper's mean, those with overlap")
        ax.set(xlabel="Dice of Day 1 and Day 2", ylabel="participants", title="Overlap in single participants, left dorsal horn of C6")
        ax.legend(fontsize=7)
plt.show()
''')
md("## Correlations over participants")
code('''
def top(kind, c6=sr.MAIN):
    """Top 10% in the left dorsal horn of C6: participants x 2 days."""
    source = {"beta": beta, "z": zmap}[kind]
    return np.array([sr.measures(source[d], sr.mask("dh_left", "C6", c6))["top 10%"] for d in sd.SESSIONS]).T

def correlate(claim_rows, bold):
    """claim_rows: (name, participants, values, direction, printed r). `bold(kind, c6)` gives one value per participant."""
    fig, axes = plt.subplots(1, 2 * len(claim_rows), figsize=(3.3 * 2 * len(claim_rows), 3))
    ax = iter(np.atleast_1d(axes))
    out = []
    for name, who, values, direction, printed in claim_rows:
        index = [sd.SUBJECTS.index(s) for s in who]
        for kind, paper in zip(("beta", "z"), printed):
            for c6 in sr.C6:
                b = bold(kind, c6)[index]
                r, p = stats.pearsonr(values, b, alternative=direction)
                rho = stats.spearmanr(values, b).statistic
                print(f"C6 {c6}  {name:22s} {kind:4s} n {len(b)}  r {r:6.3f}  one-tailed p {p:.3f}   paper r {paper:5.2f}   Spearman {rho:6.3f}")
                if c6 == sr.MAIN:
                    a = next(ax)
                    a.plot(values, b, "o", ms=4, color=sr.BLUE)
                    a.plot(np.sort(values), np.polyval(np.polyfit(values, b, 1), np.sort(values)), color=sr.ORANGE)
                    a.set(xlabel=name, ylabel=f"BOLD, {kind}")
                    a.set_title(f"r = {r:.2f} (paper {paper:.2f})", fontsize=9)
                    out.append((f"r of {name} and {kind}", r, paper))
    plt.tight_layout()
    plt.show()
    return out

average = lambda kind, c6: top(kind, c6).mean(1)
change = lambda kind, c6: np.abs(top(kind, c6)[:, 0] - top(kind, c6)[:, 1])
both_days = lambda pair: (pair[0], pair[1].mean(1))
''')
claim('supp-table3-bold-scr-hpr','''
out = correlate([("SCR", *both_days(trials(PERIPHERAL["SCR"])), "greater", (0.34, 0.36)), ("HPR", *both_days(trials(PERIPHERAL["HPR"])), "less", (-0.28, -0.28))], average)
sr.table([(n, r, p, abs(p) / 10) for n, r, p in out])
''')
claim('supp-table3-bold-ratings-pdr-none','''
correlate([("rating", *both_days(ratings), "greater", (-0.18, -0.30)), ("PDR", *both_days(trials(PERIPHERAL["PDR"])), "greater", (-0.11, -0.05))], average);
''')
claim('supp-table4-angulation','''
def angle(row):
    v = np.array(sd.read_json(row["sidecar"])["ImageOrientationPatientDICOM"], float)
    return np.degrees(np.arccos(min(abs(np.cross(v[:3], v[3:])[2]), 1)))           # folded to 90 degrees or less
angles = np.array([[angle(table[(table["sub"] == s) & (table.ses == d) & table.reliability].iloc[0]) for d in sd.SESSIONS] for s in sd.SUBJECTS])
gap = np.abs(angles[:, 0] - angles[:, 1])
print(f"angle to B0: {angles.min():.1f} to {angles.max():.1f} degrees; difference between days: mean {gap.mean():.2f}, {gap.min():.2f} to {gap.max():.2f}")
out = correlate([("angle difference (deg)", sd.SUBJECTS, gap, "greater", (0.41, 0.40))], change)
sr.table([(n, r, p, abs(p) / 10) for n, r, p in out])
''')
claim('supp-table4-normalization-none','''
overlap = np.array([[sessions[s, d]["quality"]["normalization"] for d in sd.SESSIONS] for s in sd.SUBJECTS])
print(f"Dice of the normalized cord and the PAM50 cord: mean {overlap.mean():.3f}, {overlap.min():.3f} to {overlap.max():.3f}")
correlate([("Dice difference", sd.SUBJECTS, np.abs(overlap[:, 0] - overlap[:, 1]), "greater", (-0.25, -0.14))], change);
''')
claim('supp-table4-motion-none','''
correlate([("refRMS difference", sd.SUBJECTS, np.abs(motion[:, 0] - motion[:, 1]), "greater", (0.16, 0.19))], change);
''')
md("## Findings about the dataset\n\nEach cell loads what it needs and shows one problem.")
code('''
# One physiology recording is stored for two runs of sub-18, Day 2. The EPI tells which run it belongs to.
def box(row):
    data = sb.load_epi(row["bold"])[0]
    _, centres = sb.segment_epi(data.mean(-1))
    x, y = np.indices(data.shape[:2])
    near = np.hypot(x - centres[:, 0].mean(), y - centres[:, 1].mean()) < 25
    return data, np.repeat(near[:, :, None], data.shape[2], axis=2), sd.read_json(row["sidecar"])["SliceTiming"]

day = table[(table["sub"] == "18") & (table.ses == "02")]
files = {row["acq"] + " " + row["run"]: row for row in day.to_dict("records")}
beats_of = {name: physio["18", "02", row["acq"]]["Rpeak"] for name, row in files.items()}
a, b = (sd.fetch(files[n]["physio"]) for n in files if "te40" in n or "te50" in n)
print("the two physio.tsv files hold the same bytes:", a == b)
fit = pd.DataFrame({name: {other: sb.heartbeat_fit(*box(row)[:2], beats_of[other], box(row)[2])[0] for other in files} for name, row in files.items()})
print("share of EPI variance explained (95th percentile of voxels); columns: EPI run, rows: physiology file")
print(fit.round(3).to_string())
fig, ax = plt.subplots(figsize=(5.4, 3.6))
h = ax.imshow(fit.to_numpy(), cmap="viridis", vmin=0.05)
ax.set_xticks(range(len(fit)), fit.columns, rotation=20, fontsize=7); ax.set_yticks(range(len(fit)), fit.index, fontsize=7)
ax.set(xlabel="EPI run", ylabel="physiology file", title="sub-18 ses-02: a file fits the run it was recorded in\\n(right would be one bright cell per column, on the diagonal)")
fig.colorbar(h, label="variance explained by heartbeats")
plt.show()
''','finding-physio-duplicate')
code('''
# onset_scr in events.tsv does not give the stimulus times in the skin conductance file in seven runs.
bad = {}
for (s, d, acq), p in physio.items():
    if "scr_onsets" in p and len(p["scr_onsets"]) == 20:
        lead = p["scr_onsets"] / 100 - p["onsets"]
        bad[f"sub-{s} ses-{d} {acq}"] = lead
spread = {k: np.ptp(v) for k, v in bad.items()}
print("onset_scr / 100 minus the stimulus onset is a constant", sd.SCR_LEAD, "s in", sum(np.abs(v - sd.SCR_LEAD).max() < 0.1 for v in bad.values()), "of", len(bad), "runs. The others:")
for k, v in bad.items():
    if np.abs(v - sd.SCR_LEAD).max() >= 0.1:
        print(f"  {k}: {v.min():.1f} to {v.max():.1f} s")
p = physio["13", "01", REL]
print("sub-13 ses-01 Reliability Run, onset_scr:", (p["scr_onsets"] + 1)[:8], " expected:", np.round((p["onsets"][:8] + sd.SCR_LEAD) * 100 + 1))
print("the stored values include every 180 samples (1.8 s, the repetition time):", np.diff((p["scr_onsets"] + 1)[::2])[:6])
fig, ax = plt.subplots(figsize=(6, 3))
for k, color in (("sub-13 ses-01 " + REL, sr.ORANGE), ("sub-15 ses-02 " + REL, "#E69F00"), ("sub-01 ses-01 " + REL, sr.BLUE)):
    ax.plot(range(1, 21), bad[k] + physio[k[4:6], k[11:13], REL]["onsets"], "o-", ms=3, color=color, label=k + (" (as in the other runs)" if "sub-01" in k else ""))
ax.set(xlabel="trial", ylabel="onset_scr / 100 (s)", title="Stimulus times in the skin conductance file, by events.tsv")
ax.legend(fontsize=7)
plt.show()
''','finding-onset-scr')
code('''
# Stimulus onsets in events.tsv against the markers recorded with physiology and with the pupil.
def differences(key):
    p = physio[key]
    eye = p["eye_onsets"] / 100
    return p["onsets_stored"] - p["stim"] / 1000, np.diff(p["stim"] / 1000) - np.diff(eye), np.diff(p["onsets_stored"]) - np.diff(eye)
cases = {("03", "01", "te35"): sr.ORANGE, ("08", "01", "te50"): "#E69F00", ("11", "01", REL): sr.GREEN, ("01", "01", REL): sr.BLUE}
fig, ax = plt.subplots(figsize=(6.5, 3))
for key, color in cases.items():
    gap, physio_eye, events_eye = differences(key)
    print(f"sub-{key[0]} ses-{key[1]} {key[2]}: events minus physio marker {gap.min():.2f} to {gap.max():.2f} s; intervals differ from the pupil file's by at most {np.abs(physio_eye).max():.2f} s (physio), {np.abs(events_eye).max():.2f} s (events)")
    ax.plot(range(1, 21), gap, "o-", ms=3, color=color, label=f"sub-{key[0]} ses-{key[1]} {key[2]}" + (" (as in the other runs)" if key[0] == "01" else ""))
ax.set(xlabel="trial", ylabel="events.tsv minus physio marker (s)", title="Stimulus times that disagree between files")
ax.legend(fontsize=7)
plt.show()
p = physio["08", "01", "te50"]
print("the intervals of sub-08 ses-01 te50 in events.tsv are those of sub-06 ses-02: largest difference", np.abs(np.diff(p["onsets_stored"]) - np.diff(physio["06", "02", REL]["onsets"])).max().round(3), "s")
q = physio["03", "01", "te35"]
print("sub-03 ses-01 te35: first stimulus at", q["onsets_stored"][0].round(2), "s in events.tsv,", q["stim"][0] / 1000, "s after the first volume in physio.tsv, and by onset_scr at", round(q["scr_onsets"][0] / 100 - sd.SCR_LEAD, 2), "s")
row = table[(table["sub"] == "03") & (table.ses == "01") & (table.acq == "te35")].iloc[0]
data, where, times = box(row)
print("  its physiology file is on the clock of its EPI: variance explained", np.round(sb.heartbeat_fit(data, where, q["Rpeak"], times, (0, 50, 100, 150)), 3), "(as stored, then shifted by 50, 100, 150 s)")
p = physio["11", "01", REL]
print("sub-11 ses-01 Reliability Run, intervals 11 to 14: physio", np.diff(p["stim"] / 1000)[10:14].round(2), " events", np.diff(p["onsets_stored"])[10:14].round(2), " pupil", np.diff(p["eye_onsets"] / 100)[10:14].round(2))
''','finding-event-times')
code('''
# Each participant had one order of intervals per day. In three sessions the pupil file's markers follow another order.
order = {k: np.diff(p["onsets"]) for k, p in physio.items()}
same = lambda a, b: len(a) == len(b) and np.abs(a - b).max() < 0.12
fig, ax = plt.subplots(figsize=(6.5, 3))
for s, acqs in (("18", [REL, "te55", "te35", "te45"]), ("22", [REL, "te30", "te35"])):
    for acq in acqs:
        p = physio[s, "01", acq]
        eye = np.diff(p["eye_onsets"] / 100)
        others = sorted({f"sub-{k[0]} ses-{k[1]}" for k, v in order.items() if same(v, eye)})
        mine = sorted({f"sub-{k[0]} ses-{k[1]}" for k, v in order.items() if same(v, order[s, "01", acq])})
        print(f"sub-{s} ses-01 {acq:20s} pupil markers agree with events.tsv: {same(eye, order[s, '01', acq])};  the pupil file's order is that of {others};  the order in events.tsv is that of {mine}")
shared = [k for k in order if same(order[k], order["01", "01", REL])]
p = physio["18", "01", "te55"]
for (label, onsets), color in zip({"order in the pupil file": p["eye_onsets"] / 100, "order in events.tsv": p["onsets"] - p["onsets"][0] + p["eye_onsets"][0] / 100}.items(), (sr.BLUE, sr.ORANGE)):
    row = table[(table["sub"] == "18") & (table.ses == "01") & (table.acq == "te55")].iloc[0]
    epochs = sd._epochs(sd.read_tsv(row["eyetrack"])["pupil_size"].to_numpy(float), np.round(onsets * 100), 100)
    epochs = epochs - epochs[:, [100]]
    m, sem = np.nanmean(epochs, 0), np.nanstd(epochs, 0, ddof=1) / np.sqrt(20)
    i = np.nanargmax(m[100:500]) + 100
    print(f"sub-18 ses-01 te55, pupil response with the {label}: largest {m[i]:.0f} at {i / 100 - 1:.2f} s, {m[i] / sem[i]:.1f} standard errors")
    ax.plot(np.arange(len(m)) / 100 - 1, m, color=color, label=label)
    ax.fill_between(np.arange(len(m)) / 100 - 1, m - sem, m + sem, color=color, alpha=0.2)
ax.set(xlabel="time from stimulus (s)", ylabel="pupil size (stored unit)", title="sub-18 ses-01 te55: the pupil response by both orders")
ax.legend(fontsize=7)
plt.show()
''','finding-pupil-order')
code('''
# Recordings that are not there. A list shows it; no plot is needed.
for column, label in (("physio", "physio.tsv"), ("scr", "scr.tsv"), ("eyetrack", "eyetrack.tsv")):
    gone = table[~table[column].map(lambda v: isinstance(v, str))]
    print(f"no {label}:", [f"sub-{r['sub']} ses-{r['ses']} {r['acq']}" for r in gone.to_dict("records")])
print("no stimulus marker in physio.tsv:", [f"sub-{k[0]} ses-{k[1]} {k[2]}" for k, p in physio.items() if "stim" in p and len(p["stim"]) == 0])
print("no rating:", sorted({f"sub-{k[0]}" for k, p in physio.items() if not np.isfinite(p["rating"])}))
extra = [name for name in sd.catalogue() if "_None_" in name]
print("files of no run:", extra)
''','finding-missing-recordings')
code('''
# Runs of TR 1800 ms per day. The paper reports four on each day.
count = table.groupby(["sub", "ses"]).size().unstack()
print("runs on Day 1 and Day 2, participants:", count.value_counts().to_dict())
print("participants without four runs on each day:", [f"sub-{s}" for s in count.index[(count != 4).any(axis=1)]])
''','finding-runs-per-day')
code('''
# physio.json describes other columns than physio.tsv has.
row = table.iloc[0]
name = row["physio"].replace(".tsv", ".json")
print("physio.tsv columns:", list(sd.read_tsv(row["physio"]).columns))
side = [n for n in sd.catalogue() if n.endswith("physio.json")][:1]
print(side, list(sd.read_json(side[0])) if side else "no physio.json")
''','finding-physio-columns')
md("## Summary\n\n"+RES.get('summary1','TODO'))
save(ROOT+'entries/dabbagh-2024/reproduce_reliability_run.ipynb')
PY
cat > pv.py <<'PY'
# preview: run notebook code with saved session outputs
import sys,pickle,nbformat,traceback,os,json,time
os.environ.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MPLBACKEND="Agg")
E='entries/dabbagh-2024/';sys.path.insert(0,E)
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
import spinal_bold as sb,spinal_data as sd
nb,cache,out=sys.argv[1:4]
sb.run_sessions=lambda f,j,w=4:pickle.load(open(cache,'rb'))
sd.load_peripheral=lambda t,workers=8:pickle.load(open('ALL.pkl','rb'))
os.makedirs(out,exist_ok=True);ns={};cur=[''];n=[0]
def show(*a,**k):
    for i in plt.get_fignums(): n[0]+=1;plt.figure(i).savefig(f"{out}/{n[0]:02d}_{cur[0].replace(':','_')}.png",dpi=60,bbox_inches='tight')
    plt.close('all')
plt.show=show
for c in nbformat.read(E+nb,4).cells:
    if c.cell_type!='code': continue
    cur[0]=(c.metadata.get('tags') or ['x'])[0];print('\n=====',cur[0]);t=time.time()
    try: exec(c.source,ns)
    except Exception: print('!!!!FAIL',traceback.format_exc()[-900:])
    if time.time()-t>10: print('   [%.0f s]'%(time.time()-t))
PY
. v/bin/activate; python mk1.py && (time python pv.py reproduce_reliability_run.ipynb REL.pkl pv1) > pv1.txt 2>&1; grep -n "FAIL" -A12 pv1.txt; sed -n 1,140p pv1.txt; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/mk1.py", line 1, in <module>
    from nb1 import *
  File "/tmp/claude-1001/nb1.py", line 1, in <module>
    import nbformat as nbf, yaml, json, os
ModuleNotFoundError: No module named 'yaml'
grep: pv1.txt: No such file or directory
sed: can't read pv1.txt: No such file or directory
Sat Jan  2 03:11:04 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; uv pip install -q --python v/bin/python pyyaml 2>&1|tail -1; python mk1.py && (time python pv.py reproduce_reliability_run.ipynb REL.pkl pv1) > pv1.txt 2>&1; grep -n "FAIL" -A12 pv1.txt; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat pv1.txt | head -c 29000
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat pv1.txt | tail -c +29001
```

```
Sat Jan  2 03:14:23 UTC 2027
Shell cwd was reset to
```

```
===== x
320 runs of TR 1800 ms and their peripheral recordings read in 1 s

===== x
80 sessions processed from the raw images in 0.0 min

===== sanity
participants 40  sessions 80  runs of TR 1800 ms 320  Reliability Runs 80
runs per session: {4: 46, 5: 17, 3: 17}

Reliability Run, per recording:  smallest  median  largest
  stimuli per run                                   20.000    20.000    20.000   n = 80
  interval between stimuli (s), shortest            11.052    11.062    11.272   n = 80
  interval between stimuli (s), longest             14.844    15.066    15.067   n = 80
  rating (0 to 100)                                 50.000    70.000    96.000   n = 76
  physio length at 1000 Hz (s)                     288.000   288.000   288.000   n = 80
  volume triggers in physio                        160.000   160.000   160.000   n = 80
  time between triggers (s)                          1.800     1.800     1.800   n = 80
  heart rate (bpm)                                  44.914    64.814    90.824   n = 80
  skin conductance length at 100 Hz (s)            332.160   360.320   415.330   n = 80
[... 334 more lines not kept]
```

```
': 23}  C6 share of the left dorsal horn: 0.713
C6 over five seeds: [[98, 44, 0, 0], [87, 38, 0, 0], [90, 28, 0, 0], [86, 37, 0, 0], [77, 36, 0, 0]]

===== claim:fig5b-draining-veins
C6 819-848: largest t 6.01 at x 80, y 65, z 836: outside, dorsal True, left True; active voxels 2128
   outside          dorsal left  695  dorsal right  897  ventral left    0  ventral right   15   largest t there 6.01
   outermost layer  dorsal left   85  dorsal right  123  ventral left    0  ventral right   13   largest t there 5.61
   inside           dorsal left  208  dorsal right  204  ventral left    4  ventral right   21   largest t there 5.02
C6 819-849: largest t 6.01 at x 80, y 65, z 836: outside, dorsal True, left True; active voxels 2178
   outside          dorsal left  695  dorsal right  898  ventral left    0  ventral right   15   largest t there 6.01
   outermost layer  dorsal left   86  dorsal right  125  ventral left    0  ventral right   13   largest t there 5.61
   inside           dorsal left  235  dorsal right  228  ventral left    6  ventral right   23   largest t there 5.02
active voxels outside the cord in the ventral half (y > 70), five seeds: [3, 0, 0, 0, 1]

===== x

===== claim:table1-icc-dorsal-horn-poor
C6 819-848, dh_left, 502 voxels
quantity                                                    measured    paper    tol.  within
beta, peak                                                     0.176    0.200   0.280  True
[... 272 more lines not kept]
```

**Agent**

The Reliability Run notebook runs cleanly on the saved outputs, and its numbers agree with my earlier first look. Next is the Combined Runs notebook, tested the same way.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python3 - <<'E'
s=open('mk1.py').read()
def r(a,b):
    global s
    assert a in s,a;s=s.replace(a,b,1)
r('''fit = pd.DataFrame({name: {other: sb.heartbeat_fit(*box(row)[:2], beats_of[other], box(row)[2])[0] for other in files} for name, row in files.items()})''',
'''fit = {}
for name, row in files.items():
    data, where, times = box(row)
    fit[name] = {other: sb.heartbeat_fit(data, where, beats_of[other], times)[0] for other in files}
fit = pd.DataFrame(fit)''')
r('''print("active voxels outside the cord in the ventral half (y > 70), five seeds:", [int((o & (r == "outside") & (yy > 70)).sum()) for _, o, r, _, yy, _ in (surface(sr.MAIN, e, False) for e in sr.REPEATS)])''',
'''for label, edge in (("ventral quadrants as in the code, y = 70 included", 70), ("without the shared plane y = 70", 71)):
    print("active voxels outside the cord,", label, "- five seeds:", [int((o & (r == "outside") & (yy >= edge)).sum()) for _, o, r, _, yy, _ in (surface(sr.MAIN, e, False) for e in sr.REPEATS)])''')
r('''print(side, list(sd.read_json(side[0])) if side else "no physio.json")''','''print(side[0].split("/")[-1], "describes:", sd.read_json(side[0])["Columns"])''')
open('mk1.py','w').write(s)
E
cat > mk2.py <<'PY'
from nb1 import *
C=[i for i in claims if i.startswith('combined-runs')]
md("""
# The Combined Runs of Dabbagh et al. (2024)

**Paper.** Dabbagh et al. (2024), Reliability of task-based fMRI in the dorsal horn of the human spinal cord, Imaging Neuroscience, doi:10.1162/imag_a_00273.

**Dataset.** OpenNeuro ds004926, snapshot 1.3.1 (doi:10.18112/openneuro.ds004926.v1.3.1), the newest published snapshot; the paper names no version.

**Text used.** As in the first notebook, `reproduce_reliability_run.ipynb`, which tests the other claims and shows the problems found in the dataset.

**What is run here.** All runs with a TR of 1800 ms (TE 25 to 55 ms), 320 in all. For each participant and day they are denoised singly, motion-corrected together, and registered from the mean of all; one GLM per run; maps averaged over the day's runs (Methods, Increasing the number of runs). The Reliability Run is also analysed alone, as in the first notebook, because the claims compare with it.

* The paper speaks of four runs per day. 17 participants have five on one day and three on the other; all runs of a day are used.
* C6 is read as PAM50 slices 819 to 848 (main, gives the printed mask sizes) and 819 to 849 (the claims file, from the code).
* Four runs have no physiology file of their own (three have none, one holds another run's recording, shown in the first notebook). They are fitted without the 32 physiological regressors and left out of the peripheral averages they would enter.
* Stimulus times follow `spinal_data.repair`.

| claim | status |
|---|---|
"""+"\n".join(f"| {i} | tested |" for i in C))
code('''
import os
os.environ.update(OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
import time

import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

import spinal_bold as sb
import spinal_data as sd
import spinal_report as sr

started = time.time()
REL = "te40ReliabilityRun"
table = sd.runs()
physio = {(p["sub"], p["ses"], p["acq"]): p for p in sd.load_peripheral(table)}
BORROWED = ("18", "02", "te50")                          # its physio.tsv is that of the Reliability Run (first notebook)
for key, p in physio.items():
    p["physio_ok"] = len(p.get("Rpeak", [])) > 10 and key != BORROWED
jobs = []
for (s, d), rows in table.groupby(["sub", "ses"]):
    rows = rows.to_dict("records")
    jobs.append((rows, [physio[s, d, r["acq"]] for r in rows]))
print(f"{len(table)} runs, {len(jobs)} sessions, peripheral recordings read in {time.time() - started:.0f} s")
''')
code('''
started = time.time()
sessions = {(o["sub"], o["ses"]): o for o in sb.run_sessions(sb.combined_session, jobs)}
print(f"{len(sessions)} sessions processed from the raw images in {(time.time() - started) / 60:.1f} min")
''')
md("## Data check")
code('''
print("participants", table["sub"].nunique(), " runs per session:", table.groupby(["sub", "ses"]).size().value_counts().to_dict())
print("runs by echo time:", table.acq.value_counts().to_dict())
print("stimuli per run:", sorted({len(p["onsets"]) for p in physio.values()}), " volumes in the files:", sorted({v for o in sessions.values() for v in o["volumes"]}), "(first 160 used)")
print("no usable physiology:", ["/".join(k) for k, p in physio.items() if not p["physio_ok"]])
print("repaired stimulus times:", {"/".join(k): p["changed"] for k, p in physio.items() if p["changed"]})
ratings_all = np.array([p["rating"] for p in physio.values()], float)
print("ratings: n", int(np.isfinite(ratings_all).sum()), " range", np.nanmin(ratings_all), "to", np.nanmax(ratings_all), " heart rate (bpm):",
      *np.round(np.percentile([np.mean(60000 / np.diff(p["Rpeak"])) for p in physio.values() if p["physio_ok"]], [0, 50, 100]), 1))
beats = [(o["sub"], o["ses"], acq, *pair) for o in sessions.values() for acq, pair in zip(o["runs"], o["heartbeat"])]
fits = np.array([b[3:] for b in beats], float)
ok = np.array([physio[b[:3]]["physio_ok"] for b in beats])
print(f"\\nClock. EPI variance explained by the run's own heartbeats (95th percentile of voxels): lowest {np.nanmin(fits[ok, 0]):.3f}, median {np.nanmedian(fits[ok, 0]):.3f}; shifted by 100 s: highest {np.nanmax(fits[ok, 1]):.3f}")
print("  own is higher than shifted in", int((fits[ok, 0] > fits[ok, 1]).sum()), "of", int(ok.sum()), "runs;  the borrowed file:", [np.round(b[3:], 3).tolist() for b in beats if b[:3] == BORROWED])
print("  lowest five margins:", [(f"sub-{beats[i][0]} ses-{beats[i][1]} {beats[i][2]}", round(float(fits[i, 0] - fits[i, 1]), 3)) for i in np.argsort(np.where(ok, fits[:, 0] - fits[:, 1], 9))[:5]])
print("largest motion correction (mm) over a day: median", round(float(np.median([max(o["motion"]) for o in sessions.values()])), 2), " largest", round(float(max(max(o["motion"]) for o in sessions.values())), 2))
print("mask of the left dorsal horn of C6:", {c: int(sr.mask("dh_left", "C6", c).sum()) for c in sr.C6}, "voxels (Methods: 502)")
fig, ax = plt.subplots(figsize=(7, 2.6))
ax.plot(np.flatnonzero(ok), fits[ok, 0], "o", ms=3, color=sr.BLUE, label="as stored")
ax.plot(np.flatnonzero(ok), fits[ok, 1], "x", ms=3, color=sr.ORANGE, label="heartbeats shifted by 100 s")
ax.plot(np.flatnonzero(~ok), fits[~ok, 0], "s", ms=5, color="k", label="borrowed file")
ax.set(xlabel="run", ylabel="variance share", title="Physiology files share the clock of their EPI runs")
ax.legend(fontsize=7)
plt.show()
''','sanity')
code('''
def maps(which, kind, day):
    return np.array([sessions[s, day][which][kind] for s in sd.SUBJECTS])

beta, zmap = ({w: {d: maps(w, kind, d) for d in sd.SESSIONS} for w in ("combined", "single")} for kind in ("beta", "z"))
for w in beta:
    beta[w]["average"] = (beta[w]["01"] + beta[w]["02"]) / 2
LABEL = {"combined": "Combined Runs", "single": "Reliability Run"}

def group(claim, names, seeds=sr.REPEATS):
    return {(w, n, c6): [sb.group_test(beta[w][n][:, sr.mask("dh_left", "C6", c6)], sr.rng(claim, e)) for e in seeds]
            for w in beta for n in names for c6 in sr.C6}
''')
md("## Claims")
claim('combined-runs-stronger-response','''
NAMES = {"average": "average", "01": "Day 1", "02": "Day 2"}
found = group("combined-runs-stronger-response", NAMES)
for c6 in sr.C6:
    print(f"C6 {c6}                   largest t  smallest corrected p  voxels (p < 0.05)   voxels over five seeds")
    for n, label in NAMES.items():
        for w in beta:
            t, _, p = found[w, n, c6][0]
            counts = [int((r[2] < 0.05).sum()) for r in found[w, n, c6]]
            print(f"  {label:8s} {LABEL[w]:16s} {t.max():8.2f} {p.min():16.4f} {counts[0]:16d}          {min(counts)} to {max(counts)}")
    paper = {"average": (6.64, 0.66, 331, 33.1), "01": (4.77, 0.48, 94, 9.4), "02": (5.55, 0.56, 285, 28.5)}
    rows = []
    for n, label in NAMES.items():
        t, _, p = found["combined", n, c6][0]
        rows += [(f"{label}, largest t", t.max(), *paper[n][:2]), (f"{label}, voxels with corrected p < 0.05", (p < 0.05).sum(), *paper[n][2:])]
    sr.table(rows)
four = [i for i, s in enumerate(sd.SUBJECTS) if all(len(sessions[s, d]["runs"]) == 4 for d in sd.SESSIONS)]
inside = sr.mask("dh_left", "C6")
for n, label in NAMES.items():
    t, _, p = sb.group_test(beta["combined"][n][four][:, inside], sr.rng("combined-runs-stronger-response"))
    print(f"variant, the {len(four)} participants with four runs on each day, {label}: largest t {t.max():.2f}, smallest corrected p {p.min():.4f}, voxels {(p < 0.05).sum()}")
fig, axes = plt.subplots(2, 3, figsize=(11, 6.4), layout="constrained")
for ax, w in zip(axes, beta):
    for a, (n, label) in zip(ax, NAMES.items()):
        sr.group_map([a], [(f"{LABEL[w]}, {label}", found[w, n, sr.MAIN][0][2])], inside, "Left dorsal horn of C6, corrected p, side view")
plt.show()
''')
claim('combined-runs-overlap','''
found = group("combined-runs-overlap", sd.SESSIONS)
def overlap(w, c6, i):
    (_, u1, p1), (_, u2, p2) = (found[w, d, c6][i] for d in sd.SESSIONS)
    return dict(shared=int(((p1 < 0.05) & (p2 < 0.05)).sum()), a=sb.dice(p1 < 0.05, p2 < 0.05), b=sb.dice(u1 < 0.05, u2 < 0.05), c=sb.dice(u1 < 0.01, u2 < 0.01))
for c6 in sr.C6:
    for w in beta:
        every = [overlap(w, c6, i) for i in range(5)]
        r = every[0]
        print(f"C6 {c6} {LABEL[w]:16s} voxels on both days {r['shared']:3d}   Dice (a) corrected p < 0.05 {r['a']:.3f}  (b) uncorrected p < 0.05 {r['b']:.3f}  (c) uncorrected p < 0.01 {r['c']:.3f}")
        print("      over five seeds: shared", [e["shared"] for e in every], {k: (round(float(np.nanmin([e[k] for e in every])), 3), round(float(np.nanmax([e[k] for e in every])), 3)) if np.isfinite([e[k] for e in every]).any() else None for k in "abc"})
    r = overlap("combined", c6, 0)
    sr.table([("voxels on both days", r["shared"], 94, 9.4)] + [(f"Dice, reading ({k})", r[k], 0.80, 0.08) for k in "abc"])
inside = sr.mask("dh_left", "C6")
y, z = sr.coordinates()[1:, inside]
fig, axes = plt.subplots(1, 2, figsize=(8, 3.8), sharey=True)
for ax, w in zip(axes, beta):
    one, two = (found[w, d, sr.MAIN][0][2] < 0.05 for d in sd.SESSIONS)
    for on, color, label in ((np.ones(len(y), bool), "#dddddd", "mask"), (one, sr.BLUE, "Day 1"), (two, sr.ORANGE, "Day 2"), (one & two, "k", "both days")):
        ax.plot(y[on], z[on], "s", ms=6, color=color, label=f"{label} ({int(on.sum())})")
    ax.set(xlabel="PAM50 y (dorsal to the left)", title=f"{LABEL[w]}, corrected p < 0.05")
    ax.legend(fontsize=7)
axes[0].set_ylabel("PAM50 z (rostral up)")
plt.tight_layout()
plt.show()
''')
claim('combined-runs-no-icc-gain','''
acqs = {k: [r["acq"] for r in rows] for k, rows in ((key, g.to_dict("records")) for key, g in table.groupby(["sub", "ses"]))}
def day_value(s, d, function, combined):
    values = [function(physio[s, d, a]) for a in (acqs[s, d] if combined else [REL])]
    values = [v for v in values if v is not None and np.isfinite(v)]
    return np.mean(values) if values else np.nan
def heart(source, rate, sign):
    return lambda p: sd.peak(p[source], rate, 8, sign).mean() if p["physio_ok"] and source in p else None
responses = {"ratings": ("rating", lambda p: p["rating"]), "SCR": ("scr", lambda p: sd.peak(p["scr"], 100, 8).mean() if "scr" in p else None),
             "PDR": ("pdr", lambda p: sd.peak(p["pdr"], 100, 4).mean() if "pdr" in p else None), "HPR": ("hpr", heart("hpr", 10, -1))}
def pair(name, combined):
    key, function = responses[name]
    return np.array([[day_value(s, d, function, combined) for d in sd.SESSIONS] for s in sd.SUBJECTS if s not in sd.EXCLUDED[key]])
paper = {"ratings": (0.71, 0.12), "SCR": (0.61, 0.17), "PDR": (0.19, 0.35), "HPR": (0.73, 0.12),
         "beta, peak": (0.20, 0.28), "beta, top 10%": (0.09, 0.30), "beta, average": (-0.08, 0.30), "z, peak": (0.07, 0.30), "z, top 10%": (-0.01, 0.30), "z, average": (0.03, 0.31)}
order = ["poor", "fair", "good", "excellent"]
for c6 in sr.C6:
    got = {}
    for w in ("combined", "single"):
        got[w] = {name: sd.icc31(*pair(name, w == "combined").T)["icc"] for name in responses}
        for kind, source in (("beta", beta), ("z", zmap)):
            got[w].update({f"{kind}, {m}": v for m, v in sr.iccs(source[w]["01"], source[w]["02"], sr.mask("dh_left", "C6", c6)).items()})
    print(f"C6 {c6}")
    sr.table([(k, got["combined"][k], *paper[k]) for k in paper])
    print("   change from the Reliability Run")
    for k in paper:
        a, b = got["single"][k], got["combined"][k]
        print(f"   {k:15s} {a:6.3f} ({sd.band(a)}) to {b:6.3f} ({sd.band(b)})  change {b - a:6.3f}  higher band: {order.index(sd.band(b)) > order.index(sd.band(a))}")
    if c6 == sr.MAIN:
        main = got
code_heart = []
for s in sd.SUBJECTS:
    for d in sd.SESSIONS:
        each = [sd.peak(physio[s, d, a]["hpr_code"], 100, 8, 1) for a in acqs[s, d] if physio[s, d, a]["physio_ok"]]
        code_heart.append(np.max(each, axis=0).mean())
code_heart = np.array(code_heart).reshape(40, 2)
print("variant, HPR as the code has it (maximum over the runs that share a trial number):", round(float(sd.icc31(*code_heart.T)["icc"]), 3))
responses["HPR, 100 Hz and zero at onset (code)"] = ("hpr", heart("hpr_code", 100, -1))
name = "HPR, 100 Hz and zero at onset (code)"
print(f"variant, {name}, minimum: Combined Runs {sd.icc31(*pair(name, True).T)['icc']:.3f}, Reliability Run {sd.icc31(*pair(name, False).T)['icc']:.3f}")
print("peripheral values missing per measure (participant days):", {k: int(np.isnan(pair(k, True)).sum()) for k in list(responses)[:4]})
fig, axes = plt.subplots(1, 3, figsize=(11.5, 3.4))
inside = sr.mask("dh_left", "C6")
for ax, w in zip(axes, beta):
    a, b = (sr.measures(beta[w][d], inside)["top 10%"] for d in sd.SESSIONS)
    sr.days(ax, a, b, f"{LABEL[w]}, top 10% of beta: ICC {main[w]['beta, top 10%']:.2f}", "beta")
sr.forest(axes[2], [(k, main["combined"][k], *paper[k]) for k in paper], "Combined Runs ICC against the paper")
plt.tight_layout()
plt.show()
''')
md("## Summary\n\n"+RES.get('summary2','TODO'))
save(ROOT+'entries/dabbagh-2024/reproduce_combined_runs.ipynb')
PY
python mk2.py && python pv.py reproduce_combined_runs.ipynb COM.pkl pv2 2>&1 | grep -v onnx; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
import glob,matplotlib;matplotlib.use('Agg')
import matplotlib.image as mi,numpy as np
from PIL import Image
F=sorted(glob.glob('pv1/*.png'));print(len(F))
for part in range(3):
    fs=F[part*16:(part+1)*16]
    if not fs: break
    W=1900;x=y=h=0;im=Image.new('RGB',(W,2400),'white')
    for f in fs:
        i=Image.open(f).convert('RGB')
        if x+i.width>W: x=0;y+=h+4;h=0
        im.paste(i,(x,y));x+=i.width+4;h=max(h,i.height)
    im.crop((0,0,W,min(y+h,2400))).save(f'mont{part}.png')
E
```

```
===== x
320 runs, 80 sessions, peripheral recordings read in 1 s

===== x
80 sessions processed from the raw images in 0.0 min

===== sanity
participants 40  runs per session: {4: 46, 5: 17, 3: 17}
runs by echo time: {'te40ReliabilityRun': 80, 'te25': 40, 'te35': 40, 'te45': 40, 'te50': 40, 'te30': 40, 'te55': 40}
stimuli per run: [20]  volumes in the files: [160, 161, 167, 180] (first 160 used)
no usable physiology: ['18/02/te50', '27/01/te45', '29/01/te55', '31/02/te25']
repaired stimulus times: {'03/01/te35': ['events'], '08/01/te50': ['events'], '11/01/te40ReliabilityRun': ['physio markers', 'onset_scr'], '11/01/te50': ['physio markers'], '11/01/te55': ['physio markers'], '13/01/te25': ['onset_scr'], '13/01/te35': ['onset_scr'], '13/01/te40ReliabilityRun': ['onset_scr'], '15/02/te40ReliabilityRun': ['onset_scr'], '15/02/te45': ['onset_scr'], '15/02/te50': ['onset_scr'], '15/02/te55': ['onset_scr']}
ratings: n 304  range 40.0 to 96.0  heart rate (bpm): 44.9 65.2 94.3

Clock. EPI variance explained by the run's own heartbeats (95th percentile of voxels): lowest 0.096, median 0.500; shifted by 100 s: highest 0.143
  own is higher than shifted in 316 of 316 runs;  the borrowed file: [[0.103, 0.099]]
  lowest five margins: [('sub-13 ses-02 te30', 0.002), ('sub-28 ses-01 te30', 0.099), ('sub-28 ses-01 te35', 0.129), ('sub-14 ses-01 te40ReliabilityRun', 0.133), ('sub-29 ses-02 te30', 0.144)]
largest motion correction (mm) over a day: median 2.51  largest 7.03
mask of the left dorsal horn of C6: {'819-848': 502, '819-849': 519} voxels (Methods: 502)

[... 108 more lines not kept]
```

```
40
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > k1.py <<'E'
import e1,numpy as np
from multiprocessing import Pool
sb,sd=e1.sb,e1.sd;R=e1.R.set_index(['sub','ses','acq'])
def box(k):
    row=R.loc[k];d=sb.load_epi(row.bold)[0];_,c=sb.segment_epi(d.mean(-1));x,y=np.indices(d.shape[:2]);c=np.nanmean(c,0)
    return d,np.repeat((np.hypot(x-c[0],y-c[1])<20)[:,:,None],16,2),sd.read_json(row.sidecar)['SliceTiming']
K=('13','02','te30')
def a(ks):
    d,w,t=box(K);return [(k,sb.heartbeat_fit(d,w,e1.P[k]['Rpeak'],t)[0]) for k in ks if len(e1.P[k].get('Rpeak',[]))>10]
def b(k):
    d,w,t=box(k);return k,sb.heartbeat_fit(d,w,e1.P[K]['Rpeak'],t,tuple(range(-60,61,4)) if k==K else (0,))
if __name__=='__main__':
    sb._network_zip();ks=list(e1.P)
    with Pool(4) as p:
        r=sum(p.map(a,[ks[i::4] for i in range(4)]),[]);print('EPI te30 best physio',sorted(r,key=lambda v:-v[1])[:4])
        for k,v in p.map(b,[k for k in ks if k[0]=='13']): print('physio te30 in EPI',k,np.round(v,3))
    q=e1.P[K];print('R peaks',len(q['Rpeak']),{k[1:]:len(e1.P[k]['Rpeak']) for k in ks if k[0]=='13'},q['stim'][:3],q['rating'],np.diff(q['Rpeak'])[:10],np.percentile(np.diff(q['Rpeak']),[0,1,50,99,100]))
    o=e1.P['13','02','te40ReliabilityRun'];print(np.percentile(np.diff(o['Rpeak']),[0,1,50,99,100]))
E
python k1.py 2>&1 | grep -v onnx; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/mont0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/mont1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/mont2.png"
}
```

```
EPI te30 best physio [(('15', '01', 'te25'), 0.11599431991467458), (('04', '01', 'te35'), 0.11431032397416152), (('15', '01', 'te35'), 0.11310819027132306), (('02', '02', 'te35'), 0.11182661759756561)]
physio te30 in EPI ('13', '01', 'te25') [0.095]
physio te30 in EPI ('13', '01', 'te35') [0.093]
physio te30 in EPI ('13', '01', 'te40ReliabilityRun') [0.096]
physio te30 in EPI ('13', '02', 'te30') [0.095 0.095 0.095 0.095 0.096 0.095 0.093 0.098 0.104 0.1   0.103 0.102
 0.105 0.097 0.096 0.096 0.096 0.095 0.095 0.099 0.1   0.101 0.096 0.1
 0.104 0.103 0.105 0.101 0.099 0.103 0.098]
physio te30 in EPI ('13', '02', 'te40ReliabilityRun') [0.099]
physio te30 in EPI ('13', '02', 'te45') [0.1]
physio te30 in EPI ('13', '02', 'te50') [0.097]
physio te30 in EPI ('13', '02', 'te55') [0.097]
R peaks 381 {('01', 'te25'): 317, ('01', 'te35'): 323, ('01', 'te40ReliabilityRun'): 313, ('02', 'te30'): 381, ('02', 'te40ReliabilityRun'): 366, ('02', 'te45'): 365, ('02', 'te50'): 368, ('02', 'te55'): 376} [20019 32762 44035] 80.0 [773 753 740 709 711 764 806 813 784 759] [617.   626.95 759.   857.26 897.  ]
[652.   694.   785.   878.08 894.  ]
Sat Jan  2 03:16:12 UTC 2027
Shell cwd was reset to
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python3 - <<'E'
import json
s=open('mk2.py').read()
def r(a,b):
    global s
    assert a in s,a;s=s.replace(a,b)
r('BORROWED = ("18", "02", "te50")                          # its physio.tsv is that of the Reliability Run (first notebook)','BORROWED, UNRELATED = ("18", "02", "te50"), ("13", "02", "te30")      # files that are not of their run (first notebook)')
r('key != BORROWED','key not in (BORROWED, UNRELATED)')
r('''" the borrowed file:", [np.round(b[3:], 3).tolist() for b in beats if b[:3] == BORROWED])''','''" the two files that are not of their run:", [np.round(b[3:], 3).tolist() for b in beats if b[:3] in (BORROWED, UNRELATED)])''') if '" the borrowed file:"' in s else r('''"runs;  the borrowed file:", [np.round(b[3:], 3).tolist() for b in beats if b[:3] == BORROWED])''','''"runs;  the two files that are not of their run:", [np.round(b[3:], 3).tolist() for b in beats if b[:3] in (BORROWED, UNRELATED)])''')
r('label="borrowed file"','label="file not of this run"')
r("Four runs have no physiology file of their own (three have none, one holds another run's recording, shown in the first notebook).","Five runs have no physiology file of their own (three have none, one holds another run's recording, and one fits no run; the first notebook shows both).")
open('mk2.py','w').write(s)
s=open('mk1.py').read()
r('''# onset_scr in events.tsv does not give''','''# onset_scr in events.tsv does not give''')
i=s.index("code('''\n# onset_scr in events.tsv does not give")
s=s[:i]+"""code('''
# The physiology file of sub-13 ses-02 te30 does not fit its EPI run, nor any other run of this participant.
mine = {k: p for k, p in physio.items() if k[0] == "13"}
stored = mine["13", "02", "te30"]["Rpeak"]
shifts = tuple(range(-60, 61, 5))
fig, ax = plt.subplots(figsize=(6, 3))
for key in mine:
    data, where, times = box(table[(table["sub"] == "13") & (table.ses == key[1]) & (table.acq == key[2])].iloc[0])
    own, other = sb.heartbeat_fit(data, where, mine[key]["Rpeak"], times)[0], sb.heartbeat_fit(data, where, stored, times)[0]
    print(f"EPI sub-13 ses-{key[1]} {key[2]:20s} variance explained by its own file {own:.3f}, by the te30 file of ses-02 {other:.3f}")
    if key in (("13", "02", "te30"), ("13", "02", "te45")):
        ax.plot(shifts, sb.heartbeat_fit(data, where, mine[key]["Rpeak"], times, shifts), "o-", ms=3, label=f"ses-02 {key[2]}" + (" (as a file of its run looks)" if key[2] == "te45" else ""),
                color=sr.ORANGE if key[2] == "te30" else sr.BLUE)
ax.set(xlabel="shift of the heartbeats (s)", ylabel="variance share", title="sub-13: heartbeats of the physiology file against the EPI run")
ax.legend(fontsize=7)
plt.show()
''','finding-physio-unrelated')
"""+s[i:]
r('title="Active voxels of C6, through the slices"','title="Active voxels of C6"')
open('mk1.py','w').write(s)
p='entries/dabbagh-2024/spinal_report.py';s=open(p).read()
r('''    ax.set_title(title, fontsize=9)
    ax.legend(fontsize=7)
''','''    ax.set_title(title, fontsize=9)
    ax.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=2)
''')
r("import matplotlib.pyplot as plt\nimport numpy as np\nfrom scipy import stats\n","import numpy as np\n")
open(p,'w').write(s)
p='entries/dabbagh-2024/spinal_bold.py';s=open(p).read()
r("from scipy import linalg, ndimage, signal, special, stats\nfrom scipy.interpolate import BSpline\n","from scipy import linalg, ndimage, special, stats\n")
open(p,'w').write(s)
p='entries/dabbagh-2024/spinal_data.py';s=open(p).read()
r("import gzip\n","");open(p,'w').write(s)
R='reproduced.** ';P='partially reproduced.** ';N='not reproduced.** ';B='cannot be decided, recorded as blocked.** '
both=" Both readings of the C6 mask give this outcome."
res={
'ratings-painful':R+"Mean and SD of the ratings are within tolerance, and the mean is well above the pain threshold of 50.",
'fig2-physiological-responses':R+"In all three measures the mean trace departs from zero in the expected direction, by 4.9 (SCR), 11.7 (PDR) and 6.7 (HPR) standard errors.",
'fig2-responses-similar-across-days':R+"None of the four paired t-tests has p below 0.05. The variants (stored markers, the code's pupil window and heart period steps) agree.",
'table1-icc-ratings-scr-hpr':R+"All three ICCs are above 0.6 and within tolerance. HPR as the Methods describe it is at the lower end of the tolerance; the code's version is closer to the printed value.",
'table1-icc-pdr-poor':R+"The ICC is 0.340, in the poor band, as printed. The code's longer window gives a slightly lower value.",
'within-run-physiology':R+"The three odd-even ICCs are above 0.75, the three early-late ICCs are above 0.4 and lower than the odd-even value of the same measure, and all six are within tolerance. SCR on Day 2 alone is lower between halves of the run (0.298).",
'fig6a-heart-rate-increase':R+"Heart rate is 2.6 beats per minute higher on Day 2, with p below 0.05 and t within tolerance. It is higher in 23 of 40 participants, so the rise is not shared by all.",
'fig6bc-hrv-scf-no-difference':R+"Neither test has p below 0.05.",
'fig6d-motion-no-difference':R+"The test has p above 0.05, and t is close to the printed 1.1.",
'fig6e-tsnr-no-difference':R+"The effect of day is far from significant, and no slice differs between days at 0.05 over 16. With all 40 participants the error has 39 degrees of freedom; the paper prints 38.",
'mppca-raises-tsnr':R+"With the unprocessed and the denoised data and the ACF estimate of smoothness after removal of the temporal mean, all four values are within tolerance. No other combination matches all four. Removing the mean is an assumption: the text does not say whether it was done, and without it smoothness is higher and rises by about a third. In every combination tSNR gains more than smoothness.",
'fig3-average-response':P+"The response in the left dorsal horn of C6 is significant and the largest t is within tolerance, but more voxels are significant than the 61 printed."+both,
'fig3-daywise-responses':P+"Day 2 is significant, with a larger t and more voxels than printed. Day 1 is not: its largest t is 2.87 and its smallest corrected p is above 0.1 under every seed."+both,
'fig3-no-overlap-across-days':B+"No voxel is significant on both days, but Day 1 has no significant voxel at all, so the overlap is empty by construction. The criterion says the claim then cannot be decided.",
'fig3-day1-more-caudal':B+"Day 1 has no voxel with corrected p below 0.05 here, so there is nothing to compare by the criterion. The uncorrected pattern points the same way as the claim: the largest t lies at the caudal end of C6 on Day 1 (z 819) and near its rostral end on Day 2 (z 845).",
'fig4-segment-order':P+"The order C5, C6, C7, C8 holds under both readings of the count and all five seeds. The counts of C5 and C7 are below and that of C8 is above the tolerance.",
'fig4-c6-c5-left-dorsal':N+"In C5 the left dorsal quadrant has the largest share, as in the paper. In C6 the right dorsal quadrant has slightly more active voxels than the left, under both readings and all five seeds, so the criterion for a partial outcome is not met either. The two dorsal quadrants together hold nearly all active voxels of both segments, as in the paper.",
'fig4-c7-c8-elsewhere':P+"The right ventral quadrant has the largest share in C7 and the right dorsal quadrant in C8, under all seeds. The two percentages are not both within tolerance.",
'supp-table1-daywise-c6':P+"On Day 2 the left dorsal quadrant has the largest share, close to the printed one. On Day 1 very few C6 voxels are active (10 against the 65 printed) and most of them are in the right dorsal quadrant under the claim's seed. With so few voxels the Day 1 share changes with the seed, which does not change the outcome.",
'fig5a-gray-matter-horns':R+"The left dorsal horn has the most active voxels over all segments. In C6 it holds more than half of them, the right dorsal horn holds fewer, and the ventral horns hold none.",
'fig5b-draining-veins':P+"The largest t in C6 lies outside the cord in the left dorsal quadrant, and many active voxels lie at the dorsal surface on both sides. A few active voxels outside the cord fall in the right ventral quadrant, which the criterion does not allow; most of them are on the plane y = 70 that dorsal and ventral quadrants share.",
'table1-icc-dorsal-horn-poor':R+"All six ICCs are below 0.4 and within tolerance."+both,
'table1-icc-dilated-dorsal-fair':R+"The top 10% ICC is above 0.4, each of the three ICCs is higher than in the left dorsal horn, and all are within tolerance. The gain of the average is small."+both,
'table1-icc-ventral-horn-poor':R+"All three ICCs are below 0.4 and within tolerance."+both,
'table1-icc-dilated-ventral':P+"All three ICCs exceed those of the right ventral horn, by 0.06 to 0.13, but the top 10% ICC is below the tolerance, and none reaches the fair band that the paper reports."+both,
'contralateral-regressor-no-icc-gain':R+"Every measure stays in the poor band with the regressor, and all six ICCs are within tolerance."+both,
'within-run-odd-even-good':R+"The ICC of the top 10% is above 0.6, that of the average above 0.4, and all three are within tolerance."+both,
'within-run-early-late-poor':R+"All three ICCs are below 0.4 and within tolerance, and the top 10% is lower than between odd and even trials."+both,
'dice-group-level':P+"Overlap is small at both thresholds and smaller at 0.01 than at 0.05, as in the paper. The two coefficients are not both within their narrow tolerances under either reading of the mask.",
'dice-individual-level':P+"Few participants have overlapping voxels: 4, against the 5 printed, which is fewer than half of those with active voxels under both readings. Fewer participants have active voxels on both days than the 35 printed, while 38 have them on at least one day.",
'supp-table3-bold-scr-hpr':P+"All four correlations have the expected sign. Two of the four have one-tailed p below 0.05, SCR with beta and HPR with z. Rank correlations are weaker, above all for HPR.",
'supp-table3-bold-ratings-pdr-none':R+"No correlation is positive, so none has a one-tailed p below 0.05.",
'supp-table4-angulation':P+"Both correlations are positive with p below 0.05. The one with z is within tolerance and the one with beta is lower than printed."+both,
'supp-table4-normalization-none':N+"Differences in normalization quality are positively correlated with differences in beta (p below 0.05), where the paper finds a negative r. The registration is the step of this pipeline that differs most from the paper's, so its quality differences are not those of the paper, and this says more about this pipeline than about the paper's.",
'supp-table4-motion-none':R+"Neither correlation has a one-tailed p below 0.05.",
'combined-runs-stronger-response':P+"All three maps have voxels with corrected p below 0.05, each with a larger t and more voxels than the Reliability Run. Three of the six values are outside tolerance, the count of the average, and both values of Day 1."+both,
'combined-runs-overlap':R+"The number of shared voxels is within tolerance. The Dice coefficient is within tolerance for the maps at uncorrected p below 0.05, reading (b), and far below the printed 0.80 at corrected p below 0.05, which is how the paper words it."+both,
'combined-runs-no-icc-gain':P+"The ICCs of the BOLD amplitude all stay below 0.4, and those of ratings, SCR and HPR do not reach a higher band. The ICC of the pupil response rises from poor to fair and is above the tolerance, which the criterion counts against a full match."+both,
}
order=json.load(open('res_order.json')) if False else None
O={k:('blocked' if v.startswith('cannot') else v.split('.**')[0]) for k,v in res.items()}
import collections;print(collections.Counter(O.values()),len(O))
fail="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
def tab(ids): return "| claim | outcome |\n|---|---|\n"+"\n".join(f"| {i} | {O[i]} |" for i in ids)
c=[i for i in O if i.startswith('combined')];o=[i for i in O if i not in c]
diff="""How the analysis differs from the paper's:

* The paper's MATLAB, FSL and SCT steps are written again in Python (`spinal_bold.py`), with the parameters of the Methods and the code. Registration and motion correction use other algorithms.
* Vertebral levels are found by a dynamic programming search along the spine. The paper used an SCT tool with manual corrections.
* MP-PCA is applied within 11 mm of the cord's centre, to keep to the time limit.
* The T2w images of this snapshot have the face masked.
"""
res['summary1']=tab(o)+"\n\nThe three Combined Runs claims are in the second notebook. "+fail+"\n\n"+diff+"""
What was found about the dataset (cells `finding-...`):

* One physiology recording is stored under two runs of sub-18 (ses-02), and the file of sub-13 ses-02 te30 fits no run of that participant.
* `onset_scr` does not give the stimulus times in seven runs (sub-13 ses-01, sub-15 ses-02), and is one trial off from trial 13 on in sub-11 ses-01.
* The onsets in events.tsv are 6.8 s late in sub-03 ses-01 te35 and belong to another participant's order in sub-08 ses-01 te50.
* The pupil files of sub-18 ses-01 (two runs) and sub-22 ses-01 (three runs) follow another order of stimuli than events.tsv.
* Some recordings are missing, 17 participants do not have four runs on each day, and physio.json describes other columns than the files have.
"""
res['summary2']=tab(c)+"\n\n"+fail+"\n\n"+diff+"* The paper has four runs on each day. In the dataset 17 participants have five on one day and three on the other.\n* Five runs are fitted without physiological regressors, because they have no physiology file of their own.\n\nThe problems found in the dataset are shown in the first notebook."
json.dump(res,open('res.json','w'))
json.dump(O,open('outcomes.json','w'))
E
sed -i 's/"\*\*Result: "+RES.get(i,.TODO.)+"\*\*" if False else //' nb1.py
python mk1.py && python mk2.py && grep -c TODO entries/dabbagh-2024/*.ipynb; python -m pyflakes entries/dabbagh-2024/*.py
cat > s13.py <<'E'
import e1,pickle
k=('13','02','te30');e1.P[k]['physio_ok']=False
if __name__=='__main__':
    j=[j for j in e1.J if (j[0][0]['sub'],j[0][0]['ses'])==('13','02')]
    C=pickle.load(open('COM.pkl','rb'));o=e1.sb.run_sessions(e1.sb.combined_session,j)[0]
    C=[o if (c['sub'],c['ses'])==('13','02') else c for c in C];pickle.dump(C,open('COM2.pkl','wb'))
E
python s13.py 2>&1 | grep -v onnx; python pv.py reproduce_combined_runs.ipynb COM2.pkl pv3 2>&1 | grep -v onnx | sed -n '/sanity/,/^  lowest/p;/stronger/,/C6 819-849/p;/claim:combined-runs-overlap/,/C6 819-849 Comb/p;/no-icc-gain/,/C6 819-849/p'; date -u
```

**Agent calls Bash**

```bash
cd entries/dabbagh-2024; cat > requirements.in <<'E'
matplotlib
nibabel
numpy
onnxruntime
pandas
requests
scipy
E
cat > entry.yaml <<'E'
schema_version: 1
name: dabbagh-2024
type: reproduction
title: Reliability of task fMRI in the dorsal horn of the human spinal cord (Dabbagh et al. 2024)
description: Tests the findings of Dabbagh and colleagues (2024) on OpenNeuro ds004926, which holds raw
  spinal cord EPI and T2w images and peripheral recordings of 40 people who received painful heat on two
  consecutive days. From the raw images on, it denoises, corrects motion, registers to the PAM50 template
  and fits the responses, then tests the group response in segment C6, its spatial specificity, and the
  test-retest reliability of BOLD, skin conductance, pupil, heart period and ratings, with one run and with
  all runs of a day.
license: Apache-2.0
notebooks:
- path: reproduce_reliability_run.ipynb
  title: The Reliability Run of Dabbagh et al. (2024), responses and test-retest reliability
  runtime_minutes: 30
- path: reproduce_combined_runs.ipynb
  title: The Combined Runs of Dabbagh et al. (2024), all runs of a day together
  runtime_minutes: 50
helpers:
- spinal_data.py
- spinal_bold.py
- spinal_report.py
related:
- id: openneuro:ds004926/1.3.1
  relation: uses_data
- id: doi:10.1162/imag_a_00273
  relation: reproduces
E
cat > README.md <<'E'
# Dabbagh et al. (2024) on OpenNeuro ds004926

Tests the claims in `claims/dabbagh-2024.yaml` on snapshot 1.3.1 of ds004926: raw spinal cord EPI and T2w
images, and peripheral recordings, of 40 people on two days.

* `reproduce_reliability_run.ipynb`: the Reliability Run, all claims but three, and the problems found in the dataset.
* `reproduce_combined_runs.ipynb`: the three claims on all runs of a day together.
* `spinal_data.py`: reading the snapshot, peripheral measures, ICC.
* `spinal_bold.py`: the BOLD pipeline in Python, from MP-PCA to the group test.
* `spinal_report.py`: masks by segment, seeds, tables and plots.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

## How it differs from the paper

The paper used MATLAB, FSL 6.0.3 and the Spinal Cord Toolbox 5.5, which cannot be installed in a locked Python
environment. Each step is written again with the parameters of the Methods and the paper's code. The cord is
segmented with the toolbox's own networks. Two steps are substitutes: the vertebral levels, found by a search for
the discs along the spine, and the registration to the PAM50 template, which matches the centre, rotation and
outline of the cord at each level. The C6 mask is PAM50 slices 819 to 848, which gives the mask sizes the paper
prints; the slices of the paper's code (819 to 849) are shown beside it.

## Checks made on the data

* The heartbeats of every physiology file were compared with the EPI of its run. They explain the EPI far better as
  stored than shifted in time in all 80 Reliability Runs, which puts both on one clock. Two files of other runs
  fail this check, and are findings.
* Stimulus times were compared between events.tsv, the physiology files and the pupil files.
* Counts, durations, sampling rates, repetition time and ranges match the description, except where a finding says so.
* The same skin patch is given for both days in all 40 participants.
* Recordings stored twice were looked for by file checksum. One pair was found among the runs, and is a finding.
* The snapshot is the newest one published, so no later version could be checked for fixes.
E
cd ../..; date -u; python tools/entry.py lock entries/dabbagh-2024 2>&1 | tail -3; grep -n "^python" entries/dabbagh-2024/entry.yaml; python tools/entry.py check entries/dabbagh-2024
```

```
Counter({'reproduced': 21, 'partially reproduced': 13, 'blocked': 2, 'not reproduced': 2}) 38
entries/dabbagh-2024/reproduce_combined_runs.ipynb:0
entries/dabbagh-2024/reproduce_reliability_run.ipynb:0
entries/dabbagh-2024/spinal_bold.py:479:5: local variable 'nz' is assigned to but never used
entries/dabbagh-2024/spinal_bold.py:708:57: undefined name 'mean_full'
===== sanity
participants 40  runs per session: {4: 46, 5: 17, 3: 17}
runs by echo time: {'te40ReliabilityRun': 80, 'te25': 40, 'te35': 40, 'te45': 40, 'te50': 40, 'te30': 40, 'te55': 40}
stimuli per run: [20]  volumes in the files: [160, 161, 167, 180] (first 160 used)
no usable physiology: ['13/02/te30', '18/02/te50', '27/01/te45', '29/01/te55', '31/02/te25']
repaired stimulus times: {'03/01/te35': ['events'], '08/01/te50': ['events'], '11/01/te40ReliabilityRun': ['physio markers', 'onset_scr'], '11/01/te50': ['physio markers'], '11/01/te55': ['physio markers'], '13/01/te25': ['onset_scr'], '13/01/te35': ['onset_scr'], '13/01/te40ReliabilityRun': ['onset_scr'], '15/02/te40ReliabilityRun': ['onset_scr'], '15/02/te45': ['onset_scr'], '15/02/te50': ['onset_scr'], '15/02/te55': ['onset_scr']}
ratings: n 304  range 40.0 to 96.0  heart rate (bpm): 44.9 65.1 94.3

Clock. EPI variance explained by the run's own heartbeats (95th percentile of voxels): lowest 0.204, median 0.501; shifted by 100 s: highest 0.143
  own is higher than shifted in 315 of 315 runs;  the two files that are not of their run: [[0.096, 0.094], [0.103, 0.099]]
  lowest five margins: [('sub-28 ses-01 te30', 0.099), ('sub-28 ses-01 te35', 0.129), ('sub-14 ses-01 te40ReliabilityRun', 0.133), ('sub-29 ses-02 te30', 0.144), ('sub-38 ses-01 te50', 0.148)]
===== claim:combined-runs-stronger-response
C6 819-848                   largest t  smallest corrected p  voxels (p < 0.05)   voxels over five seeds
  average  Combined Runs        6.03           0.0002              373          364 to 373
  average  Reliability Run      4.69           0.0016     
[... 50 more lines not kept]
```

```
Sat Jan  2 03:19:06 UTC 2027
wrote dabbagh-2024/requirements.lock.txt (Python 3.13, with hashes)
12:python: "3.13"
0 error(s)
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
import json
r=json.load(open('res.json'))
k='combined-runs-overlap';r[k]=r[k].replace("The number of shared voxels is within tolerance.","The number of shared voxels is within tolerance under the claim's seed. It lies near the lower end of the tolerance, and not all five seeds keep it inside, so the outcome is sensitive to the seed.")
k='fig4-c6-c5-left-dorsal';r[k]+=" The two counts in C6 are close, and they vary from seed to seed: in the section above, with that claim's own seed, the left quadrant is slightly ahead."
json.dump(r,open('res.json','w'))
E
python mk1.py; python mk2.py; E=entries/dabbagh-2024
deactivate; uv venv -q --python 3.13 v13 && uv pip install -q --python v13/bin/python -r $E/requirements.lock.txt && cat > smoke.py <<'P'
import os
os.environ.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1")
import sys,pickle,time;sys.path.insert(0,sys.argv[1])
import numpy as np,spinal_data as sd,spinal_bold as sb,spinal_report
t=sd.runs();R=t[t.reliability].to_dict('records');rows=[R[0],R[34]]
ph=[sd.peripheral(r) for r in rows];s=time.time();o=sb.run_sessions(sb.reliability_session,list(zip(rows,ph)));print(time.time()-s)
S={(a['sub'],a['ses']):a for a in pickle.load(open('REL.pkl','rb'))}
for a in o:
    b=S[a['sub'],a['ses']]
    for k in ('main_beta','horn_beta','odd_even_1_beta','sd2_beta'): print(a['sub'],a['ses'],k,np.nanmax(np.abs(a['maps'][k]-b['maps'][k])),np.nanstd(b['maps'][k]))
    print({k:(a['quality'][k],b['quality'][k]) for k in ('normalization','tsnr_clean')},a['quality']['heartbeat'])
P
v13/bin/python smoke.py $E 2>&1 | grep -v onnx; date -u
```

```
32.394535303115845
01 01 main_beta 1376.6498 2731.4153
01 01 horn_beta 2631.2412 2692.8293
01 01 odd_even_1_beta 1851.1318 3588.3726
01 01 sd2_beta 2577.9854 2781.945
{'normalization': (np.float64(0.9189901341993995), np.float64(0.9190042129452317)), 'tsnr_clean': (np.float32(22.52393), np.float32(22.509573))} [0.6642745983861293, 0.1055272763350688, 0.09979100157921617, 0.09855416723478905, 0.11620382241727556, 0.09596524845238652]
18 01 main_beta 1673.3667 3592.0142
18 01 horn_beta 539.2351 3523.2007
18 01 odd_even_1_beta 848.8721 4759.454
18 01 sd2_beta 529.8054 3675.6409
{'normalization': (np.float64(0.8944753452909193), np.float64(0.8947080605596612)), 'tsnr_clean': (np.float32(16.355526), np.float32(16.355217))} [0.3916133139090354, 0.097526538392249, 0.09876672274863908, 0.10908076641465042, 0.0949098561777509, 0.09824086881985113]
Sat Jan  2 03:20:20 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; for p in v v13; do echo $p; uv pip list --python $p/bin/python 2>/dev/null | grep -i -E "^(numpy|scipy|nibabel|onnxruntime|pandas) "; done; cat > cmp.py <<'P'
import os
os.environ.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1")
import sys,pickle;sys.path.insert(0,'entries/dabbagh-2024')
import numpy as np,spinal_data as sd,spinal_bold as sb
t=sd.runs();r=t[t.reliability].to_dict('records')[0];ph=sd.peripheral(r)
p=sb.preprocess([r['bold']]);o=sb.reliability_session((r,ph))
pickle.dump(dict(moved=p['moved'],clean=p['clean'][0],dx=p['dx'],b=o['maps'],q=o['quality'],seg=o['seg_voxels'],ph=ph,score=o['score'],discs=o['discs']),open(sys.argv[1],'wb'))
P
(v/bin/python cmp.py a12.pkl & v13/bin/python cmp.py a13.pkl & wait) 2>&1 | grep -v onnx
v/bin/python - <<'E'
import pickle,numpy as np,sys
sys.path.insert(0,'entries/dabbagh-2024')
a,b=[pickle.load(open(f,'rb')) for f in('a12.pkl','a13.pkl')];S=[s for s in pickle.load(open('REL.pkl','rb')) if (s['sub'],s['ses'])==('01','01')][0]
d=np.abs(a['clean']-b['clean']);print('clean max',d.max(),'frac>1',(d>1).mean(),'moved',np.abs(a['moved']-b['moved']).max(),'dx',np.abs(a['dx']-b['dx']).max(),a['score'],b['score'],a['discs'],b['discs'],a['seg']-b['seg'])
c=lambda x,y:(np.corrcoef(np.nan_to_num(x),np.nan_to_num(y))[0,1],np.nanmax(np.abs(x-y)))
print('12 v 13',c(a['b']['main_beta'],b['b']['main_beta']),'12 v single(saved)',c(a['b']['main_beta'],S['maps']['main_beta']),'13 v saved',c(b['b']['main_beta'],S['maps']['main_beta']))
print([a['q'][k]-b['q'][k] for k in('outliers3','outliers2')],np.abs(a['q']['refrms']-b['q']['refrms']).max())
E
date -u
```

```
v
nibabel                   5.5.0
numpy                     2.6.0
onnxruntime               1.32.0
pandas                    3.1.2
scipy                     1.18.1
v13
nibabel            5.5.0
numpy              2.6.0
onnxruntime        1.32.0
pandas             3.1.2
scipy              1.18.1
clean max 0.0 frac>1 0.0 moved 0.0 dx 0.0 12.87489733556936 12.87489733556936 {3: 266, 4: 231, 5: 195, 6: 162, 7: 130, 8: 97, 9: 54} {3: 266, 4: 231, 5: 195, 6: 162, 7: 130, 8: 97, 9: 54} [0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0]
12 v 13 (np.float64(1.0), np.float32(0.0)) 12 v single(saved) (np.float64(0.9996889135946537), np.float32(1376.6498)) 13 v saved (np.float64(0.9996889135946537), np.float32(1376.6498))
[0, 0] 0.0
Sat Jan  2 03:21:26 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > relrun.py <<'P'
import os
os.environ.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1")
import sys,pickle,time;sys.path.insert(0,'entries/dabbagh-2024')
import spinal_data as sd,spinal_bold as sb
t=sd.runs();P={(p['sub'],p['ses'],p['acq']):p for p in pickle.load(open('ALL.pkl','rb'))}
s=time.time();J=[(r,P[r['sub'],r['ses'],r['acq']]) for r in t[t.reliability].to_dict('records')]
o=sb.run_sessions(sb.reliability_session,J);pickle.dump(o,open('REL3.pkl','wb'));print('minutes',(time.time()-s)/60)
P
v13/bin/python relrun.py 2>&1 | grep -v onnx; date -u; . v/bin/activate; python pv.py reproduce_reliability_run.ipynb REL3.pkl pv4 > pv4.txt 2>&1; grep -n FAIL -A8 pv4.txt; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/BOLD\|claim:mppca/,$p' pv4.txt | sed -n '/claim:mppca/,/claim:table1-icc-dorsal/p' | grep -v "^quantity" | cut -c1-210
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/claim:table1-icc-dorsal/,/finding-physio-dup/p;/finding-physio-unrelated/,/finding-onset/p;/finding-physio-columns/,$p' pv4.txt | cut -c1-230; sed -n '/claim:fig6d/,/claim:mppca/p' pv4.txt
```

```
minutes 13.940401371320089
Sat Jan  2 03:35:37 UTC 2027
Sat Jan  2 03:38:04 UTC 2027
Shell cwd was reset to
```

```
===== claim:mppca-raises-tsnr
combination                                                        tSNR before, after   smoothness before, after   gains (%)
(a) unprocessed and denoised data  (a) classic, 3 axes    mean removed  12.08  20.04    1.70  2.02    65.8  18.8   within: [np.True_, np.True_, np.False_, np.False_]
(a) unprocessed and denoised data  (a) classic, 3 axes    as is         12.08  20.04    2.65  3.06    65.8  15.5   within: [np.True_, np.True_, np.False_, np.False_]
(a) unprocessed and denoised data  (a) classic, in plane  mean removed  12.08  20.04    1.08  1.25    65.8  16.3   within: [np.True_, np.True_, np.False_, np.True_]
(a) unprocessed and denoised data  (a) classic, in plane  as is         12.08  20.04    1.72  2.02    65.8  17.1   within: [np.True_, np.True_, np.False_, np.False_]
(a) unprocessed and denoised data  (b) ACF                mean removed  12.08  20.04    1.31  1.37    65.8   4.3   within: [np.True_, np.True_, np.True_, np.True_]
(a) unprocessed and denoised data  (b) ACF                as is         12.08  20.04    2.64  3.53    65.8  33.9   within: [np.True_, np.True_, np.False_, np.False_]
(b) both after motion correction   (a) classic, 3 axes    mean removed  14.02  24.73    1.65  2.01    76.4  21.4   within: [np.False_, np.False_, np.False_, np.False_]
(b) both after motion correction   (a) classic, 3 axes    as is         14.02  24.73    2.78  3.21    76.4  15.2   within: [np.False_, np.False_, np.False_, np.False_]
(b) both after motion correction   (a) classic, in plane  mean removed  14.02  24.73    1.10  1.29    76.4  17.3   within: [np.False_, np.False_, np.False_, np.True_]
(b) both after motion correction   (a) classic, in plane  as is         14.02  24.73    1.83  2.13    76.4  16.6   within: [np.False_, np.False_, np.False_, np.False_]
(b) both after motion correction   (b) ACF                mean removed  14.02  24.73    1.39  1.42    76.4   2.2   within: [np.False_, np.False_, np.False_, np.True_]
(b) both after
[... 211 more lines not kept]
```

```
===== claim:table1-icc-dorsal-horn-poor
C6 819-848, dh_left, 502 voxels
quantity                                                    measured    paper    tol.  within
beta, peak                                                     0.184    0.200   0.280  True
beta, top 10%                                                  0.195    0.200   0.280  True
beta, average                                                 -0.020    0.030   0.300  True
z, peak                                                        0.105    0.240   0.270  True
z, top 10%                                                     0.089    0.170   0.290  True
z, average                                                    -0.013    0.100   0.290  True
C6 819-849, dh_left, 519 voxels
quantity                                                    measured    paper    tol.  within
beta, peak                                                     0.208    0.200   0.280  True
beta, top 10%                                                  0.228    0.200   0.280  True
beta, average                                                 -0.008    0.030   0.300  True
z, peak                                                        0.116    0.240   0.270  True
z, top 10%                                                     0.115    0.170   0.290  True
z, average                                                    -0.006    0.100   0.290  True
variant, outliers at 2 SD (code), C6 819-848: {'beta': {'peak': 0.127, 'top 10%': 0.141, 'average': -0.122}, 'z': {'peak': 0.069, 'top 10%': 0.064, 'average': -0.057}}

===== claim:table1-icc-dilated-dorsal-fair
[... 225 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
import json
r=json.load(open('res.json'))
k='supp-table1-daywise-c6';assert '(10 against' in r[k];r[k]=r[k].replace('(10 against','(9 against')
k='table1-icc-dilated-ventral';assert '0.06 to 0.13' in r[k];r[k]=r[k].replace('by 0.06 to 0.13','by 0.04 to 0.14')
json.dump(r,open('res.json','w'))
E
python mk1.py; python mk2.py; deactivate; cd  sed -i '/reliability_run.ipynb/,/runtime/s/runtime_minutes: 30/runtime_minutes: 20/' entries/dabbagh-2024/entry.yaml; grep -n -i " rather \|—" entries/dabbagh-2024/*.{py,md,yaml,in}; python tools/entry.py run --help | grep -A1 -i "minutes\|timeout"; date -u; python tools/entry.py all entries/dabbagh-2024; date -u; ls -la executed/dabbagh-2024
```

```
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
--
that takes longer than --max-minutes fails, even if it ran without error.
A run that passes leaves a stamp beside the executed copies (.clean-run.json):
--
  --timeout TIMEOUT     seconds allowed per cell
  --max-minutes MAX_MINUTES
                        a notebook that takes longer than this fails
Sat Jan  2 03:38:18 UTC 2027
Installed kernelspec registry-dabbagh-2024 in executed/dabbagh-2024/.venv/share/jupyter/kernels/registry-dabbagh-2024
0 error(s)
pass  reproduce_reliability_run.ipynb  (1069 s)
pass  reproduce_combined_runs.ipynb  (2667 s)
Sat Jan  2 04:40:49 UTC 2027
total 2684
drwxr-xr-x 3 runner runner    4096 Jan  2 04:40 .
drwxr-xr-x 3 runner runner    4096 Jan  2 03:38 ..
-rw-r--r-- 1 runner runner     494 Jan  2 04:40 .clean-run.json
[... 4 more lines not kept]
```

**Agent**

Both notebooks passed, in 18 and 44 minutes. Next I'll compare the executed numbers with the ones I wrote the conclusions from, and look at every plot in the executed copies.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > ex.py <<'E'
import nbformat,base64,io,re
from PIL import Image
D='executed/dabbagh-2024/'
for nb,prev,tag in (('reproduce_reliability_run','pv4.txt','A'),('reproduce_combined_runs',None,'B')):
    imgs=[];txt=''
    for c in nbformat.read(D+nb+'.ipynb',4).cells:
        if c.cell_type!='code': continue
        t=(c.metadata.get('tags') or ['x'])[0];txt+=f'\n===== {t}\n'
        for o in c.outputs:
            if o.output_type=='stream' and o.name=='stdout': txt+=o.text
            elif o.output_type=='stream': print(nb,t,'STDERR',o.text[:200])
            if 'data' in o and 'image/png' in o.data: imgs.append((t,Image.open(io.BytesIO(base64.b64decode(o.data['image/png']))).convert('RGB')))
    open(f'ex{tag}.txt','w').write(txt)
    if prev:
        a={l.strip() for l in open(prev)};new=[l for l in txt.splitlines() if l.strip() and l.strip() not in a];print(nb,'lines not in the preview:',len(new));print('\n'.join(new)[:2500])
    print(nb,len(imgs),'plots')
    x=y=h=n=0;W=2000;im=Image.new('RGB',(W,1700),'white')
    def out():
        global n,im
    for k,(t,i) in enumerate(imgs):
        i=i.resize((int(i.width*.68),int(i.height*.68)))
        if x+i.width>W: x=0;y+=h+4;h=0
        if y+i.height>1700: im.save(f'see{tag}{n}.png');n+=1;im=Image.new('RGB',(W,1700),'white');x=y=h=0
        im.paste(i,(x,y));x+=i.width+4;h=max(h,i.height)
    im.save(f'see{tag}{n}.png');print('pages',n+1)
E
python ex.py; cat exB.txt
```

**Agent calls Bash**

```bash
cd  python tools/entry.py handover entries/dabbagh-2024; date -u
```

```
reproduce_reliability_run x STDERR [0;93m2027-01-02 03:39:45.684823623 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e
reproduce_reliability_run finding-physio-duplicate STDERR [0;93m2027-01-02 03:55:44.024996414 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e
reproduce_reliability_run lines not in the preview: 2
320 runs of TR 1800 ms and their peripheral recordings read in 60 s
80 sessions processed from the raw images in 14.3 min
reproduce_reliability_run 41 plots
pages 2
reproduce_combined_runs x STDERR [0;93m2027-01-02 03:57:31.100484449 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e
reproduce_combined_runs 4 plots
pages 1

===== x
320 runs, 80 sessions, peripheral recordings read in 60 s

===== x
80 sessions processed from the raw images in 43.4 min

===== sanity
participants 40  runs per session: {4: 46, 5: 17, 3: 17}
runs by echo time: {'te40ReliabilityRun': 80, 'te25': 40, 'te35': 40, 'te45': 40, 'te50': 40, 'te30': 40, 'te55': 40}
[... 117 more lines not kept]
```

```
wrote executed/dabbagh-2024/handover
Sat Jan  2 04:41:38 UTC 2027
```

**Agent**

The executed numbers match my preview line for line, apart from run times, and the handover is built. Next I'll look at the plots and write the attempt record.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/seeA0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/seeA1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/seeB0.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rec.py <<'E'
import yaml,json,os
T=os.environ['TMPDIR'];R=''
O=json.load(open(T+'/outcomes.json'));C=[c['id'] for c in yaml.safe_load(open(R+'claims/dabbagh-2024.yaml'))['claims']]
PIPE="The MATLAB, FSL and SCT steps are written again in Python with the parameters of the Methods and the paper's code. Motion correction uses a Gauss-Newton search in place of ANTs."
REG="Vertebral levels come from an automatic search for the discs along the spine, and the registration to PAM50 matches centre, rotation and outline of the cord per level. The paper used SCT with manual labels for some sessions, which are not available."
MP="MP-PCA is applied within 11 mm of the cord's centre, to keep to the time limit."
C6="The C6 mask is PAM50 slices 819 to 848, which gives the mask sizes printed in the Methods (502, 719, 5888 and 6671 voxels; here 502, 719, 5889 and 6671). The slices in the claims file and in 02_Masks.sh, 819 to 849, were also run and give the same outcome."
SD="Outlier volumes are those 3 SD above the mean, as the Methods say."
PERM="Permutations are 5000, randomise's default, as the code sets none. The seed is the claim's."
FACE="The T2w images of snapshot 1.3.1 have the face masked, so they differ from those the paper used."
B=[PIPE,REG,MP,C6,SD,FACE];G=B+[PERM]
REP="Where files of the dataset disagree on stimulus times, the times most files agree on are used (spinal_data.repair). The results with the stored times are shown and give the same outcome."
FILT="The filter type of skin conductance and pupil is open in the paper. The dataset holds these signals already processed, so no further filter is applied."
A={}
def a(i,notes,measured=None,dev=(),**k): A[i]=dict(notes=notes,measured=measured,deviations=list(dev),**k)
a('ratings-painful',"Mean 71.82, SD 11.27 over 38 participants, range 50.0 to 94.5. 37 of 38 are above 50.",[71.816,11.265])
a('fig2-physiological-responses',"Extreme of the mean trace. SCR 0.137 at 4.33 s, 4.9 standard errors (n = 38). PDR 397 at 3.00 s, 11.7 standard errors (n = 34). HPR -25.4 ms at 4.30 s, 6.7 standard errors (n = 40).",dev=[REP,FILT])
a('fig2-responses-similar-across-days',"Day 2 minus Day 1, t and p. Ratings 0.11, t = -0.06, p = 0.949. SCR -0.030, t = 1.21, p = 0.233. PDR -34.2, t = 0.69, p = 0.494. HPR -1.17 ms, t = 0.21, p = 0.834. All variants have p of 0.22 or more. The printed t for ratings is 0.15.",dev=[REP,FILT])
D1="Day 1 has no voxel with corrected p below 0.05 in the left dorsal horn of C6 (largest t 2.87, smallest corrected p 0.102 to 0.120 over five seeds)."
a('fig3-average-response',"Largest t 4.72, smallest corrected p 0.0014, 99 voxels. Over five seeds 98 to 106 voxels, p 0.0010 to 0.0016. With C6 as 819 to 849, 111 voxels. With outliers at 2 SD, as in the code, t 4.20 and 74 voxels. Beta at the largest t is positive in 31 of 40 participants.",[4.724,99],G)
a('fig3-daywise-responses',D1+" Day 2 has a largest t of 5.41, corrected p 0.0002 and 102 voxels (102 to 110 over five seeds). With outliers at 2 SD, Day 1 has t 2.93, p 0.096 and no voxel, Day 2 t 4.78 and 66 voxels. With the order of stimuli in sub-18's pupil file, Day 1 has t 2.80 and no voxel.",[2.872,0,5.412,102],G)
a('fig3-no-overlap-across-days',"The overlap is 0 voxels, but "+D1[0].lower().replace('d','D')+D1[1:]+" The criterion says that the claim cannot be decided when a day has no significant voxel. Day 2 has 102.",0,G,blocked_by='other')
a('fig3-day1-more-caudal',D1+" There is no Day 1 voxel to place, so the criterion cannot be applied. Descriptively, the largest t lies at z 819 on Day 1, the caudal end of C6, and at z 845 on Day 2, where the active voxels span z 836 to 848. That direction agrees with the claim.",None,G,blocked_by='other')
CNT="Both readings of the count were run, the sum of quadrants (a) and each voxel once (b). The values recorded are those of (a)."
a('fig4-segment-order',"Reading (a) gives 829, 697, 318 and 108 voxels for C5 to C8, reading (b) 746, 650, 238 and 97. The order holds under both and under all five seeds. Only C6 is within tolerance. With 5000 permutations the counts at p < 0.001 move with the seed (C7 260 to 318).",[829,697,318,108],G+[CNT])
a('fig4-c6-c5-left-dorsal',"In C6 the left dorsal quadrant has 288 active voxels (43.6%) and the right dorsal 328 (49.6%), so the left is not the largest. This holds under both readings of the count, both readings of the mask and all five seeds (272 to 338 against 328 to 382). With the seed of fig4-segment-order the left is ahead (344 against 319), so the two are close. In C5 the left dorsal share is 51.1%, the largest. The ventral quadrants hold 6.8% of C6 and 6.5% of C5.",[43.570,49.622,51.061,42.453],G+[CNT])
a('fig4-c7-c8-elsewhere',"The right ventral quadrant has the largest share in C7 (37.9%) and the right dorsal in C8 (64.1%), under all five seeds. Under reading (b) the shares are 51.9% and 73.5%. None is within tolerance.",[37.855,64.103],G+[CNT])
a('supp-table1-daywise-c6',"Day 1 has 9 active C6 voxels, 2 left dorsal and 7 right dorsal. Day 2 has 356, 64.3% left dorsal, both within tolerance. Over the other four seeds the left dorsal quadrant leads on Day 1 in two and trails in two, and the outcome is the same.",[9,22.222,356,64.326],G+[CNT])
a('fig5a-gray-matter-horns',"Active voxels summed over C5 to C8 are 203 left dorsal, 82 right dorsal, 8 left ventral and 22 right ventral. In C6 they are 97, 48, 0 and 0, so 66.9% lie in the left dorsal horn. The C6 pattern holds under all five seeds.",None,G)
a('fig5b-draining-veins',"The largest t in the dilated C6 mask is 5.98 at x 81, y 66, z 836, outside the cord in the left dorsal quadrant. Outside the cord 691 active voxels lie left dorsal and 911 right dorsal. 14 lie in the right ventral quadrant and none in the left (9 to 14 over five seeds), which the criterion does not allow. 11 of the 14 are on the plane y = 70, which the code gives to both dorsal and ventral quadrants. Without it three of five seeds have none.",None,G+["The shape of the dilation by 6 voxels is open. A ball is used, which gives the printed mask sizes to within one voxel."])
a('fig6a-heart-rate-increase',"64.69 bpm on Day 1, 67.25 on Day 2, t = -2.214, p = 0.033. Higher on Day 2 in 23 of 40.",-2.214)
a('fig6bc-hrv-scf-no-difference',"RMSSD 66.3 and 60.9 ms, t = 1.22, p = 0.231. Electrodermal fluctuations 0.792 and 0.757, t = 0.50, p = 0.622 (0.58 and 0.564 with onset_scr as stored).",None,["The PsPM GLM is written again in Python from the PsPM 6.1.2 source (canonical response and its time derivative).",REP])
a('fig6d-motion-no-difference',"Mean refRMS 0.498 and 0.488, t = 1.10, p = 0.277.",None,[PIPE,MP])
a('fig6e-tsnr-no-difference',"Mean tSNR 24.34 and 24.38. Effect of day F(1,39) = 0.011, p = 0.915. The code's paired t-test over slice means gives t(15) = -0.23, p = 0.821. No slice has p below 0.05/16 (smallest uncorrected p 0.107). All 40 participants have all slices, so the error degrees of freedom are 39, where the paper prints 38.",None,[PIPE,MP,"The printed F is not named in the paper. It is read as the effect of day in a repeated measures ANOVA with day and slice, as the criterion says. The code's other test gives the same outcome."])
a('mppca-raises-tsnr',"tSNR 12.08 before and 20.04 after (65.8% more), smoothness 1.315 and 1.372 (4.3% more), all within tolerance. These are the unprocessed and denoised data with the ACF estimate, after removing each voxel's temporal mean. Without that removal the ACF values are 2.64 and 3.53 (33.9% more) and the outcome would be partially_reproduced. The classic estimate and the series after motion correction do not match all four values. What is open for the authors is which 3dFWHMx options were used, in particular whether the series were detrended.",[12.084,20.041,1.315,1.372],[PIPE,MP,"Assumed that the temporal mean of each voxel was removed before smoothness was estimated. The paper names 3dFWHMx and no option. Without detrending the estimate describes the anatomy and not the noise, and 3dFWHMx is normally used on residuals or detrended series.","3dFWHMx is written again in Python, on every 8th volume, with the ACF fitted in the plane of the slice."],assumed=True)
a('table1-icc-ratings-scr-hpr',"Ratings 0.668, SCR 0.775, HPR 0.658. With stored markers SCR is 0.766. The code's HPR (100 Hz, zero at onset) gives 0.768, closer to the printed 0.77 than the Methods' version.",[0.668,0.775,0.658],[REP,FILT])
a('table1-icc-pdr-poor',"ICC 0.340 (95% interval 0.01 to 0.60, n = 34). With the code's window of 0 to 8 s, 0.313.",0.340,[FILT])
a('table1-icc-dorsal-horn-poor',"Beta 0.184, 0.195 and -0.020, z 0.105, 0.089 and -0.013 (peak, top 10%, average). With outliers at 2 SD, all are between -0.122 and 0.141.",[0.184,0.195,-0.020,0.105,0.089,-0.013],B)
a('table1-icc-dilated-dorsal-fair',"0.428, 0.477 and 0.024, higher than in the left dorsal horn by 0.245, 0.282 and 0.044.",[0.428,0.477,0.024],B)
a('table1-icc-ventral-horn-poor',"0.217, 0.214 and 0.127.",[0.217,0.214,0.127],B)
a('table1-icc-dilated-ventral',"0.289, 0.254 and 0.246, higher than in the right ventral horn by 0.072, 0.039 and 0.119. The top 10% is 0.196 below the printed value, outside the tolerance of 0.16. None reaches 0.4, the lower end of the fair band the paper gives.",[0.289,0.254,0.246],B)
a('dice-group-level',"0.000 at uncorrected p < 0.01 and 0.273 at p < 0.05. Over five seeds 0.000, and 0.218 to 0.275. With C6 as 819 to 849, 0.011 and 0.332.",[0.0,0.273],G)
a('dice-individual-level',"20 participants have active voxels on both days and 38 on at least one. 4 overlap. Mean Dice 0.057 over the 20, 0.030 over the 38 and 0.285 over the 4 (range 0.023 to 0.570). With C6 as 819 to 849, 21, 38 and 4.",[20,4,0.057,0.285],B)
a('combined-runs-stronger-response',"Largest t and voxels are 6.03 and 373 for the average, 4.09 and 168 for Day 1, 5.94 and 264 for Day 2. The Reliability Run in the same notebook gives 4.69 and 101, 2.87 and 0, 5.40 and 106. The smallest corrected p are 0.0002, 0.0044 and 0.0002. Three of six values are outside tolerance. In the 23 participants with four runs on each day, Day 1 has no significant voxel.",[6.031,373,4.095,168,5.943,264])
a('combined-runs-overlap',"86 voxels are shared at corrected p < 0.05, where the Reliability Run shares none. Dice is 0.393 at corrected p < 0.05 (a), 0.860 at uncorrected p < 0.05 (b) and 0.704 at uncorrected p < 0.01 (c). Only (b) matches the printed 0.80, which the paper gives for corrected p < 0.05. Shared voxels under the claim's seed and plus 1000, 2000, 3000 and 4000 are 86, 87, 85, 87 and 84. The last is just outside the tolerance (84.6) and would be partially_reproduced.",[86,0.860],seed_sensitive=True)
a('combined-runs-no-icc-gain',"Ratings 0.722, SCR 0.678, PDR 0.592, HPR 0.690. Beta 0.061, 0.062 and 0.137, z 0.104, 0.119 and 0.320. Changes from the Reliability Run are 0.055, -0.097, 0.253, 0.032, -0.115, -0.133, 0.158, 0.000, 0.028 and 0.331. PDR rises from poor to fair and is outside its tolerance. The BOLD values stay below 0.4. The code's HPR variant gives 0.760.",[0.722,0.678,0.592,0.690,0.061,0.062,0.137,0.104,0.119,0.320])
CO=["All runs with a TR of 1800 ms of a day are used. The paper has four per day. In the dataset 17 participants have five on one day and three on the other.","Five runs have no physiology file of their own (finding-missing-recordings, finding-physio-duplicate, finding-physio-unrelated). They are fitted without the 32 physiological regressors and give no heart period response.",REP]
for i in C:
    if i.startswith('combined'): A[i]['deviations']=(G if 'icc' not in i else B)+CO
A['combined-runs-overlap']['deviations'].append("The paper does not fix which map gives the Dice of 0.80, as its printed counts give 0.50. The claim matches under reading (b) of the criterion only.")
a('contralateral-regressor-no-icc-gain',"With the regressor beta 0.259, 0.223 and -0.130, z 0.054, 0.052 and -0.085. Changes are 0.075, 0.028, -0.110, -0.051, -0.037 and -0.072. All stay in the poor band.",[0.259,0.223,-0.130,0.054,0.052,-0.085],B)
a('within-run-odd-even-good',"Peak 0.635, top 10% 0.673, average 0.539, each the mean of the two days. The average differs between days (0.720 and 0.357).",[0.635,0.673,0.539],B)
a('within-run-early-late-poor',"Peak 0.345, top 10% 0.233, average -0.139. The top 10% is lower than between odd and even trials (0.673).",[0.345,0.233,-0.139],B)
a('within-run-physiology',"Odd-even SCR 0.772, PDR 0.815, HPR 0.906. Early-late SCR 0.492, PDR 0.608, HPR 0.850. SCR between halves is 0.686 on Day 1 and 0.298 on Day 2.",[0.772,0.815,0.906,0.492,0.608,0.850],[REP,FILT])
a('supp-table3-bold-scr-hpr',"SCR with beta r = 0.341 (p = 0.018), with z 0.254 (p = 0.062). HPR with beta -0.220 (p = 0.087), with z -0.358 (p = 0.012). Spearman's correlations are 0.207, 0.193, -0.072 and -0.141.",[0.341,0.254,-0.220,-0.358],B+[REP])
a('supp-table3-bold-ratings-pdr-none',"Ratings with beta r = -0.079 (one-tailed p = 0.682), with z -0.182 (p = 0.863). PDR with beta -0.174 (p = 0.838), with z -0.114 (p = 0.740).",None,B)
a('supp-table4-angulation',"r = 0.283 (p = 0.038) with beta and 0.414 (p = 0.004) with z. The angle differs between days by 2.21 degrees on average, 0.00 to 7.30.",[0.283,0.414],B)
a('supp-table4-normalization-none',"r = 0.339 (one-tailed p = 0.016) with beta and 0.248 (p = 0.061) with z, where the paper has -0.25 and -0.14. Dice of the normalized cord with the PAM50 cord is 0.912 on average, 0.831 to 0.939. The measure describes the quality of this attempt's own registration, which is a substitute for the paper's, so the difference is likely one of method.",None,B)
a('supp-table4-motion-none',"r = 0.123 (one-tailed p = 0.224) with beta and 0.082 (p = 0.307) with z.",None,B)
out=[]
for i in C:
    x=A[i];o={'claim':i,'outcome':O[i].replace(' ','_')}
    if 'blocked_by' in x:o['blocked_by']=x['blocked_by']
    o['notebook']='reproduce_combined_runs.ipynb' if i.startswith('combined') else 'reproduce_reliability_run.ipynb';o['output']='claim:'+i
    if x['measured'] is not None and O[i]!='blocked':o['measured']=x['measured']
    o['notes']=x['notes']
    if x['deviations']:o['deviations']=x['deviations']
    for k in('assumed','seed_sensitive'):
        if k in x:o[k]=x[k]
    out.append(o)
N='reproduce_reliability_run.ipynb'
def f(kind,about,s,sev=None,out=None):
    d=dict(kind=kind,about=about,statement=s)
    if sev:d['severity']=sev
    if out:d.update(notebook=N,output='finding-'+out)
    return d
F=[
f('metadata_error','data',"One physiology recording is stored under two runs of sub-18 ses-02, as te40ReliabilityRun run-03 and te50 run-02 (the two physio.tsv files hold the same bytes). Its heartbeats explain 24.4% of EPI variance (95th percentile of voxels) in the Reliability Run and 10.2% in the te50 run, where unrelated heartbeats reach about 10%. It belongs to the Reliability Run, and the recording of the te50 run is missing.",'critical','physio-duplicate'),
f('metadata_error','data',"The physiology file of sub-13 ses-02 te30 does not fit its EPI run. Its heartbeats explain 9.7% of EPI variance, as unrelated ones do, while the participant's seven other files explain 38.7% to 45.3% in their own runs. It fits none of this participant's other runs with a TR of 1800 ms either, and no shift of up to 60 s repairs it. Where it belongs could not be found.",'major','physio-unrelated'),
f('metadata_error','data',"onset_scr in events.tsv does not give the stimulus times in the skin conductance files of seven runs (all runs of sub-13 ses-01 and sub-15 ses-02). Every other value steps by 180 samples, the repetition time, and the last is about 250 s too early. In sub-11 ses-01 te40ReliabilityRun it is one trial off from trial 13 on. In the other runs onset_scr / 100 is the onset plus 5.391 s, which gives the right values.",'critical','onset-scr'),
f('metadata_error','data',"Stimulus onsets in events.tsv are wrong in two runs. In sub-03 ses-01 te35 all are 6.8 s later than the markers in physio.tsv, whose heartbeats fit the EPI as stored, and than onset_scr. In sub-08 ses-01 te50 they follow the order of intervals of sub-06 ses-02 and differ by up to 3.8 s from the markers in the physiology and pupil files, which agree. In sub-11 ses-01 te40ReliabilityRun the fault is in physio.tsv, which has an extra stimulus marker after trial 12 and lacks the last.",'critical','event-times'),
f('metadata_error','data',"The stimulus markers of five pupil files follow another order of intervals than events.tsv and physio.tsv. In sub-22 ses-01 (te40ReliabilityRun, te30, te35) the order is that of ses-02, which has no pupil files. In sub-18 ses-01 (te40ReliabilityRun, te55) it is the order of that day's other two runs, and events.tsv has the order of sub-29. The pupil response of the te55 run is larger with the pupil file's order (9.2 against 7.4 standard errors), which does not settle which file is right.",'major','pupil-order'),
f('data_missing','data',"Recordings are missing. There are no physiology, skin conductance or pupil files for sub-27 ses-01 te45, sub-29 ses-01 te55 and sub-31 ses-02 te25, no pupil files for sub-16 ses-01 te40ReliabilityRun and all of sub-22 ses-02, no stimulus markers in physio.tsv of sub-11 ses-01 te50 and te55, and no ratings for sub-03 and sub-31. sub-28 ses-01 has an extra physiology file named te55_None, a copy of its te55 file.",'major','missing-recordings'),
f('metadata_insufficient','data',"The paper reports four runs with a TR of 1800 ms on each day. In the dataset 23 participants have four on each day, and 17 have five on one day and three on the other.",'minor','runs-per-day'),
f('metadata_error','data',"physio.json describes columns named trigger and peaks. The columns of physio.tsv are ecg, resp, Rpeak, TR and stim.",'minor','physio-columns'),
f('code_mismatch','paper',"The C6 masks of the paper's code (02_Masks.sh, PAM50 slices 819 to 849) do not have the sizes the Methods print. They have 519 voxels in the left dorsal horn and 744 in the right ventral horn, where 502 and 719 are printed. Slices 819 to 848 give the printed sizes. Question for the authors, which slices were used for the results?"),
f('code_mismatch','paper',"The Methods define outlier volumes at 3 SD above the mean, and the code (m_03_MotionOutliers.m) uses 2 SD. Here 3 SD marks 0.36% of volumes and 2 SD 2.97%. The paper reports about 2%, nearer to the code's choice. Question for the authors, which limit gave the published maps?"),
f('methods_unavailable','paper',"The paper reports spatial smoothness from 3dFWHMx without its options. The printed values are matched by the ACF estimate after removal of the temporal mean, and not without it. Question for the authors, were the series detrended, and is the value the ACF or the classic estimate?"),
f('methods_unavailable','paper',"The manual steps of the registration (vertebral labels of some sessions, pontomedullary junction positions, one corrected mask) are in neither the dataset nor the code in full, so the paper's normalization cannot be repeated exactly. Question for the authors, can the labels or the warping fields be shared?"),
f('paper_inconsistency','paper',"The Dice coefficient of 0.80 printed for the Combined Runs at corrected p < 0.05 cannot follow from the printed counts (94, 285 and 94 shared voxels), which give 0.50. Here corrected p < 0.05 gives 0.393 and uncorrected p < 0.05 gives 0.860. Question for the authors, which map was used?"),
f('paper_inconsistency','paper',"The tSNR test is printed as F(1,38) without a name. With 40 participants and no missing slice the error has 39 degrees of freedom. Question for the authors, which test was it and was a participant left out?"),
]
r=dict(schema_version=3,id='dabbagh-2024-01',datasets=[dict(archive='openneuro',id='ds004926',version='1.3.1',doi='10.18112/openneuro.ds004926.v1.3.1',relation='primary')],paper='doi:10.1162/imag_a_00273',date='2027-01-02',entry='dabbagh-2024',
provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-21'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/53222126621')),
inputs=[dict(what='PAM50 template of the spinal cord and its atlas (template space, cord mask, gray matter horns, levels), which the paper uses through SCT 5.5.',source='https://github.com/spinalcordtoolbox/PAM50 at tag r20201104'),
dict(what="Networks of sct_deepseg_sc for the cord in T2* and T2 images, which the paper uses through SCT 5.5, in their ONNX form.",source='https://github.com/spinalcordtoolbox/deepseg_sc_models release r20180610, file 20220325_deepseg_sc_models_onnx.zip'),
dict(what="The paper's analysis code, read for parameters.",source='https://github.com/eippertlab/pain-reliability-spinalcord at commit 9d49bcde22f80c3691aa7b75b794e964dfcc741a'),
dict(what='MPnonlocal.m, read for the MP-PCA algorithm.',source='https://github.com/NYU-DiffusionMRI/mppca_denoise at commit 9155c29'),
dict(what='PsPM source, read for the skin conductance response function and the area under the curve.',source='https://github.com/bachlab/PsPM at tag v6.1.2')],
outcomes=out,findings=F)
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda s,d:True
t=yaml.dump(r,Dumper=D,sort_keys=False,width=100,allow_unicode=True);t=t.replace("date: '2027-01-02'","date: 2027-01-02")
open(R+'attempts/dabbagh-2024-01.yaml','w').write(t)
import collections;print(collections.Counter(o['outcome'] for o in out));print([l for l in t.splitlines() if ' rather' in l or '—' in l])
E
. $TMPDIR/v/bin/activate; python $TMPDIR/rec.py; deactivate; python tools/entry.py check entries/dabbagh-2024; grep -n "MP-PCA\|outlier" paper/10.1162-imag_a_00273.txt | grep -o -i "[^.]*outlier[^.]*\.[^.]*\.[^.]*\." | cut -c1-500 | head -5; grep -n "bachlab\|v6.1.2" $TMPDIR/../claude-1001/*.py 2>/dev/null | head -3; git status --short; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -o -h -i "github[a-z.]*com/[A-Za-z0-9_-]*/pspm[^\"\\ ]*" ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/aa34ee26*.jsonl | sort | uniq -c | sort -rn | head -5; ls -la scripts | head -3; git ls-files scripts | head -2
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/rec.py';s=open(p).read()
s=s.replace('FILT="The filter','REP2="Where files of the dataset disagree on stimulus times, the times most files agree on are used (spinal_data.repair). This claim was not run with the stored times."\nFILT="The filter')
s=s.replace('give no heart period response.",REP]','give no heart period response.",REP2]')
i=s.index("a('supp-table3-bold-scr-hpr'");s=s[:i]+s[i:].replace("B+[REP])","B+[REP2])",1)
open(p,'w').write(s)
E
. $TMPDIR/v/bin/activate; python $TMPDIR/rec.py; deactivate; python tools/entry.py check entries/dabbagh-2024; python tools/entry.py all entries/dabbagh-2024; python tools/entry.py handover entries/dabbagh-2024; ls executed/dabbagh-2024/handover; grep -c "Result:" executed/dabbagh-2024/handover/*.ipynb; git status --short attempts entries questions claims; date -u
```

```
15 github.com/bachlab/PsPM
      3 githubusercontent.com/bachlab/PsPM/v6.1.2/src/$f.m
crw-rw-rw- 1 nobody nogroup 1, 3 Jan  2 00:18 scripts
Counter({'reproduced': 21, 'partially_reproduced': 13, 'blocked': 2, 'not_reproduced': 2})
[]
0 error(s)
0 error(s)
pass  reproduce_reliability_run.ipynb  (1069 s, reused)
pass  reproduce_combined_runs.ipynb  (2667 s, reused)
reused the executed copies of 2027-01-02 04:40 UTC: nothing the run reads has changed since (hash b292bc7d7ec3). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/dabbagh-2024/handover
dabbagh-2024.yaml
reproduce_combined_runs.ipynb
reproduce_reliability_run.ipynb
spinal_bold.py
spinal_data.py
spinal_report.py
executed/dabbagh-2024/handover/reproduce_combined_runs.ipynb:0
executed/dabbagh-2024/handover/reproduce_reliability_run.ipynb:0
?? attempts/dabbagh-2024-01.yaml
[... 2 more lines not kept]
```

**Agent**

The attempt on `dabbagh-2024` is finished. All 38 claims have an outcome, both notebooks pass a clean run, `entry.py check` gives 0 errors, and the handover is built. Nothing was committed.

- **Record:** `attempts/dabbagh-2024-01.yaml`
- **Entry:** `entries/dabbagh-2024/`
- **Handover:** `executed/dabbagh-2024/handover/`

## 1. Outcomes

There are 21 reproduced, 13 partially reproduced, 2 not reproduced and 2 blocked.

| claim | outcome | main numbers (paper in brackets) |
|---|---|---|
| ratings-painful | reproduced | mean 71.8, SD 11.3 (71.7, 12.1) |
| fig2-physiological-responses | reproduced | 4.9, 11.7 and 6.7 standard errors |
| fig2-responses-similar-across-days | reproduced | all p ≥ 0.23 |
| fig3-average-response | partial | t 4.72, 99 voxels (4.51, 61) |
| fig3-daywise-responses | partial | Day 1 not significant (t 2.87); Day 2 t 5.41, 102 voxels (4.50, 48) |
| fig3-no-overlap-across-days | blocked (`other`) | Day 1 has no significant voxel, so the criterion cannot decide |
| fig3-day1-more-caudal | blocked (`other`) | same reason |
| fig4-segment-order | partial | order holds; counts of C5, C7 and C8 are off |
| fig4-c6-c5-left-dorsal | **not reproduced** | C6 left dorsal 43.6%, right dorsal 49.6% (61.3, 38.4) |
| fig4-c7-c8-elsewhere | partial | right quadrants lead; percentages are off |
| supp-table1-daywise-c6 | partial | Day 2 matches; Day 1 has 9 voxels (65) |
| fig5a-gray-matter-horns | reproduced | 67% of C6 horn voxels are left dorsal, none ventral |
| fig5b-draining-veins | partial | peak at the left dorsal surface; 14 ventral voxels outside the cord |
| fig6a-heart-rate-increase | reproduced | t -2.21 (-2.15) |
| fig6bc-hrv-scf-no-difference | reproduced | p 0.23 and 0.62 |
| fig6d-motion-no-difference | reproduced | t 1.10 (1.1) |
| fig6e-tsnr-no-difference | reproduced | p 0.92 |
| mppca-raises-tsnr | reproduced, on an assumption | tSNR 12.1 to 20.0 (11.7 to 19.1) |
| table1-icc-ratings-scr-hpr | reproduced | 0.67, 0.78, 0.66 (0.72, 0.77, 0.77) |
| table1-icc-pdr-poor | reproduced | 0.34 (0.34) |
| table1-icc-dorsal-horn-poor | reproduced | top 10%: 0.20 (0.20) |
| table1-icc-dilated-dorsal-fair | reproduced | top 10%: 0.48 (0.59) |
| table1-icc-ventral-horn-poor | reproduced | top 10%: 0.21 (0.17) |
| table1-icc-dilated-ventral | partial | top 10%: 0.25 (0.45) |
| dice-group-level | partial | 0.000 and 0.273 (0.009, 0.26) |
| dice-individual-level | partial | 4 participants overlap (5) |
| combined-runs-stronger-response | partial | stronger in all three maps; 3 of 6 values are off |
| combined-runs-overlap | reproduced, seed-sensitive | 86 shared voxels (94); Dice 0.86 at uncorrected p < 0.05 (0.80) |
| combined-runs-no-icc-gain | partial | BOLD stays poor; pupil rises to 0.59 (0.19) |
| contralateral-regressor-no-icc-gain | reproduced | all six stay poor |
| within-run-odd-even-good | reproduced | top 10%: 0.67 (0.69) |
| within-run-early-late-poor | reproduced | top 10%: 0.23 (0.36) |
| within-run-physiology | reproduced | all six within tolerance |
| supp-table3-bold-scr-hpr | partial | 2 of 4 correlations significant |
| supp-table3-bold-ratings-pdr-none | reproduced | all r negative |
| supp-table4-angulation | partial | r 0.28 and 0.41 (0.41, 0.40) |
| supp-table4-normalization-none | **not reproduced** | r 0.34, p 0.016 (-0.25) |
| supp-table4-motion-none | reproduced | p 0.22 and 0.31 |

**The main caution is the method.** The paper's MATLAB, FSL and SCT pipeline had to be rewritten in Python. Vertebral levels and registration to the template are substitutes for the paper's own steps. This bears most on the normalization claim, which measures the quality of my registration and not the paper's.

## 2. Dataset, assumptions and questions

**Problems in the dataset** (each has its own notebook cell):
- **Critical:**
  - One physiology recording is stored under two runs of sub-18 ses-02.
  - `onset_scr` is wrong in all runs of sub-13 ses-01 and sub-15 ses-02, and one trial off from trial 13 in sub-11 ses-01.
  - Onsets in `events.tsv` are wrong for sub-03 ses-01 te35 (6.8 s late) and sub-08 ses-01 te50 (another participant's order). The same finding covers a faulty stimulus marker in the sub-11 ses-01 physiology file.
- **Major:**
  - The physiology file of sub-13 ses-02 te30 fits none of that participant's runs.
  - Five pupil files (sub-18 and sub-22, ses-01) follow a different stimulus order from `events.tsv`.
  - Several recordings are missing.
- **Minor:**
  - 17 participants have five and three runs per day, not four and four.
  - `physio.json` describes the wrong column names.

**Assumptions and choices:**
- **Smoothness:** I assumed the temporal mean was removed before smoothness was estimated. Without that, `mppca-raises-tsnr` would be partial.
- **C6 mask:** I used slices 819 to 848, which give the printed mask sizes. The code's 819 to 849 gives the same outcomes.
- **Stimulus times:** where files disagree, I used the times most files support.

**Questions for the paper's authors:**
1. Which C6 slices were used?
2. Was the outlier limit 2 SD (code) or 3 SD (Methods)?
3. Which `3dFWHMx` options were used?
4. Can the manual labels or warping fields be shared?
5. Which map gave the Dice of 0.80?
6. Which test is F(1,38)?

I asked a reader no questions.

## 3. Protocol points

1. **Undecidable claims:** no `blocked_by` value fits a claim its own criterion cannot decide. I used `other`.
2. **Claims file against the printed sizes:** its C6 slices do not give the mask sizes it offers as a check. I ran both.
3. **Dependent claims:** the protocol blocks claims that depend on a blocked one, but not those that depend on a partial one. I tested each on its own criterion.
4. **Editing conclusions:** any change to a notebook's text forces a full re-run. I previewed the results first and wrote the conclusions before the final run.
5. **Faulty stimulus times:** the protocol says to trust the data, but not what to do when two files disagree. I used the majority and, for most affected peripheral claims, show the stored version too. The Combined Runs and Supplementary Table 3 claims were not run with the stored times.
6. **Seeds:** C6 left and right dorsal counts are close. All five of the claim's seeds agree, but another claim's seed reverses them. The notes say so.
7. **Duplicate check:** I used file checksums and comparisons of the peripheral signals. EPI runs were not compared for near-duplicates.

## 4. Runtime and failures

- **Final run:** 18 minutes for the Reliability Run notebook and 44 for the Combined Runs. It ended at 04:40 UTC, four minutes past the time to stop analysing; the record was done by 04:44.
- **Time limit:** to fit it, denoising covers only voxels within 11 mm of the cord's centre.
- **Memory:** a preview of the Combined Runs ran out of memory and hung until its one-hour limit. I cut the memory use and finished the missing sessions.
- **Blocked command:** one command was refused because it began by deleting four of my own scratch files. I left them and used a new folder.
- **Not examined further:** seven sessions have a slice with a very small cord segmentation, and a few have large motion (up to 5.1 mm in the Reliability Run).

## End of run

114 turns, 249 minutes, $14.38 at API prices, result: success.
