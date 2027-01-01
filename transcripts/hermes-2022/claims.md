# hermes-2022 · claims · run 53129461154

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Grep**

```json
{
 "pattern": "^#+ ",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
402:### 3. Write the entry
536:### 4. Lock, check and run
556:### 5. Record the attempt
695:### 6. Hand over for verification
733:## Repeat attempts
799:## Local and remote datasets
822:## Verifier
826:### Round 1: without the author's conclusions
851:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 400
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
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls -la claims/hermes-2022.yaml; cat tools/claims_check.py | head -80; ls datasets 2>/dev/null | grep -i 4213; grep -rl ds004213 --include=* . 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 24000 paper/10.1002-hbm.26128.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/10.1002-hbm.26128.txt | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +48001 paper/10.1002-hbm.26128.txt; cat papers/datasets/hermes-2022.yaml papers/match/openneuro-ds004213.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1002-hbm.26128.supp-HBM-44-280-s001.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods and supplement are all here. Next is the paper's code.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p bb && git clone -q https://github.com/vistalab/BrainBeat bb/repo; cd bb/repo && git log -3 --format='%H %ad %s' && git log --format='%h %ad %s' --until=2023-03-01 -3 && git ls-files | grep -v -E '\.(png|nii|gz|mat|jpg)$' | head -150 && wc -l $(git ls-files | grep '\.m$') | tail -1; cat README*
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json | head -200; which pdftotext; python -c "import fitz" ; python -c "import pypdf"
```

```
7de86c289332d1e0dcd14df138befe0d20b5745e Mon Sep 9 16:06:03 2024 -0700 Update README.md
ac274666120bf2cdc8b4bbe5b0073b9c2fc8d6e8 Mon Sep 9 16:05:28 2024 -0700 Update README.md
40e990efdff6ef25ec2e18bdae1090e0a7243e8f Mon Sep 9 16:04:53 2024 -0700 Update README.md
e5738f6 Mon Oct 31 12:09:01 2022 -0500 added code to make the GIF to tweet
7c19a9f Sun Oct 30 21:32:27 2022 -0500 update readme with doi to paper
fb6b87a Mon Oct 10 13:23:35 2022 -0500 Update README.md
.gitignore
LICENSE
README.md
bbPath.m
bbeat/bbCod2physio.m
bbeat/bbCoreg.m
bbeat/bbCorrelate2physio.m
bbeat/bbGet.m
bbeat/bbGetVoxelTimeseries.m
bbeat/bbResponse2physio.m
bbeat/bbResponse2physioME_s0t2s.m
bbeat/bbResponse2physioME_te1te2.m
external/acf.m
external/acf_license.txt
[... 143 more lines not kept]
```

```
Exit code 1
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
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb/repo; git log --format='%h %ad %s' e5738f6..HEAD -- '*.m'; cat main_createFigures.m bbeat/bbResponse2physio.m bbeat/bbCorrelate2physio.m external/calccod.m
```

```
% This script generates figures from the manuscript titled:
%
%%%%% Measuring brain beats: cardiac-aligned fast fMRI signals %%%%%
% Dora Hermes, Hua Wu, Adam Kerr, Brian Wandell
%

%% Check whether required paths are added

% check for SPM
try spm('Defaults','fmri')
catch ME
    switch ME.identifier
        case 'MATLAB:UndefinedFunction'
            warning('Add SPM12 to path (DO NOT USE genpath)');
    end
end

if ~exist('vistaRootPath.m','file')
    warning('Add vistasoft to Matlab path');
end
[... 342 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb/repo; cat physio/physioGet.m scripts/bb01_ResponseFunction_BIDS.m scripts/bb02_OverlayR2MNI_Fig2J.m scripts/bb03_CheckSignalSign_Fig3BC.m bbeat/bb_subs.m legacy/bb_subs.m roi_labeling/bb_subs_rois.m
```

```
Exit code 1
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
[... 249 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb/repo; cat scripts/bb03_DKTatlasRender_Fig3D_Fig4.m roi_labeling/dkt_areas.tsv scripts/bb04_SVD.m
```

```
<persisted-output>
Output too large (31.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3fcb02f3-4a88-497d-be2f-197175123de0/tool-results/bc057swo9.txt

Preview (first 2KB):
% This script generates Figures 3D and 4 from the manuscript titled:
%
%%%%% Measuring brain beats: cardiac-aligned fast fMRI signals %%%%%
% Dora Hermes, Hua Wu, Adam Kerr, Brian Wandell
%

clear all
close all

%% Data directory 

[~,dDir] = bbPath;

%% Get the average responses across subjects

sub_labels = {'1','2','3','4','5','1'}; 
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb/repo; cat scripts/bb05_SVD_AllSubs_Fig5_SuppFig4.m scripts/bb06_SVDTimeWidthAmp.m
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
[... 596 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb/repo; cat scripts/bb07_peaktimeMNI_Fig6.m scripts/bb08_peaktimeSubs_Fig7_Fig8.m scripts/bb01_ResponseFunction_halfdata_SuppFigS5.m
```

```
<persisted-output>
Output too large (31KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3fcb02f3-4a88-497d-be2f-197175123de0/tool-results/bbdi1f1lz.txt

Preview (first 2KB):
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

[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb/repo; cat scripts/bb09_restingStatefMRI_Fig9.m scripts/bb11_plotECGandHRV_SuppFig2_3.m scripts/preprocessing/bb00_CreateROIs.m scripts/bb02_OverlayR2Anat_Fig2.m
```

```
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3fcb02f3-4a88-497d-be2f-197175123de0/tool-results/bkd4p1y46.txt

Preview (first 2KB):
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

[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb/repo; cat scripts/bb01_ResponseFunction_BIDS.m; sed -n '/physioPeaks(data/,$p' physio/physioGet.m | head -60; grep -n "epoch\|interval\|butter" -r physio | head -40
```

```
clear all
close all

%% Data directory 

[~,dDir] = bbPath;

%% Preprocess the data: PPG time series and correlation

sub_labels = {'1','2','3','4','5','1'}; 
ses_labels = {'1','1','1','1','1','2'}; 
acq_labels = {'4mmFA48','4mmFA48','4mmFA48','4mmFA48','4mmFA48','4mmFA48'};
run_nrs = {1,1,[1 2],[1 2],[1 2],[1 2]};

for ss = 1%:length(sub_labels) % subjects/ses/acq
    sub_label = sub_labels{ss};
    ses_label = ses_labels{ss};
    acq_label = acq_labels{ss};
    
    for rr = 1%:length(run_nrs{ss}) % runs
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb/repo; sed -n '48,400p' scripts/bb03_DKTatlasRender_Fig3D_Fig4.m | grep -v '^ *print\|^ *set(g' | head -c 22000
```

```
ppgCurve    = physioGet(physio,'ppg ppgcurve');
    ppgCurveT   = physioGet(physio,'ppg ppgtcurve');
    srate       = 1/bbGet(ni,'tr');

    save_name_base = fullfile(dDir,'derivatives','brainbeat',['sub-' sub_label],['ses-' ses_label],...
        ['sub-' sub_label '_ses-' ses_label '_task-rest_acq-' acq_label '_run-' int2str(run_nr)]);

    ppgResp = niftiRead([save_name_base '_PPGtrigResponse.nii.gz']); % ppg triggered time series
    ppgT = load([save_name_base '_PPGtrigResponseT.mat'],'t');

    %%%% Scale the time-series matrix by the reliability
    % Get odd/even COD (made with bbCod/Correlate2physio):
    ppgR = niftiRead([save_name_base '_codPPG.nii.gz']); % COD between even and odd heartbeats
    
    % load segmentation
    niSegm = niftiRead([save_name_base '_r_DKTatlas_aseg.nii.gz']);
    % matrix to vector
    segmVect = reshape(niSegm.data,[size(niSegm.data,1) * size(niSegm.data,2) * size(niSegm.data,3)],1);

    % also get the Venogram segmentation from niSegm2
[... 284 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb/repo; cat scripts/bb04_SVD.m | head -c 16000; cat roi_labeling/dkt_areas_surface.tsv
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
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb/repo; sed -n '50,400p' scripts/bb07_peaktimeMNI_Fig6.m | head -c 14000; echo; echo =========; cat scripts/bb01_ResponseFunction_halfdata_SuppFigS5.m | head -c 12000
```

```
fwhm_NameSave = fullfile(dDir,'derivatives','brainbeat',['sub-' sub_label],['ses-' ses_label],...
        ['sub-' sub_label '_ses-' ses_label '_task-rest_acq-' acq_label '_run-' int2str(run_nr) '_space-T1w_model_FWHM.nii']);
    
    flags.preserve  = 0;
    flags.bb        = [-90 -120 -60; 90 96 130];
    flags.vox       = [1 1 1]; % here is the voxel size
    flags.interp    = 0; % 0: nearest neighbor, 4: 4th degree b spline
    flags.wrap      = [0 0 0];
    flags.prefix    = 'w';
    
    % normalize the image with PC1 weights
    job.subj.vol{1} = niAnatomy;
    job.subj.resample{1} = pc1_NameSave;
    job.woptions = flags;
    spm_run_norm(job);
    
    % normalize the image with PC2 weights
    job.subj.vol{1} = niAnatomy;
    job.subj.resample{1} = pc2_NameSave;
    job.woptions = flags;
[... 467 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb/repo; sed -n '58,300p' scripts/bb09_restingStatefMRI_Fig9.m | head -c 9000; echo ======; cat scripts/bb11_plotECGandHRV_SuppFig2_3.m | head -c 11000
```

