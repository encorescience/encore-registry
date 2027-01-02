# hermes-2022 · author · run 53135405424

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper docs docs/archives tools | head -150
```

```
<persisted-output>
Output too large (56.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2ac6724b-f357-4cad-9613-95ab6345a52b/tool-results/b6jujegdb.txt

Preview (first 2KB):
Fri Jan  1 12:20:25 UTC 2027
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
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/hermes-2022.yaml docs/archives/openneuro.md; ls -la paper entries/fouke-2025; wc paper/*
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
 "file_path": "claims/hermes-2022.yaml",
 "allow_large": true
}
```

```
1	# Claims for Hermes, Wu, Kerr & Wandell (2022), "Measuring brain beats: Cardiac-aligned fast
2	# functional magnetic resonance imaging signals", Human Brain Mapping 44:280,
3	# doi:10.1002/hbm.26128. The paper's data are in OpenNeuro ds004213 (the paper cites v1.0.0).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2027-01-01, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the version of record as served by PubMed Central (PMC9783469, JATS flattened to
8	# paper/10.1002-hbm.26128.txt), main text, Methods and figure legends, and the supplement
9	# (Appendix S1, PDF, Supplemental Figures 1 to 6 with legends, figures seen). Movies S1 and S2
10	# were not supplied; they show the responses of Figures 7 and 8 and no claim rests on them. No
11	# PDF of the main text was supplied, so main Figures 1 to 9 were not seen and no value is read
12	# from them. Quotes from the supplement are not in the main text file; the checker finds them
13	# when given a transcription of the supplement's legends.
14	#
15	# Code read: github.com/vistalab/BrainBeat, commit 7de86c289332d1e0dcd14df138befe0d20b5745e
16	# (2024-09-09), linked in the Data Availability Statement. No .m file changed after commit e5738f6
17	# (2022-10-31). It is MATLAB and needs vistasoft, SPM12 and bids-matlab. It has the scripts for
18	# every figure, and starts from intermediate files under derivatives/ (coregistration matrices,
19	# segmentations, SPM deformation fields). It lacks the processing of the resting-state scans
20	# before the averaged cardiac response (bb09 loads a finished average), the carotid flow curve of
[... 814 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls; ls entries claims attempts paper docs docs/archives tools entries/fouke-2025; wc paper/*; df -h . ; nproc; free -g
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md | tail -n +34; ls; ls claims papers entries/fouke-2025 tools; ls paper; wc paper/*; df -h . ; nproc; free -g; ls targets questions papers/datasets| head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; head -c 7000 attempts/fouke-2025-01.yaml; ls entries/fouke-2025; cat papers/datasets/hermes-2022.yaml papers/author-notes/hermes-2022.yaml; cat > $TMPDIR/ls.py <<'E'
import requests,json,os
q='{ snapshot(datasetId: "ds004213", tag: "1.0.1") { files(recursive: true) { filename size annexed id urls } } }'
f=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()["data"]["snapshot"]["files"]
json.dump(f,open(os.environ["TMPDIR"]+"/files.json","w"))
for x in f: print(x["size"],x["filename"])
E
python3 $TMPDIR/ls.py > $TMPDIR/files.txt || (pip list 2>/dev/null | head -50); wc -l $TMPDIR/files.txt; head -300 $TMPDIR/files.txt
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
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
fold -s -w 220 paper/*.txt | head -c 60000 | head -n 330
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.14 dev 2>&1 | tail -2; grep -n python $OLDPWD/protocol.lock $OLDPWD/entries/fouke-2025/entry.yaml | head; uv pip install -q -p dev/bin/python requests fsspec aiohttp numpy scipy pandas nibabel matplotlib nbformat nilearn 2>&1 | tail -3; dev/bin/python ls.py > files.txt; wc -l files.txt; cut -c1-160 files.txt | head -400
```

**Agent calls Bash**

```bash
cd  sed -n 30,140p paper/10.1002-hbm.26128.txt
```

**Agent calls Bash**

```bash
cd  sed -n 140,256p paper/10.1002-hbm.26128.txt | head -c 28000
```

```
<persisted-output>
Output too large (32.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2ac6724b-f357-4cad-9613-95ab6345a52b/tool-results/b247nh29v.txt

Preview (first 2KB):
499 files.txt
97 CHANGES
2659 README
712 dataset_description.json
385 .gitattributes
247 participants.json
83 participants.tsv
1223 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_bold.json
406921057 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_bold.nii.gz
82 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_recording-ECG2_physio.json
545679 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_recording-ECG2_physio.tsv.gz
82 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_recording-ECG3_physio.json
417352 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_recording-ECG3_physio.tsv.gz
81 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_recording-PPG_physio.json
14230 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_recording-PPG_physio.tsv.gz
81 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_recording-RESP_physio.json
[... 16 more lines not kept]
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=$TMPDIR/files.txt; awk '{print $2}' $F | sed -E 's/sub-[A-Za-z0-9]+/SUB/g; s/ses-[0-9]+/SES/g;s/run-[0-9]/RUN/g' | sort | uniq -c | sort -rn | head -150; grep -v "^.*derivatives" $F | grep -v physio | cut -c1-170 | head -120
```

```
10 derivatives/brainbeat/SUB/SES/SUB_SES_task-rest_acq-4mmFA48_RUN_codPPG.nii.gz
     10 derivatives/brainbeat/SUB/SES/SUB_SES_task-rest_acq-4mmFA48_RUN_PPGtrigResponse_std.nii.gz
     10 derivatives/brainbeat/SUB/SES/SUB_SES_task-rest_acq-4mmFA48_RUN_PPGtrigResponse_odd.nii.gz
     10 derivatives/brainbeat/SUB/SES/SUB_SES_task-rest_acq-4mmFA48_RUN_PPGtrigResponse_even.nii.gz
     10 derivatives/brainbeat/SUB/SES/SUB_SES_task-rest_acq-4mmFA48_RUN_PPGtrigResponseT.mat
     10 derivatives/brainbeat/SUB/SES/SUB_SES_task-rest_acq-4mmFA48_RUN_PPGtrigResponse.nii.gz
     10 derivatives/brainbeat/SUB/SES/SUB_SES_task-rest_acq-4mmFA48_RUN_AcpcXform_new.mat
     10 SUB/SES/func/SUB_SES_task-rest_acq-4mmFA48_RUN_recording-RESP_physio.tsv.gz
     10 SUB/SES/func/SUB_SES_task-rest_acq-4mmFA48_RUN_recording-RESP_physio.json
     10 SUB/SES/func/SUB_SES_task-rest_acq-4mmFA48_RUN_recording-PPG_physio.tsv.gz
     10 SUB/SES/func/SUB_SES_task-rest_acq-4mmFA48_RUN_recording-PPG_physio.json
     10 SUB/SES/func/SUB_SES_task-rest_acq-4mmFA48_RUN_bold.nii.gz
     10 SUB/SES/func/SUB_SES_task-rest_acq-4mmFA48_RUN_bold.json
      6 derivatives/surfaces/SUB/SES/T1w_rh_white_render.gii
      6 derivatives/surfaces/SUB/SES/T1w_lh_white_render.gii
      6 derivatives/spmSegmentation/SUB/SES/iy_SUB_SES_T1w.nii
      6 derivatives/freesurfer/SUB/SES/label/rh.aparc.DKTatlas.annot
      6 derivatives/freesurfer/SUB/SES/label/lh.aparc.DKTatlas.annot
      6 derivatives/freesurfer/SUB/SES/label/aparc.annot.DKTatlas.ctab
      6 derivatives/brainbeat/SUB/SES/wfSUB_SES_task-rest_acq-4mmFA48_RUN_codPPG.nii
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 60,112p paper/10.1002-hbm.26128.txt; pdftotext -v 2>&1 | head -1
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,os,urllib.request
T=os.environ["TMPDIR"]
f=json.load(open(T+"/files.json"))
for x in f:
    if x["filename"] in("CHANGES","README","dataset_description.json","participants.json","participants.tsv","sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_bold.json"): 
        print("=====",x["filename"],x["urls"][0]); print(urllib.request.urlopen(x["urls"][0]).read().decode())
E
```

```
===== CHANGES https://s3.amazonaws.com/openneuro.org/ds004213/CHANGES?versionId=boGJz8jU0uRbQYBMvloY2q7RqbqYiE8T
1.0.1 2022-10-31
  - Release with Human Brain Mapping publication
1.0.0 2022-07-15
  - Version 1

===== README https://s3.amazonaws.com/openneuro.org/ds004213/README?versionId=W_Ylq3ZD7JodA93vvdelLB790cmXXSwp
# Overview

This dataset is related to the following publication:

**Hermes D, Wu H, Kerr AB, Wandell BA (2022). Measuring brain beats: cardiac-aligned fast fMRI signals. Human Brain Mapping. https://doi.org/10.1002/hbm.26128**


The data consist of five subjects where we acquired Simultaneous MultiSlice (SMS) fMRI measurements to map brain wide cardiac-gated fMRI signal variations. Whole-brain fMRI data were acquired using several gradient echo EPI sequences with whole brain coverage. An SMS sequence was used with 4mm isotropic voxels, a flip angle of 48 degrees, TR = 250ms, TE = 11.6ms, FOV = 224x224 and 40 slices with multiband factor 8. This resulted in a slice acquisition time of 50 ms. A total of 878 volumes were acquired within a total scan duration of 220 sec. 

### Runs
For sub-3_ses-1, sub-4_ses-1, sub-5_ses-1, and sub-1_ses-2, there is a second run. In the second run, the acquisition direction was reversed to ensure that the slice acquisition order did not drive the results.

### Sessions
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL -o bb.tgz https://codeload.github.com/vistalab/BrainBeat/tar.gz/7de86c289332d1e0dcd14df138befe0d20b5745e && mkdir -p bb && tar xzf bb.tgz -C bb --strip-components 1 && find bb -type f | head -150 && wc -l bb/*.m bb/*/*.m | tail -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -E "derivatives|sourcedata|physio" $TMPDIR/files.txt | grep -vE "derivatives/figures|sub-[2345]/.*brainbeat|brainbeat/sub-[2-5]" | cut -c1-170; tail -3 $TMPDIR/files.txt
```

```
82 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_recording-ECG2_physio.json
545679 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_recording-ECG2_physio.tsv.gz
82 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_recording-ECG3_physio.json
417352 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_recording-ECG3_physio.tsv.gz
81 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_recording-PPG_physio.json
14230 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_recording-PPG_physio.tsv.gz
81 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_recording-RESP_physio.json
10352 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_recording-RESP_physio.tsv.gz
82 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-2_recording-ECG2_physio.json
557881 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-2_recording-ECG2_physio.tsv.gz
82 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-2_recording-ECG3_physio.json
499049 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-2_recording-ECG3_physio.tsv.gz
81 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-2_recording-PPG_physio.json
13954 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-2_recording-PPG_physio.tsv.gz
81 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-2_recording-RESP_physio.json
10854 sub-5/ses-1/func/sub-5_ses-1_task-rest_acq-4mmFA48_run-2_recording-RESP_physio.tsv.gz
82 sub-4/ses-1/func/sub-4_ses-1_task-rest_acq-4mmFA48_run-1_recording-ECG2_physio.json
642395 sub-4/ses-1/func/sub-4_ses-1_task-rest_acq-4mmFA48_run-1_recording-ECG2_physio.tsv.gz
82 sub-4/ses-1/func/sub-4_ses-1_task-rest_acq-4mmFA48_run-1_recording-ECG3_physio.json
601515 sub-4/ses-1/func/sub-4_ses-1_task-rest_acq-4mmFA48_run-1_recording-ECG3_physio.tsv.gz
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb; cat physio/physioGet.m bbeat/bbResponse2physio.m bbeat/bbCod2physio.m
```

```
function val = physioGet(phy,param,varargin)
% Get for physio parameters
%
%   val = physioGet(phy,param,varargin)
%
% Input:
%   phy:   Physiological data structure, including ppg and resp
%   param: Parameter to retrieve
% 
% Output:
%   val:  Return value
%
% Examples:
%   We should create a test physio file that we can load easily and then
%   write unit tests for the gets in this function.
%
% See also: physioSet, physioCreate
% 
% DH/Vistasoft Team Copyright Stanford 2014

[... 342 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb; cat physio/physioCreate.m external/calccod.m roi_labeling/bb_subs_rois.m roi_labeling/*.tsv scripts/bb01_ResponseFunction_BIDS.m
```

```
function p = physioCreate(varargin)
% Create a physiological data structure for heart and respiration
%
%  p = physioCreate(varargin)
%
% The heart beat is estimated with a photoplethysmogram
% The respiration is estimated with a breathing belt.
%
% Example:
%    p = physioCreate; %returns an empty structure
% 
%    p = physioCreate('filename',fname); 
% 
%    WORK WITH THE NIFTI STRUCTURE
%       enter the nifti structure loaded with
%       niftiRead, this assumes that you have the physio data as they come
%       from the CNI, and are named ni.filename_physio.tgz
%    p = physioCreate('nifti',ni); 
%       optional figure flag:
%    p = physioCreate('nifti',ni,'figure',f_flag) f_flag = 1 to add a figure
[... 776 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb; cat scripts/preprocessing/bb00_CreateROIs.m scripts/bb03_DKTatlasRender_Fig3D_Fig4.m
```

```
[~,dDir] = bbPath;

%
% ROIs were generated before BIDS conversion
%

%% Convert entire Freesurfer aseg.auto.mgz data to nifti in t1 space:

% clear all
% close all
% 

s = 6;
s_info = bb_subs(s);
subj = s_info.subj;

resample_type= 'weighted';

alignTo = fullfile(dDir,s_info.subj,s_info.anat,[s_info.anatName '.nii.gz']);
segmentFile = fullfile(dDir,s_info.subj,'freesurfer','mri','aseg.auto.mgz');
[... 686 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb; cat scripts/bb04_SVD.m scripts/bb06_SVDTimeWidthAmp.m
```

```
%
% This script runs the SVD for all individual subjects for the analysis in:
%
%%%%% Measuring brain beats: cardiac-aligned fast fMRI signals %%%%%
% Dora Hermes, Hua Wu, Adam Kerr, Brian Wandell
%
% There are some options for making figures to check the outputs that are
% not used for manuscript figures
%

clear all
close all

%% Data directory 

[~,dDir] = bbPath;

%% Get all relevant scans and PPG triggered response

sub_labels = {'1','2','3','4','5','1'}; 
[... 493 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb; cat scripts/bb05_SVD_AllSubs_Fig5_SuppFig4.m
```

```
% This script generates Figure 5 and Supplemental Figure 4 from the manuscript titled:
%
%%%%% Measuring brain beats: cardiac-aligned fast fMRI signals %%%%%
% Dora Hermes, Hua Wu, Adam Kerr, Brian Wandell
% 
%
%%%% We also calculated canonical heartbeat waveforms:
%
% 0: We did the SVD in bb04_SVD.m for all individual subjects, here we
%   test across subjects.
% 1: We take the individual subject principle components, resampled to the
% heartrate for all subjects.
% 2: Do a PCA to see how they replicate across subjects.
% 3: Run through the data to test how well each voxel is predicted by a
% combination of these two components.
% 4: Save the beta weights for the canonical PCs in a nifti in T1 space
%
% DH & BW 2018, vistalab

clear all
[... 421 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb; cat scripts/bb07_peaktimeMNI_Fig6.m scripts/bb08_peaktimeSubs_Fig7_Fig8.m
```

```
% This script generates Figure 6 from the manuscript titled:
%
% Measuring brain beats: cardiac-aligned fast fMRI signals
% Dora Hermes, Hua Wu, Adam B. Kerr, Brian Wandell
%


clear all
close all

%% Data directory 

[~,dDir] = bbPath;

%% Normalize PC1/PC2 and the slope, latency and width to MNI152

sub_labels = {'1','2','3','4','5','1'}; 
ses_labels = {'1','1','1','1','1','2'}; 
acq_labels = {'4mmFA48','4mmFA48','4mmFA48','4mmFA48','4mmFA48','4mmFA48'};
run_nrs = {1,1,1,1,1,1};
[... 508 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb; cat scripts/bb09_restingStatefMRI_Fig9.m scripts/bb10*.m scripts/bb11*.m scripts/bb12*.m
```

```
% This script makes Figure 8 from:
%
%%%%% Measuring brain beats: cardiac-aligned fast fMRI signals %%%%%
% Dora Hermes, Hua Wu, Adam Kerr, Brian Wandell
%
%

clear all
close all

%% Data directory 

[~,dDir] = bbPath;

%% Get the average responses across subjects

sub_labels = {'09','10','21','29','32'}; 

dkt_table = readtable('dkt_areas.tsv','FileType','text','Delimiter','\t','TreatAsEmpty',{'N/A','n/a'});
dkt_table_surface = readtable('dkt_areas_surface.tsv','FileType','text','Delimiter','\t','TreatAsEmpty',{'N/A','n/a'});
[... 571 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb; cat scripts/bb01_ResponseFunction_halfdata_SuppFigS5.m scripts/bb02_OverlayR2MNI_Fig2J.m scripts/bb02_OverlayR2Anat_Fig2.m legacy/literature/Bianciardi_Test_OurScans.m
```

```
%% How well do we do with less data?

% this script runs through code to test whether less data would give
% similar estimated curves


% dependency: spm (spm_bsplinc)


%% Set base data directory 

clear all
close all

[~,dDir] = bbPath;


%% Preprocess increasingly more data and get PPG time series and calculate COD

sub_labels = {'1','2','3','4','5','1'}; 
[... 701 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb; cat bbeat/bbGet.m bbeat/bbOverlay* visualization/bbOverlayTimeseriesAnat.m scripts/preprocessing/bb00_Coreg.m bbeat/bbGetVoxelTimeseries.m | head -700
```

```
cat: 'bbeat/bbOverlay*': No such file or directory
function val = bbGet(ni,param,varargin)
% Get value from BB (Brain beat) structure
%
%    val = bbGet(ni, param, varargin)
%
% The brain beat project tries to measure fMRI signals at a high rate and
% then understand which aspects of the response vary with the heart beat
% and sometimes with the respiratory cycle.
%
% The heart beat is measured with a Plethysmograph based on light and worn
% by the subject on their index finger.  So GE calls it a Photo
% Plethysmograph (PPG).
% (http://en.wikipedia.org/wiki/Plethysmograph) 
%
% We also have subjects wear a breathing belt to record their respiration.
%
%
% Inputs:
%   ni    - a nifti 4D file with the imaging data over time (niftiRead)
[... 662 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; mkdir -p dv; cat > dv/a.py <<'E'
import json,os,time,io,gzip,requests,numpy as np,nibabel as nib,scipy.io as sio
T=os.environ["TMPDIR"]
F={x["filename"]:x for x in json.load(open(T+"/files.json"))}
def get(n): r=requests.get(F[n]["urls"][0]);r.raise_for_status();return r.content
t=time.time()
n="sub-1/ses-1/func/sub-1_ses-1_task-rest_acq-4mmFA48_run-1"
b=get(n+"_bold.nii.gz");print(len(b),time.time()-t)
im=nib.Nifti1Image.from_bytes(gzip.decompress(b));print(time.time()-t);print(im.header)
for k in("PPG","RESP"):
    print(get(n+f"_recording-{k}_physio.json")); d=gzip.decompress(get(n+f"_recording-{k}_physio.tsv.gz"));print(len(d.split()),d[:80])
n="derivatives/brainbeat/sub-1/ses-1/sub-1_ses-1_task-rest_acq-4mmFA48_run-1"
for s in("_AcpcXform_new.mat","_PPGtrigResponseT.mat","_pc12.mat"):
    m=sio.loadmat(io.BytesIO(get(n+s)));print({k:(v.shape,v if v.size<60 else '') for k,v in m.items() if k[0]!='_'})
for s in("_PPGtrigResponse.nii.gz","_codPPG.nii.gz","_codPPG_lessData.nii.gz","_combineSegm.nii.gz","_r_DKTatlas_aseg.nii.gz","_space-T1w_canoPc1Weights.nii"):
    x=get(n+s);x=gzip.decompress(x) if s.endswith("gz") else x
    i=nib.Nifti1Image.from_bytes(x);print(s,i.shape,i.header.get_data_dtype(),i.header["descrip"]);print(i.affine,i.header["pixdim"])
for k in F:
    if "physio.json" in k: print(k.split("/")[-1],get(k).decode().replace("\n",""))
for n in [k for k in F if k.endswith("bold.nii.gz")]:
    r=requests.get(F[n]["urls"][0],headers={"Range":"bytes=0-9999"}).content
    import zlib;h=nib.Nifti1Header.from_fileobj(io.BytesIO(zlib.decompressobj(31).decompress(r)[:348]))
    print(n,h["dim"][:5],h["pixdim"][:5],h["slice_duration"],h["descrip"])
E
dev/bin/python dv/a.py
```

```
Fri Jan  1 12:21:29 UTC 2027
406637152 5.34905481338501
7.305904150009155
<class 'nibabel.nifti1.Nifti1Header'> object, endian='<'
sizeof_hdr      : 348
data_type       : b''
db_name         : b''
extents         : 0
session_error   : 0
regular         : b''
dim_info        : 57
dim             : [  4  56  56  40 879   1   1   1]
intent_p1       : 0.0
intent_p2       : 0.0
intent_p3       : 0.0
intent_code     : none
datatype        : float32
bitpix          : 32
slice_start     : 0
pixdim          : [1.   4.   4.   4.   0.25 1.   1.   1.  ]
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/hermes-2022 && cat > entries/hermes-2022/brainbeat.py <<'E'
"""Loading and measures for OpenNeuro ds004213 (Hermes, Wu, Kerr & Wandell, 2022, doi:10.1002/hbm.26128).

Everything is read into memory from the pinned snapshot 1.0.1; nothing is written to disk.

Where the methods come from. The names in brackets ([PEAKS], [RESPONSE], [R2], [CYCLE], [SIGN], [REGIONS],
[MODEL]) are those of the opening comment of claims/hermes-2022.yaml, which cites the paper's Methods and the
paper's code (github.com/vistalab/BrainBeat at commit 7de86c2, MATLAB). "bb04_SVD.m" and the like are files of
that code. The code is not run or imported here: each function is a Python version of the lines it names.
"""
import gzip
import io
import json
import time
import warnings
from functools import lru_cache

import nibabel as nib
import numpy as np
import requests
import scipy.io as sio
from scipy import signal as sg

DATASET, TAG = "ds004213", "1.0.1"
SCANS = [("1", "1"), ("2", "1"), ("3", "1"), ("4", "1"), ("5", "1"), ("1", "2")]  # order of the code's figures
NAMES = ["S1", "S2", "S3", "S4", "S5", "S1 ses-2"]
RUN2 = [("3", "1"), ("4", "1"), ("5", "1"), ("1", "2")]  # scans with a second run
RS = ["IRIS009", "IRIS010", "IRIS021", "IRIS029", "IRIS032"]
SHAPE = (56, 56, 40)
STEP = 0.05  # s, slice acquisition time (Methods, Functional MRI)
T = np.round(np.arange(-10, 41) * STEP, 3)  # -0.5 to 2 s (bbResponse2physio.m)
TC = np.linspace(-0.5, 1.5, 128)  # heartbeat cycle axis (bb03, bb05)


# ---------------------------------------------------------------- files
@lru_cache(None)
def files(tag=TAG):
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
    for k in range(5):
        try:
            r = requests.post("https://openneuro.org/crn/graphql", json={"query": q % (DATASET, tag)}, timeout=60)
            return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}
        except Exception:
            if k == 4:
                raise
            time.sleep(3 * (k + 1))


def read(name, tag=TAG):
    """The bytes of one file of the snapshot, from its pinned address."""
    for k in range(5):
        try:
            r = requests.get(files(tag)[name]["urls"][0], timeout=300)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == 4:
                raise
            time.sleep(3 * (k + 1))


def nii(name):
    b = read(name)
    return nib.Nifti1Image.from_bytes(gzip.decompress(b) if name.endswith(".gz") else b)


def mat(name):
    return sio.loadmat(io.BytesIO(read(name)))


def base(sub, ses, run=1):
    return f"sub-{sub}/ses-{ses}/func/sub-{sub}_ses-{ses}_task-rest_acq-4mmFA48_run-{run}"


def deriv(sub, ses, run=1, pre=""):
    return f"derivatives/brainbeat/sub-{sub}/ses-{ses}/{pre}sub-{sub}_ses-{ses}_task-rest_acq-4mmFA48_run-{run}"


def flat(vol):
    """Voxels of a functional volume in MATLAB's order, so that volumes and responses share one index."""
    return np.asarray(vol).reshape(-1, *np.shape(vol)[3:], order="F")


def xform(sub, ses, run=1):
    """Functional voxel (0-based) to T1 mm. The stored matrix takes MATLAB's 1-based voxel numbers."""
    m = mat(deriv(sub, ses, run) + "_AcpcXform_new.mat")["acpcXform_new"]
    one = np.eye(4)
    one[:3, 3] = 1
    return m @ one


# ---------------------------------------------------------------- physiology, [PEAKS]
def physio(sub, ses, run, kind):
    """Samples and sampling rate of one recording (PPG, RESP, ECG2, ECG3)."""
    n = f"{base(sub, ses, run)}_recording-{kind}_physio"
    return np.array(gzip.decompress(read(n + ".tsv.gz")).split(), float), json.loads(read(n + ".json"))


def to_scan(x, fs, nvol, tr=0.25):
    """The last TR x volumes seconds: the recording ends with the scan (physioCreate.m)."""
    return x[-int(round(nvol * tr * fs)):]


def lowpass(x, fs, order=3):
    """5 Hz low-pass, forward and backward. order=3: third-order Butterworth (Methods). order="buttord": the order
    and cut-off MATLAB's buttord gives for 3 dB at 5 Hz and 60 dB at 0.1 of Nyquist above it (physioGet.m)."""
    wp = 5 * 2 / fs
    if order == "buttord":
        ws = min(1 - 0.001 * 2 / fs, wp + 0.1)
        a, b = np.tan(np.pi * wp / 2), np.tan(np.pi * ws / 2)
        order = int(np.ceil(np.log10((10**6 - 1) / (10**0.3 - 1)) / (2 * np.log10(b / a))))
        wp = 2 / np.pi * np.arctan(b / (10**6 - 1) ** (1 / (2 * order)))
    b, a = sg.butter(order, wp)
    return sg.filtfilt(b, a, x, padlen=3 * (len(a) - 1))


def find_peaks(x, dist):
    """MATLAB's findpeaks with minpeakdistance: a peak within dist samples of a higher one is dropped."""
    return sg.find_peaks(x, distance=int(round(dist)) + 1)[0]


def period(x, fs, maxlag):
    """Lag of the highest local peak of the autocorrelation, in s (physioGet.m, acf.m)."""
    x = x - x.mean()
    n = int(maxlag * fs)
    f = np.fft.rfft(x, 2 * len(x))
    ac = np.fft.irfft(np.abs(f) ** 2)[: n + 1] / np.sum(x**2)
    p = sg.find_peaks(ac[1:])[0]
    return (p[np.argmax(ac[1:][p])] + 1) / fs


def peaks(x, fs, order=3, maxlag=5, twice=False):
    """Peak times in s, with the first sample at 1/fs as in the code. twice: the ECG is filtered before the
    autocorrelation too, so it passes the filter twice (physioGet.m)."""
    if twice:
        x = lowpass(x, fs, order)
    return (find_peaks(lowpass(x, fs, order), 0.7 * period(x, fs, maxlag) * fs) + 1) / fs


# ---------------------------------------------------------------- cardiac aligned response, [RESPONSE] and [R2]
def weights(on, timing, nvol, step, tr, t):
    """For one slice, which volume is sampled at each time after each peak: beats x times, -1 where none."""
    grid0 = np.round((np.arange(nvol) * tr + timing) / step).astype(int)
    inv = np.full(int(round(nvol * tr / step)) + 200, -1)
    inv[grid0] = np.arange(nvol)
    c = np.round(on / step).astype(int)[:, None] + np.round(t / step).astype(int)[None]
    return inv[c]


def response(data, on, timing, tr=0.25, step=STEP, t=T, pre=0.5, post=2.0):
    """Mean response to all, odd and even peaks, in percent of the mean signal. data: x, y, slice, volume.
    The first three volumes are left out of the trend and the mean, and no peak used reaches them."""
    nvol = data.shape[3]
    last = timing.max() + (nvol - 1) * tr
    on = on[(on - pre > 1) & (on + post < last)]
    v = np.arange(1, nvol + 1.0)
    X = np.c_[np.ones(nvol), v]
    P = np.linalg.pinv(X[3:])
    out = np.full((3, data.shape[0] * data.shape[1], data.shape[2], len(t)), np.nan, np.float32)
    for s in range(data.shape[2]):
        y = data[:, :, s].reshape(-1, nvol, order="F").astype(float)
        m = y[:, 3:].mean(1, keepdims=True)
        with np.errstate(all="ignore"):
            y = 100 * (y - (y[:, 3:] @ P.T) @ X.T) / m
        idx = weights(on, timing[s], nvol, step, tr, t)
        for k, sel in enumerate((slice(None), slice(0, None, 2), slice(1, None, 2))):
            ii = idx[sel]
            W = np.zeros((nvol, len(t)))
            for j in range(len(t)):
                g = ii[:, j][ii[:, j] >= 0]
                np.add.at(W[:, j], g, 1)
            n = W.sum(0)
            with np.errstate(all="ignore"):
                out[k, :, s] = (y @ W) / n
    return out.reshape(3, -1, len(t), order="F"), len(on)


def cod(pred, obs, axis=-1):
    """100 (1 - sum (obs - pred)^2 / sum obs^2), relative to zero, missing points left out (calccod.m)."""
    with np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        ok = np.isfinite(pred) & np.isfinite(obs)
        r = np.where(ok, (obs - pred) ** 2, 0).sum(axis) / np.where(ok, obs**2, 0).sum(axis)
        return np.where(np.isfinite(r), 100 * (1 - r), np.nan)


def reliability(odd, even):
    """[R2] of the odd response against the even one, negative values set to 0 (bbCod2physio.m)."""
    return np.maximum(cod(odd.astype(float), even.astype(float)), 0)  # NaN stays NaN
E
cat > $TMPDIR/dv/b.py <<'E'
import sys,time;sys.path.insert(0,"entries/hermes-2022")
from brainbeat import *
from concurrent.futures import ThreadPoolExecutor
a=json.loads(read(base("1","1")+"_bold.json"));
for s in SCANS+[(x[0],x[1]) for x in RUN2]: pass
def j(a): return json.loads(read(base(*a)+"_bold.json"))
al=[(*s,1) for s in SCANS]+[(*s,2) for s in RUN2]
for a in al: print(a,np.round(j(a)["SliceTiming"][:6],3), {k:v for k,v in j(a).items() if k!="SliceTiming"})
for a in al:
    nv=879 if a in(("1","1",1),("2","1",1)) else 878
    x,m=physio(*a,"PPG");y=to_scan(x,100,nv)
    p3,pb=peaks(y,100),peaks(y,100,"buttord")
    print(a,len(x),"start json",m["StartTime"],"calc",-(len(x)-len(y))/100,"range",x.min(),x.max(),"period",period(y,100,5),"n",len(p3),len(pb),"bpm",60*len(p3)/(nv*.25), "maxdiff" ,np.abs(p3-pb).max() if len(p3)==len(pb) else None)
t=time.time();a=("1","1",1)
im=nii(base(*a)+"_bold.nii.gz");d=np.asarray(im.dataobj);print(d.shape,time.time()-t)
tm=np.array(j(a)["SliceTiming"]);y=to_scan(physio(*a,"PPG")[0],100,879)
A=[flat(np.asarray(nii(deriv(*a)+f"_PPGtrigResponse{k}.nii.gz").dataobj)) for k in("","_odd","_even")]
C=flat(np.asarray(nii(deriv(*a)+"_codPPG.nii.gz").dataobj))
for o in(3,"buttord"):
    t=time.time();r,n=response(d,peaks(y,100,o),tm);print(o,n,time.time()-t)
    for k in range(3): print(k,np.nanmax(np.abs(r[k]-100*A[k])),np.nanmedian(np.abs(r[k]-100*A[k])), np.isnan(r[k]).any(1).sum(),np.isnan(A[k]).any(1).sum(), np.nanmedian([np.corrcoef(r[k][i],A[k][i])[0,1] for i in np.where(C>.5)[0][:500]]))
    R=reliability(r[1],r[2]);print("R2",np.nanmax(np.abs(R-100*C)),(R>50).sum(),(C>.5).sum(),np.isnan(R).sum(),np.isnan(C).sum())
E
time $TMPDIR/dev/bin/python $TMPDIR/dv/b.py
```

```
('1', '1', 1) [0.   0.15 0.05 0.2  0.1  0.  ] {'TaskName': 'rest', 'RepetitionTime': 0.25, 'SliceEncodingDirection': 'k', 'FlipAngle': 48, 'MultibandAccelerationFactor': 8}
('2', '1', 1) [0.   0.15 0.05 0.2  0.1  0.  ] {'TaskName': 'rest', 'RepetitionTime': 0.25, 'SliceEncodingDirection': 'k', 'FlipAngle': 48, 'MultibandAccelerationFactor': 8}
('3', '1', 1) [0.   0.15 0.05 0.2  0.1  0.  ] {'TaskName': 'rest', 'RepetitionTime': 0.25, 'SliceEncodingDirection': 'k', 'FlipAngle': 48, 'MultibandAccelerationFactor': 8}
('4', '1', 1) [0.   0.15 0.05 0.2  0.1  0.  ] {'TaskName': 'rest', 'RepetitionTime': 0.25, 'SliceEncodingDirection': 'k', 'FlipAngle': 48, 'MultibandAccelerationFactor': 8}
('5', '1', 1) [0.   0.15 0.05 0.2  0.1  0.  ] {'TaskName': 'rest', 'RepetitionTime': 0.25, 'SliceEncodingDirection': 'k', 'FlipAngle': 48, 'MultibandAccelerationFactor': 8}
('1', '2', 1) [0.   0.15 0.05 0.2  0.1  0.  ] {'TaskName': 'rest', 'RepetitionTime': 0.25, 'SliceEncodingDirection': 'k', 'FlipAngle': 48, 'MultibandAccelerationFactor': 8}
('3', '1', 2) [0.   0.15 0.05 0.2  0.1  0.  ] {'TaskName': 'rest', 'RepetitionTime': 0.25, 'SliceEncodingDirection': 'k', 'FlipAngle': 48, 'MultibandAccelerationFactor': 8}
('4', '1', 2) [0.   0.15 0.05 0.2  0.1  0.  ] {'TaskName': 'rest', 'RepetitionTime': 0.25, 'SliceEncodingDirection': 'k', 'FlipAngle': 48, 'MultibandAccelerationFactor': 8}
('5', '1', 2) [0.   0.15 0.05 0.2  0.1  0.  ] {'TaskName': 'rest', 'RepetitionTime': 0.25, 'SliceEncodingDirection': 'k', 'FlipAngle': 48, 'MultibandAccelerationFactor': 8}
('1', '2', 2) [0.   0.15 0.05 0.2  0.1  0.  ] {'TaskName': 'rest', 'RepetitionTime': 0.25, 'SliceEncodingDirection': 'k', 'FlipAngle': 48, 'MultibandAccelerationFactor': 8}
('1', '1', 1) 26110 start json -41.35 calc -41.35 range -18.0 50.0 period 1.23 n 180 180 bpm 49.14675767918089 maxdiff 0.010000000000019327
('2', '1', 1) 25783 start json -38.08 calc -38.08 range -2048.0 1992.0 period 0.82 n 268 267 bpm 73.1740614334471 maxdiff None
('3
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/hermes-2022/brainbeat.py <<'E'


SUBSETS = [120, 240, 480, 720, None]  # volumes: the last 30, 60, 120, 180 s and the whole scan (bb01 halfdata)


def load_scan(arg):
    """Read one SMS scan and reduce it: responses and R2 with both filter orders, R2 of parts of the scan, R2 with
    the peaks shifted in time (a chance level), and what is needed to check the scan."""
    (sub, ses, run), seeds = arg
    im = nii(base(sub, ses, run) + "_bold.nii.gz")
    data = np.asarray(im.dataobj)
    js = json.loads(read(base(sub, ses, run) + "_bold.json"))
    timing, tr, nvol = np.array(js["SliceTiming"]), float(im.header["pixdim"][4]), data.shape[3]
    raw, meta = physio(sub, ses, run, "PPG")
    x = to_scan(raw, meta["SamplingFrequency"], nvol, tr)
    o = dict(scan=(sub, ses, run), shape=data.shape, tr=tr, tr_json=js["RepetitionTime"], timing=timing, affine=im.affine,
             descrip=im.header["descrip"].item().decode(), first=flat(data[..., 0]).astype(np.float32),
             mean=flat(data[..., 3:].mean(3)).astype(np.float32), ppg=x, ppg_raw=raw, ppg_meta=meta, dur=nvol * tr)
    for key, order in (("m", 3), ("c", "buttord")):
        on = peaks(x, 100, order)
        r, n = response(data, on, timing, tr)
        o[key] = dict(peaks=on, resp=r[0], odd=r[1], even=r[2], used=n, R2=reliability(r[1], r[2]))
        sub_R2 = []
        for N in SUBSETS[:-1]:
            xs = to_scan(x, 100, N, tr)
            rs, _ = response(data[..., -N:], peaks(xs, 100, order), timing, tr)
            sub_R2.append(reliability(rs[1], rs[2]))
        o[key]["sub_R2"] = np.array(sub_R2 + [o[key]["R2"]])
    on, o["null"] = o["m"]["peaks"], []
    for seed in seeds:  # every beat moved by its own random amount, up to one cycle
        j = np.sort(on + np.random.default_rng(seed).uniform(0, o["dur"] / len(on), len(on)))
        rs, _ = response(data, j[j < o["dur"]], timing, tr)
        o["null"].append(reliability(rs[1], rs[2]).astype(np.float32))
    return o
E
cat > $TMPDIR/dv/c.py <<'E'
import sys,time,pickle,os;sys.path.insert(0,"entries/hermes-2022")
from brainbeat import *
import resource
i=int(sys.argv[1]);al=[(*s,1) for s in SCANS]+[(*s,2) for s in RUN2]
for k in range(i,10,3):
    t=time.time();o=load_scan((al[k],[1] if k<6 else []));pickle.dump(o,open(os.environ["TMPDIR"]+f"/red{k}.pkl","wb"))
    C=100*flat(np.asarray(nii(deriv(*al[k])+"_codPPG.nii.gz").dataobj))
    print(al[k],round(time.time()-t,1),"R2>50",(o["m"]["R2"]>50).sum(),(o["c"]["R2"]>50).sum(),(C>50).sum(),"maxdiff",np.nanmax(np.abs(o["c"]["R2"]-C)),"null",[(n>50).sum() for n in o["null"]],resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,flush=True)
E
export OPENBLAS_NUM_THREADS=1; for i in 0 1 2; do $TMPDIR/dev/bin/python $TMPDIR/dv/c.py $i & done; 
cat > $TMPDIR/dv/v.py <<'E'
import sys;sys.path.insert(0,"entries/hermes-2022")
from brainbeat import *
a,b=files("1.0.0"),files("1.0.1")
print(len(a),len(b));print("only 1.0.0",sorted(set(a)-set(b))[:60]);print("only 1.0.1",sorted(set(b)-set(a))[:60]);print("differ",[k for k in a if k in b and a[k]["id"]!=b[k]["id"]][:60])
def key(f): return f["id"]
import collections
d=collections.defaultdict(list)
for k,f in b.items(): d[f["size"],f["id"]].append(k)
# duplicates
u=collections.defaultdict(list)
for k,f in b.items():
    if f["size"]>3000: u[f["urls"][0]].append(k)
print("dup urls",[v for v in u.values() if len(v)>1]);print(b["sub-1/ses-1/func/sub-1_ses-1_task-rest_acq-4mmFA48_run-1_bold.nii.gz"])
print(requests.post("https://openneuro.org/crn/graphql",json={"query":'{dataset(id:"ds004213"){snapshots{tag created}}}'}).json())
E
$TMPDIR/dev/bin/python $TMPDIR/dv/v.py; wait; date -u
```

```
487 499
only 1.0.0 []
only 1.0.1 ['derivatives/spmSegmentation/sub-1/ses-1/iy_sub-1_ses-1_T1w.nii', 'derivatives/spmSegmentation/sub-1/ses-1/y_sub-1_ses-1_T1w.nii', 'derivatives/spmSegmentation/sub-1/ses-2/iy_sub-1_ses-2_T1w.nii', 'derivatives/spmSegmentation/sub-1/ses-2/y_sub-1_ses-2_T1w.nii', 'derivatives/spmSegmentation/sub-2/ses-1/iy_sub-2_ses-1_T1w.nii', 'derivatives/spmSegmentation/sub-2/ses-1/y_sub-2_ses-1_T1w.nii', 'derivatives/spmSegmentation/sub-3/ses-1/iy_sub-3_ses-1_T1w.nii', 'derivatives/spmSegmentation/sub-3/ses-1/y_sub-3_ses-1_t1w.nii', 'derivatives/spmSegmentation/sub-4/ses-1/iy_sub-4_ses-1_T1w.nii', 'derivatives/spmSegmentation/sub-4/ses-1/y_sub-4_ses-1_T1w.nii', 'derivatives/spmSegmentation/sub-5/ses-1/iy_sub-5_ses-1_T1w.nii', 'derivatives/spmSegmentation/sub-5/ses-1/y_sub-5_ses-1_T1w.nii']
differ ['CHANGES', 'README', 'dataset_description.json']
dup urls [['derivatives/figures/Figure2_sub-1_ses-1_task-rest_acq-4mmFA48_run-1_PosMM-1_-41_-65_StraightSinus.png', 'derivatives/figures/Figure2_sub-1_ses-1_task-rest_acq-4mmFA48_run-1_PosMM-1_-8_21_Subarachnoid.png']]
{'filename': 'sub-1/ses-1/func/sub-1_ses-1_task-rest_acq-4mmFA48_run-1_bold.nii.gz', 'size': 406637152, 'annexed': True, 'id': 'SHA256E-s406637152--3020f2fe80230204e90fdcfd9de6f3bb823e61727fd8c6460fdac436891c0dca.nii.gz', 'urls': ['https://s3.amazonaws.com/openneuro.org/ds004213/sub-1/ses-1/func/sub-1_ses-1_task-rest_acq-4mmFA48_run-1_bold.nii.gz?versionId=8mZerjIa7gdmZOVlWqQ.PH.g_ZCnvz1t']}
{'data': {'dataset': {'snapshots': [{'tag': '1.0.0', 'created': '2022-07-15T16:38:13.000Z'}, {'tag': '1.0.1', 'created': '2022-10-31T02:30:40.000Z'}]}}, 'extensions': {'openneuro': {'version': '5.14.0'}}}
('3', '1', 1) 19.0 R2>50 7655 7710 7710 maxdiff 0.000999960323477822 null [np.int64(1)] 1.776948
('1', '1', 1) 21.8 R2>50 9367 9336 9336 maxdiff 0.0009832443500847887 null [np.int64(9)] 1.778216
('2', '1', 1) 22.6 R2>50 4213 4472 4472 maxdiff 0.0012488552443068457 null [np.int64(15)] 1.778188
('1', '2',
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dv/f.py <<'E'
import sys,os;sys.path.insert(0,"entries/hermes-2022")
from brainbeat import *
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
fs=[k for k in files() if "derivatives/figures" in k and k.endswith("png")]
def m(pat,out,nc):
    L=[k for p in pat for k in fs if p in k];print(out,len(L))
    nr=-(-len(L)//nc);fig,ax=plt.subplots(nr,nc,figsize=(4*nc,4*nr),squeeze=False)
    for a in ax.flat:a.axis("off")
    for a,k in zip(ax.flat,L):
        a.imshow(plt.imread(io.BytesIO(read(k))),cmap="gray");a.set_title(k.split("/")[-1][-48:],fontsize=7)
    plt.tight_layout();plt.savefig(os.environ["TMPDIR"]+"/"+out,dpi=80);plt.close()
m(["PosMM"],"f2.png",4)
m(["Figure3D","Figure4C","Figure4D","Figure5AB","Figure5D","Figure9AB","Figure9D","S4B","S2_","S3_","S6_","S1_"],"f3.png",4)
m(["Figure2A","Figure2J","Figure6A","Figure6B","Figure78_subj1","Figure78_subj2"],"f6.png",4)
print([k for k in fs])
E
$TMPDIR/dev/bin/python $TMPDIR/dv/f.py | cut -c1-600
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dv/g.py <<'E'
import sys,os,pickle;sys.path.insert(0,"entries/hermes-2022")
from brainbeat import *
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
for s in SCANS[:3]:
    i=SCANS.index(s);o=pickle.load(open(os.environ["TMPDIR"]+f"/red{i}.pkl","rb"))
    L=flat(np.asarray(nii(deriv(*s)+"_codPPG_lessData.nii.gz").dataobj))*100
    for k,N in enumerate([4,3,2,1,0]): print(s,N,np.nanmax(np.abs(o["c"]["sub_R2"][k]-L[:,N])),(o["m"]["sub_R2"][k]>50).sum(),(L[:,N]>50).sum(),np.isnan(L[:,N]).sum())
    # coregistration: compare f header and xform; T1 alignment under both conventions
    X=xform(*s);f=nii(deriv(*s,pre="f")+"_codPPG.nii");print("f header - X",np.abs(f.affine-X).max())
    for j,(ss) in enumerate(["_codPPG.nii.gz"]):pass
    seg=flat(np.asarray(nii(deriv(*s)+"_combineSegm.nii.gz").dataobj));dkt=flat(np.asarray(nii(deriv(*s)+"_r_DKTatlas_aseg.nii.gz").dataobj))
    print("seg",np.unique(seg,return_counts=True));print("dkt n",len(np.unique(dkt)),[(l,(dkt==l).sum()) for l in(4,43,24,14,15,1002,2002,1026,1035,2035,1034,2034)])
    print("veno xyz bbox", s)
n=[k for k in files() if k.startswith("derivatives/rs_fmri")];print(read("derivatives/rs_fmri/participants.tsv").decode())
for r in RS:
    a=nii(f"derivatives/rs_fmri/sub-{r}/avgGatedSignalNormalizedPercentage.nii.gz");sg_=nii(f"derivatives/rs_fmri/sub-{r}/fs_aparc_resampled.nii.gz");t=mat(f"derivatives/rs_fmri/sub-{r}/avgTimes.mat")
    d=np.asarray(a.dataobj);q=np.asarray(sg_.dataobj);tt=t["interpTimesNormalizedC"].ravel()
    print(r,a.shape,a.header["pixdim"][:5],d.dtype,sg_.shape,{k:v.shape for k,v in t.items() if k[0]!="_"},tt[:4],tt[-3:],"nan",np.isnan(d).mean(),np.nanpercentile(d,[0,1,50,99,100]),[(l,(q==l).sum()) for l in(4,43,1035,2035,1002)],len(np.unique(q)))
E
$TMPDIR/dev/bin/python $TMPDIR/dv/g.py
```

```
f2.png 8
f3.png 12
f6.png 12
['derivatives/figures/Figure1_sub-1_ses-1_SignalTraces.png', 'derivatives/figures/Figure1_sub-49_SignalTracesSlice.png', 'derivatives/figures/Figure2A_sub-1_ses-1_task-rest_acq-4mmFA48_run-1_orient1_slice-1.png', 'derivatives/figures/Figure2J_MNI_Axial4_vCOD.png', 'derivatives/figures/Figure2J_MNI_Coronal12_vCOD.png', 'derivatives/figures/Figure2J_MNI_Saggital1_vCOD.png', 'derivatives/figures/Figure2_sub-1_ses-1_task-rest_acq-4mmFA48_run-1_PosMM-1_-30_-15_PosteriorGM.png', 'derivatives/figures/Figure2_sub-1_ses-1_task-rest_acq-4mmFA48_run-1_PosMM-1_-41_-65_StraightSinus.png', 'derivatives/figu
```

```
('1', '1') 4 0.0023139080212009056 864 864 0
('1', '1') 3 0.0017871749146358695 1521 1521 0
('1', '1') 2 0.0017398040123128844 5460 5604 0
('1', '1') 1 0.0016487910088014424 8724 8676 0
('1', '1') 0 0.001955185143975413 9367 9336 0
f header - X 6.73805232054292e-06
seg (array([0., 1., 2., 3., 4., 5.]), array([103122,   7931,   7149,    420,   6550,    268]))
dkt n 105 [(4, np.int64(193)), (43, np.int64(143)), (24, np.int64(22)), (14, np.int64(22)), (15, np.int64(25)), (1002, np.int64(49)), (2002, np.int64(40)), (1026, np.int64(50)), (1035, np.int64(98)), (2035, np.int64(96)), (1034, np.int64(21)), (2034, np.int64(13))]
veno xyz bbox ('1', '1')
('2', '1') 4 0.0016302261351626157 192 400 0
('2', '1') 3 0.0007595613255695355 1062 960 0
('2', '1') 2 0.0029178000985901065 2134 2114 0
('2', '1') 1 0.0026300718923399913 3334 3256 0
('2', '1') 0 0.002069696373441232 4213 4472 0
f header - X 3.775176338649544e-06
seg (array([0., 1., 2., 3., 4., 5.]), array([106899,   7805,   6168,    313,   4006,    249]))
dkt n 104 [(4, np.int64(118)), (43, np.int64(113)), (24, np.int64(17)), (14, np.int64(15)), (15, np.int64(21)), (1002, np.int64(43)), (2002, np.int64(27)), (1026, np.int64(57)), (1035, np.int64(96)), (2035, np.int64(102)), (1034, np.int64(21)), (2034, np.int64(15))]
veno xyz bbox ('2', '1')
('3', '1') 4 0.0007572748374373717 504 526 0
('3', '1') 3 0.0008328438644400471 2207 2171 0
[... 21 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f6.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat >> entries/hermes-2022/brainbeat.py <<'E'


# ---------------------------------------------------------------- curves, [CYCLE] and [SIGN]
def to_cycle(y, cycle, axis="code"):
    """Curves (..., T) on the heartbeat axis TC (-0.5 to 1.5 cycles, 128 points).
    axis="code": the samples from -0.5 to 1.5 cycles are stretched onto the whole axis (bb03, bb04). When a cycle is
    longer than 1 s the response starts at -0.5 s, later than -0.5 cycle, and time zero lands before 0 on the axis.
    axis="true": the curve is read at TC x cycle seconds, so 0 is the PPG peak; missing before -0.5 s."""
    s = (T >= -0.5 * cycle) & (T <= 1.5 * cycle)
    x = np.linspace(T[s][0], T[s][-1], 128) if axis == "code" else TC * cycle
    y = np.asarray(y, float)
    out = np.apply_along_axis(lambda v: np.interp(x, T[s], v[s]), -1, y)
    if axis == "true":
        out[..., (x < T[s][0] - 1e-9) | (x > T[s][-1] + STEP)] = np.nan
    return out


def true_time(u, cycle):
    """A time on the code's axis as the true fraction of the cycle from the PPG peak."""
    s = (T >= -0.5 * cycle) & (T <= 1.5 * cycle)
    return (T[s][0] + (np.asarray(u) + 0.5) / 2 * (T[s][-1] - T[s][0])) / cycle


def extremum(y, t, lo=-0.5, hi=0.5):
    """[SIGN] of curves (..., t): -1 local minimum, +1 local maximum, 0 flat; the time of that extremum between lo and
    hi; the steepest slope, signed (bb06_SVDTimeWidthAmp.m)."""
    y = np.atleast_2d(y)
    d = np.diff(y, axis=-1)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        up, down = np.nanmax(d, -1), np.nanmin(d, -1)
    slope = np.where(up > np.abs(down), up, down)
    w = (t >= lo) & (t < hi)
    yy = np.where(np.isfinite(y[:, w]), y[:, w], 0)
    i = np.where(slope < 0, np.argmin(np.where(np.isfinite(y[:, w]), yy, np.inf), -1),
                 np.argmax(np.where(np.isfinite(y[:, w]), yy, -np.inf), -1))
    tt = np.where(slope == 0, np.nan, t[w][i])
    return np.sign(slope), tt, slope


def amplitude(y, t, lo=-0.5, hi=0.5):
    w = (t > lo) & (t < hi)
    return np.nanmax(y[..., w], -1) - np.nanmin(y[..., w], -1)


# ---------------------------------------------------------------- regions, [REGIONS]
ZONES = {  # the ind_arterial column of roi_labeling/dkt_areas_surface.tsv, as Freesurfer label numbers less 1000
    "ACA": [[14, 26], [2], [23, 28], [10, 17, 25]],
    "PCA": [[16], [13, 21], [5, 7], [9, 11]],
    "MCA": [[35, 34], [18, 19, 20, 30], [31], [3, 8, 12, 15, 22, 24, 27, 29]],
}
LATVENT = [4, 43]
ZONE1 = [h + a for z in ZONES.values() for a in z[0] for h in (1000, 2000)]
ACC = [1002, 2002, 1026, 2026]  # caudal and rostral anterior cingulate, both hemispheres
INSULA = [1035, 2035]
GM, WM, VENT, CSF, VENO = 1, 2, 3, 4, 5  # classes of the combined segmentation (bb00_CreateROIs.m)
FIG2 = {"Sagittal sinus": (-1, -65, -20), "Straight sinus": (-1, -41, -65), "Subarachnoid": (-1, -8, 21),
        "Lateral ventricle": (-1, 43, -22), "PCA": (-1, -50, -49), "Basilar": (-1, 21, -86), "ACA": (-1, 75, -30),
        "Posterior GM": (-1, -30, -15)}  # roi_labeling/bb_subs_rois.m, mm in T1 space


def segment(sub, ses):
    """The two deposited segmentations in the functional grid: Freesurfer DKT labels and the combined classes."""
    return tuple(flat(np.asarray(nii(deriv(sub, ses) + s).dataobj)).astype(int)
                 for s in ("_r_DKTatlas_aseg.nii.gz", "_combineSegm.nii.gz"))


def region_curves(resp, dkt, labels, stat=np.mean):
    return np.array([stat(resp[dkt == l], 0) for l in labels])


def zone_curves(get):
    """Curves of the 12 zones: a zone is the mean of its areas' curves over both hemispheres. get(label) -> curve."""
    return {a: np.array([np.mean([get(h + l) for h in (1000, 2000) for l in z], 0) for z in zs])
            for a, zs in ZONES.items()}


# ---------------------------------------------------------------- the two component model, [MODEL]
def scaled(r, R2):
    """Each response over its largest absolute value, times R2 from 0 to 1 (bb04)."""
    with np.errstate(all="ignore"):
        k = R2[:, None] / 100
        return tuple((x / np.abs(x).max(1, keepdims=True) * k).astype(float) for x in (r["odd"], r["even"]))


def subject_svd(r, cycle, ncheck=20):
    """SVD of the odd responses of one scan; components on TC; variance explained in the even and odd responses."""
    s = (T >= -0.5 * cycle) & (T <= 1.5 * cycle)
    odd, even = (x[:, s] for x in scaled(r, r["R2"]))
    a = np.nan_to_num(odd - odd.mean(1, keepdims=True))
    w, u = np.linalg.eigh(a.T @ a)
    w, u = w[::-1], u[:, ::-1]
    x = np.linspace(T[s][0], T[s][-1], 128)
    comps = np.array([np.interp(x, T[s], u[:, k]) for k in range(3)])
    test, ev = np.nan_to_num(even), []
    for k in range(1, ncheck + 1):
        pred = a @ u[:, :k] @ u[:, :k].T
        ev.append(100 * (1 - ((test - pred) ** 2).sum() / (test**2).sum()))
    return dict(comps=comps, cv=np.array(ev), insample=100 * np.cumsum(w) / w.sum())


def canonical(comp_sets, n):
    """Second SVD over the first n components of each subject. PC1 is signed to peak after time zero and PC2 to have its
    trough near it (Supplemental Figure 4A); the sign is arbitrary in the SVD. Returns pcs (2, 128) and the share."""
    M = np.concatenate([c[:n] for c in comp_sets]).T
    u, s, _ = np.linalg.svd(M, full_matrices=False)
    pc = (u * s).T[:2]
    w = (TC > -0.5) & (TC < 0.5)
    pc[0] *= np.sign(pc[0][(TC > 0) & (TC < 0.4)].mean())
    pc[1] *= -np.sign(pc[1][w][np.argmax(np.abs(pc[1][w]))])
    return pc, 100 * s**2 / (s**2).sum()


def fit_model(r, cycle, pc):
    """Regress each odd response on the canonical components (no intercept) and test on the even one (bb05)."""
    s = (T >= -0.5 * cycle) & (T <= 1.5 * cycle)
    odd, even = (x[:, s] for x in scaled(r, r["R2"]))
    x = np.linspace(T[s][0], T[s][-1], 128)
    Y = np.array([np.interp(T[s], x, p) for p in pc]).T
    beta = odd @ np.linalg.pinv(Y).T
    with np.errstate(all="ignore"):
        rel = np.sqrt(((even - beta @ Y.T) ** 2).sum(1)) / np.sqrt(((even - odd) ** 2).sum(1))
    sign, time_, slope = np.zeros(len(beta)), np.full(len(beta), np.nan), np.zeros(len(beta))
    ok = np.isfinite(beta).all(1) & (np.abs(beta).sum(1) > 0)
    sign[ok], time_[ok], slope[ok] = extremum(beta[ok] @ pc, TC)
    return dict(beta=beta, rel=rel, zero=even.sum(1) == 0, fitR2=cod(beta @ Y.T, odd), sign=sign, time=time_, slope=slope)


# ---------------------------------------------------------------- MNI space
BB = np.array([[-90, -120, -60], [90, 96, 130]])  # mm, 1 mm voxels (bb02_OverlayR2MNI_Fig2J.m)
MNI_SHAPE = tuple(BB[1] - BB[0] + 1)


def mni_index(arg):
    """For each 1 mm MNI voxel, the functional voxel it takes its value from (nearest neighbour), -1 outside. Uses the
    deposited SPM12 deformation field (MNI to T1 mm) and the coregistration, as spm_run_norm does."""
    from scipy.ndimage import map_coordinates
    sub, ses = arg
    name = next(k for k in files() if k.startswith(f"derivatives/spmSegmentation/sub-{sub}/ses-{ses}/y_"))
    y = nii(name)
    F, inv = np.asarray(y.dataobj, np.float32).squeeze(), np.linalg.inv(y.affine)
    X = np.linalg.inv(xform(sub, ses))
    g = np.stack(np.meshgrid(*[np.arange(a, b + 1) for a, b in BB.T], indexing="ij"), -1).reshape(-1, 3)
    c = (g @ inv[:3, :3].T + inv[:3, 3]).T
    mm = np.stack([map_coordinates(F[..., k], c, order=1, cval=np.nan) for k in range(3)], 1)
    ijk = mm @ X[:3, :3].T + X[:3, 3]
    bad = ~np.isfinite(ijk).all(1)
    i = np.round(np.where(bad[:, None], -9, ijk)).astype(int)
    bad |= ((i < 0) | (i >= SHAPE)).any(1)
    return np.where(bad, -1, i[:, 0] + SHAPE[0] * (i[:, 1] + SHAPE[1] * i[:, 2])).astype(np.int32)


def to_mni(v, idx):
    return np.where(idx >= 0, np.asarray(v, np.float32)[idx], np.nan)


def reslice(vol, X, mm=4):
    """A functional map on a 4 mm grid in T1 space, trilinear (mrAnatResliceSpm in bb01 halfdata)."""
    from scipy.ndimage import map_coordinates
    inv = np.linalg.inv(X)
    g = np.stack(np.meshgrid(*[np.arange(a, b + 1, mm) for a, b in BB.T], indexing="ij"), -1).reshape(-1, 3)
    return map_coordinates(vol.reshape(SHAPE, order="F").astype(float), (g @ inv[:3, :3].T + inv[:3, 3]).T, order=1,
                           cval=np.nan)
E
cat > $TMPDIR/dv/d1.py <<'E'
import sys,os,pickle;sys.path.insert(0,"entries/hermes-2022")
from brainbeat import *
np.set_printoptions(precision=3,suppress=True,linewidth=170)
D=[pickle.load(open(os.environ["TMPDIR"]+f"/red{i}.pkl","rb")) for i in range(6)];S=[segment(*s) for s in SCANS]
for key in "mc":
    print("=====",key)
    cyc=[o["dur"]/len(o[key]["peaks"]) for o in D];print("cycle",cyc)
    for o,(dk,sg_),n in zip(D,S,NAMES):
        R=o[key]["R2"]>50;z=np.isin(dk,ZONE1);print(n,[(int((R&m).sum()),round(100*R[m].mean(),1)) for m in(sg_==5,sg_==3,sg_==4,z,sg_==1,sg_==0)])
    o=D[0];X=xform("1","1");r=o[key]
    for n,p in FIG2.items():
        i=np.round(np.linalg.inv(X)@[*p,1])[:3].astype(int);v=i[0]+56*(i[1]+56*i[2]);y=r["resp"][v]
        sgn,t,_=extremum(y,T,-.5*cyc[0],.5*cyc[0]);print(n,i,"R2",round(float(r["R2"][v]),1),"sign",sgn[0],"t",t[0],"amp",amplitude(y,T,-.5*cyc[0],.5*cyc[0]).round(2), "seg",S[0][0][v],S[0][1][v])
    for ax in("code","true"):
        reg={}
        for nm,f in dict(ACCa=lambda r,d,s:r[d==1002].mean(0),ACCb=lambda r,d,s:np.mean([r[d==l].mean(0) for l in ACC],0),veno=lambda r,d,s:r[s==5].mean(0),vent=lambda r,d,s:np.mean([r[d==l].mean(0) for l in LATVENT],0)).items():
            C=np.array([to_cycle(f(o[key]["resp"],*s),c,ax) for o,s,c in zip(D,S,cyc)]);reg[nm]=C
            M=np.nanmean(C,0);a,b,c_=extremum(M,TC);ea,eb,_=extremum(C,TC)
            d=np.diff(M);print(ax,nm,"mean sign",a[0],"t",b[0].round(3),"| each",ea,eb,"| fall/rise",np.nanmin(d).round(3),np.nanmax(d).round(3),"tfall",TC[np.nanargmin(d)].round(3))
        Z=[zone_curves(lambda l:to_cycle(o[key]["resp"][s[0]==l].mean(0),c,ax)) for o,s,c in zip(D,S,cyc)]
        for a in ZONES:
            A=np.array([amplitude(z[a],TC) for z in Z]);m=np.nanmean([z[a] for z in Z],0);e=extremum(m,TC)
            print(ax,a,"mean amp",A.mean(0),"amp of mean",amplitude(m,TC),"z1>z4",(A[:,0]>A[:,3]).sum(),"z1",A[:,0],"lowest",NAMES[A[:,0].argmin()],"own lowest z1",[NAMES[k] for k in range(6) if A[k].argmin()==0],"zone1 sign/t",e[0][0],e[1][0].round(3))
        print("corr zone1",np.corrcoef([np.nan_to_num(np.nanmean([z[a][0] for z in Z],0)) for a in ZONES])[np.triu_indices(3,1)])
E
time $TMPDIR/dev/bin/python $TMPDIR/dv/d1.py
```

```
/tmp/claude-1001/dv/d1.py:18: RuntimeWarning: Mean of empty slice
  M=np.nanmean(C,0);a,b,c_=extremum(M,TC);ea,eb,_=extremum(C,TC)
/tmp/claude-1001/dv/d1.py:18: RuntimeWarning: Mean of empty slice
  M=np.nanmean(C,0);a,b,c_=extremum(M,TC);ea,eb,_=extremum(C,TC)
/tmp/claude-1001/dv/d1.py:18: RuntimeWarning: Mean of empty slice
  M=np.nanmean(C,0);a,b,c_=extremum(M,TC);ea,eb,_=extremum(C,TC)
/tmp/claude-1001/dv/d1.py:18: RuntimeWarning: Mean of empty slice
  M=np.nanmean(C,0);a,b,c_=extremum(M,TC);ea,eb,_=extremum(C,TC)
/tmp/claude-1001/dv/d1.py:22: RuntimeWarning: Mean of empty slice
  A=np.array([amplitude(z[a],TC) for z in Z]);m=np.nanmean([z[a] for z in Z],0);e=extremum(m,TC)
/tmp/claude-1001/dv/d1.py:22: RuntimeWarning: Mean of empty slice
  A=np.array([amplitude(z[a],TC) for z in Z]);m=np.nanmean([z[a] for z in Z],0);e=extremum(m,TC)
/tmp/claude-1001/dv/d1.py:22: RuntimeWarning: Mean of empty slice
  A=np.array([amplitude(z[a],TC) for z in Z]);m=np.nanmean([z[a] for z in Z],0);e=extremum(m,TC)
/tmp/claude-1001/dv/d1.py:24: RuntimeWarning: Mean of empty slice
  print("corr zone1",np.corrcoef([np.nan_to_num(np.nanmean([z[a][0] for z in Z],0)) for a in ZONES])[np.triu_indices(3,1)])
/tmp/claude-1001/dv/d1.py:18: RuntimeWarning: Mean of empty slice
  M=np.nanmean(C,0);a,b,c_=extremum(M,TC);ea,eb,_=extremum(C,TC)
/tmp/claude-1001/dv/d1.py:18: RuntimeWarning: Mean of empty slice
  M=np.nanmean(C,0);a,b,c_=extremum(M,TC);ea,eb,_=extremum(C,TC)
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dv/d2.py <<'E'
import sys,os,pickle;sys.path.insert(0,"entries/hermes-2022")
from brainbeat import *
from scipy import stats
np.set_printoptions(precision=3,suppress=True,linewidth=170)
L=lambda i:pickle.load(open(os.environ["TMPDIR"]+f"/red{i}.pkl","rb"))
# ECG
for (a,b) in(("4","1"),("1","2")):
    o=[L(i) for i in range(6) if SCANS[i]==(a,b)][0]
    e2,e3=physio(a,b,1,"ECG2")[0],physio(a,b,1,"ECG3")[0];print(a,b,len(e2),len(e3),len(e2)/1000-len(o["ppg_raw"])/100)
    for od in(3,"buttord"):
        e=to_scan(e2,1000,o["shape"][3])-to_scan(e3,1000,o["shape"][3])
        for tw in(True,False):
            pe=peaks(e,1000,od,twice=tw);pp=peaks(o["ppg"],100,od)
            n=min(len(pe),len(pp));print(od,"twice",tw,len(pe),len(pp),pe[:3],pp[:3],pe[-2:],pp[-2:])
            d=pp[:n]-pe[:n];ci=stats.t.interval(.95,n-1,d.mean(),stats.sem(d));print("   mean",d.mean().round(4),"ci",np.round(ci,4),"sd",d.std(ddof=1).round(4),"range",d.min().round(3),d.max().round(3))
    # nearest pairing
for i in range(6):
    o=L(i);out=[]
    for k in "mc":
        p=o[k]["peaks"];h=[]
        for s in np.arange(1,p.max()+1e-9,20):
            b=p[(p>s)&(p<=s+20)];h.append(np.sqrt(np.mean((np.diff(b,2)*1000)**2)) if len(b)>2 else np.nan)
        out+=[np.nanmean(h),np.isnan(h).sum(),np.round(h,0)]
    print(NAMES[i],out)
o=L(4);d=np.array(read("sourcedata/sub-5/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_PPGData_raw.tsv").split(),float);tr=np.array(read("sourcedata/sub-5/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_PPGTrig_raw.tsv").split(),float)
print("raw same as physio",len(d),len(o["ppg_raw"]),np.array_equal(d,o["ppg_raw"]),"trig",len(tr),tr[:5],tr[-3:])
off=(len(d)-len(o["ppg"]))/100;P=period(o["ppg"],100,5);ours=o["m"]["peaks"]+off;rawp=peaks(d,100)
for nm,lo,hi in(("20s",230,250),("scan",off,1e9),("all",0,1e9)):
    for q,x in(("ours",ours if nm!="all" else rawp),("scanner",tr/100)):
        x=x[(x>=lo)&(x<=hi)];v=np.diff(x);print(nm,q,len(x),"short",(v<.7*P).sum(),"long>1.5P",(v>1.5*P).sum(),"sd",v.std(ddof=1).round(3),"range",v.min(),v.max())
for i in range(6):
    o=L(i);a,b=SCANS[i];x,m=physio(a,b,1,"RESP");y=to_scan(x,25,o["shape"][3])
    for od in(3,"buttord"):
        p=peaks(y,25,od,maxlag=20);v=np.diff(p);t=p[1:];h=v[t<=o["dur"]/2].mean(),v[t>o["dur"]/2].mean();print("resp",NAMES[i],od,len(p),"range",v.min().round(2),v.max().round(2),"cv",(v.std(ddof=1)/v.mean()).round(3),"halves",np.round(h,2),"ratio",(h[1]/h[0]).round(3),"period",period(y,25,20))
E
$TMPDIR/dev/bin/python $TMPDIR/dv/d2.py & 
cat > $TMPDIR/dv/d3.py <<'E'
import sys,os,pickle;sys.path.insert(0,"entries/hermes-2022")
from brainbeat import *
from scipy import stats
np.set_printoptions(precision=3,suppress=True,linewidth=170)
L=lambda i:pickle.load(open(os.environ["TMPDIR"]+f"/red{i}.pkl","rb"))
D=[L(i) for i in range(6)];D2=[L(i) for i in range(6,10)];X={}
for key in "mc":
    a=np.array([[100*(r>50).mean() for r in o[key]["sub_R2"]] for o in D]);c=np.array([[(r>50).sum() for r in o[key]["sub_R2"]] for o in D])
    print(key,"(a)",a.mean(0),"(c)",(c/c[:,-1:]).mean(0));B=[];C=[]
    for o2 in D2:
        s=o2["scan"][:2];o=D[SCANS.index(s)];x1,x2=xform(*s,1),xform(*s,2);f2=reslice(o2[key]["R2"],x2)
        b=[];q=[]
        for r in o[key]["sub_R2"]:
            f=reslice(r,x1);b.append((f>50).sum()/(f2>50).sum());ok=np.isfinite(f)&np.isfinite(f2);q.append(stats.spearmanr(f[ok],f2[ok])[0])
        B.append(b);C.append(q)
    B,C=np.array(B),np.array(C);print("(b)",B.mean(0),B.std(0,ddof=1));print(B);print("rho",C.mean(0),C.std(0,ddof=1));print(C)
# slice timing of run 2
for o in D2+[D[SCANS.index(x)] for x in RUN2]:
    print(o["scan"],"affine z",o["affine"][:3,2],"det",np.linalg.det(o["affine"][:3,:3]))
E
$TMPDIR/dev/bin/python $TMPDIR/dv/d3.py; wait
```

```
m (a) [0.539 1.221 3.184 4.856 5.637] (c) [0.086 0.208 0.551 0.852 1.   ]
(b) [0.046 0.13  0.438 0.745 0.905] [0.051 0.118 0.142 0.152 0.178]
[[0.007 0.167 0.521 0.851 1.078]
 [0.075 0.058 0.385 0.791 0.895]
 [0.    0.016 0.266 0.519 0.662]
 [0.103 0.279 0.582 0.817 0.983]]
rho [0.475 0.582 0.72  0.756 0.765] [0.097 0.106 0.047 0.034 0.039]
[[0.514 0.66  0.729 0.751 0.759]
 [0.51  0.543 0.746 0.787 0.801]
 [0.332 0.45  0.651 0.709 0.714]
 [0.546 0.676 0.754 0.775 0.787]]
c (a) [0.529 1.042 3.234 4.872 5.69 ] (c) [0.088 0.176 0.552 0.844 1.   ]
(b) [0.038 0.094 0.435 0.747 0.892] [0.039 0.076 0.15  0.17  0.178]
[[0.009 0.163 0.567 0.919 1.078]
 [0.071 0.055 0.365 0.781 0.854]
 [0.    0.006 0.257 0.512 0.664]
 [0.071 0.152 0.551 0.776 0.972]]
rho [0.477 0.564 0.724 0.752 0.767] [0.096 0.099 0.034 0.041 0.038]
[[0.522 0.663 0.725 0.754 0.76 ]
 [0.513 0.542 0.747 0.791 0.804]
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dv/d4.py <<'E'
import sys,os,pickle,time;sys.path.insert(0,"entries/hermes-2022")
from brainbeat import *
import warnings;warnings.simplefilter("ignore")
from concurrent.futures import ThreadPoolExecutor
np.set_printoptions(precision=3,suppress=True,linewidth=190)
key=sys.argv[1]
D=[pickle.load(open(os.environ["TMPDIR"]+f"/red{i}.pkl","rb")) for i in range(6)];S=[segment(*s) for s in SCANS]
cyc=[o["dur"]/len(o[key]["peaks"]) for o in D]
t0=time.time()
V=[subject_svd(o[key],c) for o,c in zip(D,cyc)]
print("cv2",[v["cv"][1].round(1) for v in V],"in",[v["insample"][1].round(1) for v in V],"ncomp>70",[int(np.argmax(v["cv"]>70))+1 for v in V])
print("deposited cv2",[float(mat(deriv(*s)+"_pc12.mat")["all_pred_acc"][1,0]).__round__(4) for s in SCANS])
with ThreadPoolExecutor(3) as ex: IDX=list(ex.map(mni_index,SCANS))
print("idx",time.time()-t0,[(i>=0).mean().round(3) for i in IDX])
# validate against wf
w=np.asarray(nii(deriv(*SCANS[0],pre="wf")+"_codPPG.nii").dataobj);mine=to_mni(D[0]["c"]["R2"]/100,IDX[0]).reshape(MNI_SHAPE)
print("wf shape",w.shape,MNI_SHAPE,"nan",np.isnan(w).mean(),np.isnan(mine).mean());ok=np.isfinite(w)&np.isfinite(mine);print("equal",(np.abs(w-mine)[ok]<2e-5).mean(),"corr",np.corrcoef(w[ok],mine[ok])[0,1])
M={}
for n in(2,3):
    pcall,share=canonical([v["comps"] for v in V[:5]],n);print("n",n,"share top2",share[:2].sum(),share[:3])
    c=[np.abs(np.corrcoef([v["comps"][k] for v in V[:5]])[np.triu_indices(5,1)]) for k in range(2)];print("abs corr pc1",c[0].min(),c[0].mean(),"pc2",c[1].min(),c[1].mean())
    m=[]
    for i in range(6):
        sub=SCANS[i][0];pc,_=canonical([V[k]["comps"] for k in range(5) if SCANS[k][0]!=sub],n);f=fit_model(D[i][key],cyc[i],pc);f["true"]=true_time(f["time"],cyc[i]);m.append(f)
    M[n]=m
    print("rel<1 %",[round(100*(f["rel"][~f["zero"]]<1).sum()/(~f["zero"]).sum(),1) for f in m],"nan",[int(np.isnan(f["rel"][~f["zero"]]).sum()) for f in m])
    if n==3:
        for i in range(6):
            g=lambda s:np.asarray(nii(deriv(*SCANS[i])+f"_space-T1w_{s}.nii").dataobj).ravel(order="F")
            on=g("modelOnset");a=m[i]["time"]*100;ok=np.isfinite(on)&np.isfinite(a)&(D[i][key]["R2"]>50);print(NAMES[i],"onset diff vs deposited (R2>50)",np.abs(on-a)[ok].max(),np.median(np.abs(on-a)[ok]),"relRMSE dep",round(100*(g("canoPc12RelRMSE")[g("canoPc12ZeroModel")!=1]<1).mean(),1))
    for tk in("time","true"):
        # native
        for i in range(6):
            f=m[i];R=D[i][key]["R2"];dk,sg_=S[i];ijk=np.array(np.unravel_index(np.arange(len(R)),SHAPE,order="F"));x=(xform(*SCANS[i])@np.r_[ijk,np.ones((1,len(R)))])[0]
            left=x<(5 if i in(1,2) else 10);rel=(R>=50)&(sg_>0);neg=f["slope"]<0;pos=f["slope"]>0;t=f[tk];md=lambda q:(np.median(t[q]).round(3) if q.any() else np.nan,int(q.sum()))
            z1=np.isin(dk,ZONE1);lv=np.isin(dk,LATVENT)
            a=rel&left
            sep=(np.median(t[rel&left&neg&(t>0)])-np.median(t[rel&left&neg&(t<0)]))*cyc[i]*1000;sA=(np.median(t[a&neg&(sg_==5)])-np.median(t[a&neg&z1]))*cyc[i]*1000
            print(tk,NAMES[i],"min L z1",md(a&neg&z1),"veno",md(a&neg&(sg_==5)),"both",md(rel&neg&z1),md(rel&neg&(sg_==5)),"max L lv",md(a&pos&lv),"csf",md(a&pos&(sg_==4)),"both",md(rel&pos&lv),md(rel&pos&(sg_==4)),"vent3",md(a&pos&(sg_==3)),"ms(a)",sA.round(0),"(b)",sep.round(0))
        nat={}
        for nm,mask,sn in(("acc",lambda d,s:np.isin(d,ACC),-1),("ins",lambda d,s:np.isin(d,INSULA),-1),("accins",lambda d,s:np.isin(d,ACC+INSULA),-1),("veno",lambda d,s:s==5,-1),("lv",lambda d,s:np.isin(d,LATVENT),1),("csf",lambda d,s:s==4,1)):
            q=[np.median(m[i][tk][(D[i][key]["R2"]>50)&mask(*S[i])&(np.sign(m[i]["slope"])==sn)]) for i in range(6)];nat[nm]=np.nanmean(q);print(tk,"native",nm,np.round(q,3),"mean",np.nanmean(q).round(3),"first5",np.nanmean(q[:5]).round(3))
        R2m=np.mean([to_mni(D[i][key]["R2"],IDX[i]) for i in range(6)],0)
        tm=[to_mni(np.round(100*m[i][tk])/100,IDX[i]) for i in range(6)];sl=np.mean([to_mni(m[i]["slope"],IDX[i]) for i in range(6)],0);tmean=np.mean(tm,0);tnan=np.nanmean(tm,0)
        for nm,mask,sn in(("acc",lambda d,s:np.isin(d,ACC),-1),("ins",lambda d,s:np.isin(d,INSULA),-1),("accins",lambda d,s:np.isin(d,ACC+INSULA),-1),("veno",lambda d,s:s==5,-1),("lv",lambda d,s:np.isin(d,LATVENT),1),("csf",lambda d,s:s==4,1)):
            c=np.sum([to_mni(mask(*S[i]),IDX[i])==1 for i in range(6)],0);r=[]
            for th in(1,2,3,4):
                q=(c>=th)&(R2m>30)&(np.sign(sl)==sn);qq=q&np.isfinite(tmean);r.append((int(q.sum()),int(qq.sum()),np.median(tmean[qq]).round(3) if qq.any() else None,np.nanmedian(tnan[q]).round(3) if q.any() else None))
            print(tk,"MNI",nm,"n R2m>30 (c>=3)",int(((c>=3)&(R2m>30)).sum()),"of",int((c>=3).sum()),r)
        if 1:
            q=(R2m>30)&(sl<0)&np.isfinite(tmean);p=(R2m>30)&(sl>0)&np.isfinite(tmean);print("spread p10-90 min",np.percentile(tmean[q],[10,90]),"max",np.percentile(tmean[p],[10,90]))
        # dice
        E,Lt=[],[]
        for sets in("a","b"):
            A=[];B=[]
            for i in range(5):
                R=D[i][key]["R2"]>50;v=np.isin(S[i][0],LATVENT)|(S[i][1]==3);p=R&(m[i]["slope"]>0);e=p&(m[i][tk]<0);l=p&(m[i][tk]>0)
                if sets=="b": e&=v;l&=~v
                A.append(to_mni(e,IDX[i])==1);B.append(to_mni(l,IDX[i])==1)
            dc=lambda Z:np.array([2*(Z[a]&Z[b]).sum()/(Z[a].sum()+Z[b].sum()) for a in range(5) for b in range(a)]);print(tk,"dice",sets,"early",dc(A).mean().round(4),"late",dc(B).mean().round(4),"pairs late<early",(dc(B)<dc(A)).sum())
    for i in range(6):
        f=m[i]
        for nm,q in(("R2",D[i][key]["R2"]>70),("fit",f["fitR2"]>70)):
            b=f["beta"][q];s=f["sign"][q];a=(b[:,0]<0)&(b[:,1]>0);c=(b[:,0]>0)&(b[:,1]<0);print(n,NAMES[i],nm,q.sum(),"share",round((a|c).mean(),3),a.sum(),c.sum(),"min in a",(s[a]<0).mean().round(3),"max in c",(s[c]>0).mean().round(3))
print(time.time()-t0)
E
for k in m c; do $TMPDIR/dev/bin/python $TMPDIR/dv/d4.py $k > $TMPDIR/d4$k.txt 2>&1 & done; wait; cat $TMPDIR/d4m.txt; echo; echo =======C; cat $TMPDIR/d4c.txt | cut -c1-420
```

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2ac6724b-f357-4cad-9613-95ab6345a52b/tool-results/bg0rzipdd.txt

Preview (first 2KB):
cv2 [np.float64(70.8), np.float64(81.4), np.float64(69.3), np.float64(75.3), np.float64(71.2), np.float64(73.3)] in [np.float64(71.3), np.float64(83.4), np.float64(71.6), np.float64(77.1), np.float64(73.6), np.float64(74.5)] ncomp>70 [2, 2, 3, 2, 2, 2]
deposited cv2 [0.7085, 0.8089, 0.6898, 0.7607, 0.7103, 0.7315]
idx 27.461029291152954 [np.float64(0.761), np.float64(0.845), np.float64(0.804), np.float64(0.844), np.float64(0.81), np.float64(0.75)]
wf shape (181, 217, 191) (np.int64(181), np.int64(217), np.int64(191)) nan 0.2538663835742032 0.239156923699534
equal 0.579583991836055 corr 0.3122827106902819
n 2 share top2 95.68811712302937 [49.685 46.003  2.397]
abs corr pc1 0.8057972267025351 0.9130006841446155 pc2 0.6904732053137178 0.8658435154766121
rel<1 % [np.float64(57.3), np.float64(83.1), np.float64(45.1), np.float64(76.3), np.float64(62.6), np.float64(65.7)] nan [0, 0, 0, 0, 0, 0]
time S1 min L z1 (np.float64(-0.106), 72) veno (np.float64(0.004), 58) both (np.float64(-0.106), 107) (np.float64(0.004), 79) max L lv (np.float64(-0.059), 107) csf (np.float64(0.051), 766) both (np.float64(0.004), 144) (np.float64(0.051), 1034) vent3 (np.float64(-0.059), 124) ms(a) 135.0 (b) 192.0
time S2 min L z1 (np.float64(-0.091), 29) veno (np.float64(-0.02), 20) both (np.float64(-0.091), 44) (np.float64(-0.012), 55) max L lv (np.float64(-0.106), 29) csf (np.float64(0.004), 114) both (np.float64(-0.122), 40) (np.float64(-0.012), 163) vent3 (np.float64(-0.106), 35) ms(a) 58.0 (b) 129.0
time S3 min L z1 (np.float64(-0.028), 77) veno (np.float64(0.051), 12) both (np.float64(-0.028), 103) (np.float64(0.051), 32) max L lv (np.float64(-0.075), 20) csf (np.float64(0.004), 131) both (np.float64(-0.059), 21) (np.float64(0.051), 179) vent3 (np.float64(-0.012
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dv/e.py <<'E'
import sys,os,pickle,time;sys.path.insert(0,"entries/hermes-2022")
from brainbeat import *
from concurrent.futures import ThreadPoolExecutor
def one(i):
    s=SCANS[i];o=pickle.load(open(os.environ["TMPDIR"]+f"/red{i}.pkl","rb"))
    w=nii(deriv(*s,pre="wf")+"_codPPG.nii");W=np.asarray(w.dataobj);idx=mni_index(s);m=to_mni(o["c"]["R2"]/100,idx).reshape(MNI_SHAPE)
    out=[s,np.diag(w.affine),w.affine[:3,3]]
    for nm,z in(("as is",m),("flipx",m[::-1])):
        ok=np.isfinite(W)&np.isfinite(z);out.append((nm,round(np.corrcoef(W[ok],z[ok])[0,1],4),round((np.abs(W-z)[ok]<2e-5).mean(),4)))
    f=flat(np.asarray(nii(deriv(*s,pre="f")+"_codPPG.nii").dataobj));out.append(("f max diff",np.nanmax(np.abs(f-o["c"]["R2"]/100))))
    return out
with ThreadPoolExecutor(3) as e:
    for r in e.map(one,range(6)): print(*r)
E
$TMPDIR/dev/bin/python $TMPDIR/dv/e.py;  sed -n '1,75p' $TMPDIR/d4m.txt | cut -c1-700 | sed 's/np.float64(\([^)]*\))/\1/g'
```

```
('1', '1') [-1.  1.  1.  1.] [  90. -120.  -60.] ('as is', np.float64(0.3123), np.float64(0.5796)) ('flipx', np.float64(1.0), np.float64(1.0)) ('f max diff', np.float64(9.832443500834565e-06))
('2', '1') [-1.  1.  1.  1.] [  90. -120.  -60.] ('as is', np.float64(0.28), np.float64(0.8001)) ('flipx', np.float64(1.0), np.float64(1.0)) ('f max diff', np.float64(1.2488552443068457e-05))
('3', '1') [-1.  1.  1.  1.] [  90. -120.  -60.] ('as is', np.float64(0.3478), np.float64(0.6859)) ('flipx', np.float64(1.0), np.float64(1.0)) ('f max diff', np.float64(9.99960323477822e-06))
('4', '1') [-1.  1.  1.  1.] [  90. -120.  -60.] ('as is', np.float64(0.3829), np.float64(0.6877)) ('flipx', np.float64(1.0), np.float64(1.0)) ('f max diff', np.float64(1.5865485810340196e-05))
('5', '1') [-1.  1.  1.  1.] [  90. -120.  -60.] ('as is', np.float64(0.3658), np.float64(0.7263)) ('flipx', np.float64(1.0), np.float64(1.0)) ('f max diff', np.float64(1.2552463160557525e-05))
('1', '2') [-1.  1.  1.  1.] [  90. -120.  -60.] ('as is', np.float64(0.308), np.float64(0.5528)) ('flipx', np.float64(1.0), np.float64(1.0)) ('f max diff', np.float64(1.1265753695588465e-05))
cv2 [70.8, 81.4, 69.3, 75.3, 71.2, 73.3] in [71.3, 83.4, 71.6, 77.1, 73.6, 74.5] ncomp>70 [2, 2, 3, 2, 2, 2]
deposited cv2 [0.7085, 0.8089, 0.6898, 0.7607, 0.7103, 0.7315]
idx 27.461029291152954 [0.761, 0.845, 0.804, 0.844, 0.81, 0.75]
wf shape (181, 217, 191) (np.int64(181), np.int64(217), np.int64(191)) nan 0.2538663835742032 0.239156923699534
equal 0.579583991836055 corr 0.3122827106902819
n 2 share top2 95.68811712302937 [49.685 46.003  2.397]
abs corr pc1 0.8057972267025351 0.9130006841446155 pc2 0.6904732053137178 0.8658435154766121
rel<1 % [57.3, 83.1, 45.1, 76.3, 62.6, 65.7] nan [0, 0, 0, 0, 0, 0]
time S1 min L z1 (-0.106, 72) veno (0.004, 58) both (-0.106, 107) (0.004, 79) max L lv (-0.059, 107) csf (0.051, 766) both (0.004, 144) (0.051, 1034) vent3 (-0.059, 124) ms(a) 135.0 (b) 192.0
time S2 min L z1 (-0.091, 29) veno (-
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cl(){ sed 's/np.float[0-9]*(\([^)]*\))/\1/g'; }; sed -n '76,200p' d4m.txt | cl | cut -c1-420; echo =====C; sed -n '1,200p' d4c.txt | cl | grep -E "share|rel<|cv2|native|MNI|dice|ms\(a|onset|spread" | cut -c1-420
```

```
time S5 min L z1 (-0.028, 85) veno (0.177, 34) both (-0.028, 104) (0.177, 38) max L lv (-0.02, 40) csf (0.067, 173) both (-0.028, 49) (0.051, 213) vent3 (-0.012, 59) ms(a) 206.0 (b) 166.0
time S1 ses-2 min L z1 (-0.091, 70) veno (0.051, 15) both (-0.106, 94) (0.004, 82) max L lv (0.004, 82) csf (0.051, 497) both (0.004, 118) (0.051, 949) vent3 (0.004, 97) ms(a) 156.0 (b) 191.0
time native acc [ 0.004 -0.075 -0.012  0.004 -0.012 -0.091] mean -0.03 first5 -0.018
time native ins [-0.091 -0.091 -0.012 -0.028 -0.028 -0.122] mean -0.062 first5 -0.05
time native accins [-0.012 -0.075 -0.012 -0.012 -0.028 -0.106] mean -0.041 first5 -0.028
time native veno [ 0.035 -0.004  0.051  0.051  0.177  0.004] mean 0.052 first5 0.062
time native lv [ 0.004 -0.106 -0.059 -0.122 -0.028  0.004] mean -0.051 first5 -0.062
time native csf [0.051 0.004 0.051 0.051 0.051 0.051] mean 0.043 first5 0.042
time MNI acc n R2m>30 (c>=3) 8549 of 16256 [(12585, 2721, -0.003, -0.016), (10114, 2179, -0.003, -0.016), (7796, 1620, -0.005, -0.017), (5296, 1077, -0.007, -0.017)]
time MNI ins n R2m>30 (c>=3) 6059 of 17256 [(10696, 2397, -0.043, -0.042), (7666, 1464, -0.043, -0.04), (5760, 968, -0.043, -0.038), (3948, 550, -0.04, -0.038)]
time MNI accins n R2m>30 (c>=3) 14608 of 33512 [(23281, 5118, -0.025, -0.028), (17780, 3643, -0.023, -0.027), (13556, 2588, -0.023, -0.027), (9244, 1627, -0.022, -0.027)]
time MNI veno n R2m>30 (c>=3) 3168 of 3519 [(18886, 2869, 0.03, 0.027), (7125, 1425, 0.037, 0.03), (2681, 678, 0.041, 0.03), (604, 188, 0.047, 0.045)]
time MNI lv n R2m>30 (c>=3) 10851 of 21042 [(13442, 2674, 0.003, 0.01), (10969, 2355, 0.002, 0.01), (8612, 1959, -0.002, 0.01), (6095, 1501, -0.002, 0.012)]
time MNI csf n R2m>30 (c>=3) 95136 of 327445 [(63475, 7579, 0.025, 0.03), (45828, 5773, 0.028, 0.033), (33295, 4485, 0.032, 0.034), (23473, 3473, 0.035, 0.035)]
spread p10-90 min [-0.063  0.062] max [-0.048  0.077]
time dice a early 0.0516 late 0.0616 pairs late<early 4
time dice b early 0.1439 late 0.059 
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dv/h.py <<'E'
import sys,os,pickle;sys.path.insert(0,"entries/hermes-2022")
from brainbeat import *
import warnings;warnings.simplefilter("ignore")
np.set_printoptions(precision=3,suppress=True,linewidth=190)
L=lambda i:pickle.load(open(os.environ["TMPDIR"]+f"/red{i}.pkl","rb"))
fine=np.arange(-.3,1.6,.01);lags=np.arange(-15,16)
def lag(a,b):
    # shift (s) of b relative to a, >0 when b is later
    ia=np.array([np.interp(np.arange(-.5,2.001,.01),T,x) for x in a]);ib=np.array([np.interp(np.arange(-.5,2.001,.01),T,x) for x in b]);c=[]
    A=ia[:,20:-20];A=A-A.mean(1,keepdims=True);A/=np.linalg.norm(A,axis=1)[:,None]
    for l in range(-20,21):
        B=ib[:,20+l:ib.shape[1]-20+l];B=B-B.mean(1,keepdims=True);B/=np.linalg.norm(B,axis=1)[:,None];c.append((A*B).sum(1))
    c=np.array(c);return (c.argmax(0)-20)*.01,c.max(0)
for i2 in range(6,10):
    o2=L(i2);s=o2["scan"][:2];o1=L(SCANS.index(s));X1,X2=xform(*s,1),xform(*s,2)
    print(s,"X1 z",X1[:3,2].round(2),"X2 z",X2[:3,2].round(2),"peak lag")
    v2=np.where(o2["c"]["R2"]>70)[0];ijk=np.array(np.unravel_index(v2,SHAPE,order="F"));j=np.round((np.linalg.inv(X1)@X2@np.r_[ijk,np.ones((1,len(v2)))])[:3]).astype(int)
    ok=((j>=0)&(j<np.array(SHAPE)[:,None])).all(0);v1=j[0]+56*(j[1]+56*j[2]);ok[ok]&=o1["c"]["R2"][v1[ok]]>70
    d,c=lag(o1["c"]["resp"][v1[ok]],o2["c"]["resp"][v2[ok]]);g=c>.8;k2=ijk[2][ok];k1=j[2][ok];t2=o2["timing"][k2];
    print("  n",g.sum(),"median corr",np.median(c),"lag by run-2 slice timing",{round(float(u),2):(np.median(d[g&(t2==u)]).round(3),d[g&(t2==u)].mean().round(3),int((g&(t2==u)).sum())) for u in np.unique(t2)})
    # neighbour slices inside each run
    for nm,o in(("run1",o1),("run2",o2)):
        R=o["c"]["R2"].reshape(SHAPE,order="F");idx=np.arange(R.size).reshape(SHAPE,order="F");out=[]
        for k in range(39):
            m=(R[:,:,k]>70)&(R[:,:,k+1]>70);a,b=idx[:,:,k][m],idx[:,:,k+1][m]
            if len(a)>5: d_,c_=lag(o["c"]["resp"][a],o["c"]["resp"][b]);out+=[(k%5,x) for x,y in zip(d_,c_) if y>.8]
        out=np.array(out);print("  ",nm,"neighbour lag k->k+1 by k%5",[out[out[:,0]==q,1].mean().round(3) for q in range(5)],"expected if order reversed",np.round([(-2*((o["timing"][(k+1)%5]-o["timing"][k]))) for k in range(5)],2), len(out))
E
$TMPDIR/dev/bin/python $TMPDIR/dv/h.py &
cat > $TMPDIR/dv/rs.py <<'E'
import sys,os,pickle;sys.path.insert(0,"entries/hermes-2022")
from brainbeat import *
import warnings;warnings.simplefilter("ignore")
np.set_printoptions(precision=3,suppress=True,linewidth=190)
from concurrent.futures import ThreadPoolExecutor
def rs(r):
    p=f"derivatives/rs_fmri/sub-{r}/";d=flat(np.asarray(nii(p+"avgGatedSignalNormalizedPercentage.nii.gz").dataobj));q=flat(np.asarray(nii(p+"fs_aparc_resampled.nii.gz").dataobj)).astype(int);t=mat(p+"avgTimes.mat")["interpTimesNormalizedC"].ravel()
    return {l:(np.median(d[q==l],0),d[q==l].mean(0),(q==l).sum()) for l in np.unique(q)},t
with ThreadPoolExecutor(2) as e: R=list(e.map(rs,RS))
t=R[0][1]/1000-1;print(t[0],t[-1])
pickle.dump(R,open(os.environ["TMPDIR"]+"/rs.pkl","wb"))
def sm(y,n=9): return np.array([np.convolve(v,np.ones(n)/n,"same") for v in np.atleast_2d(y)])
for st in(0,1):
    for nm,ls in(("L insula",[1035]),("R insula",[2035]),("LV",[4,43]),("ACC L",[1002])):
        C=np.array([np.mean([r[0][l][st] for l in ls],0) for r in R]);M=C.mean(0);w=(t>=-.5)&(t<=1.5)
        for tag,f in(("raw",lambda y:np.atleast_2d(y)),("smooth",sm)):
            a=extremum(f(M)[:,w],t[w]);b=extremum(f(C)[:,w],t[w]);print("median" if st==0 else "mean",nm,tag,"mean sign",a[0],a[1].round(3),"slope",np.diff(f(M)[0,w]).min().round(4),np.diff(f(M)[0,w]).max().round(4),"each",b[0],b[1].round(2),"argmin/max",t[w][:125][np.argmin(f(M)[0,w][:125])].round(3) if 0 else (t[(t>-.5)&(t<.5)][np.argmin(f(M)[0,(t>-.5)&(t<.5)])].round(3),t[(t>-.5)&(t<.5)][np.argmax(f(M)[0,(t>-.5)&(t<.5)])].round(3)))
        w2=(t>-.5)&(t<.5);se=C.std(0,ddof=1)/5**.5;print("   amp",amplitude(C,t).round(3),"amp of mean",amplitude(M,t).round(3),"SE rel",(se[w2].mean()/amplitude(M,t)).round(3))
    Z=[zone_curves(lambda l:r[0][l][st]) for r in R]
    for a in ZONES:
        for lo,hi in((-1,0),(-.5,.5)):
            A=np.array([amplitude(z[a],t,lo,hi) for z in Z]);print(a,(lo,hi),"mean amp",A.mean(0),"amp of mean",amplitude(np.mean([z[a] for z in Z],0),t,lo,hi),"z1>z4",(A[:,0]>A[:,3]).sum(),"z1",A[:,0])
# SMS spread
D=[pickle.load(open(os.environ["TMPDIR"]+f"/red{i}.pkl","rb")) for i in range(6)];S=[segment(*s) for s in SCANS];cyc=[o["dur"]/len(o["m"]["peaks"]) for o in D]
for st,f in(("mean",np.mean),("median",np.median)):
  for nm,ls in(("L insula",[1035]),("LV",[4,43])):
    C=np.array([to_cycle(np.mean([f(o["m"]["resp"][s[0]==l],0) for l in ls],0),c) for o,s,c in zip(D,S,cyc)]);w2=(TC>-.5)&(TC<.5)
    for n in(6,5): se=C[:n].std(0,ddof=1)/n**.5;print("SMS",st,nm,n,"amp",amplitude(C,TC).round(3),amplitude(C,TC).mean().round(3),"SE/amp",(se[w2].mean()/amplitude(C[:n].mean(0),TC)).round(3))
  Z=[zone_curves(lambda l:to_cycle(f(o["m"]["resp"][s[0]==l],0),c)) for o,s,c in zip(D,S,cyc)];print("SMS",st,{a:np.mean([amplitude(z[a][0],TC) for z in Z]).round(3) for a in ZONES})
def sig(TE,FA,TR,T1,T2): a=np.deg2rad(FA);E=np.exp(-TR/T1);return np.sin(a)*(1-E)/(1-np.cos(a)*E)*np.exp(-TE/T2)
A=(.0116,48,.25);B=(.0275,77,2.)
for nm,T1,T2 in(("GM",1.3,.015),("blood",1.7,.049),("CSF",4.4,.3),("GM Wansapura",1.33,.050),("blood Stanisz",1.93,.05)):
    r=[]
    for p in(A,B):
        s=sig(*p,T1,T2);d=1e-4;r+=[(sig(*p,T1*(1+d),T2)-s)/s/d,(sig(*p,T1,T2*(1+d))-s)/s/d,(sig(*p,T1*(1+d),T2)-s)/d,(sig(*p,T1,T2*(1+d))-s)/d]
    r=np.array(r).reshape(2,4);print(nm,"rel dT1",r[:,0],"rel dT2*",r[:,1],"ratio",(r[0,1]/r[1,1]).round(3),"abs dT1",r[:,2],"abs dT2*",r[:,3])
E
$TMPDIR/dev/bin/python $TMPDIR/dv/rs.py; wait; date -u
```

```
('3', '1') X1 z [-0.05 -0.05  4.  ] X2 z [ 0.11  0.02 -4.  ] peak lag
  n 127 median corr 0.708355337753678 lag by run-2 slice timing {0.0: (np.float64(0.03), np.float64(0.034), 21), 0.05: (np.float64(0.03), np.float64(0.02), 25), 0.1: (np.float64(0.02), np.float64(0.022), 27), 0.15: (np.float64(0.025), np.float64(0.033), 16), 0.2: (np.float64(0.03), np.float64(0.028), 38)}
   run1 neighbour lag k->k+1 by k%5 [np.float64(0.003), np.float64(-0.002), np.float64(0.006), np.float64(0.008), np.float64(0.002)] expected if order reversed [-0.3  0.2 -0.3  0.2  0.2] 1094
   run2 neighbour lag k->k+1 by k%5 [np.float64(-0.01), np.float64(-0.009), np.float64(0.01), np.float64(-0.007), np.float64(-0.009)] expected if order reversed [-0.3  0.2 -0.3  0.2  0.2] 935
('4', '1') X1 z [-0.06 -0.11  4.  ] X2 z [ 0.03  0.1  -4.  ] peak lag
  n 2694 median corr 0.9672183774817626 lag by run-2 slice timing {0.0: (np.float64(0.0), np.float64(-0.002), 492), 0.05: (np.float64(0.0), np.float64(-0.001), 486), 0.1: (np.float64(0.0), np.float64(-0.003), 661), 0.15: (np.float64(0.0), np.float64(-0.001), 475), 0.2: (np.float64(0.0), np.float64(-0.003), 580)}
   run1 neighbour lag k->k+1 by k%5 [np.float64(0.023), np.float64(0.009), np.float64(0.009), np.float64(0.006), np.float64(0.012)] expected if order reversed [-0.3  0.2 -0.3  0.2  0.2] 853
   run2 neighbour lag k->k+1 by k%5 [np.float64(-0.0), np.float64(-0.006), np.float64(-0.005), np.float64(-0.008), np.float64(-0.001)] expected if order reversed [-0.3  0.2 -0.3  0.2  0.2] 1095
('5', '1') X1 z [ 0.01 -0.13  4.  ] X2 z [ 0.03 -0.03  4.  ] peak lag
  n 1165 median corr 0.8403326943512742 lag by run-2 slice timing {0.0: (np.float64(-0.02), np.float64(-0.021), 267), 0.05: (np.float64(-0.03), np.float64(-0.039), 179), 0.1: (np.float64(-0.02), np.float64(-0.028), 263), 0.15: (np.float64(-0.01), np.float64(-0.019), 210), 0.2: (np.float64(-0.01), np.float64(-0.017), 246)}
   run1 neighbour lag k->k+1 by k%5 [np.float64(0.014), np.float64(0.002), np
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dv/co.py <<'E'
import sys,os,pickle;sys.path.insert(0,"entries/hermes-2022")
from brainbeat import *
import warnings;warnings.simplefilter("ignore")
from scipy.ndimage import map_coordinates
np.set_printoptions(precision=3,suppress=True,linewidth=190)
L=lambda i:pickle.load(open(os.environ["TMPDIR"]+f"/red{i}.pkl","rb"))
g=np.array(np.unravel_index(np.arange(56*56*40),SHAPE,order="F"));G=np.r_[g,np.ones((1,g.shape[1]))]
def samp(v,c): return map_coordinates(v.reshape(SHAPE,order="F").astype(float),c[:3],order=1,cval=np.nan)
def cc(a,b): ok=np.isfinite(a)&np.isfinite(b);return np.corrcoef(a[ok],b[ok])[0,1]
for i2 in range(6,10):
    o2=L(i2);s=o2["scan"][:2];o1=L(SCANS.index(s));X1,X2=xform(*s,1),xform(*s,2)
    viaX=samp(o1["mean"],np.linalg.inv(X1)@X2@G);viaS=samp(o1["mean"],np.linalg.inv(o1["affine"])@o2["affine"]@G)
    rX=samp(o1["c"]["R2"],np.linalg.inv(X1)@X2@G);rS=samp(o1["c"]["R2"],np.linalg.inv(o1["affine"])@o2["affine"]@G)
    M=np.linalg.inv(X1@np.linalg.inv(o1["affine"]))@(X2@np.linalg.inv(o2["affine"]))  # scanner2->scanner1 implied by coreg
    ang=np.degrees(np.arccos(np.clip((np.trace(M[:3,:3])-1)/2,-1,1)));ctr=(o1["affine"]@[28,28,20,1])[:3];print(s,"mean image corr via coreg",cc(viaX,o2["mean"]).round(3),"via scanner",cc(viaS,o2["mean"]).round(3),"R2 map corr",cc(rX,o2["c"]["R2"]).round(3),cc(rS,o2["c"]["R2"]).round(3),"implied head move: rot",ang.round(1),"deg shift at centre",((M@np.r_[ctr,1])[:3]-ctr).round(1))
    b=(np.nan_to_num(viaS)>0);print("  ",(o1["c"]["R2"]>70).sum(),(o2["c"]["R2"]>70).sum())
# each run1 coregistration against the T1: functional mean against T1 gray value
for i in range(10):
    o=L(i);s=o["scan"];a=nii(f"sub-{s[0]}/ses-{s[1]}/anat/sub-{s[0]}_ses-{s[1]}_T1w.nii");A=np.asarray(a.dataobj).astype(float).squeeze();X=xform(*s)
    def mi(X,sm=1):
        v=map_coordinates(A,(np.linalg.inv(a.affine)@X@G)[:3],order=1,cval=np.nan);f=o["mean"];ok=np.isfinite(v)&(f>np.percentile(f,60))
        h=np.histogram2d(np.argsort(np.argsort(v[ok]))*32//ok.sum(),np.argsort(np.argsort(f[ok]))*32//ok.sum(),32)[0];p=h/h.sum();q=p.sum(1)[:,None]*p.sum(0)[None];k=p>0;return (p[k]*np.log(p[k]/q[k])).sum()
    base_=mi(X);res=[]
    for ax in range(3):
        for d in(-16,-8,-4,4,8,16):
            Y=X.copy();Y[ax,3]+=d;res.append((round(mi(Y),3),"xyz"[ax],d))
    print(s,A.shape,"MI",round(base_,3),"best shifted",max(res),"det",np.linalg.det(X[:3,:3]).round(1))
E
$TMPDIR/dev/bin/python $TMPDIR/dv/co.py
```

```
('3', '1') mean image corr via coreg 0.996 via scanner 0.996 R2 map corr 0.75 0.72 implied head move: rot 1.0 deg shift at centre [-0.1  0.5 -0.9]
   3975 3662
('4', '1') mean image corr via coreg 0.999 via scanner 0.999 R2 map corr 0.824 0.806 implied head move: rot 0.6 deg shift at centre [ 0.2 -0.1 -0.1]
   3478 4266
('5', '1') mean image corr via coreg 0.994 via scanner 0.992 R2 map corr 0.713 0.663 implied head move: rot 1.5 deg shift at centre [-0.1  0.3 -0.3]
   2632 3104
('1', '2') mean image corr via coreg 0.994 via scanner 0.998 R2 map corr 0.789 0.787 implied head move: rot 1.2 deg shift at centre [0.1 0.3 0.4]
   5032 5260
('1', '1', 1) (164, 256, 256) MI 0.241 best shifted (np.float64(0.248), 'z', -4) det 64.0
('2', '1', 1) (256, 256, 164) MI 0.341 best shifted (np.float64(0.352), 'z', -4) det 64.0
('3', '1', 1) (256, 256, 164) MI 0.333 best shifted (np.float64(0.314), 'z', -4) det 64.0
('4', '1', 1) (256, 256, 164) MI 0.415 best shifted (np.float64(0.382), 'y', -4) det 64.0
('5', '1', 1) (256, 256, 164) MI 0.255 best shifted (np.float64(0.251), 'z', -4) det 64.0
('1', '2', 1) (256, 256, 164) MI 0.218 best shifted (np.float64(0.223), 'z', -4) det 64.0
('3', '1', 2) (256, 256, 164) MI 0.324 best shifted (np.float64(0.311), 'z', -4) det -64.0
('4', '1', 2) (256, 256, 164) MI 0.416 best shifted (np.float64(0.379), 'y', -4) det -64.0
('5', '1', 2) (256, 256, 164) MI 0.256 best shifted (np.float64(0.252), 'z', -4) det 64.0
('1', '2', 2) (256, 256, 164) MI 0.218 best shifted (np.float64(0.223), 'z', -4) det -64.0
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/entry.py; grep -n "def \|error(\|problems.append\|errs" tools/entry.py | head -120; python3 - <<'E'
import json
n=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"));print(n["metadata"])
for c in n["cells"][:9]+n["cells"][-3:]: print("-----",c["cell_type"],c.get("id"),c["metadata"]);print("".join(c["source"])[:1800])
E
sed -n 120,400p attempts/fouke-2025-01.yaml; ls questions schemas | head -20; ls questions | wc -l
```

```
<persisted-output>
Output too large (42.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2ac6724b-f357-4cad-9613-95ab6345a52b/tool-results/beuczjvq2.txt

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

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2ac6724b-f357-4cad-9613-95ab6345a52b/tool-results/beuczjvq2.txt; sed -n 35,420p $F | cut -c1-1200 | head -c 29000
```

```
`handover` builds what a verifier is given in its first round
(docs/protocol.md): the executed notebooks with the conclusions removed (every
markdown cell that begins "**Result:" and everything from the "## Summary"
heading on), the helper modules and the claims files, in
executed/<name>/handover/. Run the entry first.

Requires `uv` on PATH, and `pyyaml`, `jsonschema` and `nbformat` to run this
script itself. The entry's own dependencies come only from its lock file.
"""

from __future__ import annotations

import argparse
import functools
import json
import os
import re
import shutil
import subprocess
import sys
[... 366 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,330p attempts/fouke-2025-01.yaml | grep -v "^ \{4,\}[a-z(]" | head -20; grep -n "^findings" -A70 attempts/fouke-2025-01.yaml | head -110; python3 - <<'E'
import json,glob
for f in glob.glob("schemas/*"): print(f)
s=json.load(open("schemas/attempt.schema.json")) if glob.glob("schemas/attempt.schema.json") else None
if s: print(json.dumps(s)[:9000])
E
```

```
- claim: fig1d-dc-faster-all-codes
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1d-dc-faster-all-codes
  notes: Over all 21 codes, the median over fish and code values is 94.0 pixels/s for DC and 55.2
    With positions resampled to 30 Hz, 95.2 against 53.8 (p = 1.3e-08). DC are faster within
  deviations:
  - Tested over all stimulus codes without their names; the paper's figure uses nine whole-field
  - The comparison assumes one spatial scale for all rigs, which the files do not state.
- claim: fig1d-median-velocity
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1d-median-velocity
  measured:
  - 9.87
  - 6.41
  notes: All four readings put both values within tolerance; (a) median of stimulus medians DC
    10.02 and ZF 6.39 mm/s, (b) median of fish and stimulus values 9.87 and 6.41 (given as
    Species effect F = 20.8, p = 7.5e-06. With 30 Hz positions DC 9.43 to 10.15 and ZF 6.07 to
    6.30 (p = 0.0011). Without the trial rejection (4487 trials in place of 4458) readings (a) to
[... 102 more lines not kept]
```

**Agent**

Analysis is settled, so I'm writing the notebook now. First some additions to the helper (a clock check and a resting-state loader), then the cells.

**Agent calls Bash**

```bash
cd entries/hermes-2022 && python3 - <<'E'
s=open("brainbeat.py").read()
s=s.replace('''    on, o["null"] = o["m"]["peaks"], []
''','''    if run == 2:
        for key in "mc":
            o[key] = {k: v for k, v in o[key].items() if k not in ("resp", "odd", "even")}
    else:  # the PPG moved against the scan: one voxel in four
        few, on = data[::2, ::2], o["m"]["peaks"]
        o["shift"] = np.array([(d, (reliability(*response(few, (on + d)[(on + d > 0)], timing, tr)[0][1:]) > 50).sum())
                               for d in np.arange(-8, 8.5, 1.0)])
    on, o["null"] = o["m"]["peaks"], []
''')
s+='''

# ---------------------------------------------------------------- resting state, deposited averages
def load_rest(r):
    """Median and mean curve of every label of one resting-state subject, from the average the code of Figure 9 loads
    (bb09: 248 points, the PPG peak at 1000 on its axis, so time in cycles is axis / 1000 - 1)."""
    p = f"derivatives/rs_fmri/sub-{r}/"
    d = flat(np.asarray(nii(p + "avgGatedSignalNormalizedPercentage.nii.gz").dataobj))
    q = flat(np.asarray(nii(p + "fs_aparc_resampled.nii.gz").dataobj)).astype(int)
    t = mat(p + "avgTimes.mat")["interpTimesNormalizedC"].ravel() / 1000 - 1
    return dict(t=t, median={l: np.median(d[q == l], 0) for l in np.unique(q)}, mean={l: d[q == l].mean(0) for l in np.unique(q)})


def spoiled(TE, FA, TR, T1, T2s):
    """Spoiled gradient echo signal (Hornak 1996, as the criterion of signal-equation-t1-sensitivity writes it)."""
    a, E = np.deg2rad(FA), np.exp(-TR / T1)
    return np.sin(a) * (1 - E) / (1 - np.cos(a) * E) * np.exp(-TE / T2s)


def buttord_order(fs):
    """Order MATLAB's buttord gives in the code at this sampling rate (see lowpass)."""
    wp = 5 * 2 / fs
    ws = min(1 - 0.001 * 2 / fs, wp + 0.1)
    return int(np.ceil(np.log10((10**6 - 1) / (10**0.3 - 1)) / (2 * np.log10(np.tan(np.pi * ws / 2) / np.tan(np.pi * wp / 2)))))
'''
open("brainbeat.py","w").write(s)
E
cat > entry.yaml <<'E'
schema_version: 1
name: hermes-2022
type: reproduction
title: Cardiac-aligned fast fMRI responses in human blood vessels and CSF (Hermes et al. 2022)
description: Tests the findings of Hermes, Wu, Kerr and Wandell (2022) on OpenNeuro ds004213. It recomputes
  the average fMRI response to a heartbeat from the raw simultaneous multislice scans and the pulse
  oximeter, its reliability, its shape and timing in arteries, veins and CSF, the two-component model,
  the group maps, the physiological recordings, and the resting-state averages the authors deposited.
license: Apache-2.0
notebooks:
- path: reproduce_hermes_2022.ipynb
  title: Reproducing Hermes et al. (2022) from OpenNeuro ds004213
  runtime_minutes: 5
helpers:
- brainbeat.py
related:
- id: openneuro:ds004213/1.0.1
  relation: uses_data
- id: doi:10.1002/hbm.26128
  relation: reproduces
E
printf 'matplotlib\nnibabel\nnumpy\npandas\nrequests\nscipy\n' > requirements.in
cd ../.. && grep -rn "openneuro:" entries/*/entry.yaml | head -3; python tools/entry.py lock entries/hermes-2022 | tail -3; date -u
```

```
entries/aerts-2018/entry.yaml:29:- id: openneuro:ds001226/5.0.1
entries/alatorre-cruz-2022/entry.yaml:19:- id: openneuro:ds004019/1.0.0
entries/aminoff-2015/entry.yaml:19:- id: openneuro:ds000149/1.0.0
wrote hermes-2022/requirements.lock.txt (Python 3.13, with hashes)
Fri Jan  1 12:31:53 UTC 2027
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb; cat > $TMPDIR/nb/cells1.py <<'E'
#%% code
import time
import warnings
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from zlib import crc32

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import brainbeat as bb
from brainbeat import NAMES, SCANS, T, TC

warnings.filterwarnings("ignore", category=RuntimeWarning)
np.set_printoptions(precision=3, suppress=True, linewidth=160)
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9, "axes.titlesize": 9,
                     "legend.frameon": False, "legend.fontsize": 8, "figure.constrained_layout.use": True})
COL = ["#0072B2", "#D55E00", "#E69F00", "#CC79A7", "#009E73", "#56B4E9"]  # one color per scan, color-blind safe
RED, BLUE, GRAY = "#D55E00", "#0072B2", "#888888"

started = time.time()
seed = crc32(b"hermes-2022/fig2a-reliable-voxels")
seeds = [seed + k for k in (0, 1000, 2000, 3000, 4000)]
jobs = [((*s, 1), seeds) for s in SCANS] + [((*s, 2), []) for s in bb.RUN2]
with ProcessPoolExecutor(3) as ex:
    loaded = list(ex.map(bb.load_scan, jobs))
    IDX = list(ex.map(bb.mni_index, SCANS))  # the functional voxel behind each MNI voxel
D, D2 = loaded[:6], loaded[6:]
SEG = [bb.segment(*s) for s in SCANS]        # Freesurfer DKT labels and combined classes, functional grid
with ThreadPoolExecutor(2) as ex:
    REST = list(ex.map(bb.load_rest, bb.RS))
CYCLE = {k: [o["dur"] / len(o[k]["peaks"]) for o in D] for k in "mc"}  # mean heartbeat, s
print(f"loaded {len(loaded)} SMS scans and {len(REST)} resting-state averages from {bb.DATASET} snapshot {bb.TAG} "
      f"in {time.time() - started:.0f} s")
#%% md
## Data check

Each check of the description against the values is stated under its output.
#%% code sanity
rows = []
for o in loaded:
    s = o["scan"]
    rows.append({"scan": f"sub-{s[0]} ses-{s[1]} run-{s[2]}", "x,y,z,volumes": o["shape"], "TR header": o["tr"], "TR json": o["tr_json"],
                 "signal median": np.median(o["mean"]), "signal max": o["mean"].max(), "ppg samples": len(o["ppg_raw"]),
                 "ppg min": o["ppg_raw"].min(), "ppg max": o["ppg_raw"].max(), "StartTime": o["ppg_meta"]["StartTime"],
                 "recorded before scan": (len(o["ppg_raw"]) - len(o["ppg"])) / 100, "beats": len(o["m"]["peaks"]),
                 "beats used": o["m"]["used"], "voxels R2>50": int((o["m"]["R2"] > 50).sum())})
print(pd.DataFrame(rows).round(2).to_string(index=False))
print("\nDistinct slice times (s):", np.unique(loaded[0]["timing"]), "; first five slices", loaded[0]["timing"][:5],
      "; same in all ten scans:", all(np.array_equal(o["timing"], loaded[0]["timing"]) for o in loaded))
print("Voxels without signal (no R2):", [int(np.isnan(o["m"]["R2"]).sum()) for o in loaded])
ids = [bb.files()[bb.base(*o["scan"]) + "_bold.nii.gz"]["id"] for o in loaded]
print("Distinct checksums among the ten fMRI files:", len(set(ids)))
c = [np.corrcoef(a["ppg"][:21900], b["ppg"][:21900])[0, 1] for i, a in enumerate(loaded) for b in loaded[:i]]
print(f"Largest correlation between the PPG of two scans: {max(c):.2f} (a recording stored twice would give 1)")
print("\nParticipants:", bb.read("participants.tsv").decode().split())
print("Resting-state participants:", bb.read("derivatives/rs_fmri/participants.tsv").decode().split())
print("\nVoxels per region, functional grid:")
print(pd.DataFrame([{"scan": n, "veins": (s == 5).sum(), "ventricles": (s == 3).sum(), "other CSF": (s == 4).sum(), "gray": (s == 1).sum(),
                     "lateral ventricles": np.isin(d, bb.LATVENT).sum(), "anterior cingulate": np.isin(d, bb.ACC).sum(),
                     "insula": np.isin(d, bb.INSULA).sum(), "zone 1": np.isin(d, bb.ZONE1).sum()} for n, (d, s) in zip(NAMES, SEG)]).to_string(index=False))
#%% md
The TR (0.25 s), the 50 ms slice times, the matrix and the 40 slices are as the Methods say. Two scans
(subjects 1 and 2, session 1) have 879 volumes and the others the stated 878. The PPG `StartTime` of each
JSON equals the time recorded before the scan when the recording is taken to end with the scan, as the
code assumes. Ages (24 to 63) and sexes (two male) match the paper, and so do those of the five resting-state
subjects (30 to 60, three male). No recording is stored twice.
#%% code sanity
# Do our responses match the ones the authors deposited, and does the PPG share the clock of the scan?
rows = []
for o in loaded:
    dep = 100 * bb.flat(np.asarray(bb.nii(bb.deriv(*o["scan"]) + "_codPPG.nii.gz").dataobj))
    rows.append({"scan": "sub-{} ses-{} run-{}".format(*o["scan"]), "deposited R2>50": int((dep > 50).sum()),
                 "code's filter": int((o["c"]["R2"] > 50).sum()), "largest difference": np.abs(dep - o["c"]["R2"]).max(),
                 "third-order filter": int((o["m"]["R2"] > 50).sum()), "correlation": np.corrcoef(dep, o["m"]["R2"])[0, 1]})
print("R2 maps, recomputed from the raw scans, against the deposited maps (derivatives/brainbeat/*_codPPG.nii.gz):")
print(pd.DataFrame(rows).round(4).to_string(index=False))
print("\nOrder buttord gives for the PPG (100 Hz), the ECG (1000 Hz) and the belt (25 Hz):", [bb.buttord_order(f) for f in (100, 1000, 25)])
w = bb.nii(bb.deriv(*SCANS[0], pre="wf") + "_codPPG.nii")
mine = bb.to_mni(D[0]["c"]["R2"] / 100, IDX[0]).reshape(bb.MNI_SHAPE)[::-1]  # the deposited map runs right to left
dep = np.asarray(w.dataobj)
ok = np.isfinite(dep) & np.isfinite(mine)
print(f"Subject 1's R2 map in MNI space against the deposited one: largest difference {np.abs(dep - mine)[ok].max():.1e} over {ok.sum()} voxels")

fig, ax = plt.subplots(figsize=(6, 2.8))
print("\nVoxels with R2 > 50 (one voxel in four) with the PPG moved against the scan, by shift in s:")
for o, n, c in zip(D, NAMES, COL):
    print(f"  {n:9s}", dict(zip(o["shift"][:, 0].astype(int).tolist(), o["shift"][:, 1].astype(int).tolist())))
    ax.plot(o["shift"][:, 0], o["shift"][:, 1] / o["shift"][:, 1].max(), color=c, label=n, marker=".")
ax.axvline(0, color="k", lw=0.8)
ax.set(title="Reliable voxels against a shift of the PPG relative to the scan (0: as stored)", xlabel="shift of the PPG (s)", ylabel="voxels with R2 > 50, share of best", ylim=(0, 1.05))
ax.legend(ncol=2);
E
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/cells2.py <<'E'
#%% md
## Claims on Figure 2: single voxels and reliability

Notation. "Main" is the analysis the criteria give, with the third-order filter of the Methods for the PPG.
"Code's filter" is the same with the order the paper's code picks (`buttord`); it reproduces the deposited maps
to rounding (above). Time zero is the PPG peak. A curve is a local minimum when its steepest fall is larger than
its steepest rise, and a local maximum otherwise ([SIGN]).
#%% md
### fig2a-reliable-voxels

> Within subjects, cardiac aligned fMRI responses are highly reliable (R2 above 50%) in voxels near arteries, veins
> and CSF spaces and in certain gray matter regions, from a single 3.5 min scan.
#%% code claim:fig2a-reliable-voxels
masks = {"veins": lambda d, s: s == bb.VENO, "ventricles": lambda d, s: s == bb.VENT, "other CSF": lambda d, s: s == bb.CSF,
         "gray, zone 1": lambda d, s: np.isin(d, bb.ZONE1), "all gray": lambda d, s: s == bb.GM, "white": lambda d, s: s == bb.WM}
for key, label in (("m", "main"), ("c", "code's filter")):
    tab = pd.DataFrame({n: {k: f"{(o[key]['R2'][f(*g)] > 50).sum()} ({100 * (o[key]['R2'][f(*g)] > 50).mean():.0f}%)" for k, f in masks.items()}
                        for n, o, g in zip(NAMES, D, SEG)}).T
    print(f"Voxels with R2 > 50 and their share of the region, {label}:\n{tab.to_string()}\n")
    print("Scans with such voxels in veins, in ventricles or CSF, and in zone 1:",
          sum((o[key]["R2"][s == 5] > 50).any() and (o[key]["R2"][np.isin(s, (3, 4))] > 50).any() and (o[key]["R2"][np.isin(d, bb.ZONE1)] > 50).any()
              for o, (d, s) in zip(D, SEG)), "of 6\n")
print("Chance: voxels with R2 > 50 in the volume when each beat is moved by a random time of up to one cycle (five seeds):")
for n, o in zip(NAMES, D):
    print(f"  {n:9s} real {(o['m']['R2'] > 50).sum():5d}   moved {[int((x > 50).sum()) for x in o['null']]}")

fig, axs = plt.subplots(1, 2, figsize=(9, 3))
x = np.arange(6)
for k, (name, f) in enumerate(list(masks.items())[:4]):
    axs[0].bar(x + (k - 1.5) * 0.2, [100 * (o["m"]["R2"][f(*g)] > 50).mean() for o, g in zip(D, SEG)], 0.2, color=COL[k], label=name)
axs[0].set(xticks=x, ylabel="voxels with R2 > 50 (%)", ylim=(0, 100), title="Share of each region that is reliable")
axs[0].set_xticklabels(NAMES, rotation=20)
axs[0].legend(ncol=2)
b = np.arange(0, 101, 4)
axs[1].hist(D[0]["m"]["R2"], b, color=BLUE, histtype="step", lw=2, label="S1, as recorded")
axs[1].hist(D[0]["null"][0], b, color=RED, histtype="step", lw=2, label="S1, beats moved at random")
axs[1].axvline(50, color="k", lw=0.8)
axs[1].set(yscale="log", xlabel="R2, odd against even beats (%), negative set to 0", ylabel="voxels", title="Reliability of all voxels, subject 1")
axs[1].legend();
#%% code
# Subject 1's eight example voxels (bb_subs_rois.m, mm in the T1 space of the coregistration), used by the next four claims
X1 = np.linalg.inv(bb.xform("1", "1"))
VOX = {n: np.round(X1 @ np.r_[p, 1])[:3].astype(int) for n, p in bb.FIG2.items()}


def voxel_table(key):
    c, rows = CYCLE[key][0], []
    for n, i in VOX.items():
        v = i[0] + 56 * (i[1] + 56 * i[2])
        y = D[0][key]["resp"][v]
        sign, t, _ = bb.extremum(y, T, -0.5 * c, 0.5 * c)
        w = (T >= -0.5 * c) & (T < 0.5 * c)
        rows.append({"voxel": n, "R2": D[0][key]["R2"][v], "type": {-1: "minimum", 1: "maximum"}[int(sign[0])], "time (s)": t[0],
                     "steepest fall": np.diff(y).min(), "steepest rise": np.diff(y).max(), "lowest at": T[w][np.argmin(y[w])],
                     "highest at": T[w][np.argmax(y[w])], "amplitude (%)": bb.amplitude(y, T, -0.5 * c, 0.5 * c), "v": v})
    return pd.DataFrame(rows).set_index("voxel")


V2 = {k: voxel_table(k) for k in "mc"}
for k, label in (("m", "main"), ("c", "code's filter")):
    print(f"Subject 1, session 1, {label}:\n{V2[k].drop(columns='v').round(2).to_string()}\n")
print(f"One heartbeat lasts {CYCLE['m'][0]:.2f} s in this scan; 20% of it is {0.2 * CYCLE['m'][0]:.3f} s")


def voxel_plot(names, band=None, title=""):
    fig, axs = plt.subplots(1, len(names), figsize=(2.9 * len(names), 2.5), squeeze=False)
    for ax, n in zip(axs[0], names):
        r = D[0]["m"]
        v = V2["m"].v[n]
        ax.plot(T, r["resp"][v], color="k", lw=2, label="all beats")
        ax.plot(T, r["odd"][v], color=BLUE, lw=0.8, label="odd")
        ax.plot(T, r["even"][v], color=RED, lw=0.8, label="even")
        ax.axvline(0, color=GRAY, lw=0.8)
        if band:
            ax.axvspan(*band, color="#009E73", alpha=0.15, lw=0)
        ax.set(title=f"{n}, R2 {V2['m'].R2[n]:.0f}", xlabel="time from PPG peak (s)")
    axs[0][0].set_ylabel("signal (%)")
    axs[0][0].legend()
    fig.suptitle(title, fontsize=9)
#%% md
### fig2bc-sinus-minimum

> In subject 1, voxels at the sagittal and straight sinus have reliable responses with a local minimum at about the
> time of the PPG peak.
#%% code claim:fig2bc-sinus-minimum
q = V2["m"].loc[["Sagittal sinus", "Straight sinus"]]
print(q.drop(columns="v").round(3).to_string())
print("\nReading (a), within 0.1 s of the peak:", (q["time (s)"].abs() <= 0.1).tolist(), "; (b), within 20% of the cycle:", (q["time (s)"].abs() <= 0.2 * CYCLE["m"][0]).tolist())
voxel_plot(list(q.index), (-0.1, 0.1), "Subject 1: sinus voxels (green: within 0.1 s of the PPG peak)")
#%% md
### fig2de-csf-maximum

> In subject 1, voxels in the subarachnoid space and the lateral ventricle have reliable responses with a local
> maximum at about the time of the PPG peak.
#%% code claim:fig2de-csf-maximum
for k, label in (("m", "main"), ("c", "code's filter")):
    q = V2[k].loc[["Subarachnoid", "Lateral ventricle"]]
    print(f"{label}:\n{q.drop(columns='v').round(3).to_string()}")
    print("  local maximum by the rule:", (q.type == "maximum").tolist(), "; (a) time within 0.1 s:", (q["time (s)"].abs() <= 0.1).tolist(),
          "; (b) within 20% of the cycle:", (q["time (s)"].abs() <= 0.2 * CYCLE[k][0]).tolist(), "\n")
voxel_plot(["Subarachnoid", "Lateral ventricle"], (-0.1, 0.1), "Subject 1: CSF voxels (green: within 0.1 s of the PPG peak)")
#%% md
### fig2fgh-arteries-early-minimum

> In subject 1, voxels close to the posterior cerebral, basilar and anterior cerebral arteries have reliable responses
> with a local minimum 0.1 to 0.2 s before the PPG peak.
#%% code claim:fig2fgh-arteries-early-minimum
q = V2["m"].loc[["PCA", "Basilar", "ACA"]].copy()
sinus = V2["m"].loc[["Sagittal sinus", "Straight sinus"], "time (s)"]
q["(a) before PPG peak"] = -q["time (s)"]
q["(b) before the sinus minimum"] = sinus.mean() - q["time (s)"]
print(q.drop(columns="v").round(3).to_string())
print("\nSinus minima at", sinus.tolist(), "s. Accepted range 0.09 to 0.22 s.")
for c in ("(a) before PPG peak", "(b) before the sinus minimum"):
    print(f"  {c}: range {q[c].min():.2f} to {q[c].max():.2f} s, inside for", ((q[c] >= 0.09 - 1e-9) & (q[c] <= 0.22 + 1e-9)).tolist())
voxel_plot(["PCA", "Basilar", "ACA"], (-0.22, -0.09), "Subject 1: artery voxels (green: 0.09 to 0.22 s before the PPG peak)")
#%% md
### fig2i-distant-gray-matter-small

> An area of posterior gray matter distant from arteries, veins and CSF spaces does not show a large cardiac pulsation.
#%% code claim:fig2i-distant-gray-matter-small
for k, label in (("m", "main"), ("c", "code's filter")):
    a = V2[k]["amplitude (%)"]
    print(f"{label}: posterior gray matter R2 {V2[k].R2['Posterior GM']:.1f}, amplitude {a['Posterior GM']:.2f}%; smallest of the other seven {a.drop('Posterior GM').min():.2f}% ({a.drop('Posterior GM').idxmin()})")
fig, axs = plt.subplots(1, 2, figsize=(7.5, 2.6))
axs[0].plot(T, D[0]["m"]["resp"][V2["m"].v["Posterior GM"]], color="k", lw=2, label="posterior gray matter")
axs[0].plot(T, D[0]["m"]["resp"][V2["m"].v["PCA"]], color=RED, label="PCA voxel (smallest of the seven)")
axs[0].set(xlabel="time from PPG peak (s)", ylabel="signal (%)", title="Subject 1, two voxels on one scale")
axs[0].legend()
a = V2["m"]["amplitude (%)"].sort_values()
axs[1].barh(a.index, a, color=[RED if i == "Posterior GM" else GRAY for i in a.index])
axs[1].set(xscale="log", xlabel="amplitude (%), log scale", title="Largest minus smallest value, -0.5 to 0.5 cycle");
#%% md
### fig2j-group-reliability-map

> Averaged over subjects in MNI space, reliable responses (mean R2 above 30) are found in the sagittal sinus, the
> ventricles, the anterior cerebral artery and the M1 and M2 segments of the middle cerebral artery.

Reading (b) needs a group region. A MNI voxel belongs to a region here when at least three of the six segmentations
carried to MNI put it there; the counts for one to four of six are shown.
#%% code claim:fig2j-group-reliability-map
GROUP = {"veins (sinus)": lambda d, s: s == bb.VENO, "lateral ventricles": lambda d, s: np.isin(d, bb.LATVENT),
         "ACA zone 1": lambda d, s: np.isin(d, [h + a for h in (1000, 2000) for a in (14, 26)]), "insula (MCA)": lambda d, s: np.isin(d, bb.INSULA),
         "anterior cingulate": lambda d, s: np.isin(d, bb.ACC), "anterior cingulate and insula": lambda d, s: np.isin(d, bb.ACC + bb.INSULA),
         "subarachnoid CSF": lambda d, s: s == bb.CSF}
COUNT = {n: np.sum([bb.to_mni(f(*g), i) == 1 for g, i in zip(SEG, IDX)], 0) for n, f in GROUP.items()}
R2MNI = {k: np.mean([bb.to_mni(o[k]["R2"], i) for o, i in zip(D, IDX)], 0) for k in "mc"}
five = np.mean([bb.to_mni(o["m"]["R2"], i) for o, i in zip(D[:5], IDX)], 0)
for name in list(GROUP)[:4]:
    print(f"{name:20s} MNI voxels (1 mm) with mean R2 > 30, region in at least 1, 2, 3, 4 of 6 scans:",
          [f"{int(((COUNT[name] >= k) & (R2MNI['m'] > 30)).sum())} of {int((COUNT[name] >= k).sum())}" for k in (1, 2, 3, 4)],
          f"; five subjects (3 of 6): {int(((COUNT[name] >= 3) & (five > 30)).sum())}; highest mean R2 {np.nanmax(R2MNI['m'][COUNT[name] >= 3]):.0f}")
print(f"White matter for comparison (3 of 6): {100 * np.mean(R2MNI['m'][np.sum([bb.to_mni(g[1] == 2, i) == 1 for g, i in zip(SEG, IDX)], 0) >= 3] > 30):.1f}% of voxels above 30")

mni = bb.nii("derivatives/mni/rsingle_subj_T1.nii")
inv, t1 = np.linalg.inv(mni.affine), np.asarray(mni.dataobj).squeeze()
ax_mm = [np.arange(a, b + 1) for a, b in bb.BB.T]


def mni_slice(vol, dim, mm):
    """One slice of a map on the 1 mm MNI grid, and the template under it."""
    k = [mm - bb.BB[0][dim]]
    v = np.take(vol.reshape(bb.MNI_SHAPE), k[0], dim)
    others = [d for d in range(3) if d != dim]
    g = np.stack(np.meshgrid(*[ax_mm[d] for d in others], indexing="ij"), -1)
    p = np.insert(g, dim, mm, -1) @ inv[:3, :3].T + inv[:3, 3]
    i = np.round(p).astype(int)
    ok = ((i >= 0) & (i < t1.shape[:3])).all(-1)
    return v.T, np.where(ok, t1[tuple(np.moveaxis(np.where(ok[..., None], i, 0), -1, 0))], 0).T, others


def mni_plot(vol, title, label, cmap, lim, slices=((0, 1), (1, 12), (2, 4))):
    fig, axs = plt.subplots(1, 3, figsize=(10, 3.2))
    for ax, (dim, mm) in zip(axs, slices):
        v, u, o = mni_slice(vol, dim, mm)
        ext = [ax_mm[o[0]][0], ax_mm[o[0]][-1], ax_mm[o[1]][0], ax_mm[o[1]][-1]]
        ax.imshow(u[::2, ::2], origin="lower", cmap="gray", extent=ext)
        im = ax.imshow(v[::2, ::2], origin="lower", cmap=cmap, vmin=lim[0], vmax=lim[1], extent=ext, interpolation="nearest")
        ax.set(title=f"{'xyz'[dim]} = {mm} mm", xlabel=f"{'xyz'[o[0]]} (mm)", ylabel=f"{'xyz'[o[1]]} (mm)")
    fig.colorbar(im, ax=axs, label=label, shrink=0.8)
    fig.suptitle(title, fontsize=9)
    return axs


axs = mni_plot(np.where(R2MNI["m"] > 30, R2MNI["m"], np.nan), "Mean R2 over the six scans on the MNI brain, voxels above 30", "mean R2 (%)", "autumn", (30, 90))
for ax, x, y, s in ((axs[0], -88, 62, "sagittal sinus"), (axs[0], 40, 30, "ACA"), (axs[1], 42, -48, "M1, M2"), (axs[2], -35, 50, "ventricles")):
    ax.text(x, y, s, color="cyan", fontsize=8)
#%% md
## Claims on Figures 3 and 4: regions of the brain

The deposited segmentations in the functional grid give the regions. Each region's mean response is put on the
heartbeat axis of the paper's code. That axis has a flaw in scans with a heartbeat longer than 1 s, shown next, so
every result is also given on the true axis.
#%% code finding-cycle-axis
rows = []
for n, c, o in zip(NAMES, CYCLE["m"], D):
    s = (T >= -0.5 * c) & (T <= 1.5 * c)
    zero = np.interp(0, [T[s][0], T[s][-1]], [-0.5, 1.5])
    rows.append({"scan": n, "heartbeat (s)": c, "first sample (s)": T[s][0], "first sample (true cycles)": T[s][0] / c,
                 "labelled": -0.5, "PPG peak lands at": zero})
print(pd.DataFrame(rows).round(3).to_string(index=False))
v = D[0]["m"]["resp"][SEG[0][1] == 5].mean(0)
fig, ax = plt.subplots(figsize=(5, 2.6))
ax.plot(TC, bb.to_cycle(v, CYCLE["m"][0]), color=RED, label="axis of the code")
ax.plot(TC, bb.to_cycle(v, CYCLE["m"][0], "true"), color=BLUE, label="true fraction of the heartbeat")
ax.axvline(0, color=GRAY, lw=0.8)
ax.set(title="Subject 1, session 1: mean response of the veins on the two axes", xlabel="heartbeat cycle (0: PPG peak)", ylabel="signal (%)")
ax.legend();
#%% code
AREA = {"ACC": lambda r, d, s: r[d == 1002].mean(0),
        "ACC4": lambda r, d, s: bb.region_curves(r, d, bb.ACC).mean(0),
        "veins": lambda r, d, s: r[s == bb.VENO].mean(0),
        "ventricles": lambda r, d, s: bb.region_curves(r, d, bb.LATVENT).mean(0)}
VERSIONS = [("main", "m", "code"), ("main, true axis", "m", "true"), ("code's filter", "c", "code"), ("code's filter, true axis", "c", "true")]
CUR = {(name, lab): np.array([bb.to_cycle(f(o[k]["resp"], *g), c, axis) for o, g, c in zip(D, SEG, CYCLE[k])])
       for name, f in AREA.items() for lab, k, axis in VERSIONS}


def describe(name):
    rows = []
    for lab, _, _ in VERSIONS:
        C = CUR[name, lab]
        M = np.nanmean(C, 0)
        s, t, _ = bb.extremum(M, TC)
        es, et, _ = bb.extremum(C, TC)
        w = (TC >= -0.5) & (TC < 0.5) & np.isfinite(M)
        rows.append({"version": lab, "mean curve": {-1: "minimum", 1: "maximum"}[int(s[0])], "time (cycles)": round(t[0], 3),
                     "steepest fall": round(np.nanmin(np.diff(M)), 3), "steepest rise": round(np.nanmax(np.diff(M)), 3),
                     "highest at": round(TC[w][np.argmax(M[w])], 3), "lowest at": round(TC[w][np.argmin(M[w])], 3),
                     "each scan": " ".join(f"{'-+'[int(a > 0)]}{b:.2f}".replace("--", "min -").replace("-0", "min 0", 1) if a < 0 else f"max {b:.2f}" for a, b in zip(es, et))})
    print(f"{name}, mean over six scans, and each scan ({', '.join(NAMES)}):\n{pd.DataFrame(rows).to_string(index=False)}")


def curve_plot(name, title, band=None):
    fig, ax = plt.subplots(figsize=(5.4, 2.8))
    for y, n, c in zip(CUR[name, "main"], NAMES, COL):
        ax.plot(TC, y, color=c, lw=1, label=n)
    ax.plot(TC, CUR[name, "main"].mean(0), color="k", lw=2.5, label="mean")
    ax.axvline(0, color=GRAY, lw=0.8)
    if band:
        ax.axvspan(*band, color="#009E73", alpha=0.15, lw=0)
    ax.set(title=title, xlabel="heartbeat cycle (0: PPG peak)", ylabel="signal (%)")
    ax.legend(ncol=2, loc="center left", bbox_to_anchor=(1, 0.5))
#%% md
### fig3d-anterior-cingulate-minimum

> The anterior cingulate, near the anterior cerebral artery, has a local minimum before the PPG peak.
#%% code claim:fig3d-anterior-cingulate-minimum
print("Reading (a), left caudal anterior cingulate:")
describe("ACC")
print("\nReading (b), caudal and rostral, both hemispheres:")
describe("ACC4")
curve_plot("ACC", "Left caudal anterior cingulate: minimum before the PPG peak")
#%% md
### fig3d-sagittal-sinus-minimum

> The superior sagittal sinus has a local minimum at about the time of the PPG peak.
#%% code claim:fig3d-sagittal-sinus-minimum
describe("veins")
# the sinus alone: venogram voxels within 8 mm of the midline of the vein mask and in its upper half (this file's cut, a variant)
C = []
for o, (d, s), sc, c in zip(D, SEG, SCANS, CYCLE["m"]):
    ijk = np.array(np.unravel_index(np.arange(len(s)), bb.SHAPE, order="F"))
    xyz = (bb.xform(*sc) @ np.r_[ijk, np.ones((1, len(s)))])[:3]
    v = s == bb.VENO
    mid = np.median(xyz[0][np.isin(d, bb.LATVENT)])
    m = v & (np.abs(xyz[0] - mid) < 8) & (xyz[2] > np.median(xyz[2][s > 0]))
    C.append(bb.to_cycle(o["m"]["resp"][m].mean(0), c))
s, t, _ = bb.extremum(np.mean(C, 0), TC)
print(f"\nVariant, vein voxels near the midline in the upper half of the brain: {'minimum' if s[0] < 0 else 'maximum'} at {t[0]:.3f} cycles")
curve_plot("veins", "Veins (venogram mask): minimum near the PPG peak (green: within 0.1 cycle)", (-0.1, 0.1))
#%% md
### fig3d-ventricle-maximum

> The lateral ventricles, in contrast with the blood vessels, have a local maximum at the time of the PPG peak.
#%% code claim:fig3d-ventricle-maximum
describe("ventricles")
curve_plot("ventricles", "Lateral ventricles (green: within 0.1 cycle of the PPG peak)", (-0.1, 0.1))
#%% md
### fig3d-shapes-consistent

> The response shapes of the anterior cingulate, lateral ventricles and sagittal sinus are highly robust across subjects.
#%% code claim:fig3d-shapes-consistent
want = {"ACC": -1, "veins": -1, "ventricles": 1}
for lab, _, _ in VERSIONS:
    hit = {a: (bb.extremum(CUR[a, lab], TC)[0] == w) for a, w in want.items()}
    print(f"{lab:26s} expected sign in {sum(h.sum() for h in hit.values())} of 18 curves;", {a: f"{h.sum()} of 6, not in {[n for n, k in zip(NAMES, h) if not k]}" for a, h in hit.items()})
h = {a: (bb.extremum(CUR[a, 'main'], TC)[0] == w).sum() for a, w in {"ACC4": -1, "veins": -1, "ventricles": 1}.items()}
print("main, anterior cingulate by reading (b):", sum(h.values()), "of 18")
print("\nCorrelation of each scan's curve with the mean of the others (main):")
fig, axs = plt.subplots(1, 3, figsize=(9.5, 2.7))
for ax, a in zip(axs, want):
    C = CUR[a, "main"]
    r = [np.corrcoef(C[i], np.delete(C, i, 0).mean(0))[0, 1] for i in range(6)]
    print(f"  {a:10s}", dict(zip(NAMES, np.round(r, 2).tolist())))
    for y, n, c, s in zip(C, NAMES, COL, bb.extremum(C, TC)[0]):
        ax.plot(TC, y / np.abs(y).max(), color=c, ls="-" if s == want[a] else ":", lw=1.2 if s == want[a] else 2.2, label=n)
    ax.axvline(0, color=GRAY, lw=0.8)
    ax.set(title=f"{a}: expected a local {'minimum' if want[a] < 0 else 'maximum'} (dotted: not)", xlabel="heartbeat cycle")
axs[0].set_ylabel("signal, scaled to 1")
axs[0].legend(ncol=2);
#%% md
### fig3d-opposite-carotid-flow (blocked)

> The sharp drop in the anterior cingulate response aligns with the sharp systolic rise of carotid flow speed known
> from the literature, so the two waveforms are opposite.

Blocked, `data_missing`. The flow curve is redrawn from figures of Enzmann et al. (1994) and Wagshul et al. (2011). Its
values are in neither the paper, its code nor this snapshot, whose own copy of Figure 3d has no flow trace, and the
paper does not say how it was placed in time. The half the dataset holds is the time of the steepest fall:
#%% code
for a in ("ACC", "ACC4"):
    for lab, _, _ in VERSIONS[:2]:
        M = np.nanmean(CUR[a, lab], 0)
        print(f"{a}, {lab}: steepest fall of the mean curve at {TC[np.nanargmin(np.diff(M))]:.3f} cycles from the PPG peak")
#%% code
ZV = [("main", "m", "code"), ("main, true axis", "m", "true"), ("code's filter", "c", "code")]
ZC = {lab: [bb.zone_curves(lambda l: bb.to_cycle(o[k]["resp"][g[0] == l].mean(0), c, axis)) for o, g, c in zip(D, SEG, CYCLE[k])] for lab, k, axis in ZV}
AMP = {lab: {a: np.array([bb.amplitude(z[a], TC) for z in Z]) for a in bb.ZONES} for lab, Z in ZC.items()}  # scans x zones
#%% md
### fig4d-decrease-with-distance

> In gray matter, the amplitude of the cardiac aligned response is largest in areas closest to the input of each main
> cerebral artery (ACA, PCA, MCA) and smaller in more distant areas.
#%% code claim:fig4d-decrease-with-distance
for lab, _, _ in ZV:
    for a in bb.ZONES:
        A = AMP[lab][a].mean(0)
        B = bb.amplitude(np.nanmean([z[a] for z in ZC[lab]], 0), TC)
        print(f"{lab:16s} {a}: (a) mean of the scans' amplitudes {A}, (b) amplitude of the mean curve {B}; zone 1 largest and above zone 4: "
              f"(a) {A.argmax() == 0 and A[3] < A[0]}, (b) {B.argmax() == 0 and B[3] < B[0]}; falls at every step: (a) {bool((np.diff(A) < 0).all())}, (b) {bool((np.diff(B) < 0).all())}")


def zone_plot(amp, names, title, ylabel="amplitude (%)"):
    fig, axs = plt.subplots(1, 3, figsize=(9, 2.8))
    for ax, a in zip(axs, bb.ZONES):
        ax.bar(range(1, 5), amp[a].mean(0), color="#DDDDDD", label="mean")
        for y, n, c in zip(amp[a], names, COL):
            ax.plot(range(1, 5), y, color=c, marker="o", ms=3, lw=1, label=n)
        ax.set(title=f"{a}", xlabel="arterial zone (1 nearest)", xticks=range(1, 5), ylim=(0, None))
    axs[0].set_ylabel(ylabel)
    axs[2].legend(ncol=1, loc="center left", bbox_to_anchor=(1, 0.5))
    fig.suptitle(title, fontsize=9)


zone_plot(AMP["main"], NAMES, "Amplitude of the response by distance from each artery's input, SMS scans")
#%% md
### fig4d-decrease-across-subjects

> The decrease in amplitude with distance from each artery's input is seen reliably across subjects.
#%% code claim:fig4d-decrease-across-subjects
for lab, _, _ in ZV:
    print(f"{lab:16s} scans with zone 1 above zone 4:", {a: f"{(x[:, 0] > x[:, 3]).sum()} of 6" for a, x in AMP[lab].items()},
          "; zone 1 the largest of four:", {a: f"{(x.argmax(1) == 0).sum()} of 6" for a, x in AMP[lab].items()})
fig, ax = plt.subplots(figsize=(5.5, 2.6))
for k, a in enumerate(bb.ZONES):
    r = AMP["main"][a][:, 0] / AMP["main"][a][:, 3]
    print(f"{a}: zone 1 over zone 4", dict(zip(NAMES, np.round(r, 1).tolist())))
    ax.scatter(r, [k] * 6, c=COL, s=35)
ax.axvline(1, color="k", lw=0.8)
ax.set(yticks=range(3), yticklabels=list(bb.ZONES), xlabel="amplitude of zone 1 over zone 4 (1: no decrease)", ylim=(-0.6, 2.6), xlim=(0, None), title="Every scan (one color each, as above) lies above 1");
#%% md
### fig4d-one-low-subject

> The same subject has the lowest amplitude in the closest arterial zone for all three arteries.
#%% code claim:fig4d-one-low-subject
for lab, _, _ in ZV:
    print(f"{lab:16s} (a) lowest zone 1 amplitude:", {a: f"{NAMES[x[:, 0].argmin()]} ({x[:, 0].min():.2f}%, next {np.sort(x[:, 0])[1]:.2f}%)" for a, x in AMP[lab].items()},
          "; (b) scans lowest in their own zone 1:", {a: [n for n, y in zip(NAMES, x) if y.argmin() == 0] for a, x in AMP[lab].items()})
fig, ax = plt.subplots(figsize=(5.5, 2.5))
for k, n in enumerate(NAMES):
    ax.plot(range(3), [AMP["main"][a][k, 0] for a in bb.ZONES], color=COL[k], marker="o", lw=2.5 if n == "S2" else 1, label=n)
ax.set(xticks=range(3), xticklabels=list(bb.ZONES), ylabel="zone 1 amplitude (%)", ylim=(0, None), title="Amplitude in the closest zone, per scan")
ax.legend(loc="center left", bbox_to_anchor=(1, 0.5));
#%% md
### fig4c-early-minima-three-arteries

> Gray matter areas close to the inputs of the three arteries have similar waveforms, with local minima before the PPG peak.
#%% code claim:fig4c-early-minima-three-arteries
fig, ax = plt.subplots(figsize=(5.4, 2.7))
for lab, _, _ in ZV:
    M = {a: np.nanmean([z[a][0] for z in ZC[lab]], 0) for a in bb.ZONES}
    e = {a: bb.extremum(m, TC) for a, m in M.items()}
    ok = np.isfinite(sum(M.values()))
    r = np.corrcoef([m[ok] for m in M.values()])
    print(f"{lab:16s}", {a: f"{'minimum' if x[0][0] < 0 else 'maximum'} at {x[1][0]:.3f}" for a, x in e.items()}, f"; correlations ACA-PCA {r[0, 1]:.2f}, ACA-MCA {r[0, 2]:.2f}, PCA-MCA {r[1, 2]:.2f}")
    if lab == "main":
        for (a, m), c in zip(M.items(), COL):
            ax.plot(TC, m, color=c, lw=2, label=a)
print("\nVariant, each area and hemisphere of zone 1 apart (main, mean over scans):")
for a, zs in bb.ZONES.items():
    for h in (1000, 2000):
        for l in zs[0]:
            s, t, _ = bb.extremum(np.mean([bb.to_cycle(o["m"]["resp"][g[0] == h + l].mean(0), c) for o, g, c in zip(D, SEG, CYCLE["m"])], 0), TC)
            print(f"  {a} label {h + l}: {'minimum' if s[0] < 0 else 'maximum'} at {t[0]:.3f}", end=";")
ax.axvline(0, color=GRAY, lw=0.8)
ax.set(title="Closest zone of each artery, mean over six scans", xlabel="heartbeat cycle (0: PPG peak)", ylabel="signal (%)")
ax.legend();
#%% md
### waveform-not-sinusoidal

> The cardiac aligned responses are not sinusoidal. In the anterior cingulate and sagittal sinus the signal falls steeply
> when the pulse arrives and then rises slowly.

For reading (b) the maximum before the minimum is the highest point in the half cycle before it, and the next maximum the
highest point in the full cycle after it; a second version takes one period minus the fall.
#%% code claim:waveform-not-sinusoidal
fig, axs = plt.subplots(1, 2, figsize=(8, 2.7))
for ax, a in zip(axs, ("ACC", "veins")):
    for lab, _, _ in VERSIONS[:3]:
        M = np.nanmean(CUR[a, lab], 0)
        d = np.diff(M)
        t0 = bb.extremum(M, TC)[1][0]
        w1, w2 = (TC >= t0 - 0.5) & (TC <= t0) & np.isfinite(M), (TC >= t0) & (TC <= t0 + 1)
        p, n = TC[w1][np.argmax(M[w1])], TC[w2][np.argmax(M[w2])]
        print(f"{a:6s} {lab:16s} (a) steepest fall {-np.nanmin(d):.3f}, rise {np.nanmax(d):.3f} (ratio {-np.nanmin(d) / np.nanmax(d):.1f}); "
              f"(b) fall takes {t0 - p:.2f} cycles, rise to the next maximum {n - t0:.2f} (one period less the fall: {1 - (t0 - p):.2f})")
        if lab == "main":
            ax.plot(TC, M, color="k", lw=2, label="mean response")
            ax.plot(TC, M.mean() - bb.amplitude(M, TC) / 2 * np.cos(2 * np.pi * (TC - t0)), color=BLUE, ls="--", label="sinusoid of the same size")
            ax.plot([p, t0, n], [np.interp(x, TC, M) for x in (p, t0, n)], "o", color=RED, label="maximum, minimum, maximum")
    ax.axvline(0, color=GRAY, lw=0.8)
    ax.set(title=f"{a}, mean over six scans", xlabel="heartbeat cycle (0: PPG peak)")
axs[0].set_ylabel("signal (%)")
axs[0].legend(fontsize=7);
E
echo
```

```
(Bash completed with no output)
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of a reproduction attempt in the registry at ` (branch `attempt/hermes-2022`). Follow `docs/protocol.md` (version `pilot-21`) exactly, steps 1 to 5 of "Author", then run `python tools/entry.py handover entries/hermes-2022` (step 6). Target: paper doi:10.1002/hbm.26128 on OPENNEURO:ds004213, pinned snapshot 1.0.1. Claims file `claims/hermes-2022.yaml` (43 or so claims, already checked; never change a statement, expected value or criterion). Do not verify own work; do not commit or push (the workflow commits). Final message = concise report (see section 7).

## 2. Key Technical Concepts
BIDS fMRI, PPG cardiac alignment, odd/even R2 relative to zero, SVD two-component canonical model, SPM12 deformation fields to MNI, MATLAB-to-Python equivalence (findpeaks, filtfilt, buttord), protocol concepts (readings, assumptions, `assumed: true`, seeds from `zlib.crc32(b"hermes-2022/<claim id>")` plus 1000/2000/3000/4000, findings with severity, tags `sanity`, `claim:<id>`, `finding-<name>`).

## 3. Files and Code Sections
**Created by me**
- `entries/hermes-2022/brainbeat.py` (helper, essentially complete). Functions/constants: `DATASET, TAG, SCANS` (order S1,S2,S3,S4,S5,S1 ses-2), `NAMES, RUN2, RS, SHAPE, STEP, T` (-0.5..2 s), `TC` (128 pts -0.5..1.5), `files(tag)`, `read`, `nii`, `mat`, `base(sub,ses,run)`, `deriv(sub,ses,run,pre)`, `flat`, `xform` (1-based .mat made 0-based), `physio`, `to_scan`, `lowpass(x,fs,order=3|"buttord")`, `find_peaks`, `period`, `peaks(x,fs,order,maxlag,twice)`, `weights`, `response`, `cod`, `reliability`, `SUBSETS`, `load_scan(((sub,ses,run),seeds))` → dict with keys scan, shape, tr, tr_json, timing, affine, descrip, first, mean, ppg, ppg_raw, ppg_meta, dur, `"m"` (Methods' third-order filter) and `"c"` (code's buttord filter), each {peaks, resp, odd, even, used, R2, sub_R2}, `null` (jittered-beat R2 per seed), `shift` (PPG shift test, run 1 only; run 2 drops resp/odd/even); `to_cycle(y,cycle,axis="code"|"true")`, `true_time(u,cycle)`, `extremum(y,t,lo,hi)` → sign,time,slope, `amplitude`, `ZONES, LATVENT, ZONE1, ACC, INSULA, GM..VENO, FIG2`, `segment`, `region_curves`, `zone_curves(get)`, `scaled`, `subject_svd`, `canonical(comp_sets,n)`, `fit_model(r,cycle,pc)` → beta, rel, zero, fitR2, sign, time, slope; `BB, MNI_SHAPE, mni_index, to_mni, reslice, load_rest(r)` → t, median, mean per label; `spoiled(TE,FA,TR,T1,T2s)`, `buttord_order(fs)`. **The newest additions (shift test, load_rest, spoiled, buttord_order, run-2 trimming) have not been executed yet.**
- `entries/hermes-2022/entry.yaml` (written; runtime_minutes 5, adjust after the run), `requirements.in` (matplotlib nibabel numpy pandas requests scipy), `requirements.lock.txt` (locked OK, Python 3.13).
- `$TMPDIR` is `/tmp/claude-1001`. `$TMPDIR/nb/cells1.py`: first notebook cells in `#%% code [tags]` / `#%% md` format (loader cell making `D` (6 run-1), `D2` (4 run-2), `IDX`, `SEG`, `REST`, `CYCLE["m"/"c"]`; two `sanity` cells with a data-check md). Not run yet. Missing: header md, all claim sections, finding cells, summary, and the converter to `reproduce_hermes_2022.ipynb` (nbformat; clear outputs; kernelspec python3; cell tags in metadata.tags).
- Dev tools: venv `$TMPDIR/dev/bin/python` (requests, fsspec, numpy, scipy, pandas, nibabel, matplotlib, nbformat, nilearn); dev scripts `$TMPDIR/dv/{a,b,c,d1,d2,d3,d4,e,f,g,h,rs,co,v}.py`; cached derived results `$TMPDIR/red0..9.pkl` (made by the older load_scan: 0-5 = SCANS run 1, 6-9 = RUN2; no `shift`), `$TMPDIR/rs.pkl`; `d4m.txt/d4c.txt` model outputs; paper's code unpacked at `$TMPDIR/bb` (commit 7de86c2).

**Still to create**: the notebook, `entries/hermes-2022/README.md`, `attempts/hermes-2022-01.yaml`, `questions/hermes-2022.yaml` only if a misreading is believed (none so far).

**Format references**: entries/fouke-2025, attempts/fouke-2025-01.yaml (schema_version 3; id, datasets[{archive: openneuro,id: ds004213,version: 1.0.1,doi: 10.18112/openneuro.ds004213.v1.0.1,relation: primary}], paper, date, entry, provenance, inputs, outcomes[claim,outcome,blocked_by,notebook,output,measured,notes,deviations,assumed], findings[kind,about,severity,statement,notebook,output]). `assumed: true` needs a deviation and cannot be on a blocked outcome; critical/major data findings need notebook+output cell with a plot or a comment saying why none. `tools/entry.py check` forbids: outputs in the committed notebook, `imread`/`Image.open`, local paths, embedded images, literals >200 numbers, unseeded RNG; notebook or helper must name ds004213 and 1.0.1. handover strips markdown cells beginning "**Result:" and everything from "## Summary".

## 4. Errors and fixes
- System python lacks requests → made a uv venv. `pdftotext` absent.
- MNI comparison with deposited `wf*` maps gave r=0.31: the deposited maps run right-to-left (x affine -1); after flipping x the match is exact for all six scans.
- All-NaN-slice warnings from nanmean with the "true" axis: suppress RuntimeWarnings.
- Repeated instruction attached after slow commands (see section 6): keep commands short/parallel.

## 5. Problem Solving: checks run and results
**Dataset**: 1.0.0 (2022-07-15) and 1.0.1 (2022-10-31) are the only snapshots; 1.0.1 only adds 12 SPM deformation files and edits CHANGES, README, dataset_description. Paper cites v1.0.0; 1.0.1 pinned because the user asked, it is the newest, analysis files are identical and it alone has the deformation fields.
**Validation passes**: with the code's buttord filter the recomputed R2 maps match deposited codPPG on all 10 runs (max diff ~0.0016 of 100), lessData maps match in the scans checked (S1,S2,S3), response curves match for S1 (1e-5 %), voxel peak times match deposited modelOnset to rounding with 3 components per subject (reading ii), relRMSE shares equal deposited, MNI maps exact. So deposited/published outputs used the buttord filter and three components. PPG StartTime equals recording minus scan length. ECG clocks agree. Coregistrations fine (mean image r ≥0.994 between runs; MI best at or within one 4 mm step). Run-2 slice timing shows no slice-phase lag (timing fine). Null (one jittered-beat seed) 0 to 23 voxels vs 4213 to 9389.
**Outcomes (order-3 filter main, code axis)**:
- fig2a reproduced (every scan has voxels in veins, ventricles/CSF, zone 1 GM).
- fig2bc reproduced (sagittal R2 98.8, straight 94.8, minima at 0.05 s both).
- fig2de partially (subarachnoid R2 73.2, max at 0.20 s, passes only 20%-of-cycle reading; lateral ventricle R2 82.7, highest point at 0 s but [SIGN] classes it a minimum at 0.2 s because fall steeper).
- fig2fgh reproduced under reading (b): PCA -0.10, basilar -0.15, ACA -0.05 s; relative to sinus (0.05) 0.15, 0.20, 0.10; reading (a) partial; measured 0.10, 0.20.
- fig2i reproduced (R2 0, amp 0.55 < all seven, min 2.21).
- fig2j reproduced by (b) (voxels mean R2>30 with label in ≥3 of 6 scans: sinus 3168/3519, lateral ventricles 10851/21042, insula 6059/17256; ACA zone 1 still to count); plot slices x1,y12,z4 on derivatives/mni/rsingle_subj_T1.nii for (a).
- fig3d-ACC reproduced (min at -0.106 in both readings). fig3d-sinus reproduced (min 0.051).
- fig3d-ventricle partially: main pipeline max at -0.106 (fails 0.1, passes 0.2 cycle), but sign flips with the code filter or true axis (rise .035-.037 vs fall .036-.037); report argmax of the mean curve under all pipelines to support this.
- fig3d-shapes partially (15/18 with reading a; code filter 17/18; ACC S4 and ventricles S2, S4 wrong).
- fig3d-opposite-carotid-flow blocked data_missing (flow curve values public nowhere pinned; placement not stated; deposited Figure3D has no flow trace); ACC steepest fall at about -0.25 cycle (true axis -0.20).
- fig4d-decrease reproduced (mean amps ACA 1.33/.82/.24/.24, PCA 1.22/.56/.50/.25, MCA .94/.40/.25/.24; both readings). fig4d-across reproduced (6/6 each). fig4d-one-low reproduced (S2: .517,.564,.268). fig4c reproduced (-.106,-.122,-.106; corr .978,.907,.956).
- fig5a partially, assumed (top two share 95.7% reading i, 67.4% reading ii; abs corr PC1 min .81 mean .91, PC2 min .69 mean .87). fig5b reproduced (cv two comps 70.8,81.4,69.3,75.3,71.2; ses-2 73.3; lowest 69.3; S3 below 70). fig5d reproduced ((i) 57.3,83.1,45.1,76.3,62.6,ses-2 65.7; range 45.1 to 83.1; (ii) 45.4 to 85.7; no NaN voxels).
- fig6a-minima reproduced, assumed (MNI i: ACC -.032, insula -.065, sinus +.015; ii -.005,-.043,+.041; native i -.054,-.085,+.038; true-axis ii MNI ACC +.012 fails sign). fig6a-separation partially (MNI 4.7/8.0/6.3%; native 9.2/12.3/11.0%; p10-90 spread -8.2 to 3.3%). fig6b-maxima reproduced, assumed (MNI i LV -.028, CSF +.005; ii -.002,+.032; native -.072,+.028; true axis ii MNI LV +.017). fig6b-separation not_reproduced (MNI 3.3%, native 9.97%, just under 10; five-subject native 10.4).
- fig7ab reproduced (5/5). fig7c partially ((a) S1 135, S2 58 ms; (b) 192, 129 ms; ii (b) 211,116; S2 heart rate higher). fig8-maxima reproduced (5/5). fig8-differences reproduced, assumed (Dice b early .149 late .052, 10/10 pairs; a .058 vs .0541, reverses under reading ii).
- suppfig4b reproduced (quadrant share ≥.566; signs ~100%). heart rates reproduced (49.1,73.2,74.6,65.9,59.6,54.4).
- fig9a reproduced (left insula median curve min -0.145); only the deposited averages (reading a) possible. fig9b reproduced (LV max -0.025). fig9d reproduced (ACA .443/.348/.249/.168, PCA .480/.300/.231/.232, MCA .785/.314/.250/.165; z1>z4 5/5; both windows). fig9-noisier blocked data_missing (needs raw resting series; reading b shows noisier: insula SE/amp .135 vs .083, LV .144 vs .120; with five SMS subjects LV .142). fig9-sms-larger reproduced (zones 1.33/1.22/.94 vs .44/.48/.79; L insula .57 vs .30; LV .62 vs .38), but with the same statistic MCA reverses (median .665 vs .785; mean .944 vs 1.187).
- signal-equation reproduced, assumed (relative: T1 GM .67 vs .34, blood .73 vs .44, CSF .87 vs .71; T2* ratio .422; absolute T1 reverses for blood and CSF).
- waveform: reading (a) holds (ACC fall .134 rise .056; sinus .503/.206); reading (b) still to compute (fall time from max in [tmin-.5,tmin], rise to max in [tmin,tmin+1]).
- suppfig1 reproduced (20 s: scanner 27 triggers, 10 short, sd .252 vs ours 21, 0, .126; whole scan sd .196 vs .087, 23 short). suppfig2 reproduced with the code's filter, assumed (means .1580 CI .157-.159, .2009 CI .200-.202); third-order gives .1529, .1937 (partial). suppfig3 reproduced (27.2,39.4,48.8,56.7,61.0,19.5). suppfig5a reproduced reading (b) (.046,.130,.438,.745,.905); (a) .54 to 5.64%. suppfig5c reproduced (.475,.582,.720,.756,.765). suppfig6 reproduced, assumed (half ratios 1.00 to 1.165; CV .104 to .208).

**Findings planned**: (data) major data_missing raw resting-state series and PPG absent; minor: venogram, Freesurfer/SPM tissue volumes absent and T1 defaced; minor mislabelled deposited figures (PosteriorGM.png holds the LateralVentricle plot, Subarachnoid.png is byte-identical to StraightSinus.png, Figure6A_MNI_Axial4 shows the sagittal view; show via checksums); minor: ECG JSON column named "ppg", no EchoTime in bold JSON and header te=0.01, 879 volumes in two scans, slice_code sequential in header although interleaved, README says sub-5 run 2 reversed but its affine is not (other three are), licence CC0 vs README CC-BY, one field file named `_t1w`. (paper) code_mismatch: filter order; two vs three components; cycle-axis time zero off by about -0.065 (S1) and -0.035 (S1 ses-2) when a cycle exceeds 1 s; bb09 plots right insula, text and deposited figure left; SMS mean vs resting median; paper_inconsistency over 70% vs >68%, legend ms vs s, S4B printed D; methods_unavailable questions: resting averaging/smoothing, carotid curve and placement, tissue values and sensitivity definition, region assignment, [SIGN] rule for measured curves, measure behind Fig 5a/S5A.

## 6. All user messages
1. The task prompt. Verbatim constraints to keep: "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot." Read anonymously, each file at its `urls[0]`. "do not read docs/pilot-notes.md or other attempts". "do not change a claim's statement, expected values or criterion." "Do not verify your own work." "Do not commit or push: the workflow commits your changes." "Use a pinned published version of each dataset and record in the notebook header why you chose it." Draw the plots of step 3 and "look at each one in the executed copy before you finish: save its image to a temporary file and open it." Provenance: kind agent; accountable "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-21; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53135405424"; date 2027-01-01. Prose: no em dashes, never the word "rather", no bold except "**Result: ...**" openers; YAML plain scalars must not contain ": ". Never choose a method silently; ask a reader only if the claims file misreads the paper. Run every command in the foreground; time long commands on a subset first. Run started 12:08 UTC, stopped 17:08 UTC; at 16:23 UTC stop analysing and finish (block untested claims, `too_large` where computation stopped them).
2. This request for a summary.

System-level instructions also in force: sandbox by default, `$TMPDIR` for temp files, never touch credentials/protected placeholder files, keep user/project details out of external requests, they/them for people. An instruction attached after commands (arrived in a system turn) says: make slow commands finish sooner from now on, still run every test and check just as often including slow ones, split into independent parts run at the same time in one call, measuring scripts about a minute unless longer is needed for reliability, do not overload the machine or make results less reliable, look before deleting anything I did not create and ask first if it holds something unmentioned, still ask authorization as normal.

## 7. Pending Tasks
1. Write remaining notebook cells (header with file ids read, claims table; one section per tested claim with printed numbers, plot, "**Result: ...**"; finding cells; summary with the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."), build `reproduce_hermes_2022.ipynb` without outputs.
2. Five-seed null for fig2a; variants (code filter, true axis, readings i/ii) printed.
3. README.md (same sentence), attempts/hermes-2022-01.yaml.
4. `python tools/entry.py check`, then `all`, read executed copy in `executed/hermes-2022/`, view every plot, then `handover`.
5. Final report: (1) outcome table per claim; (2) dataset findings, assumptions, author questions, reader questions; (3) numbered protocol problems and what I did (e.g. protocol says pin the version the paper cites vs prompt's 1.0.1; the [PEAKS] text filter vs code; [CYCLE] axis defect; criteria naming readings that disagree; "either" vs "all readings" rules; majority mask choice; large data read wholly in memory; no rule for partially testable two-reading criteria); (4) runtime and failures.

## 8. Current Work
Last clock reading 12:31:53 UTC. I had just extended `brainbeat.py`, written entry.yaml and requirements.in, locked the environment, and written `$TMPDIR/nb/cells1.py` (loader plus two sanity cells). Nothing in the repo was changed that I did not create.

## 9. Optional Next Step
Continue directly: smoke-test the new helper functions (load_scan with shift, about 20 s per scan, 3 processes), write the remaining cells, build and run the notebook. Last stated intent: "Analysis is settled, so I'm writing the notebook now. First some additions to the helper (a clock check and a resting-state loader), then the cells."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2ac6724b-f357-4cad-9613-95ab6345a52b.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; cd  git status --short; cat $TMPDIR/nb/cells1.py; nproc; free -g | head -2
```

```
Fri Jan  1 12:34:40 UTC 2027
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
?? entries/hermes-2022/
?? scripts
#%% code
import time
import warnings
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from zlib import crc32

import matplotlib.pyplot as plt
[... 90 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/hermes-2022/brainbeat.py"
}
```

```
1	"""Loading and measures for OpenNeuro ds004213 (Hermes, Wu, Kerr & Wandell, 2022, doi:10.1002/hbm.26128).
2	
3	Everything is read into memory from the pinned snapshot 1.0.1; nothing is written to disk.
4	
5	Where the methods come from. The names in brackets ([PEAKS], [RESPONSE], [R2], [CYCLE], [SIGN], [REGIONS],
6	[MODEL]) are those of the opening comment of claims/hermes-2022.yaml, which cites the paper's Methods and the
7	paper's code (github.com/vistalab/BrainBeat at commit 7de86c2, MATLAB). "bb04_SVD.m" and the like are files of
8	that code. The code is not run or imported here: each function is a Python version of the lines it names.
9	"""
10	import gzip
11	import io
12	import json
13	import time
14	import warnings
15	from functools import lru_cache
16	
17	import nibabel as nib
18	import numpy as np
19	import requests
20	import scipy.io as sio
[... 397 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/hermes-2022.yaml"
}
```

```
1	# Claims for Hermes, Wu, Kerr & Wandell (2022), "Measuring brain beats: Cardiac-aligned fast
2	# functional magnetic resonance imaging signals", Human Brain Mapping 44:280,
3	# doi:10.1002/hbm.26128. The paper's data are in OpenNeuro ds004213 (the paper cites v1.0.0).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2027-01-01, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the version of record as served by PubMed Central (PMC9783469, JATS flattened to
8	# paper/10.1002-hbm.26128.txt), main text, Methods and figure legends, and the supplement
9	# (Appendix S1, PDF, Supplemental Figures 1 to 6 with legends, figures seen). Movies S1 and S2
10	# were not supplied; they show the responses of Figures 7 and 8 and no claim rests on them. No
11	# PDF of the main text was supplied, so main Figures 1 to 9 were not seen and no value is read
12	# from them. Quotes from the supplement are not in the main text file; the checker finds them
13	# when given a transcription of the supplement's legends.
14	#
15	# Code read: github.com/vistalab/BrainBeat, commit 7de86c289332d1e0dcd14df138befe0d20b5745e
16	# (2024-09-09), linked in the Data Availability Statement. No .m file changed after commit e5738f6
17	# (2022-10-31). It is MATLAB and needs vistasoft, SPM12 and bids-matlab. It has the scripts for
18	# every figure, and starts from intermediate files under derivatives/ (coregistration matrices,
19	# segmentations, SPM deformation fields). It lacks the processing of the resting-state scans
20	# before the averaged cardiac response (bb09 loads a finished average), the carotid flow curve of
[... 814 more lines not kept]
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
cd $TMPDIR/nb && python3 - <<'E'
p='cells2.py';s=open(p).read()
a=s.index('                     "each scan": " ".join(');b=s.index('\n',a)
s=s[:a]+'''                     "each scan (- minimum, + maximum)": "  ".join(f"{'-' if a < 0 else '+'} {b:.2f}" for a, b in zip(es, et))})'''+s[b:]
open(p,'w').write(s)
E
cat > cache.py <<'E'
# development only: run the loader cell once and keep its results
import sys,re,pickle,time,resource
sys.path.insert(0,'entries/hermes-2022')
import matplotlib; matplotlib.use('Agg')
src=open('cells1.py').read().split('#%% md')[0].split('\n',1)[1]
if __name__=='__main__':
    exec(compile(src,'load','exec'))
    pickle.dump(dict(loaded=loaded,IDX=IDX,SEG=SEG,REST=REST,CYCLE=CYCLE,D=D,D2=D2),open('cache.pkl','wb'),4)
    print('rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
E
cat > dev.py <<'E'
# development only: run the cells of the given files on the cached data; figures go to fig/
import sys,pickle,os,traceback,time
sys.path.insert(0,'entries/hermes-2022')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
os.makedirs('fig',exist_ok=True)
first=True; g={}
only=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None
for f in sys.argv[1:]:
    for c in open(f).read().split('#%% ')[1:]:
        head,body=c.split('\n',1)
        if not head.startswith('code'): continue
        if first and f.endswith('cells1.py'):
            body='\n'.join(l for l in body.split('\n'))
            i=body.index('with ProcessPoolExecutor(3)')
            exec(body[:i],g); g.update(pickle.load(open('cache.pkl','rb'))); first=False; continue
        tag=head[4:].strip().replace('claim:','') or 'untagged'
        t=time.time()
        if only and tag!='untagged' and not any(o in tag for o in only): continue
        print(f'\n######## {tag}')
        try: exec(compile(body,tag,'exec'),g)
        except Exception: traceback.print_exc()
        for k,n in enumerate(plt.get_fignums()): plt.figure(n).savefig(f'fig/{tag}{k}.png',dpi=72)
        plt.close('all'); print(f'[{time.time()-t:.1f} s]')
E
time $TMPDIR/dev/bin/python cache.py
```

```
loaded 10 SMS scans and 5 resting-state averages from ds004213 snapshot 1.0.1 in 259 s
rss 2.892676 0.0

real	4m22.181s
user	0m10.648s
sys	0m5.921s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; P=$TMPDIR/dev/bin/python
($P dev.py cells1.py > o1.txt 2>&1) & (ONLY=none $P dev.py cells1.py cells2.py >/dev/null 2>&1; true) & 
wait; cat o1.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; $TMPDIR/dev/bin/python dev.py cells1.py cells2.py > o2.txt 2>&1; awk '/#### fig2a/{p=1} p' o2.txt
```

```
######## sanity
             scan     x,y,z,volumes  TR header  TR json  signal median   signal max  ppg samples  ppg min  ppg max  StartTime  recorded before scan  beats  beats used  voxels R2>50
sub-1 ses-1 run-1 (56, 56, 40, 879)       0.25     0.25       3.760000   242.529999        26110    -18.0     50.0     -41.35                 41.35    180         177          9367
sub-2 ses-1 run-1 (56, 56, 40, 879)       0.25     0.25       1.100000    99.339996        25783  -2048.0   1992.0     -38.08                 38.08    268         263          4213
sub-3 ses-1 run-1 (56, 56, 40, 878)       0.25     0.25     304.190002 21055.710938        25507    -78.0    130.0     -35.57                 35.57    273         269          7655
sub-4 ses-1 run-1 (56, 56, 40, 878)       0.25     0.25     137.559998 17995.960938        25506   -300.0    628.0     -35.56                 35.56    241         236          6772
sub-5 ses-1 run-1 (56, 56, 40, 878)       0.25     0.25     239.440002 20408.310547        25507    -22.0     44.0     -35.57                 35.57    218         213          5030
sub-1 ses-2 run-1 (56, 56, 40, 878)       0.25     0.25     134.520004  9057.570312        25506    -64.0    182.0     -35.56                 35.56    199         196          9389
sub-3 ses-1 run-2 (56, 56, 40, 878)       0.25     0.25     313.089996 21429.460938        25506    -68.0    152.0     -35.56                 35.56    243         239          6999
sub-4 ses-1 run-2 (56, 56, 40, 878)       0.25     0.25     138.440002 18043.759766        25507   -212.0    522.0     -35.56                 35.57    243         239          7484
sub-5 ses-1 run-2 (56, 56, 40, 878)       0.25     0.25     243.570007 19283.000000        25507    -20.0     42.0     -35.57                 35.57    229         225          6395
sub-1 ses-2 run-2 (56, 56, 40, 878)       0.25     0.25     272.410004 18054.220703        25507    -60.0    174.0     -35.57                 35.57    194         191        
[... 45 more lines not kept]
```

```
######## fig2a-reliable-voxels
Voxels with R2 > 50 and their share of the region, main:
              veins ventricles   other CSF gray, zone 1    all gray     white
S1        114 (43%)  215 (51%)  1908 (29%)    162 (31%)  1476 (19%)  569 (8%)
S2         75 (30%)   92 (29%)   577 (14%)     89 (17%)    615 (8%)  159 (3%)
S3         44 (68%)   37 (18%)   564 (22%)    127 (26%)    665 (9%)  222 (3%)
S4         81 (79%)   71 (32%)   835 (31%)    161 (32%)   864 (11%)  331 (6%)
S5         45 (32%)   91 (37%)   746 (17%)    139 (27%)    642 (8%)  175 (3%)
S1 ses-2  108 (44%)  184 (41%)  1802 (28%)    168 (34%)  1212 (16%)  552 (8%)

Scans with such voxels in veins, in ventricles or CSF, and in zone 1: 6 of 6

Voxels with R2 > 50 and their share of the region, code's filter:
              veins ventricles   other CSF gray, zone 1    all gray     white
S1        115 (43%)  218 (52%)  1902 (29%)    162 (31%)  1476 (19%)  573 (8%)
S2         76 (31%)   94 (30%)   577 (14%)     90 (17%)    609 (8%)  167 (3%)
S3         43 (66%)   38 (19%)   556 (21%)    127 (26%)    672 (9%)  236 (4%)
S4         81 (79%)   67 (30%)   835 (31%)    162 (32%)   876 (11%)  334 (6%)
S5         49 (35%)   91 (37%)   761 (17%)    139 (27%)    650 (8%)  180 (3%)
S1 ses-2  108 (44%)  179 (40%)  1802 (28%)    169 (34%)  1204 (15%)  550 (8%)
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat > t1.py <<'E'
import sys,pickle;sys.path.insert(0,'entries/hermes-2022')
import numpy as np, brainbeat as bb
g=pickle.load(open('cache.pkl','rb'));D=g['D']
for o in g['loaded']:
    x=o['ppg'];print(o['scan'],x.min(),x.max(),(x==x.min()).sum(),(x==x.max()).sum(),(o['ppg_raw']==o['ppg_raw'].min()).sum())
for o,(d,s),sc in zip(D,g['SEG'],bb.SCANS):
    ijk=np.array(np.unravel_index(np.arange(len(s)),bb.SHAPE,order='F'));xyz=(bb.xform(*sc)@np.r_[ijk,np.ones((1,len(s)))])[:3]
    v=s==5;mid=np.median(xyz[0][np.isin(d,bb.LATVENT)]);zv=np.median(xyz[2][np.isin(d,bb.LATVENT)])
    print(sc,'mid',mid.round(1),'ventz',zv.round(1),'zmed',np.median(xyz[2][s>0]).round(1),'veins',v.sum(),'near mid',(v&(abs(xyz[0]-mid)<8)).sum(),'above',(v&(abs(xyz[0]-mid)<8)&(xyz[2]>zv)).sum(), np.percentile(xyz[2][v],[0,50,100]).round())
w=bb.nii(bb.deriv(*bb.SCANS[0],pre='wf')+'_codPPG.nii');mine=bb.to_mni(D[0]['c']['R2']/100,g['IDX'][0]).reshape(bb.MNI_SHAPE)[::-1]
dep=np.asarray(w.dataobj);ok=np.isfinite(dep)&np.isfinite(mine);d=abs(dep-mine)[ok];print((d>.005).sum(),ok.sum(),np.corrcoef(dep[ok],mine[ok])[0,1])
E
$TMPDIR/dev/bin/python t1.py
```

```
('1', '1', 1) -18.0 50.0 2 1 2
('2', '1', 1) -2048.0 1992.0 8 1 8
('3', '1', 1) -78.0 130.0 1 2 1
('4', '1', 1) -226.0 554.0 2 1 2
('5', '1', 1) -22.0 44.0 1 2 1
('1', '2', 1) -64.0 182.0 1 3 2
('3', '1', 2) -68.0 152.0 1 1 1
('4', '1', 2) -212.0 522.0 6 1 6
('5', '1', 2) -16.0 42.0 1 2 2
('1', '2', 2) -60.0 174.0 2 2 3
('1', '1') mid -9.3 ventz -26.3 zmed -25.6 veins 268 near mid 34 above 23 [-99. -29.  19.]
('2', '1') mid -6.7 ventz 36.1 zmed 36.2 veins 249 near mid 18 above 14 [-36.  44.  88.]
('3', '1') mid -12.4 ventz 34.0 zmed 34.2 veins 65 near mid 1 above 0 [-34.  -3.  57.]
('4', '1') mid 6.3 ventz 53.2 zmed 52.4 veins 103 near mid 41 above 19 [-14.  20.  93.]
('5', '1') mid 3.9 ventz 37.2 zmed 38.5 veins 140 near mid 15 above 14 [-28.  28.  83.]
('1', '2') mid -0.2 ventz 22.4 zmed 23.7 veins 243 near mid 26 above 26 [-45.  33.  72.]
3 5597425 0.9999996271485134
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'E'
p='cells2.py';s=open(p).read()
a=s.index('# the sinus alone: venogram');b=s.index('curve_plot("veins"')
s=s[:a]+'''# The sinus alone, a variant. The cut is this file's: vein voxels within 8 mm of the ventricles' midline and above the ventricles' center
C, n = [], []
for o, (d, s), sc, c in zip(D, SEG, SCANS, CYCLE["m"]):
    ijk = np.array(np.unravel_index(np.arange(len(s)), bb.SHAPE, order="F"))
    x, _, z, _ = bb.xform(*sc) @ np.r_[ijk, np.ones((1, len(s)))]
    lv = np.isin(d, bb.LATVENT)
    m = (s == bb.VENO) & (np.abs(x - np.median(x[lv])) < 8) & (z > np.median(z[lv]))
    n.append(int(m.sum()))
    C.append(bb.to_cycle(o["m"]["resp"][m].mean(0), c) if m.any() else np.full(128, np.nan))
e, t, _ = bb.extremum(np.nanmean(C, 0), TC)
print(f"\\nVariant, vein voxels at the midline above the ventricles ({n} voxels; a scan with none is left out): {'minimum' if e[0] < 0 else 'maximum'} at {t[0]:.3f} cycles")
'''+s[b:]
open(p,'w').write(s)
p='cells1.py';s=open(p).read()
a=s.index('print(f"Subject 1\'s R2 map in MNI');b=s.index('\n',a)
s=s[:a]+'''diff = np.abs(dep - mine)[ok]
print(f"Subject 1's R2 map in MNI space against the deposited one: correlation {np.corrcoef(dep[ok], mine[ok])[0, 1]:.6f}, {(diff > 0.005).sum()} of {ok.sum()} voxels differ by more than 0.005")'''+s[b:]
s=s.rstrip()+'''
#%% md
With the filter order of the authors' code, the R2 map computed here from the raw scan matches the deposited map in
all ten scans to within rounding, so loading, slice timing, peaks, alignment and R2 are as in the paper's analysis. The
coregistration and the normalization give the deposited MNI map too. The third-order filter of the Methods, which
the criteria name, gives slightly different peaks and maps.

The number of reliable voxels falls when the PPG is moved by several seconds, in every scan, so each PPG belongs to its
scan. Because the heartbeat repeats, this measure cannot tell an offset below about 1 s. That the smaller offsets are
right is consistent with the `StartTime` fields and with the ECG, which shows the expected delay (suppfig2).
The images are stored in different scales (maxima from 99 to 21430), which does not matter for responses in percent.
'''
open(p,'w').write(s)
E
cat > cells3.py <<'E'
#%% md
## Claims on Figures 5 to 8: the two-component model

The model runs under both readings of what enters the second SVD: (i) the first two components of each subject, as
Figure 5a and the code's comments say; (ii) the first three, as the code does. Session 1 of each of the other subjects
gives the two canonical components for a scan. Results are on the axis of the code; where a sign of a time decides, the
true fraction of the heartbeat is given too.
#%% code
SVD = {k: [bb.subject_svd(o[k], c) for o, c in zip(D, CYCLE[k])] for k in "mc"}
TRAIN = [[j for j in range(5) if j != i % 5] for i in range(6)]  # session 1 of the other four subjects
RUNS = {"i": ("m", 2), "ii": ("m", 3), "ii, code's filter": ("c", 3)}
PCS = {lab: [bb.canonical([SVD[k][j]["comps"] for j in t], n)[0] for t in TRAIN] for lab, (k, n) in RUNS.items()}
FIT = {lab: [bb.fit_model(o[k], c, p) for o, c, p in zip(D, CYCLE[k], PCS[lab])] for lab, (k, n) in RUNS.items()}
ALL = {lab: bb.canonical([SVD[k][j]["comps"] for j in range(5)], n) for lab, (k, n) in RUNS.items()}  # all five subjects
for lab, F in FIT.items():
    for f, c in zip(F, CYCLE[RUNS[lab][0]]):
        f["true"] = bb.true_time(f["time"], c)
print("Voxels with a fitted curve, per scan:", [int((f["sign"] != 0).sum()) for f in FIT["i"]])

# do the peak times match the ones the authors deposited (modelOnset, their times in cycles)?
d = np.asarray(bb.nii(bb.deriv(*SCANS[0]) + "_modelOnset.nii.gz").dataobj) if bb.deriv(*SCANS[0]) + "_modelOnset.nii.gz" in bb.files() else None
if d is not None:
    d = bb.flat(d).ravel()
    for lab in FIT:
        t = FIT[lab][0]["time"]
        ok = np.isfinite(t) & np.isfinite(d)
        print(f"Subject 1, voxels whose time equals the deposited one to 0.002 cycle, reading {lab}: {100 * np.mean(np.abs(t - d)[ok] < 0.002):.1f}%")
#%% md
### fig5a-components-consistent

> The shapes of the first two principal components are highly consistent across subjects, which allows two canonical
> components for the group.
#%% code claim:fig5a-components-consistent
for lab in RUNS:
    share = ALL[lab][1]
    print(f"Reading {lab:18s}: share of the subjects' components that two canonical ones explain {share[:2].sum():.1f}% (each: {np.round(share[:4], 1)})")
pairs = [(i, j) for i in range(5) for j in range(i)]
fig, axs = plt.subplots(1, 2, figsize=(8.5, 2.7))
for k, ax in enumerate(axs):
    C = np.array([SVD["m"][i]["comps"][k] for i in range(5)])
    r = [abs(np.corrcoef(C[i], C[j])[0, 1]) for i, j in pairs]
    print(f"Component {k + 1}: absolute correlation between subjects, 10 pairs: lowest {min(r):.2f}, mean {np.mean(r):.2f}, highest {max(r):.2f}")
    for c, n, col in zip(C, NAMES, COL):
        ax.plot(TC, c * np.sign(c @ ALL["i"][0][k]), color=col, lw=1, label=n)
    ax.axvline(0, color=GRAY, lw=0.8)
    ax.set(title=f"Component {k + 1} of each subject (sign matched)", xlabel="heartbeat cycle (0: PPG peak)")
axs[0].set_ylabel("component (a.u.)")
axs[1].legend(loc="center left", bbox_to_anchor=(1, 0.5));
#%% md
### fig5b-two-components-variance

> Two principal components explain more than 68% of the variance in the held-out half of the data in every subject.
#%% code claim:fig5b-two-components-variance
for k, lab in (("m", "main"), ("c", "code's filter")):
    two = np.array([s["cv"][1] for s in SVD[k]])
    print(f"{lab}: variance of the even responses explained by two components", dict(zip(NAMES, np.round(two, 1).tolist())),
          f"; lowest of the five subjects {two[:5].min():.1f}%, above 70% in {(two[:5] > 70).sum()} of 5; in-sample", [round(float(s["insample"][1]), 1) for s in SVD[k]])
fig, ax = plt.subplots(figsize=(5.5, 2.8))
for s, n, c in zip(SVD["m"], NAMES, COL):
    ax.plot(range(1, 11), s["cv"][:10], color=c, marker=".", label=n)
ax.axhline(68, color="k", lw=0.8, ls="--")
ax.axhspan(61.2, 68, color="k", alpha=0.08, lw=0)
ax.axvline(2, color=GRAY, lw=0.8)
ax.set(xlabel="number of components", ylabel="variance explained (%)", ylim=(0, 100), title="Held-out variance; dashed: the paper's 68%, shaded: its tolerance")
ax.legend(loc="center left", bbox_to_anchor=(1, 0.5));
#%% md
### fig5d-model-beats-retest

> The two-component model built from the other subjects predicts the left out subject's responses better than that
> subject's own test-retest data (relative RMSE below 1) in 46.5 to 83% of voxels.
#%% code claim:fig5d-model-beats-retest
for lab in RUNS:
    share, nan = [], []
    for f in FIT[lab]:
        use = ~f["zero"]  # the code drops voxels whose even response sums to 0
        share.append(100 * np.mean(f["rel"][use] < 1))
        nan.append(int(np.isnan(f["rel"][use]).sum()))
    share = np.array(share)
    print(f"Reading {lab:18s}", dict(zip(NAMES, np.round(share, 1).tolist())), f"; (a) five subjects {share[:5].min():.1f} to {share[:5].max():.1f}%, (b) six scans {share.min():.1f} to {share.max():.1f}%; NaN voxels kept {nan}")
print("Accepted: lower end 41.85 to 51.15, upper end 74.7 to 91.3. Voxels dropped because R2 is 0:", [int(f["zero"].sum()) for f in FIT["i"]], "of", len(FIT["i"][0]["zero"]))
fig, ax = plt.subplots(figsize=(5.8, 2.7))
b = np.linspace(0, 2, 61)
for f, n, c in zip(FIT["i"], NAMES, COL):
    r = f["rel"][~f["zero"]]
    ax.hist(r, b, histtype="step", color=c, density=True, label=f"{n}: {100 * np.mean(r < 1):.0f}% below 1, {100 * np.mean(r > 2):.0f}% off axis")
ax.axvline(1, color="k", lw=0.8)
ax.set(xlabel="error of the model over error of the retest", ylabel="density of voxels", title="Relative RMSE per voxel, reading (i)")
ax.legend(loc="center left", bbox_to_anchor=(1, 0.5));
#%% code
# Group maps in MNI space (bb07): mean R2, mean steepest slope and mean time over the six scans; region medians
REGM = {"anterior cingulate": COUNT["anterior cingulate"] >= 3, "insula": COUNT["insula (MCA)"] >= 3, "both pooled": COUNT["anterior cingulate and insula"] >= 3,
        "sinus": COUNT["veins (sinus)"] >= 3, "lateral ventricles": COUNT["lateral ventricles"] >= 3, "subarachnoid": COUNT["subarachnoid CSF"] >= 3}
NATIVE = {"anterior cingulate": lambda d, s: np.isin(d, bb.ACC), "insula": lambda d, s: np.isin(d, bb.INSULA),
          "both pooled": lambda d, s: np.isin(d, bb.ACC + bb.INSULA), "sinus": lambda d, s: s == bb.VENO,
          "lateral ventricles": lambda d, s: np.isin(d, bb.LATVENT), "subarachnoid": lambda d, s: s == bb.CSF}


def group(lab, when="time", scans=range(6)):
    """(a) medians over MNI voxels of the mean map; (b) medians in each scan's own space, averaged."""
    k = RUNS[lab][0]
    F = FIT[lab]
    r2 = np.mean([bb.to_mni(D[i][k]["R2"], IDX[i]) for i in scans], 0)
    sl = np.mean([bb.to_mni(F[i]["slope"], IDX[i]) for i in scans], 0)
    t = np.mean([bb.to_mni(F[i][when], IDX[i]) for i in scans], 0)
    a, b = {}, {}
    for n in REGM:
        sg = 1 if n in ("lateral ventricles", "subarachnoid") else -1
        m = REGM[n] & (r2 > 30) & (sg * sl > 0) & np.isfinite(t)
        a[n] = (np.median(t[m]), int(m.sum()))
        each = [np.median(F[i][when][NATIVE[n](*SEG[i]) & (D[i][k]["R2"] > 50) & (F[i]["sign"] == sg)]) for i in scans]
        b[n] = np.array(each)
    return a, b, (r2, sl, t)


GRP = {(lab, w): group(lab, w) for lab in RUNS for w in ("time", "true")}
FIVE = {lab: group(lab, "time", range(5)) for lab in ("i", "ii")}


def group_table(names):
    rows = []
    for (lab, w), (a, b, _) in list(GRP.items()) + [((lab, "time, five subjects"), v) for lab, v in FIVE.items()]:
        for rd in "ab":
            rows.append({"components": lab, "axis": {"time": "code", "true": "true"}.get(w, "code, 5 subjects"), "reading": f"({rd})"} |
                        {n: a[n][0] if rd == "a" else np.nanmean(b[n]) for n in names})
    return pd.DataFrame(rows)


print("Voxels behind the MNI medians, reading (i):", {n: v[1] for n, v in GRP["i", "time"][0].items()})


def native_plot(names, title):
    fig, ax = plt.subplots(figsize=(6, 2.5))
    for k, n in enumerate(names):
        ax.scatter(GRP["i", "time"][1][n], [k] * 6, c=COL, s=25)
        ax.plot([np.nanmean(GRP["i", "time"][1][n])] * 2, [k - 0.3, k + 0.3], color="k", lw=2)
        ax.plot([GRP["i", "time"][0][n][0]] * 2, [k - 0.3, k + 0.3], color="k", lw=2, ls=":")
    ax.axvline(0, color=GRAY, lw=0.8)
    ax.set(yticks=range(len(names)), yticklabels=names, xlabel="time of the extremum (cycles from the PPG peak)", title=title)
#%% md
### fig6a-arterial-minima-earlier

> Across the group, areas near the main cerebral arteries (anterior cingulate, insula) have their local minimum before
> the PPG peak and the superior sagittal sinus has it right after the peak.
#%% code claim:fig6a-arterial-minima-earlier
q = group_table(["anterior cingulate", "insula", "sinus"])
q["minima as claimed"] = (q["anterior cingulate"] < 0) & (q["insula"] < 0) & (q["sinus"] > 0)
q["sinus later than both"] = (q["sinus"] > q["insula"]) & (q["sinus"] > q["anterior cingulate"])
print("Median time of the local minimum (cycles); (a) MNI map, (b) own space, averaged:\n" + q.round(3).to_string(index=False))
r2, sl, t = GRP["i", "time"][2]
mni_plot(np.where((r2 > 30) & (sl < 0), t, np.nan), "Mean time of the local minimum, reading (i), voxels with mean R2 above 30", "cycles from PPG peak", "RdYlBu", (-0.25, 0.25))
v = t[(r2 > 30) & (sl < 0) & np.isfinite(t)]
print(f"Voxels beyond the color range: {100 * np.mean(np.abs(v) > 0.25):.1f}%")
native_plot(["anterior cingulate", "insula", "sinus"], "Each scan's median (dots), their mean (bar), MNI median (dotted)")
#%% md
### fig6a-artery-vein-separation

> The local minima of arterial areas and the superior sagittal sinus are separated by only about 20% of the cardiac
> cycle, about 200 ms at 60 beats per minute.
#%% code claim:fig6a-artery-vein-separation
q = group_table(["anterior cingulate", "insula", "both pooled", "sinus"])
for c, n in (("(a) ACC", "anterior cingulate"), ("(b) insula", "insula"), ("(c) pooled", "both pooled")):
    q[c] = 100 * (q["sinus"] - q[n])
print("Sinus minus arterial time (% of the cycle); the paper says about 20, accepted 18 to 22, partly 10 to 30:\n"
      + q[["components", "axis", "reading", "(a) ACC", "(b) insula", "(c) pooled"]].rename(columns={"reading": "regions in"}).round(1).replace({"(a)": "MNI", "(b)": "own space"}).to_string(index=False))
print(f"\nSpread of all plotted minima, 10th to 90th percentile (does not decide): {100 * np.percentile(v, 10):.1f} to {100 * np.percentile(v, 90):.1f}%")
fig, ax = plt.subplots(figsize=(5.5, 2.5))
for n, c in (("anterior cingulate", RED), ("insula", "#E69F00"), ("sinus", BLUE)):
    m = REGM[n] & (r2 > 30) & (sl < 0) & np.isfinite(t)
    ax.hist(100 * t[m], np.arange(-50, 51, 2), density=True, histtype="step", color=c, lw=2, label=n)
    ax.axvline(100 * np.median(t[m]), color=c, ls="--", lw=1)
ax.set(xlabel="time of the minimum (% of the cycle)", ylabel="density of voxels", xlim=(-30, 40), title="MNI voxels by region (dashed: medians)")
ax.legend();
#%% md
### fig6b-ventricle-maxima-earlier

> Across the group, the ventricles have the earliest local maxima, before the PPG peak, and the subarachnoid cisterns
> and spaces have later maxima, after the peak.
#%% code claim:fig6b-ventricle-maxima-earlier
q = group_table(["lateral ventricles", "subarachnoid"])
q["maxima as claimed"] = (q["lateral ventricles"] < 0) & (q["subarachnoid"] > 0)
q["ventricles earlier"] = q["lateral ventricles"] < q["subarachnoid"]
print("Median time of the local maximum (cycles); (a) MNI map, (b) own space, averaged:\n" + q.round(3).to_string(index=False))
mni_plot(np.where((r2 > 30) & (sl > 0), t, np.nan), "Mean time of the local maximum, reading (i), voxels with mean R2 above 30", "cycles from PPG peak", "PuOr_r", (-0.25, 0.25))
w = t[(r2 > 30) & (sl > 0) & np.isfinite(t)]
print(f"Voxels beyond the color range: {100 * np.mean(np.abs(w) > 0.25):.1f}%")
native_plot(["lateral ventricles", "subarachnoid"], "Each scan's median (dots), their mean (bar), MNI median (dotted)")
#%% md
### fig6b-csf-separation

> Local maxima in different CSF spaces are separated by only about 20% of the cardiac cycle.
#%% code claim:fig6b-csf-separation
q = group_table(["lateral ventricles", "subarachnoid"])
q["subarachnoid minus ventricles (%)"] = 100 * (q["subarachnoid"] - q["lateral ventricles"])
print("The paper says about 20, accepted 18 to 22, partly 10 to 30:\n" + q.round(4).to_string(index=False))
print(f"\nSpread of all plotted maxima, 10th to 90th percentile (does not decide): {100 * np.percentile(w, 10):.1f} to {100 * np.percentile(w, 90):.1f}%")
each = 100 * (GRP["i", "time"][1]["subarachnoid"] - GRP["i", "time"][1]["lateral ventricles"])
print("Each scan, own space, reading (i):", dict(zip(NAMES, np.round(each, 1).tolist())))
fig, ax = plt.subplots(figsize=(5.5, 2.5))
ax.bar(NAMES, each, color=COL)
ax.axhspan(18, 22, color="#009E73", alpha=0.3, lw=0)
ax.axhspan(10, 30, color="#009E73", alpha=0.12, lw=0)
ax.axhline(each.mean(), color="k", ls="--", lw=1)
ax.axhline(0, color="k", lw=0.8)
ax.set(ylabel="% of the cycle", title="Subarachnoid minus ventricle time, own space (dashed: mean;\ngreen: 18 to 22 and 10 to 30)");
#%% code
def medians(lab, sg, early, late, when="time"):
    k, rows = RUNS[lab][0], []
    for o, f, (d, s), c in zip(D, FIT[lab], SEG, CYCLE[k]):
        m = (o[k]["R2"] >= 50) & (s > 0) & (f["sign"] == sg)
        e, l = m & early(d, s), m & late(d, s)
        rows.append({"early": np.median(f[when][e]), "late": np.median(f[when][l]), "n early": int(e.sum()), "n late": int(l.sum()), "cycle (ms)": 1000 * c})
    q = pd.DataFrame(rows, index=NAMES)
    q["late - early"] = q["late"] - q["early"]
    q["ms"] = q["late - early"] * q["cycle (ms)"]
    return q


def strip(q, title, a, b):
    fig, ax = plt.subplots(figsize=(5.5, 2.5))
    for k, n in enumerate(NAMES):
        ax.plot([q["early"][n], q["late"][n]], [k, k], color=GRAY, lw=1)
        ax.plot(q["early"][n], k, "o", color=RED, label=a if k == 0 else None)
        ax.plot(q["late"][n], k, "s", color=BLUE, label=b if k == 0 else None)
    ax.axvline(0, color=GRAY, lw=0.8)
    ax.set(yticks=range(6), yticklabels=NAMES, xlabel="median time (cycles from the PPG peak)", title=title)
    ax.invert_yaxis()
    ax.legend(loc="center left", bbox_to_anchor=(1, 0.5))
#%% md
### fig7ab-individual-minima

> Individual subjects also show early local minima near the three main cerebral arteries and later local minima around
> the superior sagittal sinus.
#%% code claim:fig7ab-individual-minima
art, vein = lambda d, s: np.isin(d, bb.ZONE1), lambda d, s: s == bb.VENO
left = lambda d, s: np.isin(d, [l for l in bb.ZONE1 if l < 2000])
for lab in RUNS:
    q = medians(lab, -1, art, vein)
    print(f"Median time of the local minimum (cycles), reading {lab}:\n{q.round(3).to_string()}")
    print("  arteries earlier in", int((q["late - early"] > 0)[:5].sum()), "of 5 subjects; left hemisphere only:", int((medians(lab, -1, left, vein)["late - early"] > 0)[:5].sum()), "of 5\n")
strip(medians("i", -1, art, vein), "Local minima in each scan, reading (i)", "arteries (zone 1)", "veins")
#%% md
### fig7c-arteries-200ms-earlier

> In subjects 1 and 2, whose heart rates differ, arterial responses peak about 200 ms earlier than venous responses.
#%% code claim:fig7c-arteries-200ms-earlier
def red_blue(lab, pcs=None):
    k, out = RUNS[lab][0], []
    for i in (0, 1):
        f = FIT[lab][i] if pcs is None else bb.fit_model(D[i][k], CYCLE[k][i], pcs)
        m = (D[i][k]["R2"] >= 50) & (SEG[i][1] > 0) & (f["sign"] == -1)
        out.append(1000 * CYCLE[k][i] * (np.median(f["time"][m & (f["time"] > 0)]) - np.median(f["time"][m & (f["time"] < 0)])))
    return np.array(out)


print("Heart rates:", [round(60 / c, 1) for c in CYCLE["m"][:2]], "beats per minute. Venous minus arterial time in ms, subjects 1 and 2 (paper: 200 each, accepted 180 to 220, partly 100 to 300):")
for lab in RUNS:
    print(f"  reading {lab:18s} (a) zone 1 against veins {medians(lab, -1, art, vein)['ms'][:2].values.round(0)}, (b) before against after the PPG peak {red_blue(lab).round(0)}"
          f", (b) with the components of all five subjects {red_blue(lab, ALL[lab][0]).round(0)}")
fig, axs = plt.subplots(1, 2, figsize=(8, 2.6), sharex=True)
for i, ax in enumerate(axs):
    m = (D[i]["m"]["R2"] >= 50) & (FIT["i"][i]["sign"] == -1)
    t = 1000 * CYCLE["m"][i] * FIT["i"][i]["time"]
    for f, n, c in ((art, "arteries (zone 1)", RED), (vein, "veins", BLUE)):
        x = t[m & f(*SEG[i])]
        ax.hist(x, np.arange(-620, 621, 40), density=True, histtype="step", color=c, lw=2, label=n)
        ax.axvline(np.median(x), color=c, ls="--", lw=1)
    ax.axvline(np.median(t[m & art(*SEG[i])]) + 200, color="k", ls=":", lw=1, label="arteries + 200 ms")
    ax.set(title=f"Subject {i + 1} (dashed: medians)", xlabel="time of the local minimum (ms)")
axs[0].set_ylabel("density of voxels")
axs[1].legend(loc="center left", bbox_to_anchor=(1, 0.5));
#%% md
### fig8-individual-maxima

> Individual subjects also show early local maxima near the ventricles and later local maxima near the subarachnoid
> cisterns.
#%% code claim:fig8-individual-maxima
vent, csf = lambda d, s: s == bb.VENT, lambda d, s: s == bb.CSF
lat = lambda d, s: np.isin(d, bb.LATVENT)
for lab in RUNS:
    q = medians(lab, 1, vent, csf)
    print(f"Median time of the local maximum (cycles), reading {lab}:\n{q.round(3).to_string()}")
    print("  ventricles earlier in", int((q["late - early"] > 0)[:5].sum()), "of 5 subjects; lateral ventricles only:", int((medians(lab, 1, lat, csf)["late - early"] > 0)[:5].sum()), "of 5\n")
strip(medians("i", 1, vent, csf), "Local maxima in each scan, reading (i)", "ventricles", "other CSF")
#%% md
### fig8-individual-differences

> Subjects differ in where the later local maxima (subarachnoid spaces) lie, with more spatial variability across
> subjects than for the early maxima of the ventricles.
#%% code claim:fig8-individual-differences
def dice(lab, reading):
    k, sets = RUNS[lab][0], {"early": [], "late": []}
    for i in range(5):
        f, v = FIT[lab][i], SEG[i][1] == bb.VENT
        m = (D[i][k]["R2"] > 50) & (f["sign"] == 1)
        a, b = m & (f["time"] < 0), m & (f["time"] > 0)
        if reading == "b":
            a, b = a & v, b & ~v
        sets["early"].append(bb.to_mni(a, IDX[i]) == 1)
        sets["late"].append(bb.to_mni(b, IDX[i]) == 1)
    return {n: np.array([2 * (x[i] & x[j]).sum() / (x[i].sum() + x[j].sum()) for i, j in pairs]) for n, x in sets.items()}


DICE = {(lab, r): dice(lab, r) for lab in RUNS for r in "ab"}
print("Dice overlap between two subjects in MNI space, ten pairs of the five subjects:")
for (lab, r), q in DICE.items():
    print(f"  components {lab:18s} reading ({r}): early {q['early'].mean():.4f}, late {q['late'].mean():.4f}; late lower in {(q['late'] < q['early']).sum()} of 10 pairs")
fig, axs = plt.subplots(1, 2, figsize=(7, 2.7), sharey=True)
for ax, r in zip(axs, "ab"):
    q = DICE["i", r]
    for x, y in zip(q["early"], q["late"]):
        ax.plot([0, 1], [x, y], color=GRAY, marker="o", ms=3, lw=0.8)
    ax.plot([0, 1], [q["early"].mean(), q["late"].mean()], color=RED, marker="o", lw=2.5, label="mean")
    ax.set(xticks=[0, 1], xlim=(-0.3, 1.3), ylim=(0, None), title={"a": "(a) all early, all late maxima", "b": "(b) early in, late outside ventricles"}[r])
    ax.set_xticklabels(["early maxima", "late maxima"])
axs[0].set_ylabel("Dice overlap of two subjects")
axs[0].legend();
#%% md
## Claims on Supplemental Figure 4B
#%% md
### suppfig4b-two-weight-groups

> The weights of highly reliable voxels on the two canonical components fall into two groups, low PC1 with high PC2
> (minima, vascular) and high PC1 with low PC2 (maxima, CSF), in every dataset.
#%% code claim:suppfig4b-two-weight-groups
def groups(lab, reading):
    rows = []
    for o, f in zip(D, FIT[lab]):
        m = (o[RUNS[lab][0]]["R2"] if reading == "a" else f["fitR2"]) > 70
        b, s = f["beta"][m], f["sign"][m]
        lo, hi = (b[:, 0] < 0) & (b[:, 1] > 0), (b[:, 0] > 0) & (b[:, 1] < 0)
        rows.append({"voxels": int(m.sum()), "in the two groups": (lo | hi).mean(), "low PC1, high PC2": int(lo.sum()), "high PC1, low PC2": int(hi.sum()),
                     "minima in the first": (s[lo] == -1).mean(), "maxima in the second": (s[hi] == 1).mean()})
    return pd.DataFrame(rows, index=NAMES)


for lab in RUNS:
    for r in "ab":
        print(f"Components {lab}, reading ({r}) {'R2 of odd against even' if r == 'a' else 'fit of the model'} above 70:\n{groups(lab, r).round(3).to_string()}\n")
fig, axs = plt.subplots(1, 6, figsize=(12, 2.4), sharex=True, sharey=True)
L = 1.5
for ax, o, f, n, c in zip(axs, D, FIT["i"], NAMES, CYCLE["m"]):
    m = np.flatnonzero(o["m"]["R2"] > 70)
    b, s = f["beta"][m], f["sign"][m]
    L = np.abs(b).max() if n == "S1" else max(L, np.abs(b).max())
    for g, col in ((-1, BLUE), (1, RED)):
        ax.plot(*b[s == g][::4].T, ".", ms=2, color=col, label={-1: "minimum", 1: "maximum"}[g])
    ax.axhline(0, color=GRAY, lw=0.6)
    ax.axvline(0, color=GRAY, lw=0.6)
    ax.set(title=f"{n}, {60 / c:.0f} bpm", xlabel="weight on PC1")
axs[0].set(ylabel="weight on PC2", xlim=(-L, L), ylim=(-L, L))
axs[0].legend(markerscale=4)
fig.suptitle("Voxels with R2 above 70 (one in four drawn), reading (i); the two groups are upper left and lower right", fontsize=9);
#%% md
### suppfig4b-heart-rates

> The six SMS scans had heart rates of 49, 73, 75, 66, 60 and 54 beats per minute (subjects 1 to 5, then subject 1
> session 2).
#%% code claim:suppfig4b-heart-rates
paper = np.array([49, 73, 75, 66, 60, 54])
for k, lab in (("m", "main"), ("c", "code's filter")):
    hr = 60 / np.array(CYCLE[k])
    print(f"{lab}: {dict(zip(NAMES, np.round(hr, 1).tolist()))}; difference from the paper {np.round(hr - paper, 1)}")
hr = 60 / np.array(CYCLE["m"])
fig, ax = plt.subplots(figsize=(5, 2.5))
ax.errorbar(range(6), paper, 0.1 * paper, fmt="none", color=GRAY, capsize=4, label="paper, 10%")
ax.scatter(range(6), hr, c=COL, zorder=3, label="measured")
ax.set(xticks=range(6), xticklabels=NAMES, ylabel="beats per minute", ylim=(0, 90), title="Heart rate of each scan")
ax.legend(loc="lower right");
E
(ONLY=sanity,sagittal-sinus $TMPDIR/dev/bin/python dev.py cells1.py cells2.py > o2b.txt 2>&1; grep -n "Traceback\|Error\|Variant\|in MNI space" o2b.txt) &
($TMPDIR/dev/bin/python - <<'E'
# COUNT is needed by cells3: keep only the cells it depends on
s=open('cells2.py').read().split('#%% ')
need=[c for c in s if c.startswith('code') and ('GROUP = {' in c)]
open('cells2dep.py','w').write(''.join('#%% '+c for c in need))
E
$TMPDIR/dev/bin/python dev.py cells1.py cells2dep.py cells3.py > o3.txt 2>&1) &
wait; awk '/### untagged/&&!p{p=1} p' o3.txt; grep -c Traceback o3.txt
ls $TMPDIR/bb >/dev/null; python3 -c "print()"
```

```
48:Subject 1's R2 map in MNI space against the deposited one: correlation 1.000000, 3 of 5597425 voxels differ by more than 0.005
98:Variant, vein voxels at the midline above the ventricles ([23, 14, 0, 19, 14, 26] voxels; a scan with none is left out): minimum at 0.020 cycles
######## untagged
Voxels with a fitted curve, per scan: [25712, 10750, 20532, 19073, 16074, 25709]
[12.0 s]

######## fig5a-components-consistent
Reading i                 : share of the subjects' components that two canonical ones explain 95.7% (each: [49.7 46.   2.4  0.8])
Reading ii                : share of the subjects' components that two canonical ones explain 67.4% (each: [34.5 32.8 18.2 10.5])
Reading ii, code's filter : share of the subjects' components that two canonical ones explain 67.5% (each: [34.6 32.9 19.7  9.5])
Component 1: absolute correlation between subjects, 10 pairs: lowest 0.81, mean 0.91, highest 0.97
Component 2: absolute correlation between subjects, 10 pairs: lowest 0.69, mean 0.87, highest 0.96
[0.1 s]

######## fig5b-two-components-variance
main: variance of the even responses explained by two components {'S1': 70.8, 'S2': 81.4, 'S3': 69.3, 'S4': 75.3, 'S5': 71.2, 'S1 ses-2': 73.3} ; lowest of the five subjects 69.3%, above 70% in 4 of 5; in-sample [71.3, 83.4, 71.6, 77.1, 73.6, 74.5]
code's filter: variance of the even responses explained by two components {'S1': 70.9, 'S2': 80.9, 'S3': 69.0, 'S4': 76.1, 'S5': 71.0, 'S1 ses-2': 73.1} ; lowest of the five subjects 69.0%, above 70% in 4 of 5; in-sample [71.3, 82.3, 71.9, 77.3, 73.5, 74.5]
[0.1 s]

######## fig5d-model-beats-retest
[... 250 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dv; wc -l *.py; cat rs.py co.py v.py h.py | cut -c1-220; $TMPDIR/dev/bin/python - <<'E'
import sys;sys.path.insert(0,'entries/hermes-2022')
import brainbeat as bb
F=bb.files()
for k in F:
    if 'sub-1/ses-1' in k or not k.startswith(('sub-','derivatives/brainbeat/sub','derivatives/spm','sourcedata/sub','derivatives/rs_fmri/sub')) or 'sub-IRIS009' in k or ('sub-5' in k and 'sourcedata' in k): print(F[k]['size'],k)
E
```

```
22 a.py
   22 b.py
    8 c.py
   27 co.py
   24 d1.py
   34 d2.py
   19 d3.py
   65 d4.py
   13 e.py
   15 f.py
   18 g.py
   27 h.py
   36 rs.py
   14 v.py
  344 total
import sys,os,pickle;sys.path.insert(0,"entries/hermes-2022")
from brainbeat import *
import warnings;warnings.simplefilter("ignore")
np.set_printoptions(precision=3,suppress=True,linewidth=190)
from concurrent.futures import ThreadPoolExecutor
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dv; grep -ln "ECG\|RESP\|rmssd\|trigger\|halfdata\|reslice\|T2s" *.py; for f in e f g; do echo "=== $f"; cut -c1-240 $f.py; done; ls $TMPDIR/bb; cat entries/hermes-2022/entry.yaml; ls entries | head -20
```

```
a.py
d2.py
d3.py
=== e
import sys,os,pickle,time;sys.path.insert(0,"entries/hermes-2022")
from brainbeat import *
from concurrent.futures import ThreadPoolExecutor
def one(i):
    s=SCANS[i];o=pickle.load(open(os.environ["TMPDIR"]+f"/red{i}.pkl","rb"))
    w=nii(deriv(*s,pre="wf")+"_codPPG.nii");W=np.asarray(w.dataobj);idx=mni_index(s);m=to_mni(o["c"]["R2"]/100,idx).reshape(MNI_SHAPE)
    out=[s,np.diag(w.affine),w.affine[:3,3]]
    for nm,z in(("as is",m),("flipx",m[::-1])):
        ok=np.isfinite(W)&np.isfinite(z);out.append((nm,round(np.corrcoef(W[ok],z[ok])[0,1],4),round((np.abs(W-z)[ok]<2e-5).mean(),4)))
    f=flat(np.asarray(nii(deriv(*s,pre="f")+"_codPPG.nii").dataobj));out.append(("f max diff",np.nanmax(np.abs(f-o["c"]["R2"]/100))))
    return out
with ThreadPoolExecutor(3) as e:
    for r in e.map(one,range(6)): print(*r)
=== f
import sys,os;sys.path.insert(0,"entries/hermes-2022")
from brainbeat import *
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dv; cat a.py d2.py d3.py; cat $TMPDIR/bb/scripts/bb12* | head -80; cat $TMPDIR/bb/physio/physioGet.m | grep -n -i -A25 "resp" | head -90
```

```
import json,os,time,io,gzip,requests,numpy as np,nibabel as nib,scipy.io as sio
T=os.environ["TMPDIR"]
F={x["filename"]:x for x in json.load(open(T+"/files.json"))}
def get(n): r=requests.get(F[n]["urls"][0]);r.raise_for_status();return r.content
t=time.time()
n="sub-1/ses-1/func/sub-1_ses-1_task-rest_acq-4mmFA48_run-1"
b=get(n+"_bold.nii.gz");print(len(b),time.time()-t)
im=nib.Nifti1Image.from_bytes(gzip.decompress(b));print(time.time()-t);print(im.header)
for k in("PPG","RESP"):
    print(get(n+f"_recording-{k}_physio.json")); d=gzip.decompress(get(n+f"_recording-{k}_physio.tsv.gz"));print(len(d.split()),d[:80])
n="derivatives/brainbeat/sub-1/ses-1/sub-1_ses-1_task-rest_acq-4mmFA48_run-1"
for s in("_AcpcXform_new.mat","_PPGtrigResponseT.mat","_pc12.mat"):
    m=sio.loadmat(io.BytesIO(get(n+s)));print({k:(v.shape,v if v.size<60 else '') for k,v in m.items() if k[0]!='_'})
for s in("_PPGtrigResponse.nii.gz","_codPPG.nii.gz","_codPPG_lessData.nii.gz","_combineSegm.nii.gz","_r_DKTatlas_aseg.nii.gz","_space-T1w_canoPc1Weights.nii"):
    x=get(n+s);x=gzip.decompress(x) if s.endswith("gz") else x
    i=nib.Nifti1Image.from_bytes(x);print(s,i.shape,i.header.get_data_dtype(),i.header["descrip"]);print(i.affine,i.header["pixdim"])
for k in F:
    if "physio.json" in k: print(k.split("/")[-1],get(k).decode().replace("\n",""))
for n in [k for k in F if k.endswith("bold.nii.gz")]:
    r=requests.get(F[n]["urls"][0],headers={"Range":"bytes=0-9999"}).content
[... 220 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb; cat scripts/bb10* | head -70; cat scripts/bb11* | head -130; sed -n 1,200p scripts/bb09* | grep -v "^$" | cut -c1-160 | head -150; $TMPDIR/dev/bin/python - <<'E'
import sys;sys.path.insert(0,'entries/hermes-2022')
import brainbeat as bb
print(bb.read('README').decode());print(bb.read('dataset_description.json').decode())
for k in bb.files():
    if k.startswith('sourcedata') or 'ECG' in k or 'vein' in k.lower() or 'field' in k.lower() or 'fmap' in k: print(k)
E
```

```
%
% This script makes Supplemental Figure 1 from:
%
%%%%% Measuring brain beats: cardiac-aligned fast fMRI signals %%%%%
% Dora Hermes, Hua Wu, Adam Kerr, Brian Wandell
%
%

clear all
close all

%% Data directory 

[~,dDir] = bbPath;

%%
sub_label = 'sub-5';
ses_label = 'ses-1';

% load fMRI
[... 421 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'E'
p='cells3.py';s=open(p).read()
a=s.index('d = np.asarray(bb.nii(bb.deriv(*SCANS[0]) + "_modelOnset');b=s.index('for lab in FIT:\n        t = ')
s=s[:a]+'''d = bb.flat(np.asarray(bb.nii(bb.deriv(*SCANS[0]) + "_space-T1w_modelOnset.nii").dataobj)).ravel()
'''+s[b:].replace('''for lab in FIT:
        t = FIT[lab][0]["time"]
        ok = np.isfinite(t) & np.isfinite(d)
        print(''','''for lab in FIT:
    t = FIT[lab][0]["time"]
    ok = np.isfinite(t) & np.isfinite(d)
    print(''',1)
s=s.replace("reading ({r}): early {q['early'].mean():.4f}","reading ({r}): early {q['early'].mean():.4f}")
open(p,'w').write(s)
E
cat > cells4.py <<'E'
#%% md
## Claims on Figure 9: conventional resting-state scans

Only reading (a) can be run, the finished averages that the code of Figure 9 loads (`derivatives/rs_fmri`), because the
resting-state series and their PPG are not in the dataset. Region curves are medians over voxels, as in `bb09`. How
these averages were smoothed and interpolated to 248 points is in neither the text nor the code.
#%% code
RT = REST[0]["t"]
print(f"Time axis of the averages: {RT[0]:.3f} to {RT[-1]:.3f} cycles, {len(RT)} points; the same in all five: {all(np.allclose(r['t'], RT) for r in REST)}")
w15 = (RT >= -0.5) & (RT <= 1.5)
RN = [r.replace("IRIS", "IRIS ") for r in bb.RS]


def rest(labels, stat="median"):
    return np.array([np.mean([r[stat][l] for l in labels], 0) for r in REST])


def rest_row(name, C):
    M = C.mean(0)
    s, t, _ = bb.extremum(M[w15], RT[w15])
    es, et, _ = bb.extremum(C[:, w15], RT[w15])
    print(f"{name:38s} mean curve: local {'minimum' if s[0] < 0 else 'maximum'} at {t[0]:.3f} cycles (steepest fall {np.diff(M[w15]).min():.4f}, rise {np.diff(M[w15]).max():.4f});"
          f" subjects: {' '.join(('-' if a < 0 else '+') + f' {b:.2f}' for a, b in zip(es, et))}")


def rest_plot(C, title):
    fig, ax = plt.subplots(figsize=(5.4, 2.6))
    for y, n, c in zip(C, RN, COL):
        ax.plot(RT[w15], y[w15], color=c, lw=0.9, label=n)
    ax.plot(RT[w15], C.mean(0)[w15], color="k", lw=2.5, label="mean")
    ax.axvline(0, color=GRAY, lw=0.8)
    ax.set(title=title, xlabel="heartbeat cycle (0: PPG peak)", ylabel="signal (%)")
    ax.legend(loc="center left", bbox_to_anchor=(1, 0.5))
#%% md
### fig9a-resting-insula-minimum

> In conventional resting-state fMRI (TR 2 s), the left insula shows a cardiac aligned response with a local minimum, as
> in the SMS data.
#%% code claim:fig9a-resting-insula-minimum
rest_row("Left insula (text), median", rest([1035]))
rest_row("Right insula (code of bb09), median", rest([2035]))
rest_row("Left insula, mean over voxels", rest([1035], "mean"))
print("(- minimum, + maximum and its time in each subject)")
rest_plot(rest([1035]), "Left insula, five resting-state subjects")
#%% md
### fig9b-resting-ventricle-maximum

> In conventional resting-state fMRI, the lateral ventricles show a cardiac aligned response with a local maximum, as in
> the SMS data.
#%% code claim:fig9b-resting-ventricle-maximum
rest_row("Lateral ventricles, median", rest(bb.LATVENT))
rest_row("Lateral ventricles, mean over voxels", rest(bb.LATVENT, "mean"))
rest_plot(rest(bb.LATVENT), "Lateral ventricles, five resting-state subjects")
#%% md
### fig9d-resting-decrease-with-distance

> In resting-state fMRI too, the amplitude of cardiac pulsations in gray matter decreases with distance from the three
> main cerebral arteries.
#%% code claim:fig9d-resting-decrease-with-distance
RZ = {st: [bb.zone_curves(lambda l: r[st][l]) for r in REST] for st in ("median", "mean")}
RAMP = {(st, k): {a: np.array([bb.amplitude(z[a], RT, *win) for z in RZ[st]]) for a in bb.ZONES} for st in RZ for k, win in {"a": (-1, 0), "b": (-0.5, 0.5)}.items()}
for k, lab in (("a", "(a) the cycle before the peak"), ("b", "(b) -0.5 to 0.5 cycle")):
    for a, A in RAMP["median", k].items():
        m = A.mean(0)
        print(f"{lab:30s} {a}: mean amplitude of zones 1 to 4 {m}; zone 1 largest and zone 4 below it: {m.argmax() == 0 and m[3] < m[0]}; subjects with zone 1 above zone 4: {(A[:, 0] > A[:, 3]).sum()} of 5")
zone_plot(RAMP["median", "a"], RN, "Amplitude by distance from each artery's input, resting-state averages")
#%% md
### fig9-sms-larger-modulation

> The cardiac signal modulation is larger in the SMS scans than in the resting-state scans.
#%% code claim:fig9-sms-larger-modulation
def sms_region(labels, st):
    f = {"mean": np.mean, "median": np.median}[st]
    return np.array([bb.to_cycle(np.mean([f(o["m"]["resp"][g[0] == l], 0) for l in labels], 0), c) for o, g, c in zip(D, SEG, CYCLE["m"])])


SMSMED = [bb.zone_curves(lambda l: bb.to_cycle(np.median(o["m"]["resp"][g[0] == l], 0), c)) for o, g, c in zip(D, SEG, CYCLE["m"])]
rows = {}
for a in bb.ZONES:
    rows[f"{a} zone 1"] = [AMP["main"][a][:, 0], RAMP["median", "a"][a][:, 0], RAMP["median", "b"][a][:, 0],
                           np.array([bb.amplitude(z[a][0], TC) for z in SMSMED]), RAMP["mean", "a"][a][:, 0]]
for n, l in (("left insula", [1035]), ("right insula", [2035]), ("lateral ventricles", bb.LATVENT)):
    rows[n] = [bb.amplitude(sms_region(l, "mean"), TC), bb.amplitude(rest(l), RT, -1, 0), bb.amplitude(rest(l), RT), bb.amplitude(sms_region(l, "median"), TC), bb.amplitude(rest(l, "mean"), RT, -1, 0)]
q = pd.DataFrame({n: [x.mean() for x in v] for n, v in rows.items()}, index=["SMS (mean)", "rest (median), cycle before peak", "rest (median), -0.5 to 0.5", "SMS median", "rest mean"]).T
q["SMS larger, as in the code"] = (q.iloc[:, 0] > q.iloc[:, 1]) & (q.iloc[:, 0] > q.iloc[:, 2])
q["larger, both medians"], q["larger, both means"] = q["SMS median"] > q.iloc[:, 1], q["SMS (mean)"] > q["rest mean"]
print("Mean amplitude over subjects (%), statistic over voxels in brackets:\n" + q.T.round(3).to_string())
fig, axs = plt.subplots(1, 2, figsize=(9, 2.8), sharey=True)
for ax, (i, j), tt in zip(axs, ((0, 1), (3, 1)), ("as in the code: SMS mean, rest median", "variant: median in both")):
    for k, (n, v) in enumerate(rows.items()):
        ax.scatter([k - 0.15] * len(v[i]), v[i], color=RED, s=14, label="SMS, six scans" if k == 0 else None)
        ax.scatter([k + 0.15] * len(v[j]), v[j], color=BLUE, s=14, marker="s", label="resting state, five subjects" if k == 0 else None)
        ax.plot([k - 0.28, k - 0.02], [v[i].mean()] * 2, color=RED, lw=2)
        ax.plot([k + 0.02, k + 0.28], [v[j].mean()] * 2, color=BLUE, lw=2)
    ax.set(xticks=range(6), title=tt, ylim=(0, None))
    ax.set_xticklabels(list(rows), rotation=25, ha="right")
axs[0].set_ylabel("amplitude (%)")
axs[0].legend();
#%% md
### fig9-resting-noisier (blocked)

> Cardiac aligned responses have similar characteristics in both acquisitions but are noisier in the resting-state scans
> than in the SMS scans.

Blocked, `data_missing`. The criterion asks for both readings. Reading (a), odd against even R2 per voxel, needs the
resting-state series with their PPG, which are not in the dataset. Reading (b) can be run on the averages and is shown:
#%% code
for n, l in (("left insula", [1035]), ("lateral ventricles", bb.LATVENT)):
    for lab, C, t in (("SMS, six scans", sms_region(l, "mean"), TC), ("SMS, five subjects", sms_region(l, "mean")[:5], TC), ("resting state", rest(l), RT)):
        w = (t > -0.5) & (t < 0.5)
        print(f"{n:20s} {lab:20s} standard error over amplitude of the mean curve: {(C.std(0, ddof=1) / len(C) ** 0.5)[w].mean() / bb.amplitude(C.mean(0), t):.3f}")
#%% md
### signal-equation-t1-sensitivity

> By the gradient echo signal equation, the SMS sequence is more sensitive to changes in T1 than the resting-state
> sequence and slightly less sensitive to changes in T2*.
#%% code claim:signal-equation-t1-sensitivity
SEQ = {"SMS": (0.0116, 48, 0.25), "rest": (0.0275, 77, 2.0)}  # TE (s), flip angle (degrees), TR (s), from the Methods
TISSUE = {"gray matter": (1.3, 0.015), "blood": (1.7, 0.049), "CSF": (4.4, 0.3),  # the code's legacy script
          "gray matter, Wansapura 1999": (1.331, 0.0516), "blood, Stanisz 2005 T1": (1.932, 0.05)}  # variants
rows, e = [], 1e-4
for n, (T1, T2s) in TISSUE.items():
    v = {}
    for k, p in SEQ.items():
        s = bb.spoiled(*p, T1, T2s)
        v[k] = np.array([bb.spoiled(*p, T1 * (1 + e), T2s) - s, bb.spoiled(*p, T1, T2s * (1 + e)) - s]) / e
        v[k + " rel"] = np.abs(v[k] / s)
    a, b, ar, br = np.abs(v["SMS"]), np.abs(v["rest"]), v["SMS rel"], v["rest rel"]
    rows.append({"tissue": n, "T1 rel. SMS": ar[0], "T1 rel. rest": br[0], "T2* rel. SMS": ar[1], "T2* rel. rest": br[1], "T2* ratio": ar[1] / br[1],
                 "holds, relative": ar[0] > br[0] and ar[1] < br[1], "T1 abs. SMS": a[0], "T1 abs. rest": b[0], "T2* abs. SMS": a[1], "T2* abs. rest": b[1],
                 "holds, absolute": a[0] > b[0] and a[1] < b[1]})
q = pd.DataFrame(rows).set_index("tissue")
print("Signal change per relative change of T1 or T2*, relative to the signal and absolute (fraction of M0):\n" + q.T.round(3).to_string())
fig, ax = plt.subplots(figsize=(5.5, 2.6))
T1 = np.linspace(0.5, 5, 60)
for (k, p), c in zip(SEQ.items(), (RED, BLUE)):
    s = bb.spoiled(*p, T1, 0.05)
    ax.plot(T1, np.abs(bb.spoiled(*p, T1 * (1 + e), 0.05) - s) / e / s, color=c, label=k)
for n, (x, _) in list(TISSUE.items())[:3]:
    ax.axvline(x, color=GRAY, lw=0.8, ls=":")
    ax.text(x, 1.02, n, fontsize=7, ha="center")
ax.set(xlabel="T1 (s)", ylabel="relative change", ylim=(0, 1.1), title="Relative signal change for a small relative change in T1")
ax.legend(loc="lower right");
#%% md
## Claims on the supplement: physiology and scan length
#%% md
### suppfig1-fewer-false-peaks

> The authors' PPG peak detection is more reliable than the scanner software's, which marks false peaks and misses some.
#%% code claim:suppfig1-fewer-false-peaks
o = D[4]
name = "sourcedata/sub-5/sub-5_ses-1_task-rest_acq-4mmFA48_run-1_PPG{}_raw.tsv"
raw, trig = (np.array(bb.read(name.format(k)).split(), float) for k in ("Data", "Trig"))
off = (len(raw) - len(o["ppg"])) / 100  # the scan starts this long after the recording
P = bb.period(o["ppg"], 100, 5)
print(f"Raw samples equal to the BIDS recording: {np.array_equal(raw, o['ppg_raw'])}. Period {P:.2f} s, 70% of it {0.7 * P:.2f} s")
series = {"authors' method": o["m"]["peaks"] + off, "scanner": trig / 100}
whole = {"authors' method": bb.peaks(raw, 100), "scanner": trig / 100}
for lab, lo, hi, S in (("(a) 230 to 250 s", 230, 250, series), ("(b) the scan", off, np.inf, series), ("(b) whole recording", 0, np.inf, whole)):
    for n, x in S.items():
        v = np.diff(x[(x >= lo) & (x <= hi)])
        print(f"{lab:20s} {n:16s} {len(v) + 1:4d} peaks; intervals below 70% of the period: {(v < 0.7 * P).sum():3d}, above 150%: {(v > 1.5 * P).sum():2d}; standard deviation {v.std(ddof=1):.3f} s; range {v.min():.2f} to {v.max():.2f} s")
fig, axs = plt.subplots(1, 2, figsize=(10, 2.6), width_ratios=(2, 1))
x = np.arange(1, len(raw) + 1) / 100
m = (x >= 230) & (x <= 250)
axs[0].plot(x[m], raw[m], color="k", lw=0.8)
for (n, p), c, y in zip(series.items(), (BLUE, RED), (3, -3)):
    p = p[(p >= 230) & (p <= 250)]
    axs[0].plot(p, np.interp(p, x, raw) + y, "v" if y > 0 else "^", color=c, label=n)
axs[0].set(xlabel="time in the recording (s)", ylabel="PPG (scanner units)", title="Subject 5: peaks found by each method, the 20 s of the figure")
axs[0].legend(ncol=2)
for (n, p), c in zip(series.items(), (BLUE, RED)):
    axs[1].hist(np.diff(p[p > off]), np.arange(0, 2.01, 0.05), histtype="step", color=c, lw=2, label=n)
axs[1].set(xlabel="interval between peaks (s)", ylabel="intervals", title="Intervals over the scan");
#%% md
### suppfig2-ecg-ppg-delay

> The delay from the ECG peak to the PPG peak varies little from beat to beat. The mean delay has a 95% confidence
> interval of 0.157 to 0.159 s in one subject and 0.200 to 0.202 s in the other (the legend prints ms).
#%% code claim:suppfig2-ecg-ppg-delay
DELAY = {}
for i, paper in ((3, 0.158), (5, 0.201)):
    o, ecg = D[i], [bb.to_scan(bb.physio(*SCANS[i], 1, k)[0], 1000, D[i]["shape"][3]) for k in ("ECG2", "ECG3")]
    for lab, order in (("third-order filter (Methods)", 3), ("code's filter", "buttord")):
        pe, pp = bb.peaks(ecg[0] - ecg[1], 1000, order, twice=True), bb.peaks(o["ppg"], 100, order)
        n0 = len(pe)
        if i == 5:
            pe = pe[:-1]  # bb11 drops it
        n = min(len(pe), len(pp))
        d = pp[:n] - pe[:n]
        ci = stats.t.interval(0.95, n - 1, d.mean(), stats.sem(d))
        DELAY[i, order] = (d, pe, pp, ecg)
        print(f"{NAMES[i]:9s} {lab:29s} ECG peaks {n0}, PPG peaks {len(pp)}; mean delay {d.mean():.4f} s (paper {paper}), 95% interval {ci[0]:.4f} to {ci[1]:.4f}, width {ci[1] - ci[0]:.4f};"
              f" SD {1000 * d.std(ddof=1):.1f} ms, range {d.min():.3f} to {d.max():.3f}; within 0.001 s: {abs(d.mean() - paper) <= 0.001}, within 10%: {abs(d.mean() / paper - 1) <= 0.1}")
fig, axs = plt.subplots(1, 2, figsize=(8, 2.6), sharex=True)
for ax, (i, lo, hi) in zip(axs, ((3, 0.157, 0.159), (5, 0.2, 0.202))):
    for order, c, l in ((3, BLUE, "third-order"), ("buttord", RED, "code's filter")):
        d = DELAY[i, order][0]
        ax.hist(d, np.arange(0.1, 0.301, 0.005), histtype="step", color=c, lw=2, label=l)
        ax.axvline(d.mean(), color=c, ls="--", lw=1)
    ax.axvspan(lo, hi, color="k", alpha=0.3, lw=0, label="paper's interval")
    ax.set(title=f"{NAMES[i]}: PPG minus ECG peak (dashed: means)", xlabel="delay (s)")
axs[0].set_ylabel("heartbeats")
axs[1].legend();
#%% md
### suppfig3-heart-rate-variability

> Heart rate variability over 20 s intervals (RMSSD) was within a normal range in all scans, with averages near 27, 37,
> 49, 58, 62 and 19 ms.
#%% code claim:suppfig3-heart-rate-variability
def rmssd(p):
    """RMSSD in ms of successive 20 s intervals (bb11)."""
    h = []
    for s in np.arange(1, p.max(), 20):
        b = p[(p > s) & (p <= s + 20)]
        h.append(1000 * np.sqrt(np.mean(np.diff(b, 2) ** 2)) if len(b) > 2 else np.nan)
    return np.array(h)


paper = np.array([27, 37, 49, 58, 62, 19])
H = {k: [rmssd(o[k]["peaks"]) for o in D] for k in "mc"}
for k, lab in (("m", "main"), ("c", "code's filter")):
    m = np.array([np.nanmean(h) for h in H[k]])
    print(f"{lab:14s} mean RMSSD (ms) {dict(zip(NAMES, np.round(m, 1).tolist()))}; within 10% of the paper: {(np.abs(m / paper - 1) <= 0.1).tolist()}; below 50 ms: {(m < 50).sum()} of 6; intervals without a value: {sum(np.isnan(h).sum() for h in H[k])}")
print("Reference, the paper's citation (Shaffer and Ginsberg 2017) gives 42 ms with an SD of 15 for short-term recordings of healthy adults")
fig, ax = plt.subplots(figsize=(5, 2.6))
for k, h in enumerate(H["m"]):
    ax.scatter(np.full(len(h), k) + np.linspace(-0.2, 0.2, len(h)), h, color=COL[k], s=8)
    ax.plot([k - 0.3, k + 0.3], [np.nanmean(h)] * 2, color="k", lw=2, label="mean" if k == 0 else None)
ax.errorbar(np.arange(6) + 0.38, paper, 0.1 * paper, fmt="_", color=RED, capsize=3, label="paper, 10%")
ax.set(xticks=range(6), xticklabels=NAMES, ylabel="RMSSD (ms)", ylim=(0, None), title="RMSSD of each 20 s interval")
ax.legend();
#%% code
DUR = [30, 60, 120, 180, 220]
PAPER5A, SD5A = np.array([0.04, 0.09, 0.44, 0.74, 0.89]), {120: 0.13, 180: 0.15, 220: 0.16}
PAPER5C, TOL5C = np.array([0.48, 0.56, 0.72, 0.75, 0.77]), np.array([0.08, 0.09, 0.07, 0.07, 0.08])
SUB = {}
for k in "mc":
    a = np.array([[100 * np.mean(r > 50) for r in o[k]["sub_R2"]] for o in D])
    c = np.array([[(r > 50).sum() for r in o[k]["sub_R2"]] for o in D])
    b, rho = [], []
    for o2 in D2:
        s = o2["scan"][:2]
        full = bb.reslice(o2[k]["R2"], bb.xform(*s, 2))
        part = [bb.reslice(r, bb.xform(*s)) for r in D[SCANS.index(s)][k]["sub_R2"]]
        ok = np.isfinite(full) & np.isfinite(part[0])
        b.append([(p > 50).sum() / (full > 50).sum() for p in part])
        rho.append([stats.spearmanr(p[ok], full[ok])[0] for p in part])
    SUB[k] = dict(a=a, b=np.array(b), c=c / c[:, -1:], rho=np.array(rho))
TWO = [NAMES[SCANS.index(s)] for s in bb.RUN2]
#%% md
### suppfig5a-fewer-reliable-voxels

> With less data, fewer voxels have reliable responses (R2 above 50). The measure plotted rises from about 0.04 at 30 s
> through 0.09, 0.44 and 0.74 (60, 120, 180 s) to 0.89 at 220 s.
#%% code claim:suppfig5a-fewer-reliable-voxels
print("Seconds of data:", DUR, "; the paper's bars:", PAPER5A, "; accepted within", SD5A)
for k, lab in (("m", "main"), ("c", "code's filter")):
    for r, n in (("a", "(a) % of all voxels"), ("b", "(b) share of the full run 2"), ("c", "(c) share of the full run 1")):
        m = SUB[k][r].mean(0)
        print(f"{lab:14s} {n:28s} {m}; rises at every step: {bool((np.diff(m) > 0).all())}; within tolerance at 120, 180, 220 s: {[bool(abs(x - p) <= t) for x, p, t in zip(m[2:], PAPER5A[2:], SD5A.values())]}")
print("Reading (b), each scan (main):\n" + pd.DataFrame(SUB["m"]["b"], TWO, DUR).round(3).to_string())
fig, axs = plt.subplots(1, 2, figsize=(8, 2.7))
for y, n in zip(SUB["m"]["b"], TWO):
    axs[0].plot(DUR, y, color=COL[NAMES.index(n)], lw=1, marker=".", label=n)
axs[0].plot(DUR, SUB["m"]["b"].mean(0), color="k", lw=2.5, label="mean")
axs[0].errorbar(DUR[2:], PAPER5A[2:], list(SD5A.values()), fmt="s", color=RED, capsize=3, ms=4, label="paper, tolerance")
axs[0].plot(DUR[:2], PAPER5A[:2], "s", color=RED, ms=4)
axs[0].set(xlabel="data used (s)", ylabel="reliable voxels, share of run 2", ylim=(0, None), title="Reading (b)")
axs[0].legend()
for y, n, c in zip(SUB["m"]["a"], NAMES, COL):
    axs[1].plot(DUR, y, color=c, lw=1, marker=".", label=n)
axs[1].set(xlabel="data used (s)", ylabel="% of all voxels", ylim=(0, None), title="Reading (a)");
#%% md
### suppfig5c-spatial-pattern-correlation

> The spatial pattern of R2 from part of a scan correlates with that of a separate full scan, and from 120 s on the
> correlation is nearly that of 220 s (Spearman's rho about 0.48, 0.56, 0.72, 0.75 and 0.77 at 30, 60, 120, 180 and 220 s).
#%% code claim:suppfig5c-spatial-pattern-correlation
print("Seconds of data:", DUR, "; the paper's bars:", PAPER5C, "; tolerance", TOL5C)
for k, lab in (("m", "main"), ("c", "code's filter")):
    m = SUB[k]["rho"].mean(0)
    print(f"{lab:14s} mean Spearman's rho {m}; within tolerance: {(np.abs(m - PAPER5C) <= TOL5C).tolist()}; 120 and 180 s over 220 s: {m[2:4] / m[4]}")
print("Each scan (main):\n" + pd.DataFrame(SUB["m"]["rho"], TWO, DUR).round(3).to_string())
fig, ax = plt.subplots(figsize=(5.2, 2.7))
for y, n in zip(SUB["m"]["rho"], TWO):
    ax.plot(DUR, y, color=COL[NAMES.index(n)], lw=1, marker=".", label=n)
ax.plot(DUR, SUB["m"]["rho"].mean(0), color="k", lw=2.5, label="mean")
ax.errorbar(DUR, PAPER5C, TOL5C, fmt="s", color=RED, capsize=3, ms=4, label="paper, tolerance")
ax.set(xlabel="data of run 1 used (s)", ylabel="Spearman's rho with run 2", ylim=(0, 1), title="Spatial pattern of R2, part of run 1 against run 2")
ax.legend(loc="center left", bbox_to_anchor=(1, 0.5));
#%% md
### suppfig6-respiration-stable

> The respiratory rate was quite stable within subjects across the scan.
#%% code claim:suppfig6-respiration-stable
BREATH = {}
for lab, order in (("main", 3), ("code's filter", "buttord")):
    rows = []
    for o, n, s in zip(D, NAMES, SCANS):
        p = bb.peaks(bb.to_scan(bb.physio(*s, 1, "RESP")[0], 25, o["shape"][3]), 25, order, maxlag=20)
        v, t = np.diff(p), p[1:]
        BREATH[lab, n] = (t, v)
        h = v[t <= o["dur"] / 2].mean(), v[t > o["dur"] / 2].mean()
        rows.append({"breaths": len(p), "interval (s)": v.mean(), "shortest": v.min(), "longest": v.max(), "first half": h[0], "second half": h[1], "second / first": h[1] / h[0], "CV": v.std(ddof=1) / v.mean()})
    q = pd.DataFrame(rows, NAMES)
    print(f"{lab}:\n{q.round(3).to_string()}\n  (a) halves within 20% in {((q['second / first'] - 1).abs() <= 0.2).sum()} of 6; (b) CV below 0.3 in {(q['CV'] < 0.3).sum()} of 6")
fig, axs = plt.subplots(1, 6, figsize=(12, 2), sharey=True)
for ax, n, c in zip(axs, NAMES, COL):
    t, v = BREATH["main", n]
    ax.plot(t, v, color=c, lw=1)
    for a, b in ((0, 110), (110, 220)):
        ax.plot([a, b], [v[(t > a) & (t <= b)].mean()] * 2, color="k", lw=2)
    ax.set(title=n, xlabel="time (s)", ylim=(0, 10))
axs[0].set_ylabel("breath to breath (s)")
fig.suptitle("Breath to breath intervals (black: mean of each half)", fontsize=9);
#%% md
## Findings about the dataset

Each cell stands alone after `import brainbeat as bb`.
#%% code finding-resting-series-missing
# No plot: the problem is files that are not there.
import brainbeat as bb
rest_files = [k for k in bb.files() if "rs_fmri" in k or "IRIS" in k]
print("Every file on the five resting-state subjects:\n " + "\n ".join(f"{bb.files()[k]['size']:>10} {k}" for k in rest_files))
print("fMRI series among them:", sum("bold" in k for k in rest_files), "; PPG recordings:", sum("physio" in k or "PPG" in k for k in rest_files))
print("Same files in 1.0.0:", sorted(rest_files) == sorted(k for k in bb.files("1.0.0") if "rs_fmri" in k or "IRIS" in k))
#%% code finding-anatomy-sources-missing
import brainbeat as bb
names = [k.lower() for k in bb.files()]
for what, keys in {"MR venogram": ("veno", "mrv", "angio"), "Freesurfer volumes (.mgz)": (".mgz",), "SPM tissue maps (c1, c2, c3)": ("/c1", "/c2", "/c3")}.items():
    print(f"{what:32s} files found: {sum(any(x in k for x in keys) for k in names)}")
print("Anatomical files per subject:", sorted(k for k in bb.files() if "/anat/" in k))
#%% code finding-figure-files-mislabelled
import brainbeat as bb
from collections import defaultdict
same = defaultdict(list)
for k, f in bb.files().items():
    if k.startswith("derivatives/figures/") and k.endswith(".png"):
        same[f["id"], f["size"]].append(k.split("/")[-1])
print("Groups of image files with one checksum:")
for v in same.values():
    if len(v) > 1:
        print("  ", v)
#%% code finding-metadata-small
import json
import numpy as np
import brainbeat as bb
F = bb.files()
ecg = [k for k in F if "recording-ECG" in k and k.endswith("json")]
print("ECG column names:", {json.dumps(json.loads(bb.read(k)).get("Columns")) for k in ecg}, f"in {len(ecg)} files")
j = json.loads(bb.read(bb.base("1", "1") + "_bold.json"))
print("EchoTime in the fMRI JSON:", j.get("EchoTime", "absent"), "; header text:", [o["descrip"] for o in loaded][:2])
print("Volumes per scan:", {"sub-{} ses-{} run-{}".format(*o["scan"]): o["shape"][3] for o in loaded})
print("Licence in dataset_description.json:", json.loads(bb.read("dataset_description.json"))["License"], "; in README:", bb.read("README").decode().split("# License")[1].split()[0])
#%% code finding-run2-direction
# README: "In the second run, the acquisition direction was reversed". The sign of the slice axis in the header tells the direction.
rows = []
for o in loaded:
    if (o["scan"][0], o["scan"][1]) in bb.RUN2:
        a = o["affine"]
        rows.append({"scan": "sub-{} ses-{}".format(*o["scan"]), "run": o["scan"][2], "slice axis": "up" if a[2, 2] > 0 else "down"})
q = pd.DataFrame(rows).pivot(index="scan", columns="run", values="slice axis")
q["reversed"] = q[1] != q[2]
print(q.to_string())
#%% md
## Findings about the paper and its code

The order of the PPG filter and the number of components are compared with the authors' own output. The axis of the
heartbeat is under `finding-cycle-axis` above.
#%% code finding-filter-and-components
import numpy as np
print("Order of the PPG low-pass. Methods: third. Code (buttord) at 100 Hz:", bb.buttord_order(100))
for o in D[:2]:
    dep = 100 * bb.flat(np.asarray(bb.nii(bb.deriv(*o["scan"]) + "_codPPG.nii.gz").dataobj))
    print(f"  {o['scan'][:2]} largest difference from the deposited R2 map: third order {np.abs(dep - o['m']['R2']).max():.1f}, buttord {np.abs(dep - o['c']['R2']).max():.4f}")
for lab, n in (("i", 2), ("ii", 3)):
    k = "c"
    pc = bb.canonical([SVD[k][j]["comps"] for j in TRAIN[0]], n)[0]
    t = bb.fit_model(D[0][k], CYCLE[k][0], pc)["time"]
    ok = np.isfinite(t) & np.isfinite(d0)
    print(f"Components per subject: {n}. Subject 1's voxels with the deposited peak time (to 0.002 cycle), code's filter: {100 * np.mean(np.abs(t - d0)[ok] < 0.002):.1f}%")
E
sed -i 's/^d = bb.flat(np.asarray(bb.nii(bb.deriv(\*SCANS\[0\]) + "_space/d0 = bb.flat(np.asarray(bb.nii(bb.deriv(*SCANS[0]) + "_space/; s/np.isfinite(t) & np.isfinite(d)$/np.isfinite(t) \& np.isfinite(d0)/; s/np.mean(np.abs(t - d)\[ok\] < 0.002)/np.mean(np.abs(t - d0)[ok] < 0.002)/' cells3.py
grep -n "d0\|np.abs(t - d" cells3.py
P=$TMPDIR/dev/bin/python
$P - <<'E'
s=open('cells2.py').read().split('#%% ')
need=[c for c in s if c.startswith('code') and ('GROUP = {' in c or 'ZV = [' in c or 'def zone_plot' in c)]
open('cells2dep.py','w').write(''.join('#%% '+c for c in need))
E
# independent of cells3 except for the last cell, which needs SVD
$P - <<'E'
s=open('cells3.py').read().split('#%% ')
open('cells3dep.py','w').write('#%% '+[c for c in s if 'SVD = {k' in c][0])
E
time $P dev.py cells1.py cells2dep.py cells3dep.py cells4.py > o4.txt 2>&1; awk '/#### untagged/&&!p{p=1} p' o4.txt
```

```
21:d0 = bb.flat(np.asarray(bb.nii(bb.deriv(*SCANS[0]) + "_space-T1w_modelOnset.nii").dataobj)).ravel()
24:    ok = np.isfinite(t) & np.isfinite(d0)
25:    print(f"Subject 1, voxels whose time equals the deposited one to 0.002 cycle, reading {lab}: {100 * np.mean(np.abs(t - d0)[ok] < 0.002):.1f}%")

real	0m35.102s
user	1m4.658s
sys	0m4.208s
######## untagged
[0.1 s]

######## fig4d-decrease-with-distance
main             ACA: (a) mean of the scans' amplitudes [1.331 0.821 0.241 0.242], (b) amplitude of the mean curve [1.152 0.723 0.138 0.154]; zone 1 largest and above zone 4: (a) True, (b) True; falls at every step: (a) False, (b) False
main             PCA: (a) mean of the scans' amplitudes [1.215 0.556 0.496 0.251], (b) amplitude of the mean curve [1.101 0.521 0.235 0.171]; zone 1 largest and above zone 4: (a) True, (b) True; falls at every step: (a) True, (b) True
main             MCA: (a) mean of the scans' amplitudes [0.944 0.402 0.247 0.235], (b) amplitude of the mean curve [0.861 0.357 0.156 0.094]; zone 1 largest and above zone 4: (a) True, (b) True; falls at every step: (a) True, (b) True
main, true axis  ACA: (a) mean of the scans' amplitudes [1.334 0.829 0.243 0.245], (b) amplitude of the mean curve [1.193 0.767 0.165 0.189]; zone 1 largest and above zone 4: (a) True, (b) True; falls at every step: (a) False, (b) False
main, true axis  PCA: (a) mean of the scans' amplitudes [1.2   0.556 0.499 0.252], (b) amplitude of the mean curve [1.122 0.514 0.315 0.183]; zone 1 largest and above zone 4: (a) True, (b) True; falls at every step: (a) True, (b) True
main, true axis  MCA: (a) mean of the scans' amplitudes [0.946 0.404 0.249 0.236], (b) amplitude of the mean curve [0.879 0.361 0.188 0.119]; zone 1 largest and above zone 4: (a) True, (b) True; falls at every step: (a) True, (b) True
code's filter    ACA: (a) mean of the scans' amplitudes [1.322 0.825 0.245 0.24 ], (b) amplitude of the mean curve [1.152 0.743 0.139 0.153]; zone 1 largest and above zone 4: (a) 
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dv; grep -n "modelOnset" -B3 -A6 d4.py | cut -c1-400; cat > $TMPDIR/nb/t2.py <<'E'
import sys,hashlib,json;sys.path.insert(0,'entries/hermes-2022')
import numpy as np, brainbeat as bb
F=bb.files();P='derivatives/figures/'
for a,b in (('Figure2_sub-1_ses-1_task-rest_acq-4mmFA48_run-1_PosMM-1_-30_-15_PosteriorGM.png','Figure2_sub-1_ses-1_task-rest_acq-4mmFA48_run-1_PosMM-1_43_-22_LateralVentricle1.png'),('Figure6A_MNI_Axial4_vneg2.png','Figure6A_MNI_Saggital1_vneg2.png'),('Figure2_sub-1_ses-1_task-rest_acq-4mmFA48_run-1_PosMM-1_-41_-65_StraightSinus.png','Figure2_sub-1_ses-1_task-rest_acq-4mmFA48_run-1_PosMM-1_-8_21_Subarachnoid.png')):
    x,y=bb.read(P+a),bb.read(P+b);print(a[-30:],b[-30:],len(x),len(y),x==y,F[P+a]['id'],F[P+b]['id'],F[P+a]['urls'][0][-90:])
    if x!=y: d=[i for i in range(min(len(x),len(y))) if x[i]!=y[i]];print('  differing bytes',len(d),d[:12], x[d[0]-20:d[-1]+5][:80] if d else '')
m=bb.nii(bb.deriv('1','1')+'_space-T1w_modelOnset.nii');v=np.asarray(m.dataobj).ravel();print(m.shape,np.nanmin(v),np.nanmax(v),np.isnan(v).sum(),(v==0).sum(),np.unique(v)[:5])
for o in [(s,1) for s in bb.SCANS]+[(s,2) for s in bb.RUN2]:
    j=json.loads(bb.read(bb.base(*o[0],o[1])+'_bold.json'));print(o,{k:x for k,x in j.items() if k!='SliceTiming'})
E
$TMPDIR/dev/bin/python $TMPDIR/nb/t2.py
$TMPDIR/dev/bin/python - <<'E'
import requests,re
try:
    r=requests.get('https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5624990/fullTextXML',timeout=40);print(r.status_code)
    t=re.sub('<[^>]+>',' ',r.text);t=re.sub(r'\s+',' ',t)
    for m in re.finditer('RMSSD',t):
        s=t[m.start():m.start()+90]
        if re.search(r'\d\d \(?\d\d',s) or 'ms' in s and re.search(r'42',s): print(s)
except Exception as e: print(e)
E
```

```
27-    if n==3:
28-        for i in range(6):
29-            g=lambda s:np.asarray(nii(deriv(*SCANS[i])+f"_space-T1w_{s}.nii").dataobj).ravel(order="F")
30:            on=g("modelOnset");a=m[i]["time"]*100;ok=np.isfinite(on)&np.isfinite(a)&(D[i][key]["R2"]>50);print(NAMES[i],"onset diff vs deposited (R2>50)",np.abs(on-a)[ok].max(),np.median(np.abs(on-a)[ok]),"relRMSE dep",round(100*(g("canoPc12RelRMSE")[g("canoPc12ZeroModel")!=1]<1).mean(),1))
31-    for tk in("time","true"):
32-        # native
33-        for i in range(6):
34-            f=m[i];R=D[i][key]["R2"];dk,sg_=S[i];ijk=np.array(np.unravel_index(np.arange(len(R)),SHAPE,order="F"));x=(xform(*SCANS[i])@np.r_[ijk,np.ones((1,len(R)))])[0]
35-            left=x<(5 if i in(1,2) else 10);rel=(R>=50)&(sg_>0);neg=f["slope"]<0;pos=f["slope"]>0;t=f[tk];md=lambda q:(np.median(t[q]).round(3) if q.any() else np.nan,int(q.sum()))
36-            z1=np.isin(dk,ZONE1);lv=np.isin(dk,LATVENT)
osMM-1_-30_-15_PosteriorGM.png 1_43_-22_LateralVentricle1.png 45547 45547 False SHA256E-s45547--6a439835ce023938102092ab02a95ccd9fe86fcff9fd5000ff947641c4ee1ec0.png SHA256E-s45547--25560bc1220fb9ebe4edb78c719739df3181a4583e1314072a1e5a6510a503da.png q-4mmFA48_run-1_PosMM-1_-30_-15_PosteriorGM.png?versionId=tdl8MwfvCbhyTSxSMDrGboRcluCtErOr
  differing bytes 10 [68, 69, 70, 71, 72, 162, 163, 164, 165, 166] b'#\x01x\xa5?v\x00\x00\x00\x07tIME\x07\xe6\x05\x18\x13\x04.\xf7^w\xdd\x00\x00\x00$tEXtSoftware\x00MATLAB, The MathWorks, Inc.<X\xdd\x18\x00\x00\x00"tEX'
Figure6A_MNI_Axial4_vneg2.png gure6A_MNI_Saggital1_vneg2.png 830380 830380 False SHA256E-s830380--9aa380a11892df8b19bb2c4894c6ffe72227074cb070562b0232259d50a51898.png SHA256E-s830380--28af12cb5e95eff31fe668412951d9e3073a95cc53df7f1a1a390f3d42ec3d9e.png rivatives/figures/Figure6A_MNI_Axial4_vneg2.png?versionId=CQL6FcR0LIUXSiYhMEDBgF7MPx1.4vXw
  differing bytes 13 [67, 68, 69, 70, 71, 72, 159, 161, 162, 163, 164, 165] b'.#\x01x\xa5?v\x00\x00\x00\x07tIME\x07\xe6\x06\x01\x023\x13Hd0z\x00\x00
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'E'
import re
s=open('cells3.py').read()
s=s.replace('''# do the peak times match the ones the authors deposited (modelOnset, their times in cycles)?''','''# Do the peak times match the ones the authors deposited (modelOnset, whole percents of the cycle)?''')
s=s.replace('print(f"Subject 1, voxels whose time equals the deposited one to 0.002 cycle, reading {lab}: {100 * np.mean(np.abs(t - d0)[ok] < 0.002):.1f}%")',
 'print(f"Subject 1, voxels whose time equals the deposited one after rounding, reading {lab}: {100 * np.mean(np.abs(100 * t - d0)[ok] < 0.51):.1f}%")')
open('cells3.py','w').write(s)
s=open('cells4.py').read()
s=s.replace('''    print(f"Components per subject: {n}. Subject 1's voxels with the deposited peak time (to 0.002 cycle), code's filter: {100 * np.mean(np.abs(t - d0)[ok] < 0.002):.1f}%")''','''    print(f"Components per subject: {n}. Subject 1's voxels with the deposited peak time (whole percents), code's filter: {100 * np.mean(np.abs(100 * t - d0)[ok] < 0.51):.1f}%")''')
a=s.index('from collections import defaultdict');b=s.index('#%% code finding-metadata-small')
s=s[:a]+'''from collections import defaultdict


def image_data(png):
    """The compressed picture of a PNG file (its IDAT chunks), without the time stamp."""
    i, out = 8, b""
    while i < len(png):
        n = int.from_bytes(png[i:i + 4], "big")
        out += png[i + 8:i + 8 + n] if png[i + 4:i + 8] == b"IDAT" else b""
        i += n + 12
    return out


same = defaultdict(list)
for k, f in bb.files().items():
    if k.startswith("derivatives/figures/Figure") and k.endswith(".png"):
        same[f["size"]].append(k)
print("Image files that hold the same picture under two names:")
for v in same.values():
    if len(v) > 1 and len({image_data(bb.read(k)) for k in v}) == 1:
        print("  ", " = ".join(k.split("/")[-1].split("run-1_")[-1] for k in v))
'''+s[b:]
s=s.replace('''"; header text:", [o["descrip"] for o in loaded][:2])''','''"; echo time in the header text (ms; the paper says 11.6):", [o["descrip"].split(";")[0] for o in loaded])''')
s=s.replace('''index=["SMS (mean)", "rest (median), cycle before peak", "rest (median), -0.5 to 0.5", "SMS median", "rest mean"]).T
''','''index=["SMS (mean)", "rest (median), cycle before peak", "rest (median), -0.5 to 0.5", "SMS median", "rest mean"]).T.round(3)
''').replace('q.T.round(3).to_string())\nfig, axs = plt.subplots(1, 2, figsize=(9, 2.8)','q.T.to_string())\nfig, axs = plt.subplots(1, 2, figsize=(9, 2.8)')
s=s.replace('''q = pd.DataFrame(rows).set_index("tissue")''','''q = pd.DataFrame(rows).set_index("tissue").round(3)''').replace('q.T.round(3).to_string())\nfig, ax = plt.subplots(figsize=(5.5, 2.6))\nT1 ','q.T.to_string())\nfig, ax = plt.subplots(figsize=(5.5, 2.6))\nT1 ')
s=s.replace('gives 42 ms with an SD of 15 for short-term recordings of healthy adults','gives a norm for short recordings of healthy adults of 42 ms, SD 15, range of studies 19 to 75 (its Table 1, PMC5624990)')
open('cells4.py','w').write(s)
E
rm -rf fig; time $TMPDIR/dev/bin/python dev.py cells1.py cells2.py cells3.py cells4.py > oall.txt 2>&1; grep -c Traceback oall.txt; grep -n "deposited one after\|deposited peak time\|same picture" -A3 oall.txt; awk '/signal-eq/{p=1} /suppfig1/{p=0} p' oall.txt; ls fig | wc -l
$TMPDIR/dev/bin/python - <<'E'
import glob,os
from PIL import Image
T=os.environ['TMPDIR']+'/nb/';F=sorted(glob.glob(T+'fig/*.png'),key=os.path.getmtime)
ims=[(f,Image.open(f).convert('RGB')) for f in F];print([os.path.basename(f) for f in F])
pages=[];x=y=h=0;pg=Image.new('RGB',(1500,1400),'white')
for f,i in ims:
    if x+i.width>1500: x=0;y+=h+6;h=0
    if y+i.height>1400: pages.append(pg);pg=Image.new('RGB',(1500,1400),'white');x=y=h=0
    pg.paste(i,(x,y));x+=i.width+8;h=max(h,i.height)
pages.append(pg)
for k,p in enumerate(pages): p.save(T+f'page{k}.png')
print(len(pages))
E
```

```
real	0m47.832s
user	1m20.895s
sys	0m5.554s
0
290:Subject 1, voxels whose time equals the deposited one after rounding, reading i: 38.7%
291:Subject 1, voxels whose time equals the deposited one after rounding, reading ii: 85.3%
292:Subject 1, voxels whose time equals the deposited one after rounding, reading ii, code's filter: 100.0%
293-[12.7 s]
294-
295-######## fig5a-components-consistent
--
726:Image files that hold the same picture under two names:
727-   PosMM-1_-30_-15_PosteriorGM.png = PosMM-1_43_-22_LateralVentricle1.png
728-   PosMM-1_-41_-65_StraightSinus.png = PosMM-1_-8_21_Subarachnoid.png
729-   Figure6A_MNI_Axial4_vneg2.png = Figure6A_MNI_Saggital1_vneg2.png
--
752:Components per subject: 2. Subject 1's voxels with the deposited peak time (whole percents), code's filter: 40.0%
753:Components per subject: 3. Subject 1's voxels with the deposited peak time (whole percents), code's filter: 100.0%
754-[0.8 s]
######## signal-equation-t1-sensitivity
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/page0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/page1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/page2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'E'
def sub(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)>=1,(f,a[:70]); s=s.replace(a,b)
    open(f,'w').write(s)
sub('cells2.py',[
('    axs[0][0].legend()\n    fig.suptitle(title, fontsize=9)','    axs[0][-1].legend(loc="center left", bbox_to_anchor=(1, 0.5))\n    fig.suptitle(title, fontsize=9)'),
('title="Largest minus smallest value, -0.5 to 0.5 cycle")','title="Amplitude, -0.5 to 0.5 cycle")'),
('''for ax, x, y, s in ((axs[0], -88, 62, "sagittal sinus"), (axs[0], 40, 30, "ACA"), (axs[1], 42, -48, "M1, M2"), (axs[2], -35, 50, "ventricles")):
    ax.text(x, y, s, color="cyan", fontsize=8)''','''for ax, s, at, text in ((axs[0], "sagittal sinus", (-78, 55), (-117, 112)), (axs[0], "ACA", (38, 12), (55, 112)), (axs[1], "MCA, M1 and M2", (38, -18), (-60, 112)),
                        (axs[2], "lateral ventricles", (4, 22), (-88, 84))):
    ax.annotate(s, at, text, color="cyan", fontsize=8, arrowprops={"arrowstyle": "->", "color": "cyan"})'''),
('"Veins (venogram mask): minimum near the PPG peak (green: within 0.1 cycle)"','"Veins (green: within 0.1 cycle of the PPG peak)"'),
('ax.set(title=f"{a}: expected a local {\'minimum\' if want[a] < 0 else \'maximum\'} (dotted: not)", xlabel="heartbeat cycle")\naxs[0].set_ylabel("signal, scaled to 1")\naxs[0].legend(ncol=2);',
 'ax.set(title=f"{a}: local {\'minimum\' if want[a] < 0 else \'maximum\'} expected", xlabel="heartbeat cycle")\naxs[0].set_ylabel("signal, scaled to 1")\naxs[2].legend(loc="center left", bbox_to_anchor=(1, 0.5))\nfig.suptitle("Region curve of each scan (dotted: the other sign by the rule)", fontsize=9);'),
('axs[0].legend(fontsize=7);','axs[1].legend(loc="center left", bbox_to_anchor=(1, 0.5));'),
])
sub('cells3.py',[
('        ax.scatter(GRP["i", "time"][1][n], [k] * 6, c=COL, s=25)','        ax.scatter(GRP["i", "time"][1][n], k + np.linspace(-0.2, 0.2, 6), c=COL, s=20)'),
('ylim=(0, None), title={"a": "(a) all early','title={"a": "(a) all early'),
('axs[0].set_ylabel("Dice overlap of two subjects")','axs[0].set(ylabel="Dice overlap of two subjects", ylim=(0, 1.05 * max(DICE["i", r][k].max() for r in "ab" for k in ("early", "late"))))'),
('    ax.invert_yaxis()\n','    ax.invert_yaxis()\n    ax.locator_params(axis="x", nbins=5)\n'),
])
sub('cells4.py',[
('for n, (x, _) in list(TISSUE.items())[:3]:','for (n, (x, _)), y in zip(list(TISSUE.items())[:3], (1.0, 1.06, 1.0)):'),
('ax.text(x, 1.02, n, fontsize=7, ha="center")','ax.text(x, y, n, fontsize=7, ha="center")'),
('ylim=(0, 1.1), title="Relative signal','ylim=(0, 1.15), title="Relative signal'),
('xlabel="delay (s)")\naxs[0]','xlabel="delay (s)", xticks=[0.1, 0.15, 0.2, 0.25, 0.3])\naxs[0]'),
])
E
grep -A6 "#### finding-metadata" oall.txt | cut -c1-600
cat > results.py <<'E'
R={
"fig2a-reliable-voxels":"""**Result: reproduced.** Each of the six scans has voxels with R2 above 50 in the veins, in the ventricles and other CSF, and
in gray matter of zone 1: 30 to 79%, 14 to 51% and 17 to 34% of each region. In all gray matter it is 8 to 19% and in
white matter 3 to 8%. With each beat moved at random, 0 to 55 voxels of the whole volume pass, against 4213 to 9389 as
recorded, under all five seeds. The code's filter gives the same outcome.""",
"fig2bc-sinus-minimum":"""**Result: reproduced.** Both voxels have R2 above 50 (98.8 and 94.8) and are local minima 0.05 s after the PPG peak, inside
both readings of "around the same time".""",
"fig2de-csf-maximum":"""**Result: partially reproduced.** Both voxels are reliable (R2 73.2 and 82.7). The subarachnoid voxel is a local maximum at
0.20 s, which passes reading (b), 20% of the cycle (0.244 s), and not reading (a), 0.1 s. The lateral ventricle voxel has its highest point
at the PPG peak (0 s), as the paper says, but the rule of the criterion calls it a local minimum, because its steepest fall
(3.31) is slightly larger than its steepest rise (3.21). So the peak the paper describes is there, and the criterion is met
by one voxel of two.""",
"fig2fgh-arteries-early-minimum":"""**Result: reproduced.** All three voxels are reliable (R2 77.0, 97.1, 98.6) local minima before the PPG peak. Measured from
the minimum of the sinus voxels, reading (b), they come 0.15, 0.20 and 0.10 s earlier, the paper's range of 0.1 to 0.2 s. Measured from the PPG peak
itself, reading (a), they come 0.10, 0.15 and 0.05 s earlier, so the ACA voxel falls short by one 50 ms sample.""",
"fig2i-distant-gray-matter-small":"""**Result: reproduced.** The posterior gray matter voxel has R2 0 and an amplitude of 0.55%, a quarter of the smallest of the
other seven voxels (2.21%).""",
"fig2j-group-reliability-map":"""**Result: reproduced.** By the segmentations, reading (b), all four structures hold many MNI voxels with mean R2 above 30: 3168 of 3519 in
the veins, 10851 of 21042 in the lateral ventricles, 8752 of 21390 in zone 1 of the ACA and 6059 of 17256 in the insula, against
3.5% of white matter. By eye, reading (a), the map shows them at the paper's three slices. The five subjects alone give
the same.""",
"fig3d-anterior-cingulate-minimum":"""**Result: reproduced.** The mean curve is a local minimum at -0.106 cycles under both readings of the region, and at -0.106 to
-0.122 on the true axis. With the left caudal label, five of six scans are minima before the peak and S4 is not.""",
"fig3d-sagittal-sinus-minimum":"""**Result: reproduced.** The mean curve of the veins is a local minimum at 0.051 cycles, inside both readings, with either
filter and on both axes. All six scans are minima, between -0.04 and 0.11. Voxels at the midline above the ventricles give a minimum at 0.020.""",
"fig3d-ventricle-maximum":"""**Result: partially reproduced.** In the main analysis the mean curve is a local maximum at -0.106 cycles. That passes reading (b), 20% of
the cycle, and misses reading (a), 0.1 cycle, by less than one sample. The highest point is before the peak in every version
(-0.106 to -0.059), in contrast with the blood vessels, which are lowest there. But the type of extremum hangs on a near tie of the steepest rise (0.037) and
fall (0.036): with the code's filter or on the true axis the rule calls the same curve a local minimum. Four of six scans are maxima in the main analysis.""",
"fig3d-shapes-consistent":"""**Result: partially reproduced.** 15 of 18 curves have the expected sign (16 with the wider cingulate region, 17 with the code's
filter), inside the 15 to 17 the criterion sets for a partial result. The veins agree in all six scans. The exceptions in the main analysis are the
anterior cingulate of S4 and the ventricles of S2 and S4. Curves correlate with the mean of the other scans at 0.69 to 0.96 in the vessels, and at 0.18 to 0.92 in the ventricles.""",
"fig4d-decrease-with-distance":"""**Result: reproduced.** For each artery zone 1 has the largest mean amplitude and zone 4 a smaller one, under both readings:
1.33 against 0.24% (ACA), 1.22 against 0.25% (PCA) and 0.94 against 0.24% (MCA) by the legend's. The fall is at every step for
PCA and MCA. For ACA zones 3 and 4 are equal (0.241 and 0.242).""",
"fig4d-decrease-across-subjects":"""**Result: reproduced.** Zone 1 exceeds zone 4 in all six scans for all three arteries, by a factor of 1.8 to 12.7, so both readings hold.""",
"fig4d-one-low-subject":"""**Result: reproduced.** Subject 2 has the lowest zone 1 amplitude for all three arteries (0.52, 0.56 and 0.27%, the next lowest
1.17, 0.82 and 0.97%), by reading (a). No scan is lowest in its own zone 1, so reading (b) does not describe the data.""",
"fig4c-early-minima-three-arteries":"""**Result: reproduced.** The mean curves of the three closest zones are local minima at -0.106 (ACA), -0.122 (PCA) and -0.106 (MCA)
cycles, and correlate with each other at 0.91 to 0.98. Each area and hemisphere taken apart is also a minimum before the peak.""",
"waveform-not-sinusoidal":"""**Result: reproduced.** In both regions the steepest fall is 2.4 times the steepest rise (1.8 and 1.9 on the true axis). The
fall takes 0.20 cycles in the anterior cingulate and 0.31 in the veins, and the rise to the next maximum 0.82 and 0.69. For a sinusoid both measures
would be equal.""",
"fig5a-components-consistent":"""**Result: partially reproduced.** With two components per subject, reading (i), the two canonical components explain 95.7% of the
subjects' components, well above 70%. With three, reading (ii), they explain 67.4%, just below, as a third
component per subject adds variance that two cannot hold. The shapes of the two components are alike between subjects
(absolute correlations 0.81 to 0.97 and 0.69 to 0.96). The 70% limit is the criterion's assumption, as the paper gives no measure.""",
"fig5b-two-components-variance":"""**Result: reproduced.** Two components explain 69.3 to 81.4% of the held-out responses over the five subjects, so the lowest
is above the paper's 68%. Four of five are above the 70% that the Methods name.""",
"fig5d-model-beats-retest":"""**Result: reproduced.** The model beats the retest in 45.1 to 83.1% of voxels, against 46.5 to 83% in the paper. With three components per subject it
is 45.4 to 85.7%. Both are within tolerance, for five subjects or six scans, and no voxel is NaN.""",
"fig6a-arterial-minima-earlier":"""**Result: reproduced, resting on an assumption.** On the axis of the code, under both component readings and both region readings, the anterior
cingulate and insula come before zero and the sinus after it (reading (i), MNI: -0.030, -0.064 and 0.016). The assumption is that the
code's axis is the one the paper's zero refers to. On the true axis the anterior cingulate moves to 0.012 in the MNI map under
reading (ii), and the claim's sign fails there. The order, sinus last, holds in every version.""",
"fig6a-artery-vein-separation":"""**Result: partially reproduced.** The sinus is later than the arteries under all three readings, but by less than the paper's 20%: 4.6 to 8.0% in
the MNI map and 9.2 to 12.3% in the subjects' own space. No version reaches 18%. The insula in own space (12.3%) and the pooled
regions (11.0%) fall in the 10 to 30% set for a partial result.""",
"fig6b-ventricle-maxima-earlier":"""**Result: reproduced, resting on an assumption.** On the code's axis with six scans, the lateral ventricles come before zero and
the subarachnoid space after it under every reading (reading (i): -0.028 and 0.004 in MNI, -0.072 and 0.028 in own space). The
MNI values are small, and the ventricles pass zero on the true axis (0.016) and with five subjects (0.004) under component reading (ii). The
ventricles are earlier in every version.""",
"fig6b-csf-separation":"""**Result: not reproduced.** The subarachnoid space is later than the ventricles by 3.1% of the cycle in the MNI map and 9.97% in own
space, against about 20% in the paper. The second value lies just under the 10% set for a partial result, and with five subjects it is 10.4%, so the outcome is at the edge of that
limit. No version comes near 18%. Scans range from 4.7 to 18.9%.""",
"fig7ab-individual-minima":"""**Result: reproduced.** The median minimum of zone 1 is earlier than that of the veins in all five subjects, by 0.079 to 0.173
cycles, under both component readings and with the left hemisphere alone.""",
"fig7c-arteries-200ms-earlier":"""**Result: partially reproduced.** Arteries lead veins in both subjects. By reading (b), voxels before against after the PPG peak, the
lead is 192 ms in subject 1, as in the paper, and 129 ms in subject 2, below the 180 to 220 accepted. By reading (a), zone 1
against the veins, it is 135 and 65 ms. Subject 2's heart is faster (73.2 against 49.1 beats per minute), and the lead is shorter there in ms under every version.""",
"fig8-individual-maxima":"""**Result: reproduced.** The median maximum of the ventricles is earlier than that of the other CSF in all five subjects, by 0.031 to
0.173 cycles, and under component reading (ii) too.""",
"fig8-individual-differences":"""**Result: reproduced, resting on an assumption.** Early maxima in the ventricles overlap between subjects more (Dice 0.140) than later
maxima outside them (0.052), in 9 of 10 pairs, reading (b). That is the comparison the Discussion words. Without the regions, reading (a), the two are nearly
equal (0.058 and 0.054) and the order turns round with three components per subject (0.052 and 0.062). Dice is the criterion's measure and not the paper's.""",
"suppfig4b-two-weight-groups":"""**Result: reproduced.** In every scan and under every reading most reliable voxels lie in the two quadrants (57 to 88%), both are
filled, and the first holds minima and the second maxima in at least 99% of voxels. The plot shows that in several scans the two
groups join in a ring, so they are quadrants of a continuum more than separate clusters. The paper tests no clustering.""",
"suppfig4b-heart-rates":"""**Result: reproduced.** All six heart rates are within 0.4 beats per minute of the paper's. The scans are in the paper's order.""",
"fig9a-resting-insula-minimum":"""**Result: reproduced.** The mean curve of the left insula is a local minimum at -0.145 cycles, by a small margin (steepest fall 0.038, rise 0.035), and in three of five subjects. The
right insula, which the code plots, gives a minimum at -0.115. Only the deposited averages could be used.""",
"fig9b-resting-ventricle-maximum":"""**Result: reproduced.** The mean curve of the lateral ventricles is a local maximum at -0.025 cycles, and in all five subjects, at times
from -0.32 to 0.18. Only the deposited averages could be used.""",
"fig9d-resting-decrease-with-distance":"""**Result: reproduced.** Zone 1 has the largest mean amplitude for each artery (0.44, 0.48 and 0.79%) and zone 4 a smaller one (0.17, 0.23 and
0.17%), in both windows and in all five subjects.""",
"fig9-sms-larger-modulation":"""**Result: reproduced.** With the statistics of the code, the SMS amplitude is larger in all three closest zones (1.33, 1.22 and 0.94%
against 0.44, 0.48 and 0.79%), the insula and the lateral ventricles. The code takes the mean over voxels for SMS and the median for the resting state, which
favors SMS. With one statistic for both, the order reverses for the MCA zone and the right insula, and holds for ACA, PCA, the left insula and the ventricles.""",
"signal-equation-t1-sensitivity":"""**Result: reproduced, resting on an assumption.** Taken relative to the signal, as responses are in percent, the SMS sequence is more sensitive to T1 in
gray matter, blood and CSF (0.67 against 0.34, 0.73 against 0.44, 0.87 against 0.71) and less to T2*. The T2* sensitivity is 0.42 of the other, the ratio of the echo times,
which is less than "slightly lower" suggests. Taken as absolute signal change, the T1 part reverses for blood and CSF.""",
"suppfig1-fewer-false-peaks":"""**Result: reproduced.** In the 20 s shown the scanner has 10 intervals below 70% of the period and a standard deviation of 0.252 s, against 0
and 0.126 s for the authors' method. Over the scan it is 23 and 0.196 s against 0 and 0.087 s. Neither leaves intervals above 150%, so the
scanner's faults here are false peaks and not missed ones.""",
"suppfig2-ecg-ppg-delay":"""**Result: reproduced, resting on an assumption.** With the filter of the code the mean delays are 0.1580 and 0.2009 s, the paper's 0.158 and 0.201. With
the third-order filter of the Methods they are 0.1529 and 0.1937 s, outside the tolerance of 0.001 s and within 10%, which alone would be a partial result. The code's filter is adopted because it
reproduces the authors' deposited maps and the third-order one does not. The delay varies little either way (SD 8 to 10 ms), and the
intervals are about 0.0026 s wide, against 0.002 in the paper.""",
"suppfig3-heart-rate-variability":"""**Result: reproduced.** All six averages (27.2, 39.4, 48.8, 56.7, 61.0 and 19.5 ms) are within 10% of the paper's. All are inside the 19 to 75 ms that
the paper's source gives for healthy adults. Two are above 50 ms.""",
"suppfig5a-fewer-reliable-voxels":"""**Result: reproduced.** As a share of the full second run, reading (b), the values are 0.046, 0.130, 0.438, 0.745 and 0.905, rising at every step and within
tolerance at 120, 180 and 220 s. The percentage of all voxels, which the axis of the figure names, rises as well but runs from 0.5
to 5.6%, so that is not what the figure plots.""",
"suppfig5c-spatial-pattern-correlation":"""**Result: reproduced.** The mean correlations (0.475, 0.582, 0.720, 0.756, 0.765) are all within tolerance, and those at 120 and 180 s are 94 and 99%
of the one at 220 s.""",
"suppfig6-respiration-stable":"""**Result: reproduced, resting on an assumption.** The mean interval of the second half is within 20% of the first in every scan (ratios 1.00
to 1.17), and the coefficient of variation is 0.10 to 0.21. Both limits are the criterion's. S2 and S5 slow down by 17 and 9% over the scan.""",
}
OUT={k:("partially_reproduced" if "partially" in v[:40] else "not_reproduced" if "not reproduced" in v[:30] else "reproduced") for k,v in R.items()}
OUT["fig3d-opposite-carotid-flow"]=OUT["fig9-resting-noisier"]="blocked"
ASSUMED={"fig3d-ventricle-maximum","fig5a-components-consistent","fig6a-arterial-minima-earlier","fig6b-ventricle-maxima-earlier","fig8-individual-differences","signal-equation-t1-sensitivity","suppfig2-ecg-ppg-delay","suppfig6-respiration-stable"}
E
python3 - <<'E'
import sys,os;sys.path.insert(0,os.environ['TMPDIR']+'/nb')
from results import *;import re,collections
c=re.findall(r'^- id: (\S+)',open('claims/hermes-2022.yaml').read(),re.M)
print(len(c),set(c)^set(OUT),collections.Counter(OUT.values()))
E
ls attempts/fouke-2025-01.yaml && head -60 attempts/fouke-2025-01.yaml; cat entries/fouke-2025/README.md | head -60
```

```
######## finding-metadata-small
ECG column names: {'["ppg"]'} in 12 files
EchoTime in the fMRI JSON: absent ; echo time in the header text (ms; the paper says 11.6): ['te=11.60', 'te=11.50', 'te=0.01', 'te=0.01', 'te=0.01', 'te=0.01', 'te=0.01', 'te=0.01', 'te=0.01', 'te=0.01']
Volumes per scan: {'sub-1 ses-1 run-1': 879, 'sub-2 ses-1 run-1': 879, 'sub-3 ses-1 run-1': 878, 'sub-4 ses-1 run-1': 878, 'sub-5 ses-1 run-1': 878, 'sub-1 ses-2 run-1': 878, 'sub-3 ses-1 run-2': 878, 'sub-4 ses-1 run-2': 878, 'sub-5 ses-1 run-2': 878, 'sub-1 ses-2 run-2': 878}
Licence in dataset_description.json: CC0 ; in README: CC-BY
[1.5 s]

41 set() Counter({'reproduced': 32, 'partially_reproduced': 6, 'blocked': 2, 'not_reproduced': 1})
attempts/fouke-2025-01.yaml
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
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && cat > build.py <<'E'
import os,sys,re,nbformat as nbf
T=os.environ['TMPDIR']+'/nb/';sys.path.insert(0,T)
from results import R,OUT,ASSUMED
E='entries/hermes-2022/'
ids=re.findall(r'^- id: (\S+)',open(E+'../../claims/hermes-2022.yaml').read(),re.M)
SHORT=dict(zip(ids,["Reliable voxels near vessels, CSF and some gray matter in every scan","Sinus voxels have a minimum near the PPG peak","CSF voxels have a maximum near the PPG peak","Artery voxels have a minimum 0.1 to 0.2 s before the peak","Distant posterior gray matter has little pulsation","Group map: sinus, ventricles, ACA, MCA above R2 30","Anterior cingulate: minimum before the peak","Sagittal sinus: minimum near the peak","Lateral ventricles: maximum at the peak","Region shapes alike in all subjects","Cingulate drop aligns with carotid flow rise","Amplitude largest nearest each artery's input","That decrease holds across subjects","One subject lowest in the closest zone for all arteries","Early minima in the closest zone of all three arteries","First two components consistent across subjects","Two components explain over 68% of held-out variance","Model beats retest in 46.5 to 83% of voxels","Group: arterial minima before, sinus minimum after the peak","Arteries and sinus about 20% of the cycle apart","Group: ventricle maxima before, subarachnoid after the peak","CSF spaces about 20% of the cycle apart","Each subject: arterial minima earlier than venous","Arteries about 200 ms before veins in subjects 1 and 2","Each subject: ventricle maxima earlier than subarachnoid","Later maxima vary more across subjects","Two groups of component weights in every scan","Heart rates of the six scans","Resting state: left insula has a minimum","Resting state: lateral ventricles have a maximum","Resting state: amplitude falls with distance","Resting state is noisier","SMS modulation is larger","SMS more sensitive to T1, slightly less to T2*","Responses are not sinusoidal","Fewer false peaks than the scanner's detection","ECG to PPG delay 0.158 and 0.201 s, low spread","Heart rate variability (RMSSD) of the six scans","Fewer reliable voxels with less data","R2 pattern of part of a scan matches a second scan","Respiration stable within scans"]))
assert len(SHORT)==41==len(set(SHORT.values()))
if __name__=='__main__':
    cells=[];M=lambda s:cells.append(nbf.v4.new_markdown_cell(s.strip()))
    M("""# Cardiac-aligned fast fMRI responses (Hermes, Wu, Kerr & Wandell, 2022)

**Paper.** Hermes D, Wu H, Kerr AB, Wandell BA, "Measuring brain beats: Cardiac-aligned fast functional magnetic resonance imaging signals",
Human Brain Mapping 44:280, [doi:10.1002/hbm.26128](https://doi.org/10.1002/hbm.26128).
**Dataset.** [OpenNeuro ds004213](https://openneuro.org/datasets/ds004213/versions/1.0.1), snapshot 1.0.1.
**Claims.** `claims/hermes-2022.yaml`, written from the version of record (PMC9783469), its supplement and its code
([vistalab/BrainBeat](https://github.com/vistalab/BrainBeat) at commit 7de86c2). The code was read, and not run.

**Why this version.** The paper cites 1.0.0 (15 July 2022). Snapshot 1.0.1 (31 October 2022) is used because it is the newest and the only one
with the SPM deformation fields that the group maps need. It adds those 12 files and edits `CHANGES`, `README` and `dataset_description.json`. Every
recording is the same file in both, as the next cell shows.

**What is read.** The raw SMS scans and their physiology (six scans, run 1, and the four second runs), the coregistration matrices, the two
segmentations in the functional grid and the deformation fields from `derivatives`, and the resting-state averages in `derivatives/rs_fmri`. All is read
into memory from the addresses of the snapshot. Responses, R2, components and maps are computed here. The authors' deposited maps serve as a check only.

| Claim | Short description | Tested here |
|---|---|---|
"""+"\n".join(f"| {i} | {SHORT[i]} | {'blocked, data missing' if OUT[i]=='blocked' else 'yes'} |" for i in ids))
    first=True;used=set()
    for f in ("cells1.py","cells2.py","cells3.py","cells4.py"):
        for c in open(T+f).read().split('#%% ')[1:]:
            head,body=c.split('\n',1)
            if head.startswith('md'): M(body);continue
            tags=head[4:].split();x=nbf.v4.new_code_cell(body.strip());x.metadata['tags']=tags;cells.append(x)
            if first:
                first=False
                y=nbf.v4.new_code_cell('''old, new = bb.files("1.0.0"), bb.files()
print("Files only in 1.0.1:", sorted({k.split("/")[-1].split("sub-")[0] + "*" for k in set(new) - set(old)}), len(set(new) - set(old)), "; only in 1.0.0:", len(set(old) - set(new)))
print("Files that differ:", [k for k in old if k in new and old[k]["id"] != new[k]["id"]])''');y.metadata['tags']=['sanity'];cells.append(y)
            for t in tags:
                if t.startswith('claim:'): M(R[t[6:]]);used.add(t[6:])
    assert used==set(R),used^set(R)
    N={k:sum(v==k for v in OUT.values()) for k in set(OUT.values())}
    lab={"reproduced":"Reproduced","partially_reproduced":"Partially reproduced","not_reproduced":"Not reproduced","blocked":"Blocked, data missing"}
    M(f"""## Summary

Of 41 claims, {N['reproduced']} are reproduced, {N['partially_reproduced']} partially reproduced, {N['not_reproduced']} not reproduced and {N['blocked']} blocked.

| Claim | Short description | Outcome |
|---|---|---|
"""+"\n".join(f"| {i} | {SHORT[i]} | {lab[OUT[i]]}{' (rests on an assumption)' if i in ASSUMED else ''} |" for i in ids)+"""

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**In short.** The raw scans give the reliable responses, their shapes, the gradient from the arteries and the physiology the paper reports. Times of
arteries, veins and CSF come in the paper's order, and the gaps between them are about half of the 20% of a heartbeat it states, or less.

**How the analysis differs from the paper's**

- It is a Python version of the authors' MATLAB code. With the code's settings it gives the deposited R2 maps to rounding.
- The PPG filter is third-order, as the Methods say. The code's filter has order 10 at this sampling rate. Both were run.
- The second SVD takes two components per subject (text) or three (code). Both were run.
- Segmentations and coregistrations are the deposited ones, as their sources (venogram, Freesurfer and SPM volumes) are not in the dataset.
- MNI regions are majority votes of the subjects' own segmentations, as the paper names regions by eye.
- Resting-state claims rest on the deposited averages.

**About the dataset**

- The resting-state fMRI series and their PPG are not there, only averages (`finding-resting-series-missing`).
- The venogram and the Freesurfer and SPM volumes are not there (`finding-anatomy-sources-missing`).
- Three image files of the paper's figures hold another figure's picture (`finding-figure-files-mislabelled`).
- Small errors in the metadata, and one second run whose slice direction is not reversed as the README says (`finding-metadata-small`, `finding-run2-direction`).

**About the paper and its code**

- The published results used a filter and a number of components other than the text says (`finding-filter-and-components`).
- The code's heartbeat axis is stretched in scans with a heartbeat longer than 1 s, which puts the PPG peak at -0.065 and -0.035 on it in subject 1's two sessions (`finding-cycle-axis`).""")
    nb=nbf.v4.new_notebook(cells=cells,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}})
    for k,c in enumerate(nb.cells): c['id']=f"c{k:03d}"
    nbf.validate(nb);nbf.write(nb,E+'reproduce_hermes_2022.ipynb');print(len(cells),N)
E
$TMPDIR/dev/bin/python build.py; cd  grep -c "—\|rather" entries/hermes-2022/*; python tools/entry.py check entries/hermes-2022; sed -n 60,140p attempts/fouke-2025-01.yaml | head -20; grep -n "findings:" -A40 attempts/fouke-2025-01.yaml | head -60; date -u
```

```
153 {'reproduced': 32, 'blocked': 2, 'not_reproduced': 1, 'partially_reproduced': 6}
grep: entries/hermes-2022/__pycache__: Is a directory
entries/hermes-2022/__pycache__:0
entries/hermes-2022/brainbeat.py:0
entries/hermes-2022/entry.yaml:0
entries/hermes-2022/reproduce_hermes_2022.ipynb:0
entries/hermes-2022/requirements.in:0
entries/hermes-2022/requirements.lock.txt:0
0 error(s)
- claim: fig1d-dc-faster-all-codes
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1d-dc-faster-all-codes
  notes: Over all 21 codes, the median over fish and code values is 94.0 pixels/s for DC and 55.2
    for ZF; species effect F = 78.4, p = 6.3e-18. The ANOVA treats each fish and code value as
    independent; with one value per fish, DC 87.4 against ZF 52.9 pixels/s, Mann-Whitney p = 0.02.
    With positions resampled to 30 Hz, 95.2 against 53.8 (p = 1.3e-08). DC are faster within
    each frame-rate group.
  deviations:
  - Tested over all stimulus codes without their names; the paper's figure uses nine whole-field
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && cat > readme.py <<'E'
import os,sys
sys.path.insert(0,os.environ['TMPDIR']+'/nb')
from build import *
lab={"reproduced":"Reproduced","partially_reproduced":"Partially reproduced","not_reproduced":"Not reproduced","blocked":"Blocked: data missing"}
open(E+'README.md','w').write("""# Hermes, Wu, Kerr & Wandell (2022) from OpenNeuro ds004213

Tests the findings of [Hermes et al. (2022)](https://doi.org/10.1002/hbm.26128), "Measuring brain beats", on
[OpenNeuro ds004213](https://openneuro.org/datasets/ds004213/versions/1.0.1), snapshot 1.0.1. The dataset holds ten fast
fMRI scans of five people with pulse, breathing and ECG recordings, and averages of five resting-state scans. The average
response to a heartbeat is computed here from the raw scans.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| {SHORT[i]} (`{i}`) | {lab[OUT[i]]}{', on an assumption' if i in ASSUMED else ''} |" for i in ids)+"""

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made on the data, all shown in the notebook or listed here as done while preparing:

- Counts, matrix, repetition time, slice times, ages and sexes agree with the paper, except for one extra volume in two scans.
- No scan or pulse recording is stored twice.
- The `StartTime` of each pulse recording equals its length less the scan's, and reliability falls when the pulse is moved by seconds.
- R2 maps computed from the raw scans equal the deposited ones in all ten scans when the filter of the authors' code is used.
- While preparing, and not in the notebook: functional and anatomical images line up in all ten runs, the deposited MNI maps are
  matched in all six scans, and the slice times of the second runs fit their signal.

Files:

- `reproduce_hermes_2022.ipynb`: the analysis. It takes about six minutes, most of it reading ten scans of 200 to 400 MB.
- `brainbeat.py`: reading the snapshot, pulse peaks, the cardiac aligned response, R2, the component model and the MNI transform.
  Its docstrings name the lines of the paper's code each function follows.

The reasons, the differences from the paper's method and the findings about the dataset are in
[`attempts/hermes-2022-01.yaml`](../../attempts/hermes-2022-01.yaml).
""")
E
$TMPDIR/dev/bin/python readme.py; rm -rf entries/hermes-2022/__pycache__
$TMPDIR/dev/bin/python - <<'E'
import sys;sys.path.insert(0,'entries/hermes-2022');sys.dont_write_bytecode=True
import brainbeat as bb
print([round(bb.files()[bb.base(*s,r)+'_bold.nii.gz']['size']/1e6) for s,r in [(s,1) for s in bb.SCANS]+[(s,2) for s in bb.RUN2]])
E
```

```
[407, 407, 406, 406, 407, 405, 406, 406, 407, 406]
Shell cwd was reset to
```

**Agent**

Every scan is about 400 MB, so I'm correcting that line in the README. Then I'll start the clean run and write the attempt record while it runs.

**Agent calls Bash**

```bash
cd  sed -i 's/ten scans of 200 to 400 MB/ten scans of about 400 MB each/' entries/hermes-2022/README.md $TMPDIR/nb/readme.py
time python tools/entry.py all entries/hermes-2022 2>&1 | tail -25; ls -la executed/hermes-2022
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/rec && cat > $TMPDIR/rec/attempt.py <<'E'
import os,sys,yaml,textwrap
sys.path.insert(0,os.environ['TMPDIR']+'/nb')
from results import OUT,ASSUMED
from build import ids
ROOT=''
NB='reproduce_hermes_2022.ipynb'
MODEL="Both readings of how many components per subject enter the second SVD were run, (i) two and (ii) three."
AXIS="Times are on the heartbeat axis of the code, which puts the PPG peak at -0.065 and -0.035 in subject 1's two sessions; the true fraction of the heartbeat is a variant."
FILT="The PPG filter is third-order (Methods, Cardiac cycle measurements using PPG). The order 10 that the code's buttord picks is a variant"
GROUPV="A MNI voxel belongs to a region when at least three of the six segmentations carried to MNI put it there; the paper names regions by eye."
SMOOTH="Only reading (a), the deposited averages, could be run. Reading (b) needs the resting-state series and PPG, which are not in the dataset. How the averages were smoothed or interpolated is in neither text nor code."
# claim: (measured, notes, deviations)
A={
"fig2a-reliable-voxels":(None,"Share of voxels with R2 above 50 by scan: veins 30 to 79%, ventricles 18 to 51%, other CSF 14 to 31%, gray matter of zone 1 17 to 34%; all gray matter 8 to 19%, white matter 3 to 8%. In the whole volume 9367, 4213, 7655, 6772, 5030 and 9389 voxels. With each beat moved by its own random time of up to one cycle, 0 to 55 voxels pass over the claim's five seeds and the six scans. The null does not decide the outcome.",[FILT+" and gives 6 of 6 scans too.","The random shift of beats is this attempt's form of the variant the criterion names; the paper has no chance level."]),
"fig2bc-sinus-minimum":(None,"Sagittal sinus R2 98.8, straight sinus R2 94.8; both local minima at 0.05 s, inside readings (a) and (b).",[FILT+", with the same times."]),
"fig2de-csf-maximum":(None,"Subarachnoid voxel R2 73.2, local maximum at 0.20 s, inside reading (b) (0.244 s) and outside (a) (0.1 s). Lateral ventricle voxel R2 82.7; its highest point is at 0 s, but [SIGN] classes it a local minimum at 0.20 s, as its steepest fall (3.31% per 50 ms) is slightly larger than its steepest rise (3.21). One of two voxels meets the criterion, under reading (b). The paper names no rule for the measured curves of Figure 2; by the highest point alone the ventricle voxel would agree with it.",[FILT+", with the same result.","The criterion has no partial outcome for this claim; partially reproduced is used because one of the two voxels meets it."]),
"fig2fgh-arteries-early-minimum":([0.1,0.2],"PCA, basilar and ACA voxels have R2 77.0, 97.1 and 98.6 and are local minima at -0.10, -0.15 and -0.05 s. Reading (b), before the sinus minimum at 0.05 s, gives 0.15, 0.20 and 0.10 s, which is measured here and matches. Reading (a), before the PPG peak, gives 0.05 to 0.15 s, which alone would be a partial result, as the ACA voxel is one 50 ms sample short.",["What the minimum is earlier than is open; the criterion accepts either reading, and (b) matches.",FILT+"."]),
"fig2i-distant-gray-matter-small":(None,"R2 0, amplitude 0.55%, against 2.21% for the smallest of the other seven voxels (PCA). Both parts hold with the code's filter too.",[FILT+"."]),
"fig2j-group-reliability-map":(None,"Reading (b), MNI voxels of 1 mm with mean R2 above 30: veins 3168 of 3519, lateral ventricles 10851 of 21042, zone 1 of the ACA 8752 of 21390, insula 6059 of 17256; white matter 3.5%. Each structure also passes when one, two or four of six segmentations are asked for, and with the five subjects alone. Reading (a), by eye at x 1, y 12 and z 4 mm, agrees.",[GROUPV,"The normalization uses the deposited SPM12 deformation fields in Python. It matches subject 1's deposited MNI map in all but 3 of 5.6 million voxels. The deposited maps run right to left.",FILT+"."]),
"fig3d-anterior-cingulate-minimum":(None,"The mean curve is a local minimum at -0.106 cycles under reading (a), left caudal label, and reading (b), all four labels. With (a) five of six scans are minima before the peak; S4 is classed a maximum. True axis -0.122 and -0.106.",[AXIS,FILT+"."]),
"fig3d-sagittal-sinus-minimum":(None,"The mean curve of the vein mask is a local minimum at 0.051 cycles, inside both readings; scans from -0.04 to 0.11. Vein voxels at the midline above the ventricles, a variant, give 0.020 (S3 has none).",["Every vein voxel is used, as in the code; the sinus alone is a variant whose cut is this attempt's.",AXIS,FILT+"."]),
"fig3d-ventricle-maximum":(None,"In the main analysis the mean curve is a local maximum at -0.106 cycles, which passes reading (b), 20% of the cycle, and misses (a), 0.1 cycle. Its steepest rise and fall are nearly tied (0.037 and 0.036), and with the code's filter or on the true axis the rule classes the same curve a local minimum. The highest point stays before the peak in all versions (-0.106 to -0.059). Four of six scans are maxima.",["Assumed, that the effect is present in part. The two readings of about time zero disagree and the type of extremum changes with the filter and the axis, neither of which the paper settles, so neither reproduced nor not reproduced is adopted.",AXIS,FILT+"."]),
"fig3d-shapes-consistent":(None,"15 of 18 curves have the expected sign; the exceptions are the anterior cingulate of S4 and the ventricles of S2 and S4. With the wider cingulate region 16, with the code's filter 17. Correlation with the mean of the other scans, anterior cingulate 0.73 to 0.95, veins 0.69 to 0.96, ventricles 0.18 to 0.92.",[FILT+"."]),
"fig3d-opposite-carotid-flow":(None,"Not testable. The flow curve is redrawn from figures of Enzmann et al. (1994) and Wagshul et al. (2011); its values are not in the paper, its supplement, its code at 7de86c2 or this snapshot (looked for in derivatives/figures, whose Figure3D files show no flow trace), and the paper does not say how it was placed in time. The half the dataset holds, the steepest fall of the mean anterior cingulate curve, is at -0.248 cycles (-0.201 on the true axis). Question for the authors, in the findings, what the values and the placement of the curve are.",[]),
"fig4d-decrease-with-distance":(None,"Mean amplitudes of zones 1 to 4 by reading (a), ACA 1.33, 0.82, 0.24, 0.24; PCA 1.22, 0.56, 0.50, 0.25; MCA 0.94, 0.40, 0.25, 0.24%. By (b), ACA 1.15 to 0.15, PCA 1.10 to 0.17, MCA 0.86 to 0.09%. The fall is at every step for PCA and MCA and not for ACA, whose zones 3 and 4 are equal.",[AXIS,FILT+"."]),
"fig4d-decrease-across-subjects":(None,"Zone 1 exceeds zone 4 in 6 of 6 scans for each artery, by a factor of 1.8 to 12.7. Both readings hold.",[FILT+"."]),
"fig4d-one-low-subject":(None,"Reading (a), subject 2 is lowest for ACA (0.52%), PCA (0.56%) and MCA (0.27%); the next lowest are 1.17, 0.82 and 0.97%. Reading (b), no scan is lowest in its own zone 1.",["The legend allows two readings; (a) matches and (b) does not.",FILT+"."]),
"fig4c-early-minima-three-arteries":(None,"Local minima of the mean zone 1 curves at -0.106 (ACA), -0.122 (PCA) and -0.106 (MCA) cycles; correlations 0.91 to 0.98. All ten areas taken by hemisphere are minima before the peak.",[AXIS,FILT+"."]),
"fig5a-components-consistent":(None,"The two canonical components hold 95.7% of the variance of the subjects' components with two per subject, reading (i), and 67.4% with three, reading (ii). The criterion asks for more than 70% under both. Absolute correlation between subjects, component 1 0.81 to 0.97 (mean 0.91), component 2 0.69 to 0.96 (mean 0.87).",["Assumed, the 70% limit, which the criterion borrows from another use in the Methods, as the paper gives no measure of consistency.",MODEL,FILT+"."]),
"fig5b-two-components-variance":([69.3],"Held-out variance explained by two components, S1 70.8, S2 81.4, S3 69.3, S4 75.3, S5 71.2, S1 ses-2 73.3%. Four of five subjects are above 70%. In-sample 71.3 to 83.4%.",[FILT+" and gives a lowest value of 69.0%."]),
"fig5d-model-beats-retest":([45.1,83.1],"Share of voxels with relative RMSE below 1, reading (i), S1 57.3, S2 83.1, S3 45.1, S4 76.3, S5 62.6, S1 ses-2 65.7%. Reading (ii) gives 45.4 to 85.7%. The range is the same for five subjects and six scans. No voxel is NaN, so that variant changes nothing. Voxels with R2 of 0 (80 to 91% of the volume) are left out, as in the code.",[MODEL,FILT+" and gives 46.9 to 84.9% with three components."]),
"fig6a-arterial-minima-earlier":(None,"Median times in cycles, anterior cingulate, insula and veins. Reading (i), MNI -0.030, -0.064, 0.016, own space -0.054, -0.085, 0.038. Reading (ii), MNI -0.004, -0.043, 0.043, own space -0.030, -0.062, 0.052. All have the claimed signs. On the true axis the anterior cingulate is at 0.012 in MNI under (ii), which alone would be a partial result. The sinus is last in every version.",["Assumed, that the paper's time zero is that of the code's axis, as its figures were made with it. The true axis is shown.",GROUPV,MODEL,"The superior sagittal sinus is represented by the vein mask."]),
"fig6a-artery-vein-separation":(12.3,"Sinus minus anterior cingulate, insula and both pooled, reading (i), MNI 4.6, 8.0 and 6.2%, own space 9.2, 12.3 and 11.0%; reading (ii), MNI 4.7, 8.7, 6.6%, own space 8.3, 11.4, 9.3%. None reaches 18%. The sinus is later in all, and own space gives values in 10 to 30%. The value recorded is the largest, insula in own space, reading (i). The 10th to 90th percentile of all plotted minima is -8.3 to 3.3%.",["The MNI assignment alone stays below 10%.",GROUPV,MODEL,AXIS]),
"fig6b-ventricle-maxima-earlier":(None,"Median times in cycles, lateral ventricles and subarachnoid space. Reading (i), MNI -0.028 and 0.004, own space -0.072 and 0.028. Reading (ii), MNI -0.001 and 0.033, own space -0.051 and 0.043. All have the claimed signs. Under (ii) in MNI the ventricles are at 0.016 on the true axis and 0.004 with the five subjects, which alone would be partial. The ventricles are earlier in every version.",["Assumed, that the paper's time zero is that of the code's axis, and that its map averages six datasets, as the code does.",GROUPV,MODEL,"The cisterns are not separated from other CSF; the paper does not say how it identified them."]),
"fig6b-csf-separation":(3.1,"Subarachnoid minus lateral ventricle time, MNI 3.1% and own space 9.97% with reading (i), 3.4 and 9.4% with (ii). All are below 10%. The own space value is at the edge of the limit for a partial result, and with the five subjects it is 10.4%. By scan 4.7 to 18.9%. The 10th to 90th percentile of all plotted maxima is -7.0 to 4.9%.",["The recorded value is assignment reading (a), the first the criterion lists.",GROUPV,MODEL,AXIS]),
"fig7ab-individual-minima":(None,"Veins minus zone 1 in cycles, S1 0.110, S2 0.079, S3 0.079, S4 0.126, S5 0.173; all five positive, also with component reading (ii) and with the left hemisphere alone. 44 to 107 artery voxels and 32 to 79 vein voxels per subject.",[MODEL]),
"fig7c-arteries-200ms-earlier":([192,129],"Reading (b), voxels after against before the PPG peak, 192 ms in subject 1 and 129 ms in subject 2. Reading (a), zone 1 against the veins, 135 and 65 ms. With component reading (ii), (b) 211 and 129, (a) 173 and 58 ms; with the components of all five subjects, (b) 211 and 116 ms. Heart rates 49.1 and 73.2 beats per minute. No version has both subjects in 180 to 220 ms.",["The value recorded is reading (b), the one nearest the claim.",MODEL,"The cycle of subject 1 is stretched on the code's axis, which makes its times in ms slightly too long (1%)."]),
"fig8-individual-maxima":(None,"Other CSF minus ventricles in cycles, S1 0.063, S2 0.110, S3 0.079, S4 0.173, S5 0.031; all five positive, also with component reading (ii) and with the lateral ventricles alone. 24 to 160 ventricle voxels per subject.",[MODEL]),
"fig8-individual-differences":(None,"Mean Dice overlap over ten pairs of subjects, reading (b), early maxima in the ventricles 0.140 and later ones outside 0.052, lower in 9 of 10 pairs. Reading (a), all early 0.058 and all later 0.054. With component reading (ii), (b) 0.131 and 0.059, (a) 0.052 and 0.062, so (a) reverses there.",["Assumed, comparison set (b), as the Discussion compares the ventricles with the subarachnoid spaces.","Dice is the criterion's measure; the paper judges by eye.",MODEL]),
"suppfig4b-two-weight-groups":(None,"Share of voxels in the two quadrants by scan, components (i), reading (a) 64 to 88%, (b) 66 to 83%; components (ii), 57 to 84% and 66 to 81%. At least 99% of voxels in the first are minima and in the second maxima. In several scans the two groups join in a ring.",[MODEL,"The signs of the components are set as in Supplemental Figure 4A, as they are arbitrary in the SVD."]),
"suppfig4b-heart-rates":([49.1,73.2,74.6,65.9,59.6,54.4],"All within 0.4 beats per minute of the paper.",[FILT+" and gives 72.9 for subject 2 and the same elsewhere."]),
"fig9a-resting-insula-minimum":(None,"The mean curve of the left insula is a local minimum at -0.145 cycles (steepest fall 0.038, rise 0.035); three of five subjects are minima. The right insula, which the code plots, gives a minimum at -0.115.",[SMOOTH]),
"fig9b-resting-ventricle-maximum":(None,"The mean curve is a local maximum at -0.025 cycles, and so is each of the five subjects, at -0.32 to 0.18.",[SMOOTH]),
"fig9d-resting-decrease-with-distance":(None,"Mean amplitudes of zones 1 to 4 in the code's window, ACA 0.44, 0.35, 0.25, 0.17; PCA 0.48, 0.30, 0.23, 0.23; MCA 0.79, 0.31, 0.25, 0.17%. The SMS window gives the same order of zones 1 and 4. Zone 1 exceeds zone 4 in 5 of 5 subjects for each artery.",[SMOOTH]),
"fig9-resting-noisier":(None,"The criterion needs both readings. Reading (a), odd against even R2 per voxel, needs the resting-state fMRI series with PPG. They are not in the dataset, and the paper cites Hack et al. (2021) for them without an archive. Reading (b) can be computed and points the claim's way; the standard error over the amplitude of the mean curve is 0.135 against 0.083 in the left insula and 0.144 against 0.120 in the lateral ventricles (0.142 with five SMS subjects, a near tie).",[]),
"fig9-sms-larger-modulation":(None,"Mean amplitudes, SMS against resting state, zone 1 of ACA 1.33 and 0.44, PCA 1.22 and 0.48, MCA 0.94 and 0.79%; left insula 0.57 and 0.30, right insula 0.53 and 0.36, lateral ventricles 0.62 and 0.37%. With the median over voxels for both, the MCA zone (0.67 and 0.79) and the right insula (0.26 and 0.36) reverse; with the mean for both they reverse too.",["SMS regions take the mean over voxels and resting-state regions the median, as in the code. This favors SMS; one statistic for both is a variant.",SMOOTH]),
"signal-equation-t1-sensitivity":(None,"Relative signal change per relative change in T1, SMS against resting state, gray matter 0.67 and 0.34, blood 0.73 and 0.44, CSF 0.87 and 0.71. For T2* the ratio is 0.42 in every tissue, the ratio of the echo times, which is more than slightly lower. Absolute signal change gives the claimed T1 order for gray matter only (blood 0.138 and 0.180, CSF 0.094 and 0.271).",["Assumed, sensitivity is the signal change relative to the signal, as responses are in percent. The paper does not define it.","The tissue values are those of the code's legacy script; the paper does not give its own. Two published 3 T values are a variant with the same result."]),
"waveform-not-sinusoidal":(None,"Steepest fall over steepest rise, anterior cingulate 2.4 and veins 2.4 (1.8 and 1.9 on the true axis). Time of the fall and of the rise to the next maximum in cycles, 0.20 and 0.82, 0.31 and 0.69.",["For reading (b) the maximum before the minimum is sought in the half cycle before it and the next one in the cycle after it, a standard choice.",AXIS]),
"suppfig1-fewer-false-peaks":(None,"Reading (a), 20 s, scanner 27 peaks, 10 intervals below 70% of the period, SD 0.252 s; authors' method 21 peaks, 0 and 0.126 s. Reading (b), the scan, 23 and 0.196 s against 0 and 0.087 s; the whole recording gives 25 and 0.193 against 0 and 0.088. No interval is above 150% of the period, so the scanner's missed peaks, which the statement names, are not seen in this recording.",[FILT+"."]),
"suppfig2-ecg-ppg-delay":([0.158,0.2009],"With the code's filter 0.1580 s (95% interval 0.1567 to 0.1593, SD 10.3 ms, 241 beats) and 0.2009 s (0.1998 to 0.2020, SD 7.9 ms, 199 beats). With the third-order filter 0.1529 and 0.1937 s, within 10% and with intervals 0.0026 s wide, which alone would be partially reproduced.",["Assumed, the filter order of the code (buttord, 10 for the PPG and 3 for the ECG) and not the third order of the Methods. The criterion asks for both, they disagree, and the code's order reproduces the authors' deposited R2 maps.","The ECG passes the filter twice, and the last ECG peak of subject 1 session 2 is dropped, as in physioGet.m and bb11."]),
"suppfig3-heart-rate-variability":([27.2,39.4,48.8,56.7,61.0,19.5],"All within 10% of the values read from the figure. Four of six are below 50 ms. All are inside the 19 to 75 ms that Shaffer and Ginsberg (2017), Table 1, give as the range of norms (mean 42, SD 15).",[FILT+" and gives 27.0, 36.8, 48.8, 57.4, 61.5 and 18.9."]),
"suppfig5a-fewer-reliable-voxels":([0.438,0.745,0.905],"Reading (b), share of the reliable voxels of the full run 2, is 0.046, 0.130, 0.438, 0.745 and 0.905 at 30, 60, 120, 180 and 220 s. Reading (c), share of the full run 1, is 0.086, 0.208, 0.551, 0.852 and 1, also within tolerance. Reading (a), percent of all voxels, is 0.54, 1.22, 3.18, 4.86 and 5.64, which rises but does not match.",["The axis and legend say percentage and the code computes a fraction of a second scan; (b) matches and is recorded.",FILT+" and gives 0.038, 0.094, 0.435, 0.747 and 0.892."]),
"suppfig5c-spatial-pattern-correlation":([0.475,0.582,0.72,0.756,0.765],"All five within tolerance. The values at 120 and 180 s are 94 and 99% of that at 220 s.",[FILT+", with values within 0.02 of these.","Maps are resliced to 4 mm in T1 space by trilinear interpolation in Python, where the paper used SPM."]),
"suppfig6-respiration-stable":(None,"Second half over first half of the mean breath interval 1.00 to 1.17, coefficient of variation 0.10 to 0.21, over the six scans. Intervals range from 2.28 to 8.36 s. S2 and S5 slow down by 17 and 9%.",["Assumed, both limits, which are the criterion's; the paper gives no measure of stable.",FILT.replace("PPG filter","belt filter").replace("order 10","order 22")+"."]),
}
assert set(A)==set(ids)
out=[]
for i in ids:
    m,n,d=A[i];o={"claim":i,"outcome":OUT[i]}
    if OUT[i]=="blocked": o["blocked_by"]="data_missing"
    else: o.update(notebook=NB,output="claim:"+i)
    if m is not None: o["measured"]=m
    o["notes"]=n
    if d: o["deviations"]=d
    if i in ASSUMED: o["assumed"]=True
    out.append(o)
def f(kind,about,statement,output=None,severity=None,versions=None):
    o={"kind":kind,"about":about}
    if severity:o["severity"]=severity
    o["statement"]=statement
    if output:o.update(notebook=NB,output=output)
    if versions:o["versions"]=versions
    return o
V=["1.0.0","1.0.1"]
F=[
f("data_missing","data","The resting-state fMRI series of the five further subjects (IRIS009, 010, 021, 029, 032) and their PPG recordings are not in the dataset. It holds one finished average response per subject, a segmentation and a time axis, and no description of how the average was made. The claim that resting-state responses are noisier cannot be tested, and those of Figure 9 rest on the averages. No plot, as the files are absent.","finding-resting-series-missing","major",V),
f("data_missing","data","The MR venogram, the Freesurfer volumes and the SPM tissue maps behind the region masks are not in the dataset. The masks are deposited in the functional grid, so the analysis runs, but they cannot be rebuilt or changed (such as the venogram threshold of 800).","finding-anatomy-sources-missing","minor",None),
f("metadata_error","data","Three image files under derivatives/figures hold another panel's picture. The PosteriorGM file of Figure 2 holds the plot of the lateral ventricle voxel, the Subarachnoid file that of the straight sinus voxel, and Figure6A_MNI_Axial4 the sagittal view. The pairs have identical image data. The EPS files of Figure 2 are distinct.","finding-figure-files-mislabelled","minor",None),
f("metadata_error","data","Small errors in the metadata. The column of all 12 ECG recordings is named ppg. The fMRI JSON files give no echo time, and the header text gives te=0.01 in eight scans, 11.60 in one and 11.50 in one, where the paper has 11.6 ms. Two scans (sub-1 and sub-2, ses-1) have 879 volumes, not 878. The licence is CC0 in dataset_description.json and CC-BY in the README.","finding-metadata-small","minor",None),
f("metadata_error","data","The README says the acquisition direction was reversed in the second run of four scans. The slice axis in the header is reversed for sub-3, sub-4 and sub-1 ses-2 and not for sub-5, whose two runs have the same direction.","finding-run2-direction","minor",None),
f("code_mismatch","paper","The Methods give a third-order low-pass for the PPG; the code takes the order from buttord, which is 10 at 100 Hz. The deposited R2 maps are reproduced to rounding with order 10 and not with order 3 (largest differences 26 and 78 points of R2 in subjects 1 and 2). The mean ECG to PPG delays of Supplemental Figure 2 match only with the code's order.","finding-filter-and-components"),
f("code_mismatch","paper","Figure 5a and the comments of bb05 describe a second SVD over two components per subject; the code enters three. Subject 1's deposited peak times are reproduced in all voxels with three and in 40% with two. The two canonical components then hold 67% and not 96% of the subjects' components.","finding-filter-and-components"),
f("code_mismatch","paper","The code resamples the response from -0.5 to 1.5 heartbeats onto its axis as if the data covered that span. The response starts at -0.5 s, so with a heartbeat longer than 1 s it starts later, and the PPG peak falls at -0.065 (subject 1) and -0.035 (subject 1 session 2) on the axis and not at 0. Group times near zero in Figure 6 change sign with the correct axis under some readings.","finding-cycle-axis"),
f("code_mismatch","paper","bb09_restingStatefMRI_Fig9.m plots row 62 of its table, the right insula, for Figure 9a, where the text says left insula. The result has the same sign for both.","claim:fig9a-resting-insula-minimum"),
f("code_mismatch","paper","The code of Figure 9 takes the median over the voxels of a region and the SMS code the mean. This raises the SMS amplitudes relative to the resting-state ones. With one statistic for both, the closest MCA zone and the right insula are larger in the resting state.","claim:fig9-sms-larger-modulation"),
f("paper_inconsistency","paper","The Methods say two components explain over 70% of the variance and the Results over 68%. Here the lowest subject has 69.3%."),
f("paper_inconsistency","paper","The legend of Supplemental Figure 2 prints the delays in ms (0.157-0.159 ms); they are in seconds. The axis of Supplemental Figure 5A says percentage, and its values match a fraction of the voxels of a second scan."),
f("methods_unavailable","paper","Question for the authors. How was the cardiac aligned average of the resting-state scans smoothed and interpolated to 248 points, and can the series and PPG be shared? Affects fig9a-resting-insula-minimum, fig9b-resting-ventricle-maximum, fig9d-resting-decrease-with-distance and fig9-resting-noisier."),
f("methods_unavailable","paper","Question for the authors. What are the values of the carotid flow curve in Figure 3d, and how was it placed in time against the PPG peak? Blocks fig3d-opposite-carotid-flow."),
f("methods_unavailable","paper","Question for the authors. Which voxels or regions give the separations of about 20% of the cardiac cycle in Figure 6 and about 200 ms in Figure 7c, and how were arteries, veins and cisterns identified? Region medians give 3 to 12% here. Affects fig6a-artery-vein-separation, fig6b-csf-separation and fig7c-arteries-200ms-earlier."),
f("methods_unavailable","paper","Question for the authors. Is time zero in Figure 6 meant to be the PPG peak exactly, given the axis of the code, and was a rule used to call the measured curves of Figures 2, 3 and 9 local minima or maxima? Affects fig3d-ventricle-maximum, fig6a-arterial-minima-earlier and fig6b-ventricle-maxima-earlier."),
f("methods_unavailable","paper","Question for the authors. Which T1 and T2* values were used in the signal equation, and was sensitivity taken relative to the signal or as an absolute change? The two give different answers for blood and CSF. Affects signal-equation-t1-sensitivity."),
f("methods_unavailable","paper","Question for the authors. What measure stands behind highly consistent components (Figure 5a), more spatial variability of the later maxima (Figure 8) and a quite stable respiratory rate (Supplemental Figure 6)? The limits used here are the claims file's. Affects fig5a-components-consistent, fig8-individual-differences and suppfig6-respiration-stable."),
]
rec={"schema_version":3,"id":"hermes-2022-01","datasets":[{"archive":"openneuro","id":"ds004213","version":"1.0.1","doi":"10.18112/openneuro.ds004213.v1.0.1","relation":"primary"}],
"paper":"doi:10.1002/hbm.26128","date":__import__('datetime').date(2027,1,1),"entry":"hermes-2022",
"provenance":{"kind":"agent","accountable":{"name":"CatalystNeuro"},"agent":{"harness":"Claude Code","model":"claude-opus-5-6","protocol":"pilot-21"},"runner":{"platform":"GitHub Actions","url":"https://github.com/encorescience/encore-registry/actions/runs/53135405424"}},
"inputs":[{"what":"T1 and T2* of gray matter, blood and CSF at 3 T for signal-equation-t1-sensitivity (legacy/literature/Bianciardi_Test_OurScans.m), the voxel coordinates of Figure 2 (roi_labeling/bb_subs_rois.m) and the arterial zone of each Freesurfer label (roi_labeling/dkt_areas_surface.tsv). Read from the paper's code; the code is not run.","source":"https://github.com/vistalab/BrainBeat at commit 7de86c289332d1e0dcd14df138befe0d20b5745e"}],
"outcomes":out,"findings":F}
def scan(x,p=''):
    if isinstance(x,dict): [scan(v,p+'/'+k) for k,v in x.items()]
    elif isinstance(x,list): [scan(v,p+f'[{k}]') for k,v in enumerate(x)]
    elif isinstance(x,str):
        for b in ('—','rather','**',': '): assert b not in x,(p,b,x[:80])
scan(rec)
class D(yaml.SafeDumper):pass
D.ignore_aliases=lambda *a:True
open(ROOT+'attempts/hermes-2022-01.yaml','w').write(yaml.dump(rec,Dumper=D,sort_keys=False,width=100,allow_unicode=True))
print(len(out),len(F))
E
cd $TMPDIR/rec && (python3 -c "import yaml" && python3 -B attempt.py || echo needs yaml)
```

```
Installed kernelspec registry-hermes-2022 in executed/hermes-2022/.venv/share/jupyter/kernels/registry-hermes-2022
0 error(s)
pass  reproduce_hermes_2022.ipynb  (319 s)

real	5m33.414s
user	15m56.859s
sys	0m40.930s
total 3232
drwxr-xr-x 3 runner runner    4096 Jan  1 12:53 .
drwxr-xr-x 3 runner runner    4096 Jan  1 12:48 ..
-rw-r--r-- 1 runner runner     316 Jan  1 12:53 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 12:48 .venv
-rw-r--r-- 1 runner runner 3286917 Jan  1 12:53 reproduce_hermes_2022.ipynb
-rw-r--r-- 1 runner runner     170 Jan  1 12:53 result.json
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/rec/attempt.py", line 105, in <module>
    scan(rec)
    ~~~~^^^^^
  File "/tmp/claude-1001/rec/attempt.py", line 101, in scan
    if isinstance(x,dict): [scan(v,p+'/'+k) for k,v in x.items()]
                            ~~~~^^^^^^^^^^^
  File "/tmp/claude-1001/rec/attempt.py", line 102, in scan
    elif isinstance(x,list): [scan(v,p+f'[{k}]') for k,v in enumerate(x)]
                              ~~~~^^^^^^^^^^^^^^
  File "/tmp/claude-1001/rec/attempt.py", line 101, in scan
    if isinstance(x,dict): [scan(v,p+'/'+k) for k,v in x.items()]
                            ~~~~^^^^^^^^^^^
  File "/tmp/claude-1001/rec/attempt.py", line 104, in scan
    for b in ('—','rather','**',': '): assert b not in x,(p,b,x[:80])
                                              ^^^^^^^^^^
AssertionError: ('/outcomes[0]/notes', ': ', 'Share of voxels with R2 above 50 by scan: veins 30 to 79%, ventricles 18 to 51%,')
needs yaml
Shell cwd was reset to
```

**Agent**

The clean run passed in 319 s. I'm fixing the punctuation the record's format forbids, then reading the executed copy and its plots.

**Agent calls Bash**

```bash
cd $TMPDIR/rec && sed -i 's/by scan: veins/by scan, veins/' attempt.py && python3 -B attempt.py; cd  && python tools/entry.py check entries/hermes-2022; $TMPDIR/dev/bin/python - <<'E'
import nbformat,base64,os,io
from PIL import Image
T=os.environ['TMPDIR']+'/nb/';nb=nbformat.read('executed/hermes-2022/reproduce_hermes_2022.ipynb',4)
txt=[];ims=[]
for c in nb.cells:
    if c.cell_type!='code':continue
    tag=' '.join(c.metadata.get('tags',[])) or 'untagged'
    for o in c.outputs:
        if o.output_type=='stream': txt.append(f'######## {tag} [{o.name}]\n'+o.text)
        elif 'data' in o and 'image/png' in o.data: ims.append((tag,Image.open(io.BytesIO(base64.b64decode(o.data['image/png']))).convert('RGB')))
        elif o.output_type=='error': txt.append('ERR '+tag)
        elif 'data' in o: txt.append(f'######## {tag} [result] '+str(o.data.get('text/plain'))[:200])
open(T+'exec.txt','w').write('\n'.join(txt));print(len(ims),'stderr' in ''.join(txt),'ERR' in ''.join(txt))
pages=[];W,H=2000,1750;pg=Image.new('RGB',(W,H),'white');x=y=h=0
for t,i in ims:
    if x+i.width>W:x=0;y+=h+8;h=0
    if y+i.height>H:pages.append(pg);pg=Image.new('RGB',(W,H),'white');x=y=h=0
    pg.paste(i,(x,y));x+=i.width+10;h=max(h,i.height)
pages.append(pg)
for k,p in enumerate(pages):p.save(T+f'ex{k}.png')
print(len(pages))
E
diff <(sed 's/^\[[0-9.]* s\]$//;s/ \[std.*//' $TMPDIR/nb/exec.txt | grep -v "^$\|^####\|result\]" | sort) <(sed 's/^\[[0-9.]* s\]$//' $TMPDIR/nb/oall.txt | grep -v "^$\|^####" | sort) | head -40; git status --short --ignored | head
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/rec/attempt.py", line 105, in <module>
    scan(rec)
    ~~~~^^^^^
  File "/tmp/claude-1001/rec/attempt.py", line 101, in scan
    if isinstance(x,dict): [scan(v,p+'/'+k) for k,v in x.items()]
                            ~~~~^^^^^^^^^^^
  File "/tmp/claude-1001/rec/attempt.py", line 102, in scan
    elif isinstance(x,list): [scan(v,p+f'[{k}]') for k,v in enumerate(x)]
                              ~~~~^^^^^^^^^^^^^^
  File "/tmp/claude-1001/rec/attempt.py", line 101, in scan
    if isinstance(x,dict): [scan(v,p+'/'+k) for k,v in x.items()]
                            ~~~~^^^^^^^^^^^
  File "/tmp/claude-1001/rec/attempt.py", line 104, in scan
    for b in ('—','rather','**',': '): assert b not in x,(p,b,x[:80])
                                              ^^^^^^^^^^
AssertionError: ('/outcomes[5]/notes', ': ', 'Reading (b), MNI voxels of 1 mm with mean R2 above 30: veins 3168 of 3519, later')
0 error(s)
43 False False
4
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/rec && sed -i 's/^A={/_=0\nA={/; s/^    m,n,d=A\[i\]/    m,n,d=A[i];n=n.replace(": ",", ")/' attempt.py && python3 -B attempt.py; cd  && python tools/entry.py check entries/hermes-2022; ls tools | head -30; grep -n "above 30, veins" -A2 attempts/hermes-2022-01.yaml
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/ex0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/ex1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/ex2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/ex3.png"
}
```

```
41 18
0 error(s)
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
build_sparc_targets.py
[... 15 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat > t3.py <<'E'
import sys,pickle;sys.path.insert(0,'entries/hermes-2022');sys.dont_write_bytecode=True
import numpy as np, brainbeat as bb
from concurrent.futures import ThreadPoolExecutor
def f(r):
    p=f"derivatives/rs_fmri/sub-{r}/";d=bb.flat(np.asarray(bb.nii(p+"avgGatedSignalNormalizedPercentage.nii.gz").dataobj));q=bb.flat(np.asarray(bb.nii(p+"fs_aparc_resampled.nii.gz").dataobj)).astype(int)
    t=bb.mat(p+"avgTimes.mat")["interpTimesNormalizedC"].ravel()/1000-1
    b=d[q>0];b=b[(b!=0).any(1)];z=(b==0).mean(0)
    i=b[:,(t>=1.0)&(t<=1.5)];last=np.array([np.flatnonzero(v!=0)[-1] for v in b])
    L=d[q==1035]
    return r,b.shape,"share of exact zeros by time, max",z.max().round(3),"from",t[z>.05][:1],t[z>.05][-1:],"n pts>5%",(z>.05).sum(),"| last nonzero time pct",np.percentile(t[last],[0,1,10,50,90]).round(3),"| zero tail share",(last<len(t)-1).mean().round(3),"insula zeros tail",((L==0)[:,t>1.35]).mean().round(3),"zeros -1..0.5",((b==0)[:,(t<.5)]).mean().round(5), z[::12].round(2)
with ThreadPoolExecutor(3) as e:
    for o in e.map(f,bb.RS): print(*o)
R=pickle.load(open('cache.pkl','rb'))['REST'];t=R[0]['t']
for hi in(1.5,1.3,1.0,.5):
    w=(t>=-.5)&(t<=hi)
    for st in('median',):
        for n,l in(('L ins',[1035]),('R ins',[2035]),('LV',[4,43])):
            C=np.array([np.mean([r[st][k] for k in l],0) for r in R]);s,tt,_=bb.extremum(C.mean(0)[w],t[w]);e=bb.extremum(C[:,w],t[w]);print(hi,n,s[0],tt[0].round(3),e[0],e[1].round(2))
E
$TMPDIR/dev/bin/python t3.py
```

```
IRIS009 (41478, 248) share of exact zeros by time, max 0.96 from [1.295] [1.495] n pts>5% 21 | last nonzero time pct [1.285 1.285 1.325 1.415 1.485] | zero tail share 0.96 insula zeros tail 0.571 zeros -1..0.5 0.0 [0.   0.   0.   0.   0.   0.   0.   0.   0.   0.   0.   0.   0.   0.
 0.   0.   0.   0.   0.   0.14 0.7 ]
IRIS010 (48986, 248) share of exact zeros by time, max 0.214 from [1.475] [1.495] n pts>5% 3 | last nonzero time pct [1.445 1.465 1.475 1.495 1.495] | zero tail share 0.214 insula zeros tail 0.025 zeros -1..0.5 0.0 [0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
IRIS021 (38627, 248) share of exact zeros by time, max 0.0 from [] [] n pts>5% 0 | last nonzero time pct [1.495 1.495 1.495 1.495 1.495] | zero tail share 0.0 insula zeros tail 0.0 zeros -1..0.5 0.0 [0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
IRIS029 (44631, 248) share of exact zeros by time, max 0.733 from [1.315] [1.495] n pts>5% 19 | last nonzero time pct [1.365 1.365 1.385 1.455 1.495] | zero tail share 0.698 insula zeros tail 0.469 zeros -1..0.5 0.0 [0.   0.   0.   0.   0.   0.   0.   0.   0.   0.   0.   0.   0.   0.
 0.   0.   0.   0.   0.   0.05 0.49]
IRIS032 (56342, 248) share of exact zeros by time, max 0.033 from [] [] n pts>5% 0 | last nonzero time pct [1.485 1.485 1.495 1.495 1.495] | zero tail share 0.033 insula zeros tail 0.0 zeros -1..0.5 0.0 [0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
1.5 L ins -1.0 -0.145 [ 1. -1. -1.  1. -1.] [-0.48 -0.15 -0.16 -0.26  0.06]
1.5 R ins -1.0 -0.115 [ 1. -1.  1.  1.  1.] [ 0.3  -0.07  0.4   0.02 -0.46]
1.5 LV 1.0 -0.025 [1. 1. 1. 1. 1.] [-0.03  0.18 -0.32 -0.12  0.12]
1.3 L ins -1.0 -0.145 [ 1. -1. -1.  1. -1.] [-0.48 -0.15 -0.16 -0.26  0.06]
1.3 R ins -1.0 -0.115 [ 1. -1.  1.  1.  1.] [ 0.3  -0.07  0.4   0.02 -0.46]
1.3 LV 1.0 -0.025 [ 1. -1.  1.  1.  1.] [-0.03 -0.4  -0.32 -0.12  0.12]
1.0 L ins -1.0 -0.145 [ 1. -1. -1.  1. -1.] [-0.48 -0.15 -0.16 -0.26  0.06]
1.0 R ins -1.0 -0.115 [ 1. 
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'E'
def sub(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:80]); s=s.replace(a,b)
    open(f,'w').write(s)
E='entries/hermes-2022/brainbeat.py'
sub(E,[('''    """Median and mean curve of every label of one resting-state subject, from the average the code of Figure 9 loads
    (bb09: 248 points, the PPG peak at 1000 on its axis, so time in cycles is axis / 1000 - 1)."""''','''    """Median and mean curve of every label of one resting-state subject, from the average the code of Figure 9 loads
    (bb09: 248 points, the PPG peak at 1000 on its axis, so time in cycles is axis / 1000 - 1). zeros: the share of
    labelled voxels with any signal whose value is exactly 0, at each time."""'''),
('''    return dict(t=t, median=''','''    brain = d[(q > 0) & (d != 0).any(1)]
    return dict(t=t, zeros=(brain == 0).mean(0), median=''')])
sub('cells4.py',[
('''def rest_row(name, C):
    M = C.mean(0)
    s, t, _ = bb.extremum(M[w15], RT[w15])
    es, et, _ = bb.extremum(C[:, w15], RT[w15])
''','''ZERO = np.array([r["zeros"] for r in REST])
full = RT[(ZERO > 0).any(0) & (RT > 0)].min()  # from here on some averages hold zeros (finding-resting-zero-filled)
print(f"Zeros stand in for missing samples from {full:.3f} cycles on; variants stop before that")


def rest_row(name, C, end=1.5):
    M, w = C.mean(0), (RT >= -0.5) & (RT <= end)
    s, t, _ = bb.extremum(M[w], RT[w])
    es, et, _ = bb.extremum(C[:, w], RT[w])
'''),
('np.diff(M[w15]).min():.4f}, rise {np.diff(M[w15]).max():.4f}','np.diff(M[w]).min():.4f}, rise {np.diff(M[w]).max():.4f}'),
('rest_row("Left insula, mean over voxels", rest([1035], "mean"))\n','rest_row("Left insula, mean over voxels", rest([1035], "mean"))\nrest_row("Left insula, before the zeros", rest([1035]), full - 0.005)\nrest_row("Left insula, -0.5 to 0.5 cycle alone", rest([1035]), 0.5)\n'),
('rest_row("Lateral ventricles, mean over voxels", rest(bb.LATVENT, "mean"))\n','rest_row("Lateral ventricles, mean over voxels", rest(bb.LATVENT, "mean"))\nrest_row("Lateral ventricles, before the zeros", rest(bb.LATVENT), full - 0.005)\nrest_row("Lateral ventricles, -0.5 to 0.5", rest(bb.LATVENT), 0.5)\n'),
('#%% code finding-anatomy-sources-missing','''#%% code finding-resting-zero-filled
# REST holds bb.load_rest(subject) for the five resting-state subjects
fig, axs = plt.subplots(1, 2, figsize=(9, 2.6))
for r, n, c in zip(REST, RN, COL):
    z = r["zeros"]
    t = r["t"][z > 0]
    print(f"{n}: exact zeros in up to {100 * z.max():.0f}% of brain voxels at one time; times with any: {f'{t[0]:.3f} to {t[-1]:.3f} cycles' if len(t) else 'none'}")
    axs[0].plot(r["t"], 100 * z, color=c, label=n)
    if n in ("IRIS 009", "IRIS 021"):
        axs[1].plot(r["t"], r["median"][1035], color=c, label=f"{n}{' (ends in zeros)' if z.max() > 0.5 else ' (no zeros)'}")
axs[0].set(xlabel="heartbeat cycle (0: PPG peak)", ylabel="% of brain voxels", title="Voxels whose average is exactly 0")
axs[1].set(xlabel="heartbeat cycle (0: PPG peak)", ylabel="signal (%)", title="Left insula, median over voxels", xlim=(0.5, 1.52))
axs[0].legend()
axs[1].legend();
#%% code finding-anatomy-sources-missing'''),
])
E
cat > t4.py <<'E'
import sys,pickle;sys.path.insert(0,'entries/hermes-2022');sys.dont_write_bytecode=True
import brainbeat as bb
from concurrent.futures import ThreadPoolExecutor
g=pickle.load(open('cache.pkl','rb'))
with ThreadPoolExecutor(3) as e: g['REST']=list(e.map(bb.load_rest,bb.RS))
pickle.dump(g,open('cache.pkl','wb'),4)
E
P=$TMPDIR/dev/bin/python; $P t4.py
ONLY=fig9a,fig9b,zero-filled $P -B dev.py cells1.py cells2dep.py cells3dep.py cells4.py > o5.txt 2>&1; awk '/fig9a/{p=1} /fig9d|untagged/{p=0} p; /zero-filled/{p=1}' o5.txt; grep -n "Traceback\|Zeros stand" o5.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/fig/finding-resting-zero-filled0.png"
}
```

```
######## fig9a-resting-insula-minimum
Left insula (text), median             mean curve: local minimum at -0.145 cycles (steepest fall -0.0384, rise 0.0345); subjects: + -0.47 - -0.15 - -0.16 + -0.26 - 0.06
Right insula (code of bb09), median    mean curve: local minimum at -0.115 cycles (steepest fall -0.0451, rise 0.0451); subjects: + 0.30 - -0.07 + 0.40 + 0.02 + -0.46
Left insula, mean over voxels          mean curve: local minimum at -0.115 cycles (steepest fall -0.0363, rise 0.0350); subjects: - -0.16 - -0.11 + -0.34 - 0.27 - 0.06
Left insula, before the zeros          mean curve: local maximum at -0.375 cycles (steepest fall -0.0307, rise 0.0325); subjects: + -0.47 - -0.15 - -0.16 + -0.26 - -0.11
Left insula, -0.5 to 0.5 cycle alone   mean curve: local maximum at -0.375 cycles (steepest fall -0.0307, rise 0.0345); subjects: + -0.47 - -0.15 - -0.16 - 0.25 - 0.06
(- minimum, + maximum and its time in each subject)
[0.1 s]

######## fig9b-resting-ventricle-maximum
Lateral ventricles, median             mean curve: local maximum at -0.025 cycles (steepest fall -0.0339, rise 0.0383); subjects: + -0.03 + 0.18 + -0.32 + -0.12 + 0.12
Lateral ventricles, mean over voxels   mean curve: local maximum at -0.035 cycles (steepest fall -0.0473, rise 0.0498); subjects: + -0.04 + 0.18 + -0.33 - -0.41 + 0.15
Lateral ventricles, before the zeros   mean curve: local maximum at -0.025 cycles (steepest fall -0.0339, rise 0.0347); subjects: - -0.49 - -0.40 + -0.32 - -0.41 + -0.02
Lateral ventricles, -0.5 to 0.5        mean curve: local maximum at -0.025 cycles (steepest fall -0.0339, rise 0.0347); subjects: + -0.03 - -0.40 + -0.32 + -0.12 + 0.12
[0.1 s]

IRIS 009: exact zeros in up to 96% of brain voxels at one time; times with any: -0.945 to 1.495 cycles
IRIS 010: exact zeros in up to 21% of brain voxels at one time; times with any: -0.935 to 1.495 cycles
IRIS 021: exact zeros in up to 0% of brain voxels at one time; times with any: -0.685 to 0.925 cycles
IRIS 029: exact zeros in u
[... 5 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'E'
s=open('cells4.py').read()
s=s.replace('full = RT[(ZERO > 0).any(0) & (RT > 0)].min()  # from here on some averages hold zeros (finding-resting-zero-filled)','full = RT[(ZERO > 0.01).any(0)].min()  # from here on over 1% of voxels are exactly 0 in some average (finding-resting-zero-filled)')
s=s.replace('''    t = r["t"][z > 0]
''','''    t = r["t"][z > 0.01]
''').replace('times with any: {f','times with more than 1%: {f')
open('cells4.py','w').write(s)
E
P=$TMPDIR/dev/bin/python
ONLY=fig9a,fig9b,zero-filled $P -B dev.py cells1.py cells2dep.py cells3dep.py cells4.py > o5.txt 2>&1; grep -n "Traceback" -A12 o5.txt|head -30; grep "Zeros stand\|before the zeros\|exact zeros" o5.txt
```

```
1:Traceback (most recent call last):
2-  File "/tmp/claude-1001/nb/dev.py", line 21, in <module>
3-    try: exec(compile(body,tag,'exec'),g)
4-         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
5-  File "untagged", line 2, in <module>
6-NameError: name 'sms_region' is not defined
7-
8-######## untagged
9-[0.1 s]
10-
11-######## untagged
12-Voxels with a fitted curve, per scan: [25712, 10750, 20532, 19073, 16074, 25709]
13-Subject 1, voxels whose time equals the deposited one to 0.002 cycle, reading i: 0.0%
Zeros stand in for missing samples from 1.245 cycles on; variants stop before that
Left insula, before the zeros          mean curve: local minimum at -0.145 cycles (steepest fall -0.0384, rise 0.0345); subjects: + -0.47 - -0.15 - -0.16 + -0.26 - 0.06
Lateral ventricles, before the zeros   mean curve: local maximum at -0.025 cycles (steepest fall -0.0339, rise 0.0383); subjects: + -0.03 - -0.40 + -0.32 + -0.12 + 0.12
IRIS 009: exact zeros in up to 96% of brain voxels at one time; times with more than 1%: 1.245 to 1.495 cycles
IRIS 010: exact zeros in up to 21% of brain voxels at one time; times with more than 1%: 1.395 to 1.495 cycles
IRIS 021: exact zeros in up to 0% of brain voxels at one time; times with more than 1%: none
IRIS 029: exact zeros in up to 73% of brain voxels at one time; times with more than 1%: 1.255 to 1.495 cycles
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'E'
import os
T=os.environ['TMPDIR']
def sub(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:80]); s=s.replace(a,b)
    open(f,'w').write(s)
sub('results.py',[
('''right insula, which the code plots, gives a minimum at -0.115. Only the deposited averages could be used.''','''right insula, which the code plots, gives a minimum at -0.115. Leaving out the zero-filled end of the averages changes nothing. The margin matters: over -0.5 to 0.5 cycle alone
the steepest slope is a rise, and the rule calls the curve a maximum at -0.375. Only the deposited averages could be used.'''),
('''a local maximum at -0.025 cycles, and in all five subjects, at times
from -0.32 to 0.18. Only''','''a local maximum at -0.025 cycles, in every version. All five
subjects are maxima by the rule, and four once the zero-filled end of the averages is left out (IRIS 010 is then a minimum). Only'''),
])
sub('build.py',[('- The venogram and the Freesurfer','- In three of the five resting-state averages missing samples at the end are stored as 0 (`finding-resting-zero-filled`).\n- The venogram and the Freesurfer')])
sub(T+'/rec/attempt.py',[
('three of five subjects are minima. The right insula, which the code plots, gives a minimum at -0.115.','three of five subjects are minima. The right insula, which the code plots, gives a minimum at -0.115. Leaving out the zero-filled end of the averages (from 1.245 cycles) changes nothing. Over -0.5 to 0.5 cycle alone the steepest slope is a rise (0.0345 against 0.0307), and the rule calls the curve a maximum at -0.375, so the type of extremum rests on a small margin.'),
('and so is each of the five subjects, at -0.32 to 0.18.','and so it is without the zero-filled end of the averages and over -0.5 to 0.5 cycle alone. Each of the five subjects is a maximum by the rule, and four of five without the zero-filled end, where IRIS010 is a minimum.'),
('slightly too long (1%)','about 6% too long'),
('f("data_missing","data","The MR venogram','f("metadata_insufficient","data","In three of the five resting-state averages (avgGatedSignalNormalizedPercentage) missing samples at the end of the time axis are stored as 0 and not as missing, and nothing says so. In IRIS009 up to 96% of brain voxels are exactly 0 at one time from 1.245 cycles on, in IRIS029 up to 73% from 1.255 and in IRIS010 up to 21% from 1.395. Curves drop to 0 there, which makes false slopes; the sign of the ventricle curve of IRIS010 changes when they are left out.","finding-resting-zero-filled","minor",V),\nf("data_missing","data","The MR venogram'),
])
E
sed -i 's/runtime_minutes: 5/runtime_minutes: 6/' entries/hermes-2022/entry.yaml
P="$TMPDIR/dev/bin/python -B"; $P build.py && $P readme.py && python3 -B $TMPDIR/rec/attempt.py
cd  rm -rf entries/hermes-2022/__pycache__; grep -c "400 MB each" entries/hermes-2022/README.md
python tools/entry.py all entries/hermes-2022 2>&1 | tail -4; date -u
```

```
154 {'not_reproduced': 1, 'reproduced': 32, 'partially_reproduced': 6, 'blocked': 2}
41 19
1
Installed kernelspec registry-hermes-2022 in executed/hermes-2022/.venv/share/jupyter/kernels/registry-hermes-2022
0 error(s)
pass  reproduce_hermes_2022.ipynb  (317 s)
Fri Jan  1 13:02:10 UTC 2027
```

**Agent calls Bash**

```bash
cd  python tools/entry.py handover entries/hermes-2022; ls executed/hermes-2022/handover; python tools/entry.py check entries/hermes-2022; python3 tools/claims_check.py --help 2>&1 | head -5
$TMPDIR/dev/bin/python - <<'E'
import nbformat,re
nb=nbformat.read('executed/hermes-2022/reproduce_hermes_2022.ipynb',4);t=0
for c in nb.cells:
    if c.cell_type=='code':
        tg=c.metadata.get('tags',[])
        for o in c.outputs:
            if o.output_type=='error' or o.get('name')=='stderr': print('!!',tg)
            if o.output_type=='stream' and any(k in str(tg) for k in('zero-filled','fig9a','fig9b','figure-files')): print(tg,o.text)
tags={x for c in nb.cells for x in c.metadata.get('tags',[])}
import yaml
r=yaml.safe_load(open('attempts/hermes-2022-01.yaml'))
print([x['output'] for x in r['outcomes']+r['findings'] if x.get('output') and x['output'] not in tags])
import glob
h=glob.glob('executed/hermes-2022/handover/*.ipynb')
s=open(h[0]).read();print('Result leaks',s.count('**Result'),s.count('## Summary'))
E
rm -rf entries/hermes-2022/__pycache__; git status --short | grep -v "^?? \.\|scripts"; git diff --stat; wc -c entries/hermes-2022/*; grep -n "—\| rather " attempts/hermes-2022-01.yaml entries/hermes-2022/*.md entries/hermes-2022/*.py entries/hermes-2022/*.ipynb | head
```

```
wrote executed/hermes-2022/handover
brainbeat.py
hermes-2022.yaml
reproduce_hermes_2022.ipynb
0 error(s)
Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
['claim:fig9a-resting-insula-minimum'] Left insula (text), median             mean curve: local minimum at -0.145 cycles (steepest fall -0.0384, rise 0.0345); subjects: + -0.47 - -0.15 - -0.16 + -0.26 - 0.06
Right insula (code of bb09), median    mean curve: local minimum at -0.115 cycles (steepest fall -0.0451, rise 0.0451); subjects: + 0.30 - -0.07 + 0.40 + 0.02 + -0.46
Left insula, mean over voxels          mean curve: local minimum at -0.115 cycles (steepest fall -0.0363, rise 0.0350); subjects: - -0.16 - -0.11 + -0.34 - 0.27 - 0.06
Left insula, before the zeros          mean curve: local minimum at -0.145 cycles (steepest fall -0.0384, rise 0.0345); subjects: + -0.47 - -0.15 - -0.16 + -0.26 - 0.06
Left insula, -0.5 to 0.5 cycle alone   mean curve: local maximum at -0.375 cycles (steepest fall -0.0307, rise 0.0345); subjects: + -0.47 - -0.15 - -0.16 - 0.25 - 0.06
(- minimum, + maximum and its time in each subject)

['claim:fig9b-resting-ventricle-maximum'] Lateral ventricles, median             mean curve: local maximum at -0.025 cycles (steepest fall -0.0339, rise 0.0383); subjects: + -0.03 + 0.18 + -0.32 + -0.12 + 0.12
Lateral ventricles, mean over voxels   mean curve: local maximum at -0.035 cycles (steepest fall -0.0473, rise 0.0498); subjects: + -0.04 + 0.18 + -0.33 - -0.41 + 0.15
Lateral ventricles, before the zeros   mean curve: local maximum at -0.025 cycles (steepest fall -0.0339, rise 0.0383); subjects: + -0.03 - -0.40 + -0.32 + -0.12 + 0.12
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'E'
def sub(f,a,b):
    s=open(f).read();assert s.count(a)==1,a;open(f,'w').write(s.replace(a,b))
sub('results.py','is a local maximum at -0.025 cycles, in every version. All five','is a local maximum in every version, at -0.025 cycles in the main one. All five')
sub('build.py','and the gaps between them are about half of the 20% of a heartbeat it states, or less.','and the gaps between region medians are 3 to 12% of a heartbeat where it states about 20%.')
E
P="$TMPDIR/dev/bin/python -B"; $P build.py
cd  rm -rf entries/hermes-2022/__pycache__
python tools/entry.py all entries/hermes-2022 2>&1 | tail -2; python tools/entry.py handover entries/hermes-2022; python tools/entry.py check entries/hermes-2022; rm -rf entries/hermes-2022/__pycache__
cat > $TMPDIR/nb/fin.py <<'E'
import json,re,base64,glob,sys
nb=json.load(open('executed/hermes-2022/reproduce_hermes_2022.ipynb'))
tags={x for c in nb['cells'] for x in c['metadata'].get('tags',[])}
r=open('attempts/hermes-2022-01.yaml').read()
print('missing tags',[x for x in re.findall(r'output: (\S+)',r) if x not in tags],'errors',[1 for c in nb['cells'] for o in c.get('outputs',[]) if o['output_type']=='error' or o.get('name')=='stderr'])
h=open('executed/hermes-2022/handover/reproduce_hermes_2022.ipynb').read();print('leaks',h.count('**Result'),h.count('## Summary'))
for c in nb['cells']:
    if 'finding-resting-zero-filled' in c['metadata'].get('tags',[]):
        for o in c['outputs']:
            if 'image/png' in o.get('data',{}): open(sys.argv[1],'wb').write(base64.b64decode(o['data']['image/png']))
E
python3 $TMPDIR/nb/fin.py $TMPDIR/nb/zf.png; git status --short | grep -v "^?? \.\|scripts"; git diff --stat; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/zf.png"
}
```

```
154 {'partially_reproduced': 6, 'blocked': 2, 'reproduced': 32, 'not_reproduced': 1}
0 error(s)
pass  reproduce_hermes_2022.ipynb  (319 s)
wrote executed/hermes-2022/handover
0 error(s)
missing tags [] errors []
leaks 0 0
?? attempts/hermes-2022-01.yaml
?? entries/hermes-2022/
Fri Jan  1 13:09:20 UTC 2027
```

Result: no output.

**Agent**

The attempt on hermes-2022 is finished and handed over. Of 41 claims, 32 are reproduced, 6 partially reproduced, 1 not reproduced and 2 blocked. The entry checks report 0 errors, the last clean run passed in 319 s, and I looked at every plot. I did not commit, push or verify my own work.

## 1. Outcomes

An asterisk marks an outcome that rests on an assumption.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig2a-reliable-voxels | reproduced | 6 of 6 scans; 4213 to 9389 reliable voxels, 0 to 55 by chance over five seeds |
| fig2bc-sinus-minimum | reproduced | R2 98.8 and 94.8; minima at 0.05 s |
| fig2de-csf-maximum | partially | the rule calls the ventricle voxel a minimum, though its highest point is at 0 s |
| fig2fgh-arteries-early-minimum | reproduced | 0.10 to 0.20 s before the sinus minimum |
| fig2i-distant-gray-matter-small | reproduced | R2 0; amplitude 0.55% against at least 2.21% |
| fig2j-group-reliability-map | reproduced | all four structures |
| fig3d-anterior-cingulate-minimum | reproduced | -0.106 cycles |
| fig3d-sagittal-sinus-minimum | reproduced | 0.051 cycles |
| fig3d-ventricle-maximum | partially* | maximum at -0.106; the type changes with filter and axis |
| fig3d-shapes-consistent | partially | 15 of 18 curves |
| fig3d-opposite-carotid-flow | blocked, data_missing | flow curve values are not public |
| fig4d-decrease-with-distance | reproduced | all three arteries |
| fig4d-decrease-across-subjects | reproduced | 6 of 6 scans per artery |
| fig4d-one-low-subject | reproduced | subject 2 |
| fig4c-early-minima-three-arteries | reproduced | -0.106 to -0.122 cycles |
| fig5a-components-consistent | partially* | 95.7% with two components per subject, 67.4% with three |
| fig5b-two-components-variance | reproduced | lowest 69.3% |
| fig5d-model-beats-retest | reproduced | 45.1 to 83.1% |
| fig6a-arterial-minima-earlier | reproduced* | arteries before zero, sinus after |
| fig6a-artery-vein-separation | partially | 4.6 to 12.3% of a cycle; paper about 20% |
| fig6b-ventricle-maxima-earlier | reproduced* | ventricles before zero, subarachnoid after |
| fig6b-csf-separation | not reproduced | 3.1 and 9.97%; the limit for partial is 10% |
| fig7ab-individual-minima | reproduced | 5 of 5 subjects |
| fig7c-arteries-200ms-earlier | partially | 192 and 129 ms |
| fig8-individual-maxima | reproduced | 5 of 5 subjects |
| fig8-individual-differences | reproduced* | overlap 0.140 early, 0.052 late |
| suppfig4b-two-weight-groups | reproduced | 57 to 88% of voxels in the two groups |
| suppfig4b-heart-rates | reproduced | within 0.4 beats per minute |
| fig9a-resting-insula-minimum | reproduced | -0.145 cycles, by a small margin |
| fig9b-resting-ventricle-maximum | reproduced | -0.025 cycles |
| fig9d-resting-decrease-with-distance | reproduced | 5 of 5 subjects per artery |
| fig9-resting-noisier | blocked, data_missing | needs the raw resting-state series |
| fig9-sms-larger-modulation | reproduced | reverses for two regions if both scans use the same statistic |
| signal-equation-t1-sensitivity | reproduced* | reverses for blood and CSF if the change is absolute |
| waveform-not-sinusoidal | reproduced | fall 2.4 times steeper than rise |
| suppfig1-fewer-false-peaks | reproduced | 23 short intervals against 0 |
| suppfig2-ecg-ppg-delay | reproduced* | 0.1580 and 0.2009 s, with the code's filter |
| suppfig3-heart-rate-variability | reproduced | all six within 10% |
| suppfig5a-fewer-reliable-voxels | reproduced | 0.438, 0.745, 0.905 |
| suppfig5c-spatial-pattern-correlation | reproduced | all five values |
| suppfig6-respiration-stable | reproduced* | halves within 17%; spread 0.10 to 0.21 |

## 2. Findings and questions

**Dataset (no critical findings)**
- **Major:** the raw resting-state series and their pulse recordings are missing.
- **Minor:**
  - Three of the five resting-state averages store missing samples at the end as 0.
  - The venogram, Freesurfer volumes and SPM tissue maps are missing.
  - Three figure files hold another panel's picture.
  - There are small metadata errors, such as the ECG column being named "ppg".
  - Subject 5's second run is not reversed, although the README says it is.

**Paper and code**
- **Settings:** the published results used an order-10 pulse filter and three components per subject. The text says third order and two. With the code's settings I match the deposited R2 maps to rounding in all ten scans.
- **Time axis:** the code's heartbeat axis is off by up to 0.065 cycle when a heartbeat lasts longer than 1 s.
- **Smaller mismatches:** Figure 9a's code plots the right insula where the text says left, and the SMS and resting-state code use different region statistics. Two small inconsistencies in the paper are also recorded.

**Assumptions**
- The 70% limit for consistent components, and the limits for stable breathing.
- Time zero as on the code's axis.
- The comparison set for Figure 8.
- Sensitivity taken relative to the signal.
- The code's filter for the ECG delay.
- "Partial" for the ventricle maximum, where the readings disagree.

**Questions for the authors:** six are in the record:
- how the resting-state averages were made
- the carotid curve's values and placement
- which voxels give the 20% and 200 ms gaps
- time zero and the minimum/maximum rule
- the tissue values and the definition of sensitivity
- the measures behind "consistent", "variable" and "stable"

**Questions for a reader:** none. I found no misreading of the paper in the claims file.

## 3. Protocol problems

1. The protocol says to pin the version the paper cites (1.0.0), but the prompt allowed a choice. I pinned 1.0.1: the recordings are identical, and only it has the deformation fields the group maps need.
2. The Methods and the code disagree on the filter. I used the Methods' filter as the main analysis and ran both. For the ECG delay I adopted the code's filter, as an assumption.
3. Some criteria accept any matching reading, while others need all readings to agree. I followed each criterion's own wording.
4. fig2de and fig3d-ventricle have no rule for a partial result. I used "partially reproduced" where the effect was present in part, and said so.
5. Nothing covers a two-reading criterion when only one reading can be run (fig9-resting-noisier). I blocked it and showed the other reading.
6. The criteria don't say how to place group regions in MNI space. I used a majority of the six segmentations and showed other cut-offs.
7. The criteria use the code's flawed heartbeat axis. I kept it and showed the true axis beside it.
8. The protocol asks for streaming, but each 400 MB scan is decompressed whole in memory. I ran three at a time, which fit.

## 4. Runtime and failures

- **Time:** the author run took about one hour (12:08 to 13:09 UTC). Nothing was blocked for time.
- **Notebook:** about 5.3 minutes, mostly downloads. Three full clean runs all passed; I repeated it after finding the zero-filled averages and again to correct one sentence.
- **Failures:** only in development, such as a missing Python package and formatting errors in my record script. All are fixed.

The record is `attempts/hermes-2022-01.yaml`, the entry is in `entries/hermes-2022/`, and the verifier's files are in `executed/hermes-2022/handover/`.

## End of run

86 turns, 49 minutes, $9.94 at API prices, result: success.
