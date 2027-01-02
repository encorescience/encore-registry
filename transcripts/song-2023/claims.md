# song-2023 · claims · run 53168954701

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls -la paper claims tools; wc paper/*.txt; cat claims/fouke-2025.yaml
```

**Agent calls Bash**

```bash
cat docs/protocol.md; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (56.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4060308a-6183-4ce3-b3bc-3446db0264bb/tool-results/bz3ss29w6.txt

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

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 36,
 "limit": 165
}
```

```
36	[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
37	key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; cat tools/claims_check.py | head -150
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnhum.2023.1221944.txt",
 "limit": 150
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; cat papers/datasets/song-2023.yaml; ls papers | head; grep -rl ds004562 --include=*.yaml --include=*.md . | head
```

```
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
      "required": [
[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '150,256p' paper/10.3389-fnhum.2023.1221944.txt | cut -c1-9000 | awk '!s[$0]++'; grep -n -iE "github|osf|supplement|openneuro|gitlab|code avail" paper/*.txt | cut -c1-400; cat papers/match/openneuro-ds004562.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4060308a-6183-4ce3-b3bc-3446db0264bb/tool-results/b7isez9y5.txt"
}
```

```
1	
2	The decoding analysis for task-context representations was done with caution, given the considerable difference in behavioral performance between rotation and mirror contexts (see Behavior results). Therefore, we performed two separate analyses: one decoding the two rotation contexts (−90° and +90°) and the other decoding rotation and mirror contexts (i.e., −90° vs. mirror and +90° vs. mirror). In the latter, the absolute value of performance difference between rotation and mirror contexts was included as a confounding variable to regress out a factor attributable to the performance disparity between rotation and mirror (See Methods section for details). As a result, we discovered that the two rotation contexts were significantly distinguishable in various regions of the brain, such as precuneus, superior parietal lobule (SPL), SMG, BG, M1, SMA, ACC, middle temporal gyrus (MTG), temporal pole (TP), hippocampus, and cerebellum (p FWE < 0.05, corrected for the whole brain, n = 22, one-sided, TFCE; Figure 8 ). However, we could not find any significant result for the decoding analysis for rotation vs. mirror. Despite no significant result, this does not necessarily mean that the brain does not encode task-context representations differentiating these two contexts. The lack of a significant finding may be due to the strict control of the confounding factor (i.e., performance difference). Therefore, we proceeded to perform a more careful examination (i.e., ROI analysis) of this decoding analysis for rotation vs. mirror.
3	Task-context (−90° vs. +90° rotations) decoding results. (A) A t-value map from the group-level analysis of searchlight decoding analysis for task-context representations, −90° vs. +90° rotations, is presented. Only significant voxel t-values are displayed (p FWE < 0.05, corrected for the whole brain, n = 22, one-sided, TFCE). (B) A subject-averaged accuracy map from the group-level analysis of searchlight decoding analysis for task-context represe
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone --quiet https://github.com/YJ-0000/Multi-context_Representation_during_VisuomotorAdaptation.git r; cd r && git log --format='%H %ad %s' | head; git ls-files | head -200; find . -name "*.m" -o -name "*.py" -o -name "*.md" | grep -v .git/ | xargs wc
```

```
81be0e3ae13344b284fac5c7fc0de5e78a1069d5 Thu Oct 19 18:25:55 2023 +0900 minor modification in path of TPM.nii
d7057cb38b8d06c26fd6cfa008bcdd42eabd677b Wed Oct 4 12:44:29 2023 +0900 delete old codes
91fd448cd908c7cac1a8ce7ae65cde61cf244fb4 Wed Oct 4 12:28:05 2023 +0900 Merge branch 'main' of https://github.com/YJ-0000/2023_MotorRep_duringAdaptation
877f40f7fd230630506f7221296a8478886f58ac Wed Oct 4 12:26:18 2023 +0900 modify to use SPM path variable
668936698be099b742e0c3a3ecd62fa783994316 Fri Sep 22 08:51:17 2023 +0900 Create LICENSE
0c4e88f48905b052c225e2ef37318f6f6d345610 Wed Sep 13 15:34:01 2023 +0900 add optimization code for stimuli order
3ba8d89a3f70d55a96ce304de879d47d471426a3 Wed Sep 13 15:33:18 2023 +0900 change transformation matrix
8964acbcb4c5223ea68782b7610fdeb9c60672df Tue Sep 5 16:15:51 2023 +0900 training-test set pair modified
4f7903d3a29bfe7c57ec5f5e4f9a14cf8c3485e6 Tue May 2 04:41:34 2023 +0900 add for direction codes
382ed849926960b36a0b176b21ccd5f0a51711df Mon May 1 15:21:39 2023 +0900 name changes
.gitignore
Code_ExperimentMVPA/Image/InstructionPPT.pptx
Code_ExperimentMVPA/Image/Instructions/1_8.jpg
Code_ExperimentMVPA/Image/Instructions/2_8.jpg
Code_ExperimentMVPA/Image/Instructions/3_8.jpg
Code_ExperimentMVPA/Image/Instructions/4_8.jpg
Code_ExperimentMVPA/Image/Instructions/5_8.jpg
Code_ExperimentMVPA/Image/Instructions/6_8.jpg
Code_ExperimentMVPA/Image/Instructions/7_8.jpg
Code_ExperimentMVPA/Image/Instructions/8_8.jpg
[... 167 more lines not kept]
```

**Agent**

The repository also holds behavioural result `.mat` files. Those are the study's data, so I won't open them and will read only the scripts.

**Agent calls Bash**

```bash
cd $TMPDIR/code/r/Code_fMRI_analysis; cat Step1_Behavior_analysis.m; cat Step2_fmri02_Preprocess.m
```

```
%% initialize
clear; clc;

pathCurrent = pwd;
cd ../temp
load('tempFileForAnalysis.mat');

cd(pathBIDS);
cd derivatives
pathDeriv = pwd;

cd(pathDeriv);
cd('rawdata');
pathRaw = pwd;

cd(pathDeriv);
mkdir('behavior');cd('behavior');
pathBehav = pwd;

outlier_idx = 16;
[... 339 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r/Code_fMRI_analysis; cat Step3_mvpa01_1stLevelAnalysis.m; cat Step2_fmri05_2ndLevelAnalysis.m
```

```
%% initialize
clear; clc;

currentPath = pwd;
cd ../temp
load('tempFileForAnalysis.mat');

cd(pathBIDS);
cd derivatives
pathDeriv = pwd;

cd(pathDeriv);
cd('spm-preproc'); % For saving preprocessed file from SPM
pathPrepFile = pwd;
prepSubjFolders = dir('sub*');

cd(pathDeriv);
cd('behavior');
pathBehav = pwd;
load('beh_results.mat');
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r/Code_fMRI_analysis; cat Step2_fmri04_1stLevelAnalysis.m; cat Step2_fmri06*.m
```

```
%% initialize
clear; clc;

currentPath = pwd;
cd ../temp
load('tempFileForAnalysis.mat');

cd(pathBIDS);
cd derivatives
pathDeriv = pwd;

cd(pathDeriv);
cd('spm-preproc'); % For saving preprocessed file from SPM
pathPrepFile = pwd;
prepSubjFolders = dir('sub*');

cd(pathDeriv);
cd('behavior');
pathBehav = pwd;
load('beh_results.mat');
[... 307 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r/Code_fMRI_analysis; cat Step3_mvpa02_VisualLevel01*.m Step3_mvpa02_VisualLevel02*.m Step3_mvpa02_VisualLevel03*.m| grep -v '^ *%*\s*$'
```

```
%% initialize
clear; clc;
currentPath = pwd;
cd ../temp
load('tempFileForAnalysis.mat');
cd(pathBIDS);
cd derivatives
pathDeriv = pwd;
cd(pathDeriv);
cd('spm-preproc'); % For saving preprocessed file from SPM
pathPrepFile = pwd;
prepSubjFolders = dir('sub*');
cd(pathDeriv);
cd('behavior');
pathBehav = pwd;
load('beh_results.mat');
cd(pathDeriv);
cd('spm-mvpa');
cd('glm-1stlevel');
path1LV = pwd;
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r/Code_fMRI_analysis; diff Step3_mvpa02_VisualLevel01*.m Step3_mvpa03_MoveDirection01*.m; cat Step3_mvpa04_TaskContext_CV01*.m
```

```
29c29
< mkdir('MVPA_VisualDirection_Alltask'); cd('MVPA_VisualDirection_Alltask');
---
> mkdir('MVPA_MoveDirection_Alltasks'); cd('MVPA_MoveDirection_Alltasks');
98c98,99
<     labelvalues = [1,2,3,4,1,2,3,4,1,2,3,4];
---
>     labelvalues = [2,1,3,4,1,2,4,3,4,3,1,2];
> %     labelvalues = [2,1,1,2,1,2,2,1,2,1,1,2];
158c159
<     temp_test_mat(41:50,1) = 1;
---
>     temp_test_mat(51:60,1) = 1;
160,161c161,162
<     temp_test_mat(41:50,2) = 1;
<     temp_train_mat(41:50,3) = 1;
---
>     temp_test_mat(51:60,2) = 1;
>     temp_train_mat(51:60,3) = 1;
163c164
[... 213 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r/Code_fMRI_analysis; diff Step3_mvpa04_TaskContext_CV01*.m Step3_mvpa05_TaskContext_CV01*.m;  cat Step3_mvpa05*CV03*.m; echo =======; sed -n 30,142p Step3_mvpa06_PreparePeriod01*.m; echo ====; diff Step3_mvpa06_PreparePeriod01*.m Step3_mvpa06_PreparePeriod04*.m
```

```
29c29
< mkdir('MVPA_TaskContext_CV_posneg90s'); cd('MVPA_TaskContext_CV_posneg90s');
---
> mkdir('MVPA_TaskContext_CV_rotationVSmirror'); cd('MVPA_TaskContext_CV_rotationVSmirror');
63,64c63,64
<                         'erasing_rotation-90_leftward','erasing_rotation-90_rightward','erasing_rotation-90_upward','erasing_rotation-90_downward', ...
<                         'erasing_mirror_leftward','erasing_mirror_rightward','erasing_mirror_upward','erasing_mirror_downward'};
---
>                          'erasing_rotation-90_leftward','erasing_rotation-90_rightward','erasing_rotation-90_upward','erasing_rotation-90_downward', ...
>                          'erasing_mirror_leftward','erasing_mirror_rightward','erasing_mirror_upward','erasing_mirror_downward'};
71c71
<     labelnames = labelnames_all(1:8);
---
>     labelnames = labelnames_all;
75,76c75
< %     labelvalues = [1,1,1,1,2,2,2,2,3,3,3,3];
<     labelvalues = [1,1,1,1,-1,-1,-1,-1];
---
>     labelvalues = [1,1,1,1,2,2,2,2,3,3,3,3];
133,151c132,167
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r/Code_fMRI_analysis; diff Step3_mvpa04_TaskContext_CV01*.m Step3_mvpa07_Commonality01*.m; echo; echo =======; cat Step3_mvpa07_Commonality03*.m; echo =====; cat Step3_mvpa07_Commonality06*.m
```

```
29c29
< mkdir('MVPA_TaskContext_CV_posneg90s'); cd('MVPA_TaskContext_CV_posneg90s');
---
> mkdir('MVPA_TaskContext_posneg90s'); cd('MVPA_TaskContext_posneg90s');
168a169
> 
170,189c171,174
<     %
<     temp_mat_train_re = zeros(size(temp_mat_train,1),size(temp_mat_train,2)*5);
<     temp_mat_test_re = zeros(size(temp_mat_test,1),size(temp_mat_test,2)*5);
<     temp_n = 0;
<     for nreg = 1:size(temp_mat_train,2)
<         for nrep = 1:5
<             temp_n = temp_n + 1;
<             temp_mat_train_re(:,temp_n) = temp_mat_train(:,nreg);
<             temp_idx = find(temp_mat_train(:,nreg));
<             temp_mat_train_re([temp_idx(nrep),temp_idx(5+nrep)],temp_n) = 0;
<             temp_idx = find(temp_mat_test(:,nreg));
<             temp_mat_test_re([temp_idx(nrep),temp_idx(5+nrep)],temp_n) = 1;
<         end
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r/Code_fMRI_analysis; cat Step3_mvpa08_FourDirection1*.m Step3_mvpa08_FourDirection3*.m; diff Step3_mvpa05_TaskContext_CV01*.m Step3_mvpa07_Commonality04*.m; sed -n 200,439p ../Code_ExperimentMVPA/MVPA_MotorRep_ver1.m
```

```
%% initialize
clear; clc;

currentPath = pwd;
cd ../temp
load('tempFileForAnalysis.mat');

cd(pathBIDS);
cd derivatives
pathDeriv = pwd;

cd(pathDeriv);
cd('spm-preproc'); % For saving preprocessed file from SPM
pathPrepFile = pwd;
prepSubjFolders = dir('sub*');

cd(pathDeriv);
cd('behavior');
pathBehav = pwd;
load('beh_results.mat');
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r/Code_fMRI_analysis; cat Step2_fmri03*.m; sed -n 28,69p Step3_mvpa06_PreparePeriod06*.m; grep -rniE "tfce|atlas|permut|fdr|ROI_|marsbar" --include=*.m .. | grep -v "mask_ICV\|roimask\|'ROI'" | head; cat ../InitializeForAnalysis.m; sed -n 1,200p ../Code_ExperimentMVPA/MVPA_MotorRep_ver1.m | grep -nE "iti|ITI|trialT|T =|rotMat|cosd|width|lineLength|jitter|\[.*-1"
```

```
%% initialize
clear; clc;

pathCurrent = pwd;
cd ../temp
load('tempFileForAnalysis.mat');

cd(pathBIDS);
cd derivatives
pathDeriv = pwd;

cd(pathDeriv);
cd('spm-preproc'); % For saving preprocessed file from SPM
pathPrepFile = pwd;
prepSubjFolders = dir('sub*');

cd(pathDeriv);
mkdir('conn-art'); cd('conn-art');
pathConn = pwd;

[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -noiE ".{60}(atlas|harvard|AAL|MNI |xjview|neuromorphometrics|toolbox).{60}" paper/*.txt | head -20; grep -liE "harvard-oxford|atlas" claims/*.yaml | head -20; grep -lE "TFCE|threshold-free" claims/*.yaml | head; grep -hiE -B2 -A3 "harvard-oxford" claims/*.yaml | head -60; python3 -c "
from scipy.stats import t
print(t.sf(2.7390,[19,20,21]),t.sf(3.9781,[19,20,21]))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > claims/song-2023.yaml <<'EOF'
# Claims for Song, Shin, Kim & Jeong (2023), Frontiers in Human Neuroscience,
# doi:10.3389/fnhum.2023.1221944, whose data are in OpenNeuro ds004562.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md. The dataset's files were not looked at.
#
# TEXT READ: the version of record as served by PubMed Central (PMC10562562, JATS flattened to text),
# main text with Methods and figure legends. The article cites no supplement. The figures themselves
# were not available (no PDF), so nothing here is read off an image. The extracted text has lost the
# displayed equations (the erasing-speed formula and the three transformation matrices); the speed is
# defined in words in Methods, Task performance, and computed in the code.
#
# CODE READ: github.com/YJ-0000/Multi-context_Representation_during_VisuomotorAdaptation, commit
# 81be0e3ae13344b284fac5c7fc0de5e78a1069d5 (MATLAB, SPM12, CONN, The Decoding Toolbox). It holds the
# stimulus script, the behavioural analysis and its tests, the preprocessing, both first-level models,
# every decoding design and the group-level SPM models. It does NOT hold the TFCE step, the FDR step,
# any ROI extraction or ROI test, or any atlas or region labelling. It also holds the participants'
# behavioural result files (.mat); these were not opened.
#
# DATA THE PAPER USED: 23 right-handed adults scanned, one excluded for an incomplete scan, 22
# analysed (the code drops the 16th subject). Day 1 was behaviour in a mock scanner, day 2 one fMRI run
# (3 T Siemens Verio, TR 2.3 s, 3 mm voxels) with a 1 mm T1 image. Each day had 15 blocks, five each of
# rotation -90, rotation +90 and mirror-reversal. A block was an 8 s preparation stimulus, 17 erasing
# trials (up to 3.5 s, 6 s interval; leftward, rightward, upward, downward) and a 4 s score screen.
# Variables are dots erased and duration per trial, cursor trajectories, and BOLD. The code reads an
# events table per day with onset, duration, trial_type, session_number, session_type,
# stimulus_direction and number_ErasedDot, and reads the trajectories from the raw .mat files.
# The code calls a block a "session".
#
# SHARED METHODS. Criteria cite these by letter.
#   S. Erasing speed. Per trial, dots erased divided by duration in seconds (Methods, Task
#      performance; Step1_Behavior_analysis.m). A participant's value for a context is the mean over
#      all its trials that day. For the behavioural tests the code keeps the outlier trials of O; for
#      every group model of brain maps it leaves them out. The Methods do not say, so the code is
#      followed in both places. Rotation performance is the mean of the two rotation contexts' values.
#   O. Outlier trials. Methods, Mass-univariate analysis: trials in which the cursor moved further than
#      1.5 line lengths (168 pixels). The code measures displacement from the screen centre, where the
#      cursor starts. Main result: any sample with Euclidean displacement above 168 pixels, all 17
#      trials. Variant, as the code has it: the square root of the MEAN of the squared x and y
#      displacements above 168 (so about 238 pixels Euclidean), in trials 1 to 15 only. If the main
#      rule leaves a block with no valid trial for a direction (the code stops with an error there),
#      the paper gives no rule; that block and direction is then left out of training and test.
#   P. Preprocessing. Methods, MR imaging and pre-processing; Step2_fmri02_Preprocess.m. SPM12 realign
#      and unwarp without field map, slice timing to the middle of the TR, unified segmentation of the
#      coregistered T1 image. Univariate images are normalized to 2 mm and smoothed at 8 mm FWHM;
#      decoding images stay in native space, smoothed at 2 mm. Outlier scans by ART in CONN
#      (framewise displacement above 0.9 mm or global signal change above 5 SD).
#   G. First-level models. Box-cars convolved with the canonical HRF, high-pass 128 s, AR(1), six motion
#      parameters with their gradients, one regressor per outlier scan and one per outlier trial
#      (Methods; AR(1) and no derivatives from the code).
#      G1, univariate (Step2_fmri04): one erasing regressor per context, preparation, score and block
#      end. The code adds a parametric modulator of the preparation regressor (context switch or not)
#      that the Methods do not mention; without it is the main result, with it a variant.
#      G2, decoding (Step3_mvpa01): per block, four erasing regressors (one per visual direction), one
#      for the first trial (not used), and preparation, score and block end.
#   D. Decoding. The Decoding Toolbox, LIBSVM support vector machine, searchlight of 9 mm radius
#      (3 voxels) over the whole brain, on G2 betas (Methods, Multivariate decoding analysis 1). From
#      the code and the toolbox defaults it keeps: linear kernel, C = 1, min0max1 scaling over all
#      data, the first-level brain mask. Accuracies are averaged over all training-test pairs (and
#      folds), chance (50%) is subtracted, and the map is normalized to 2 mm and smoothed at 8 mm.
#   T. Group maps. One map per participant, n = 22, SPM12 intracranial mask (code), one-sided t, TFCE
#      with 5000 permutations of the maximum TFCE value, pFWE < 0.05 over the whole brain (Methods).
#      OPEN: the TFCE program and its parameters. E = 0.5 and H = 2, the values of the reference the
#      Methods cite (Smith and Nichols, 2009), with no variance smoothing, are used as the standard
#      choice. OPEN, for models with covariates: how permutation treats them. Readings (a)
#      Freedman-Lane, (b) Draper-Stoneman (permute the tested regressor only). The random seed is open
#      and is a standard choice.
#   R. Regions. OPEN: the paper names no atlas and no rule for saying that a region is "found", and gives
#      no coordinates. Atlas readings: (a) Harvard-Oxford cortical and subcortical maximum-probability
#      maps with the AAL cerebellum, the atlas that ships with CONN, which the paper uses, and whose
#      names the paper's match (occipital pole, superior and inferior lateral occipital cortex, frontal
#      pole, temporal pole); (b) AAL. Presence readings: (i) at least one significant voxel in the
#      region, (ii) at least one local maximum of the significant map in the region. Best supported are
#      (a) and (i), as the figures label coloured areas. Either hemisphere counts, since the text gives
#      no side. Region definitions under (a): OP occipital pole; LOC lateral occipital cortex; S1
#      postcentral gyrus; M1 precentral gyrus; SMA juxtapositional lobule; SPL superior parietal
#      lobule; SMG supramarginal gyrus; PPA (the paper's posterior parietal area) SPL, SMG, angular
#      gyrus and precuneus; ACC anterior cingulate; SFG superior frontal gyrus; DLPFC middle frontal
#      gyrus; IFG inferior frontal gyrus; MTG middle temporal gyrus; temporal area superior, middle or
#      inferior temporal gyrus (the labels of Figure 7); TP temporal pole; BG caudate, putamen and
#      pallidum. PM (premotor) has no label of its own in either atlas: readings (1) the precentral
#      gyrus, as Figure 5 pools the motor areas, (2) lateral area 6 of the Juelich atlas.
#
# JUDGING LISTS OF REGIONS. The paper's lists are prose. Unless a criterion says otherwise, such a claim
# is reproduced when every listed region is found, partially reproduced when at least half are, and not
# reproduced otherwise. This counting rule, and every other cut-off marked "set here", is this file's
# and not the paper's.
#
# CODE AGAINST TEXT, other points: the regression on rotation performance uses the SUM of the two
# contexts' means, not their mean, which leaves t unchanged; the univariate regression script
# (Step2_fmri06) uses rotation performance for the mirror context too, where the text says mirror
# performance.
schema_version: 2
paper: doi:10.3389/fnhum.2023.1221944
claims:
- id: fig4a-speed-by-context
  statement: >-
    The average erasing speed was 1.7 dots per second in the rotation contexts and 2.4 dots per
    second in the mirror-reversal context.
  source: Results, Behavior results, paragraph 1; Figure 4A
  quote: >-
    with an average erasing speed of 1.7 dots per second for the rotation contexts (i.e., −90° and
    +90°) and 2.4 dots per second for the mirror-reversal context
  expected:
  - quantity: mean erasing speed, rotation contexts
    value: 1.7
    tolerance: 0.17
    unit: dots/s
  - quantity: mean erasing speed, mirror-reversal context
    value: 2.4
    tolerance: 0.24
    unit: dots/s
  criterion: >-
    Speed as in S, averaged over the 22 participants (Figure 4A legend, subject-averaged). The sentence
    does not say which day the numbers belong to. Readings (a) day 2, (b) day 1, (c) the mean of both
    days. Reproduced when both values are within tolerance under one reading, partially reproduced
    when only one value is under every reading.
- id: fig4a-day2-improvement
  statement: >-
    Task performance (erasing speed) was slightly higher on the second day than on the first.
  source: Results, Behavior results, paragraph 1; Figure 4A
  quote: >-
    Participants exhibited a slight improvement in task performance (i.e., erasing speed) on the
    second day compared to the first day
  criterion: >-
    Speed as in S, subject-averaged per context and day (Figure 4A). The paper reports no test of the
    difference, so its direction is judged. Open is whether the improvement is meant (a) for
    each of the three contexts or (b) for the mean over the contexts. Reproduced when the day 2 mean
    exceeds the day 1 mean. The size of the difference and a paired Wilcoxon signed-rank test, the
    test the paper uses for its other comparisons of speed, are shown and not judged.
- id: fig4a-rotations-comparable
  statement: >-
    Performance in the -90 and +90 rotation contexts did not differ significantly on either day, and
    was more alike on day 2 than on day 1.
  source: Results, Behavior results, paragraph 1; Figure 4A
  quote: >-
    The task performance of the two rotation contexts became more comparable on the second day than the
    first day (−90° vs. +90°–day 1: p~0.1886, day 2: p~ 0.9870, Wilcoxon signed-rank test)
  statistics:
  - about: rotation -90 against rotation +90, day 1
    test: Wilcoxon signed-rank test
    p: 0.1886
    n: 22 participants
  - about: rotation -90 against rotation +90, day 2
    test: Wilcoxon signed-rank test
    p: 0.9870
    n: 22 participants
  criterion: >-
    Two-sided paired Wilcoxon signed-rank test on the participants' mean speeds (S), per day, as in
    Step1_Behavior_analysis.m (signrank). Reproduced when neither day gives p < 0.05 and the day 2 p
    is larger than the day 1 p; partially reproduced when neither is significant but the order is
    reversed; not reproduced when either is significant. The paper states no alpha for
    these tests; 0.05 is its level everywhere else. The median differences are reported.
- id: fig4a-mirror-faster
  statement: >-
    Performance was significantly higher in the mirror-reversal context than in either rotation
    context on both days.
  source: Results, Behavior results, paragraph 1; Figure 4A
  quote: >-
    the task performance of the mirror-reversal context was significantly higher than the rotation
    contexts on both days
  statistics:
  - about: rotation -90 against mirror, day 1
    test: Wilcoxon signed-rank test
    p: 0.0002
    n: 22 participants
  - about: rotation -90 against mirror, day 2
    test: Wilcoxon signed-rank test
    p: 0.0017
    n: 22 participants
  - about: rotation +90 against mirror, day 1
    test: Wilcoxon signed-rank test
    p: 0.0010
    n: 22 participants
  - about: rotation +90 against mirror, day 2
    test: Wilcoxon signed-rank test
    p: 0.0012
    n: 22 participants
  criterion: >-
    The same test and values as fig4a-rotations-comparable, for the four comparisons. Reproduced when
    all four give p < 0.05 with the mirror context faster, partially reproduced when two or three do
    (cut-off set here). The p-values are shown beside the paper's.
- id: fig4a-performance-above-zero
  statement: >-
    Erasing speed exceeded zero in all three contexts, which the paper takes to show that participants
    moved the cursor effectively in the designated direction.
  source: Results, Behavior results, paragraph 1; Figure 4A
  quote: >-
    The task-performance measure exceeding zero for all three contexts signifies that the participants
    effectively moved the mouse cursor in the designated direction during each visuomotor-adaptation
    context
  criterion: >-
    Subject-averaged speed (S) per context and day with its 95% confidence interval (Figure 4A legend),
    computed in the code as 1.96 times the SD over participants divided by the square root of 22.
    Reproduced when the lower bound is above zero for all three contexts on both days.
- id: fig4b-trajectories-follow-direction
  statement: >-
    In all contexts the cursor trajectories generally followed the direction required for erasing.
  source: Results, Behavior results, paragraph 1; Figure 4B
  quote: >-
    for all task contexts, it was observed that they generally adhered to the requisite directional
    trajectory for erasing, indicating effective movement in the intended direction
  criterion: >-
    The paper shows this by plotting every participant's cursor trajectories in screen coordinates,
    coloured by visual direction, and gives no measure. The plot is redrawn as in
    Step1_Behavior_analysis.m (positions relative to the screen centre, outlier trials of O left out),
    for both days. Measure set here, since the paper has none: per trial, the angle from the start to
    the last cursor position, assigned to the nearest of the four directions. Reproduced when, in each
    context on day 2, more than half of the trials of every visual direction are assigned to
    that direction; partially reproduced when this holds in one or two contexts. Day 1 is shown.
- id: fig5a-erasing-activation
  statement: >-
    During erasing, BOLD activation increased significantly in all three contexts in the lateral
    occipital cortex, primary sensory and motor areas, premotor area, SMA, posterior parietal area,
    basal ganglia, cerebellum and DLPFC.
  source: Results, BOLD activation during erasing and preparation periods, paragraph 1; Figure 5A
  quote: >-
    Within all three visuomotor-adaptation contexts (−90°, +90°, and mirror), there was a significant
    increase in BOLD activation in various visuomotor areas during erasing ... These areas encompass
    the lateral occipital cortex (LOC) (comprising superior and inferior parts), primary sensory area
    (S1), primary motor area (M1), premotor area (PM), supplementary motor area (SMA), posterior
    parietal area (PPA) ... basal ganglia (BG), cerebellum, and dorsolateral prefrontal cortex (DLPFC)
  statistics:
  - test: one-sided group t-test, cluster-level, random-field theory, uncorrected voxel threshold p < 0.001
    p: 0.05
    p_relation: "<"
    corrected: family-wise error over the whole brain
    n: 22 participants
  criterion: >-
    P, O and G1, then a one-sample t-test per context on the participants' erasing contrast images
    against the implicit baseline (Methods, Mass-univariate analysis; Step2_fmri05), one-sided, voxel
    p < 0.001 and cluster-level pFWE < 0.05 by random-field theory. Regions as in R (LOC, S1, M1, PM,
    SMA, PPA, BG, cerebellum, DLPFC), judged in each context by the counting rule of the
    header; the claim takes the weakest of the three outcomes.
- id: fig5a-contexts-alike
  statement: >-
    The regions activated during erasing did not differ notably between the three contexts.
  source: Results, BOLD activation during erasing and preparation periods, paragraph 1; Figure 5 legend
  quote: >-
    Notable differences were not observed between the activated regions across the
    visuomotor-adaptation contexts.
  depends_on:
  - fig5a-erasing-activation
  criterion: >-
    The paper reports no test between contexts; it compares the three thresholded maps of
    fig5a-erasing-activation by eye, and its legend calls them identical. Judged on the same
    comparison. For the nine regions listed there, each context's map either does or does not
    include the region (R). Reproduced when the three contexts include the same regions, partially
    reproduced when they differ in one or two, not reproduced otherwise (cut-offs set here). The Dice
    overlap of each pair of maps is reported and not judged.
- id: fig5b-preparation-activation
  statement: >-
    During the preparation period activation largely coincided with that during erasing, covering LOC,
    S1, M1, premotor area, SMA, posterior parietal area, anterior cingulate cortex and occipital pole.
  source: Results, BOLD activation during erasing and preparation periods, paragraph 2; Figure 5B
  quote: >-
    the activation region ... largely coincided with the activated region during task performance,
    encompassing LOC, S1, M1, PM, SMA, PPA, anterior cingulate cortex (ACC), and occipital pole (OP)
  statistics:
  - test: one-sided group t-test, cluster-level, random-field theory, uncorrected voxel threshold p < 0.001
    p: 0.05
    p_relation: "<"
    corrected: family-wise error over the whole brain
    n: 22 participants
  criterion: >-
    As fig5a-erasing-activation, on the contrast of the single preparation regressor of G1 (all
    contexts together), with the code's context-switch modulator as a variant. Regions as in R (LOC,
    S1, M1, PM, SMA, PPA, ACC, OP), judged by the counting rule of the header. The share of its
    significant voxels that are also significant during erasing is reported.
- id: fig5b-preparation-versus-erasing
  statement: >-
    Compared with erasing, significant activation during preparation was substantially reduced or
    absent in the DLPFC, basal ganglia and cerebellum, and was greater in the occipital pole.
  source: Results, BOLD activation during erasing and preparation periods, paragraph 2; Figure 5
  quote: >-
    The major distinction was the substantially reduced or absence of significant activation in the
    DLPFC, BG, and cerebellum, while the OP exhibited more significant activation
  depends_on:
  - fig5a-erasing-activation
  - fig5b-preparation-activation
  criterion: >-
    The paper compares the thresholded maps of the two claims it depends on and reports no direct
    test. Regions as in R. Open is what "reduced" and "more" are measured by. Readings (a) the number of
    significant voxels in the region, (b) the largest t in the region. The erasing map is that of the
    +90 context, the one Figure 5A shows; the other two are variants. Reproduced when the measure is
    lower in preparation in DLPFC, BG and cerebellum and higher in OP, partially reproduced when that
    holds for OP and at least one of the three, or for all three and not OP.
- id: fig6-visual-direction-occipital
  statement: >-
    Visual direction, independent of movement direction and context, was decoded from the occipital
    area (occipital pole and lateral occipital cortex).
  source: >-
    Results, Decoding results for visual, movement, and task-context representations, paragraph 1;
    Figure 6
  quote: >-
    we found that the visual directions (i.e., visual representation) were decoded from the occipital
    area (p FWE < 0.05, corrected for the whole brain, n = 22, one-sided, TFCE)
  statistics:
  - test: one-sided group t-test, TFCE, 5000 permutations
    p: 0.05
    p_relation: "<"
    corrected: family-wise error over the whole brain
    n: 22 participants
  criterion: >-
    P, O, G2, D and T. Up against down, or left against right, visual direction is trained in one
    context and tested in another, for the 12 pairs of Figure 2A in which the movement directions
    differ between training and test. In Step3_mvpa02_VisualLevel01 these are left-right between each
    rotation and mirror (4), up-down between each rotation and mirror (4), and left-right and up-down
    between the two rotations (4); all five blocks of a context are used. Reproduced when OP or LOC
    (R) has significant voxels and most significant voxels lie in the occipital lobe; partially
    reproduced when OP or LOC has significant voxels and most lie elsewhere ("most" set here).
- id: fig7-movement-direction-regions
  statement: >-
    Movement direction, independent of visual direction and context, was decoded from many regions,
    including M1, basal ganglia, premotor area, cerebellum, supramarginal gyrus, DLPFC, ACC, temporal
    area and thalamus.
  source: >-
    Results, Decoding results for visual, movement, and task-context representations, paragraph 1;
    Figure 7
  quote: >-
    the movement directions were decoded from various brain regions (p FWE < 0.05, corrected for the
    whole brain, n = 22, one-sided, TFCE), such as M1, BG, PM, cerebellum, SMG (supramarginal gyrus),
    DLPFC, ACC, temporal area, and thalamus
  statistics:
  - test: one-sided group t-test, TFCE, 5000 permutations
    p: 0.05
    p_relation: "<"
    corrected: family-wise error over the whole brain
    n: 22 participants
  criterion: >-
    As fig6-visual-direction-occipital, with the betas labelled by hand-movement direction and the 12
    pairs of Figure 2B in which the visual directions differ (Methods, decoding analysis 2;
    Step3_mvpa03_MoveDirection01). The hand direction follows from the context, for example a leftward
    cursor is an upward hand movement at -90, a downward one at +90 and a rightward one in the mirror
    context. Regions as in R (M1, BG, PM, cerebellum, SMG, DLPFC, ACC, temporal area, thalamus),
    judged by the counting rule of the header.
- id: fig8-rotation-contexts-decoded
  statement: >-
    The two rotation contexts (-90 and +90) were distinguishable during erasing, independent of visual
    and movement direction, in regions including precuneus, SPL, SMG, basal ganglia, M1, SMA, ACC,
    middle temporal gyrus, temporal pole, hippocampus and cerebellum.
  source: >-
    Results, Decoding results for visual, movement, and task-context representations, paragraph 2;
    Figure 8
  quote: >-
    the two rotation contexts were significantly distinguishable in various regions of the brain, such
    as precuneus, superior parietal lobule (SPL), SMG, BG, M1, SMA, ACC, middle temporal gyrus (MTG),
    temporal pole (TP), hippocampus, and cerebellum
  statistics:
  - test: one-sided group t-test, TFCE, 5000 permutations
    p: 0.05
    p_relation: "<"
    corrected: family-wise error over the whole brain
    n: 22 participants
  criterion: >-
    P, O, G2, D and T. The classifier is trained on -90 against +90 with one visual (or movement)
    direction and tested with another, for the 8 pairs of Figure 3A, which
    Step3_mvpa04_TaskContext_CV01 lists. Each pair is split into five folds that leave out the nth
    block of each context from training and test on those two blocks (Methods, decoding analysis 3;
    the code pairs blocks by order of occurrence). Regions as in R (the eleven of the statement),
    judged by the counting rule of the header.
- id: rotation-vs-mirror-no-whole-brain-result
  statement: >-
    Decoding rotation against mirror contexts during erasing gave no significant result in the
    whole-brain analysis that controls for the performance difference.
  source: >-
    Results, Decoding results for visual, movement, and task-context representations, paragraph 2
  quote: >-
    we could not find any significant result for the decoding analysis for rotation vs. mirror
  criterion: >-
    A claim of absence. P, O, G2 and D for the 16 pairs of Figure 3B (-90 against mirror and +90
    against mirror), each split into five folds as in fig8-rotation-contexts-decoded
    (Step3_mvpa05_TaskContext_CV01). Group model as in T with a constant and the absolute difference
    between mean rotation and mean mirror performance (S), not centred; the test is on the constant,
    one-sided (Methods, decoding analysis 3; Step3_mvpa05_TaskContext_CV03). Reproduced when no voxel
    has pFWE < 0.05, not reproduced when any does. The largest t, its TFCE p and the t-test without the
    covariate are reported. The covariate readings of T apply.
- id: fig9-preparation-rotation-vs-mirror-op
  statement: >-
    From preparation-period activity, rotation and mirror contexts were distinguishable in the
    occipital pole.
  source: >-
    Results, Decoding results for visual, movement, and task-context representations, paragraph 3;
    Figure 9
  quote: >-
    we discovered that rotation and mirror contexts were distinguishable in OP (p FWE < 0.05, corrected
    for the whole brain, n = 22, one-sided, TFCE)
  statistics:
  - test: one-sided group t-test, TFCE, 5000 permutations
    p: 0.05
    p_relation: "<"
    corrected: family-wise error over the whole brain
    n: 22 participants
  criterion: >-
    P, O, G2, D and T on the preparation betas, one per block. Five leave-two-out folds (the nth block
    of each context) for -90 against mirror and five for +90 against mirror, averaged over the ten
    (Methods, decoding analysis 5; Step3_mvpa06_PreparePeriod04). The group test is a one-sample
    t-test with no covariate (Methods and Step3_mvpa06_PreparePeriod06). Reproduced when OP (R) has
    voxels with pFWE < 0.05.
- id: fig9-preparation-cerebellum-fdr
  statement: >-
    With weaker control for multiple comparisons (FDR), the cerebellum might also differentiate
    rotation from mirror contexts during preparation.
  source: >-
    Results, Decoding results for visual, movement, and task-context representations, paragraph 3;
    Figure 9
  quote: >-
    Figure 9 displays voxels with weak control for multiple comparisons (i.e., FDR < 0.05, corrected
    for the whole brain, n = 22, one-sided, TFCE). This suggests that the cerebellum might also
    differentiate between the rotation and mirror contexts during the preparation period.
  statistics:
  - test: one-sided group t-test, TFCE
    p: 0.05
    p_relation: "<"
    corrected: FDR over the whole brain
    n: 22 participants
  depends_on:
  - fig9-preparation-rotation-vs-mirror-op
  criterion: >-
    The group map of fig9-preparation-rotation-vs-mirror-op at FDR < 0.05. The paper does not say how
    the FDR is computed; Benjamini-Hochberg over the voxelwise uncorrected permutation p-values of the
    TFCE statistic is used as the standard choice. Reproduced when the cerebellum (R) has voxels at
    FDR < 0.05. Whether any also has pFWE < 0.05, which the paper does not find, is reported.
- id: preparation-rotations-not-decoded
  statement: >-
    From preparation-period activity, the two rotation contexts could not be distinguished anywhere in
    the brain.
  source: >-
    Results, Decoding results for visual, movement, and task-context representations, paragraph 3;
    Figure 9 legend
  quote: >-
    whereas no significant result was found for the two rotation contexts (−90° and +90°)
  criterion: >-
    A claim of absence. As fig9-preparation-rotation-vs-mirror-op, for -90 against +90 with five
    leave-two-out folds (Methods, decoding analysis 5; Step3_mvpa06_PreparePeriod01). Reproduced when no
    voxel has pFWE < 0.05, not reproduced when any does. The largest t and its p are reported.
- id: roi-op-rotation-vs-mirror-erasing
  statement: >-
    Within the occipital pole region found in the preparation data, rotation and mirror contexts were
    also distinguishable during erasing, with the performance difference controlled.
  source: >-
    Results, Decoding results for visual, movement, and task-context representations, paragraph 4
  quote: >-
    we found significant results in the OP (t = 2.7390, p = 0.0063, one-sided, ROI: the area in the OP,
    displaying significant decoding results from the preparation data, as shown in Figure 9 )
  statistics:
  - test: GLM with a constant and the absolute performance difference, t-test of the constant, one-sided
    statistic: t = 2.7390
    p: 0.0063
    n: 22 participants
  expected:
  - quantity: t of the constant regressor, occipital pole ROI
    value: 2.7390
    tolerance: 0.27
  depends_on:
  - fig9-preparation-rotation-vs-mirror-op
  criterion: >-
    Per participant, one accuracy-minus-chance value in the ROI from the erasing decoding of
    rotation-vs-mirror-no-whole-brain-result, then the two-regressor model of the same claim (Results,
    paragraph 4), covariate not centred. No code for this step is published. Open are (1) the ROI
    threshold, as Figure 9 shows two, readings (a) OP voxels with pFWE < 0.05, (b) OP voxels with FDR
    < 0.05; (2) the ROI value, readings (a) the mean over the ROI of the normalized and 8 mm smoothed
    map used in the group analyses, (b) the mean of the normalized map before smoothing. Reproduced
    when the constant is positive with one-sided p < 0.05 and t is within tolerance under one
    reading; partially reproduced when it is significant and t is outside tolerance under all. If
    the preparation analysis yields no OP voxels, the ROI does not exist and the claim cannot be
    tested as the paper did.
- id: roi-cerebellum-rotation-vs-mirror-erasing
  statement: >-
    Within the cerebellar region found in the preparation data, rotation and mirror contexts were also
    distinguishable during erasing, with the performance difference controlled.
  source: >-
    Results, Decoding results for visual, movement, and task-context representations, paragraph 4
  quote: >-
    and the cerebellum (t = 3.9781, p = 0.0004, one-sided, ROI: the area in the cerebellum, displaying
    significant decoding results from the preparation data, as shown in Figure 9 )
  statistics:
  - test: GLM with a constant and the absolute performance difference, t-test of the constant, one-sided
    statistic: t = 3.9781
    p: 0.0004
    n: 22 participants
  expected:
  - quantity: t of the constant regressor, cerebellum ROI
    value: 3.9781
    tolerance: 0.40
  depends_on:
  - fig9-preparation-cerebellum-fdr
  criterion: >-
    As roi-op-rotation-vs-mirror-erasing, with the ROI made of the cerebellar voxels with FDR < 0.05 in
    the preparation analysis, the only threshold at which the paper reports the cerebellum. The
    readings of the ROI value, the outcomes and the condition on an empty ROI are the same.
- id: fig10a-rotation-performance-negative-correlation
  statement: >-
    Across participants, mean rotation performance correlated negatively with the accuracy of decoding
    -90 against +90 in regions including premotor area, M1, SMA, superior frontal gyrus, ACC, DLPFC,
    middle temporal gyrus, temporal pole and cerebellum.
  source: >-
    Results, Task-context representation commonality correlates to task performance, paragraph 2;
    Figure 10A
  quote: >-
    we identified a negative correlation between mean rotation context performance and decoding accuracy
    of the two rotation contexts in various brain regions, such as PM, M1, SMA, SFG (superior frontal
    gyrus), ACC, DLPFC, MTG, TP, and cerebellum
  statistics:
  - test: one-sided group regression, TFCE, 5000 permutations
    p: 0.05
    p_relation: "<"
    corrected: family-wise error over the whole brain
    n: 22 participants
  criterion: >-
    P, O, G2 and D for the 8 pairs of Figure 3A WITHOUT the leave-two-block-out split, so each pair
    trains on all five blocks and tests on all five (Methods, decoding analysis 4;
    Step3_mvpa07_Commonality01). Group regression of the maps on day 2 mean rotation performance (S)
    with a constant (Step3_mvpa07_Commonality03), negative slope, one-sided, T. Regions as in R (PM,
    M1, SMA, SFG, ACC, DLPFC, MTG, TP, cerebellum), judged by the counting rule of the header.
- id: fig10b-mirror-performance-negative-correlation
  statement: >-
    Across participants, mirror performance correlated negatively with the accuracy of decoding rotation
    against mirror, with the performance difference controlled, in regions including OP, LOC, S1, M1,
    premotor area, SMA, posterior parietal area, basal ganglia, thalamus, hippocampus, temporal area,
    frontal pole and DLPFC.
  source: >-
    Results, Task-context representation commonality correlates to task performance, paragraph 2;
    Figure 10B
  quote: >-
    a negative correlation between mirror context performance and decoding accuracy for rotation vs.
    mirror contexts was observed in various brain regions, such as OP, LOC, S1, M1, PM, SMA, PPA, BG,
    thalamus, hippocampus, temporal area, frontal pole, and DLPFC
  statistics:
  - test: one-sided group regression with the absolute performance difference as covariate, TFCE, 5000 permutations
    p: 0.05
    p_relation: "<"
    corrected: family-wise error over the whole brain
    n: 22 participants
  criterion: >-
    As fig10a-rotation-performance-negative-correlation, for the 16 pairs of Figure 3B without the
    split (Step3_mvpa07_Commonality04). The regression has a constant, day 2 mean mirror performance and
    the absolute difference between mean rotation and mean mirror performance (Methods, decoding
    analysis 4; Step3_mvpa07_Commonality06); the test is on mirror performance, negative slope. The
    covariate readings of T apply. Regions as in R (the thirteen of the statement), judged by the
    counting rule of the header.
- id: fig10-no-positive-correlations
  statement: >-
    No significant positive correlation between task performance and context-decoding accuracy was found
    in either analysis.
  source: Figure 10 legend
  quote: Notably, no significant positive correlations were observed in this analysis.
  depends_on:
  - fig10a-rotation-performance-negative-correlation
  - fig10b-mirror-performance-negative-correlation
  criterion: >-
    A claim of absence. The two regressions of the claims it depends on, tested for a positive slope,
    one-sided, TFCE, pFWE < 0.05 over the whole brain. Reproduced when neither has a significant voxel,
    not reproduced when either does. The largest positive t and its p are reported for each.
- id: rotation-structure-regions
  statement: >-
    The superior and inferior frontal gyri, temporal pole and middle temporal gyrus showed the
    correlation for the two rotation contexts and not for rotation against mirror, even at a weak
    threshold, which the paper reads as a role in extracting the rotation structure.
  source: >-
    Discussion, Structural learning between task contexts with limited shared structure, paragraph 4;
    Figure 10
  quote: >-
    we then focused on areas that demonstrated a significant correlation in −90° vs. +90° decoding (p
    FWE < 0.05) as shown in Figure 10A and lacked significance in the rotation vs. mirror decoding as
    shown in Figure 10B , even with the weak control of multiple comparisons (FDR > 0.05). Areas such as
    SFG, IFG, TP, and MTG met these criteria
  depends_on:
  - fig10a-rotation-performance-negative-correlation
  - fig10b-mirror-performance-negative-correlation
  criterion: >-
    The two negative-slope maps of the claims it depends on, the first at pFWE < 0.05 and the second at
    FDR < 0.05 (computed as in fig9-preparation-cerebellum-fdr). Open is whether "areas" are compared
    (a) voxel by voxel, so that a region counts when it holds voxels significant in the first map and not
    in the second, or (b) as whole regions, so that it counts when it is found in the first map and
    has no significant voxel in the second. Regions as in R (SFG, IFG, TP, MTG), judged by
    the counting rule of the header.
- id: ppa-distinguishes-angle-without-correlation
  statement: >-
    The posterior parietal area (SPL and precuneus) distinguished the two rotation contexts but showed no
    negative correlation with rotation performance.
  source: >-
    Discussion, Differentiating rotation from mirror structure and distinguishing rotations angles,
    paragraph 3; Figures 8A and 10A
  quote: >-
    a notable difference was observed in the PPA (which includes SPL and precuneus) when comparing
    Figures 8A , 10A : This area significantly distinguishes the two rotation contexts but lacks a
    negative correlation concerning task performance
  depends_on:
  - fig8-rotation-contexts-decoded
  - fig10a-rotation-performance-negative-correlation
  criterion: >-
    The maps of the two claims it depends on, both at pFWE < 0.05, in SPL and precuneus (R).
    Reproduced when both regions have significant voxels in the decoding map and neither has any in the
    negative-correlation map; partially reproduced when this pattern holds in one of the two regions;
    not reproduced otherwise.
- id: four-direction-decoding-not-correlated-rotation
  statement: >-
    In the regions of Figure 10A, the accuracy of decoding the four directions within a rotation context
    did not correlate positively with performance in that context.
  source: Discussion, Structural learning in visuomotor adaptation, paragraph 3
  quote: >-
    we found no significant positive correlation in ROI analysis at the same brain areas (correlation
    between decoding accuracy of the four directions within each ROI in −90° context and mean −90°
    context performance: p > 0.2 for all ROIs; correlation between decoding accuracy of the four
    directions within each ROI in +90° context and mean +90° context performance: p > 0.1 for all ROIs
  statistics:
  - about: rotation -90 context, every ROI
    test: correlation across participants
    p: 0.2
    p_relation: ">"
    n: 22 participants
  - about: rotation +90 context, every ROI
    test: correlation across participants
    p: 0.1
    p_relation: ">"
    n: 22 participants
  depends_on:
  - fig10a-rotation-performance-negative-correlation
  criterion: >-
    A claim of absence. The Methods do not describe this decoding; Step3_mvpa08_FourDirection1 does. Per
    context, a four-class searchlight (left, right, up, down; chance 25%) on G2 betas as in D,
    leave-one-block-out over five blocks, then normalized and smoothed. ROIs are the clusters
    of Figure 10A. The ROI value is open, with the two readings of roi-op-rotation-vs-mirror-erasing. It
    is regressed on the participants' day 2 mean speed in the same context, outlier trials left out
    (Step3_mvpa08_FourDirection3). The paper does not say whether p is one-sided or two-sided; the
    one-sided test for a positive slope is used, as "no significant positive correlation" is the
    claim, and the two-sided p is shown. Reproduced when no ROI has p < 0.05 in either context, not
    reproduced when any does. The smallest p per context is shown beside the paper's bounds. If Figure
    10A yields no cluster, the claim cannot be tested as the paper did.
- id: bold-not-correlated-rotation
  statement: >-
    In the regions of Figure 10A, mean BOLD signal in the rotation contexts did not correlate negatively
    with rotation performance.
  source: Discussion, Structural learning in visuomotor adaptation, paragraph 4
  quote: >-
    we found no significant negative correlation in ROI analysis at the frontal area (correlation
    between mean BOLD signal within each ROI in −90° context and mean rotation performance: p > 0.2 for
    all ROIs; correlation between mean BOLD signal within each ROI in +90° context and mean rotation
    performance: p > 0.5 for all ROIs
  statistics:
  - about: rotation -90 context, every ROI
    test: correlation across participants
    p: 0.2
    p_relation: ">"
    n: 22 participants
  - about: rotation +90 context, every ROI
    test: correlation across participants
    p: 0.5
    p_relation: ">"
    n: 22 participants
  depends_on:
  - fig10a-rotation-performance-negative-correlation
  criterion: >-
    A claim of absence. Per participant and rotation context, the mean over the ROI of the erasing
    contrast image of G1 (the images Step2_fmri06 regresses on performance), regressed on day 2 mean
    rotation performance (S). Open is which ROIs are meant, as the sentence says "at the frontal area"
    and gives the mask as the clusters of Figure 10A. Readings (a) every cluster, (b) the clusters with
    voxels in the frontal lobe. Sidedness is not stated; the one-sided test for a negative slope is
    used, and the two-sided p is shown. Reproduced when no ROI has p < 0.05 in either context, not
    reproduced when any does. The smallest p per context is shown beside the paper's bounds. If Figure
    10A yields no cluster, the claim cannot be tested as the paper did.
- id: mirror-alternative-explanations-absent
  statement: >-
    In the regions of Figure 10B, neither the accuracy of decoding the four directions in the mirror
    context nor the mean BOLD signal in that context correlated significantly with mirror performance.
  source: >-
    Discussion, Structural learning between task contexts with limited shared structure, paragraph 1
  quote: >-
    we could not find any significant voxel in the correlation analysis between decoding accuracy of the
    four directions in mirror context and mean mirror context performance and the correlation analysis
    between the mean BOLD signal in mirror context and mean mirror context performance
  depends_on:
  - fig10b-mirror-performance-negative-correlation
  criterion: >-
    A claim of absence. Two voxelwise regressions on day 2 mean mirror performance (S) with a constant,
    of the mirror-context four-direction maps (made as in four-direction-decoding-not-correlated-rotation)
    and of the mirror erasing contrast images of G1. Test as the paper states it: voxel p < 0.001,
    cluster-level pFWE < 0.05 by random-field theory, one-sided, corrected within one mask of all areas
    significant in Figure 10B. The direction is that of the explanation being tested, positive for
    the four-direction accuracy and negative for BOLD (Discussion, Structural learning in visuomotor
    adaptation, paragraphs 3 and 4); the other direction is shown. Reproduced when neither has a
    significant cluster, not reproduced when either does. The code's BOLD regression
    (Step2_fmri06) uses rotation performance here; the text is followed and the code is a variant. If
    Figure 10B yields no voxel, the claim cannot be tested as the paper did.
- id: context-regions-overlap-visual-movement
  statement: >-
    The regions related to task context (Figures 8 to 10) overlapped largely with the regions
    representing visual direction (Figure 6) or movement direction (Figure 7).
  source: >-
    Discussion, The indication of interplay between context representation and other levels of
    representation, paragraph 1; Figures 6 to 10
  quote: >-
    the regions highlighted in Figures 8 – 10 , which display these context-related areas, demonstrate
    significant overlap with either the visual representation areas depicted in Figure 6 or the movement
    representation areas depicted in Figure 7
  depends_on:
  - fig6-visual-direction-occipital
  - fig7-movement-direction-regions
  - fig8-rotation-contexts-decoded
  - fig9-preparation-rotation-vs-mirror-op
  - fig10a-rotation-performance-negative-correlation
  - fig10b-mirror-performance-negative-correlation
  criterion: >-
    The paper compares the figures and reports no measure or test of overlap. All maps at pFWE < 0.05.
    Readings (a) voxels, the share of the voxels significant in any of Figures 8, 9, 10A or 10B that are
    also significant in Figure 6 or 7; (b) regions, the share of the regions (R) found in any of the
    first maps that are also found in Figure 6 or 7. Reproduced when the share is above one half, the
    plain meaning of the abstract's "largely overlapped" (cut-off set here). The share per figure is
    reported.
- id: movement-regions-match-activated-regions
  statement: >-
    The regions from which movement direction was decoded were consistent with those activated during the
    task, visual areas excluded, for example M1, premotor area, SMA, posterior parietal area, basal
    ganglia and cerebellum.
  source: >-
    Discussion, The indication of interplay between context representation and other levels of
    representation, paragraph 3; Figures 5A and 7
  quote: >-
    the movement representation (i.e., the direction of hand movement) can be decoded across a range of
    brain areas, and these areas demonstrate a notable consistency with BOLD-activated brain areas during
    task performance (excluding visual areas): e.g., M1, PM, SMA, PPA, BG, and cerebellum
  depends_on:
  - fig5a-erasing-activation
  - fig7-movement-direction-regions
  criterion: >-
    The paper compares the maps by region name and reports no test. A region counts when it is found (R)
    both in the movement-direction map of Figure 7 and in the erasing map of Figure 5A (the +90 context,
    the one shown). Regions M1, PM, SMA, PPA, BG and cerebellum, judged by the counting rule of the
    header.
EOF
python tools/claims_check.py claims/song-2023.yaml paper/10.3389-fnhum.2023.1221944.txt
grep -nE "—|\brather\b" claims/song-2023.yaml; git status --short
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/song-2023.yaml'))['claims']
ids={c['id'] for c in d}
print(len(d),[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')],[x for c in d for x in c.get('depends_on',[]) if x not in ids])
E
grep -n "authors\|Song\|Shin" papers/manifest.yaml | grep -i -A2 song | head; grep -n "largely overlapped" paper/*.txt | cut -c1-40
```

Result: not kept, because it reads the paper's text.

**Agent**

All quotes pass. Two wording fixes remain: I had expanded the authors' surnames from initials, which the text doesn't support, and one partial-outcome sentence is unclear.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/song-2023.yaml'; s=open(p).read()
for a,b in [("# Claims for Song, Shin, Kim & Jeong (2023), Frontiers","# Claims for Song et al. (2023), Frontiers"),
("partially reproduced\n    when only one value is under every reading.","partially reproduced\n    when no reading puts both within tolerance but at least one puts one of them there.")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
E
python tools/claims_check.py claims/song-2023.yaml paper/10.3389-fnhum.2023.1221944.txt; ls -la scripts | head -4
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/song-2023.yaml` with 29 claims; the quote checker reports 0 problems. I did not commit anything.

**Text read**
- I read the version of record as served by PubMed Central (PMC10562562), including Methods and figure legends. The article cites no supplement.
- There was no PDF, so no claim is read off a figure image.
- I read the authors' code at commit `81be0e3`. The behavioural result files in that repository were not opened, and neither was the dataset.

**Counts**

| | Claims |
|---|---|
| Total | 29 |
| With a quote | 29 |
| With statistics | 15 |
| With a criterion | 29 |
| With expected values | 3 |

**Details the paper leaves open, with the readings named**
- **Erasing speeds of 1.7 and 2.4 dots/s:** the day is not stated. Readings are day 2, day 1, or the mean of both.
- **Day 2 improvement:** it may mean each context or the mean over contexts.
- **Region names:** no atlas, coordinates or rule for "found" is given.
  - The atlas is either Harvard-Oxford with the AAL cerebellum, or AAL.
  - A region is found by any significant voxel, or by a local maximum.
  - The premotor area is either the precentral gyrus or Juelich area 6.
- **Whole-brain correction (TFCE):** the program and parameters are not given, so I used the cited reference's values as a standard choice. For models with covariates, the permutation scheme is Freedman-Lane or Draper-Stoneman.
- **FDR method:** not stated. I named Benjamini-Hochberg as the standard choice.
- **Region-of-interest tests:**
  - The occipital threshold is family-wise error or FDR.
  - The value is averaged from smoothed or unsmoothed maps.
  - The BOLD check uses all clusters or only the frontal ones.
  - One- or two-sided testing is not stated for the Discussion correlations; the criteria use one-sided tests and show both.
- **Map comparisons:** the preparation-versus-erasing difference is by voxel count or peak t. Overlap and "rotation structure" areas are compared by voxel or by region.

**Where the code departs from the Methods**
- **Outlier trials:** the code's distance formula allows about 238 pixels, not 168, and it checks only trials 1 to 15 of 17. The criteria follow the Methods, with the code as a variant.
- **Preparation regressor:** the code adds a context-switch modulator that the Methods do not mention. This is also a variant.
- **Mirror BOLD regression:** the code uses rotation performance where the text says mirror performance. The criterion follows the text.

**Missing from the paper or its code**
- The code has no TFCE, FDR, region-of-interest or region-labelling step.
- The extracted text lost the erasing-speed formula. The Methods' wording and the code both define it.
- The paper gives no measure for trajectory adherence or map overlap, and no test for the similarity between contexts. The cut-offs for these, and the rule for counting listed regions, are mine and are marked as such in the file.

## End of run

23 turns, 4 minutes, $2.10 at API prices, result: success.