```
% devide by 1000 and subtract a second to match SMS plots
t_match = t_hr/1000-1;

n_subs = size(avResp_all,3);

figure('Position',[0 0 150 280])

subplot(2,1,1),hold on
this_area = 62; % insula
% title(roiNames{this_area});
up_ci = mean(avResp_all(:,this_area,:),3) + 2*std(avResp_all(:,this_area,:),[],3)/sqrt(n_subs);
low_ci = mean(avResp_all(:,this_area,:),3) - 2*std(avResp_all(:,this_area,:),[],3)/sqrt(n_subs);
fill([t_match t_match(end:-1:1)],[up_ci; low_ci(end:-1:1)],[0 0 0],'EdgeColor',[0 0 0])
plot(t_match,squeeze(avResp_all(:,this_area,:)),'Color',[.5 .5 .5],'LineWidth',1)
xlim([-0.5 1.5])

subplot(2,1,2),hold on
% title('Lateral ventricles')
thisSignal = (squeeze(avResp_all(:,74,:))+squeeze(avResp_all(:,89,:)))/2;
up_ci = mean(thisSignal,2) + 2*std(thisSignal,[],2)/sqrt(n_subs);
[... 339 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb/repo; cat scripts/preprocessing/bb00_CreateROIs.m | head -c 9000; echo =====; cat scripts/bb03_CheckSignalSign_Fig3BC.m | head -90; echo =====; cat scripts/bb02_OverlayR2MNI_Fig2J.m | head -c 6000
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
[... 490 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb/repo; cat scripts/bb02_OverlayR2Anat_Fig2.m | head -c 14000; echo =====;  cat scripts/bb08_peaktimeSubs_Fig7_Fig8.m | head -c 12000
```

```
% code to make Figure 2

clear all
close all

%% Data directory 

[~,dDir] = bbPath;

%%
%% Overlay anat and reliability (COD)
%%

sub_labels = {'1'}; 
ses_labels = {'1'}; 
acq_labels = {'4mmFA48'};
run_nrs = {[1]};

ss = 1;%:length(sub_labels) % subjects/ses/acq
rr = 1;% run_nr
[... 389 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb/repo; cat scripts/bb12_plotRespiration_SuppFig6.m scripts/bb10_PPGpeaksGE_SuppFig1.m | head -c 9000; cat scripts/preprocessing/bb00_Coreg.m | head -90
```

```
%
% This script makes Supplemental Figure 6 from:
%
%%%%% Measuring brain beats: cardiac-aligned fast fMRI signals %%%%%
% Dora Hermes, Hua Wu, Adam Kerr, Brian Wandell
%
%

clear all
close all

%% Data directory 

[~,dDir] = bbPath;

%% Load respiratory data

all_phys = [];

sub_labels = {'1','2','3','4','5','1'}; 
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb/repo; cat bbeat/bbCod2physio.m roi_labeling/bb_subs_rois.m; sed -n '/give veins labels/,$p' scripts/preprocessing/bb00_CreateROIs.m | head -60; sed -n '1p;2p;62,64p;74,77p;88,92p' roi_labeling/dkt_areas.tsv; grep -n -A25 "'timing'" bbeat/bbGet.m; grep -n "start\|rawdata" physio/physioCreate.m | head -20; sed -n '/^function \[onsets,band_sig/,$p' physio/physioGet.m; cat bbeat/bbGetVoxelTimeseries.m | tail -25; grep -n "signif\|ttest\|anova\|ranksum\|signrank\|corr(" -r scripts
```

```
function [out_r_map] = bbCod2physio(ni_odd,ni_even,slices)
%
% Function calculates coefficient of determination between PPG triggered
% signal for even and odd heartbeats.
%
% [out_r_map] = bbCod2physio(ni)
%
% required input:
% ni: a nifti structure loaded by niftiRead
%
% optional input:
% slices: slices for which to calculate response function, defaults = do
%           all slices
% 
% output:
% out_r_map: voxels X voxels X slices maps with 'correlation' to hearbeat
%
% Wandell Copyright Vistasoft Team, 2013
% Written by Dora Hermes 2014

[... 300 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '200,420p' schemas/claims.schema.json; sed -n '80,200p' tools/claims_check.py; grep -L '^dataset:' claims/*.yaml | head -3; head -70 claims/aksenov-2026.yaml
```

```
"then": {
              "required": [
                "where"
              ]
            }
          }
        ]
      }
    },
    "checks": {
      "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "date",
          "kind",
          "ready"
        ],
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bb/repo; grep -rniE "hornak|enzmann|wagshul|carotid|T2s|ernst" --include=*.m . | head -20; git ls-files | grep -iE "\.(mat|xlsx|csv)$"; cat legacy/development_scripts/testing_FAdifference.m legacy/development_scripts/bb14_compareFlipAngles.m | head -120; sed -n 85,112p physio/physioCreate.m; sed -n 145,175p bbeat/bbGet.m
```

```
./scripts/bb01_ResponseFunction_halfdata_SuppFigS5.m:39:            ['sub-' sub_label '_ses-' ses_label '_acq-' acq_label '_run-' int2str(run_nr) '_bold.nii.gz']);
./scripts/bb01_ResponseFunction_halfdata_SuppFigS5.m:46:        save_name_base = ['sub-' sub_label '_ses-' ses_label '_acq-' acq_label '_run-' int2str(run_nr)];
./scripts/bb01_ResponseFunction_halfdata_SuppFigS5.m:61:            disp(['subset ' int2str(kk)])
./scripts/bb01_ResponseFunction_halfdata_SuppFigS5.m:108:        ['sub-' sub_label '_ses-' ses_label '_task-rest_acq-' acq_label '_run-' int2str(run_nr)]);
./scripts/bb01_ResponseFunction_halfdata_SuppFigS5.m:167:    ['sub-' sub_label '_ses-' ses_label '_task-rest_acq-' acq_label '_run-' int2str(run_nr)]);
./scripts/bb01_ResponseFunction_halfdata_SuppFigS5.m:188:        title(['slice ' int2str(kk) ', R^2>' num2str(cod_th,3) ' #scans ' int2str(scans_in_subsets(index_subset))])
./scripts/bb01_ResponseFunction_halfdata_SuppFigS5.m:190:        % print('-painters','-r300','-dpng',fullfile(dDir,'derivatives','brainbeat','group',['testLessData_sub-' int2str(ss) '_nscans-' int2str(scans_in_subsets(index_subset))]))
./scripts/bb01_ResponseFunction_halfdata_SuppFigS5.m:215:        ['sub-' sub_label '_ses-' ses_label '_task-rest_acq-' acq_label '_run-' int2str(run_nr)]);
./scripts/bb01_ResponseFunction_halfdata_SuppFigS5.m:225:        ['sub-' sub_label '_ses-' ses_label '_task-rest_acq-' acq_label '_run-' int2str(run_nr)]);
./scripts/preprocessing/bb00_Coreg.m:34:            ['sub-' sub_label '_ses-' ses_label '_task-rest_acq-' acq_label '_run-' int2str(run_nr) '_bold.nii.gz']);
./scripts/preprocessing/bb00_Coreg.m:40:        save_name_base = ['sub-' sub_label '_ses-' ses_label '_task-rest_acq-' acq_label '_run-' int2str(run_nr)];
./scripts/preprocessing/bb00_Coreg.m:87:    ['sub-' sub_label '_ses-' ses_label '_task-rest_acq-' acq_label '_run-' int2str(run_nr) '_bold.nii.gz']);
./scripts/preprocessing/bb00_Coreg.m:93:save_name_base = ['sub-' sub_label '_ses-' se
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn "claims_check" .github tools docs | grep -v "^tools/claims_check.py" | head; grep -ln "supp.*pdf\|supplement.*PDF" claims/*.yaml | head -5; grep -h -i "supplement" claims/*.yaml | grep -i "checker\|transcri\|text layer" | head -12
```

```
tools/entry.py:255:    claims_by_target, labels_used, kinds_by_target, claims_checked = {}, {}, {}, {}
tools/entry.py:260:        claims_checked[claims_target(data)] = max((str(c.get("date") or "") for c in data.get("checks") or []),
tools/entry.py:322:        reread = str(attempt.get("date") or "") < (lookup(claims_checked, attempt) or "")
docs/pilot-notes/agarwal-2018-01.md:51:failed on a second image layout, both fixed, and `tools/claims_check.py`
docs/pilot-notes/bardsley-2018-01.md:100:`claims_check.py` reports seven p-values as not found that the claims file's
docs/pilot-notes/cserpan-2021-01.md:57:NCBI, and `tools/claims_check.py` printed only its usage text in the author's
docs/agents/claims-check.md:5:1. Run `python tools/claims_check.py {claims} paper/<text>.txt`: it validates the file and checks every quote word for word and every recorded p-value and interval against the text.
docs/agents/claims.md:7:Write the claims file as steps 1 to 4 of the Reader section say. Every part of every criterion's method comes from the paper or its code, cited; a detail none of them fixes is named as open, with the readings the paper allows. Check every quote with `python tools/claims_check.py {claims} paper/<text>.txt` and fix the quote, never the checker. Do not commit or push: the workflow commits your changes. Only `{claims}` is kept.
docs/agents/answer.md:5:For each question not yet answered: check the claim against the paper and decide whether the claims file misreads it. Where it does, amend the claim (its statement, source, quote, expected values or criterion, as the paper shows), and say in the question's `answer` what changed and why, quoting the passage briefly. Where it does not, leave the claim as it is and say in `answer` why it stands. A question that only asks for a method detail the claims file lacks is not yours to settle: the author takes such details from the paper (Author, step 1.6); say so in `answer` and change nothing. Set `answered: {date}` on each
[... 18 more lines not kept]
```

