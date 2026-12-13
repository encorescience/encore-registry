# ibl-2021 · author · run 48907750385

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries attempts claims paper docs docs/archives
```

```
<persisted-output>
Output too large (71.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6c180012-adbe-4036-ba39-5155dd49f342/tool-results/b4dldd6om.txt

Preview (first 2KB):
Sat Dec 12 00:50:20 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6c180012-adbe-4036-ba39-5155dd49f342/tool-results/b4dldd6om.txt"
}
```

```
1	Sat Dec 12 00:50:20 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 1034 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/ibl-2021 attempts | grep ibl; ls paper docs docs/archives; ls entries/fouke-2025; wc -l claims/ibl-2021.yaml; cat docs/archives/dandi.md
```

```
ls: cannot access 'entries/ibl-2021': No such file or directory
ibl-2025-01.yaml
weible-2022-01.yaml
yang-2026-flexible-01.yaml
docs:
agents
archives
archives.md
author-responses.md
badges.md
conversion-tracker.md
design.md
encore.md
fixing-conversions.md
outside-runs.md
paper-first.md
pilot-notes
pilot-notes.md
pipeline.md
protocol.md
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/ibl-2021.yaml
```

```
<persisted-output>
Output too large (65KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6c180012-adbe-4036-ba39-5155dd49f342/tool-results/bkdv37oje.txt

Preview (first 2KB):
# Claims for The International Brain Laboratory (2021), "Standardized and reproducible measurement
# of decision-making in mice", eLife 10:e63711, on dandiset 000045 ("IBL behavioral data").
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, under
# docs/protocol.md version pilot-10.
#
# Text read: the version of record (eLife, PMC8137147, as served by Europe PMC), full text with
# Results, figure legends and figure supplement legends, Materials and methods, Appendix 1 (table 1,
# standardization and proficiency criteria), the decision letter and author response. The only
# supplementary file is eLife's transparent reporting form; it holds no results. The Methods refer
# the psychometric fitting procedure and the full training criteria to "Protocol 2" (IBL Protocol
# for Mice Training, figshare doi:10.6084/m9.figshare.11634729.v3), which is not in paper/ and was
# not read; the code below settles the fitting procedure.
#
# Code read: github.com/int-brain-lab/paper-behavior at commit
# edc453189104a1f76f4b2ab230cd86f2140e3f63 (the commit the paper archives at Software Heritage).
# One script per figure panel; each queries the IBL DataJoint pipeline (or CSV extracts of it) and
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6c180012-adbe-4036-ba39-5155dd49f342/tool-results/bkdv37oje.txt"
}
```

```
1	# Claims for The International Brain Laboratory (2021), "Standardized and reproducible measurement
2	# of decision-making in mice", eLife 10:e63711, on dandiset 000045 ("IBL behavioral data").
3	# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, under
4	# docs/protocol.md version pilot-10.
5	#
6	# Text read: the version of record (eLife, PMC8137147, as served by Europe PMC), full text with
7	# Results, figure legends and figure supplement legends, Materials and methods, Appendix 1 (table 1,
8	# standardization and proficiency criteria), the decision letter and author response. The only
9	# supplementary file is eLife's transparent reporting form; it holds no results. The Methods refer
10	# the psychometric fitting procedure and the full training criteria to "Protocol 2" (IBL Protocol
11	# for Mice Training, figshare doi:10.6084/m9.figshare.11634729.v3), which is not in paper/ and was
12	# not read; the code below settles the fitting procedure.
13	#
14	# Code read: github.com/int-brain-lab/paper-behavior at commit
15	# edc453189104a1f76f4b2ab230cd86f2140e3f63 (the commit the paper archives at Software Heritage).
16	# One script per figure panel; each queries the IBL DataJoint pipeline (or CSV extracts of it) and
17	# uses paper_behavior_functions.py for the shared selection, trial coding and psychometric fit. The
18	# psychometric fit itself is brainbox.behavior.pyschofit (ibllib), which the repository imports.
19	# The code for the Random Forest prediction of slow learners (Results, Training succeeded,
20	# paragraph 4) and for Figure 5, figure supplement 1c statistics is not in the repository.
[... 1017 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6c180012-adbe-4036-ba39-5155dd49f342/tool-results/bkdv37oje.txt",
 "offset": 1037
}
```

```
1037	
1038	- id: fig4j-classifier-chance-full
1039	  statement: >-
1040	    A classifier trained on the full-task psychometric parameters could not predict the
1041	    laboratory of individual mice above chance.
1042	  source: Results, Performance in the full task was indistinguishable across laboratories,
1043	    paragraph 3; Figure 4j
1044	  quote: >-
1045	    Just as in the basic task ( Figure 3 ), a classifier trained on these variables could not
1046	    predict above chance the origin laboratory of individual mice above chance ( Figure 4j ).
1047	  depends_on:
1048	  - fig4f-threshold-unchanged-by-block
1049	  - fig3f-classifier-chance-basic
1050	  criterion: >-
1051	    Lab classifier with GaussianNB on the eight per-block values of fig4fi-no-lab-difference
1052	    from S2 (code figure4i_classifier_lab_membership_full.py); same rule as
1053	    fig3f-classifier-chance-basic. Reproduced when not above chance.
1054	
1055	- id: fig5cf-glm-weights
1056	  statement: >-
[... 213 more lines not kept]
```

**Agent**

Claims file read: 35 claims. Now the example entry formats and the dataset.

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 3000 entries/fouke-2025/README.md; echo; cat attempts/fouke-2025-01.yaml | head -150; ls questions | grep ibl; ls papers/datasets | grep ibl; cat papers/datasets/ibl-2021.yaml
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
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
ls questions | grep -i ibl; ls papers/author-notes 2>/dev/null | grep ibl; ls transcripts | grep ibl; ls executed 2>/dev/null | head; python tools/entry.py --help 2>&1 | head -30; date -u
```

```
ibl-2021
ibl-2025
weible-2022
yang-2026-flexible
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
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la questions/ibl-2021 transcripts/ibl-2021 2>&1; cat tools/blind.sh | head -60
```

```
ls: cannot access 'questions/ibl-2021': No such file or directory
transcripts/ibl-2021:
total 200
drwxr-xr-x   2 runner runner  4096 Dec 12 00:50 .
drwxr-xr-x 416 runner runner 20480 Dec 12 00:43 ..
-rw-r--r--   1 runner runner  3115 Dec 12 00:43 claims-check-report.md
-rw-r--r--   1 runner runner 70882 Dec 12 00:43 claims-check.md
-rw-r--r--   1 runner runner  3988 Dec 12 00:43 claims-report.md
-rw-r--r--   1 runner runner 95984 Dec 12 00:43 claims.md
#!/bin/bash
# Keep a repeat attempt blind to the attempts before it (docs/protocol.md, "Repeat attempts").
#
#   tools/blind.sh hide    PAPER ROLE STASH    before an author's run: move the earlier attempts out of the checkout
#   tools/blind.sh restore PAPER ROLE STASH    after it, before its changes are collected: put them back
#   tools/blind.sh audit   PAPER               print the lines of this attempt's author transcripts that point at
#                                              an earlier attempt or the registry's published record
#
# PAPER is the paper's key (docs/paper-first.md); its attempts are attempts/<PAPER>-NN.yaml.
# Run from the repository root. `hide` does nothing on a paper's first attempt. What it moves to STASH:
# the earlier attempt records; for the author role, the earlier entry (the author writes a new one in its
[... 49 more lines not kept]
```

**Agent**

Now the dataset.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/000045/versions/0.211209.1413/info/" | python -c "import json,sys; d=json.load(sys.stdin); print(json.dumps({k:d[k] for k in d if k!='metadata'},indent=1)); m=d['metadata']; print(m.get('name')); print(m.get('description')); print(m.get('assetsSummary')); print(m.get('relatedResource')); print(m.get('doi'))"; curl -s "https://api.dandiarchive.org/api/dandisets/000045/versions/" | python -m json.tool | grep -E '"version"|"status"|modified' | head -20
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python - <<'EOF'
import requests, json
url="https://api.dandiarchive.org/api/dandisets/000045/versions/0.211209.1413/assets/?page_size=1000"
out=[]
while url:
    r=requests.get(url).json(); out+=r['results']; url=r['next']
json.dump(out,open('assets.json','w'))
print(len(out)); 
for a in out[:5]: print(a)
import collections
subs=collections.Counter(a['path'].split('/')[0] for a in out)
print(len(subs)); print(sorted(subs.items())[:10])
sz=[a['size'] for a in out]; import numpy as np; print(np.percentile(sz,[0,25,50,75,100]))
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q work && . work/bin/activate && uv pip install -q requests remfile h5py pynwb numpy pandas scipy statsmodels scikit-learn lifelines matplotlib patsy 2>&1 | tail -3; python -c "import pynwb, remfile; print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && python - <<'EOF'
import requests, json
url="https://api.dandiarchive.org/api/dandisets/000045/versions/0.211209.1413/assets/?page_size=1000"
out=[]
while url:
    r=requests.get(url).json(); out+=r['results']; url=r['next']
json.dump(out,open('assets.json','w'))
print(len(out)); 
for a in out[:5]: print(a)
import collections
subs=collections.Counter(a['path'].split('/')[0] for a in out)
print(len(subs)); print(sorted(subs.items())[:10])
sz=[a['size'] for a in out]; import numpy as np; print(np.percentile(sz,[0,25,50,75,100]))
EOF
```

```
6615
{'asset_id': 'b7855fa3-b6ee-4545-86b4-b4413095876b', 'blob': '2ebcaebc-b3cb-4ae6-9eba-9c90aaded39f', 'zarr': None, 'path': 'sub-00778394-c956-408d-8a6c-ca3b05a611d5/sub-00778394-c956-408d-8a6c-ca3b05a611d5_ses-07497983-2229-4cb2-8a45-50cee3fe9089_behavior+image.nwb', 'size': 2044712, 'created': '2021-07-02T21:44:41.137229Z', 'modified': '2021-08-05T18:48:17.914102Z'}
{'asset_id': '23a33f6e-a6c7-4ee0-b686-ced4b0ceb56f', 'blob': '698c8e51-52e2-410e-bb09-6d1334f2e700', 'zarr': None, 'path': 'sub-00778394-c956-408d-8a6c-ca3b05a611d5/sub-00778394-c956-408d-8a6c-ca3b05a611d5_ses-09e3a966-bf1a-45f9-bd77-358c8719a266_behavior+image.nwb', 'size': 8684400, 'created': '2021-07-02T21:44:46.407057Z', 'modified': '2021-08-05T18:48:17.945776Z'}
{'asset_id': '0493e437-7894-4d49-8168-d128d57179bc', 'blob': 'ffc5988f-f0f6-44a1-8abf-eccba9b58786', 'zarr': None, 'path': 'sub-00778394-c956-408d-8a6c-ca3b05a611d5/sub-00778394-c956-408d-8a6c-ca3b05a611d5_ses-075dd0a2-48fd-4779-97cc-15ef98110310_behavior+image.nwb', 'size': 4849460, 'created': '2021-07-02T21:44:51.678040Z', 'modified': '2021-08-05T18:48:17.979108Z'}
{'asset_id': '7f7e1744-dd92-4a04-b4b1-05f1e574d383', 'blob': '45619626-5f13-431a-8e65-04e874160942', 'zarr': None, 'path': 'sub-00778394-c956-408d-8a6c-ca3b05a611d5/sub-00778394-c956-408d-8a6c-ca3b05a611d5_ses-08b56538-6153-4795-b581-0079ebe16178_behavior+image.nwb', 'size': 7316180, 'created': '2021-07-02T21:44:56.980627Z', 'modified': '2021-08-05T18:48:18.010987Z'}
{'asset_id': '4f7d5e72-416e-4cd3-9d17-c7c2a04ead58', 'blob': '4c7aa2a7-e6f7-4292-9611-6ecce684eb89', 'zarr': None, 'path': 'sub-00778394-c956-408d-8a6c-ca3b05a611d5/sub-00778394-c956-408d-8a6c-ca3b05a611d5_ses-00594aec-bb70-4601-862d-63a31ef0e1c0_behavior+image.nwb', 'size': 10959896, 'created': '2021-07-02T21:45:02.312179Z', 'modified': '2021-08-05T18:48:18.042581Z'}
178
[('sub-00778394-c956-408d-8a6c-ca3b05a611d5', 97), ('sub-019a22c1-b944-4494-9e38-0e45ae6697bf', 44), ('sub-01be78e7-8741-4b40-bd64-79ed74543
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && python - <<'EOF' 2>&1 | grep -v Warning
import json, time, remfile, h5py, pynwb, requests
assets=json.load(open('assets.json'))
a=assets[1]
t=time.time()
url=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=True).url
print(url)
f=h5py.File(remfile.File(url),'r')
def walk(g,p=''):
    for k in g:
        o=g[k]
        if isinstance(o,h5py.Group): print(p+k+'/', dict(o.attrs).get('neurodata_type','')); walk(o,p+k+'/')
        else: print(p+k, o.shape, o.dtype, {kk:(v if not hasattr(v,'shape') or v.size<5 else '...') for kk,v in o.attrs.items() if kk in('unit','description','conversion','rate','resolution')})
walk(f)
print(time.time()-t)
EOF
```

```
https://dandiarchive.s3.amazonaws.com/blobs/698/c8e/698c8e51-52e2-410e-bb09-6d1334f2e700?response-content-disposition=attachment%3B%20filename%3D%22sub-00778394-c956-408d-8a6c-ca3b05a611d5_ses-09e3a966-bf1a-45f9-bd77-358c8719a266_behavior%2Bimage.nwb%22&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=[removed: an AWS key]%2F20261212%2Fus-east-2%2Fs3%2Faws4_request&X-Amz-Date=20261212T005106Z&X-Amz-Expires=21600&X-Amz-SignedHeaders=host&X-Amz-Signature=af3b3b6f0db4e3fb2bd39178034f0a9746e2d864c78e3186f355872b4dd922b1
acquisition/ 
acquisition/camera_raw/ ImageSeries
acquisition/camera_raw/external_file (1,) object {}
acquisition/camera_raw/format () object {}
acquisition/camera_raw/timestamps (140432,) float64 {'unit': 'seconds'}
analysis/ 
file_create_date (1,) object {}
general/ 
general/Ibl_session_data/ IblSessionData
general/Ibl_session_data/end_time () object {}
general/Ibl_session_data/extended_qc () object {}
general/Ibl_session_data/json () object {}
general/Ibl_session_data/location () object {}
general/Ibl_session_data/notes (1,) object {}
general/Ibl_session_data/number () int32 {}
general/Ibl_session_data/parent_session () object {}
general/Ibl_session_data/project () object {}
general/Ibl_session_data/qc () object {}
general/Ibl_session_data/type () object {}
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && python - <<'EOF' 2>&1 | grep -v Warning
import json, time, remfile, h5py, requests
assets=json.load(open('assets.json'))
a=assets[1]
url=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=True).url
f=h5py.File(remfile.File(url),'r')
for k in ['session_description','session_start_time','timestamps_reference_time','identifier','general/experiment_description','general/institution','general/lab','general/notes','general/protocol','general/session_id','general/surgery','general/experimenter','general/keywords']:
    print(k,'=',f[k][()])
for g in ['general/Ibl_session_data','general/subject']:
    for k in f[g]:
        v=f[g][k][()]
        s=str(v); print(g,k,'=',s[:1500])
print(dict(f['acquisition/camera_raw'].attrs)); print(f['acquisition/camera_raw/external_file'][()])
import numpy as np
t=f['intervals/trials']
for k in t: 
    v=t[k][:]; print(k, v[:8], np.nanmin(v) if v.dtype!=bool else v.sum(), np.nanmax(v) if v.dtype!=bool else '')
EOF
```

```
session_description = b'Behavior training/tasks'
session_start_time = b'2019-08-22T10:11:19+00:00'
timestamps_reference_time = b'2019-08-22T10:11:19+00:00'
identifier = b'09e3a966-bf1a-45f9-bd77-358c8719a266'
general/experiment_description = b'ibl_neuropixel_brainwide_01'
general/institution = b'University College London'
general/lab = b'cortexlab'
general/notes = b''
general/protocol = b'_iblrig_tasks_trainingChoiceWorld5.2.9'
general/session_id = b'09e3a966-bf1a-45f9-bd77-358c8719a266'
general/surgery = b'none'
general/experimenter = [b'Karolina_Socha']
general/keywords = [b'Karolina_Socha' b'cortexlab' b'IBL']
general/Ibl_session_data end_time = b'2019-08-22T11:29:13.107000'
general/Ibl_session_data extended_qc = b'null'
general/Ibl_session_data json = b'{"RESPONSE_BUFFER_LENGTH": 10, "SOUND_BOARD_BPOD_PORT": "Serial3", "PYBPOD_SERIAL_PORT": "COM8", "IBLRIG_PARAMS_FOLDER": "C:\\\\iblrig_params", "CONTRAST_SET": [1.0, 0.5, 0.25, 0.125, 0.0625, 0.0], "_PROTOCOL": "_iblrig_tasks_trainingChoiceWorld", "WHITE_NOISE": "white_noise(freq=-1, dur=0.5, amp=0.05)", "CALIB_FUNC": "<scipy.interpolate._cubic.PchipInterpolator object at 0x000001A0862DDAF0>", "VISUAL_STIMULUS_TYPE": "GaborIBLTask", "STIM_SIGMA": 7.0, "AG_INIT_VALUE": 8.0, "SUBJECT_FOLDER": "C:\\\\iblrig_data\\\\Subjects\\\\KS019", "REWARD_VALVE_TIME": 0.051, "SUBJECT_DISENGAGED_TRIALNUM": 615, "STIM_POSITIONS": [-35, 35], "SESSION_DATETIME": "2019-08-22T10:11:19.249089", "SESSION_RAW_EPHYS_DATA_FOLDER": "C:\\\\iblrig_data\\\\Subjects\\\\KS019\\\\2019-08-22\\\\001\\\\raw_ephys_data", "PYBPOD_API_ACCEPT_STDIN": true, "IBLRIG_FOLDER": "C:\\\\iblrig", "LAST_SETTINGS_DATA": null, "PYBPOD_BOARD": "_iblrig_cortexlab_behavior_3", "WHITE_NOISE_DURATION": 0.5, "AUTOMATIC_CALIBRATION": true, "BASE_FILENAME": "_iblrig_task", "OSC_CLIENT_IP": "127.0.0.1", "OSC_CLIENT_PORT": 7110, "PYBPOD_SETUP": "trainingChoiceWorld", "STIM_PROBABILITY_LEFT": 0.5, "LAST_TRIAL_DATA": null, "SOFT_SOUND": "xonar", "NTRIALS": 2000, "PYBPOD_SUBJE
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && python - <<'EOF' 2>&1 | grep -v Warning
import json, remfile, h5py, requests
assets=json.load(open('assets.json'))
a=assets[1]
url=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=True).url
f=h5py.File(remfile.File(url),'r')
j=json.loads(f['general/Ibl_session_data/json'][()])
for k,v in j.items():
    s=str(v)
    print(k,':',s[:200])