**Agent**

I've read the paper, supplement and code, so I'm writing the claims file now. Where a finding appears only in the supplement PDF, I'll check its quote against a transcription of the legends.

**Agent calls Bash**

```bash
cat > claims/hermes-2022.yaml <<'EOF'
# Claims for Hermes, Wu, Kerr & Wandell (2022), "Measuring brain beats: Cardiac-aligned fast
# functional magnetic resonance imaging signals", Human Brain Mapping 44:280,
# doi:10.1002/hbm.26128. The paper's data are in OpenNeuro ds004213 (the paper cites v1.0.0).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC9783469, JATS flattened to
# paper/10.1002-hbm.26128.txt), main text, Methods and figure legends, and the supplement
# (Appendix S1, PDF, Supplemental Figures 1 to 6 with legends, figures seen). Movies S1 and S2
# were not supplied; they show the responses of Figures 7 and 8 and no claim rests on them. No
# PDF of the main text was supplied, so main Figures 1 to 9 were not seen and no value is read
# from them. Quotes from the supplement are not in the main text file; the checker finds them
# when given a transcription of the supplement's legends.
#
# Code read: github.com/vistalab/BrainBeat, commit 7de86c289332d1e0dcd14df138befe0d20b5745e
# (2024-09-09), linked in the Data Availability Statement. No .m file changed after commit e5738f6
# (2022-10-31). It is MATLAB and needs vistasoft, SPM12 and bids-matlab. It has the scripts for
# every figure, and starts from intermediate files under derivatives/ (coregistration matrices,
# segmentations, SPM deformation fields). It lacks the processing of the resting-state scans
# before the averaged cardiac response (bb09 loads a finished average), the carotid flow curve of
# Figure 3d, and the signal equation calculation.
#
# Data the paper used.
#   SMS data. Five healthy subjects (24 to 63 years, two male), one (subject 1) scanned twice
#   three years apart, so six datasets (sub-1 to sub-5 ses-1, and sub-1 ses-2, in the code). 3 T
#   GE MR750. Gradient echo EPI, multiband 8, 4 mm isotropic, 40 slices, flip angle 48, TR 250 ms,
#   TE 11.6 ms, 878 volumes, 220 s, slice time 50 ms. The code uses acquisition label 4mmFA48,
#   run 1, for every main figure; subjects 3, 4, 5 and subject 1 session 2 have a run 2, used only
#   for Supplemental Figure 5C. PPG (finger pulse oximeter) and a breathing belt in all scans; ECG
#   used for subject 4 session 1 and subject 1 session 2. T1-weighted image (1 mm), MR venogram
#   (0.43 x 0.43 x 2 mm), Freesurfer segmentation, SPM12 normalization to MNI152.
#   Resting-state data. Five other subjects (30 to 60 years, three male) from Hack et al. (2021),
#   multislice EPI, 3 mm isotropic, 45 slices, flip angle 77, TR 2 s, TE 27.5 ms, 240 volumes,
#   480 s, slice time 44.4 ms, with PPG. In the code these are sub-IRIS009, 010, 021, 029 and 032,
#   read from derivatives/rs_fmri.
#
# Common method, used by the criteria below under these names.
#   [PEAKS] Cardiac cycle measurements using PPG, and physio/physioGet.m. PPG low-pass filtered at
#     5 Hz, third-order Butterworth, forward and backward; the heart period is the highest peak of
#     the autocorrelation (lags to 5 s); findpeaks with a minimum distance of 70% of that period.
#     The code picks the filter order with buttord (variant). Physio traces are aligned to the end
#     of the scan, that is the last TR x volumes seconds are kept (physioCreate.m). Mean cycle
#     length is recording duration over number of peaks.
#   [RESPONSE] Calculation of cardiac aligned responses, and bbeat/bbResponse2physio.m. First three
#     volumes dropped, linear trend removed, signal divided by its mean (percent modulation), no
#     slice timing correction; each slice's samples placed at their acquisition time on a 50 ms
#     grid relative to each PPG peak, from -0.5 to 2 s, and averaged over heartbeats, using peaks
#     later than 1.5 s and at least 2 s before the end. Odd and even averages use alternate peaks.
#   [R2] 100 x (1 - sum (even - odd)^2 / sum even^2), relative to zero, over the whole -0.5 to 2 s
#     window; the code sets negative values to 0 (bbCod2physio.m).
#   [CYCLE] The response from -0.5 to 1.5 heartbeat cycles, resampled to 128 points
#     (bb03_DKTatlasRender_Fig3D_Fig4.m, bb04_SVD.m).
#   [SIGN] bb06_SVDTimeWidthAmp.m. A curve is a local minimum when its steepest fall is larger than
#     its steepest rise, and a local maximum otherwise; its time is that of the lowest (or highest)
#     point between -0.5 and 0.5 cycle. The code applies this to the model curves of Figures 6 to
#     8. For the measured curves of Figures 2, 3, 4 and 9 the paper names no rule, so the
#     criteria there apply this one.
#   [REGIONS] bb03 and preprocessing/bb00_CreateROIs.m. Freesurfer DKT labels, and a combined
#     segmentation with gray and white matter and ventricles from Freesurfer, other CSF from SPM12
#     (probability above 0.3), and veins as venogram above 800 within SPM tissue, each taken at the
#     nearest functional voxel. A region's response is the mean over its voxels. Arterial zones
#     (1 nearest, 4 furthest) are the ind_arterial column of dkt_areas_surface.tsv. ACA 1 medial
#     orbitofrontal and rostral anterior cingulate, 2 caudal anterior cingulate, 3 posterior
#     cingulate and superior frontal, 4 isthmus cingulate, paracentral and precuneus. PCA 1
#     parahippocampal, 2 lingual and pericalcarine, 3 cuneus and fusiform, 4 inferior temporal and
#     lateral occipital. MCA 1 insula and transverse temporal, 2 pars opercularis, orbitalis,
#     triangularis and superior temporal, 3 supramarginal, 4 caudal middle frontal, inferior
#     parietal, lateral orbitofrontal, middle temporal, postcentral, precentral, rostral middle
#     frontal and superior parietal. Both hemispheres; a zone is the mean of its areas' curves.
#     The venogram threshold 800 is in the scanner's own units.
#   [MODEL] Statistical modeling of cardiac averaged responses, bb04_SVD.m and
#     bb05_SVD_AllSubs_Fig5_SuppFig4.m. Each voxel's odd and even [CYCLE] response is divided by
#     its largest absolute value and multiplied by its R2 (0 to 1); SVD of the odd responses,
#     each voxel's mean removed (the mean removal is in the code only). Components are resampled to
#     128 points. A second SVD over the other four subjects' components gives two canonical
#     components, fitted by regression without intercept to each voxel's odd response. Session 1 of
#     the five subjects enters the second SVD; subject 1's session 2 is predicted from the
#     components without subject 1. Open between text and code is how many components per subject
#     enter the second SVD. Readings (i) the first two, as Figure 5a and the code's comments say;
#     (ii) the first three, as the code does (it stores y3 in the same array). Claims that use
#     [MODEL] run both.
#   Where a criterion counts datasets, the six SMS datasets are used, as in the code and the legend
#   of Figure 3d ("all six subjects"); the five subjects' first sessions are shown as a variant.
#   Where a criterion names several readings of a method detail, the outcome is the one they all
#   give (protocol, Reader, step 3). The paper reports almost no tests; a criterion that turns a
#   description into a count says so.
schema_version: 2
paper: doi:10.1002/hbm.26128
claims:
- id: fig2a-reliable-voxels
  statement: Within every subject, cardiac aligned fMRI responses are highly reliable (even against odd
    heartbeats, R2 above 50%) in voxels near arteries, veins and CSF spaces, from a single 3.5 min scan.
  source: Abstract; Results, Regions with reliable cardiac aligned responses, paragraph 1; Figure 2a
  quote: Several brain regions have reliable responses at the frequency of the cardiac cycle in an individual
    subject
  criterion: '[PEAKS], [RESPONSE], [R2], threshold 50 (Methods, Calculation of cardiac aligned responses).
    Reproduced when each of the six SMS datasets has voxels with R2 above 50 in the venogram mask, in the
    ventricles or other CSF, and in gray matter of arterial zone 1 [REGIONS]. Partially reproduced when
    this holds for three to five datasets. The number of such voxels and their share of each region are
    reported. The paper gives no count and no chance level; R2 with the PPG peaks shifted at random is a
    useful variant and does not decide the outcome.'
- id: fig2bc-sinus-minimum
  statement: In subject 1, voxels at the sagittal and straight sinus have reliable responses with a local
    minimum at about the time of the PPG peak.
  source: Results, Regions with reliable cardiac aligned responses, paragraph 1; Figure 2b and 2c
  quote: voxels close to the sagittal and straight sinus show reliable responses. In the individual subject,
    these responses show a local minimum around the same time as the peak of the PPG curve
  depends_on:
  - fig2a-reliable-voxels
  criterion: 'Subject 1 session 1, [RESPONSE], the single voxels listed in roi_labeling/bb_subs_rois.m, in
    mm in the T1 space of the functional coregistration, sagittal sinus (-1, -65, -20) and straight
    sinus (-1, -41, -65). Reproduced when both have R2 above 50 and are local minima by [SIGN] at about
    time zero. "Around the same time" is open. Readings (a) within 0.1 s of the peak, as the same
    paragraph sets 0.1 to 0.2 s apart as earlier; (b) within 20% of the cycle, the spread the paper
    calls relatively close in time (Timing of blood and CSF pulsations). If the coordinates cannot be
    placed because the coregistration is not available, the nearest voxel with R2 above 50 in the
    venogram mask on that slice is used and said to be so.'
- id: fig2de-csf-maximum
  statement: In subject 1, voxels in the subarachnoid space and the lateral ventricle have reliable responses
    with a local maximum at about the time of the PPG peak.
  source: Results, Regions with reliable cardiac aligned responses, paragraph 1; Figure 2d and 2e
  quote: voxels near CSF regions such as subarachnoid spaces and the lateral ventricle show reliable responses
    with a local maximum around the same time as the PPG peak
  depends_on:
  - fig2a-reliable-voxels
  criterion: 'As fig2bc-sinus-minimum, for the voxels subarachnoid (-1, -8, 21) and lateral ventricle
    (-1, 43, -22) of bb_subs_rois.m. Reproduced when both have R2 above 50 and are local maxima by
    [SIGN] at about time zero, under the same readings (a) within 0.1 s and (b) within 20% of the cycle.'
- id: fig2fgh-arteries-early-minimum
  statement: In subject 1, voxels close to the posterior cerebral, basilar and anterior cerebral arteries
    have reliable responses with a local minimum 0.1 to 0.2 s before the PPG peak.
  source: Results, Regions with reliable cardiac aligned responses, paragraph 1; Figure 2f to 2h
  quote: voxels close to the PCA, basilar artery, and ACA similarly show reliable responses with a local
    minimum 0.1–0.2 s earlier compared to the PPG peak
  depends_on:
  - fig2a-reliable-voxels
  expected:
  - quantity: time of the local minimum before the PPG peak, lower end of the range over the three voxels
    value: 0.1
    tolerance: 0.01
    unit: s
  - quantity: time of the local minimum before the PPG peak, upper end of the range over the three voxels
    value: 0.2
    tolerance: 0.02
    unit: s
  criterion: 'As fig2bc-sinus-minimum, for the voxels PCA (-1, -50, -49), basilar (-1, 21, -86) and ACA
    (-1, 75, -30) of bb_subs_rois.m. Reproduced when all three have R2 above 50, are local minima by
    [SIGN], and have their minimum 0.09 to 0.22 s before the peak (the reported range widened by 10% of
    each bound). Partially reproduced when all three are minima before the peak and one or more falls
    outside that range. Responses are sampled every 50 ms, so times are on that grid. What the minimum is
    earlier than is open. Readings (a) the PPG peak at time zero, as written; (b) the minimum of the
    sinus voxels. The claim is reproduced under either.'
- id: fig2i-distant-gray-matter-small
  statement: An area of posterior gray matter distant from arteries, veins and CSF spaces does not show a
    large cardiac pulsation.
  source: Results, Regions with reliable cardiac aligned responses, paragraph 1; Figure 2i
  quote: not all brain regions show large cardiac pulsations, such as an area in the posterior gray matter
    that is distant from arteries, veins, and CSF spaces
  depends_on:
  - fig2a-reliable-voxels
  criterion: 'The voxel PosteriorGM (-1, -30, -15) of bb_subs_rois.m, subject 1 session 1. The paper tests
    nothing here. Reproduced when its R2 is below the paper''s threshold of 50 and its amplitude (maximum
    minus minimum between -0.5 and 0.5 cycle, as in Figure 4d''s code) is smaller than that of each of
    the seven voxels of Figure 2b to 2h. Partially reproduced when one of the two holds.'
- id: fig2j-group-reliability-map
  statement: Averaged over subjects in MNI space, reliable responses (mean R2 above 30) are found in the
    sagittal sinus, the ventricles, the anterior cerebral artery and the M1 and M2 segments of the middle
    cerebral artery.
  source: Figure 2j and its legend
  quote: Maps are thresholded and only voxels with an average R 2 > 30 are shown to highlight those areas with
    reliable modulations. The sagittal sinus, ventricles, anterior cerebral artery (ACA), and M1 and M2
    segments of the middle cerebral artery (MCA) are labeled
  depends_on:
  - fig2a-reliable-voxels
  criterion: 'R2 maps normalized to MNI152 with the SPM12 unified segmentation of each T1, nearest
    neighbour, 1 mm, no smoothing, averaged over datasets (Methods; bb02_OverlayR2MNI_Fig2J.m). The code
    averages six datasets; the five subjects are a variant. Reproduced when each of the four structures
    holds voxels with mean R2 above 30. How the structures were located is open (the paper labels them by
    eye). Readings (a) by eye on the MNI brain at the code''s slices (x 1, y 12, z 4 mm); (b) the
    subjects'' own segmentations carried to MNI with the same transform, venogram mask for the sinus,
    lateral ventricles, zone 1 of the ACA and insula for the MCA.'
- id: fig3d-anterior-cingulate-minimum
  statement: The anterior cingulate, near the anterior cerebral artery, has a local minimum before the PPG
    peak.
  source: Results, Regional characterization of the cardiac aligned response shape, paragraph 1; Figure 3c
    and 3d, top
  quote: The anterior cingulate waveform has a local minimum before the time of the PPG peak.
  criterion: '[RESPONSE], [REGIONS], [CYCLE], averaged over the six datasets. Reproduced when the mean curve
    is a local minimum by [SIGN] at a time below zero. Which label is the anterior cingulate is settled by
    the code only (the left caudal anterior cingulate, label 1002); the legend says anterior cingulate.
    Readings (a) that label; (b) caudal and rostral anterior cingulate of both hemispheres. Each dataset''s
    own time is reported.'
- id: fig3d-sagittal-sinus-minimum
  statement: The superior sagittal sinus has a local minimum at about the time of the PPG peak.
  source: Results, Regional characterization of the cardiac aligned response shape, paragraph 1; Figure 3c
    and 3d
  quote: The sagittal sinus waveform has a local minimum at a similar time as the PPG peak.
  criterion: 'As fig3d-anterior-cingulate-minimum, for the venogram mask (Methods, Anatomical MRI, selects
    the superior sagittal sinus by thresholding the venogram; the code keeps every vein voxel above 800
    and the sinus alone is a variant). Reproduced when the mean curve is a local minimum by [SIGN] at
    about time zero. "Similar time" is open. Readings (a) within 0.1 cycle, as 0.1 s at one beat per
    second is the shift the paper calls earlier (Figure 2f to 2h); (b) within 20% of the cycle, the
    spread it calls relatively close in time.'
- id: fig3d-ventricle-maximum
  statement: The lateral ventricles, in contrast with the blood vessels, have a local maximum at the time of
    the PPG peak.
  source: Results, Regional characterization of the cardiac aligned response shape, paragraph 1; Figure 3c
    and 3d
  quote: In contrast with the blood vessels, the lateral ventricles show local maxima at the time of the PPG
    peak.
  criterion: 'As fig3d-anterior-cingulate-minimum, for the mean of the left and right lateral ventricle
    curves (Freesurfer labels 4 and 43, as in bb03). Reproduced when the mean curve is a local maximum by
    [SIGN] at about time zero, under the readings of fig3d-sagittal-sinus-minimum, (a) within 0.1 cycle
    and (b) within 20% of the cycle.'
- id: fig3d-shapes-consistent
  statement: The response shapes of the anterior cingulate, lateral ventricles and sagittal sinus are the
    same across subjects.
  source: Results, Regional characterization of the cardiac aligned response shape, paragraph 1; Figure 3d
  quote: These response shapes are highly robust across the subjects
  depends_on:
  - fig3d-anterior-cingulate-minimum
  - fig3d-sagittal-sinus-minimum
  - fig3d-ventricle-maximum
  criterion: 'The paper shows the curves and reports no measure. Judged on the sign of each dataset''s
    region curve by [SIGN]. Reproduced when all six datasets have a local minimum in the anterior
    cingulate and the sinus and a local maximum in the lateral ventricles (18 of 18 curves); partially
    reproduced for 15 to 17. The count rule is this file''s. The correlation of each dataset''s curve with
    the mean of the others is reported.'
- id: fig3d-opposite-carotid-flow
  statement: The sharp drop in the anterior cingulate response aligns with the sharp systolic rise of
    carotid flow speed known from the literature, so the two waveforms are opposite.
  source: Results, Regional characterization of the cardiac aligned response shape, paragraph 1; Discussion,
    Retrospective cardiac alignment reveals temporal waveforms of the cardiac response, paragraph 2; Figure
    3d, top panel, dashed blue trace
  quote: show a sharp rise in the speed of flow related to systole that aligns with the sharp drop in our
    data
  data: with_inputs
  depends_on:
  - fig3d-anterior-cingulate-minimum
  criterion: 'The flow curve is redrawn from cine phase contrast MRI in Enzmann et al. (1994) and Wagshul et
    al. (2011); its values are in neither the paper nor the code. How it was placed in time against the
    PPG peak is open and the paper does not say. Readings (a) the placement drawn in Figure 3d; (b) the
    literature''s systolic onset set with a cardiac trigger to finger PPG delay of 0.158 to 0.201 s
    (Supplemental Figure 2). Reproduced when the steepest fall of the mean anterior cingulate curve and
    the steepest rise of the flow curve are within 0.1 cycle. That tolerance is this file''s, from the
    smallest shift the paper calls earlier.'
- id: fig4d-decrease-with-distance
  statement: In gray matter, the amplitude of the cardiac aligned response is largest in areas closest to
    the input of each main cerebral artery (ACA, PCA, MCA) and smaller in more distant areas.
  source: Results, Cerebral arteries influence the pulsatility in the gray matter, paragraph 1; Figure 4c
    and 4d
  quote: areas closest to the main arterial inputs have the largest cardiac averaged pulsations and more
    distant areas have smaller cardiac pulsations
  criterion: '[RESPONSE], [REGIONS], [CYCLE]. Amplitude is the maximum minus the minimum of a zone''s curve
    between -0.5 and 0.5 cycle (bb03, Figure 4D). Reproduced when, for each of the three arteries, zone 1
    has the largest mean amplitude of the four zones and zone 4 is below zone 1; partially reproduced when
    this holds for two arteries. The legend''s bars are the amplitude averaged across subjects; the code
    takes the amplitude of the average curve. Readings (a) the legend''s; (b) the code''s. Whether the
    amplitude falls at every step from zone 1 to 4 is reported and does not decide, as the legend says
    typically.'
- id: fig4d-decrease-across-subjects
  statement: The decrease in amplitude with distance from each artery's input is seen reliably across
    subjects.
  source: Results, Cerebral arteries influence the pulsatility in the gray matter, paragraph 1; Figure 4d
  quote: This decrease in the amplitude of the cardiac aligned response with distance from the main input of
    each cerebral artery is reliably observed across subjects
  depends_on:
  - fig4d-decrease-with-distance
  criterion: 'Amplitudes per dataset as in fig4d-decrease-with-distance; the paper reports no test. For each
    artery, count the datasets in which zone 1 exceeds zone 4. "Reliably" is open. Readings (a) all six
    datasets for every artery; (b) at least five of six for every artery, as the legend sets one subject
    apart as having the lowest contrast in the closest zone. Partially reproduced when reading (b) holds
    for two arteries.'
- id: fig4d-one-low-subject
  statement: The same subject has the lowest amplitude in the closest arterial zone for all three arteries.
  source: Figure 4d legend
  quote: There is one subject in each row of (d) with the lowest contrast in the closest arterial zone; this
    is the same subject across all plots
  depends_on:
  - fig4d-decrease-with-distance
  criterion: 'Zone 1 amplitudes per dataset as in fig4d-decrease-with-distance. Reproduced when the dataset
    with the lowest zone 1 amplitude is the same for ACA, PCA and MCA. The sentence allows two readings,
    (a) lowest among the subjects, as stated here; (b) a subject whose own amplitude is lowest in zone 1
    of the four zones. The claim is reproduced under either. Subject 1''s two sessions count as one
    subject if both are lowest.'
- id: fig4c-early-minima-three-arteries
  statement: Gray matter areas close to the inputs of the three arteries have similar waveforms, with local
    minima before the PPG peak.
  source: Results, Cerebral arteries influence the pulsatility in the gray matter, paragraph 1; Figure 4c
  quote: the gray matter areas close to the main inputs of the three arteries also show similar response
    waveforms, with local minima before the PPG peak (time zero)
  criterion: '[RESPONSE], [REGIONS], [CYCLE]. Zone 1 curves averaged over the six datasets. Reproduced when
    the three are local minima by [SIGN] at times below zero; partially reproduced for two. Figure 4C''s
    code draws each area and hemisphere apart; these curves are a variant.'
- id: fig5a-components-consistent
  statement: The shapes of the first two principal components are highly consistent across subjects, which
    allows two canonical components for the group.
  source: Results, Timing of blood and CSF pulsations, paragraph 2; Figure 5a and 5c
  quote: The shape of these two components is highly consistent across subjects and allows extracting two
    group level canonical principal components
  criterion: '[MODEL], the five subjects'' first sessions. The paper gives no measure of consistency. Judged
    by the share of variance of the subjects'' components that the two canonical components explain
    (squared singular values of the second SVD), against the paper''s own criterion for enough components,
    over 70% (Methods, Statistical modeling). Reproduced when it exceeds 70% under [MODEL] readings (i)
    and (ii). Absolute correlations between subjects, for component 1 and component 2, are reported, as
    the sign of a component is arbitrary.'
- id: fig5b-two-components-variance
  statement: Two principal components explain more than 68% of the variance in the held-out half of the data
    in every subject.
  source: Results, Timing of blood and CSF pulsations, paragraph 2; Figure 5b
  quote: Two principal components explain >68% of variance in the data
  expected:
  - quantity: lowest variance explained by two components across subjects (a lower bound)
    value: 68
    tolerance: 6.8
    unit: '%'
  criterion: '[MODEL], within-subject SVD of the odd responses tested on the even responses (Methods; Figure
    5b legend, cross-validated). Variance explained is the coefficient of determination relative to zero
    of the two-component reconstruction against all even responses, all voxels pooled (bb04_SVD.m).
    Reproduced when the lowest value over the five subjects'' first sessions is at least 61.2% (68 less
    10%). A higher value satisfies the claim. The Methods say over 70% and the Results over 68%; the
    Results'' number is used and the count above 70% is reported. The in-sample variance explained is a
    variant.'
- id: fig5d-model-beats-retest
  statement: The two-component model built from the other subjects predicts the left out subject's responses
    better than that subject's own test-retest data (relative RMSE below 1) in 46.5 to 83% of voxels.
  source: Results, Timing of blood and CSF pulsations, paragraph 2; Figure 5d
  quote: was smaller than 1 in 46.5–83% of voxels (range across subjects), indicating that the model with two
    components explains the data from the left out subject better than within subject test–retest reliability
  expected:
  - quantity: lowest share of voxels with relative RMSE below 1, across subjects
    value: 46.5
    tolerance: 4.65
    unit: '%'
  - quantity: highest share of voxels with relative RMSE below 1, across subjects
    value: 83
    tolerance: 8.3
    unit: '%'
  criterion: '[MODEL]. Relative RMSE is the error of the model (fitted to odd responses) against the even
    responses over the error of odd against even (Methods). Following the code, responses are those scaled
    by R2, and voxels whose even response sums to zero are left out, which drops every voxel with R2 of 0
    or less because the code sets those R2 to 0. Reproduced when both ends of the range are within
    tolerance. Partially reproduced when every subject''s share lies between 41.85 and 91.3% but an end is
    missed. Open are (1) the components in the second SVD, [MODEL] (i) or (ii); (2) which datasets the
    range covers, (a) the five subjects'' first sessions, as in Figure 5d, or (b) all six datasets, as the
    code computes. The claim is reproduced under any of these.'
- id: fig6a-arterial-minima-earlier
  statement: Across the group, areas near the main cerebral arteries (anterior cingulate, insula) have their
    local minimum before the PPG peak and the superior sagittal sinus has it right after the peak.
  source: Results, Timing of blood and CSF pulsations, paragraph 3; Figure 6a
  quote: Areas close to the main cerebral arteries such as the anterior cingulate cortex and the insula show
    pulses with a local minimum before the PPG peak (red/yellow). The superior sagittal sinus shows a later
    time on the local minimum right after the PPG peak (blue).
  depends_on:
  - fig2j-group-reliability-map
  criterion: '[MODEL] with sign and time of each voxel''s model curve by [SIGN], normalized to MNI152 as in
    fig2j-group-reliability-map and averaged over the datasets; voxels with mean R2 above 30 and a mean
    steepest slope below zero (bb07_peaktimeMNI_Fig6.m). Region value is the median time over such voxels
    in the region (the paper shows a map only). Reproduced when the anterior cingulate and insula are
    below zero and the sinus is above zero. Partially reproduced when the sinus is later than both but a
    sign differs. How voxels were assigned to regions is open. Readings (a) the subjects'' segmentations
    carried to MNI; (b) each subject''s region medians in native space (R2 above 50), averaged.'
- id: fig6a-artery-vein-separation
  statement: The local minima of arterial areas and the superior sagittal sinus are separated by only about
    20% of the cardiac cycle, about 200 ms at 60 beats per minute.
  source: Results, Timing of blood and CSF pulsations, paragraph 3; Figure 6a
  quote: these peaks are relatively close in time, separated only by about 20% of the cardiac cycle, which
    corresponds to ~200 ms at a heart rate of 60 beats per minute
  depends_on:
  - fig6a-arterial-minima-earlier
  expected:
    quantity: sinus minus arterial time of the local minimum
    value: 20
    tolerance: 2
    unit: '% of cardiac cycle'
  criterion: 'Times as in fig6a-arterial-minima-earlier. What is subtracted is open. Readings of the
    arterial side (a) anterior cingulate; (b) insula; (c) both pooled; or (d) the spread of all plotted
    local minimum voxels, 10th to 90th percentile of the group map (the percentiles are this file''s).
    Reproduced when any reading gives 18 to 22%. Partially reproduced when the sinus is later under every
    one of (a) to (c) and a reading gives 10 to 30%, since the paper says about.'
- id: fig6b-ventricle-maxima-earlier
  statement: Across the group, the ventricles have the earliest local maxima, before the PPG peak, and the
    subarachnoid cisterns and spaces have later maxima, after the peak.
  source: Results, Timing of blood and CSF pulsations, paragraph 4; Figure 6b
  quote: Across subjects, the ventricles show the earliest times with a local maximum before the PPG peak
    (purple). Other areas with CSF, such as the subarachnoid cisterns and subarachnoid spaces under the
    superior sagittal sinus, show later pulses with a local maximum after the PPG peak (cyan).
  depends_on:
  - fig2j-group-reliability-map
  criterion: 'As fig6a-arterial-minima-earlier, for voxels with a mean steepest slope above zero. Ventricles
    are the lateral ventricle labels; the subarachnoid space is the CSF class of the combined segmentation
    (SPM CSF outside the Freesurfer ventricles) [REGIONS]. Reproduced when the ventricle median is below
    zero and the subarachnoid median above zero. Partially reproduced when the ventricles are earlier but
    a sign differs. The assignment readings (a) and (b) are those of fig6a-arterial-minima-earlier. How
    the cisterns were identified is not stated.'
- id: fig6b-csf-separation
  statement: Local maxima in different CSF spaces are separated by only about 20% of the cardiac cycle.
  source: Results, Timing of blood and CSF pulsations, paragraph 4; Figure 6b
  quote: the difference in timing of the local maxima across the different CSF spaces is small, separated only
    by about 20% of the cardiac cycle
  depends_on:
  - fig6b-ventricle-maxima-earlier
  expected:
    quantity: difference in time of the local maximum across CSF spaces
    value: 20
    tolerance: 2
    unit: '% of cardiac cycle'
  criterion: 'Times as in fig6b-ventricle-maxima-earlier. Readings (a) subarachnoid median minus ventricle
    median; (b) the spread of all plotted local maximum voxels, 10th to 90th percentile (the percentiles
    are this file''s). Reproduced when either gives 18 to 22%. Partially reproduced when the subarachnoid
    space is later and a reading gives 10 to 30%.'
- id: fig7ab-individual-minima
  statement: Individual subjects also show early local minima near the three main cerebral arteries and later
    local minima around the superior sagittal sinus.
  source: Results, Timing of blood and CSF pulsations, paragraph 5; Figure 7a and 7b
  quote: individual subjects show early local minima in regions near the main three cerebral arteries and
    later local minima around the superior sagittal sinus
  criterion: '[MODEL], [SIGN], in each subject''s own space; voxels with R2 of 50 or more inside the combined
    segmentation and a negative steepest slope (bb08_peaktimeSubs_Fig7_Fig8.m). The figure renders the
    left hemisphere; both hemispheres are a variant. For each of S1 to S5 (first sessions), the median
    time in zone 1 of the three arteries pooled, against the median in the venogram mask [REGIONS].
    Reproduced when the arterial median is earlier in all five; partially reproduced for three or four.
    The paper reports no region values, so this comparison is this file''s.'
- id: fig7c-arteries-200ms-earlier
  statement: In subjects 1 and 2, whose heart rates differ, arterial responses peak about 200 ms earlier than
    venous responses.
  source: Results, Timing of blood and CSF pulsations, paragraph 5; Figure 7c
  quote: While subject 2 had a much faster heart rate compared to subject 1, both subjects show responses in
    the arteries that peak about 200 ms earlier (red) compared to responses in the veins (blue).
  depends_on:
  - fig7ab-individual-minima
  expected:
  - quantity: venous minus arterial time of the local minimum, subject 1
    value: 200
    tolerance: 20
    unit: ms
  - quantity: venous minus arterial time of the local minimum, subject 2
    value: 200
    tolerance: 20
    unit: ms
  criterion: 'Voxels as in fig7ab-individual-minima, times in seconds by multiplying the cycle fraction by
    the subject''s mean cycle length (bb08). Which voxels are arteries and veins is open, as the figure
    colours voxels by time. Readings (a) zone 1 of the three arteries against the venogram mask, medians;
    (b) local minimum voxels before the PPG peak (red) against those after it (blue), medians. The claim
    is reproduced when both subjects are within tolerance under either. Partially reproduced when arteries
    lead in both subjects and the lead is 100 to 300 ms. Subject 2''s heart rate must exceed subject 1''s.'
- id: fig8-individual-maxima
  statement: Individual subjects also show early local maxima near the ventricles and later local maxima near
    the subarachnoid cisterns.
  source: Results, Timing of blood and CSF pulsations, paragraph 6; Figure 8a
  quote: individual subjects also show early local maxima in areas near the ventricles and later local maxima
    in areas near the subarachnoid cisterns
  criterion: 'As fig7ab-individual-minima, for voxels with a positive steepest slope, ventricle labels
    against the CSF class of the combined segmentation (the cisterns are not given apart). Reproduced when
    the ventricle median is earlier in all five subjects; partially reproduced for three or four.'
- id: fig8-individual-differences
  statement: Subjects differ in where the later local maxima lie, more than they do for the other timing
    patterns.
  source: Results, Timing of blood and CSF pulsations, paragraph 6; Discussion, paragraph 1; Figure 8
  quote: However, there are interindividual differences in the locations that show a local maximum in the
    reliable cardiac pulsation at later times.
  depends_on:
  - fig8-individual-maxima
  criterion: 'The paper describes this by eye. The Discussion says the later maxima of the subarachnoid
    spaces have more spatial variability across subjects than the early maxima of the ventricles. Judged
    in MNI space on each subject''s voxels with R2 above 50, as the mean over pairs of subjects of the
    Dice overlap of voxels with a maximum after the PPG peak, against that of voxels with a maximum before
    it. Reproduced when the overlap of the later maxima is lower. The paper fixes no measure, so Dice is
    this file''s choice, and the outcome rests on it. Readings of the comparison set (a) early maxima, as
    here; (b) early maxima inside the ventricles and later maxima outside them.'
- id: suppfig4b-two-weight-groups
  statement: The weights of highly reliable voxels on the two canonical components fall into two groups, low
    PC1 with high PC2 (minima, vascular) and high PC1 with low PC2 (maxima, CSF), in every dataset.
  source: Supplemental Figure 4B and its legend; Discussion, Physiological basis of the cardiac-gated MR
    signal, paragraph 4
  quote: the relative weights on these components differentiate the local minima in the vascular spaces from
    local maxima in the CSF
  criterion: '[MODEL], all six datasets. Component signs set as drawn in Supplemental Figure 4A, PC1 a peak
    after time zero and PC2 a trough. The legend selects voxels with R2 above 70, which in the paper is
    the even against odd reliability; the code selects on the fit of the model to the odd responses above
    0.70. Readings (a) the legend''s; (b) the code''s. The paper tests no clustering. Reproduced when, in
    every dataset, most voxels (over half) lie in the two quadrants PC1 below 0 with PC2 above 0 and PC1
    above 0 with PC2 below 0, both hold voxels, and by [SIGN] most voxels of the first are minima and most
    of the second maxima. The share needed is this file''s.'
- id: suppfig4b-heart-rates
  statement: The six SMS scans had heart rates of 49, 73, 75, 66, 60 and 54 beats per minute (subjects 1 to
    5, then subject 1 session 2).
  source: Supplemental Figure 4B, panel titles
  inferred: Numbers printed as panel titles in Supplemental Figure 4B; no sentence states them. The text says
    only that subject 2 had a much faster heart rate than subject 1.
  expected:
  - quantity: heart rate, subject 1 session 1
    value: 49
    tolerance: 4.9
    unit: bpm
  - quantity: heart rate, subject 2
    value: 73
    tolerance: 7.3
    unit: bpm
  - quantity: heart rate, subject 3
    value: 75
    tolerance: 7.5
    unit: bpm
  - quantity: heart rate, subject 4
    value: 66
    tolerance: 6.6
    unit: bpm
  - quantity: heart rate, subject 5
    value: 60
    tolerance: 6.0
    unit: bpm
  - quantity: heart rate, subject 1 session 2
    value: 54
    tolerance: 5.4
    unit: bpm
  criterion: '[PEAKS]. Heart rate is 60 times the number of PPG peaks over the recording duration, as in
    bb05. Reproduced when all six are within tolerance. This also checks that the datasets are in the
    paper''s order.'
- id: fig9a-resting-insula-minimum
  statement: In conventional resting-state fMRI (TR 2 s), the left insula shows a cardiac aligned response with
    a local minimum, as in the SMS data.
  source: Results, Cardiac-gated resting state, paragraph 1; Figure 9a
  quote: Similar to the fast SMS sequence, areas near main cerebral arteries, such as the left insula (Figure
    9a ) show large cardiac pulsations with a local minimum.
  criterion: 'The five resting-state subjects. Responses aligned to the PPG peak slice by slice at 44.4 ms
    (Methods) and expressed over the heartbeat cycle; the region value is the median over its voxels
    (bb09_restingStatefMRI_Fig9.m, where the SMS code takes the mean). Reproduced when the mean curve over
    subjects is a local minimum by [SIGN]. The text says left insula and the code plots the right insula
    (row 62 of dkt_areas.tsv, label 2035); the text is followed and the right is a variant. How the
    averages were smoothed or interpolated to the 248 points the code loads is in neither text nor code.
    Readings (a) the average the code loads, where it is available; (b) [RESPONSE] with a 44.4 ms grid,
    each heartbeat scaled to its own length. Time of the minimum and each subject''s sign are reported.'
- id: fig9b-resting-ventricle-maximum
  statement: In conventional resting-state fMRI, the lateral ventricles show a cardiac aligned response with a
    local maximum, as in the SMS data.
  source: Results, Cardiac-gated resting state, paragraph 1; Figure 9b
  quote: Voxels in the lateral ventricles also show large cardiac pulsations, with a local maximum as in the
    SMS data
  criterion: 'As fig9a-resting-insula-minimum, for the mean of the left and right lateral ventricle curves
    (bb09). Reproduced when the mean curve over the five subjects is a local maximum by [SIGN], under
    readings (a) and (b) there.'
- id: fig9d-resting-decrease-with-distance
  statement: In resting-state fMRI too, the amplitude of cardiac pulsations in gray matter decreases with
    distance from the three main cerebral arteries.
  source: Results, Cardiac-gated resting state, paragraph 1; Figure 9c and 9d
  quote: the amplitude of the cardiac pulsations in the gray matter decreases with distance from the main
    three cerebral arteries
  criterion: 'Responses as in fig9a-resting-insula-minimum, zones of [REGIONS], amplitude the maximum minus
    the minimum over one cycle. The code''s window is the cycle before the PPG peak (0 to 1000 on an axis
    where the peak is at 1000), and the SMS window is -0.5 to 0.5 cycle. Readings (a) the code''s; (b) the
    SMS window. Reproduced when for each artery zone 1 has the largest mean amplitude over subjects and
    zone 4 is below it; partially reproduced for two arteries. Counts of subjects with zone 1 above zone 4
    are reported.'
- id: fig9-resting-noisier
  statement: Cardiac aligned responses have similar characteristics in both acquisitions but are noisier in
    the resting-state scans than in the SMS scans.
  source: Results, Cardiac-gated resting state, paragraph 3
  quote: it has to be noted that there is more noise in the regular resting-state acquisition compared to fast
    SMS acquisition
  criterion: 'The paper gives no measure. Readings, both from its own measures, (a) even against odd [R2] per
    voxel, as the share of brain voxels above 50, lower in the resting-state subjects; (b) the spread over
    subjects, as the standard error relative to the amplitude of the mean curve in the insula and lateral
    ventricles (the quantities of Figures 3d and 9a, 9b), larger in the resting-state subjects.
    Reproduced when both readings show more noise. Reading (a) needs the resting-state time series with
    PPG, not the finished averages.'
- id: fig9-sms-larger-modulation
  statement: The cardiac signal modulation is larger in the SMS scans than in the resting-state scans.
  source: Results, Cardiac-gated resting state, paragraph 2
  quote: Given the larger modulation measured using SMS, we believe the signal modulation is T1-weighted
  depends_on:
  - fig4d-decrease-with-distance
  - fig9d-resting-decrease-with-distance
  criterion: 'The paper does not say where the modulation is compared. Readings (a) zone 1 of the three
    arteries; (b) the insula and the lateral ventricles (the regions of Figure 9a and 9b). Amplitude is in
    percent of the mean signal, maximum minus minimum over one cycle, averaged over subjects. Reproduced
    when SMS is larger in every region of both readings. The belief that the modulation is T1-weighted is
    an interpretation and is not tested. SMS regions use the mean over voxels and resting-state regions the
    median in the code; the same statistic for both is a variant.'
- id: signal-equation-t1-sensitivity
  statement: By the gradient echo signal equation, the SMS sequence is more sensitive to changes in T1 than the
    resting-state sequence and slightly less sensitive to changes in T2*.
  source: Results, Cardiac-gated resting state, paragraph 2
  quote: we calculate that the SMS sequence has a higher sensitivity to changes in T1 than the resting-state
    sequence, but slightly lower sensitivity to changes in T2*
  criterion: 'A calculation from the sequence parameters (SMS TE 11.6 ms, FA 48, TR 250 ms; resting state TE
    27.5 ms, FA 77, TR 2000 ms), with no recording. The equation is the spoiled gradient echo signal the
    paper cites (Hornak, 1996), proportional to sin(FA) (1 - exp(-TR/T1)) / (1 - cos(FA) exp(-TR/T1))
    exp(-TE/T2*). Sensitivity is taken as the relative signal change for a small relative change in T1 or
    T2*. The T1 and T2* values are in neither the paper nor the code. Readings, published 3 T values for
    (a) gray matter, (b) blood and (c) CSF. Reproduced when SMS has the larger T1 sensitivity and the
    smaller T2* sensitivity under all three.'
- id: waveform-not-sinusoidal
  statement: The cardiac aligned responses are not sinusoidal. In the anterior cingulate and sagittal sinus the
    signal falls steeply when the pulse arrives and then rises slowly.
  source: Discussion, Retrospective cardiac alignment reveals temporal waveforms of the cardiac response,
    paragraphs 1 and 2; Figure 3d
  quote: The responses in the anterior cingulate and sagittal sinus that we observed drop sharply around the
    onset of the PPG peak, followed by a slow rise.
  depends_on:
  - fig3d-anterior-cingulate-minimum
  - fig3d-sagittal-sinus-minimum
  criterion: 'Mean curves over the six datasets as in fig3d-anterior-cingulate-minimum and
    fig3d-sagittal-sinus-minimum. The paper gives no measure of asymmetry. Readings (a) the steepest fall
    is larger than the steepest rise, the quantities of bb06 [SIGN]; (b) within one cycle around the
    minimum, the fall from the preceding maximum takes less time than the rise to the next maximum.
    Reproduced when both hold in both regions. For a sinusoid both are equal.'
- id: suppfig1-fewer-false-peaks
  statement: The authors' PPG peak detection is more reliable than the scanner software's, which marks false
    peaks and misses some.
  source: Methods, Cardiac cycle measurements using PPG, paragraph 2; Supplemental Figure 1
  quote: We found this method to be overall more reliable compared to the peaks detected by the scanner software
  criterion: 'The supplement shows 20 s (230 to 250 s of the raw recording) of subject 5 session 1 run 1. Scanner
    triggers are in the raw PPG trigger file (sourcedata, bb10_PPGpeaksGE_SuppFig1.m). [PEAKS] for the
    authors'' method. The paper reports no number. Judged on the intervals between successive peaks over
    the scan, as a false peak makes intervals short and a missed one makes them long. Reproduced when the
    scanner''s series has more intervals below 70% of the autocorrelation period (the paper''s minimum
    distance) and a larger standard deviation of intervals. The authors'' method forbids intervals below
    70% by construction, so the standard deviation is the deciding part. Readings of the span (a) the 20 s
    shown; (b) the whole recording.'
- id: suppfig2-ecg-ppg-delay
  statement: The delay from the ECG peak to the PPG peak varies little from beat to beat. The mean delay has a
    95% confidence interval of 0.157 to 0.159 in one subject and 0.200 to 0.202 in the other.
  source: Supplemental Figure 2B and its legend; Methods, Cardiac cycle measurements using PPG, paragraph 2
  quote: Histograms of the differences (Δ) between the peaks detected in the ECG and PPG were highly consistent
    across hear beats, with 95% confidence intervals of the average difference ranging from 0.157-0.159 ms and
    0.200-0.202 ms
  statistics:
  - about: mean PPG minus ECG peak time, subject 4 session 1
    test: normal distribution fit, confidence interval of the mean
    ci:
      level: 0.95
      low: 0.157
      high: 0.159
      unit: s (the legend prints ms; the figure's axis is in s)
  - about: mean PPG minus ECG peak time, subject 1 session 2
    test: normal distribution fit, confidence interval of the mean
    ci:
      level: 0.95
      low: 0.2
      high: 0.202
      unit: s (the legend prints ms; the figure's axis is in s)
  expected:
  - quantity: mean PPG minus ECG peak time, subject 4 session 1 (midpoint of the interval)
    value: 0.158
    tolerance: 0.001
    unit: s
  - quantity: mean PPG minus ECG peak time, subject 1 session 2 (midpoint of the interval)
    value: 0.201
    tolerance: 0.001
    unit: s
  criterion: 'PPG by [PEAKS]; ECG low-pass filtered at 5 Hz and peaks found the same way (physioGet.m), peaks
    paired in order, with the last ECG peak of subject 1 session 2 dropped (bb11_plotECGandHRV_SuppFig2_3.m).
    The legend''s unit ms is a misprint, as the figure''s axis runs 0 to 0.4 s. Tolerances are the
    half-width of the paper''s intervals. Reproduced when both means are within tolerance. Partially
    reproduced when a mean is outside it but both are within 10% and the 95% intervals are no wider than
    0.004 s (twice the paper''s), since the finding is the low variability. Which ECG leads are used is
    fixed only by physioCreate.m, which combines channels ECG2 and ECG3. The Butterworth order, third in
    the Methods and by buttord in the code, shifts nothing with a two-way filter but can change peak
    positions, so both are run.'
- id: suppfig3-heart-rate-variability
  statement: Heart rate variability over 20 s intervals (RMSSD) was within a normal range in all scans, and
    typically below the 50 ms slice duration, with averages near 27, 37, 49, 58, 62 and 19 ms.
  source: Supplemental Figure 3C and 3D and legend; Methods, Cardiac cycle measurements using PPG, paragraph 3
  quote: The average RMSSD for each subject +/- one standard deviation shows values within a normal range
  expected:
  - quantity: mean RMSSD, subject 1 session 1 (read from the figure)
    value: 27
    tolerance: 2.7
    unit: ms
  - quantity: mean RMSSD, subject 2 (read from the figure)
    value: 37
    tolerance: 3.7
    unit: ms
  - quantity: mean RMSSD, subject 3 (read from the figure)
    value: 49
    tolerance: 4.9
    unit: ms
  - quantity: mean RMSSD, subject 4 (read from the figure)
    value: 58
    tolerance: 5.8
    unit: ms
  - quantity: mean RMSSD, subject 5 (read from the figure)
    value: 62
    tolerance: 6.2
    unit: ms
  - quantity: mean RMSSD, subject 1 session 2 (read from the figure)
    value: 19
    tolerance: 1.9
    unit: ms
  criterion: '[PEAKS]; in successive 20 s intervals, the root mean square of the differences between successive
    peak to peak intervals, averaged over the intervals of a scan (bb11). Values were read by eye from the
    bars of Supplemental Figure 3D, good to about 1 ms. Reproduced when all six are within tolerance.
    Partially reproduced when four or five are. The normal range is not printed; the legend cites Shaffer
    and Ginsberg (2017), and the comparison with it is reported. In the figure four of six averages are
    below 50 ms and two (subjects 4 and 5) are above, so the Methods'' condition of typically below 50 ms
    holds for most scans and not for all.'
- id: suppfig5a-fewer-reliable-voxels
  statement: With less data, fewer voxels have reliable responses (R2 above 50). The measure plotted rises from
    about 0.03 at 30 s through 0.09, 0.44 and 0.74 (60, 120, 180 s) to 0.89 at 220 s.
  source: Results, Cardiac-gated resting state, paragraph 3; Supplemental Figure 5A
  quote: Acquisition of fewer measurement time points per slice using an SMS sequence would also result in less
    reliable characterization of the cardiac pulsations
  expected:
  - quantity: value plotted at 120 s (read from the figure)
    value: 0.44
    tolerance: 0.13
  - quantity: value plotted at 180 s (read from the figure)
    value: 0.74
    tolerance: 0.15
  - quantity: value plotted at 220 s (read from the figure)
    value: 0.89
    tolerance: 0.16
  criterion: 'The last 30, 60, 120, 180 and 220 s of a scan (120, 240, 480, 720 and all volumes), [RESPONSE] and
    [R2] on each (bb01_ResponseFunction_halfdata_SuppFigS5.m). Tolerances are the figure''s standard
    deviations across subjects, read by eye. Reproduced when the mean rises at every step and the three
    values are within tolerance under one reading; partially reproduced when only the rise holds. What is
    plotted is open. Readings (a) the percentage of all voxels in the volume with R2 above 50, as the axis
    label "Percentage (%)" and legend say; (b) the number of such voxels in run 1 over the number in the
    full run 2, both resliced to 4 mm in T1 space, for the four datasets with two runs, as the code''s last
    section computes (a fraction, 0 to 1); (c) the number relative to the full run 1, as its first section
    computes, for six datasets, where 220 s is 1 by construction.'
- id: suppfig5c-spatial-pattern-correlation
  statement: The spatial pattern of R2 from part of a scan correlates with that of a separate full scan, and
    from 120 s on the correlation is nearly that of 220 s (Spearman's rho about 0.48, 0.57, 0.72, 0.75 and
    0.76 at 30, 60, 120, 180 and 220 s).
  source: Supplemental Figure 5C and legend
  quote: with shorter scan durations, similar spatial patterns of reliable cardiac pulsations will be found when
    scanning for 120 seconds or longer
  depends_on:
  - suppfig5a-fewer-reliable-voxels
  expected:
  - quantity: Spearman's rho, 30 s (read from the figure)
    value: 0.48
    tolerance: 0.08
  - quantity: Spearman's rho, 60 s (read from the figure)
    value: 0.57
    tolerance: 0.09
  - quantity: Spearman's rho, 120 s (read from the figure)
    value: 0.72
    tolerance: 0.07
  - quantity: Spearman's rho, 180 s (read from the figure)
    value: 0.75
    tolerance: 0.07
  - quantity: Spearman's rho, 220 s (read from the figure)
    value: 0.76
    tolerance: 0.08
  criterion: 'Subsets of run 1 as in suppfig5a-fewer-reliable-voxels against the full run 2, for the four
    datasets with two runs (subjects 3, 4, 5 and subject 1 session 2), both R2 maps resliced to T1 space
    at 4 mm, Spearman correlation over voxels present in both, mean over datasets (bb01 half data script,
    last section). Tolerances are the figure''s standard deviation at 30 and 60 s, where it exceeds 10%,
    and 10% of the value otherwise. Reproduced when all five values are within tolerance. Partially
    reproduced when the values at 120 s and 180 s are within 10% of that at 220 s and above those at 30
    and 60 s.'
- id: suppfig6-respiration-stable
  statement: The respiratory rate was quite stable within subjects across the scan.
  source: Methods, Cardiac cycle measurements using PPG, paragraph 3; Supplemental Figure 6
  quote: the respiratory rate was quite stable within subjects across the scan
  criterion: 'Breathing belt peaks found by physioGet.m (5 Hz low-pass, autocorrelation over 20 s, minimum
    distance 70% of the period), breath to breath intervals over each of the six scans
    (bb12_plotRespiration_SuppFig6.m). The paper gives no measure of stable. Readings (a) no drift, the
    mean interval of the second half within 20% of that of the first half in every scan; (b) low spread, a
    coefficient of variation of the intervals below 0.3 in every scan. Both limits are this file''s, so the
    outcome rests on an assumption. Reproduced when both hold, partially reproduced when one does. The
    range of intervals in each scan is reported.'
EOF
cat > $TMPDIR/supp.txt <<'EOF'
Supplemental Figure 2. B) Histograms of the differences (Δ) between the peaks detected in the ECG and PPG were highly consistent across hear beats, with 95% confidence intervals of the average difference ranging from 0.157-0.159 ms and 0.200-0.202 ms.
Supplemental Figure 3. D) The average RMSSD for each subject +/- one standard deviation shows values within a normal range (Shaffer and Ginsberg 2017).
Supplemental Figure 5. This suggests that with shorter scan durations, similar spatial patterns of reliable cardiac pulsations will be found when scanning for 120 seconds or longer, but cardiac aligned response shapes will be more reliable with longer scan durations (calculated up to 220 sec).
EOF
python tools/claims_check.py claims/hermes-2022.yaml paper/10.1002-hbm.26128.txt; echo ---; python tools/claims_check.py claims/hermes-2022.yaml paper/10.1002-hbm.26128.txt $TMPDIR/supp.txt; grep -nE "—|\brather\b" claims/hermes-2022.yaml
python - <<'EOF'
import yaml
c=yaml.safe_load(open('claims/hermes-2022.yaml'))['claims']
ids={x['id'] for x in c}
print(len(c),*[sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')],[d for x in c for d in x.get('depends_on',[]) if d not in ids])
EOF
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'EOF'
p='claims/hermes-2022.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("""  statement: Subjects differ in where the later local maxima lie, more than they do for the other timing
    patterns.""","""  statement: Subjects differ in where the later local maxima (subarachnoid spaces) lie, with more spatial
    variability across subjects than for the early maxima of the ventricles.""")
r("""    reliable cardiac pulsation at later times.
""","""    reliable cardiac pulsation at later times. ... Early local maxima are observed in the ventricles and
    later local maxima are observed in the subarachnoid spaces ... with the latter having more spatial
    variability across subjects
""")
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/hermes-2022.yaml paper/10.1002-hbm.26128.txt $TMPDIR/supp.txt
sed -n 132,165p $TMPDIR/bb/repo/physio/physioCreate.m
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'EOF'
p='claims/hermes-2022.yaml'
s=open(p).read()
a="fixed only by physioCreate.m, which combines channels ECG2 and ECG3."
assert s.count(a)==1
s=s.replace(a,"fixed only by physioCreate.m, which takes channel ECG2 minus channel ECG3.")
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/hermes-2022.yaml paper/10.1002-hbm.26128.txt $TMPDIR/supp.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/hermes-2022.yaml` with 41 claims. I did not open the dataset or its files, and nothing was committed.

**Text read**
- **Main text:** the version of record from PubMed Central (PMC9783469), including Methods and legends.
- **Supplement:** Appendix S1 (PDF), Supplemental Figures 1 to 6.
- **Code:** `vistalab/BrainBeat` at commit 7de86c2.

**Counts**

| Item | Claims |
|---|---|
| With a quote | 40 |
| With an `inferred` note (heart rates printed in Supplemental Figure 4B) | 1 |
| With statistics (ECG to PPG delay, two confidence intervals) | 1 |
| With a criterion | 41 |
| With expected values | 11 |

**Checker**
- Against the main text alone it reports 6 problems. All are supplement content: three quotes (`suppfig2`, `suppfig3`, `suppfig5c`) and three confidence-interval bounds.
- With my hand transcription of those supplement legends added, it reports 0 problems. The transcription is not kept.

**Details left open, with the readings named**
- **"Around the same time" as the PPG peak:** within 0.1 s (0.1 cycle for region averages), or within 20% of the cycle.
- **Components entering the second SVD:** the first two (text), or three (what the code does).
- **Relative RMSE range:** five first sessions, or all six datasets.
- **Region assignment in the group maps:** by eye or from segmentations for the reliability map; segmentations carried to MNI or native-space medians for the timing maps.
- **The 20% of cycle and 200 ms separations:** which voxels are subtracted, or the spread over all voxels.
- **Anterior cingulate label:** left caudal only (code), or caudal and rostral on both sides.
- **Arterial amplitude:** mean of subjects' amplitudes (legend), or amplitude of the mean curve (code). "Reliably" is six of six or five of six datasets.
- **Resting-state averages:** the finished average the code loads, or a recomputed one. The amplitude window also has two readings.
- **Supplemental Figure 5A:** percentage of all voxels (axis label), or a ratio to run 2 or to the full run 1 (code).
- **Signal equation:** no T1 or T2* values are given, so gray matter, blood and CSF values are all run.
- **Other open points:** the "low subject" in Figure 4d, the voxel selection in Supplemental Figure 4B, the carotid curve's timing, and the noise and modulation comparisons.

**Limits set by this file**
The paper reports almost no tests, so some decision rules are mine and are labelled as such. Examples are the count rules, Dice overlap, the 10th to 90th percentiles, and the respiration limits.

**Text, figure and code disagreements**
- The text says left insula for Figure 9a, but the code plots the right. The claim follows the text.
- The Methods say over 70% of variance and the Results over 68%. The claim uses 68%.
- The ECG delay is printed in ms, but the figure axis is in seconds. The claim uses seconds.

**Missing**
- There is no PDF of the main text, so main Figures 1 to 9 were not seen and no values come from them. Values for Supplemental Figures 3D, 5A and 5C were read by eye.
- Movies S1 and S2 were not supplied; no claim rests on them.
- The carotid flow values, the resting-state preprocessing and the signal-equation calculation are in neither the paper nor the code.

## End of run

33 turns, 5 minutes, $2.71 at API prices, result: success.