EOF
```

```
RESPONSE_BUFFER_LENGTH : 10
SOUND_BOARD_BPOD_PORT : Serial3
PYBPOD_SERIAL_PORT : COM8
IBLRIG_PARAMS_FOLDER : C:\iblrig_params
CONTRAST_SET : [1.0, 0.5, 0.25, 0.125, 0.0625, 0.0]
_PROTOCOL : _iblrig_tasks_trainingChoiceWorld
WHITE_NOISE : white_noise(freq=-1, dur=0.5, amp=0.05)
CALIB_FUNC : <scipy.interpolate._cubic.PchipInterpolator object at 0x000001A0862DDAF0>
VISUAL_STIMULUS_TYPE : GaborIBLTask
STIM_SIGMA : 7.0
AG_INIT_VALUE : 8.0
SUBJECT_FOLDER : C:\iblrig_data\Subjects\KS019
REWARD_VALVE_TIME : 0.051
SUBJECT_DISENGAGED_TRIALNUM : 615
STIM_POSITIONS : [-35, 35]
SESSION_DATETIME : 2019-08-22T10:11:19.249089
SESSION_RAW_EPHYS_DATA_FOLDER : C:\iblrig_data\Subjects\KS019\2019-08-22\001\raw_ephys_data
PYBPOD_API_ACCEPT_STDIN : True
IBLRIG_FOLDER : C:\iblrig
LAST_SETTINGS_DATA : None
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/ibl-2021; grep -n -i -E "protocol 2|figshare|code availability|github" paper/10.7554-elife.63711.txt | head -20; wc -c paper/*; cat paper/README.md 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper && python - <<'EOF'
t=open('10.7554-elife.63711.txt').read()
print(len(t))
import re
for kw in ['Trained 1a','trained_1a','Full task proficiency','proficiency criteri','Kaplan','Psychometric curves','Classification of laboratory','first five sessions','Data availability','DANDI','dandi']:
    for m in re.finditer(kw,t):
        print('==',kw,m.start(),':',t[max(0,m.start()-300):m.start()+700].replace('\n',' '))
        print()
        break
EOF
```

```
180995
== Trained 1a 120106 : after above Contrast set = [100, 25, 12.5, 6.25, 0] 200 trials completed in previous session and reward volume > 1.5 μL Decrease reward by 0.1 μL Animal weight/25 > reward vol/1000 and reward volume < 3 μL Next session increase reward by 0.1 μL D Proficiency level Outcome ‘Basic task proficiency’ - Trained 1a/1b For each of the last three sessions: >200/400 trials completed, and >80%/90% correct on 100% contrast and all contrasts introduced and For the last three sessions combined: psychometric absolute bias < 16/10 and psychometric threshold < 19/20 and psychometric lapse rates < 0.2/0.1 For 1b only: median reaction time at 0% contrast < 2 s Training in the basic task achieved: mouse is ready to proceed to training in the full task . In some mice, we continued training in the basic task to obtain even higher performance. (Guideline was to train mice for up to 40 days at Level 1, and drop mice from the study if they did not reach proficiency in this period). ‘Full task proficiency’ For

== Full task proficiency 120780 : ask achieved: mouse is ready to proceed to training in the full task . In some mice, we continued training in the basic task to obtain even higher performance. (Guideline was to train mice for up to 40 days at Level 1, and drop mice from the study if they did not reach proficiency in this period). ‘Full task proficiency’ For each of the last three sessions: >400 trials completed, and >90% correct on 100% contrast and For the last three sessions combined: all four lapse rates (left and right, 20:80 and 80:20 blocks)<0.1 and bias[80:20] - bias[20:80]>5 and median RT on 0% contrast < 2 s Training in the full task achieved: mouse is ready for neural recordings. 10.7554/eLife.63711.sa1 Decision letter Uchida Naoshige Reviewing Editor Harvard University United States In the interests of transparency, eLife publishes the most substantive revision requests and the accompanying author responses. Acceptance summary: This is a very
[... 10 more lines not kept]
```

**Agent**

Now the loader, tested on a subset for time.

**Agent calls Write**

```json
{
 "file_path": "entries/ibl-2021/ibl_behavior.py",
 "content": "\"\"\"Loading and measures for The International Brain Laboratory (2021), eLife 10:e63711, on DANDI:000045.\n\nEvery NWB file of the dandiset is one behavioural session of one mouse. `load_sessions` streams each\nfile from the archive (remfile + h5py; nothing is written to disk) and keeps only the session metadata\nand the trials table, reduced to the columns the analyses use.\n\nWhere each parameter comes from:\n- The trial coding, psychometric fit, proficiency criteria and session selections follow the shared\n  definitions in the header of claims/ibl-2021.yaml, which cite the paper's Methods, Appendix 1\n  (table 1d) and its code (int-brain-lab/paper-behavior at edc4531; IBL-pipeline at 7abec78).\n- A detail taken from the paper is cited at the function that uses it.\n- Choices the paper leaves open are marked \"assumption\" (what and why) or \"standard choice\" (a detail\n  that cannot change a result).\n\"\"\"\nimport json\nimport concurrent.futures as cf\nimport datetime as dt\n\nimport h5py\nimport numpy as np\nimport pandas as pd\nimport remfile\nimport requests\nimport scipy.optimize\nimport scipy.special\n\nDANDISET = \"000045\"\nVERSION = \"0.211209.1413\"\nAPI = \"https://api.dandiarchive.org/api\"\nS3 = \"https://dandiarchive.s3.amazonaws.com/blobs\"\n\n# Code lab numbers and time zones (claims header, from paper-behavior at edc4531,\n# paper_behavior_functions.py). Keys are the institution names as the files give them; the\n# match is claim lab-link.\nLAB_NUMBER = {\"cortexlab\": \"Lab 1\", \"mainenlab\": \"Lab 2\", \"churchlandlab\": \"Lab 3\",\n              \"angelakilab\": \"Lab 4\", \"wittenlab\": \"Lab 5\", \"hoferlab\": \"Lab 6\",\n              \"mrsicflogellab\": \"Lab 6\", \"danlab\": \"Lab 7\"}\n# Paper-behavior's institution map: Lab 1 UCL, Lab 2 CCU, Lab 3 CSHL, Lab 4 NYU, Lab 5 Princeton,\n# Lab 6 SWC, Lab 7 Berkeley; hoferlab and mrsicflogellab are both SWC.\nTIME_ZONE = {\"Lab 1\": 0, \"Lab 2\": 0, \"Lab 3\": -5, \"Lab 4\": -5, \"Lab 5\": -5, \"Lab 6\": 0, \"Lab 7\": -7}\n\n# Paper's selection (claims header, code CUTOFF_DATE and the excluded session).\nCUTOFF_DATE = dt.date(2020, 3, 23)\nEXCLUDED_SESSION = \"a9fb578a-9d7d-42b4-8dbc-3b419ce9f424\"\nPROJECT = \"ibl_neuropixel_brainwide_01\"\n\nTRIAL_COLUMNS = [\"choice\", \"contrastLeft\", \"contrastRight\", \"feedbackType\", \"stimOn_times\",\n                 \"response_times\", \"feedback_times\", \"goCue_times\", \"probabilityLeft\", \"included\",\n                 \"start_time\", \"stop_time\", \"repNum\"]\n\n\ndef list_assets(version=VERSION):\n    \"\"\"All assets of the pinned version, from the DANDI REST API.\"\"\"\n    url = f\"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=1000\"\n    out = []\n    while url:\n        r = requests.get(url, timeout=60).json()\n        out += r[\"results\"]\n        url = r[\"next\"]\n    return out\n\n\ndef blob_url(asset):\n    b = asset[\"blob\"]\n    return f\"{S3}/{b[:3]}/{b[3:6]}/{b}\"\n\n\ndef _s(x):\n    return x.decode() if isinstance(x, bytes) else x\n\n\ndef read_session(asset, retries=3):\n    \"\"\"Session metadata and trials of one asset, streamed.\"\"\"\n    for attempt in range(retries):\n        try:\n            with h5py.File(remfile.File(blob_url(asset)), \"r\") as f:\n                g = f[\"general\"]\n                sd = g[\"Ibl_session_data\"]\n                sub = g[\"subject\"]\n                js = json.loads(_s(sd[\"json\"][()])) if \"json\" in sd else {}\n                meta = dict(\n                    path=asset[\"path\"], size=asset[\"size\"],\n                    session_id=_s(g[\"session_id\"][()]),\n                    subject_id=_s(sub[\"subject_id\"][()]),\n                    nickname=_s(sub[\"nickname\"][()]),\n                    sex=_s(sub[\"sex\"][()]),\n                    dob=_s(sub[\"date_of_birth\"][()]) if \"date_of_birth\" in sub else None,\n                    subject_lab=_s(sub[\"lab\"][()]),\n                    subject_projects=\";\".join(_s(x) for x in sub[\"projects\"][()]) if \"projects\" in sub else \"\",\n                    lab=_s(g[\"lab\"][()]), institution=_s(g[\"institution\"][()]),\n                    protocol=_s(g[\"protocol\"][()]),\n                    project=_s(sd[\"project\"][()]),\n                    experiment_description=_s(g[\"experiment_description\"][()]),\n                    start=_s(f[\"session_start_time\"][()]),\n                    end=_s(sd[\"end_time\"][()]),\n                    number=int(sd[\"number\"][()]),\n                    session_type=_s(sd[\"type\"][()]),\n                    rig_datetime=js.get(\"SESSION_DATETIME\"),\n                    disengaged_trialnum=js.get(\"SUBJECT_DISENGAGED_TRIALNUM\"),\n                    disengaged_triggered=js.get(\"SUBJECT_DISENGAGED_TRIGGERED\"),\n                    contrast_set=json.dumps(js.get(\"CONTRAST_SET\")),\n                    stim_probability_left=js.get(\"STIM_PROBABILITY_LEFT\"),\n                    rig_protocol=js.get(\"_PROTOCOL\"),\n                    has_trials=\"trials\" in f.get(\"intervals\", {}),\n                )\n                trials = None\n                if meta[\"has_trials\"]:\n                    t = f[\"intervals/trials\"]\n                    trials = pd.DataFrame({c: t[c][:] for c in TRIAL_COLUMNS if c in t})\n                    trials[\"session_id\"] = meta[\"session_id\"]\n                meta[\"n_trials_file\"] = 0 if trials is None else len(trials)\n            return meta, trials\n        except Exception as e:  # network errors: try again\n            err = e\n    return dict(path=asset[\"path\"], error=repr(err)), None\n\n\ndef load_sessions(assets, workers=24):\n    \"\"\"Stream every asset in parallel; return (sessions table, trials table).\"\"\"\n    metas, trials = [], []\n    with cf.ThreadPoolExecutor(workers) as ex:\n        for m, t in ex.map(read_session, assets):\n            metas.append(m)\n            if t is not None:\n                trials.append(t)\n    ses = pd.DataFrame(metas)\n    tr = pd.concat(trials, ignore_index=True) if trials else pd.DataFrame()\n    return ses, tr\n"
}
```

```
File created successfully at: entries/ibl-2021/ibl_behavior.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && PYTHONPATH=entries/ibl-2021 python - <<'EOF' 2>&1 | grep -v Warning
import json, time, resource, random
import ibl_behavior as ib
assets=json.load(open('assets.json'))
random.seed(0); sub=random.sample(assets,96)
t=time.time()
ses,tr=ib.load_sessions(sub)
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
import pandas as pd; pd.set_option('display.width',250); pd.set_option('display.max_columns',40)
print(ses.drop(columns=['path']).head(10).T)
print(ses.get('error').dropna() if 'error' in ses else 'no errors')
for c in ['lab','institution','protocol','project','experiment_description','session_type','disengaged_triggered','stim_probability_left','contrast_set','has_trials','subject_lab']:
    print(ses[c].value_counts(dropna=False).head(15))
print(len(tr))
EOF
```

```
34.7220242023468 0.213276 GB
                                                           0                                                1                                     2                                     3                                                  4  \
size                                                 2082736                                         12172160                              12662260                               7294916                                            6539696   
session_id              ca856c40-5bb5-457a-b800-5be423d71ebf             d4297c95-751d-46a5-9b3b-e5915886049b  c15cb1ea-ca31-4096-9a30-83430fc44f74  fe8ee170-6c0c-4485-9bcf-0197feb72fd2               40144332-5326-455a-a98f-a7a682bb2681   
subject_id              79220479-3f1f-43d7-af79-c8001eaa5e3a             f01b97ab-0d2c-4825-b87f-b29f6daf3979  87caaddb-2863-42f7-b7d9-804bfba9c599  0932d382-3fd4-4688-88d1-a0156cadd488               4db14483-21ff-4102-a71f-07434e8a1396   
nickname                                               KS017                                           NYU-07                         ibl_witten_05                           CSH_ZAD_007                                              KS021   
sex                                                        F                                                F                                     M                                     M                                                  M   
dob                                2019-04-30T00:00:00+00:00                        2019-02-26T00:00:00+00:00             2018-11-06T00:00:00+00:00             2019-05-06T00:00:00+00:00                          2019-06-25T00:00:00+00:00   
subject_lab                                        cortexlab                                      angelakilab                             wittenlab                              zadorlab                                          cortexlab   
subject_projects        practice;ibl_neuropixel_bra
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && sed -i 's/"mrsicflogellab": "Lab 6", "danlab"/"mrsicflogellab": "Lab 6", "zadorlab": "Lab 3", "danlab"/' entries/ibl-2021/ibl_behavior.py && PYTHONPATH=entries/ibl-2021 python - <<'EOF' 2>&1 | grep -v Warning
import json, time, resource, random
import ibl_behavior as ib
assets=json.load(open('assets.json'))
random.seed(1); sub=random.sample(assets,200)
t=time.time()
ses,tr=ib.load_sessions(sub,workers=64)
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB', 'errors' , ses.get('error',[None]*0))
EOF
```

```
65.80298709869385 0.31612 GB errors []
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && PYTHONPATH=entries/ibl-2021 python - <<'EOF' 2>&1 | grep -v Warning
import json, time, random
import ibl_behavior as ib
assets=json.load(open('assets.json'))
random.seed(2); sub=random.sample(assets,8)
for a in sub:
    t=time.time(); m,tr=ib.read_session(a); t1=time.time()-t
    print(round(t1,2), a['size']//1e6)
import cProfile, pstats
cProfile.run('ib.read_session(sub[0])','prof')
p=pstats.Stats('prof'); p.sort_stats('cumtime').print_stats(12)
EOF
```

```
0.45 7.0
0.31 13.0
0.59 11.0
0.48 14.0
0.54 16.0
0.48 21.0
0.44 15.0
0.45 10.0
Sat Dec 12 00:54:01 2026    prof

         26505 function calls (26424 primitive calls) in 0.335 seconds

   Ordered by: cumulative time
   List reduced from 739 to 12 due to restriction <12>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000    0.335    0.335 {built-in method builtins.exec}
        1    0.000    0.000    0.335    0.335 <string>:1(<module>)
        1    0.001    0.001    0.335    0.335 entries/ibl-2021/ibl_behavior.py:72(read_session)
        5    0.000    0.000    0.320    0.064 /tmp/claude-1001/work/lib/python3.13/site-packages/requests/sessions.py:557(request)
[... 9 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/ibl-2021/ibl_behavior.py",
 "old_string": "def load_sessions(assets, workers=24):\n    \"\"\"Stream every asset in parallel; return (sessions table, trials table).\"\"\"\n    metas, trials = [], []\n    with cf.ThreadPoolExecutor(workers) as ex:\n        for m, t in ex.map(read_session, assets):\n            metas.append(m)\n            if t is not None:\n                trials.append(t)\n    ses = pd.DataFrame(metas)\n    tr = pd.concat(trials, ignore_index=True) if trials else pd.DataFrame()\n    return ses, tr",
 "new_string": "def _read_chunk(assets, threads=12):\n    metas, trials = [], []\n    with cf.ThreadPoolExecutor(threads) as ex:\n        for m, t in ex.map(read_session, assets):\n            metas.append(m)\n            if t is not None:\n                trials.append(t)\n    return metas, trials\n\n\ndef load_sessions(assets, processes=4, chunk=100):\n    \"\"\"Stream every asset (processes x threads, since one process is bound by its interpreter);\n    return (sessions table, trials table).\"\"\"\n    chunks = [assets[i:i + chunk] for i in range(0, len(assets), chunk)]\n    metas, trials = [], []\n    with cf.ProcessPoolExecutor(processes) as ex:\n        for m, t in ex.map(_read_chunk, chunks):\n            metas += m\n            trials += t\n    ses = pd.DataFrame(metas)\n    tr = pd.concat(trials, ignore_index=True) if trials else pd.DataFrame()\n    return ses, tr"
}
```

```
The file entries/ibl-2021/ibl_behavior.py has been updated successfully.
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && PYTHONPATH=entries/ibl-2021 python - <<'EOF' 2>&1 | grep -v Warning
import json, time, random
import ibl_behavior as ib
assets=json.load(open('assets.json'))
random.seed(1); sub=random.sample(assets,400)
t=time.time()
ses,tr=ib.load_sessions(sub,chunk=25)
print(time.time()-t, len(ses), len(tr))
EOF
```

```
34.76132774353027 400 266665
Shell cwd was reset to
```

**Agent**

Loading all 6615 sessions takes about 10 minutes with 4 processes. Running the full extraction once for development.

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && PYTHONPATH=entries/ibl-2021 python - <<'EOF' 2>&1 | grep -v Warning
import json, time, resource
import ibl_behavior as ib
assets=json.load(open('assets.json'))
t=time.time()
ses,tr=ib.load_sessions(assets,chunk=25)
print(time.time()-t, len(ses), len(tr), resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print(ses['error'].dropna() if 'error' in ses else 'no errors')
ses.to_pickle('ses.pkl'); tr.to_pickle('tr.pkl')
EOF
date -u
```

```
559.673437833786 6615 4259986 1.169516
5618    KeyError("Unable to synchronously open object ...
5625    KeyError("Unable to synchronously open object ...
5628    KeyError("Unable to synchronously open object ...
5629    KeyError("Unable to synchronously open object ...
5634    KeyError("Unable to synchronously open object ...
Name: error, dtype: str
Sat Dec 12 01:04:10 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && python - <<'EOF' 2>&1 | grep -v Warning
import pandas as pd, json
ses=pd.read_pickle('ses.pkl')
e=ses[ses.error.notna()]
print(len(e)); print(e.error.iloc[0]); print(e.path.head().tolist())
assets=json.load(open('assets.json'))
import remfile,h5py
sys_a=[a for a in assets if a['path']==e.path.iloc[0]][0]
import sys; sys.path.insert(0,'entries/ibl-2021'); import ibl_behavior as ib
f=h5py.File(remfile.File(ib.blob_url(sys_a)),'r')
print(list(f['general'].keys())); print(list(f.keys())); print(list(f['intervals'].keys()) if 'intervals' in f else None)
EOF
```

```
5
KeyError("Unable to synchronously open object (object 'experiment_description' doesn't exist)")
['sub-dfcbe240-32dc-427c-a8be-839e6ae3858f/sub-dfcbe240-32dc-427c-a8be-839e6ae3858f_ses-020e206a-9b47-4e05-8be8-00d656b372bd_behavior+image.nwb', 'sub-dfcbe240-32dc-427c-a8be-839e6ae3858f/sub-dfcbe240-32dc-427c-a8be-839e6ae3858f_ses-63dc4ba5-13ea-45ff-b86b-a867aa9678e3_behavior+image.nwb', 'sub-dfcbe240-32dc-427c-a8be-839e6ae3858f/sub-dfcbe240-32dc-427c-a8be-839e6ae3858f_ses-933ada1e-299a-4b2e-a70c-61795230ec84_behavior+image.nwb', 'sub-dfcbe240-32dc-427c-a8be-839e6ae3858f/sub-dfcbe240-32dc-427c-a8be-839e6ae3858f_ses-98cb8763-c47f-4524-aa99-84198c5383f2_behavior+image.nwb', 'sub-dfcbe240-32dc-427c-a8be-839e6ae3858f/sub-dfcbe240-32dc-427c-a8be-839e6ae3858f_ses-c6f62274-d303-473d-8bed-b8d1a51ab676_behavior+image.nwb']
['Ibl_session_data', 'devices', 'experimenter', 'institution', 'keywords', 'lab', 'notes', 'protocol', 'session_id', 'subject', 'surgery']
['acquisition', 'analysis', 'file_create_date', 'general', 'identifier', 'intervals', 'processing', 'session_description', 'session_start_time', 'specifications', 'stimulus', 'timestamps_reference_time']
['trials']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/ibl-2021 && python - <<'EOF'
s=open('ibl_behavior.py').read()
s=s.replace('''def _s(x):
    return x.decode() if isinstance(x, bytes) else x
''','''def _s(x):
    return x.decode() if isinstance(x, bytes) else x


def _get(g, k):
    """A scalar string field, or None where the file lacks it."""
    return _s(g[k][()]) if k in g else None
''')
s=s.replace('''experiment_description=_s(g["experiment_description"][()])''','''experiment_description=_get(g, "experiment_description")''')
for k,expr in [('lab=_s(g["lab"][()])','lab=_get(g, "lab")'),('institution=_s(g["institution"][()])','institution=_get(g, "institution")'),('protocol=_s(g["protocol"][()])','protocol=_get(g, "protocol")'),('project=_s(sd["project"][()])','project=_get(sd, "project")'),('end=_s(sd["end_time"][()])','end=_get(sd, "end_time")'),('sex=_s(sub["sex"][()])','sex=_get(sub, "sex")'),('subject_lab=_s(sub["lab"][()])','subject_lab=_get(sub, "lab")'),('session_type=_s(sd["type"][()])','session_type=_get(sd, "type")'),('dob=_s(sub["date_of_birth"][()]) if "date_of_birth" in sub else None','dob=_get(sub, "date_of_birth")')]:
    assert k in s, k; s=s.replace(k,expr)
open('ibl_behavior.py','w').write(s)
EOF
cd $TMPDIR && . work/bin/activate && PYTHONPATH=entries/ibl-2021 python - <<'EOF' 2>&1 | grep -v Warning
import pandas as pd, json
import ibl_behavior as ib
ses=pd.read_pickle('ses.pkl'); tr=pd.read_pickle('tr.pkl')
assets=json.load(open('assets.json'))
bad=set(ses[ses.error.notna()].path)
s2,t2=ib.load_sessions([a for a in assets if a['path'] in bad],processes=1)
print(s2.T)
ses=pd.concat([ses[ses.error.isna()],s2],ignore_index=True).drop(columns='error',errors='ignore')
tr=pd.concat([tr,t2],ignore_index=True)
ses.to_pickle('ses.pkl'); tr.to_pickle('tr.pkl'); print(len(ses),len(tr))
EOF
```

```
0  ...                                                  4
path                    sub-dfcbe240-32dc-427c-a8be-839e6ae3858f/sub-d...  ...  sub-dfcbe240-32dc-427c-a8be-839e6ae3858f/sub-d...
size                                                              5716524  ...                                            5432632
session_id                           020e206a-9b47-4e05-8be8-00d656b372bd  ...               c6f62274-d303-473d-8bed-b8d1a51ab676
subject_id                           dfcbe240-32dc-427c-a8be-839e6ae3858f  ...               dfcbe240-32dc-427c-a8be-839e6ae3858f
nickname                                                          CSHL034  ...                                            CSHL034
sex                                                                     M  ...                                                  M
dob                                             2019-05-24T00:00:00+00:00  ...                          2019-05-24T00:00:00+00:00
subject_lab                                                 churchlandlab  ...                                      churchlandlab
subject_projects                              ibl_neuropixel_brainwide_01  ...                        ibl_neuropixel_brainwide_01
lab                                                         churchlandlab  ...                                      churchlandlab
institution                                 Cold Spring Harbor Laboratory  ...                      Cold Spring Harbor Laboratory
protocol                           _iblrig_tasks_trainingChoiceWorld6.0.3  ...             _iblrig_tasks_trainingChoiceWorld6.0.3
project                                                              None  ...                                               None
experiment_description                                               None  ...                                               None
start                                           2019-10-04T10:51:17+00:00  ...                          2019-10-03T10:11:1
[... 15 more lines not kept]
```

**Agent**

Survey of the full set:

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && python - <<'EOF' 2>&1 | grep -v Warning
import pandas as pd, numpy as np
pd.set_option('display.width',250); pd.set_option('display.max_columns',40); pd.set_option('display.max_rows',200)
ses=pd.read_pickle('ses.pkl'); tr=pd.read_pickle('tr.pkl')
ses['startdt']=pd.to_datetime(ses.start,utc=True)
ses['date']=ses.startdt.dt.date
print(ses.startdt.min(), ses.startdt.max())
print((ses.date>pd.Timestamp('2020-03-23').date()).sum(),'sessions after cutoff')
ses['task']=ses.protocol.str.extract(r'tasks_(\w+?)ChoiceWorld')[0]
print(ses.task.value_counts(dropna=False))
print(ses.protocol[ses.task.isna()].value_counts())
print(ses.groupby('lab').subject_id.nunique(), ses.subject_id.nunique())
print(ses.project.value_counts(dropna=False))
print(ses.subject_projects.value_counts().head(10))
# subjects whose lab differs from session lab
print((ses.lab!=ses.subject_lab).sum())
# duplicates
print('dup session ids', ses.session_id.duplicated().sum())
d=ses.groupby(['subject_id','start']).size(); print('same subject+start', (d>1).sum())
per_day=ses.groupby(['subject_id','date']).size(); print('subject-days', len(per_day), 'with >1 session', (per_day>1).sum())
print(ses.number.value_counts())
print(ses.session_type.value_counts())
print(ses.n_trials_file.describe())
print((ses.n_trials_file==0).sum())
EOF
```

```
2019-06-11 09:39:06+00:00 2020-03-23 14:13:05+00:00
0 sessions after cutoff
task
training    3502
biased      2915
ephys        188
NaN           10
Name: count, dtype: int64
protocol
_iblrig_tasks_prestim_opto6.2.5    9
_iblrig_tasks_optoFloraChW6.2.5    1
Name: count, dtype: int64
lab
angelakilab       20
churchlandlab     27
cortexlab         21
danlab            14
hoferlab          21
mainenlab         22
mrsicflogellab    16
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && python - <<'EOF' 2>&1 | grep -v Warning
import pandas as pd, numpy as np, hashlib
pd.set_option('display.width',250); pd.set_option('display.max_columns',40); pd.set_option('display.max_rows',200)
ses=pd.read_pickle('ses.pkl'); tr=pd.read_pickle('tr.pkl')
ses['startdt']=pd.to_datetime(ses.start,utc=True); ses['date']=ses.startdt.dt.date
ses['task']=ses.protocol.str.extract(r'tasks_(\w+?)ChoiceWorld')[0]
sp=ses.groupby('subject_id').subject_projects.first()
print('subjects with brainwide project', sp.str.contains('ibl_neuropixel_brainwide_01').sum())
print(sp[~sp.str.contains('ibl_neuropixel_brainwide_01')].value_counts())
# hash trials
tr['sc']=np.where(np.isnan(tr.contrastRight),0,tr.contrastRight)-np.where(np.isnan(tr.contrastLeft),0,tr.contrastLeft)
h=tr.groupby('session_id').apply(lambda d: hashlib.md5(np.ascontiguousarray(d[['choice','sc','feedbackType']].to_numpy(float)).tobytes()).hexdigest() if len(d)>20 else None)
dup=h.dropna()[h.dropna().duplicated(keep=False)]
print('duplicate trial tables', len(dup)); 
if len(dup): print(ses.set_index('session_id').loc[dup.index,['nickname','start','protocol','n_trials_file']].assign(h=dup).sort_values('h'))
# first session per subject
first=ses.sort_values('startdt').groupby('subject_id').first()
fs=tr[tr.session_id.isin(first.session_id)].groupby('session_id').sc.apply(lambda x: sorted(set(np.round(np.abs(x)*100,2))))
first['contrasts']=first.session_id.map(fs)
print(first.task.value_counts())
print(first.contrasts.astype(str).value_counts())
print(first.startdt.dt.date.astype(str).str[:7].value_counts().sort_index())
EOF
```

```
subjects with brainwide project 176
subject_projects
churchland_learninglifespan    1
                               1
Name: count, dtype: int64
duplicate trial tables 2
                                      nickname                      start                              protocol  n_trials_file                                 h
session_id                                                                                                                                                      
0ea61fbc-f1c2-41ab-bff3-7eef9e45ecb9  CSHL_015  2019-07-15T16:59:43+00:00  _iblrig_tasks_biasedChoiceWorld5.1.0          562.0  da484a8fadfef7298d203bd09c0ddab3
5e45deab-73d7-4b00-a196-1b394b9855d1  CSHL_013  2019-07-15T16:59:43+00:00  _iblrig_tasks_biasedChoiceWorld5.1.0          562.0  da484a8fadfef7298d203bd09c0ddab3
task
training    147
biased       31
Name: count, dtype: int64
contrasts
[50.0, 100.0]                      137
[0.0, 6.25, 12.5, 25.0, 100.0]      36
[25.0, 50.0, 100.0]                  2
[6.25, 12.5, 25.0, 50.0, 100.0]      1
[50.0]                               1
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && python - <<'EOF' 2>&1 | grep -v Warning
import pandas as pd, numpy as np
ses=pd.read_pickle('ses.pkl'); tr=pd.read_pickle('tr.pkl')
ses['task']=ses.protocol.str.extract(r'tasks_(\w+?)ChoiceWorld')[0]
tr=tr.merge(ses[['session_id','task','lab']],on='session_id')
side=np.where(tr.contrastRight.notna(),'R',np.where(tr.contrastLeft.notna(),'L','?'))
print(pd.crosstab([side,tr.feedbackType],tr.choice))
print(tr.groupby('task').probabilityLeft.value_counts().unstack(0).head(30))
ses['h']=pd.to_datetime(ses.start).dt.hour
print(ses.groupby('lab').h.describe())
rt=tr.response_times-tr.stimOn_times
print(rt.describe()); print((rt<0).sum(), tr.stimOn_times.isna().sum(), tr.response_times.isna().sum())
print(((tr.contrastLeft.notna())&(tr.contrastRight.notna())).sum(), ((tr.contrastLeft.isna())&(tr.contrastRight.isna())).sum())
print(tr.included.mean())
EOF
```

```
choice                   -1      0        1
row_0 feedbackType                         
L     -1             568265  10252        0
       1                  0      0  1546300
R     -1                  0   8613   590490
       1            1536519      0        1
task               biased    ephys   training
probabilityLeft                              
0.0                   6.0      NaN    44488.0
0.1                  18.0      NaN    44059.0
0.2                  34.0      NaN    50538.0
0.2              956772.0  38374.0        NaN
0.3                  52.0      NaN    53467.0
0.4                  41.0      NaN    54578.0
0.5              261993.0  16420.0  1507672.0
0.6                  47.0      NaN    52831.0
0.7                  46.0      NaN    51578.0
0.8              956961.0  39960.0    47748.0
0.9                   9.0      NaN    40850.0
1.0                   5.0      NaN    38064.0
[... 24 more lines not kept]
```

**Agent**

Conventions settled: rightward choice is `choice == -1`, and start times are local clock times labelled UTC. Writing the core measures now.

**Agent calls Bash**

```bash
cat >> entries/ibl-2021/ibl_behavior.py <<'EOF'


# ---------------------------------------------------------------------------------------------
# Trial coding (claims header, "Trial coding", from paper-behavior dj2pandas)

def code_trials(tr, ses):
    """Add the coded columns. Rightward choice is choice == -1: in the files a correct choice to a
    left stimulus is +1 and to a right stimulus -1 (checked in the notebook); 0 is no response."""
    t = tr.copy()
    cl = t.contrastLeft.fillna(0).to_numpy()
    cr = t.contrastRight.fillna(0).to_numpy()
    t["signed_contrast"] = np.round((cr - cl) * 100, 2)
    t["abs_contrast"] = np.abs(t.signed_contrast)
    t["noresp"] = t.choice == 0
    t["right"] = np.where(t.choice == 0, np.nan, (t.choice == -1).astype(float))
    t["correct"] = (t.feedbackType == 1).astype(float)
    t["rt"] = t.response_times - t.stimOn_times
    t["rt"] = t.rt.where(~t.noresp)
    t["prob_left"] = np.round(t.probabilityLeft, 1)
    m = ses.set_index("session_id")
    for c in ["subject_id", "task", "date", "lab_number"]:
        t[c] = t.session_id.map(m[c])
    # the pipeline gives prob_left 0.5 to every trial of a training-protocol day (claims header,
    # "50:50 sessions"); block probability is read from the file in biased and ephys sessions only
    t.loc[t.task == "training", "prob_left"] = 0.5
    return t


def add_session_columns(ses):
    s = ses.copy()
    s["startdt"] = pd.to_datetime(s.start.str[:19])  # the clock the files give (local time, see notebook)
    s["date"] = s.startdt.dt.date
    s["task"] = s.protocol.str.extract(r"tasks_(\w+?)ChoiceWorld")[0]
    s["lab_number"] = s.lab.map(LAB_NUMBER)
    return s


# ---------------------------------------------------------------------------------------------
# Psychometric fit (Methods, Psychometric curves; claims header; psychofit erf_psycho_2gammas)

def erf_psycho_2gammas(p, x):
    mu, sigma, gamma, lam = p
    return gamma + (1 - gamma - lam) * (scipy.special.erf((x - mu) / sigma) + 1) / 2


# Starting points: psychofit starts from parstart [0, 20, .05, .05] and adds random starts; here
# the extra starts are a fixed grid (standard choice: it only guards against local optima, and
# needs no seed).
_STARTS = [(0, 20, .05, .05), (-20, 10, .1, .1), (20, 10, .1, .1), (0, 35, .02, .02), (0, 6, .2, .2)]


def psych_fit(sc, right):
    """Fit the four-parameter curve by maximum likelihood to the fraction of rightward choices per
    signed contrast (in %). Bounds: mu within the smallest and largest contrast, sigma 5 to 40,
    lapses 0 to 1 (claims header, from fit_psychfunc). NaN with fewer than four signed contrasts.
    Returns mu (bias), sigma (threshold), gamma (left lapse), lambda (right lapse)."""
    sc = np.asarray(sc, float)
    right = np.asarray(right, float)
    ok = ~np.isnan(right)
    sc, right = sc[ok], right[ok]
    xs, inv = np.unique(sc, return_inverse=True)
    if len(xs) < 4:
        return np.array([np.nan] * 4)
    n = np.bincount(inv).astype(float)
    k = np.bincount(inv, weights=right)
    bounds = [(xs.min(), xs.max()), (5, 40), (0, 1), (0, 1)]

    def nll(p):
        pr = np.clip(erf_psycho_2gammas(p, xs), 1e-9, 1 - 1e-9)
        return -np.sum(k * np.log(pr) + (n - k) * np.log(1 - pr))

    best = None
    for s in _STARTS:
        s = np.clip(s, [b[0] for b in bounds], [b[1] for b in bounds])
        r = scipy.optimize.minimize(nll, s, method="L-BFGS-B", bounds=bounds)
        if best is None or r.fun < best.fun:
            best = r
    return best.x


def fit_frame(t):
    """psych_fit on a trial frame, as a Series."""
    p = psych_fit(t.signed_contrast, t.right)
    return pd.Series(dict(bias=p[0], threshold=p[1], lapse_low=p[2], lapse_high=p[3]))


# ---------------------------------------------------------------------------------------------
# Session summaries and training status (Appendix 1, table 1d; claims header, P1 and P2)

def session_summary(t, ses):
    """One row per session: trials (all, no-response included: n_trials = len(choice)), easy-trial
    performance (contrast >= 50%, no-response counted as incorrect), contrasts presented, median
    reaction time at 0% contrast, duration in minutes."""
    g = t.groupby("session_id", sort=False)
    easy = t[t.abs_contrast >= 50].groupby("session_id").correct.mean() * 100
    zero_rt = t[t.abs_contrast == 0].groupby("session_id").rt.median()
    contr = g.abs_contrast.agg(lambda x: frozenset(x.unique()))
    out = ses.set_index("session_id").copy()
    out["n_trials"] = g.size()
    out["perf_easy"] = easy
    out["contrasts"] = contr
    out["rt0"] = zero_rt
    out["n_trials"] = out.n_trials.fillna(0).astype(int)
    return out.reset_index()


ALL_CONTRASTS = frozenset([100.0, 25.0, 12.5, 6.25, 0.0])


def training_status(summ, t, contrasts="each", rule_1b_after=None):
    """For each mouse, the first session at which the basic-task criteria (trained 1a or 1b) are met
    over that session and the two before it, any protocol (claims header, P1; the pipeline's
    SessionTrainingStatus), and the first at which full-task proficiency is met (P2).

    contrasts: "each" (main reading (a): each of the three sessions presents 100, 25, 12.5, 6.25
    and 0%), or "current" (variant (c): the current session presents 0% and 6.25%).
    rule_1b_after: None (main: 1a or 1b at any date), or a date from which only 1b counts (variant,
    2019-09-12, code text_trained1a_to_1b_sessions.py).
    Returns a frame with one row per mouse: p1_session, p2_session (or None)."""
    tt = t.set_index("session_id")
    rows = []
    for sid, s in summ.sort_values("startdt").groupby("subject_id", sort=False):
        s = s.reset_index(drop=True)
        p1 = p2 = None
        p1_level = None
        for i in range(2, len(s)):
            w = s.iloc[i - 2:i + 1]
            ids = list(w.session_id)
            if p1 is None:
                if contrasts == "each":
                    cok = all(ALL_CONTRASTS <= c for c in w.contrasts)
                else:
                    cok = {0.0, 6.25} <= s.contrasts.iloc[i]
                if not cok:
                    continue
                levels = []
                if (w.n_trials > 400).all() and (w.perf_easy > 90).all():
                    levels.append("1b")
                if (w.n_trials > 200).all() and (w.perf_easy > 80).all():
                    levels.append("1a")
                if rule_1b_after is not None and s.date.iloc[i] >= rule_1b_after:
                    levels = [x for x in levels if x == "1b"]
                if not levels:
                    continue
                trials = tt.loc[ids]
                f = psych_fit(trials.signed_contrast, trials.right)
                for lev in levels:
                    if lev == "1b":
                        rt0 = trials[trials.abs_contrast == 0].rt.median()
                        if abs(f[0]) < 10 and f[1] < 20 and f[2] < .1 and f[3] < .1 and rt0 < 2:
                            p1, p1_level = s.session_id.iloc[i], "1b"
                            break
                    else:
                        if abs(f[0]) < 16 and f[1] < 19 and f[2] < .2 and f[3] < .2:
                            p1, p1_level = s.session_id.iloc[i], "1a"
                            break
            else:
                if not w.task.isin(["biased", "ephys"]).all():
                    continue
                if not ((w.n_trials > 400).all() and (w.perf_easy > 90).all()):
                    continue
                trials = tt.loc[ids]
                rt0 = trials[trials.abs_contrast == 0].rt.median()
                if not rt0 < 2:
                    continue
                f80 = psych_fit(*trials[trials.prob_left == 0.8][["signed_contrast", "right"]].T.values)
                f20 = psych_fit(*trials[trials.prob_left == 0.2][["signed_contrast", "right"]].T.values)
                if (np.r_[f80[2:], f20[2:]] < .1).all() and f80[0] - f20[0] > 5:
                    p2 = s.session_id.iloc[i]
                    break
        rows.append(dict(subject_id=sid, p1_session=p1, p1_level=p1_level, p2_session=p2))
    return pd.DataFrame(rows)
EOF
date -u
```

```
Sat Dec 12 01:06:06 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && PYTHONPATH=entries/ibl-2021 python - <<'EOF' 2>&1 | grep -v Warning
import pandas as pd, numpy as np, time, datetime as dt
import ibl_behavior as ib
ses=pd.read_pickle('ses.pkl'); tr=pd.read_pickle('tr.pkl')
ses=ib.add_session_columns(ses)
t=ib.code_trials(tr,ses)
summ=ib.session_summary(t,ses)
summ.to_pickle('summ.pkl'); t.to_pickle('t.pkl')
t0=time.time()
st=ib.training_status(summ,t)
print(time.time()-t0)
st.to_pickle('st_main.pkl')
first=summ.sort_values('startdt').groupby('subject_id').first()
complete=first.index[(first.task=='training') & first.contrasts.apply(lambda c: c<=frozenset([100.0,50.0]))]
st['complete']=st.subject_id.isin(complete)
print(st.groupby('complete').agg(n=('subject_id','size'),p1=('p1_session','count'),p2=('p2_session','count')))
print(st.p1_level.value_counts())
for kw in [dict(contrasts='current'), dict(rule_1b_after=dt.date(2019,9,12))]:
    s2=ib.training_status(summ,t,**kw); s2['complete']=s2.subject_id.isin(complete)
    print(kw, s2.groupby('complete').agg(n=('subject_id','size'),p1=('p1_session','count'),p2=('p2_session','count')))
    s2.to_pickle('st_%s.pkl'%list(kw)[0])
EOF
```

```
132.1657886505127
            n  p1  p2
complete             
False      40  31  18
True      138  84  61
p1_level
1a    81
1b    34
Name: count, dtype: int64
{'contrasts': 'current'}             n  p1  p2
complete             
False      40  31  18
True      138  86  61
{'rule_1b_after': datetime.date(2019, 9, 12)}             n  p1  p2
complete             
False      40  31  18
True      138  70  61
Shell cwd was reset to
```

**Agent**

Proficiency recomputed from trials: 115 of 178 mice reach basic proficiency and 79 full (paper: 140 and 98 of 206). Checking lab counts for the classifier subsample size, and timing a classifier.

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && PYTHONPATH=entries/ibl-2021 python - <<'EOF' 2>&1 | grep -v Warning
import pandas as pd, numpy as np
st=pd.read_pickle('st_main.pkl'); summ=pd.read_pickle('summ.pkl')
lab=summ.groupby('subject_id').lab_number.first()
st['lab']=st.subject_id.map(lab)
first=summ.sort_values('startdt').groupby('subject_id').first()
complete=first.index[(first.task=='training') & first.contrasts.apply(lambda c: c<=frozenset([100.0,50.0]))]
st['complete']=st.subject_id.isin(complete)
print(pd.crosstab(st.lab,[st.complete,st.p1_session.notna()]))
print(pd.crosstab(st.lab,[st.complete,st.p2_session.notna()]))
EOF
```

```
complete   False       True       
p1_session False True  False True 
lab                               
Lab 1          0     3     6    12
Lab 2          1     7     2    12
Lab 3          6     1    13    26
Lab 4          0     8     5     7
Lab 5          0     4     6     8
Lab 6          1     2    21    13
Lab 7          1     6     1     6
complete   False       True       
p2_session False True  False True 
lab                               
Lab 1          2     1     9     9
Lab 2          2     6     7     7
Lab 3          7     0    18    21
Lab 4          2     6     6     6
Lab 5          1     3     7     7
Lab 6          2     1    28     6
Lab 7          6     1     2     5
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/ibl-2021/ibl_behavior.py <<'EOF'


def complete_history(summ):
    """Mice whose first session in the dataset is a basic-task session presenting only 100% and 50%
    contrasts, the first stage of training (Appendix 1, table 1b): their training history is whole.
    Assumption: other mice began training before the dataset's first date (see notebook)."""
    first = summ.sort_values("startdt").groupby("subject_id").first()
    ok = (first.task == "training") & first.contrasts.apply(lambda c: c <= frozenset([100.0, 50.0]))
    return set(first.index[ok])


def training_days(summ):
    """One row per mouse and date with a session (the per-day summary the code reads), with the
    0-based training day, the day's trials and its protocols."""
    d = (summ.groupby(["subject_id", "date"])
         .agg(n_trials=("n_trials", "sum"), tasks=("task", lambda x: frozenset(x.dropna())))
         .reset_index().sort_values(["subject_id", "date"]))
    d["training_day"] = d.groupby("subject_id").cumcount()
    return d


def days_before(days, ses_dates, n_before=2, task=None):
    """For each mouse, the dates from n_before training days before its criterion date to that date
    (code days_from_criterion [2, 0]). ses_dates: Series subject_id -> criterion date."""
    out = {}
    for sid, dte in ses_dates.dropna().items():
        d = days[days.subject_id == sid]
        k = d.index[d.date == dte]
        if not len(k):
            continue
        i = d.training_day.loc[k[0]]
        out[sid] = set(d.date[(d.training_day >= i - n_before) & (d.training_day <= i)])
    return out


def select_trials(t, dates_by_mouse, task=None):
    """Trials of each mouse on its given dates, optionally of one protocol."""
    keys = pd.DataFrame([(s, d) for s, ds in dates_by_mouse.items() for d in ds],
                        columns=["subject_id", "date"])
    x = t.merge(keys, on=["subject_id", "date"])
    if task is not None:
        x = x[x.task.isin(task if isinstance(task, (list, tuple, set)) else [task])]
    return x


def lab_test(df, var, named=None):
    """Claims header, "Lab test": normality over all mice (scipy normaltest); Kruskal-Wallis across
    labs when p < 0.05, one-way ANOVA otherwise (the code). named: "kruskal" or "anova" forces the
    test the paper names. Returns (test name, p)."""
    import scipy.stats as ss
    x = df[[var, "lab_number"]].dropna()
    groups = [g[var].values for _, g in x.groupby("lab_number")]
    if named is None:
        named = "kruskal" if ss.normaltest(x[var]).pvalue < 0.05 else "anova"
    p = ss.kruskal(*groups).pvalue if named == "kruskal" else ss.f_oneway(*groups).pvalue
    return named, p


def fdr(p):
    """Benjamini-Hochberg FDR (statsmodels multipletests 'fdr_bh', as in the code)."""
    from statsmodels.stats.multitest import multipletests
    return multipletests(p, method="fdr_bh")[1]


# ---------------------------------------------------------------------------------------------
# Lab classifier (Methods, Classification of laboratory membership; claims header)

def gnb_loo_accuracy(X, y):
    """Leave-one-out accuracy of scikit-learn's GaussianNB (default settings: class priors from the
    training counts, var_smoothing 1e-9 of the largest feature variance), computed in closed form
    for every held-out mouse at once. X: (n, d); y: (n,) integer labels. Returns the predicted
    label of each held-out mouse."""
    X = np.asarray(X, float)
    n, d = X.shape
    classes = np.unique(y)
    onehot = (y[:, None] == classes[None, :]).astype(float)          # (n, C)
    cnt = onehot.sum(0)                                               # (C,)
    S = onehot.T @ X                                                  # (C, d)
    SS = onehot.T @ X ** 2
    # per held-out i: class sums without i
    cnt_i = cnt[None, :] - onehot                                     # (n, C)
    S_i = S[None] - onehot[:, :, None] * X[:, None, :]                # (n, C, d)
    SS_i = SS[None] - onehot[:, :, None] * X[:, None, :] ** 2
    mean = S_i / cnt_i[:, :, None]
    var = SS_i / cnt_i[:, :, None] - mean ** 2
    tot = X.sum(0)[None] - X
    tot2 = (X ** 2).sum(0)[None] - X ** 2
    allvar = tot2 / (n - 1) - (tot / (n - 1)) ** 2                     # (n, d)
    eps = 1e-9 * allvar.max(1)                                        # (n,)
    var = np.maximum(var, 0) + eps[:, None, None]
    logp = (np.log(cnt_i / (n - 1))
            - 0.5 * np.log(2 * np.pi * var).sum(2)
            - 0.5 * ((X[:, None, :] - mean) ** 2 / var).sum(2))
    return classes[np.argmax(logp, 1)]


def make_classifier(name, seed):
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.linear_model import LogisticRegression
    if name == "rf":
        # code: 100 trees, random_state 424242; the claim's seed is used in its place (protocol)
        return RandomForestClassifier(n_estimators=100, random_state=seed % (2 ** 32))
    if name == "lr":
        return LogisticRegression(solver="liblinear")
    raise ValueError(name)


def loo_predict(name, X, y, seed):
    if name == "gnb":
        return gnb_loo_accuracy(X, y)
    from sklearn.model_selection import LeaveOneOut, cross_val_predict
    return cross_val_predict(make_classifier(name, seed), X, y, cv=LeaveOneOut())


def lab_classifier(X, labs, n_mice, iterations, seed, name="gnb", with_confusion=False):
    """Claims header, "Lab classifier": n_mice drawn at random from each lab without replacement,
    `iterations` times; leave-one-out accuracy; the null shuffles the lab labels within each
    subsample. Features are standardised? No: the code passes them raw (scikit-learn defaults).
    Returns accuracies, null accuracies and, if asked, the mean confusion matrix (rows true lab)."""
    rng = np.random.default_rng(seed)
    X = np.asarray(X, float)
    labs = np.asarray(labs)
    names = np.unique(labs)
    idx_by = [np.flatnonzero(labs == l) for l in names]
    acc, null = np.empty(iterations), np.empty(iterations)
    conf = np.zeros((len(names), len(names)))
    for it in range(iterations):
        idx = np.concatenate([rng.choice(ix, n_mice, replace=False) for ix in idx_by])
        y = np.repeat(np.arange(len(names)), n_mice)
        pred = loo_predict(name, X[idx], y, seed + it)
        acc[it] = np.mean(pred == y)
        ys = rng.permutation(y)
        null[it] = np.mean(loo_predict(name, X[idx], ys, seed + it) == ys)
        if with_confusion:
            for a, b in zip(y, pred):
                conf[a, b] += 1
    if with_confusion:
        conf /= conf.sum(1, keepdims=True)
        return acc, null, pd.DataFrame(conf, index=names, columns=names)
    return acc, null
EOF
cd $TMPDIR && . work/bin/activate && PYTHONPATH=entries/ibl-2021 python - <<'EOF'
import numpy as np, time
from sklearn.naive_bayes import GaussianNB
from sklearn.model_selection import LeaveOneOut, cross_val_predict
import ibl_behavior as ib
rng=np.random.default_rng(0)
X=rng.normal(size=(42,3)); y=np.repeat(np.arange(7),6); X[:,0]+=y*0.3
p1=ib.gnb_loo_accuracy(X,y); p2=cross_val_predict(GaussianNB(),X,y,cv=LeaveOneOut())
print((p1==p2).mean())
t=time.time(); a,n=ib.lab_classifier(X,y,6,2000,1); print(time.time()-t, a.mean(), n.mean())
t=time.time(); a,n=ib.lab_classifier(X,y,6,10,1,'lr'); print('lr per it',(time.time()-t)/10)
t=time.time(); a,n=ib.lab_classifier(X,y,6,2,1,'rf'); print('rf per it',(time.time()-t)/2)
EOF
```

```
Exit code 1
/tmp/claude-1001/work/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:99: FutureWarning: The solver 'liblinear' was deprecated in version 1.10 and will be removed in 1.12. For 'l1_ratio > 0', the new solvers 'newton-cd' and 'newton-cd-gram' are good replacements.
  warnings.warn(
1.0
0.6040222644805908 0.0714285714285714 0.11283333333333333
Traceback (most recent call last):
  File "<stdin>", line 10, in <module>
  File "entries/ibl-2021/ibl_behavior.py", line 446, in lab_classifier
    pred = loo_predict(name, X[idx], y, seed + it)
  File "entries/ibl-2021/ibl_behavior.py", line 428, in loo_predict
    return cross_val_predict(make_classifier(name, seed), X, y, cv=LeaveOneOut())
  File "/tmp/claude-1001/work/lib/python3.13/site-packages/sklearn/utils/_param_validation.py", line 218, in wrapper
    return func(*args, **kwargs)
  File "/tmp/claude-1001/work/lib/python3.13/site-packages/sklearn/model_selection/_validation.py", line 1235, in cross_val_predict
    predictions = parallel(
        delayed(_fit_and_predict)(
    ...<8 lines>...
        for train, test in splits
    )
  File "/tmp/claude-1001/work/lib/python3.13/site-packages/sklearn/utils/parallel.py", line 93, in __call__
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ibl-2021 && python - <<'EOF'
s=open('ibl_behavior.py').read()
s=s.replace('''    if name == "lr":
        return LogisticRegression(solver="liblinear")''','''    if name == "lr":
        # code: solver liblinear, which in the scikit-learn of the paper fitted one class against
        # the rest; current versions need the explicit wrapper for the same model
        from sklearn.multiclass import OneVsRestClassifier
        return OneVsRestClassifier(LogisticRegression(solver="liblinear"))''')
s=s.replace('''    subsample. Features are standardised? No: the code passes them raw (scikit-learn defaults).
''','''    subsample. Features are passed unscaled, as in the code.
''')
open('ibl_behavior.py','w').write(s)
EOF
cd $TMPDIR && . work/bin/activate && PYTHONPATH=entries/ibl-2021 python -W ignore - <<'EOF'
import numpy as np, time
import ibl_behavior as ib
rng=np.random.default_rng(0)
X=rng.normal(size=(42,3)); y=np.repeat(np.arange(7),6); X[:,0]+=y*0.3
t=time.time(); a,n=ib.lab_classifier(X,y,6,10,1,'lr'); print('lr per it',(time.time()-t)/10)
t=time.time(); a,n=ib.lab_classifier(X,y,6,2,1,'rf'); print('rf per it',(time.time()-t)/2)
EOF
```

```
lr per it 1.092792010307312
rf per it 9.64094626903534
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && uv pip install -q nbformat nbclient ipykernel 2>&1 | tail -1; cat > build_nb.py <<'EOF'
"""Build the notebook from nb_src.py: cells separated by lines '# %% [md|code] tag1,tag2'."""
import sys, nbformat, re
src = open(sys.argv[1]).read()
nb = nbformat.v4.new_notebook()
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
parts = re.split(r"^# %% ", src, flags=re.M)
for p in parts:
    if not p.strip():
        continue
    head, _, body = p.partition("\n")
    kind, *tags = head.split()
    tags = tags[0].split(",") if tags else []
    body = body.strip("\n")
    if kind == "md":
        body = "\n".join(l[2:] if l.startswith("# ") else l.lstrip("#") for l in body.splitlines())
        c = nbformat.v4.new_markdown_cell(body)
    else:
        c = nbformat.v4.new_code_cell(body)
    if tags:
        c.metadata["tags"] = tags
    nb.cells.append(c)
nbformat.write(nb, sys.argv[2])
EOF
echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > run_dev.py <<'EOF'
"""Dev runner: execute the code cells of nb_src.py with the streaming loader and the status
computation served from caches made earlier in this run (development only)."""
import sys, re, time, pickle, os, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "entries/ibl-2021")
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import ibl_behavior as ib
ib.load_sessions = lambda assets, **k: (pd.read_pickle("ses.pkl"), pd.read_pickle("tr.pkl"))
ib.list_assets = lambda *a, **k: [None] * 6615
_ts = ib.training_status
def cached(summ, t, **kw):
    fn = "st_" + "_".join(f"{k}{v}" for k, v in sorted(kw.items())) + ".cache.pkl"
    if os.path.exists(fn):
        return pd.read_pickle(fn)
    r = _ts(summ, t, **kw); r.to_pickle(fn); return r
ib.training_status = cached
src = open("nb_src.py").read()
stop = sys.argv[1] if len(sys.argv) > 1 else None
ns = {}
for p in re.split(r"^# %% ", src, flags=re.M):
    if not p.strip(): continue
    head, _, body = p.partition("\n")
    if head.startswith("md"): continue
    if stop and stop in head: break
    t = time.time()
    print(f"----- [{head.strip()}]")
    exec(body, ns)
    print(f"      ({time.time()-t:.1f} s)")
pickle.dump({k: v for k, v in ns.items() if isinstance(v, (pd.DataFrame, pd.Series, dict, list, set))}, open("ns.pkl", "wb")) if False else None
EOF
echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nb_src.py",
 "content": "# %% md\n# # Reproducing The International Brain Laboratory (2021) from DANDI:000045\n#\n# HEADER_PLACEHOLDER\n\n# %% code\nimport zlib\nimport datetime as dt\nimport warnings\nimport numpy as np\nimport pandas as pd\nimport scipy.stats as ss\nimport matplotlib.pyplot as plt\nimport ibl_behavior as ib\n\nwarnings.filterwarnings(\"ignore\", category=FutureWarning)\nwarnings.filterwarnings(\"ignore\", category=RuntimeWarning)\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 30)\npd.set_option(\"display.max_rows\", 200)\nKEY = \"ibl-2021\"\n\n\ndef seed_of(claim):\n    \"\"\"The claim's seed (protocol, Author, step 3).\"\"\"\n    return zlib.crc32(f\"{KEY}/{claim}\".encode())\n\n\nprint(\"dandiset\", ib.DANDISET, \"version\", ib.VERSION)\n\n# %% md\n# ## Loading\n#\n# Every asset is streamed from the archive at the pinned version; only the session metadata and\n# the trials table are kept. This takes about ten minutes.\n\n# %% code\nassets = ib.list_assets()\nses_raw, tr = ib.load_sessions(assets)\nprint(len(assets), \"assets;\", len(ses_raw), \"sessions read;\", len(tr), \"trials\")\nses = ib.add_session_columns(ses_raw)\nt = ib.code_trials(tr, ses)\nsumm = ib.session_summary(t, ses)\n\n# %% code sanity\nprint(\"subjects:\", ses.subject_id.nunique(), \" sessions:\", len(ses), \" trials:\", len(t))\nprint(\"dates:\", ses.date.min(), \"to\", ses.date.max())\nprint(\"\\nsessions by protocol family (protocol field):\")\nprint(ses.task.value_counts(dropna=False).to_string())\nprint(\"\\nprotocols outside the three task families:\", ses.protocol[ses.task.isna()].value_counts().to_dict())\nprint(\"\\nmice and sessions by lab and institution:\")\nprint(ses.groupby([\"lab\", \"institution\"]).agg(mice=(\"subject_id\", \"nunique\"), sessions=(\"session_id\", \"size\")).to_string())\nprint(\"\\nsession project field:\", ses.project.value_counts(dropna=False).to_dict())\nsp = ses.groupby(\"subject_id\").subject_projects.first()\nprint(\"mice whose subject projects include ibl_neuropixel_brainwide_01:\", sp.str.contains(\"ibl_neuropixel_brainwide_01\").sum(), \"of\", len(sp))\nprint(\"\\ntrials per session: min %d, median %d, max %d; sessions with no trials: %d\"\n      % (summ.n_trials.min(), summ.n_trials.median(), summ.n_trials.max(), (summ.n_trials == 0).sum()))\nprint(\"sessions per mouse and date: more than one on\", (ses.groupby([\"subject_id\", \"date\"]).size() > 1).sum(), \"mouse-days\")\nside = np.where(tr.contrastRight.notna(), \"right stimulus\", \"left stimulus\")\nprint(\"\\nchoice by stimulus side and feedback (rightward choice is -1):\")\nprint(pd.crosstab([side, tr.feedbackType], tr.choice).to_string())\nprint(\"\\ncontrasts (%):\", sorted(t.abs_contrast.unique()))\nprint(\"contrastLeft range\", tr.contrastLeft.min(), tr.contrastLeft.max(), \"; contrastRight range\", tr.contrastRight.min(), tr.contrastRight.max())\nprint(\"trials with both or neither side set:\", int((tr.contrastLeft.notna() == tr.contrastRight.notna()).sum()))\nprint(\"\\nprobabilityLeft (rounded) by protocol:\")\nprint(pd.crosstab(np.round(tr.probabilityLeft, 1), tr.session_id.map(ses.set_index(\"session_id\").task)).to_string())\nrt = t.rt\nprint(\"\\nresponse minus stimulus onset (s): median %.3f, 1st pct %.3f, 99th pct %.2f; missing stimOn %d of %d trials; negative %d\"\n      % (rt.median(), rt.quantile(.01), rt.quantile(.99), tr.stimOn_times.isna().sum(), len(tr), (rt < 0).sum()))\nprint(\"feedback minus response (s): median %.4f\" % (tr.feedback_times - tr.response_times).median())\nprint(\"session duration from trials (min): median %.1f, max %.1f\" % (\n    t.groupby(\"session_id\").stop_time.max().median() / 60, t.groupby(\"session_id\").stop_time.max().max() / 60))\n\n# %% md\n# ### Clock checks\n#\n# The trial times of each session are in seconds from its start. A shared clock between the trial\n# events and the choice is shown by a contrast between conditions: the response times follow the\n# stimulus onset, and on easy trials the choice follows the stimulus side.\n\n# %% code sanity\nd = t[t.abs_contrast >= 50]\nprint(\"easy trials: rightward choice after right stimulus %.3f, after left stimulus %.3f\"\n      % (d[d.signed_contrast > 0].right.mean(), d[d.signed_contrast < 0].right.mean()))\nprint(\"response before stimulus onset: %.4f of trials with both times\" % (t.rt < 0).mean())\nprint(\"goCue minus stimOn (s): median %.4f\" % (tr.goCue_times - tr.stimOn_times).median())\nses[\"hour\"] = ses.startdt.dt.hour\nprint(\"\\nsession start hour, as the files give it (labelled +00:00), by lab:\")\nprint(ses.groupby(\"lab\").hour.describe()[[\"min\", \"25%\", \"50%\", \"75%\", \"max\"]].to_string())\n\n# %% md\n# ### Problems in the data\n#\n# Each problem has a cell of its own.\n\n# %% code finding-duplicate-session\nkey = [\"choice\", \"contrastLeft\", \"contrastRight\", \"feedbackType\", \"response_times\"]\nh = tr.groupby(\"session_id\")[key].apply(lambda d: hash(d.fillna(-9).to_numpy().tobytes()) if len(d) > 20 else None).dropna()\ndup = h[h.duplicated(keep=False)]\nprint(ses.set_index(\"session_id\").loc[dup.index, [\"nickname\", \"lab\", \"start\", \"protocol\", \"n_trials_file\"]].assign(hash=dup))\na, b = dup.index[:2]\nta, tb = tr[tr.session_id == a].reset_index(drop=True), tr[tr.session_id == b].reset_index(drop=True)\nprint(\"identical trial tables, all columns:\", ta.drop(columns=\"session_id\").equals(tb.drop(columns=\"session_id\")))\n\n# %% code finding-history-truncated\nfirst = summ.sort_values(\"startdt\").groupby(\"subject_id\").first()\ncomplete = ib.complete_history(summ)\nprint(\"first date in the dataset:\", ses.date.min(), \" last:\", ses.date.max())\nprint(\"mice:\", len(first), \"; first session a stage-1 basic session (100 and 50% only):\", len(complete))\nprint(\"first session of the other\", len(first) - len(complete), \"mice, by protocol:\", first.loc[~first.index.isin(complete)].task.value_counts().to_dict())\nprint(\"their first dates:\", first.loc[~first.index.isin(complete)].date.value_counts().sort_index().head(8).to_dict())\nprint(\"sessions in the dataset:\", len(ses), \"(the paper's session-end analysis counts 10,903)\")\n\n# %% code finding-start-time-local\nprint(\"session_start_time strings:\", ses.start.head(3).tolist())\nprint(\"median start hour (as stored, labelled UTC) by lab:\", ses.groupby(\"lab\").hour.median().to_dict())\nprint(\"If these were UTC, Berkeley (danlab) sessions would start at a median of %d:00 local (UTC-7) and NYU (angelakilab) at %d:00 local (UTC-5).\"\n      % ((ses[ses.lab == \"danlab\"].hour.median() - 7) % 24, (ses[ses.lab == \"angelakilab\"].hour.median() - 5) % 24))\nrd = pd.to_datetime(ses.rig_datetime.str[:19])\nprint(\"rig SESSION_DATETIME (local clock of the rig) equals the stored start time to the second in\", int((rd.dt.floor(\"s\") == ses.startdt).sum()), \"of\", len(ses), \"sessions\")\n\n# %% code finding-probabilityleft-training\nx = tr.merge(ses[[\"session_id\", \"task\"]])\nx = x[x.task == \"training\"]\nprint(\"probabilityLeft in basic-task (trainingChoiceWorld) sessions, rounded:\")\nprint(np.round(x.probabilityLeft, 1).value_counts().sort_index().to_dict())\nprint(\"sessions with a value other than 0.5:\", x.groupby(\"session_id\").probabilityLeft.apply(lambda v: (np.round(v, 2) != .5).any()).sum(), \"of\", x.session_id.nunique())\nprint(\"column description:\", \"Probability that the stimulus will be on the left hand side for the current block\")\n\n# %% md\n# ## Training status\n#\n# The files carry no training status, so the proficiency sessions are recomputed from the trials\n# by the criteria of Appendix 1, table 1d, as the claims header gives them (P1, P2), under the\n# readings it lists. Training days are dates with a session.\n\n# %% code\nstatus = {\n    \"main\": ib.training_status(summ, t),\n    \"contrasts current session\": ib.training_status(summ, t, contrasts=\"current\"),\n    \"1b from 2019-09-12\": ib.training_status(summ, t, rule_1b_after=dt.date(2019, 9, 12)),\n}\ndays = ib.training_days(summ)\nsid_info = ses.groupby(\"subject_id\").agg(lab=(\"lab\", \"first\"), lab_number=(\"lab_number\", \"first\"), nickname=(\"nickname\", \"first\"))\ndate_of = summ.set_index(\"session_id\").date\nfor k, st in status.items():\n    st[\"complete\"] = st.subject_id.isin(complete)\n    st[\"lab_number\"] = st.subject_id.map(sid_info.lab_number)\n    st[\"p1_date\"] = st.p1_session.map(date_of)\n    st[\"p2_date\"] = st.p2_session.map(date_of)\n    print(k, \": P1\", st.p1_session.notna().sum(), \"(1a\", (st.p1_level == \"1a\").sum(), \", 1b\", (st.p1_level == \"1b\").sum(), \"), P2\", st.p2_session.notna().sum())\nST = status[\"main\"]\n\n# %% md\n# ## cohort-counts\n#\n# > Of 206 mice that started training, 140 reached proficiency in the basic task and 98 in the full task.\n\n# %% code claim:cohort-counts\nrows = []\nfor k, st in status.items():\n    for sel, m in [(\"all mice\", st), (\"complete history\", st[st.complete])]:\n        rows.append(dict(reading=k, mice=sel, started=len(m), P1=m.p1_session.notna().sum(), P2=m.p2_session.notna().sum()))\ncc = pd.DataFrame(rows)\nprint(cc.to_string(index=False))\nprint(\"\\nexpected 206 +- 20.6, 140 +- 14, 98 +- 9.8\")\nprint(\"by lab (main reading, all mice):\")\nprint(ST.groupby(\"lab_number\").agg(mice=(\"subject_id\", \"size\"), P1=(\"p1_session\", \"count\"), P2=(\"p2_session\", \"count\")).to_string())\nprint(\"P1 found at the third session of a mouse with incomplete history (likely proficient before the dataset begins):\",\n      sum(1 for _, r in ST[~ST.complete & ST.p1_session.notna()].iterrows()\n          if summ[summ.subject_id == r.subject_id].sort_values(\"startdt\").session_id.tolist().index(r.p1_session) == 2))\n"
}
```

```
File created successfully at: /tmp/claude-1001/nb_src.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && cp st_main.pkl st_.cache.pkl && cp st_contrasts.pkl st_contrastscurrent.cache.pkl && cp st_rule_1b_after.pkl st_rule_1b_after2019-09-12.cache.pkl && python run_dev.py 2>&1 | tail -150
```

```
----- [code]
dandiset 000045 version 0.211209.1413
      (1.3 s)
----- [code]
6615 assets; 6615 sessions read; 4260440 trials
      (2.8 s)
----- [code sanity]
subjects: 178  sessions: 6615  trials: 4260440
dates: 2019-06-11 to 2020-03-23

sessions by protocol family (protocol field):
task
training    3502
biased      2915
ephys        188
NaN           10

protocols outside the three task families: {'_iblrig_tasks_prestim_opto6.2.5': 9, '_iblrig_tasks_optoFloraChW6.2.5': 1}

mice and sessions by lab and institution:
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && python - <<'EOF'
import pandas as pd, numpy as np
tr=pd.read_pickle('tr.pkl'); ses=pd.read_pickle('ses.pkl')
a,b='0ea61fbc-f1c2-41ab-bff3-7eef9e45ecb9','5e45deab-73d7-4b00-a196-1b394b9855d1'
ta,tb=tr[tr.session_id==a].reset_index(drop=True),tr[tr.session_id==b].reset_index(drop=True)
for c in ta.columns:
    if c=='session_id': continue
    eq=np.allclose(ta[c].astype(float),tb[c].astype(float),equal_nan=True)
    print(c,eq, (np.abs(ta[c].astype(float)-tb[c].astype(float))).max())
print(ses[ses.session_id.isin([a,b])][['nickname','size','end','disengaged_trialnum','rig_datetime','path']].to_string())
# stop_time outliers
st=tr.groupby('session_id').stop_time.max(); print((st>5*3600).sum()); print(st.sort_values().tail(5))
EOF
```

```
choice True 0.0
contrastLeft True 0.0
contrastRight True 0.0
feedbackType True 0.0
stimOn_times True 0.0
response_times True 0.0
feedback_times False 0.0
goCue_times True 0.0
probabilityLeft True 0.0
included True 0.0
start_time True 0.0
stop_time True 0.0
repNum True nan
      nickname       size                         end  disengaged_trialnum                rig_datetime                                                                                                                                           path
624   CSHL_015  8371006.0  2019-07-15T17:41:49.209420                  NaN  2019-07-15T16:59:43.871820  sub-10fd3170-6c52-4cb6-986f-aa73704277c0/sub-10fd3170-6c52-4cb6-986f-aa73704277c0_ses-0ea61fbc-f1c2-41ab-bff3-7eef9e45ecb9_behavior+image.nwb
6232  CSHL_013  3780550.0         2019-07-15T17:41:49                  NaN  2019-07-15T16:59:43.871820        sub-f0af349e-b036-44a4-b8f1-c883c266ed52/sub-f0af349e-b036-44a4-b8f1-c883c266ed52_ses-5e45deab-73d7-4b00-a196-1b394b9855d1_behavior.nwb
9
session_id
224ecee1-29e3-4b61-abdf-c9d720471a33    7.796856e+12
307ab8ec-6df4-4239-bd7c-406a8d923732    8.314207e+12
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nb_src.py').read()
old='''print("identical trial tables, all columns:", ta.drop(columns="session_id").equals(tb.drop(columns="session_id")))'''
new='''for c in ta.columns.drop("session_id"):
    same = np.array_equal(ta[c].to_numpy(float), tb[c].to_numpy(float), equal_nan=True)
    print(f"{c:22s} identical: {same}" + ("" if same else f"  (non-missing in {ta[c].notna().sum()} and {tb[c].notna().sum()} trials; equal where both present: {np.allclose(ta[c], tb[c], equal_nan=True) or bool(((ta[c] == tb[c]) | ta[c].isna() | tb[c].isna()).all())})"))
print("rig SESSION_DATETIME:", ses.set_index("session_id").loc[[a, b], "rig_datetime"].tolist())
print("subject ids:", ses.set_index("session_id").loc[[a, b], "subject_id"].tolist())
DUPLICATES = set(dup.index)  # one recording under two mice: both copies are left out below'''
assert old in s; s=s.replace(old,new)
old='''# %% code finding-start-time-local'''
new='''# %% code finding-stop-time-outliers
last_stop = tr.groupby("session_id").stop_time.max()
print("sessions whose last trial stop_time exceeds 5 hours:", int((last_stop > 5 * 3600).sum()))
print(last_stop[last_stop > 5 * 3600].sort_values().to_string())
dur_meta = (pd.to_datetime(ses.end.str[:19]) - ses.startdt).dt.total_seconds() / 60
print("session duration from the metadata end_time (min): median %.1f, range %.1f to %.1f" % (dur_meta.median(), dur_meta.min(), dur_meta.max()))

# %% code finding-start-time-local'''
s=s.replace(old,new,1)
# exclude duplicates after status? do it before summaries: filter summ & t
old='''# %% md
# ## Training status'''
new='''# %% code
summ = summ[~summ.session_id.isin(DUPLICATES)].copy()
t = t[~t.session_id.isin(DUPLICATES)].copy()
summ["duration_min"] = (pd.to_datetime(summ.end.str[:19]) - summ.startdt).dt.total_seconds() / 60
print("sessions after leaving out the duplicated pair:", len(summ))

# %% md
# ## Training status'''
s=s.replace(old,new,1)
open('nb_src.py','w').write(s)
EOF
rm -f $TMPDIR/st_*.cache.pkl; echo
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat >> nb_src.py <<'EOF'

# %% md
# ## Training time (Figure 2g, Figure 2, figure supplement 1)
#
# Training time can only be counted for mice whose history in the dataset starts at the first
# stage of training (assumption, see finding-history-truncated). Readings of the criterion:
# (A) days up to and including the P1 day (the code's query branch), (B) days before it (its CSV
# branch). The P1 readings of the header are shown as variants.

# %% code claim:fig2g-days-to-proficiency
def time_to(st, which="p1"):
    """Per complete-history mouse reaching the criterion: training days and trials to it."""
    out = []
    for _, r in st[st.complete & st[f"{which}_date"].notna()].iterrows():
        d = days[days.subject_id == r.subject_id]
        k = d.training_day[d.date == r[f"{which}_date"]].iloc[0]
        out.append(dict(subject_id=r.subject_id, lab_number=r.lab_number,
                        days_A=k + 1, days_B=k,
                        trials_A=d.n_trials[d.training_day <= k].sum(), trials_B=d.n_trials[d.training_day < k].sum()))
    return pd.DataFrame(out)


TT = {k: time_to(st) for k, st in status.items()}
rows = []
for k, x in TT.items():
    for r in "AB":
        v = x[f"days_{r}"]
        rows.append(dict(P1=k, reading=r, n=len(v), mean=v.mean(), sd=v.std(), min=v.min(), max=v.max()))
print(pd.DataFrame(rows).round(2).to_string(index=False))
print("expected mean 18.4 +- 1.84, s.d. 13.0 +- 1.3, min 3 +- 0.3, max 59 +- 5.9 (n = 140)")
print("\nby lab, main, reading A:")
print(TT["main"].groupby("lab_number").days_A.describe().round(1).to_string())

# %% code claim:fig2g-days-differ-across-labs
x = TT["main"]
for r in "AB":
    v = f"days_{r}"
    g = [gg[v].values for _, gg in x.groupby("lab_number")]
    kw = ss.kruskal(*g)
    an = ss.f_oneway(*g)
    iqr = x.groupby("lab_number")[v].quantile(.75) - x.groupby("lab_number")[v].quantile(.25)
    print(f"reading {r}: Kruskal-Wallis H = {kw.statistic:.2f}, p = {kw.pvalue:.4g}; one-way ANOVA p = {an.pvalue:.4g}; normaltest p = {ss.normaltest(x[v]).pvalue:.3g}")
    print("   IQR by lab:", iqr.round(2).to_dict(), " n:", x.groupby("lab_number").size().to_dict())
for k in list(TT)[1:]:
    g = [gg.days_A.values for _, gg in TT[k].groupby("lab_number")]
    print(f"P1 {k}, reading A: Kruskal-Wallis p = {ss.kruskal(*g).pvalue:.4g}")
print("expected p < 0.001; IQR Lab 2 8 +- 0.8, Lab 6 22 +- 2.2")

# %% code claim:fig2s1-trials-to-proficiency
rows = []
for k, x in TT.items():
    for r in "AB":
        v = x[f"trials_{r}"]
        rows.append(dict(P1=k, reading=r, n=len(v), mean=v.mean(), sd=v.std(), min=v.min(), max=v.max()))
print(pd.DataFrame(rows).round(0).to_string(index=False))
print("expected mean 10800 +- 1080, s.d. 8600 +- 860, min 1000 +- 100, max 43000 +- 4300")


def perf_by_day(mice, only_basic=False, min_trials=100, filt=True):
    """Easy-trial performance per mouse and kept day (days with more than 100 trials), median
    filtered over 3 kept days (pandas rolling, centred: a standard choice), the training day
    counted from 0 at the mouse's first kept day, and cumulative trials (supp_figure2_performance_trials.py)."""
    x = t[t.subject_id.isin(mice)]
    if only_basic:
        x = x[x.task == "training"]
    e = x[x.abs_contrast >= 50].groupby(["subject_id", "date"]).correct.mean() * 100
    n = x.groupby(["subject_id", "date"]).size()
    d = pd.DataFrame({"perf": e, "n": n}).reset_index()
    d = d[d.n > min_trials].sort_values(["subject_id", "date"])
    d["day"] = d.groupby("subject_id").cumcount()
    d["perf_f"] = d.groupby("subject_id").perf.transform(lambda v: v.rolling(3, center=True, min_periods=1).median()) if filt else d.perf
    d["cum_trials"] = d.groupby("subject_id").n.cumsum()
    return d


P1_MICE = set(TT["main"].subject_id)
pdays = perf_by_day(P1_MICE)
agg = pdays.groupby("day").agg(perf=("perf_f", "mean"), cum=("cum_trials", "mean"), n=("perf_f", "size"))
above = agg[agg.perf > 80]
print("\n80% on easy trials (code method): first day with mean performance > 80%%: day %d, smallest mean cumulative trials among such days %.0f (expected 7400 +- 740)"
      % (above.index.min(), above.cum.min()))
first80 = pdays[pdays.perf_f > 80].groupby("subject_id").cum_trials.first()
print("variant, mean over mice of cumulative trials at the first day above 80%%: %.0f (n = %d)" % (first80.mean(), len(first80)))
EOF
echo
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat >> nb_src.py <<'EOF'

# %% code claim:fig2h-proportion-learned-40-days
from lifelines import KaplanMeierFitter


def km_table(st, drop_in_training=False):
    """Kaplan-Meier over complete-history mice: time = training days to P1 (reading A) for proficient
    mice, their total training days otherwise (censored)."""
    rows = []
    for sid in st[st.complete].subject_id:
        r = st[st.subject_id == sid].iloc[0]
        d = days[days.subject_id == sid]
        if pd.notna(r.p1_date):
            rows.append(dict(subject_id=sid, T=d.training_day[d.date == r.p1_date].iloc[0] + 1, E=1, last=d.date.max()))
        else:
            rows.append(dict(subject_id=sid, T=len(d), E=0, last=d.date.max()))
    k = pd.DataFrame(rows)
    if drop_in_training:
        # still in training at the cutoff: not proficient and a session in the last week of the data
        k = k[~((k.E == 0) & (k["last"] >= dt.date(2020, 3, 16)))]
    return k


for name, st, drop in [("main", status["main"], False), ("main, mice still in training left out", status["main"], True),
                       ("contrasts current session", status["contrasts current session"], False),
                       ("1b from 2019-09-12", status["1b from 2019-09-12"], False)]:
    k = km_table(st, drop)
    km = KaplanMeierFitter().fit(k["T"], k["E"])
    cum = 1 - km.survival_function_["KM_estimate"]
    at40 = cum[cum.index <= 40].iloc[-1]
    print(f"{name}: n = {len(k)} ({k.E.sum()} proficient, {len(k) - k.E.sum()} censored); proportion at day 40 = {at40:.3f}; "
          f"at last day ({cum.index.max():.0f}) = {cum.iloc[-1]:.3f}")
print("expected 0.8 +- 0.08 at day 40, higher at the last day")
k = km_table(status["main"])
print("censored mice: total training days median", k[k.E == 0]["T"].median(), "; last session on or after 2020-03-16:", int((k[k.E == 0]["last"] >= dt.date(2020, 3, 16)).sum()))
EOF
cat >> nb_src.py <<'EOF'

# %% md
# ## Psychometric parameters during training (Figure 2b,c)
#
# Per-day fits for the proficient complete-history mice on basic-task (50:50) days with more than
# 100 trials; threshold and bias only from days with six or more signed contrasts; the training
# day counted from 0 at the mouse's first day (claims criterion).

# %% code claim:fig2bc-threshold-bias-iqr
x = t[t.subject_id.isin(P1_MICE) & (t.task == "training")]
x = x.merge(days[["subject_id", "date", "training_day"]], on=["subject_id", "date"])
fits = []
for (sid, day), g in x.groupby(["subject_id", "training_day"]):
    if len(g) <= 100:
        continue
    nsc = g.signed_contrast.nunique()
    f = ib.fit_frame(g) if nsc >= 6 else pd.Series(dict(bias=np.nan, threshold=np.nan, lapse_low=np.nan, lapse_high=np.nan))
    fits.append(dict(subject_id=sid, day=day, n_sc=nsc, **f))
fits = pd.DataFrame(fits).sort_values(["subject_id", "day"])
fits["lab_number"] = fits.subject_id.map(sid_info.lab_number)
for v in ["bias", "threshold"]:
    fits[v + "_f"] = fits.groupby("subject_id")[v].transform(lambda s: s.rolling(3, center=True, min_periods=1).median())
print("day fits:", len(fits), "; with six or more signed contrasts:", fits.threshold.notna().sum(), "; mice:", fits.subject_id.nunique())
rows = []
for filt in ["_f", ""]:
    for later in ["a: days 11-40", "b: all later days"]:
        early = fits[fits.day <= 9]
        late = fits[(fits.day >= 10) & ((fits.day <= 39) if later.startswith("a") else True)]
        q = lambda s: (np.nanpercentile(s, 25), np.nanpercentile(s, 75))
        rows.append(dict(filter="median 3" if filt else "none", thereafter=later,
                         thr_early=q(early["threshold" + filt]), thr_late=q(late["threshold" + filt]),
                         bias_early=q(early["bias" + filt]), bias_late=q(late["bias" + filt]),
                         n_early=early["threshold" + filt].notna().sum(), n_late=late["threshold" + filt].notna().sum()))
iq = pd.DataFrame(rows)
for c in ["thr_early", "thr_late", "bias_early", "bias_late"]:
    iq[c] = iq[c].apply(lambda v: f"{v[0]:.1f} to {v[1]:.1f}")
print(iq.to_string(index=False))
print("expected threshold 12-29 then 11-23 (+-10%), bias -5.2 to 7.1 then -5.6 to 6.5 (+-10%)")
print("threshold range (all fits): %.1f to %.1f; bias range %.1f to %.1f" % (fits.threshold.min(), fits.threshold.max(), fits.bias.min(), fits.bias.max()))

# %% code claim:fig2-abs-bias-threshold-during-training
rows = []
for filt in ["_f", ""]:
    for later in ["a", "b"]:
        late = fits[(fits.day >= 10) & ((fits.day <= 39) if later == "a" else True)]
        ab = fits["bias" + filt].abs()
        rows.append(dict(filter="median 3" if filt else "none", thereafter=later, averaging="1 pooled",
                         abs_bias_mean=ab.mean(), abs_bias_sd=ab.std(),
                         thr_mean=late["threshold" + filt].mean(), thr_sd=late["threshold" + filt].std()))
        labm = fits.assign(ab=ab).groupby("lab_number").ab.mean().mean()
        labt = late.groupby("lab_number")["threshold" + filt].mean().mean()
        rows.append(dict(filter="median 3" if filt else "none", thereafter=later, averaging="2 lab means",
                         abs_bias_mean=labm, abs_bias_sd=ab.std(), thr_mean=labt, thr_sd=late["threshold" + filt].std()))
print(pd.DataFrame(rows).round(2).to_string(index=False))
print("expected |bias| 9.8 +- 0.98 (s.d. 12.1), threshold 17.8 +- 1.78 (s.d. 11.7)")
print("signed bias over all day fits: mean %.2f, median %.2f" % (fits.bias.mean(), fits.bias.median()))
print("mean |bias| by lab:", fits.assign(ab=fits.bias.abs()).groupby("lab_number").ab.mean().round(1).to_dict())

# %% code claim:fig2s2-variability-decreases
rows = []
for name, d in [("1 all protocols, filtered", perf_by_day(P1_MICE)),
                ("2 50:50 days only, filtered", perf_by_day(P1_MICE, only_basic=True))]:
    for dd in [15, 40, 14, 39]:
        v = d[d.day == dd].perf_f
        rows.append(dict(reading=name, day=dd, n=len(v), mean=v.mean(), sd=v.std()))
d3 = perf_by_day(P1_MICE, filt=False)
d3["training_day"] = d3.day
for c in [15, 39]:
    v = d3[(d3.day - c).abs() < 2].perf
    rows.append(dict(reading="3 unfiltered, bin within 2 days", day=c, n=len(v), mean=v.mean(), sd=v.std()))
print(pd.DataFrame(rows).round(2).to_string(index=False))
print("expected day 15: mean 80.7 +- 8.07, s.d. 19.1 +- 1.91; day 40: mean 91.1 +- 9.11, s.d. 10.1 +- 1.01")
EOF
echo
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && python run_dev.py 2>&1 | sed -n '/Training status/,$p;/finding-dup/,/finding-hist/p' | tail -150; date -u
```

```
----- [code finding-duplicate-session]
                                      nickname            lab                      start                              protocol  n_trials_file          hash
session_id                                                                                                                                                 
0ea61fbc-f1c2-41ab-bff3-7eef9e45ecb9  CSHL_015  churchlandlab  2019-07-15T16:59:43+00:00  _iblrig_tasks_biasedChoiceWorld5.1.0          562.0  2.696856e+18
5e45deab-73d7-4b00-a196-1b394b9855d1  CSHL_013  churchlandlab  2019-07-15T16:59:43+00:00  _iblrig_tasks_biasedChoiceWorld5.1.0          562.0  2.696856e+18
choice                 identical: True
contrastLeft           identical: True
contrastRight          identical: True
feedbackType           identical: True
stimOn_times           identical: True
response_times         identical: True
feedback_times         identical: False  (non-missing in 342 and 562 trials; equal where both present: True)
goCue_times            identical: True
probabilityLeft        identical: True
included               identical: True
start_time             identical: True
stop_time              identical: True
repNum                 identical: True
rig SESSION_DATETIME: ['2019-07-15T16:59:43.871820', '2019-07-15T16:59:43.871820']
subject ids: ['10fd3170-6c52-4cb6-986f-aa73704277c0', 'f0af349e-b036-44a4-b8f1-c883c266ed52']
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && python run_dev.py 2>&1 | sed -n '/finding-stop/,$p' | tail -120; date -u
```

```
----- [code finding-stop-time-outliers]
sessions whose last trial stop_time exceeds 5 hours: 9
session_id
35d6276a-2498-4623-869a-530c7d366171    4.089820e+11
27b05b7a-d942-4d99-9c21-710ae4930153    4.139370e+12
c187e864-74c1-4856-bc02-39186c792c10    6.835337e+12
bee3fb2c-824b-4883-9508-91c43978eed8    7.205581e+12
224ecee1-29e3-4b61-abdf-c9d720471a33    7.796856e+12
307ab8ec-6df4-4239-bd7c-406a8d923732    8.314207e+12
ee79f65d-f72f-4907-bc51-d13261c21c46    8.963007e+12
353d467e-35f7-489c-81a9-aa06894aa1e0    9.989827e+12
b5eb133a-4f32-4ba4-ad26-05af506007a6    1.307986e+13
Traceback (most recent call last):
  File "/tmp/claude-1001/run_dev.py", line 28, in <module>
    exec(body, ns)
    ~~~~^^^^^^^^^^
  File "<string>", line 4, in <module>
  File "/tmp/claude-1001/work/lib/python3.13/site-packages/pandas/core/tools/datetimes.py", line 1239, in to_datetime
    values = convert_listlike(arg._values, format)
  File "/tmp/claude-1001/work/lib/python3.13/site-packages/pandas/core/tools/datetimes.py", line 484, in _convert_listlike_datetimes
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/pd.to_datetime(ses.end.str\[:19\])/pd.to_datetime(ses.end.str[:19], errors="coerce")/; s/pd.to_datetime(summ.end.str\[:19\])/pd.to_datetime(summ.end.str[:19], errors="coerce")/' nb_src.py && sed -i 's|print("session duration from the metadata end_time (min): median %.1f, range %.1f to %.1f" % (dur_meta.median(), dur_meta.min(), dur_meta.max()))|print("session duration from the metadata end_time (min): median %.1f, range %.1f to %.1f; sessions without end_time: %d" % (dur_meta.median(), dur_meta.min(), dur_meta.max(), dur_meta.isna().sum()))|' nb_src.py && . work/bin/activate && python run_dev.py 2>&1 | sed -n '/finding-stop/,$p' | tail -150; date -u
```

```
----- [code finding-stop-time-outliers]
sessions whose last trial stop_time exceeds 5 hours: 9
session_id
35d6276a-2498-4623-869a-530c7d366171    4.089820e+11
27b05b7a-d942-4d99-9c21-710ae4930153    4.139370e+12
c187e864-74c1-4856-bc02-39186c792c10    6.835337e+12
bee3fb2c-824b-4883-9508-91c43978eed8    7.205581e+12
224ecee1-29e3-4b61-abdf-c9d720471a33    7.796856e+12
307ab8ec-6df4-4239-bd7c-406a8d923732    8.314207e+12
ee79f65d-f72f-4907-bc51-d13261c21c46    8.963007e+12
353d467e-35f7-489c-81a9-aa06894aa1e0    9.989827e+12
b5eb133a-4f32-4ba4-ad26-05af506007a6    1.307986e+13
session duration from the metadata end_time (min): median 60.0, range 2.7 to 157.4; sessions without end_time: 6
      (0.5 s)
----- [code finding-start-time-local]
session_start_time strings: ['2019-08-14T09:37:16+00:00', '2019-08-22T10:11:19+00:00', '2019-09-27T09:06:41+00:00']
median start hour (as stored, labelled UTC) by lab: {'angelakilab': 11.0, 'churchlandlab': 11.0, 'cortexlab': 11.0, 'danlab': 11.0, 'hoferlab': 12.0, 'mainenlab': 14.0, 'mrsicflogellab': 13.0, 'wittenlab': 11.0, 'zadorlab': 15.0}
If these were UTC, Berkeley (danlab) sessions would start at a median of 4:00 local (UTC-7) and NYU (angelakilab) at 6:00 local (UTC-5).
rig SESSION_DATETIME (local clock of the rig) equals the stored start time to the second in 6615 of 6615 sessions
      (0.0 s)
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/print("\\n80% on easy trials (code method)/print("\\n80%% on easy trials (code method)/' nb_src.py && grep -n 'code method' nb_src.py && . work/bin/activate && python run_dev.py 2>&1 | sed -n '/claim:fig2s1/,$p' | tail -80; date -u
```

```
269:print("\n80%% on easy trials (code method): first day with mean performance > 80%%: day %d, smallest mean cumulative trials among such days %.0f (expected 7400 +- 740)"
----- [code claim:fig2s1-trials-to-proficiency]
                       P1 reading  n    mean     sd  min   max
                     main       A 84 12142.0 7970.0 2357 37303
                     main       B 84 11410.0 7941.0 1687 36855
contrasts current session       A 86 11325.0 7754.0 1687 37303
contrasts current session       B 86 10613.0 7701.0 1195 36855
       1b from 2019-09-12       A 70 14183.0 8426.0 2438 34998
       1b from 2019-09-12       B 70 13408.0 8369.0 1687 34265
expected mean 10800 +- 1080, s.d. 8600 +- 860, min 1000 +- 100, max 43000 +- 4300

80% on easy trials (code method): first day with mean performance > 80%: day 12, smallest mean cumulative trials among such days 7338 (expected 7400 +- 740)
variant, mean over mice of cumulative trials at the first day above 80%: 6747 (n = 84)
      (1.2 s)
----- [code claim:fig2h-proportion-learned-40-days]
main: n = 138 (84 proficient, 54 censored); proportion at day 40 = 0.740; at last day (58) = 1.000
main, mice still in training left out: n = 113 (84 proficient, 29 censored); proportion at day 40 = 0.805; at last day (58) = 1.000
contrasts current session: n = 138 (86 proficient, 52 censored); proportion at day 40 = 0.758; at last day (55) = 1.000
1b from 2019-09-12: n = 138 (70 proficient, 68 censored); proportion at day 40 = 0.594; at last day (84) = 0.858
expected 0.8 +- 0.08 at day 40, higher at the last day
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat >> nb_src.py <<'EOF'

# %% code claim:early-sessions-predict-slow-learners
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import LeaveOneOut, cross_val_predict

first5 = perf_by_day(P1_MICE, min_trials=0, filt=False)
first5 = first5[first5.day < 5].pivot(index="subject_id", columns="day", values="perf")
first5 = first5.dropna()
tt = TT["main"].set_index("subject_id").loc[first5.index]
print("mice with five first-day performances:", len(first5), "of", len(TT["main"]))
SEED = seed_of("early-sessions-predict-slow-learners")


def early_run(seed):
    rows = []
    for qsrc in ["days_A", "trials_A"]:
        q = pd.qcut(tt[qsrc].rank(method="first"), 4, labels=False)   # 0 fastest ... 3 slowest
        for feat in ["a diffs", "b perfs"]:
            X = np.diff(first5.values, axis=1) if feat.startswith("a") else first5.values
            for lab in ["A four quartiles", "B bottom vs rest"]:
                y = q.values if lab.startswith("A") else (q.values == 3).astype(int)
                pred = cross_val_predict(RandomForestClassifier(random_state=seed, n_jobs=4), X, y, cv=LeaveOneOut())
                bottom = 3 if lab.startswith("A") else 1
                recall = np.mean(pred[y == bottom] == bottom)
                prec = np.mean(y[pred == bottom] == bottom) if (pred == bottom).any() else np.nan
                acc = np.mean(pred == y)
                top_as_bottom = np.mean(pred[q.values == 0] == bottom)
                rows.append(dict(quartiles=qsrc, features=feat, labels=lab, recall_bottom=recall,
                                 overall=acc if lab.startswith("A") else np.nan, precision_bottom=prec,
                                 top_as_bottom=top_as_bottom, base_rate=np.mean(y == bottom)))
    return pd.DataFrame(rows)


ER = {s: early_run(SEED + s) for s in [0, 1000, 2000, 3000, 4000]}
print(ER[0].round(3).to_string(index=False))
print("expected accuracy 0.53 +- 0.053 (chance 0.25), top quartile classified bottom 0.07 +- 0.007")
print("\nrange over the five seeds:")
allr = pd.concat([d.assign(seed=s) for s, d in ER.items()])
print(allr.groupby(["quartiles", "features", "labels"])[["recall_bottom", "overall", "precision_bottom", "top_as_bottom"]].agg(["min", "max"]).round(3).to_string())
EOF
cat >> nb_src.py <<'EOF'

# %% md
# ## Basic task at proficiency (Figure 3)
#
# S1: the basic-task sessions of the P1 day and the two training days before it, pooled per mouse
# (claims header). All mice whose P1 is found in the dataset are used (115), complete history or
# not; for a mouse whose history is cut, the P1 found is the first session in the dataset that meets
# the criteria (assumption; the complete-history mice alone are shown as a variant).

# %% code
def per_mouse_measures(trials, sessions):
    """Per mouse from pooled trials: easy-trial performance, median trial duration (ms), mean trials
    per session, threshold, bias, lapses, trials per minute (code figure3cde)."""
    rows = []
    for sid, g in trials.groupby("subject_id"):
        s = sessions[sessions.session_id.isin(g.session_id.unique())]
        f = ib.fit_frame(g)
        rows.append(dict(subject_id=sid, perf_easy=g[g.abs_contrast >= 50].correct.mean() * 100,
                         reaction_time=g.rt.median() * 1000, n_trials=s.n_trials.mean(),
                         trials_per_min=(s.n_trials / s.duration_min).mean(),
                         n_sessions=len(s), **f))
    m = pd.DataFrame(rows)
    m["lab_number"] = m.subject_id.map(sid_info.lab_number)
    return m


p1_dates = ST.set_index("subject_id").p1_date
S1_dates = ib.days_before(days, p1_dates)
S1 = ib.select_trials(t, S1_dates, task="training")
M1 = per_mouse_measures(S1, summ)
print("S1: mice", M1.subject_id.nunique(), "; sessions per mouse", M1.n_sessions.value_counts().to_dict())
print("dropped for no valid trial duration:", int(M1.reaction_time.isna().sum()))
M1 = M1[M1.reaction_time.notna()]
M1c = M1[M1.subject_id.isin(complete)]
print("mice per lab:", M1.groupby("lab_number").size().to_dict(), "; complete-history only:", M1c.groupby("lab_number").size().to_dict())
print(M1.describe().round(2).to_string())

# %% code claim:fig3c-easy-errors-basic
for name, m in [("all P1 mice", M1), ("complete history", M1c)]:
    e = 100 - m.perf_easy
    print(f"{name}: n = {len(e)}, error on easy trials mean {e.mean():.2f}, s.d. {e.std():.2f}; range {e.min():.1f} to {e.max():.1f}")
print("by lab, mean error:", (100 - M1.groupby("lab_number").perf_easy.mean()).round(2).to_dict())
print("expected mean 9.5 +- 0.95, s.d. 3.6 +- 0.36")

# %% code claim:fig3de-threshold-bias-basic
for name, m in [("all P1 mice", M1), ("complete history", M1c)]:
    lm = m.groupby("lab_number")[["threshold", "bias"]].mean()
    print(f"{name}: (1) over mice n = {len(m)}: threshold {m.threshold.mean():.2f} +- {m.threshold.std():.2f}, bias {m.bias.mean():.2f} +- {m.bias.std():.2f}")
    print(f"{name}: (2) over 7 lab means: threshold {lm.threshold.mean():.2f} +- {lm.threshold.std():.2f}, bias {lm.bias.mean():.2f} +- {lm.bias.std():.2f}")
print("lab means:\n", M1.groupby("lab_number")[["threshold", "bias"]].mean().round(2).to_string())
print("expected threshold 14.3 +- 1.43 (s.d. 3.8 +- 0.38), bias 0.3 +- 3.2 (s.d. 8.4 +- 0.84)")

# %% code claim:fig3cde-no-lab-difference-medians
VARS6 = ["perf_easy", "reaction_time", "n_trials", "threshold", "bias", "trials_per_min"]


def lab_tests(m, vars_, named=None, levene=False):
    rows = []
    for v in vars_:
        x = m[[v, "lab_number"]].dropna()
        g = [gg[v].values for _, gg in x.groupby("lab_number")]
        if levene:
            test, p = "levene", ss.levene(*g).pvalue
        else:
            test, p = ib.lab_test(m, v, named)
        eff = ss.kruskal(*g).statistic
        rows.append(dict(variable=v, test=test, p=p, H=eff, eta2_H=(eff - len(g) + 1) / (len(x) - len(g))))
    r = pd.DataFrame(rows)
    r["p_fdr"] = ib.fdr(r.p.values)
    return r


for name, m in [("all P1 mice", M1), ("complete history", M1c)]:
    print(name, "- Kruskal-Wallis, FDR over six:")
    print(lab_tests(m, VARS6, named="kruskal").round(4).to_string(index=False))
    print(name, "- variant, the code's switch (normaltest) :")
    print(lab_tests(m, VARS6).round(4).to_string(index=False))
print("expected corrected p: performance 0.63, threshold 0.81, bias 0.81 (all >= 0.05)")

# %% code claim:fig3cde-no-lab-difference-variances
for name, m in [("all P1 mice", M1), ("complete history", M1c)]:
    print(name, "- Levene (median-centred), FDR over six:")
    print(lab_tests(m, VARS6, levene=True)[["variable", "p", "p_fdr"]].round(4).to_string(index=False))
print("lab s.d.:\n", M1.groupby("lab_number")[["perf_easy", "threshold", "bias"]].std().round(2).to_string())
print("expected corrected p: performance 0.09, threshold 0.57, bias 0.57")

# %% code claim:fig3s2a-trial-duration
r = lab_tests(M1, VARS6, named="kruskal").set_index("variable")
print("median over mice of per-mouse median trial duration: %.1f ms; s.d. over mice %.1f ms; n = %d" % (M1.reaction_time.median(), M1.reaction_time.std(), len(M1)))
print("range %.0f to %.0f ms" % (M1.reaction_time.min(), M1.reaction_time.max()))
print("Kruskal-Wallis across labs p = %.4g (uncorrected), %.4g (FDR over six)" % (r.loc["reaction_time", "p"], r.loc["reaction_time", "p_fdr"]))
print("by lab, median:", M1.groupby("lab_number").reaction_time.median().round(0).to_dict())
print("complete history: median %.1f, s.d. %.1f" % (M1c.reaction_time.median(), M1c.reaction_time.std()))
print("expected 468 +- 46.8 ms, s.d. 221 +- 22.1, p < 0.05 (paper 0.004)")

# %% code claim:fig3s2b-trials-per-session
from statsmodels.stats.multicomp import pairwise_tukeyhsd
print("trials per session: mean %.1f, s.d. %.1f, n = %d" % (M1.n_trials.mean(), M1.n_trials.std(), len(M1)))
g = [gg.n_trials.values for _, gg in M1.groupby("lab_number")]
an = ss.f_oneway(*g)
print("one-way ANOVA F = %.2f, p = %.3g; FDR-corrected with the six: %.3g" % (an.statistic, an.pvalue, r.loc["n_trials", "p_fdr"]))
tk = pairwise_tukeyhsd(M1.n_trials, M1.lab_number)
tkd = pd.DataFrame(tk.summary().data[1:], columns=tk.summary().data[0])
print(tkd[tkd.reject].to_string(index=False))
print("labs in significant pairs:", sorted(set(tkd[tkd.reject].group1) | set(tkd[tkd.reject].group2)))
print("by lab mean:", M1.groupby("lab_number").n_trials.mean().round(0).to_dict())
print("expected 719 +- 71.9, s.d. 223 +- 22.3, ANOVA p < 1e-6, significant pairs all involving one lab")
EOF
. work/bin/activate && python run_dev.py 2>&1 | sed -n '/claim:early/,$p' | tail -150; date -u
```

```
----- [code claim:early-sessions-predict-slow-learners]
mice with five first-day performances: 84 of 84
quartiles features           labels  recall_bottom  overall  precision_bottom  top_as_bottom  base_rate
   days_A  a diffs A four quartiles          0.333    0.333             0.304          0.095       0.25
   days_A  a diffs B bottom vs rest          0.238      NaN             0.385          0.048       0.25
   days_A  b perfs A four quartiles          0.429    0.440             0.429          0.048       0.25
   days_A  b perfs B bottom vs rest          0.238      NaN             0.556          0.000       0.25
 trials_A  a diffs A four quartiles          0.429    0.298             0.300          0.190       0.25
 trials_A  a diffs B bottom vs rest          0.143      NaN             0.273          0.048       0.25
 trials_A  b perfs A four quartiles          0.476    0.429             0.357          0.095       0.25
 trials_A  b perfs B bottom vs rest          0.190      NaN             0.333          0.095       0.25
expected accuracy 0.53 +- 0.053 (chance 0.25), top quartile classified bottom 0.07 +- 0.007

range over the five seeds:
                                    recall_bottom        overall        precision_bottom        top_as_bottom       
                                              min    max     min    max              min    max           min    max
quartiles features labels                                                                                           
days_A    a diffs  A four quartiles         0.286  0.381   0.310  0.357            0.261  0.381         0.000  0.190
                   B bottom vs rest         0.238  0.286     NaN    NaN            0.357  0.400         0.000  0.048
          b perfs  A four quartiles         0.429  0.524   0.405  0.476            0.357  0.500         0.000  0.095
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nb_src.py').read()
rep=[
('''pred = cross_val_predict(RandomForestClassifier(random_state=seed, n_jobs=4), X, y, cv=LeaveOneOut())''',
 '''pred = cross_val_predict(RandomForestClassifier(random_state=seed), X, y, cv=LeaveOneOut(), n_jobs=4)'''),
('''# (claims header). All mice whose P1 is found in the dataset are used (115), complete history or
# not; for a mouse whose history is cut, the P1 found is the first session in the dataset that meets
# the criteria (assumption; the complete-history mice alone are shown as a variant).''',
'''# (claims header). The mice are those with a complete history whose P1 is found: only for them is
# the session found the first that meets the criteria (assumption). For a mouse whose history is
# cut, the session found is the first in the dataset that meets them, which may come after its real
# P1; all mice with a P1 in the dataset are shown as a variant.'''),
('''M1 = M1[M1.reaction_time.notna()]
M1c = M1[M1.subject_id.isin(complete)]
print("mice per lab:", M1.groupby("lab_number").size().to_dict(), "; complete-history only:", M1c.groupby("lab_number").size().to_dict())
print(M1.describe().round(2).to_string())''',
'''M1 = M1[M1.reaction_time.notna()]
print("mice with P1 and no basic-task session in S1 (their P1 falls in the full task, history cut):",
      ST.p1_session.notna().sum() - M1.subject_id.nunique())
M1v = M1.copy()                          # variant: all mice with a P1 in the dataset
M1 = M1[M1.subject_id.isin(complete)]    # main: complete-history mice
print("mice per lab, main:", M1.groupby("lab_number").size().to_dict(), "; variant (all):", M1v.groupby("lab_number").size().to_dict())
print(M1.describe().round(2).to_string())'''),
]
for a,b in rep:
    assert a in s, a[:50]; s=s.replace(a,b)
s=s.replace('[("all P1 mice", M1), ("complete history", M1c)]','[("complete history (main)", M1), ("all P1 mice (variant)", M1v)]')
s=s.replace('''print("complete history: median %.1f, s.d. %.1f" % (M1c.reaction_time.median(), M1c.reaction_time.std()))''','''print("variant, all P1 mice: median %.1f, s.d. %.1f, n = %d" % (M1v.reaction_time.median(), M1v.reaction_time.std(), len(M1v)))''')
open('nb_src.py','w').write(s)
EOF
grep -n "M1c" nb_src.py; date -u
```

```
Sat Dec 12 01:39:15 UTC 2026
Shell cwd was reset to
```

**Agent**

Writing the remaining analyses: classifiers, choice consistency, the full task, the choice model and session ends.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nb_src.py').read()
old='''print("expected 719 +- 71.9, s.d. 223 +- 22.3, ANOVA p < 1e-6, significant pairs all involving one lab")'''
new='''print("variant, all P1 mice: mean %.1f, s.d. %.1f, ANOVA p = %.3g (n = %d)" % (M1v.n_trials.mean(), M1v.n_trials.std(),
      ss.f_oneway(*[gg.n_trials.values for _, gg in M1v.groupby("lab_number")]).pvalue, len(M1v)))
print("expected 719 +- 71.9, s.d. 223 +- 22.3, ANOVA p < 1e-6, significant pairs all involving one lab")'''
s=s.replace(old,new)
open('nb_src.py','w').write(s)
EOF
cat >> nb_src.py <<'EOF'

# %% md
# ## The other selections
#
# S2 (full task at P2), the looser criterion of Figure 3, figure supplement 4, and the first full
# task sessions of Figure 3, figure supplement 5, all on complete-history mice (as for S1). They are
# built here because the classifier's subsample size depends on all of them (claims header, "Lab
# classifier").

# %% code
STc = ST[ST.complete]
# S2: the full task (biased protocol) sessions of the P2 day and the two training days before it
S2_dates = ib.days_before(days, STc.set_index("subject_id").p2_date)
S2 = ib.select_trials(t, S2_dates, task="biased")
print("S2: mice", S2.subject_id.nunique(), "sessions", S2.session_id.nunique())


def block_fits(trials):
    rows = []
    for sid, g in trials.groupby("subject_id"):
        r = dict(subject_id=sid)
        for pl, name in [(0.8, "80:20"), (0.2, "20:80"), (0.5, "50:50")]:
            f = ib.fit_frame(g[g.prob_left == pl])
            for k, v in f.items():
                r[f"{k}_{name}"] = v
        r["perf100"] = g[g.abs_contrast == 100].correct.mean() * 100
        r["perf_easy"] = g[g.abs_contrast >= 50].correct.mean() * 100
        rows.append(r)
    m = pd.DataFrame(rows)
    m["lab_number"] = m.subject_id.map(sid_info.lab_number)
    return m


M2 = block_fits(S2)

# looser criterion (code query_session_around_performance): the first three consecutive basic
# sessions, among those with five or more signed contrasts, each above 80% correct on easy trials
nsc = t.groupby("session_id").signed_contrast.nunique()
bs = summ[(summ.task == "training") & summ.session_id.map(nsc).ge(5)].sort_values("startdt")
loose = {}
for sid, g in bs.groupby("subject_id"):
    ok = (g.perf_easy > 80).to_numpy()
    for i in range(len(ok) - 2):
        if ok[i:i + 3].all():
            loose[sid] = list(g.session_id.iloc[i:i + 3])
            break
print("looser criterion: mice", len(loose), "(complete history:", len(set(loose) & complete), ")")
S4 = t[t.session_id.isin([x for sid, v in loose.items() if sid in complete for x in v])]
M4 = per_mouse_measures(S4, summ)

# first full-task sessions (P1b): the first biased-protocol session on or after P1; the first three
# biased sessions from it
p1b = {}
first3 = {}
for _, r in STc[STc.p1_session.notna()].iterrows():
    g = summ[(summ.subject_id == r.subject_id) & (summ.task == "biased") & (summ.date >= r.p1_date)].sort_values("startdt")
    if len(g):
        p1b[r.subject_id] = g.date.iloc[0]
        first3[r.subject_id] = list(g.session_id.iloc[:3])
S5 = t[t.session_id.isin([x for v in first3.values() for x in v])]
M5 = block_fits(S5)
print("first full sessions: mice", len(first3), "; with three biased sessions:", sum(len(v) == 3 for v in first3.values()))

lab_counts = {
    "S1 (fig3f)": M1.groupby("lab_number").size(),
    "looser (fig3s4)": M4.groupby("lab_number").size(),
    "first full (fig3s5)": M5.groupby("lab_number").size(),
    "S2 (fig4j)": M2.groupby("lab_number").size(),
}
print(pd.DataFrame(lab_counts).to_string())
lowest = int(min(v.min() for v in lab_counts.values()))
N_MICE = min(8, lowest)
print("lowest lab count over the datasets classified:", lowest, "-> subsample size", N_MICE, "(Methods rule); the code's 8 is a variant where every lab has 8")
ITER = 2000


def classify_claim(claim, X, labs, name="gnb", n_mice=N_MICE, confusion=False):
    """Run the lab classifier under the claim's seed and four more; the decision uses the claim's seed."""
    seed = seed_of(claim)
    out = {}
    for off in [0, 1000, 2000, 3000, 4000]:
        r = ib.lab_classifier(X, labs, n_mice, ITER, seed + off, name, with_confusion=confusion and off == 0)
        out[off] = r
    acc, null = out[0][0], out[0][1]
    print(f"{claim}: n_mice per lab {n_mice}, {ITER} subsamples; accuracy mean {acc.mean():.3f} +- {acc.std():.3f} (s.d.), "
          f"2.5th pct {np.percentile(acc, 2.5):.3f}; null mean {null.mean():.3f}; above chance: {np.percentile(acc, 2.5) > null.mean()}")
    print("   over five seeds: accuracy mean %.3f to %.3f; 2.5th pct %.3f to %.3f; null mean %.3f to %.3f; above chance %s" % (
        min(v[0].mean() for v in out.values()), max(v[0].mean() for v in out.values()),
        min(np.percentile(v[0], 2.5) for v in out.values()), max(np.percentile(v[0], 2.5) for v in out.values()),
        min(v[1].mean() for v in out.values()), max(v[1].mean() for v in out.values()),
        sorted({bool(np.percentile(v[0], 2.5) > v[1].mean()) for v in out.values()})))
    return out

# %% code claim:fig3f-classifier-chance-basic
F1 = ["perf_easy", "threshold", "bias"]
C1 = classify_claim("fig3f-classifier-chance-basic", M1[F1].values, M1.lab_number.values)
big = M1.groupby("lab_number").filter(lambda g: len(g) >= 8)
print("variant, the code's 8 mice per lab: labs with 8 or more mice:", big.lab_number.nunique(), "of 7, so the code's design cannot be run on all seven labs")
print("expected accuracy 0.12 +- 0.051, chance 0.11 +- 0.011; reproduced when not above chance")

# %% code claim:lab-link
inst = ses.groupby("lab").institution.unique().apply(list)
print(inst.to_string())
paper_labs = {"Lab 1": "University College London", "Lab 2": "Champalimaud Centre for the Unknown",
              "Lab 3": "Cold Spring Harbor Laboratory", "Lab 4": "New York University / Center for Neural Science",
              "Lab 5": "Princeton", "Lab 6": "Sainsbury Wellcome Centre", "Lab 7": "University of California Berkeley"}
m = ses.groupby("institution").lab_number.unique().apply(list)
print("\ninstitution -> code lab number:", m.to_dict())
print("institutions:", ses.institution.nunique(), "; one to one with the seven labs:", all(len(v) == 1 for v in m) and len(m) == 7 and ses.groupby("lab_number").institution.nunique().eq(1).all())
print("\nmedian start hour (as stored) by lab number and time zone:", ses.groupby("lab_number").hour.median().to_dict(), ib.TIME_ZONE)
print("difference of median start hour, New York labs minus Europe labs: %.1f h (a UTC clock would give about +5)" % (
    ses[ses.lab_number.isin(["Lab 3", "Lab 4", "Lab 5"])].hour.median() - ses[ses.lab_number.isin(["Lab 1", "Lab 2", "Lab 6"])].hour.median()))

# %% code claim:fig3f-positive-control
Xc = np.c_[M1[F1].values, M1.lab_number.map(ib.TIME_ZONE).values]
Cc = classify_claim("fig3f-positive-control", Xc, M1.lab_number.values, confusion=True)
acc = Cc[0][0]
print("0.001th percentile of control accuracies %.3f (variant sig_control) against null mean %.3f" % (np.percentile(acc, 0.1), Cc[0][1].mean()))
conf = Cc[0][2]
print((conf * 100).round(1).to_string())
tz = pd.Series(ib.TIME_ZONE)
same = np.array([[tz[a] == tz[b] and a != b for b in conf.columns] for a in conf.index])
other = np.array([[tz[a] != tz[b] for b in conf.columns] for a in conf.index])
print("mean off-diagonal confusion within a time zone %.3f, across time zones %.3f" % (conf.values[same].mean(), conf.values[other].mean()))

# %% md
# ## fig3s3-other-classifiers
#
# Blocked, `too_large`. Timed on this runner while preparing (not run here): one subsample of the
# lab classifier with leave-one-out takes about 1.1 s with Logistic Regression and 9.6 s with
# Random Forest (100 trees), so the paper's 2000 subsamples under the five seeds the protocol asks
# for take about 3 hours and 27 hours. The notebook limit is sixty minutes.

# %% md
# ## Choice consistency within and across labs (Figure 3, figure supplement 1)

# %% code
def consistency_p(frac, labs, rng, n_shuffle=10000):
    """frac: mice x conditions. Per lab, variance across mice per condition, its mean over
    conditions, inverse; mean over labs. p = fraction of label shuffles at or above the data."""
    frac = np.asarray(frac, float)
    labs = np.asarray(labs)
    u = np.unique(labs)

    def stat(lb):
        return np.mean([1 / np.nanmean(np.nanvar(frac[lb == l], axis=0)) for l in u])
    obs = stat(labs)
    null = np.array([stat(rng.permutation(labs)) for _ in range(n_shuffle)])
    return obs, null, np.mean(null >= obs)


def frac_right(trials, by):
    x = trials[trials.abs_contrast != 50]
    return x.groupby(["subject_id"] + by).right.mean().unstack(by)

# %% code claim:fig3s1a-choice-consistency-basic
seed = seed_of("fig3s1a-choice-consistency-basic")
fr = frac_right(S1[S1.subject_id.isin(M1.subject_id)], ["signed_contrast"])
labs1 = fr.index.map(sid_info.lab_number)
res = [consistency_p(fr.values, labs1, np.random.default_rng(seed + o)) for o in [0, 1000, 2000, 3000, 4000]]
print("S1, mice %d, contrasts %s: consistency %.2f, null mean %.2f, p = %.4f; p over five seeds %.4f to %.4f"
      % (len(fr), list(fr.columns), res[0][0], res[0][1].mean(), res[0][2], min(r[2] for r in res), max(r[2] for r in res)))
after = {sid: ib.days_before(days, pd.Series({sid: d}), n_before=0)[sid] for sid, d in STc.set_index("subject_id").p1_date.dropna().items()}
after = {}
for sid, d0 in STc.set_index("subject_id").p1_date.dropna().items():
    dd = days[days.subject_id == sid]
    k = dd.training_day[dd.date == d0].iloc[0]
    after[sid] = set(dd.date[(dd.training_day >= k) & (dd.training_day <= k + 2)])
Sv = ib.select_trials(t, after, task="training")
frv = frac_right(Sv, ["signed_contrast"])
r = consistency_p(frv.values, frv.index.map(sid_info.lab_number), np.random.default_rng(seed))
print("variant, P1 day and the two days after (code): mice %d, p = %.4f" % (len(frv), r[2]))
print("expected p >= 0.05 (paper 0.73)")

# %% code claim:fig3s1bc-choice-consistency-full
seed = seed_of("fig3s1bc-choice-consistency-full")
S2b = S2[S2.prob_left.isin([0.2, 0.8])]
frb = frac_right(S2b, ["prob_left", "signed_contrast"])
labs2 = frb.index.map(sid_info.lab_number)
rb = [consistency_p(frb.values, labs2, np.random.default_rng(seed + o)) for o in [0, 1000, 2000, 3000, 4000]]
shift = frac_right(S2b[S2b.prob_left == 0.2], ["signed_contrast"]) - frac_right(S2b[S2b.prob_left == 0.8], ["signed_contrast"])
rc = [consistency_p(shift.values, shift.index.map(sid_info.lab_number), np.random.default_rng(seed + 1 + o)) for o in [0, 1000, 2000, 3000, 4000]]
print("(b) choices by contrast and block: mice %d, p = %.4f (five seeds %.4f to %.4f)" % (len(frb), rb[0][2], min(x[2] for x in rb), max(x[2] for x in rb)))
print("(c) bias shift by contrast: mice %d, p = %.4f (five seeds %.4f to %.4f)" % (len(shift), rc[0][2], min(x[2] for x in rc), max(x[2] for x in rc)))
print("expected both p >= 0.05 (paper 0.25 and 0.31)")

# %% md
# ## Looser proficiency criterion (Figure 3, figure supplement 4)

# %% code claim:fig3s4-looser-criterion
M4 = M4[M4.reaction_time.notna()]
print("mice meeting the looser criterion: complete history %d, all mice %d (expected 150 +- 15)" % (len(M4), len(loose)))
print("by lab:", M4.groupby("lab_number").size().to_dict())
r4 = lab_tests(M4, VARS6, named="kruskal")
print(r4.round(4).to_string(index=False))
print("variant, the code's switch:")
print(lab_tests(M4, VARS6).round(4).to_string(index=False))
C4 = classify_claim("fig3s4-looser-criterion", M4[F1].values, M4.lab_number.values)
print("reproduced when trials per session has corrected p < 0.05, the other five >= 0.05, and the classifier is not above chance")

# %% md
# ## First sessions of the full task (Figure 3, figure supplement 5)

# %% code claim:fig3s5-first-full-sessions
V7 = ["bias_20:80", "bias_50:50", "bias_80:20", "threshold_20:80", "threshold_50:50", "threshold_80:20", "perf100"]
print("mice:", len(M5), "by lab:", M5.groupby("lab_number").size().to_dict())
print(M5[V7].describe().round(2).to_string())
r5 = lab_tests(M5, V7, named="kruskal")
from statsmodels.stats.multitest import multipletests
r5["p_holm_sidak"] = multipletests(r5.p.values)[1]
print(r5.drop(columns="p_fdr").round(4).to_string(index=False))
print("variant, performance on easy trials (code correct_easy): Kruskal-Wallis p = %.4f" % ib.lab_test(M5, "perf_easy", "kruskal")[1])
M5c = M5.dropna(subset=V7)
print("mice with all seven values:", len(M5c), "of", len(M5))
lowest5 = M5c.groupby("lab_number").size().min()
C5 = classify_claim("fig3s5-first-full-sessions", M5c[V7].values, M5c.lab_number.values, n_mice=min(N_MICE, lowest5))
print("expected all seven p >= 0.05 and the classifier not above chance")

# %% code claim:fig3s5a-prior-used-from-first-sessions
x = M5.dropna(subset=["bias_80:20", "bias_20:80"])
dlt = x["bias_80:20"] - x["bias_20:80"]
w = ss.wilcoxon(x["bias_80:20"], x["bias_20:80"])
print("first three full-task sessions: n = %d, median bias 80:20 %.2f, 20:80 %.2f; median paired difference %.2f; Wilcoxon p = %.3g; %d of %d mice positive"
      % (len(x), x["bias_80:20"].median(), x["bias_20:80"].median(), dlt.median(), w.pvalue, (dlt > 0).sum(), len(dlt)))
print("variant: median difference against the full-task proficiency threshold of 5: %.2f > 5: %s" % (dlt.median(), dlt.median() > 5))
EOF
echo
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nb_src.py').read()
old='''after = {sid: ib.days_before(days, pd.Series({sid: d}), n_before=0)[sid] for sid, d in STc.set_index("subject_id").p1_date.dropna().items()}
'''
assert old in s; s=s.replace(old,'')
open('nb_src.py','w').write(s)
EOF
cat >> nb_src.py <<'EOF'

# %% md
# ## Full task (Figure 4)

# %% code claim:full-task-training-time
T2 = time_to(STc, "p2")
print("mice reaching P2 (complete history):", len(T2))
print("days: mean %.2f, s.d. %.2f, min %d, max %d" % (T2.days_A.mean(), T2.days_A.std(), T2.days_A.min(), T2.days_A.max()))
print("trials: mean %.0f, s.d. %.0f, min %d, max %d" % (T2.trials_A.mean(), T2.trials_A.std(), T2.trials_A.min(), T2.trials_A.max()))
print("expected days 31.5 +- 3.15 (s.d. 16.1 +- 1.61, min 8 +- 0.8, max 81 +- 8.1); trials 20494 +- 2049 (s.d. 10980 +- 1098, min 4691 +- 469, max 61316 +- 6132)")
print("all mice with P2 in the dataset (variant): %d" % ST.p2_session.notna().sum())

# %% code claim:fig4cd-biasshift-largest-at-zero
grid = np.array([-100, -25, -12.5, -6.25, 0, 6.25, 12.5, 25, 100])
sh = []
for _, r in M2.iterrows():
    p20 = ib.erf_psycho_2gammas([r["bias_20:80"], r["threshold_20:80"], r["lapse_low_20:80"], r["lapse_high_20:80"]], grid)
    p80 = ib.erf_psycho_2gammas([r["bias_80:20"], r["threshold_80:20"], r["lapse_low_80:20"], r["lapse_high_80:20"]], grid)
    sh.append((p20 - p80) * 100)
SH = pd.DataFrame(sh, columns=grid, index=M2.subject_id)
SH["lab_number"] = M2.lab_number.values
print("mice:", len(SH))
print("mean shift over mice by contrast:", SH[grid].mean().round(2).to_dict())
lm = SH.groupby("lab_number")[grid].mean()
print(lm.round(1).to_string())
print("lab mean highest at 0%% in %d of %d labs" % ((lm.idxmax(axis=1) == 0).sum(), len(lm)))
print("expected mean shift at 0%%: 28.5 +- 2.85; highest at 0%% in every lab")

# %% code claim:fig4de-biasshift-no-lab-difference
import statsmodels.formula.api as smf
import statsmodels.api as sm
d0 = pd.DataFrame({"shift": SH[0].values, "lab": SH.lab_number.values})
a = sm.stats.anova_lm(smf.ols("shift ~ C(lab)", d0).fit(), typ=2)
print(a.to_string())
print("expected p >= 0.05 (paper F(6) = 1.345, p = 0.2455)")

# %% code claim:fig4f-threshold-unchanged-by-block
x = M2.dropna(subset=["threshold_80:20", "threshold_20:80"])
w = ss.wilcoxon(x["threshold_80:20"], x["threshold_20:80"])
print("n = %d; median threshold 80:20 %.2f, 20:80 %.2f; median paired difference %.2f; Wilcoxon p = %.3g"
      % (len(x), x["threshold_80:20"].median(), x["threshold_20:80"].median(), (x["threshold_80:20"] - x["threshold_20:80"]).median(), w.pvalue))
print("expected p >= 0.05 (paper 0.85)")

# %% code claim:fig4gh-lapses-change-with-block
for lapse, name, hi in [("lapse_low", "left lapse (gamma)", "20:80"), ("lapse_high", "right lapse (lambda)", "80:20")]:
    lo = "80:20" if hi == "20:80" else "20:80"
    d = x[f"{lapse}_{hi}"] - x[f"{lapse}_{lo}"]
    w = ss.wilcoxon(x[f"{lapse}_{hi}"], x[f"{lapse}_{lo}"])
    print(f"{name}: median {hi} {x[f'{lapse}_{hi}'].median():.3f}, {lo} {x[f'{lapse}_{lo}'].median():.3f}; median of {hi} minus {lo} {d.median():.3f}; "
          f"{(d > 0).sum()} of {len(d)} positive; Wilcoxon p = {w.pvalue:.3g}")
print("expected left lapse higher in 20:80 with p < 1e-6, right lapse higher in 80:20 with p < 1e-7")

# %% code claim:fig4i-bias-shifts-with-block
d = x["bias_20:80"] - x["bias_80:20"]
w = ss.wilcoxon(x["bias_20:80"], x["bias_80:20"])
print("median bias 20:80 %.2f, 80:20 %.2f; median of 20:80 minus 80:20 %.2f; %d of %d negative; Wilcoxon p = %.3g"
      % (x["bias_20:80"].median(), x["bias_80:20"].median(), d.median(), (d < 0).sum(), len(d), w.pvalue))
print("smallest p the test can give with n = %d (all differences one sign): %.3g" % (len(d), ss.wilcoxon(np.arange(1, len(d) + 1)).pvalue))
print("expected bias lower in 20:80, p < 1e-16")

# %% code claim:fig4fi-no-lab-difference
V8 = [f"{p}_{b}" for b in ["80:20", "20:80"] for p in ["threshold", "lapse_low", "lapse_high", "bias"]]
r8 = lab_tests(M2, V8)
print(r8.round(4).to_string(index=False))
print("by lab, means:\n", M2.groupby("lab_number")[V8].mean().round(2).to_string())
print("expected all eight corrected p >= 0.05")

# %% code claim:fig4j-classifier-chance-full
M2c = M2.dropna(subset=V8)
print("mice with all eight values:", len(M2c), "by lab:", M2c.groupby("lab_number").size().to_dict())
C8 = classify_claim("fig4j-classifier-chance-full", M2c[V8].values, M2c.lab_number.values)
print("reproduced when not above chance")
EOF
echo
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat >> nb_src.py <<'EOF'

# %% md
# ## Probabilistic choice model (Figure 5)
#
# Sessions per the claim: (code) training days P1b-2 to P1b+3, split into basic and full by
# protocol; (b) the last three basic sessions before P1b and the first three full sessions. 50%
# contrast: (a) the Methods' model with W50 where a mouse saw 50% trials, (b) the code's model,
# 50% trials dropped for every mouse.

# %% code
import statsmodels.discrete.discrete_model as dm


def glm_design(trials, drop50):
    """Regressors (Methods, equations 2-4): signed indicator per nonzero contrast, previous choice
    split by its outcome (r, u), the block (+1 20:80, -1 80:20, 0 50:50) and a constant."""
    rows = []
    for sid, g in trials.groupby("session_id", sort=False):
        g = g.sort_values("start_time")
        prev_choice = np.r_[np.nan, np.where(g.choice.values == 0, 0, np.where(g.choice.values == -1, 1, -1))[:-1]]
        prev_rew = np.r_[np.nan, (g.feedbackType.values == 1)[:-1]]
        d = pd.DataFrame({"y": g.right.values, "sc": g.signed_contrast.values, "pl": g.prob_left.values,
                          "r": prev_choice * (prev_rew == 1), "u": prev_choice * (prev_rew == 0)})
        rows.append(d.iloc[1:])
    d = pd.concat(rows)
    d = d[d.y.notna()]
    if drop50:
        d = d[d.sc.abs() != 50]
    X = pd.DataFrame(index=d.index)
    for c in [6.25, 12.5, 25, 50, 100]:
        if (d.sc.abs() == c).any():
            X[f"c{c:g}"] = np.where(d.sc == c, 1, np.where(d.sc == -c, -1, 0))
    X["rewarded"] = d.r.values
    X["unrewarded"] = d.u.values
    if (d.pl != 0.5).any():
        X["block"] = np.where(d.pl == 0.2, 1, np.where(d.pl == 0.8, -1, 0))
    X["bias"] = 1.0
    return X.reset_index(drop=True), d.y.values


def glm_fit(X, y):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return dm.Logit(y, X).fit_regularized(disp=0)


GLM_SETS = {}
for sid in sorted(set(p1b) & set(STc.subject_id)):
    dd = days[days.subject_id == sid]
    k = dd.training_day[dd.date == p1b[sid]].iloc[0]
    win = set(dd.date[(dd.training_day >= k - 2) & (dd.training_day <= k + 3)])
    s_m = summ[summ.subject_id == sid].sort_values("startdt")
    code_b = list(s_m[s_m.date.isin(win) & (s_m.task == "training")].session_id)
    code_f = list(s_m[s_m.date.isin(win) & (s_m.task == "biased")].session_id)
    meth_b = list(s_m[(s_m.date < p1b[sid]) & (s_m.task == "training")].session_id[-3:])
    meth_f = first3[sid]
    GLM_SETS[sid] = {"code": (code_b, code_f), "b": (meth_b, meth_f)}

tg = t.set_index("session_id")
W = []
for sid, sets in GLM_SETS.items():
    for sname, (bs_, fs_) in sets.items():
        for task, ids in [("basic", bs_), ("full", fs_)]:
            if not ids:
                continue
            for c50 in ["a", "b"]:
                X, y = glm_design(tg.loc[ids].reset_index(), drop50=(c50 == "b"))
                if len(y) < 50 or len(np.unique(y)) < 2:
                    continue
                res = glm_fit(X, y)
                W.append(dict(subject_id=sid, sessions=sname, task=task, c50=c50, n=len(y),
                              cond=np.linalg.cond(X.values), **res.params.to_dict(),
                              pseudo_r2=1 - res.model.loglike(res.params) / res.model.loglike(np.r_[np.zeros(X.shape[1] - 1), np.log(y.mean() / (1 - y.mean()))])))
W = pd.DataFrame(W)
W["lab_number"] = W.subject_id.map(sid_info.lab_number)
print("fits:", len(W), "; mice:", W.subject_id.nunique())
print(W.groupby(["sessions", "c50", "task"]).size().unstack().to_string())

# %% code claim:fig5cf-glm-weights
cols = ["c6.25", "c12.5", "c25", "c50", "c100", "rewarded", "unrewarded", "block", "bias", "cond"]
mean_w = W.groupby(["sessions", "c50", "task"])[cols].mean()
print(mean_w.round(3).to_string())
print("\nweights beyond 3 at 100%:", (mean_w["c100"] > 3).to_dict())
mono = mean_w[["c6.25", "c12.5", "c25", "c100"]].apply(lambda r: bool(np.all(np.diff(r.values) > 0)), axis=1)
print("visual weights increase with contrast (6.25 < 12.5 < 25 < 100):", mono.to_dict())
print("expected rewarded basic 0.19 +- 0.019, full 0.42 +- 0.042; unrewarded basic 0.33 +- 0.033, full 0.46 +- 0.046; 100% weight > 3")

# %% code claim:fig5dg-history-weights-higher-full
for (sname, c50), g in W.groupby(["sessions", "c50"]):
    p = g.pivot(index="subject_id", columns="task", values=["rewarded", "unrewarded"]).dropna()
    for v in ["rewarded", "unrewarded"]:
        tt_ = ss.ttest_rel(p[(v, "full")], p[(v, "basic")])
        print(f"sessions {sname}, 50% {c50}: {v}: n = {len(p)}, full minus basic mean {(p[(v, 'full')] - p[(v, 'basic')]).mean():.3f}, t({len(p) - 1}) = {tt_.statistic:.2f}, p = {tt_.pvalue:.3g}")
print("expected both t positive with p < 0.05 (paper t(125) = 10.7 and 4.8)")

# %% code claim:fig5s2-glm-accuracy
from sklearn.model_selection import KFold
SEED5 = seed_of("fig5s2-glm-accuracy")


def cv_accuracy(X, y, seed):
    acc1, acc2 = [], []
    for tr_i, te_i in KFold(5, shuffle=True, random_state=seed % (2 ** 32)).split(X):
        res = glm_fit(X.iloc[tr_i], y[tr_i])
        p = res.predict(X.iloc[te_i])
        pc = np.where(y[te_i] == 1, p, 1 - p)
        acc1.append(np.mean(pc > 0.5))
        acc2.append(np.mean(pc))
    return np.mean(acc1), np.mean(acc2)


A = []
for sid, sets in GLM_SETS.items():
    for sname, (bs_, fs_) in sets.items():
        for task, ids in [("basic", bs_), ("full", fs_)]:
            if not ids:
                continue
            X, y = glm_design(tg.loc[ids].reset_index(), drop50=True)
            if len(y) < 50:
                continue
            for off in [0, 1000, 2000, 3000, 4000]:
                a1, a2 = cv_accuracy(X, y, SEED5 + off)
                A.append(dict(subject_id=sid, sessions=sname, task=task, seed=off, acc1=a1 * 100, acc2=a2 * 100))
A = pd.DataFrame(A)
A["lab_number"] = A.subject_id.map(sid_info.lab_number)
summary = A[A.seed == 0].groupby(["sessions", "task"])[["acc1", "acc2"]].agg(["mean", "std"]).round(2)
print(summary.to_string())
print("over five seeds, mean accuracy range:")
print(A.groupby(["sessions", "task", "seed"])[["acc1", "acc2"]].mean().groupby(["sessions", "task"]).agg(["min", "max"]).round(2).to_string())
print("mean condition number (50% dropped, code model):", W[W.c50 == "b"].groupby(["sessions", "task"]).cond.mean().round(2).to_dict())
print("expected accuracy basic 81.03 +- 8.1, full 82.1 +- 8.2; condition number basic 2.4 +- 0.24, full 3.2 +- 0.32")

# %% code claim:fig5s2-weights-similar-across-labs
for sname in ["code", "b"]:
    rows = []
    for task in ["basic", "full"]:
        g = W[(W.sessions == sname) & (W.c50 == "b") & (W.task == task)].merge(
            A[(A.seed == 0) & (A.sessions == sname) & (A.task == task)][["subject_id", "acc2"]], on="subject_id")
        for v in ["c6.25", "c12.5", "c25", "c100", "rewarded", "unrewarded", "bias"] + (["block"] if task == "full" else []) + ["pseudo_r2", "acc2"]:
            test, p = ib.lab_test(g, v)
            rows.append(dict(task=task, variable=v, test=test, p=p))
    r = pd.DataFrame(rows)
    print(f"sessions {sname}: tests with p < 0.05: {(r.p < 0.05).sum()} of {len(r)}")
    print(r.round(4).to_string(index=False))
EOF
cat >> nb_src.py <<'EOF'

# %% md
# ## History strategy (Figure 5, figure supplement 1)

# %% code
def history_shifts(trials, by_contrast=False):
    """Per mouse and task: rightward % at 0% from psychometric fits after a right minus after a left
    previous choice, by previous outcome; the same with the next trial; corrected = history minus
    next (code suppfig_history_strategy.py)."""
    x = []
    for sid, g in trials.groupby("session_id", sort=False):
        g = g.sort_values("start_time").copy()
        for k, sh_ in [("prev", 1), ("next", -1)]:
            g[f"{k}_choice"] = g.choice.shift(sh_)
            g[f"{k}_rew"] = g.feedbackType.shift(sh_)
            g[f"{k}_c"] = g.abs_contrast.shift(sh_)
        x.append(g)
    x = pd.concat(x)
    keep = x.groupby("signed_contrast").size()
    x = x[x.signed_contrast.isin(keep[keep >= 100].index)]
    rows = []
    groups = [None] if not by_contrast else sorted(x.abs_contrast.unique())
    for (sid, task), g in x.groupby(["subject_id", "task"]):
        for c in groups:
            r = dict(subject_id=sid, task=task, prev_contrast=c)
            for k in ["prev", "next"]:
                for rew, rn in [(1, "rew"), (-1, "err")]:
                    vals = {}
                    for ch, cn in [(-1, "R"), (1, "L")]:
                        sel = g[(g[f"{k}_choice"] == ch) & (g[f"{k}_rew"] == rew)]
                        if c is not None:
                            sel = sel[sel[f"{k}_c"] == c]
                        if len(sel) > 50:
                            f = ib.psych_fit(sel.signed_contrast, sel.right)
                            vals[cn] = ib.erf_psycho_2gammas(f, 0.0) * 100
                    r[f"{k}_{rn}"] = vals["R"] - vals["L"] if len(vals) == 2 else np.nan
            r["corr_rew"] = r["prev_rew"] - r["next_rew"]
            r["corr_err"] = r["prev_err"] - r["next_err"]
            rows.append(r)
    return pd.DataFrame(rows)


ids_h = [x for v in GLM_SETS.values() for x in v["code"][0] + v["code"][1]]
SH5 = t[t.session_id.isin(ids_h)].copy()
SH5["task"] = SH5.task.map({"training": "basic", "biased": "full"})
HS = history_shifts(SH5)
print("mice x task:", HS.groupby("task").size().to_dict())

# %% code claim:fig5s1b-win-stay-lose-switch
for task, g in HS.groupby("task"):
    g = g.dropna(subset=["corr_rew", "corr_err"])
    print(f"{task}: n = {len(g)}; corrected post-reward shift > 0 in {(g.corr_rew > 0).mean():.2f} (median {g.corr_rew.median():.2f}); "
          f"post-error shift < 0 in {(g.corr_err < 0).mean():.2f} (median {g.corr_err.median():.2f}); both: {((g.corr_rew > 0) & (g.corr_err < 0)).mean():.2f}")
    print(f"      uncorrected: post-reward > 0 in {(g.prev_rew > 0).mean():.2f}, post-error < 0 in {(g.prev_err < 0).mean():.2f}")
print("reproduced when, in each task, more than half the mice have a positive corrected post-reward and a negative corrected post-error shift")

# %% code claim:fig5s1c-updating-by-contrast
HC = history_shifts(SH5, by_contrast=True)
tab = HC.groupby(["task", "prev_contrast"]).corr_rew.agg(["mean", "count"]).round(2)
print(tab.to_string())
for task in ["basic", "full"]:
    m_ = HC[HC.task == task].groupby("prev_contrast").corr_rew.mean()
    low = HC[(HC.task == task) & HC.prev_contrast.isin([0, 6.25])].corr_rew.mean()
    print(f"{task}: mean corrected updating after rewarded 0 and 6.25% {low:.2f}, after 100% {m_.get(100.0, np.nan):.2f}; low > high: {low > m_.get(100.0, np.nan)}")

# %% md
# ## Session ends (Figure 1, figure supplement 2)

# %% code claim:session-end-criteria
se = summ.copy()
se["end_status"] = se.disengaged_triggered.apply(lambda v: v not in (None, False) and not (isinstance(v, float) and np.isnan(v)))
day_dur = se.groupby(["subject_id", "date"]).duration_min.transform("sum")
se["met"] = se.end_status | (day_dur >= 90)
print("sessions:", len(se), "(expected 10903 +- 1090)")
print("SUBJECT_DISENGAGED_TRIGGERED values:", se.disengaged_triggered.astype(str).value_counts().to_dict())
print("sessions with an end status: %d; meeting an end criterion (status or 90 min on the day): %d (expected 5587 +- 559); not: %d"
      % (se.end_status.sum(), se.met.sum(), (~se.met).sum()))
extra = (se.n_trials - se.disengaged_trialnum)[se.end_status & se.disengaged_trialnum.notna()]
print("extra trials after the end-status trial: n = %d, median %.1f, m.a.d. %.1f (expected 19 +- 1.9, 16 +- 1.6); range %d to %d; negative %d"
      % (len(extra), extra.median(), ss.median_abs_deviation(extra), extra.min(), extra.max(), (extra < 0).sum()))
print("variant, end status only, mice of the brainwide project:", int(se[se.subject_projects.str.contains("brainwide")].end_status.sum()))
EOF
. work/bin/activate && date -u && python run_dev.py 2>&1 | sed -n '/other selections\|S2: mice/,$p' | tail -300; date -u
```

```
Sat Dec 12 01:41:31 UTC 2026
S2: mice 61 sessions 185
looser criterion: mice 103 (complete history: 92 )
first full sessions: mice 73 ; with three biased sessions: 72
            S1 (fig3f)  looser (fig3s4)  first full (fig3s5)  S2 (fig4j)
lab_number                                                              
Lab 1               12               12                   12           9
Lab 2               12               13                    7           7
Lab 3               25               29                   25          21
Lab 4                7                7                    6           6
Lab 5                8                8                    7           7
Lab 6               12               16                   11           6
Lab 7                6                7                    5           5
lowest lab count over the datasets classified: 5 -> subsample size 5 (Methods rule); the code's 8 is a variant where every lab has 8
      (31.5 s)
----- [code claim:fig3f-classifier-chance-basic]
fig3f-classifier-chance-basic: n_mice per lab 5, 2000 subsamples; accuracy mean 0.144 +- 0.065 (s.d.), 2.5th pct 0.029; null mean 0.107; above chance: False
   over five seeds: accuracy mean 0.137 to 0.144; 2.5th pct 0.029 to 0.029; null mean 0.106 to 0.108; above chance [False]
variant, the code's 8 mice per lab: labs with 8 or more mice: 5 of 7, so the code's design cannot be run on all seven labs
expected accuracy 0.12 +- 0.051, chance 0.11 +- 0.011; reproduced when not above chance
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nb_src.py').read()
for a,b in [('task=task, c50=c50, n=len(y)','task=task, w50=c50, n=len(y)'),('W.groupby(["sessions", "c50", "task"])','W.groupby(["sessions", "w50", "task"])'),
            ('W.groupby(["sessions", "c50"])','W.groupby(["sessions", "w50"])'),('W[W.c50 == "b"]','W[W.w50 == "b"]'),('(W.c50 == "b")','(W.w50 == "b")'),
            ('for (sname, c50), g in','for (sname, w50), g in'),('50% {c50}:','50% {w50}:')]:
    assert a in s, a; s=s.replace(a,b)
open('nb_src.py','w').write(s)
EOF
. work/bin/activate && python run_dev.py "claim:early" > /dev/null 2>&1; echo
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/    if stop and stop in head: break/    if stop and stop in head: break\n    if any(k and k in head for k in os.environ.get("SKIP", "").split(";")): continue/' run_dev.py && . work/bin/activate && SKIP="claim:early;claim:fig2bc;claim:fig2-abs;claim:fig3s1" python run_dev.py 2>&1 | sed -n '/claim:fig4j/,$p' | tail -150; date -u
```

```
----- [code claim:fig4j-classifier-chance-full]
mice with all eight values: 61 by lab: {'Lab 1': 9, 'Lab 2': 7, 'Lab 3': 21, 'Lab 4': 6, 'Lab 5': 7, 'Lab 6': 6, 'Lab 7': 5}
fig4j-classifier-chance-full: n_mice per lab 5, 2000 subsamples; accuracy mean 0.183 +- 0.049 (s.d.), 2.5th pct 0.086; null mean 0.103; above chance: False
   over five seeds: accuracy mean 0.180 to 0.184; 2.5th pct 0.086 to 0.086; null mean 0.103 to 0.107; above chance [False]
reproduced when not above chance
      (3.3 s)
----- [code]
fits: 580 ; mice: 73
task          basic  full
sessions w50             
b        a       73    73
         b       73    73
code     a       71    73
         b       71    73
      (49.8 s)
----- [code claim:fig5cf-glm-weights]
                    c6.25  c12.5    c25    c50   c100  rewarded  unrewarded  block   bias   cond
sessions w50 task                                                                               
b        a   basic  0.771  1.693  2.442  3.443  3.476     0.204       0.355    NaN -0.091  3.143
             full   0.936  1.868  2.673    NaN  3.833     0.401       0.390  0.268 -0.002  3.136
[... 122 more lines not kept]
```

**Agent**

Nearly every claim has a result now. Checking the remaining Fig. 3 numbers and the sped-up Random Forest cell.

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/se.disengaged_triggered.astype(str).value_counts().to_dict()/se.disengaged_triggered.astype(str).value_counts(dropna=False).to_dict(), "; missing:", int(se.disengaged_triggered.isna().sum())/' nb_src.py && . work/bin/activate && SKIP="claim:fig2bc;claim:fig2-abs" python run_dev.py "other selections" 2>&1 | sed -n '/claim:early/,$p' | grep -v "^ *$" | head -120; date -u
```

```
----- [code claim:early-sessions-predict-slow-learners]
mice with five first-day performances: 84 of 84
quartiles features           labels  recall_bottom  overall  precision_bottom  top_as_bottom  base_rate
   days_A  a diffs A four quartiles          0.333    0.333             0.304          0.095       0.25
   days_A  a diffs B bottom vs rest          0.238      NaN             0.385          0.048       0.25
   days_A  b perfs A four quartiles          0.429    0.440             0.429          0.048       0.25
   days_A  b perfs B bottom vs rest          0.238      NaN             0.556          0.000       0.25
 trials_A  a diffs A four quartiles          0.429    0.298             0.300          0.190       0.25
 trials_A  a diffs B bottom vs rest          0.143      NaN             0.273          0.048       0.25
 trials_A  b perfs A four quartiles          0.476    0.429             0.357          0.095       0.25
 trials_A  b perfs B bottom vs rest          0.190      NaN             0.333          0.095       0.25
expected accuracy 0.53 +- 0.053 (chance 0.25), top quartile classified bottom 0.07 +- 0.007
range over the five seeds:
                                    recall_bottom        overall        precision_bottom        top_as_bottom       
                                              min    max     min    max              min    max           min    max
quartiles features labels                                                                                           
days_A    a diffs  A four quartiles         0.286  0.381   0.310  0.357            0.261  0.381         0.000  0.190
                   B bottom vs rest         0.238  0.286     NaN    NaN            0.357  0.400         0.000  0.048
          b perfs  A four quartiles         0.429  0.524   0.405  0.476            0.357  0.500         0.000  0.095
                   B bottom vs rest         0.190  0.333     NaN    NaN            0.400  0.636         0.000  0.000
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "result\|summary\|conclusion" tools/entry.py | head -30; python tools/entry.py check --help 2>&1 | sed -n '30,80p'
```

```
14:the entry, against the schemas, and applies the conventions that keep a result
36:(docs/protocol.md): the executed notebooks with the conclusions removed (every
37:markdown cell that begins "**Result:" and everything from the "## Summary"
426:            for r in rnd["results"]:
482:# A generator made with no seed, or a draw from numpy's global generator that no cell seeds: the results would differ
499:                            "results must be computed from the data")
623:        if [n["path"] for n in entry["notebooks"]] != [r["notebook"] for r in stamp["results"]]:
625:        for r in stamp["results"]:
638:        for r in stamp["results"]:
658:    results, failed = [], False
675:        results.append({"notebook": name, "ok": ok, "seconds": seconds, "error": error})
679:    (output_dir / "result.json").write_text(json.dumps(
680:        {"entry": entry["name"], "python": python_of(entry_dir), "results": results}, indent=1) + "\n")
681:    if not failed and all((output_dir / r["notebook"]).is_file() for r in results):
684:            "results": [{"notebook": r["notebook"], "ok": True, "seconds": r["seconds"],
685:                         "sha256": file_hash(output_dir / r["notebook"])} for r in results]}, indent=1) + "\n")
691:def strip_conclusions(nb):
692:    """The notebook without the author's conclusions, for a verifier's first round."""
696:        if cell.cell_type == "markdown" and text.startswith("## Summary"):
698:        if cell.cell_type == "markdown" and text.startswith("**Result:"):
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "timeout\|max-minutes\|max_minutes" tools/entry.py | head; grep -n "large literal\|LITERAL\|embed" tools/entry.py | head
```

```
29:that takes longer than --max-minutes fails, even if it ran without error.
561:def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
562:                   max_minutes: float) -> int:
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
615:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
626:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
664:             f"--ExecutePreprocessor.timeout={timeout}", f"--ExecutePreprocessor.kernel_name={kernel}",
671:        if ok and seconds > max_minutes * 60:
22:- no notebook or helper embeds a large literal array or an encoded image, or
71:MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"
76:LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)
497:    if LONG_LITERAL.search(code):
498:        report.error(where, f"contains a literal of more than {MAX_LITERAL_NUMBERS} numbers; "
```

**Agent calls Bash**

```bash
grep -n "add_argument" tools/entry.py; date -u
```

```
735:    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
736:    parser.add_argument("entry", type=Path, nargs="+",
738:    parser.add_argument("--output-dir", type=Path, help="where executed notebooks go")
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
742:    parser.add_argument("--fresh", action="store_true",
744:    parser.add_argument("--python", help="lock: the Python version to lock for (default: the entry's); "
746:    parser.add_argument("--before", type=Path, help="upgrade-python: the executed notebooks to compare with "
Sat Dec 12 02:10:03 UTC 2026
```

**Agent**

All analyses run. Next: the conclusion cells, header and summary, then the full run.

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && SKIP="claim:early;claim:fig2bc;claim:fig2-abs;claim:fig3s1" python run_dev.py "other selections" 2>&1 | sed -n '/claim:fig3s2b/,$p'
```

```
----- [code claim:fig3s2b-trials-per-session]
trials per session: mean 706.9, s.d. 195.7, n = 82
one-way ANOVA F = 5.43, p = 0.000105; FDR-corrected with the six: 0.00258
group1 group2  meandiff  p-adj     lower     upper  reject
 Lab 2  Lab 7 -410.2500 0.0001 -667.4962 -153.0038    True
 Lab 3  Lab 7 -278.1689 0.0097 -512.0603  -44.2775    True
 Lab 4  Lab 7 -384.2460 0.0022 -670.4832  -98.0088    True
 Lab 5  Lab 7 -423.4931 0.0003 -701.3507 -145.6354    True
 Lab 6  Lab 7 -294.1250 0.0148 -551.3712  -36.8788    True
labs in significant pairs: ['Lab 2', 'Lab 3', 'Lab 4', 'Lab 5', 'Lab 6', 'Lab 7']
by lab mean: {'Lab 1': 635.0, 'Lab 2': 823.0, 'Lab 3': 690.0, 'Lab 4': 797.0, 'Lab 5': 836.0, 'Lab 6': 706.0, 'Lab 7': 412.0}
variant, all P1 mice: mean 705.4, s.d. 205.1, ANOVA p = 2.75e-05 (n = 94)
expected 719 +- 71.9, s.d. 223 +- 22.3, ANOVA p < 1e-6, significant pairs all involving one lab
      (0.3 s)
----- [code]
S2: mice 61 sessions 185
looser criterion: mice 103 (complete history: 92 )
first full sessions: mice 73 ; with three biased sessions: 72
            S1 (fig3f)  looser (fig3s4)  first full (fig3s5)  S2 (fig4j)
lab_number                                                              
[... 305 more lines not kept]
```

**Agent**

Writing the conclusions, header and summary.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > conclusions.py <<'EOF'
C = {
"cohort-counts": "**Result: not reproduced.** The dataset holds 178 mice, of which 115 reach basic proficiency (P1) and 79 full proficiency (P2) under the main reading (117 and 79 when only the current session must show 0% and 6.25%; 101 and 79 when 1b replaces 1a from 2019-09-12). All three counts are below the paper's 206, 140 and 98 by more than the tolerance. Only 138 mice start their history at the first training stage. The dataset begins on 2019-06-11, so mice trained earlier are missing or cut (finding-history-truncated).",
"fig2g-days-to-proficiency": "**Result: partially reproduced.** Over the 84 complete-history mice reaching P1, reading B (days before the P1 day) gives a mean of 19.29 days, s.d. 11.95, a minimum of 4 and a maximum of 57. The mean, s.d. and maximum are within tolerance; the minimum (4 against 3 +- 0.3) is not. Under reading A the mean is 20.29, just above the tolerance of 18.4 +- 1.84, and the minimum is 5. The paper has 140 mice.",
"fig2g-days-differ-across-labs": "**Result: partially reproduced.** Days to proficiency differ across the seven labs (Kruskal-Wallis p = 0.01611, the same under both readings), but not at the paper's p < 0.001. The Lab 2 interquartile range is 7.75 days, within 8 +- 0.8; Lab 6's is 8.0 days against 22. The lab groups hold 6 to 26 mice.",
"fig2s1-trials-to-proficiency": "**Result: partially reproduced.** Under reading B the mean is 11410 trials and the s.d. 7941, both within tolerance; the fastest mouse took 1687 trials (expected 1000 +- 100) and the slowest 36855 (expected 43000 +- 4300). The code's 80% measure gives 7338 trials, within 7400 +- 740. Under reading A the mean is 12142, above the tolerance.",
"fig2h-proportion-learned-40-days": "**Result: reproduced.** Over the 138 complete-history mice (84 proficient, 54 censored), the Kaplan-Meier proportion proficient by training day 40 is 0.740, within 0.8 +- 0.08, and it rises to 1.000 by the last day. With mice still in training left out it is 0.805. Under the 1b-from-2019-09-12 variant it is 0.594.",
"fig2bc-threshold-bias-iqr": "**Result: partially reproduced.** At best (median filter, all later days), four of the eight bounds are within tolerance. The threshold range goes from 11.4 to 25.0 in days 1-10 to 11.4 to 23.2 later; the upper bound for days 1-10 is outside tolerance (25.0 against 29 +- 2.9). The bias ranges are wider than the paper's: -10.0 to 6.7 in days 1-10 and -8.6 to 7.6 later. The threshold range after day 10 is narrower than in days 1-10 under all four readings.",
"fig2-abs-bias-threshold-during-training": "**Result: reproduced.** With pooled values and the median filter, the mean absolute bias is 9.51, within 9.8 +- 0.98. The mean threshold after day 10 is 18.52 (days 11-40) or 18.18 (all later days), within 17.8 +- 1.78. The s.d. values are lower than the paper's (7.23 against 12.1 and 8.94 against 11.7); the criterion judges the means only. The signed bias averages -0.54.",
"fig2s2-variability-decreases": "**Result: reproduced.** Under reading 2 (50:50 days only, filtered), mean easy-trial performance goes from 80.89% at day 15 to 85.45% at day 40, and its s.d. across mice from 17.33% to 9.11%. All four values are within tolerance. Day 40 has only 14 mice. Under reading 1 the means are within tolerance but both s.d. values are below it (16.51 and 8.46).",
"early-sessions-predict-slow-learners": "**Result: not reproduced.** Under the claim's seed, no reading gives an accuracy within 0.53 +- 0.053. Recall of the bottom quartile ranges from 0.143 to 0.476 and four-class accuracy from 0.298 to 0.440, against chance of 0.25. The share of top-quartile mice classified as bottom ranges from 0.000 to 0.190. With 21 top-quartile mice that share moves in steps of about 0.048, so it cannot fall within 0.07 +- 0.007. Only one reading under one other seed reaches 0.524. The readings agree that accuracy is not near 53%, so the claim is not methods_underspecified under its criterion. The paper's code for this analysis is not public.",
"fig3c-easy-errors-basic": "**Result: partially reproduced.** Over 82 complete-history mice, the error on easy trials at proficiency is 8.49% +- 3.82%. The s.d. is within tolerance and the mean is just below it (8.55 to 10.45). With all 94 mice whose P1 is in the dataset the mean is 8.37%.",
"fig3de-threshold-bias-basic": "**Result: reproduced.** Over 82 complete-history mice (reading 1), the threshold is 14.05 +- 3.90 and the bias -0.33 +- 8.11; all four values are within tolerance. Over the seven lab means (reading 2) the s.d. values are 1.37 and 1.56, far below the paper's. With all 94 mice the threshold s.d. is 4.25, outside tolerance, so the outcome rests on the complete-history selection.",
"fig3cde-no-lab-difference-medians": "**Result: reproduced.** The FDR-corrected Kruskal-Wallis p values are 0.2004 for easy-trial performance, 0.5273 for threshold and 0.8108 for bias, all at least 0.05. Trials per session and trials per minute do differ across labs (corrected p 0.0026). With all 94 mice the three p values are 0.3017, 0.7420 and 0.8933.",
"fig3cde-no-lab-difference-variances": "**Result: reproduced.** The FDR-corrected Levene p values are 0.2070 for performance, 0.3224 for threshold and 0.2070 for bias, all at least 0.05.",
"fig3s2a-trial-duration": "**Result: partially reproduced.** The median over mice of the per-mouse median trial duration is 419.0 ms, just below the tolerance of 468 +- 46.8; its s.d. is 218.2 ms, within tolerance. The lab difference is weaker than the paper's: Kruskal-Wallis p = 0.0673 uncorrected and 0.1345 after FDR, against the paper's 0.004.",
"fig3s2b-trials-per-session": "**Result: partially reproduced.** Mice performed 706.9 trials per session (within 719 +- 71.9), with an s.d. of 195.7 (just below 223 +- 22.3). The one-way ANOVA gives p = 0.000105, significant but not below 1e-6. Every significant Tukey pair involves Lab 7 (mean 412 trials), as the paper says of one lab.",
"fig3f-classifier-chance-basic": "**Result: reproduced.** With 5 mice per lab (the Methods' rule: the lowest lab count over the datasets classified), Naive Bayes accuracy is 0.144 +- 0.065, within 0.12 +- 0.051. Its 2.5th percentile (0.029) is below the null mean (0.107, within 0.11 +- 0.011), so it is not above chance under all five seeds. The code's 8 mice per lab cannot be run: only 5 of the 7 labs have 8.",
"lab-link": "**Result: reproduced.** The files name seven institutions, and each matches one of the code's seven laboratories, one to one. Two lab names share an institution twice: hoferlab and mrsicflogellab are both SWC, and churchlandlab and zadorlab both CSHL. The session start times do not bear out the time zones: they are each rig's local clock labelled +00:00 (finding-start-time-local), so the median start hour of the New York labs is 1 h earlier than the Europe labs'.",
"fig3f-positive-control": "**Result: reproduced.** With the time zone added, accuracy is 0.409, and its 2.5th percentile (0.257) is above the null mean (0.116) under all five seeds. The 0.001th percentile (0.171) is above it too. Off-diagonal confusion averages 0.344 between labs in the same time zone and 0.000 across time zones.",
"fig3s1a-choice-consistency-basic": "**Result: reproduced.** Within-lab choice consistency (60.71) is not above the shuffled null (mean 61.35): p = 0.4516, and 0.4474 to 0.4591 over five seeds. On the code's sessions (the P1 day and the two after) p = 0.3866.",
"fig3s1bc-choice-consistency-full": "**Result: partially reproduced.** The bias shift is not more consistent within labs (p = 0.1409; 0.1389 to 0.1449 over seeds). Choices by contrast and block are: p = 0.0235 (0.0235 to 0.0257 over seeds), so that half of the claim does not hold.",
"fig3s4-looser-criterion": "**Result: partially reproduced.** 92 complete-history mice meet the looser criterion (103 of all mice), against 150 +- 15. Trials per session differs across labs (corrected p = 0.0022), as the paper says, and the classifier is not above chance (2.5th percentile 0.029, null 0.109). But trials per minute also differs (corrected p = 0.0022), so not all the other five measures are similar.",
"fig3s5-first-full-sessions": "**Result: not reproduced.** In the first three full-task sessions of 73 mice, bias in each block does not differ across labs (Kruskal-Wallis p 0.4103 to 0.9636). The thresholds do (p = 0.0217, 0.0453 and 0.0362), and so does performance on 100% contrast trials (p = 0.0135). With the code's Holm-Sidak correction all seven are at least 0.0907. The classifier is not above chance under the claim's seed (2.5th percentile 0.114, null mean 0.116); under one of the other four seeds it is.",
"fig3s5a-prior-used-from-first-sessions": "**Result: reproduced.** In the first three full-task sessions, bias is higher in 80:20 than in 20:80 blocks in 69 of 73 mice (median paired difference 4.42; Wilcoxon p = 1.71e-13). The median difference does not exceed the proficiency threshold of 5 (variant).",
"full-task-training-time": "**Result: partially reproduced.** Over the 61 complete-history mice reaching P2, training took 29.89 days and 19896 trials on average, both within tolerance. The spread is narrower than the paper's: s.d. 14.34 days and 9237 trials, fastest 10 days and 5592 trials, slowest 64 days and 43500 trials. Six of the eight values are outside tolerance. The dataset spans only 2019-06-11 to 2020-03-23, which bounds the slowest training it can show.",
"fig4cd-biasshift-largest-at-zero": "**Result: reproduced.** The mean shift in rightward choices between 20:80 and 80:20 blocks is 28.5% at 0% contrast, within 28.5 +- 2.85. The lab means are highest at 0% in all 7 labs.",
"fig4de-biasshift-no-lab-difference": "**Result: reproduced.** The bias shift at 0% does not differ across labs: one-way ANOVA F(6, 54) = 1.76, p = 0.124.",
"fig4f-threshold-unchanged-by-block": "**Result: reproduced.** Threshold does not differ between blocks (median paired difference -0.10; Wilcoxon p = 0.911; n = 61).",
"fig4gh-lapses-change-with-block": "**Result: partially reproduced.** Both directions hold. The left lapse is higher in 20:80 blocks (46 of 61 mice; p = 2.05e-06) and the right lapse higher in 80:20 blocks (44 of 61; p = 2.07e-05). Neither p reaches the paper's bounds of 1e-6 and 1e-7.",
"fig4i-bias-shifts-with-block": "**Result: partially reproduced.** Bias is lower in 20:80 than in 80:20 blocks in all 61 mice (median difference -7.08; Wilcoxon p = 1.11e-11). That is the smallest p the test can give with 61 mice, so p < 1e-16 cannot be reached here.",
"fig4fi-no-lab-difference": "**Result: reproduced.** None of the eight per-block values differs across labs after FDR correction (smallest corrected p 0.0968).",
"fig4j-classifier-chance-full": "**Result: reproduced.** On the eight full-task values, accuracy is 0.183. Its 2.5th percentile (0.086) is below the null mean (0.103), so it is not above chance under all five seeds.",
"fig5cf-glm-weights": "**Result: reproduced.** On the code's sessions, the mean weights for previous choices are 0.203 (rewarded) and 0.299 (unrewarded) in the basic task, and 0.430 and 0.441 in the full task (50% reading a; reading b differs in the third decimal). All four are within tolerance. The 100% weight exceeds 3 in every fit set (3.476 to 3.833), and visual weights increase with contrast. On the Methods' sessions (b), the basic unrewarded weight is 0.355 and the full weights are 0.401 and 0.390; the last is outside tolerance.",
"fig5dg-history-weights-higher-full": "**Result: reproduced.** On the code's sessions, both history weights are higher in the full task: rewarded t(70) = 10.05, p = 3.29e-15; unrewarded t(70) = 3.56, p = 0.00068. On the Methods' sessions (b) the rewarded weight is (t(72) = 9.62) but the unrewarded one is not (t(72) = 1.06, p = 0.294).",
"fig5s2-glm-accuracy": "**Result: reproduced.** Five-fold cross-validated accuracy (reading 1) is 81.89% in the basic task and 83.41% in the full task (code sessions), within tolerance. The mean condition numbers are 2.37 and 3.14, also within tolerance. Under reading 2 (mean predicted probability) accuracy is 74.21% and 76.24%. Over five seeds the means vary by less than 0.1 point.",
"fig5s2-weights-similar-across-labs": "**Result: not reproduced.** 6 of the 19 lab tests give p < 0.05 on the code's sessions, and 10 of 19 on the Methods' sessions (b). The visual weights differ across labs in both tasks; the history weights, bias and block weight do not.",
"fig5s1b-win-stay-lose-switch": "**Result: reproduced.** After correction, the post-reward shift is positive in 72% (basic) and 97% (full) of mice, and the post-error shift negative in 77% and 89%.",
"fig5s1c-updating-by-contrast": "**Result: reproduced.** After rewarded trials, mean corrected updating after 0% and 6.25% contrast exceeds that after 100%: 9.91 against 5.42 in the basic task and 9.29 against 6.59 in the full task. In the basic task the 0% value rests on only 4 mice.",
"session-end-criteria": "**Result: not reproduced.** The dataset holds 6613 sessions against the paper's 10,903. 5463 met an end criterion, within 5587 +- 559. After the end-status trial, sessions ran a median of 15.0 extra trials (m.a.d. 13.0), against 19 +- 1.9 and 16 +- 1.6.",
}
EOF
echo ok; date -u
```

```
ok
Sat Dec 12 02:19:03 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nb_src.py').read()
exec(open('conclusions.py').read())
C["lab-link"]=C["lab-link"].replace("Two lab names share an institution twice: hoferlab and mrsicflogellab are both SWC, and churchlandlab and zadorlab both CSHL.","Two pairs of lab names share an institution (hoferlab and mrsicflogellab, SWC; churchlandlab and zadorlab, CSHL).")
# fig3s3 timing cell
old='''# %% md
# ## fig3s3-other-classifiers
#
# Blocked, `too_large`. Timed on this runner while preparing (not run here): one subsample of the
# lab classifier with leave-one-out takes about 1.1 s with Logistic Regression and 9.6 s with
# Random Forest (100 trees), so the paper's 2000 subsamples under the five seeds the protocol asks
# for take about 3 hours and 27 hours. The notebook limit is sixty minutes.
'''
new='''# %% md
# ## fig3s3-other-classifiers
#
# > Random Forest and Logistic Regression classifiers also failed to predict laboratory membership
# > from basic-task behavior.
#
# Blocked, `too_large`. The cell below times a few subsamples of each classifier and estimates the
# whole: 2000 subsamples under each of the five seeds the protocol asks for.

# %% code claim:fig3s3-other-classifiers
import time
est = {}
for name, k in [("lr", 3), ("rf", 1)]:
    t0 = time.time()
    ib.lab_classifier(M1[F1].values, M1.lab_number.values, N_MICE, k, seed_of("fig3s3-other-classifiers"), name)
    per = (time.time() - t0) / k
    est[name] = per * ITER * 5 / 3600
    print(f"{name}: {per:.2f} s per subsample; 2000 subsamples x 5 seeds = {est[name]:.1f} h")
print("notebook limit: 1 h")
'''
assert old in s; s=s.replace(old,new)
C["fig3s3-other-classifiers"]="**Result: blocked (too large).** The estimate printed above for the two classifiers, 2000 subsamples under five seeds, is far over the notebook limit; neither was run."
# finding-no-training-status
old='''# %% code finding-start-time-local'''
new='''# %% code finding-no-training-status
print("trials table columns:", list(tr.columns.drop("session_id")))
print("session fields kept from general/ and Ibl_session_data:", [c for c in ses_raw.columns])
print("any field naming a training status (trained, ready4ephysrig, in_training):",
      any(k in c.lower() for c in list(ses_raw.columns) + list(tr.columns) for k in ["status", "trained", "ready4"]))
print("Ibl_session_data qc values:", ses_raw.get("qc", pd.Series(dtype=str)).value_counts().to_dict() if "qc" in ses_raw else "not kept; extended_qc is 'null' in the files opened")

# %% code finding-start-time-local'''
s=s.replace(old,new,1)
# insert conclusions after each claim code cell: find "# %% code claim:<id>" and the next "# %% " after it
import re
parts=re.split(r'(?=^# %% )',s,flags=re.M)
out=[]
used=set()
for p in parts:
    out.append(p)
    m=re.match(r'# %% code claim:(\S+)',p)
    if m and m.group(1) in C:
        cid=m.group(1); used.add(cid)
        out.append("# %% md\n# "+C[cid]+"\n\n")
missing=set(C)-used
print("unused conclusions", missing)
s=''.join(out)
open('nb_src.py','w').write(s)
EOF
grep -n "^# %% code claim" nb_src.py | wc -l; grep -c "^# %% code claim:fig3c-easy" nb_src.py
```

```
unused conclusions set()
39
1
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && uv pip install -q pyyaml && python - <<'EOF'
import yaml, re
cl=yaml.safe_load(open('claims/ibl-2021.yaml'))['claims']
st={c['id']:' '.join(c['statement'].split()) for c in cl}
s=open('nb_src.py').read()
parts=re.split(r'(?=^# %% )',s,flags=re.M)
out=[]
for i,p in enumerate(parts):
    m=re.match(r'# %% code claim:(\S+)',p)
    if m:
        cid=m.group(1)
        prev=out[-1] if out else ''
        if not (prev.startswith('# %% md') and cid in prev):
            out.append(f"# %% md\n# ### {cid}\n#\n# > {st[cid]}\n\n")
    out.append(p)
s=''.join(out)
open('nb_src.py','w').write(s)
print(len(cl))
EOF
grep -n "### fig3s3\|## fig3s3\|## cohort" nb_src.py
```

```
39
180:# ## cohort-counts
804:# ## fig3s3-other-classifiers
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
outcomes = [
("cohort-counts","not reproduced"),("fig2g-days-to-proficiency","partially reproduced"),("fig2g-days-differ-across-labs","partially reproduced"),
("fig2s1-trials-to-proficiency","partially reproduced"),("fig2h-proportion-learned-40-days","reproduced"),("fig2bc-threshold-bias-iqr","partially reproduced"),
("fig2-abs-bias-threshold-during-training","reproduced"),("fig2s2-variability-decreases","reproduced"),("early-sessions-predict-slow-learners","not reproduced"),
("fig3c-easy-errors-basic","partially reproduced"),("fig3de-threshold-bias-basic","reproduced (assumption)"),("fig3cde-no-lab-difference-medians","reproduced"),
("fig3cde-no-lab-difference-variances","reproduced"),("fig3s2a-trial-duration","partially reproduced"),("fig3s2b-trials-per-session","partially reproduced"),
("fig3f-classifier-chance-basic","reproduced"),("fig3f-positive-control","reproduced (with labels)"),("fig3s3-other-classifiers","blocked: too large"),
("lab-link","reproduced (link)"),("fig3s1a-choice-consistency-basic","reproduced"),("fig3s1bc-choice-consistency-full","partially reproduced"),
("fig3s4-looser-criterion","partially reproduced"),("fig3s5-first-full-sessions","not reproduced"),("fig3s5a-prior-used-from-first-sessions","reproduced"),
("full-task-training-time","partially reproduced"),("fig4cd-biasshift-largest-at-zero","reproduced"),("fig4de-biasshift-no-lab-difference","reproduced"),
("fig4f-threshold-unchanged-by-block","reproduced"),("fig4gh-lapses-change-with-block","partially reproduced"),("fig4i-bias-shifts-with-block","partially reproduced"),
("fig4fi-no-lab-difference","reproduced"),("fig4j-classifier-chance-full","reproduced"),("fig5cf-glm-weights","reproduced"),
("fig5dg-history-weights-higher-full","reproduced"),("fig5s2-glm-accuracy","reproduced"),("fig5s2-weights-similar-across-labs","not reproduced"),
("fig5s1b-win-stay-lose-switch","reproduced"),("fig5s1c-updating-by-contrast","reproduced"),("session-end-criteria","not reproduced")]
open('outcomes.txt','w').write(repr(outcomes))
tested = "\n".join(f"# | {c} | {'blocked (too large)' if 'blocked' in o else 'tested'} |" for c,o in outcomes)
header = f"""# Tests the findings of The International Brain Laboratory (2021), "Standardized and reproducible
# measurement of decision-making in mice", eLife 10:e63711 (doi:10.7554/elife.63711), on DANDI:000045
# ("IBL behavioral data").
#
# - **Dataset version.** 0.211209.1413, as this attempt was asked to use. It is also the most recent
#   published version: the only other published version, 0.211209.1412, was made a minute earlier,
#   and the draft is unpublished. The paper cites no version. Nothing is downloaded: each NWB file is
#   streamed from the archive.
# - **Claims.** `claims/ibl-2021.yaml`, written from the version of record (eLife, PMC8137147),
#   with the paper's code (int-brain-lab/paper-behavior at edc4531) for method details.
# - **What the dataset holds.** One NWB file per behavioural session, with the trials table and the
#   session and subject metadata. It holds no training status, so proficiency is recomputed from the
#   trials by the criteria of Appendix 1, table 1d. The data run from 2019-06-11 to 2020-03-23, so
#   the history of mice trained earlier is missing (finding-history-truncated).
# - **Seeds.** Each claim's generator uses `zlib.crc32(b"ibl-2021/<claim id>")`. Results that rest on
#   random draws are shown under that seed and under four more (+1000 to +4000).
#
# | Claim | Tested or blocked |
# |---|---|
{tested}"""
s=open('nb_src.py').read()
s=s.replace("# HEADER_PLACEHOLDER", header)
rows="\n".join(f"# | {c} | {o} |" for c,o in outcomes)
summary=f"""

# %% md
# ## Summary
#
# | Claim | Outcome |
# |---|---|
{rows}
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the
# reasoning and the differences from the paper's method.
#
# **How the analysis differs from the paper's.**
#
# - The files carry no training status, so P1 and P2 are recomputed from the trials. This follows
#   Appendix 1, table 1d, under the readings in the claims header. The paper read the status from
#   the IBL pipeline.
# - The dataset starts on 2019-06-11. Training time is counted only for the 138 mice whose first
#   session is a stage-1 basic session. The Figure 3 to 5 analyses use the same mice: only for them
#   is the session found the first to meet the criteria. All mice with a P1 in the dataset are shown
#   as a variant in Figure 3.
# - Fewer mice than the paper's: 84 reach P1 and 61 reach P2 among the complete-history mice,
#   against 140 and 98. Tests across labs therefore have less power, and the smallest Wilcoxon p
#   is bounded (fig4i).
# - The lab classifier draws 5 mice per lab, by the Methods' rule (the lowest lab count over the
#   datasets classified), where the paper's data gave 8.
# - One recording is filed under two mice (CSHL_013 and CSHL_015); both copies are left out.
# - Random Forest and Logistic Regression lab classifiers were not run (too large).
# - Psychometric fits start from psychofit's starting point and four more fixed starting points,
#   where psychofit adds random ones.
#
# **What was found about the dataset.**
#
# - The same session (2019-07-15, 16:59:43) is deposited under two mice, CSHL_013 and CSHL_015,
#   with identical trials (finding-duplicate-session).
# - Sessions before 2019-06-11 are missing. 40 of 178 mice start mid-training, and the dataset holds
#   6615 sessions, where the paper's session-end analysis counts 10,903
#   (finding-history-truncated).
# - The files hold no training status, which the paper's selection of sessions rests on
#   (finding-no-training-status).
# - `session_start_time` holds each rig's local clock labelled UTC (finding-start-time-local).
# - In basic-task sessions, `probabilityLeft` takes values from 0 to 1, not the block probability
#   its description gives (finding-probabilityleft-training).
# - Nine sessions have trial `stop_time` values of 4e11 to 1.3e13 s (finding-stop-time-outliers).
"""
s=s.rstrip()+summary
open('nb_src.py','w').write(s)
EOF
python build_nb.py nb_src.py entries/ibl-2021/ibl_2021.ipynb && echo built; date -u
```

```
built
Sat Dec 12 02:19:47 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && SKIP="claim:early;claim:fig2bc;claim:fig2-abs;claim:fig3s1;claim:fig5s1c;claim:fig5s2-glm-acc;claim:fig5s2-weights" python run_dev.py 2>&1 | grep -A12 "finding-no-training\|claim:fig3s3\|Traceback\|Error" | head -60
```

```
----- [code finding-no-training-status]
trials table columns: ['choice', 'contrastLeft', 'contrastRight', 'feedbackType', 'stimOn_times', 'response_times', 'feedback_times', 'goCue_times', 'probabilityLeft', 'included', 'start_time', 'stop_time', 'repNum']
session fields kept from general/ and Ibl_session_data: ['path', 'size', 'session_id', 'subject_id', 'nickname', 'sex', 'dob', 'subject_lab', 'subject_projects', 'lab', 'institution', 'protocol', 'project', 'experiment_description', 'start', 'end', 'number', 'session_type', 'rig_datetime', 'disengaged_trialnum', 'disengaged_triggered', 'contrast_set', 'stim_probability_left', 'rig_protocol', 'has_trials', 'n_trials_file']
any field naming a training status (trained, ready4ephysrig, in_training): False
Ibl_session_data qc values: not kept; extended_qc is 'null' in the files opened
      (0.0 s)
----- [code finding-start-time-local]
session_start_time strings: ['2019-08-14T09:37:16+00:00', '2019-08-22T10:11:19+00:00', '2019-09-27T09:06:41+00:00']
median start hour (as stored, labelled UTC) by lab: {'angelakilab': 11.0, 'churchlandlab': 11.0, 'cortexlab': 11.0, 'danlab': 11.0, 'hoferlab': 12.0, 'mainenlab': 14.0, 'mrsicflogellab': 13.0, 'wittenlab': 11.0, 'zadorlab': 15.0}
If these were UTC, Berkeley (danlab) sessions would start at a median of 4:00 local (UTC-7) and NYU (angelakilab) at 6:00 local (UTC-5).
rig SESSION_DATETIME (local clock of the rig) equals the stored start time to the second in 6615 of 6615 sessions
      (0.0 s)
----- [code finding-probabilityleft-training]
--
----- [code claim:fig3s3-other-classifiers]
lr: 0.94 s per subsample; 2000 subsamples x 5 seeds = 2.6 h
rf: 8.37 s per subsample; 2000 subsamples x 5 seeds = 23.2 h
notebook limit: 1 h
      (11.2 s)
----- [code]
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i '/^import matplotlib.pyplot as plt$/d' nb_src.py && python build_nb.py nb_src.py entries/ibl-2021/ibl_2021.ipynb && cd entries/ibl-2021 && cat > requirements.in <<'EOF'
h5py
lifelines
numpy
pandas
remfile
requests
scikit-learn
scipy
statsmodels
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: ibl-2021
type: reproduction
title: Standardized and reproducible measurement of decision-making in mice (The International Brain Laboratory 2021)
description: Tests the findings of The International Brain Laboratory (2021) on dandiset 000045, which
  holds the behavioural sessions of 178 mice from seven laboratories, from 2019-06-11 to 2020-03-23.
  It recomputes basic and full task proficiency from the trials, then tests training times, the
  psychometric parameters at proficiency and their similarity across laboratories, the laboratory
  classifiers, the effects of block priors, the logistic choice model and the session-ending
  criterion.
license: Apache-2.0
notebooks:
- path: ibl_2021.ipynb
  title: Reproducing The International Brain Laboratory (2021) from dandiset 000045
  runtime_minutes: 35
helpers:
- ibl_behavior.py
related:
- id: dandi:000045/0.211209.1413
  relation: uses_data
- id: doi:10.7554/elife.63711
  relation: reproduces
EOF
cd ../.. && python tools/entry.py lock entries/ibl-2021 2>&1 | tail -5; python tools/entry.py check entries/ibl-2021 2>&1 | tail -20; date -u
```

```
wrote ibl-2021/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Sat Dec 12 02:23:29 UTC 2026
```

**Agent**

Entry checks pass (0 errors). Starting the full clean run, estimated at 35 to 40 minutes.

**Agent calls Bash**

```bash
python tools/entry.py all entries/ibl-2021 2>&1 | tail -15; date -u
```

```
Installed kernelspec registry-ibl-2021 in executed/ibl-2021/.venv/share/jupyter/kernels/registry-ibl-2021
0 error(s)
pass  ibl_2021.ipynb  (1767 s)
Sat Dec 12 02:53:11 UTC 2026
```

**Agent**

The run passed in 29.5 minutes. Checking the executed outputs against the conclusions.

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && python - <<'EOF' > exec_out.txt
import nbformat
nb=nbformat.read('executed/ibl-2021/ibl_2021.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    print('=====',tags)
    for o in c.outputs:
        if o.output_type=='stream': print(o.text[:6000])
        elif o.output_type=='error': print('ERROR',o.ename,o.evalue)
EOF
wc -l exec_out.txt; grep -n "ERROR\|Traceback" exec_out.txt | head; diff <(SKIP="" true) /dev/null; grep -A3 "cohort-counts'\]" exec_out.txt | head; grep -E "^(main|reading|fig3f|fig4j|fig3s4|fig3s5|S1|S2|first full|looser|mice reaching|days:|trials:|sessions:|extra|basic:|full:|lr:|rf:)" exec_out.txt
```

```
761 exec_out.txt
===== ['claim:cohort-counts']
                  reading             mice  started  P1  P2
                     main         all mice      178 115  79
                     main complete history      138  84  61
mainenlab      Champalimaud Centre for the Unknown                22       747
mainenlab       9.0  12.0  14.0  15.00  19.0
main : P1 115 (1a 81 , 1b 34 ), P2 79
reading A: Kruskal-Wallis H = 15.59, p = 0.01611; one-way ANOVA p = 0.03164; normaltest p = 7.11e-06
reading B: Kruskal-Wallis H = 15.59, p = 0.01611; one-way ANOVA p = 0.03164; normaltest p = 7.11e-06
main: n = 138 (84 proficient, 54 censored); proportion at day 40 = 0.740; at last day (58) = 1.000
main, mice still in training left out: n = 113 (84 proficient, 29 censored); proportion at day 40 = 0.805; at last day (58) = 1.000
S1: mice 94 ; sessions per mouse {3: 83, 2: 7, 4: 2, 1: 2}
S2: mice 61 sessions 185
looser criterion: mice 103 (complete history: 92 )
first full sessions: mice 73 ; with three biased sessions: 72
fig3f-classifier-chance-basic: n_mice per lab 5, 2000 subsamples; accuracy mean 0.144 +- 0.065 (s.d.), 2.5th pct 0.029; null mean 0.107; above chance: False
mainenlab                     [Champalimaud Centre for the Unknown]
fig3f-positive-control: n_mice per lab 5, 2000 subsamples; accuracy mean 0.409 +- 0.089 (s.d.), 2.5th pct 0.257; null mean 0.116; above chance: True
lr: 0.89 s per subsample; 2000 subsamples x 5 seeds = 2.5 h
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && grep -A12 "claim:early" exec_out.txt | head -14; grep -A8 "claim:fig2g-days-to" exec_out.txt | head -8; grep -A6 "claim:fig2s2" exec_out.txt; grep -A6 "claim:fig2bc" exec_out.txt; grep -A4 "claim:fig5s2-glm" exec_out.txt; grep -A4 "claim:fig3s1bc" exec_out.txt; date -u
```

```
===== ['claim:early-sessions-predict-slow-learners']
mice with five first-day performances: 84 of 84

quartiles features           labels  recall_bottom  overall  precision_bottom  top_as_bottom  base_rate
   days_A  a diffs A four quartiles          0.333    0.333             0.304          0.095       0.25
   days_A  a diffs B bottom vs rest          0.238      NaN             0.385          0.048       0.25
   days_A  b perfs A four quartiles          0.429    0.440             0.429          0.048       0.25
   days_A  b perfs B bottom vs rest          0.238      NaN             0.556          0.000       0.25
 trials_A  a diffs A four quartiles          0.429    0.298             0.300          0.190       0.25
 trials_A  a diffs B bottom vs rest          0.143      NaN             0.273          0.048       0.25
 trials_A  b perfs A four quartiles          0.476    0.429             0.357          0.095       0.25
 trials_A  b perfs B bottom vs rest          0.190      NaN             0.333          0.095       0.25
expected accuracy 0.53 +- 0.053 (chance 0.25), top quartile classified bottom 0.07 +- 0.007
===== ['claim:fig2g-days-to-proficiency']
                       P1 reading  n  mean    sd  min  max
                     main       A 84 20.29 11.95    5   58
                     main       B 84 19.29 11.95    4   57
contrasts current session       A 86 19.15 11.53    4   55
contrasts current session       B 86 18.15 11.53    3   54
       1b from 2019-09-12       A 70 23.14 13.94    5   58
[... 27 more lines not kept]
```

**Agent**

Executed numbers match the conclusions. Next: the README and the attempt record. Checking the schema first.

**Agent calls Bash**

```bash
ls schemas; python - <<'EOF'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    s=json.load(open(f)) if f.endswith('json') else None
    print(f)
    if s:
        print(json.dumps(s,indent=0)[:6000])
EOF
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
schemas/attempt.schema.json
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
[... 268 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
o=s['properties']['outcomes']['items']['properties']
for k,v in o.items(): print('outcome.',k, v.get('type'), v.get('enum',''))
f=s['properties']['findings']
print(json.dumps(f,indent=0)[:3500])
print([k for k in s['properties']])
print(json.dumps(s['properties'].get('inputs'),indent=0)[:800])
EOF
```

```
outcome. claim string 
outcome. outcome None ['reproduced', 'partially_reproduced', 'not_reproduced', 'blocked']
outcome. blocked_by None ['data_missing', 'metadata_insufficient', 'methods_underspecified', 'data_unreadable', 'dataset_missing', 'too_large', 'not_runnable', 'other']
outcome. notes string 
outcome. notebook string 
outcome. output string 
outcome. measured None 
outcome. deviations array 
outcome. assumed boolean 
outcome. seed_sensitive boolean 
outcome. proposed object 
{
"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).",
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"kind",
"statement"
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR && cat > $TMPDIR/make_record.py <<'EOF'
import yaml
NB = "ibl_2021.ipynb"
SEL = ("Training time is counted only for the 138 mice whose first session in the dataset is a stage-1 "
       "basic session (100% and 50% contrasts only); the dataset starts on 2019-06-11, so the other 40 "
       "mice began training before it.")
SELF = ("The analysis uses the complete-history mice (assumption), since only for them is the session "
        "found the first to meet the criteria; the paper used every proficient mouse.")
P1 = ("P1 and P2 are recomputed from the trials by Appendix 1, table 1d, as the claims header gives them; "
      "the files carry no training status.")
def o(claim, outcome, notes, deviations=None, measured=None, **kw):
    d = {"claim": claim, "outcome": outcome, "notebook": NB, "output": f"claim:{claim}"}
    for k, v in kw.items():
        d[k] = v
    if measured is not None:
        d["measured"] = measured
    d["notes"] = " ".join(notes.split())
    if deviations:
        d["deviations"] = [" ".join(x.split()) for x in deviations]
    return d

outcomes = [
o("cohort-counts", "not_reproduced",
  """The dataset holds 178 mice; 115 reach P1 and 79 reach P2 under the main reading (117 and 79 with
  the pipeline's check of the current session only; 101 and 79 with 1b replacing 1a from 2019-09-12),
  against 206, 140 and 98. Only 138 mice have a history that starts at the first training stage; the
  dataset begins on 2019-06-11 and holds 6615 sessions, so the shortfall is in the deposit
  (finding-history-truncated). 176 of the 178 mice belong to project ibl_neuropixel_brainwide_01.""",
  [P1, "One session deposited under two mice is left out (finding-duplicate-session)."], [178, 115, 79]),
o("fig2g-days-to-proficiency", "partially_reproduced",
  """Over 84 complete-history mice reaching P1, reading B (days before the P1 day) gives mean 19.29,
  s.d. 11.95, min 4, max 57; mean, s.d. and max are within tolerance, the minimum (3 +- 0.3) is not.
  Reading A gives mean 20.29 (just above 18.4 +- 1.84), s.d. 11.95, min 5, max 58. Measured values are
  those of reading B, the reading under which most values match. With the pipeline's check of the
  current session only (a variant), reading B gives 18.15, 11.53, 3 and 54, all within tolerance.""",
  [SEL, P1, "84 mice, against the paper's 140."], [19.29, 11.95, 4, 57]),
o("fig2g-days-differ-across-labs", "partially_reproduced",
  """Kruskal-Wallis across the seven labs p = 0.01611 (both readings; ANOVA variant p = 0.03164), not
  below 0.001. Interquartile range Lab 2 7.75 days (within 8 +- 0.8), Lab 6 8.0 days (against 22).
  Labs hold 6 to 26 complete-history mice.""",
  [SEL, "84 mice in place of 140; the test has less power."], [7.75, 8.0]),
o("fig2s1-trials-to-proficiency", "partially_reproduced",
  """Reading B: mean 11410 trials, s.d. 7941 (both within tolerance), fastest 1687 (expected
  1000 +- 100), slowest 36855 (expected 43000 +- 4300). Reading A: mean 12142, s.d. 7970. The code's
  80% measure gives 7338 trials (within 7400 +- 740), at training day 12; the per-mouse variant gives
  6747.""",
  [SEL, "Pandas centred rolling median over 3 kept days is used as the median filter (standard choice)."],
  [11410, 7941, 1687, 36855, 7338]),
o("fig2h-proportion-learned-40-days", "reproduced",
  """Kaplan-Meier over 138 complete-history mice (84 proficient, 54 censored): 0.740 proficient by day
  40, 1.000 by the last day (58). With mice still in training at the cutoff left out (variant) 0.805;
  with the current-session contrast check 0.758; with 1b from 2019-09-12 0.594.""",
  [SEL, "Mice still in training are those not proficient with a session on or after 2020-03-16 (a standard choice for the variant)."],
  0.740),
o("fig2bc-threshold-bias-iqr", "partially_reproduced",
  """Best reading (median filter, all later days): threshold 11.4 to 25.0 in days 1-10 and 11.4 to
  23.2 later; bias -10.0 to 6.7 and -8.6 to 7.6. Four of eight bounds are within tolerance (threshold
  lower bounds, threshold upper bound after day 10, bias upper bound in days 1-10). The threshold
  range narrows after day 10 under all four readings. The bias ranges are wider than the paper's.
  2183 day fits of 84 mice, 1316 with six or more signed contrasts.""",
  [SEL, "Fits are made on each training day's pooled basic-task trials (per-day summary).",
   "Pandas centred rolling median over 3 days is used as the median filter (standard choice)."],
  [11.4, 25.0, 11.4, 23.2, -10.0, 6.7, -8.6, 7.6]),
o("fig2-abs-bias-threshold-during-training", "reproduced",
  """Pooled values, median filter: mean absolute bias 9.51 (s.d. 7.23), mean threshold after day 10
  18.52 (days 11-40; s.d. 8.94) or 18.18 (all later days). Both means are within tolerance under every
  reading (|bias| 9.10 to 9.93, threshold 18.11 to 18.53). The s.d. values are below the paper's 12.1
  and 11.7. Mean signed bias -0.54; lab mean absolute bias 7.4 to 11.7, not tested (the paper gives
  no test).""",
  [SEL], [9.51, 7.23, 18.52, 8.94]),
o("fig2s2-variability-decreases", "reproduced",
  """Reading 2 (50:50 days, filtered): mean 80.89% at day 15 and 85.45% at day 40, s.d. 17.33% and
  9.11%; all four within tolerance, the mean rises and the s.d. falls. Day 40 has 14 mice, day 15 has
  62. Reading 1: means 85.39 and 90.70 within tolerance, s.d. 16.51 and 8.46 below it. Reading 3:
  85.44 (s.d. 16.80) and 90.82 (s.d. 9.87).""",
  [SEL], [80.89, 85.45, 17.33, 9.11]),
o("early-sessions-predict-slow-learners", "not_reproduced",
  """No reading gives accuracy within 0.53 +- 0.053 under the claim's seed: recall of the bottom
  quartile 0.143 to 0.476, four-class accuracy 0.298 to 0.440, precision 0.273 to 0.556, chance 0.25.
  Top-quartile mice classified bottom 0.000 to 0.190; with 21 top-quartile mice the share moves in
  steps of about 0.048 and cannot fall within 0.07 +- 0.007. Over the five seeds, one reading (days,
  five performances, four quartiles) reaches a recall of 0.524; the outcome is the same under every
  seed since the second value cannot match. The readings agree that accuracy is not near 53%, so
  under its criterion the claim is not methods_underspecified. Measured values are those of the first
  listed reading (differences, four quartiles, recall). What is open, for the paper's authors: the
  features, labels, accuracy measure and cross-validation of the decoder; the paper's repository holds
  no code for it (finding).""",
  [SEL, "First five training days' easy-trial performance (all trials of each day) as the first five sessions.",
   "Random Forest with scikit-learn defaults and the claim's seed, leave-one-out, as the criterion gives."],
  [0.333, 0.095]),
o("fig3c-easy-errors-basic", "partially_reproduced",
  """82 complete-history mice: error on easy trials 8.49% +- 3.82%; the s.d. is within tolerance, the
  mean just below it (8.55 to 10.45). All 94 mice with a P1 (variant): 8.37% +- 3.80%. No mouse
  dropped for lack of a trial duration.""",
  [SELF, P1], [8.49, 3.82]),
o("fig3de-threshold-bias-basic", "reproduced",
  """Reading 1 over 82 complete-history mice: threshold 14.05 +- 3.90, bias -0.33 +- 8.11, all four
  within tolerance. Reading 2 (lab means) s.d. 1.37 and 1.56. With all 94 mice (variant) the threshold
  s.d. is 4.25, outside tolerance, so the outcome rests on the complete-history selection.""",
  [SELF, P1], [14.05, -0.33, 3.90, 8.11], assumed=True),
o("fig3cde-no-lab-difference-medians", "reproduced",
  """FDR-corrected Kruskal-Wallis p: performance 0.2004, threshold 0.5273, bias 0.8108 (eta squared
  from H 0.051, -0.002, -0.040). Trials per session and trials per minute differ (0.0026). The code's
  ANOVA switch gives 0.2004, 0.5647, 0.8108; all 94 mice give 0.3017, 0.7420, 0.8933.""",
  [SELF, "Trials per minute uses the session duration from the metadata end_time, since nine sessions have trial stop times that are not seconds."]),
o("fig3cde-no-lab-difference-variances", "reproduced",
  """FDR-corrected Levene p: performance 0.2070, threshold 0.3224, bias 0.2070. Lab s.d. of bias
  range from 4.32 to 10.57 across labs (printed table). All 94 mice: 0.4566, 0.4566, 0.3456.""",
  [SELF]),
o("fig3s2a-trial-duration", "partially_reproduced",
  """Median over mice of per-mouse median trial duration 419.0 ms (tolerance 421.2 to 514.8), s.d.
  218.2 ms (within). Kruskal-Wallis across labs p = 0.0673 uncorrected, 0.1345 FDR-corrected, against
  0.004. Lab 4 has the longest median (607 ms in the all-mice table). All 94 mice: 414.0 ms, p 0.0520.""",
  [SELF, "Trial duration is response_times minus stimOn_times; stimOn_times is missing on 257021 of 4260440 trials, which are left out."],
  [419.0, 218.2]),
o("fig3s2b-trials-per-session", "partially_reproduced",
  """706.9 trials per session (within 719 +- 71.9), s.d. 195.7 (just below 223 +- 22.3). One-way ANOVA
  F = 5.43, p = 0.000105, not below 1e-6. All five significant Tukey pairs involve Lab 7 (mean 412
  trials). All 94 mice: p = 2.75e-05.""",
  [SELF], [706.9, 195.7]),
o("fig3f-classifier-chance-basic", "reproduced",
  """Naive Bayes, 5 mice per lab, 2000 subsamples: accuracy 0.144 +- 0.065, 2.5th percentile 0.029,
  null mean 0.107; not above chance under all five seeds (accuracy 0.137 to 0.144, null 0.106 to
  0.108). The code's 8 mice per lab cannot be run, since only 5 of 7 labs have 8.""",
  [SELF, "Subsample size 5 by the Methods' rule (lowest lab count over the datasets classified, Lab 7 in S2 and the first full sessions), as the criterion gives.",
   "Leave-one-out Naive Bayes is computed in closed form; it equals scikit-learn's GaussianNB with default settings."],
  [0.144, 0.107]),
o("fig3f-positive-control", "reproduced",
  """With time zone: accuracy 0.409, 2.5th percentile 0.257 above the null mean 0.116 under all five
  seeds; 0.001th percentile 0.171 also above. Mean confusion between different labs in the same time
  zone 0.344, across time zones 0.000.""",
  [SELF, "Time zones by lab from the paper's code, through lab-link."]),
o("fig3s3-other-classifiers", "blocked",
  """Timed in the notebook: Logistic Regression 0.89 s and Random Forest 8.42 s per subsample, so 2000
  subsamples under five seeds take about 2.5 h and 23.4 h, against the notebook limit of one hour.
  Not run.""", blocked_by="too_large"),
o("lab-link", "reproduced",
  """The seven institutions in the files match the code's seven laboratories one to one (hoferlab and
  mrsicflogellab are both SWC, churchlandlab and zadorlab both CSHL). The start times do not bear out
  the time zones: they are each rig's local clock labelled UTC, and the New York labs' median start
  hour is 1 h earlier than the Europe labs' (finding-start-time-local)."""),
o("fig3s1a-choice-consistency-basic", "reproduced",
  """82 mice, nine signed contrasts (50% dropped): within-lab consistency 60.71 against a null mean of
  61.35, p = 0.4516 (0.4474 to 0.4591 over five seeds). On the code's sessions (P1 day and two after)
  p = 0.3866.""",
  [SELF]),
o("fig3s1bc-choice-consistency-full", "partially_reproduced",
  """61 mice in S2. Bias shift consistency p = 0.1409 (0.1389 to 0.1449 over seeds), as the paper
  says. Choice consistency by contrast and block p = 0.0235 (0.0235 to 0.0257), so choices are more
  consistent within labs than by chance, against the paper's p = 0.25.""",
  [SELF]),
o("fig3s4-looser-criterion", "partially_reproduced",
  """92 complete-history mice meet the looser criterion (103 of all mice), against 150 +- 15.
  FDR-corrected Kruskal-Wallis: trials per session 0.0022 (differs, as the paper says), trials per
  minute 0.0022 (differs), reaction time 0.0787, threshold 0.0789, performance 0.3012, bias 0.9291.
  Classifier not above chance (accuracy 0.116, 2.5th percentile 0.029, null 0.109, all five seeds).""",
  [SELF], 92),
o("fig3s5-first-full-sessions", "not_reproduced",
  """73 mice. Kruskal-Wallis across labs: bias 20:80 0.8106, 50:50 0.9636, 80:20 0.4103; threshold
  20:80 0.0217, 50:50 0.0453, 80:20 0.0362; performance on 100% trials 0.0135. Four of seven below
  0.05. With the code's Holm-Sidak correction (variant) all are at least 0.0907. Classifier on the
  seven: accuracy 0.199, 2.5th percentile 0.114 against null mean 0.116, not above chance under the
  claim's seed; above under one of the other four seeds. The code's P1b (first biased session with
  status trained_1b) and its day windows were not run.""",
  [SELF, "P1b is the first biased session on or after P1 (main reading of the header)."]),
o("fig3s5a-prior-used-from-first-sessions", "reproduced",
  """First three full-task sessions, 73 mice: bias 80:20 median 2.84, 20:80 -2.40; median paired
  difference 4.42, 69 of 73 positive, Wilcoxon p = 1.71e-13. Variant: 4.42 does not exceed the
  proficiency threshold of 5.""",
  [SELF]),
o("full-task-training-time", "partially_reproduced",
  """61 complete-history mice reaching P2: 29.89 +- 14.34 days, 19896 +- 9237 trials; fastest 10
  days and 5592 trials, slowest 64 days and 43500 trials. The two means are within tolerance, the
  other six values are not. The dataset spans 2019-06-11 to 2020-03-23, which bounds the slowest
  training it can show.""",
  [SEL, P1, "61 mice, against 98."], [29.89, 14.34, 19896, 9237, 10, 64, 5592, 43500]),
o("fig4cd-biasshift-largest-at-zero", "reproduced",
  """61 mice: mean shift at 0% 28.50% (24.21 and 24.39 at -6.25 and 6.25%); lab means highest at 0%
  in 7 of 7 labs (22.5 to 36.2).""",
  [SELF], 28.50),
o("fig4de-biasshift-no-lab-difference", "reproduced",
  """One-way ANOVA on lab, F(6, 54) = 1.76, p = 0.124.""", [SELF]),
o("fig4f-threshold-unchanged-by-block", "reproduced",
  """61 mice: median paired difference -0.10, Wilcoxon p = 0.911.""", [SELF]),
o("fig4gh-lapses-change-with-block", "partially_reproduced",
  """Left lapse higher in 20:80 (median difference 0.018, 46 of 61, p = 2.05e-06); right lapse higher
  in 80:20 (0.018, 44 of 61, p = 2.07e-05). Directions hold; the p values do not reach 1e-6 and
  1e-7.""", [SELF, "61 mice, against 98."]),
o("fig4i-bias-shifts-with-block", "partially_reproduced",
  """Bias lower in 20:80 than 80:20 in all 61 mice (median difference -7.08), Wilcoxon p = 1.11e-11,
  the smallest p the test gives with 61 mice; p < 1e-16 cannot be reached with this many mice.""",
  [SELF, "61 mice, against 98."]),
o("fig4fi-no-lab-difference", "reproduced",
  """Lab test on eight per-block values, FDR-corrected p 0.0968 to 0.8573; none below 0.05.""", [SELF]),
o("fig4j-classifier-chance-full", "reproduced",
  """Naive Bayes on eight values, 5 mice per lab: accuracy 0.183, 2.5th percentile 0.086, null mean
  0.103; not above chance under all five seeds.""", [SELF]),
o("fig5cf-glm-weights", "reproduced",
  """Code sessions, 50% reading a: rewarded 0.203 (basic) and 0.430 (full), unrewarded 0.299 and
  0.441, all within tolerance; reading b differs in the third decimal. 100% weight 3.596 and 3.610;
  visual weights rise with contrast in every fit set. Methods sessions (b): 0.204, 0.401, 0.355, 0.390
  (the last outside tolerance). 73 mice, 71 with basic sessions in the code window.""",
  [SELF, "Previous choice after a no-response trial is coded 0.", "P1b as in fig3s5-first-full-sessions."],
  [0.203, 0.430, 0.299, 0.441]),
o("fig5dg-history-weights-higher-full", "reproduced",
  """Code sessions: rewarded t(70) = 10.05, p = 3.29e-15; unrewarded t(70) = 3.56, p = 0.00068 (50%
  reading b; reading a 10.02 and 3.54). Methods sessions (b): rewarded t(72) = 9.62, unrewarded
  t(72) = 1.06, p = 0.294; under that reading the unrewarded part does not hold.""", [SELF]),
o("fig5s2-glm-accuracy", "reproduced",
  """Code sessions, reading 1: 81.89% (basic) and 83.41% (full), s.d. 3.73 and 3.25; condition
  numbers 2.37 and 3.14; all within tolerance. Reading 2: 74.21% and 76.24%. Five seeds change the
  mean accuracy by less than 0.1 point.""",
  [SELF, "Condition number of the code's model (50% trials dropped)."], [81.89, 83.41, 2.37, 3.14]),
o("fig5s2-weights-similar-across-labs", "not_reproduced",
  """Code sessions: 6 of 19 lab tests give p < 0.05, all on visual weights (6.25%, 25% and 100% in
  both tasks; smallest p 0.0022). Methods sessions: 10 of 19. History weights, bias and block weight
  do not differ (p 0.1019 to 0.9941).""", [SELF]),
o("fig5s1b-win-stay-lose-switch", "reproduced",
  """Corrected post-reward shift positive in 72% (basic, 64 mice) and 97% (full, 72 mice); corrected
  post-error shift negative in 77% and 89%. Uncorrected post-error shifts are negative in only 12% and
  4%.""", [SELF]),
o("fig5s1c-updating-by-contrast", "reproduced",
  """After rewarded trials, mean corrected updating after 0% and 6.25% is 9.91 (basic) and 9.29
  (full), after 100% 5.42 and 6.59. In the basic task the 0% value rests on 4 mice.""",
  [SELF, "The code's by-contrast script was read only in outline by the reader; updating is computed per previous absolute contrast with the fig5s1b method."]),
o("session-end-criteria", "not_reproduced",
  """6613 sessions (against 10903 +- 1090); 5463 met an end criterion (within 5587 +- 559), 5402 by
  the rig's end status (SUBJECT_DISENGAGED_TRIGGERED); extra trials after the end-status trial median
  15.0, m.a.d. 13.0 (against 19 and 16). 16 sessions have an end-status trial beyond their last
  trial.""",
  ["The end status and trial are read from the rig settings (SUBJECT_DISENGAGED_TRIGGERED, SUBJECT_DISENGAGED_TRIALNUM), in place of the pipeline's SessionEndCriteriaImplemented table.",
   "All mice in the dataset, all sessions but the duplicated pair."], [6613, 5463, 15.0, 13.0]),
]

findings = [
 dict(kind="metadata_error", about="data", severity="critical",
      statement=" ".join("""One session is deposited under two mice. Sessions 0ea61fbc-f1c2-41ab-bff3-7eef9e45ecb9
      (CSHL_015) and 5e45deab-73d7-4b00-a196-1b394b9855d1 (CSHL_013) have the same rig start time to the
      microsecond (2019-07-15T16:59:43.871820) and identical trial tables (562 trials) apart from missing
      feedback times. One of the two mice did not do this session, and nothing in the files says which.""".split()),
      notebook=NB, output="finding-duplicate-session"),
 dict(kind="data_missing", about="data", severity="major",
      statement=" ".join("""Sessions before 2019-06-11 are not in the dataset. 40 of its 178 mice start mid-training
      (31 in the full task), the dataset holds 6615 sessions against the 10,903 of the paper's session-end
      analysis, and 178 mice against the 206 that started training. Training times and proficiency
      counts for those mice cannot be computed.""".split()),
      notebook=NB, output="finding-history-truncated"),
 dict(kind="metadata_insufficient", about="data", severity="major",
      statement=" ".join("""The files carry no training status (trained 1a/1b, ready4ephysrig), on which the paper's
      selection of mice and sessions rests. It must be recomputed from the trials, which gives 115 and 79
      proficient mice where the paper counts 140 and 98.""".split()),
      notebook=NB, output="finding-no-training-status"),
 dict(kind="metadata_error", about="data", severity="minor",
      statement=" ".join("""session_start_time holds each rig's local clock labelled +00:00. It equals the rig's local
      SESSION_DATETIME in all 6615 sessions, and Berkeley and New York sessions start at a median of
      11:00, which as UTC would be 4:00 and 6:00 local time.""".split()),
      notebook=NB, output="finding-start-time-local"),
 dict(kind="metadata_error", about="data", severity="minor",
      statement=" ".join("""In basic-task (trainingChoiceWorld) sessions, probabilityLeft takes values from 0 to 1 in
      every one of the 3502 sessions, while its description calls it the block probability of a left
      stimulus; basic-task sessions have no blocks.""".split()),
      notebook=NB, output="finding-probabilityleft-training"),
 dict(kind="format_error", about="data", severity="minor",
      statement=" ".join("""Nine sessions have trial stop_time values of 4.1e11 to 1.3e13 s, which are not seconds from
      the session start; six sessions have no end_time.""".split()),
      notebook=NB, output="finding-stop-time-outliers"),
 dict(kind="metadata_error", about="data", severity="minor",
      statement=" ".join("""In 16 sessions the rig's SUBJECT_DISENGAGED_TRIALNUM is beyond the session's last trial (by up
      to 1268 trials), so the end-status trial does not fit the deposited trials table.""".split()),
      notebook=NB, output="claim:session-end-criteria"),
 dict(kind="methods_unavailable", about="paper",
      statement=" ".join("""The Random Forests decoder that predicts slow learners from the first five sessions (Results,
      Training succeeded, paragraph 3) is described in one sentence, and its code is not in the paper's
      repository. Question for the authors: which features (performances or their changes), which labels
      (four quartiles or bottom quartile against the rest, of days or trials to proficiency), which
      accuracy (recall, overall accuracy or precision) and which cross-validation were used? Here no
      reading gives 53%.""".split())),
]

rec = {
 "schema_version": 3, "id": "ibl-2021-02",
 "datasets": [{"archive": "dandi", "id": "000045", "version": "0.211209.1413",
               "doi": "10.48324/dandi.000045/0.211209.1413", "relation": "primary"}],
 "paper": "doi:10.7554/elife.63711", "date": "2026-12-12", "entry": "ibl-2021",
 "provenance": {"kind": "agent", "accountable": {"name": "CatalystNeuro"},
                "agent": {"harness": "Claude Code", "model": "claude-opus-5-5", "protocol": "pilot-20"},
                "runner": {"platform": "GitHub Actions", "url": "https://github.com/encorescience/encore-registry/actions/runs/48907750385"}},
 "inputs": [{"what": " ".join("""Lab numbers (Lab 1 to Lab 7) and time zones of the seven laboratories, as the claims file
             header gives them from the paper's code (used by lab-link and fig3f-positive-control, data
             with_labels). This attempt did not read the repository itself.""".split()),
             "source": "https://github.com/int-brain-lab/paper-behavior at commit edc453189104a1f76f4b2ab230cd86f2140e3f63"}],
 "outcomes": outcomes, "findings": findings,
}
yaml.safe_dump(rec, open("attempts/ibl-2021-02.yaml", "w"),
               sort_keys=False, width=100, allow_unicode=True)
print(len(outcomes))
EOF
cd $TMPDIR && . work/bin/activate && python make_record.py && grep -c "claim:" attempts/ibl-2021-02.yaml; date -u
```

```
39
79
Sat Dec 12 02:54:57 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && grep -B2 -A10 "lab s.d." exec_out.txt | head -14; grep "by lab, median" exec_out.txt; grep -A3 "finding-stop" exec_out.txt | tail -2; grep "without end_time" exec_out.txt
```

```
bias 0.2304 0.3456
trials_per_min 0.0383 0.1149
lab s.d.:
             perf_easy  threshold   bias
lab_number                             
Lab 1            4.07       4.59   6.69
Lab 2            4.35       3.82  10.57
Lab 3            3.99       3.81   7.81
Lab 4            1.48       3.52   4.66
Lab 5            2.43       3.01   8.08
Lab 6            3.98       4.68   9.85
Lab 7            3.10       2.35   7.23
expected corrected p: performance 0.09, threshold 0.57, bias 0.57
by lab, median: {'Lab 1': 407.0, 'Lab 2': 419.0, 'Lab 3': 391.0, 'Lab 4': 702.0, 'Lab 5': 370.0, 'Lab 6': 432.0, 'Lab 7': 428.0}
session_id
35d6276a-2498-4623-869a-530c7d366171    4.089820e+11
session duration from the metadata end_time (min): median 60.0, range 2.7 to 157.4; sessions without end_time: 6
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/Lab s.d. of bias\n  range from 4.32 to 10.57/X/' make_record.py && python - <<'EOF'
s=open('make_record.py').read()
s=s.replace("""Lab s.d. of bias
  range from 4.32 to 10.57 across labs (printed table).""","""Lab s.d. of bias
  range from 4.66 to 10.57 across labs (printed table).""")
s=s.replace("Lab 4 has the longest median (607 ms in the all-mice table).","Lab 4 has the longest median (702 ms).")
open('make_record.py','w').write(s)
EOF
grep -n "4.66 to 10.57\|702 ms" make_record.py | head; . work/bin/activate && python make_record.py; cd  && python tools/entry.py check entries/ibl-2021 2>&1 | tail -8
```

```
107:  range from 4.66 to 10.57 across labs (printed table). All 94 mice: 0.4566, 0.4566, 0.3456.""",
112:  0.004. Lab 4 has the longest median (702 ms). All 94 mice: 414.0 ms, p 0.0520.""",
39
0 error(s)
```

**Agent calls Bash**

```bash
python tools/entry.py hash entries/ibl-2021; grep -n "def entry_hash\|def hash_inputs\|README" tools/entry.py | head
```

```
037faa0e23c728662709b5d7a85a7efc3ae9dc9d5507dba97158ef7cfbd34c05
375:                                    f"to the notebook and the README, and remove it from `findings`")
601:def entry_hash(entry_dir: Path) -> str:
```

**Agent calls Bash**

```bash
sed -n 595,615p tools/entry.py; sed -n 365,380p tools/entry.py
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
[... 16 more lines not kept]
```

**Agent**

The record validates. Writing the entry README, which changes the entry, so one more full run follows.

**Agent calls Bash**

```bash
cd entries/ibl-2021 && sed -i 's/runtime_minutes: 35/runtime_minutes: 30/' entry.yaml && cat > README.md <<'EOF'
# The International Brain Laboratory (2021) from dandiset 000045

Tests the findings of [The International Brain Laboratory (2021)](https://doi.org/10.7554/eLife.63711),
"Standardized and reproducible measurement of decision-making in mice", on
[DANDI:000045](https://dandiarchive.org/dandiset/000045/0.211209.1413) at version 0.211209.1413. The
dataset holds one NWB file per behavioural session: 6615 sessions of 178 mice from seven
laboratories, from 2019-06-11 to 2020-03-23.

| Claim | Outcome |
|---|---|
| Cohort counts (206 started, 140 and 98 proficient) | Not reproduced |
| Days to basic proficiency (18.4 +- 13.0) | Partially reproduced |
| Days to proficiency differ across labs | Partially reproduced |
| Trials to basic proficiency (10.8 +- 8.6 thousand) | Partially reproduced |
| 80% of mice proficient within 40 days | Reproduced |
| Threshold and bias interquartile ranges during training | Partially reproduced |
| Absolute bias 9.8 and threshold 17.8 during training | Reproduced |
| Variability across mice falls with training | Reproduced |
| Early sessions predict slow learners (53%) | Not reproduced |
| Easy-trial errors at proficiency (9.5%) | Partially reproduced |
| Threshold and bias at proficiency | Reproduced (rests on an assumption) |
| No lab difference in medians, basic task | Reproduced |
| No lab difference in variances, basic task | Reproduced |
| Trial duration 468 ms | Partially reproduced |
| Trials per session 719 | Partially reproduced |
| Naive Bayes cannot identify the lab | Reproduced |
| Positive control with time zone | Reproduced |
| Random Forest and Logistic Regression | Blocked: too large |
| Institutions link to the code's labs | Reproduced |
| Choice consistency within labs, basic task | Reproduced |
| Choice and bias-shift consistency, full task | Partially reproduced |
| Looser proficiency criterion | Partially reproduced |
| First full-task sessions similar across labs | Not reproduced |
| Block prior used from the first full sessions | Reproduced |
| Training time to full proficiency | Partially reproduced |
| Bias shift largest at 0% (28.5%) | Reproduced |
| Bias shift does not differ across labs | Reproduced |
| Threshold unchanged by block | Reproduced |
| Lapses change with block | Partially reproduced |
| Bias shifts with block | Partially reproduced |
| Per-block parameters similar across labs | Reproduced |
| Classifier on full-task parameters at chance | Reproduced |
| Choice model weights | Reproduced |
| History weights higher in the full task | Reproduced |
| Choice model accuracy | Reproduced |
| Model weights similar across labs | Not reproduced |
| Win-stay lose-switch | Reproduced |
| Updating largest after low contrast | Reproduced |
| Session-end criterion | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The files carry no training status, so proficiency is recomputed from the trials by the criteria
of the paper's Appendix 1. The dataset begins on 2019-06-11, so training time is counted only for the
138 mice whose history starts at the first training stage. The same mice are used for the analyses
at proficiency. Problems found in the data:

- one session is deposited under two mice;
- the sessions before 2019-06-11 are missing;
- there is no training status;
- start times hold local clocks labelled UTC;
- `probabilityLeft` in basic-task sessions is not a block probability;
- some trial stop times are not in seconds.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/ibl-2021-02.yaml`](../../attempts/ibl-2021-02.yaml).

Checks made in the notebook:

- counts of mice, sessions and trials by lab and protocol;
- the coding of choices against stimulus side and feedback;
- the contrast and block values by protocol;
- the clock of the trial events, from the order of stimulus onset, go cue and response, and from
  choices following the stimulus side on easy trials;
- start times against the rig's own clock and against the labs' time zones;
- session durations;
- a search for sessions deposited twice.

- `ibl_2021.ipynb`: the analysis. It takes about 30 minutes, ten of them streaming the 6615 files.
- `ibl_behavior.py`: streaming the sessions, the trial coding, the psychometric fit, the
  recomputed training status, the lab tests and the lab classifier. Other notebooks on this
  dandiset can import it.
EOF
cd ../.. && python tools/entry.py all entries/ibl-2021 2>&1 | tail -4; date -u
```

```
Installed kernelspec registry-ibl-2021 in executed/ibl-2021/.venv/share/jupyter/kernels/registry-ibl-2021
0 error(s)
pass  ibl_2021.ipynb  (1761 s)
Sat Dec 12 03:25:08 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && python - <<'EOF' > exec_out2.txt
import nbformat
nb=nbformat.read('executed/ibl-2021/ibl_2021.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    print('=====',c.metadata.get('tags',[]))
    for o in c.outputs:
        if o.output_type=='stream': print(o.text[:6000])
        elif o.output_type=='error': print('ERROR',o.ename,o.evalue)
EOF
diff exec_out.txt exec_out2.txt; cd  && python tools/entry.py handover entries/ibl-2021 2>&1 | tail -3; ls executed/ibl-2021/handover; date -u
```

```
95,96c95,96
< 0ea61fbc-f1c2-41ab-bff3-7eef9e45ecb9  CSHL_015  churchlandlab  2019-07-15T16:59:43+00:00  _iblrig_tasks_biasedChoiceWorld5.1.0            562  2.302731e+18
< 5e45deab-73d7-4b00-a196-1b394b9855d1  CSHL_013  churchlandlab  2019-07-15T16:59:43+00:00  _iblrig_tasks_biasedChoiceWorld5.1.0            562  2.302731e+18
---
> 0ea61fbc-f1c2-41ab-bff3-7eef9e45ecb9  CSHL_015  churchlandlab  2019-07-15T16:59:43+00:00  _iblrig_tasks_biasedChoiceWorld5.1.0            562 -3.214267e+18
> 5e45deab-73d7-4b00-a196-1b394b9855d1  CSHL_013  churchlandlab  2019-07-15T16:59:43+00:00  _iblrig_tasks_biasedChoiceWorld5.1.0            562 -3.214267e+18
195d194
< 
367d365
< 
487c485
< lr: 0.89 s per subsample; 2000 subsamples x 5 seeds = 2.5 h
---
> lr: 0.88 s per subsample; 2000 subsamples x 5 seeds = 2.5 h
489c487
< rf: 8.42 s per subsample; 2000 subsamples x 5 seeds = 23.4 h
---
> rf: 8.34 s per subsample; 2000 subsamples x 5 seeds = 23.2 h
wrote executed/ibl-2021/handover
ibl-2021.yaml
[... 3 more lines not kept]
```

**Agent**

Outputs match the first run apart from the timing cell. Updating the record's timing numbers to the final run.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('make_record.py').read()
s=s.replace("Logistic Regression 0.89 s and Random Forest 8.42 s per subsample, so 2000\n  subsamples under five seeds take about 2.5 h and 23.4 h","Logistic Regression 0.88 s and Random Forest 8.34 s per subsample, so 2000\n  subsamples under five seeds take about 2.5 h and 23.2 h")
assert "8.34 s" in s
open('make_record.py','w').write(s)
EOF
. work/bin/activate && python make_record.py && cd  && python tools/entry.py check entries/ibl-2021 2>&1 | tail -2 && grep -n "8.34\|: " attempts/ibl-2021-02.yaml | grep -v "^\S*:\s*[a-z_]*:" | head -5; grep -c "—" attempts/ibl-2021-02.yaml entries/ibl-2021/README.md entries/ibl-2021/ibl_behavior.py; grep -ci "rather" attempts/ibl-2021-02.yaml entries/ibl-2021/README.md entries/ibl-2021/ibl_behavior.py entries/ibl-2021/ibl_2021.ipynb; python tools/entry.py run entries/ibl-2021 2>&1 | tail -2; date -u
```

```
39
0 error(s)
4:- archive: dandi
24:- what: Lab numbers (Lab 1 to Lab 7) and time zones of the seven laboratories, as the claims file header
29:- claim: cohort-counts
46:- claim: fig2g-days-to-proficiency
67:- claim: fig2g-days-differ-across-labs
attempts/ibl-2021-02.yaml:0
entries/ibl-2021/README.md:0
entries/ibl-2021/ibl_behavior.py:0
attempts/ibl-2021-02.yaml:0
entries/ibl-2021/README.md:0
entries/ibl-2021/ibl_behavior.py:0
entries/ibl-2021/ibl_2021.ipynb:0
pass  ibl_2021.ipynb  (1761 s, reused)
reused the executed copies of 2026-12-12 03:25 UTC: nothing the run reads has changed since (hash 4eed03d60429). Nothing was executed and no environment was built; --fresh runs it again.
Sat Dec 12 03:25:52 UTC 2026
```

**Agent**

The notebook's header and summary use bold labels, which the style rule forbids. Removing them and running once more.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import re
s=open('nb_src.py').read()
n0=s.count('**')
s=re.sub(r'\*\*(Dataset version\.|Claims\.|What the dataset holds\.|Seeds\.)\*\*', r'\1', s)
s=s.replace('# **How the analysis differs from the paper\'s.**','# How the analysis differs from the paper\'s:')
s=s.replace('# **What was found about the dataset.**','# What was found about the dataset:')
left=[m for m in re.findall(r'\*\*[^*]+\*\*', s) if not m.startswith('**Result:')]
print(n0, s.count('**'), left)
open('nb_src.py','w').write(s)
EOF
. work/bin/activate && python build_nb.py nb_src.py entries/ibl-2021/ibl_2021.ipynb && cd  && python tools/entry.py all entries/ibl-2021 2>&1 | tail -2; python tools/entry.py handover entries/ibl-2021 2>&1 | tail -1; date -u
```

```
94 82 ['**f))\nfits = pd.DataFrame(fits).sort_values(["subject_id", "day"])\nfits["lab_number"] = fits.subject_id.map(sid_info.lab_number)\nfor v in ["bias", "threshold"]:\n    fits[v + "_f"] = fits.groupby("subject_id")[v].transform(lambda s: s.rolling(3, center=True, min_periods=1).median())\nprint("day fits:", len(fits), "; with six or more signed contrasts:", fits.threshold.notna().sum(), "; mice:", fits.subject_id.nunique())\nrows = []\nfor filt in ["_f", ""]:\n    for later in ["a: days 11-40", "b: all later days"]:\n        early = fits[fits.day <= 9]\n        late = fits[(fits.day >= 10) & ((fits.day <= 39) if later.startswith("a") else True)]\n        q = lambda s: (np.nanpercentile(s, 25), np.nanpercentile(s, 75))\n        rows.append(dict(filter="median 3" if filt else "none", thereafter=later,\n                         thr_early=q(early["threshold" + filt]), thr_late=q(late["threshold" + filt]),\n                         bias_early=q(early["bias" + filt]), bias_late=q(late["bias" + filt]),\n                         n_early=early["threshold" + filt].notna().sum(), n_late=late["threshold" + filt].notna().sum()))\niq = pd.DataFrame(rows)\nfor c in ["thr_early", "thr_late", "bias_early", "bias_late"]:\n    iq[c] = iq[c].apply(lambda v: f"{v[0]:.1f} to {v[1]:.1f}")\nprint(iq.to_string(index=False))\nprint("expected threshold 12-29 then 11-23 (+-10%), bias -5.2 to 7.1 then -5.6 to 6.5 (+-10%)")\nprint("threshold range (all fits): %.1f to %.1f; bias range %.1f to %.1f" % (fits.threshold.min(), fits.threshold.max(), fits.bias.min(), fits.bias.max()))\n\n# %% md\n# **', '** At best (median filter, all later days), four of the eight bounds are within tolerance. The threshold range goes from 11.4 to 25.0 in days 1-10 to 11.4 to 23.2 later; the upper bound for days 1-10 is outside tolerance (25.0 against 29 +- 2.9). The bias ranges are wider than the paper\'s: -10.0 to 6.7 in days 1-10 and -8.6 to 7.6 later. The threshold range after day 10 is narrower than in days 
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && python - <<'EOF' > exec_out3.txt
import nbformat
nb=nbformat.read('executed/ibl-2021/ibl_2021.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    print('=====',c.metadata.get('tags',[]))
    for o in c.outputs:
        if o.output_type=='stream': print(o.text[:6000])
        elif o.output_type=='error': print('ERROR',o.ename,o.evalue)
EOF
diff exec_out2.txt exec_out3.txt | grep -v "e+18" | head; cd  && sed -i 's/runtime_minutes: 30/runtime_minutes: 30/' entries/ibl-2021/entry.yaml && python tools/entry.py check entries/ibl-2021 | tail -1; ls entries/ibl-2021; date -u
```

```
95,96c95,96
---
194a195
> 
377d377
< 
485c485
< lr: 0.88 s per subsample; 2000 subsamples x 5 seeds = 2.5 h
---
> lr: 0.88 s per subsample; 2000 subsamples x 5 seeds = 2.4 h
0 error(s)
README.md
__pycache__
entry.yaml
ibl_2021.ipynb
ibl_behavior.py
requirements.in
requirements.lock.txt
Sat Dec 12 03:55:47 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/take about 2.5 h and 23.2 h/take about 2.4 h and 23.2 h/' make_record.py && grep -c "2.4 h and 23.2" make_record.py && . work/bin/activate && python make_record.py && cd  && rm -rf entries/ibl-2021/__pycache__ && python tools/entry.py run entries/ibl-2021 | tail -1 && python tools/entry.py check entries/ibl-2021 | tail -1; date -u
```

```
1
39
reused the executed copies of 2026-12-12 03:55 UTC: nothing the run reads has changed since (hash 81f5704688fe). Nothing was executed and no environment was built; --fresh runs it again.
0 error(s)
Sat Dec 12 03:56:00 UTC 2026
```

**Agent**

I've finished the attempt; the record is `attempts/ibl-2021-02.yaml` and the entry is `entries/ibl-2021`. The entry passes `check` and a clean run (`all`, 1736 s), and the handover package is built. Of 39 claims, 18 were reproduced, 14 partially reproduced and 6 not reproduced; 1 is blocked as too large. Nothing is committed.

I saw no earlier attempt's results. The claims file does mention attempt ibl-2021-01 twice: the lab-link claim says that attempt's author added it, and the file cites "answers of 2026-10-22". That reveals the earlier attempt's existence and some method choices, but no results.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| cohort-counts | not reproduced (178 / 115 / 79 mice against 206 / 140 / 98) |
| fig2g-days-to-proficiency | partially reproduced (mean 19.3, s.d. 12.0 and max 57 match; min 4 against 3) |
| fig2g-days-differ-across-labs | partially reproduced (p = 0.016, not < 0.001) |
| fig2s1-trials-to-proficiency | partially reproduced |
| fig2h-proportion-learned-40-days | reproduced (0.74) |
| fig2bc-threshold-bias-iqr | partially reproduced (4 of 8 bounds) |
| fig2-abs-bias-threshold-during-training | reproduced |
| fig2s2-variability-decreases | reproduced |
| early-sessions-predict-slow-learners | not reproduced |
| fig3c-easy-errors-basic | partially reproduced |
| fig3de-threshold-bias-basic | reproduced (rests on an assumption) |
| fig3cde-no-lab-difference-medians, -variances | reproduced |
| fig3s2a-trial-duration, fig3s2b-trials-per-session | partially reproduced |
| fig3f-classifier-chance-basic, fig3f-positive-control, lab-link | reproduced |
| fig3s3-other-classifiers | blocked, too_large (about 2.4 h for Logistic Regression and 23 h for Random Forest, timed in the notebook) |
| fig3s1a-choice-consistency-basic | reproduced |
| fig3s1bc-choice-consistency-full | partially reproduced (choice consistency p = 0.024) |
| fig3s4-looser-criterion | partially reproduced |
| fig3s5-first-full-sessions | not reproduced (4 of 7 Kruskal-Wallis p < 0.05) |
| fig3s5a-prior-used-from-first-sessions | reproduced |
| full-task-training-time | partially reproduced (means match, spread does not) |
| fig4cd, fig4de, fig4f, fig4fi, fig4j | reproduced |
| fig4gh-lapses-change-with-block, fig4i-bias-shifts-with-block | partially reproduced (directions hold, p bounds not reached with 61 mice) |
| fig5cf, fig5dg, fig5s2-glm-accuracy, fig5s1b, fig5s1c | reproduced |
| fig5s2-weights-similar-across-labs | not reproduced (6 of 19 tests p < 0.05) |
| session-end-criteria | not reproduced (6613 sessions against 10,903) |

**2. The dataset, assumptions and questions**

- **Same session under two mice (critical).** CSHL_013 and CSHL_015 each hold the session of 2019-07-15 16:59:43, with the same rig timestamp and identical trials. I left out both copies. A verifier still has to confirm the critical rating.
- **Missing early sessions (major).** There are no sessions before 2019-06-11. 40 of the 178 mice start mid-training, and the dataset holds 6615 sessions where the paper counts 10,903.
- **No training status (major).** The files don't record which mice and sessions reached proficiency. I recomputed it from the trials using the paper's criteria (Appendix 1).
- **Minor problems:**
  - `session_start_time` holds each rig's local time labelled UTC.
  - `probabilityLeft` in basic-task sessions is not a block probability.
  - Nine sessions have trial stop times that are not in seconds.
  - In 16 sessions the rig's session-end trial number falls beyond the last trial.
- **Assumption.** I used only the 138 mice whose history starts at the first training stage, because only for them is the proficiency session found the real first one. fig3de is marked `assumed: true` because with all mice it would be partially reproduced.
- **Question for the paper's authors** (a `methods_unavailable` finding): how was the slow-learner Random Forest decoder built? The paper describes it in one sentence and its repository has no code for it.
- I asked a reader no questions.

**3. Protocol gaps**

1. The claims file of a blind repeat carries the earlier author's link claim and "answers". I did nothing about it beyond reporting it here.
2. A `too_large` estimate has to come from the notebook, yet the protocol says not to run the computation. I timed a few subsamples in a notebook cell and extrapolated.
3. Running five seeds multiplies the cost of heavy random analyses, which is what made fig3s3 too large. The protocol doesn't allow checking seed sensitivity on a reduced run. I blocked the claim.
4. "Count each recording once" doesn't say which copy to keep when the subject is unknown. I left out both.
5. `measured` is defined only for when several readings match. When none did, I recorded the best-matching reading for fig2g and fig2s1, and the first-listed reading for the slow-learner claim; the notes say which.
6. `assumed` covers method choices, not a selection forced by missing data. I recorded the complete-history selection as a deviation and marked `assumed` only where it changed an outcome.
7. Many criteria define only "reproduced". I chose between partially and not reproduced using the protocol's general definitions.
8. The entry's README is part of the run hash, so editing it after a run forces another 30-minute run. Writing it before the first run would avoid that.

**4. Runtime and failures**

The session ran from 00:43 to 03:56 UTC. The notebook takes about 29 minutes, ten of them streaming the 6615 files. Three full runs passed, the last after cosmetic edits, with identical outputs apart from timing and a hash column. Nothing failed in the final runs. I developed against a cached pickle in `$TMPDIR`; the entry itself only streams.

## End of run

82 turns, 186 minutes, $7.48 at API prices, result: success.
