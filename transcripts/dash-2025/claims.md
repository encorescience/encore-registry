# dash-2025 · claims · run 53319718147

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py; grep -rl ds006502 --include=* . | head
```

Result: not kept, because it reads the paper's text.

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 432 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## .*[Rr]eader/{p=1} p' docs/protocol.md | head -c 24000; ls -la paper; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json papers/match/openneuro-ds006502.yaml papers/datasets/dash-2025.yaml; grep -n -B3 -A12 ds006502 papers/manifest.yaml targets/openneuro.json | head -80; ls claims | head -50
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
[... 444 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*.txt; head -c 30000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -v '^$' paper/*.txt > $TMPDIR/p.txt; wc $TMPDIR/p.txt; echo $TMPDIR; grep -n -i -E 'github|zenodo|openneuro|supplement|Source data' $TMPDIR/p.txt | cut -c1-300
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.102475.txt",
 "limit": 130,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.102475.txt",
 "offset": 131,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sS -m 30 "https://api.github.com/users/hcps-ninds/repos?per_page=100" | grep -E '"(full_name|description|pushed_at|message)"'; curl -sS -m 30 "https://api.github.com/orgs/hcps-ninds/repos" | grep -E '"(full_name|message)"'; curl -sS -m 30 -o /dev/null -w '%{http_code}\n' https://github.com/hcps-ninds
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sSL -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12431778/fullTextXML" -o eu.xml; ls -l eu.xml; grep -oE '(xlink:href="[^"]*(github|softwareheritage|swh)[^"]*")|<supplementary-material.{0,300}' eu.xml | head -20
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q https://github.com/hcps-ninds/SequenceActionRepresentationsContextualizeDuringEarlySkillLearning.git r && cd r && git log --oneline | head && git rev-parse HEAD && git ls-files | head -200 && git ls-files | wc -l && du -sh . && cat README* | head -150
```

```
11d27bc Update Readme
bb4e249 elife codes
fead6b8 Initial commit
11d27bc37017e6073e9cf44bf80d0e8856fecc64
README.md
do_HeadnSourceModel.m
do_KP_decoding_ROI_post.m
do_KP_decoding_hybrid_ROI_post.m
do_KP_decoding_hybrid_ROI_post_FS_forward.m
do_KP_decoding_hybrid_ROI_post_forward.m
do_KP_decoding_parcel_post.m
do_KP_decoding_sensor_post.m
do_KP_decoding_voxel_post.m
do_MEG_preprocessing.m
do_contextualization.m
do_gaze_analysis.m
do_rank_estimation.m
get_MEG_feat.m
get_behav_data.m
get_kp_MEG_data.m
[... 56 more lines not kept]
```

**Agent**

The paper's code is at the archived commit (11d27bc). Reading the scripts that fix contextualization, behaviour and decoding.

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; wc -l *.m; cat do_contextualization.m get_behav_data.m | head -c 29000
```

```
114 do_HeadnSourceModel.m
  165 do_KP_decoding_ROI_post.m
  195 do_KP_decoding_hybrid_ROI_post.m
  229 do_KP_decoding_hybrid_ROI_post_FS_forward.m
  220 do_KP_decoding_hybrid_ROI_post_forward.m
  140 do_KP_decoding_parcel_post.m
  151 do_KP_decoding_sensor_post.m
  118 do_KP_decoding_voxel_post.m
   45 do_MEG_preprocessing.m
  289 do_contextualization.m
   62 do_gaze_analysis.m
   80 do_rank_estimation.m
   39 get_MEG_feat.m
   52 get_behav_data.m
   73 get_kp_MEG_data.m
   73 get_kp_MEG_data_post.m
   59 get_op_MEG_data.m
   52 get_parcel_data.m
  175 get_source_data.m
   57 getcm.m
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; cat do_KP_decoding_hybrid_ROI_post.m get_kp_MEG_data_post.m | head -c 29000
```

```
function do_KP_decoding_hybrid_ROI_post(SubjectID)

addpath '/path/to/main_dir/'
source = get_source_data(SubjectID);
source_data = source.avg.mom;
clear source

source_data_left = source_data(1:length(source_data)/2);
source_data_right = source_data(length(source_data)/2+1:end);

addpath /path/to/FieldTrip/
ft_defaults

atlas_left = ft_read_atlas(['/path/to/freesurfer/' SubjectID '/workbench/' ...
    sprintf('%s.L.aparc.a2009s.8k_fs_LR.label.gii',SubjectID)]);
ind_left= atlas_left.parcellation;

atlas_right = ft_read_atlas(['/path/to/freesurfer/' SubjectID '/workbench/' ...
    sprintf('%s.R.aparc.a2009s.8k_fs_LR.label.gii',SubjectID)]);
ind_right = atlas_right.parcellation;
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; cat get_op_MEG_data.m get_MEG_feat.m get_parcel_data.m get_source_data.m do_MEG_preprocessing.m getcm.m | head -c 29500
```

```
function [kp_MEG_data, labels] = get_op_MEG_data(MEG_data,...
                                       kp,...
                                       kp_idx,...
                                       op,...
                                       stimulus_duration)
% MEG_Data =   nsensors x nsamples
% get kp, kp_idx, op using get_behav_data.m

nTrials = length(kp_idx);

stimdur = stimulus_duration;
c1=1; c2=c1; c3=c2; c4=c3; c5=c4;

for t = 1:nTrials
    for i = 1:length(kp{t})
        if isnan(kp_idx{t,1}(i))
            break
        elseif kp{t,1}(i) ==1
                data1(c1,:,:) = MEG_data(:,kp_idx{t,1}(i):kp_idx{t,1}(i)+stimdur); % execution only
                % data1(c1,:,:) = MEG_data(:,kp_idx{t,1}(i)-stimdur+1:kp_idx{t,1}(i)+stimdur); 
[... 408 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; cat do_KP_decoding_parcel_post.m do_gaze_analysis.m; sed -n 60,229p do_KP_decoding_hybrid_ROI_post_FS_forward.m
```

```
function do_KP_decoding_parcel_post(SubjectID)

load('/path/to/behav_data.mat');
load('/path/to/rest_start_data.mat');
load('/path/to/labels.mat');

addpath /path/to/parcels
addpath /path/to/codes

tr_dur = 6000;
nTrials = 36;
stimdur = 5:5:200;

Files = dir('/path/to/parcels/*.mat');

for i= 1:length(Files)
    if SubjectID == Files(i).name(1:8)
        sub=i;
    end
end
[... 353 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; sed -n 30,118p do_KP_decoding_voxel_post.m; echo =====SENSOR; sed -n 1,151p do_KP_decoding_sensor_post.m; echo ====ROI; sed -n 60,165p do_KP_decoding_ROI_post.m; echo; grep -n -i -E 'compute_mapping|mrmr|shuffle|randperm|anova|ttest|fitlm|corr|day2|oversampl' *.m; diff get_kp_MEG_data.m get_kp_MEG_data_post.m
```

```
feats = {'Mean', 'Median', 'RMS', 'STD', 'Kurtosis', 'Skewness', 'MAV'};

for s = 1:length(stimdur)

    [kp_MEG_data, label] = get_kp_MEG_data_post(data,...
        behav_all{sub,2},...
        behav_all{sub,1},...
        stimdur(s));

    feat_type= 1;

    feat = get_MEG_feat(kp_MEG_data,feats(feat_type));

    folds = 8;
    cv = cvpartition(labels{sub},'KFold',folds);

    for fold = 1:folds
        ids{fold} = training(cv,fold);
        feat_train{fold} = feat(ids{fold},:);
        feat_test{fold} = feat(~ids{fold},:);
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
ls -t claims | head -5; grep -l 'openneuro\|ds00' claims/*.yaml | head; git log -3 --format=%cd; ls questions 2>/dev/null | head -3; for f in claims/alasfour-2024.yaml claims/banjac-2025.yaml; do head -60 $f; done
```

```
zhuang-2025.yaml
zynudheen-2026.yaml
zhong-2026.yaml
zhu-2023.yaml
zheng-2026.yaml
claims/aerts-2018.yaml
claims/alatorre-cruz-2022.yaml
claims/aminoff-2015.yaml
claims/anjum-2024.yaml
claims/aubonnet-2026.yaml
claims/bai-2025.yaml
claims/bezmaternykh-2021.yaml
claims/braboszcz-2017.yaml
claims/brandmeyer-2020.yaml
claims/brands-2024.yaml
Sat Jan 2 10:46:18 2027 -0500
README.md
adams-2017.yaml
aimon-2019.yaml
# Claims for Alasfour & Gilja (2024), Front. Hum. Neurosci. 18:1388267, "Consistent
[... 119 more lines not kept]
```

**Agent**

The code settles several open points, and some of it departs from the Methods. I'm writing the claims file now.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/head.txt <<'EOF'
# Claims for Dash et al. (2025), eLife, "Sequence action representations contextualize during
# early skill learning". Its data are in OPENNEURO:ds006502 (doi:10.18112/openneuro.ds006502.v1.0.0,
# the version the paper cites).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-02, protocol as stated in docs/protocol.md, reader role.
#
# Text read. The full text as served by PubMed Central (PMC12431778, JATS flattened,
# paper/10.7554-elife.102475.txt), with Results, Discussion, Materials and methods, and the legends
# of Figures 1 to 5 and of all their figure supplements. The article's only additional file is the
# MDAR checklist, on which no result rests; it was not read. No PDF was supplied and no figure
# image was seen, so values shown only in a figure are not known here.
#
# Code read. github.com/hcps-ninds/SequenceActionRepresentationsContextualizeDuringEarlySkillLearning
# at commit 11d27bc37017e6073e9cf44bf80d0e8856fecc64, the revision archived at Software Heritage.
# 22 MATLAB functions and scripts for preprocessing, source reconstruction, parcellation, keypress
# decoding, contextualization and gaze decoding. It holds no outputs, no statistical tests, no
# behavioural skill measures, no Day 2 analysis and no 5-class decoding script.
#
# Not seen: the dataset's files or values. The registry's own record of the dataset (title, MEG and
# MRI, 31 subjects) was seen.
#
# Data the paper used. 33 healthy adults (16 female, mean age 26.6), of whom 26 are analysed: 2 were
# excluded for MEG malfunction and 5 for having no correct sequence in two or more consecutive
# trials (Methods, Study participants).
#   Day 1 Training   36 trials of 10 s typing and 10 s rest, sequence 4-1-3-2-4, left hand
#                    (1 little, 2 ring, 3 middle, 4 index); 6 min of rest MEG come before
#   Day 2 Retest     9 trials of the same sequence
#   Day 2 Control    one trial each of 2-1-3-4-2, 4-2-4-3-1, 3-4-2-3-1, 1-4-3-4-2, 3-2-4-3-1,
#                    1-4-2-3-1, 3-2-4-2-1, 2-3-1-4-2 and 4-2-3-1-4 (Methods and Figure 5 legend;
#                    Figure 1 and the Results print 3-2-1-4-2 for 2-3-1-4-2)
# Measured: keypress times and identities, 275-channel CTF MEG at 600 Hz (272 channels used), head
# position at the start and end of each recording, EyeLink gaze, T1 MRI. Every claim tests these
# data; the paper relies on no outside data.
#
# Methods shared by the criteria. "Variant" marks what the code does where it departs from the
# Methods; the Methods give the main result.
# B1 Correct keypress: member of five consecutive keypresses that match any circular shift of the
#    sequence. Instantaneous speed: inverse of the mean keypress transition time (KTT) across one
#    correct sequence iteration, updated at each correct keypress. Trial skill: the median speed of
#    the trial (Methods, Skill). Open: whether an iteration's mean takes (a) the 4 KTTs within five
#    keypresses or (b) 5 KTTs, with the transition into the next iteration.
# B2 Micro-offline gain: instantaneous speed at the onset of a trial minus that at the end of the
#    trial before. Micro-online gain: end minus onset of one trial. Early learning is trials 1 to 11
#    and total early learning is the sum of both gains over them (Methods, Micro-offline and -online
#    gains). Trials 1 to 11 hold 11 practice periods and 10 rests between them. Open: whether the
#    rest after trial 11 is counted, so sums over rests are read as (a) 10 or (b) 11 rests.
# P1 Preprocessing: band-pass 1-100 Hz (4th-order non-causal Butterworth), 60 Hz DFT notch, ICA to
#    remove eye, muscle and cardiac components, visual marking of other artifacts (Methods,
#    Preprocessing). The code runs ICA (runica) before the filters. Open: the components removed,
#    chosen by eye and not listed.
# P2 Source space: single-shell head model from the T1, LCMV beamformer, 15,684 surface dipoles,
#    noise covariance from the 6 min of pre-training rest (Methods, Source reconstruction). The code
#    uses a fixed orientation and the mean of the rest and task covariances.
# P3 Parcels: 148 regions, mean over the voxels after flipping those oriented more than 90 degrees
#    from the parcel mode (Methods). The text names the Desikan-Killiany atlas but cites Destrieux;
#    the code loads aparc.a2009s (Destrieux), which the count of 148 fits. Variant: the code flips
#    by the sign of each voxel's first sample.
# P4 Hybrid space: the 148 parcels and all voxels of 8 regions, bilateral superior frontal, middle
#    frontal, pre-central and post-central, 1295 +- 20 features (Methods, Hybrid spatial approach).
#    Open: which atlas labels these are. The readings are the gyri alone, or the gyri with the
#    sulci named after them; the printed 1147 +- 20 regional voxels shows which applies.
# D1 Feature: MEG averaged over a window at each keypress. Windows start 0 to 100 ms after KeyDown in
#    10 ms steps and last 25 to 350 ms in 25 ms steps; each participant's best window by
#    cross-validation is used, per band and spatial scale (Methods, Temporal analysis). The code
#    z-scores each keypress's feature vector across features. Variant: in the code the window of
#    keypress 1 starts at KeyDown but those of keypresses 2 to 4 also cover the time before it
#    (get_kp_MEG_data_post.m).
# D2 Decoder: per participant, keypresses of correct sequences only, 8 random splits into 90%
#    training and 10% test, 8-fold cross-validation in the training part to choose the
#    configuration, keypresses 1 to 3 oversampled in training folds only, LDA classifier with
#    hyperparameters by Bayesian optimization, accuracy as the mean test accuracy over the 8 splits
#    (Methods, Decoding analysis). Variant: the code has one 8-fold split and keeps the accuracy of
#    the best fold. Seeds of the splits follow the protocol.
# D3 LDA dimension reduction is fitted on training data, then applied to test data (Methods,
#    Dimension reduction); 3 dimensions for 4 classes, 4 for 5 classes. Variant: the code
#    fits it on all keypresses with their labels, test ones included, before the split.
# D4 Tests between decoders are paired over the 26 participants (df = 25). The sides are not stated;
#    p = 0.035 for t = 1.89 is one-tailed.
# N1 Contextualization: Euclidean distance between the hybrid spatial features of index finger
#    keypresses (Methods, Neural representation analysis), 200 ms windows from KeyDown for everyone
#    (Figure 3 supplement 5 legend). Offline: last Index_OP5 of a trial to first Index_OP1 of the
#    next. Online, sequence-based: mean distance of Index_OP1 and Index_OP5 over the correct
#    sequences of a trial. Online, trial-based: first Index_OP1 to last Index_OP5 of the trial. From
#    do_contextualization.m: each time sample is scaled to 0-1 across features, averaged over the
#    window, and the vector z-scored across features; a trial with no correct keypress takes the
#    next trial's data. Variant: the code's window is 200 samples, 333 ms at 600 Hz.
# N2 Open: the space the distance is taken in. The readings are (a) the hybrid features, as the
#    Methods and the code have it, and (b) the LDA manifold of a decoder trained with the group
#    parameters, as Results, Neural representation of keypress sequence location, paragraph 1 can be
#    read.
#
# Readings. Where a criterion names readings of a reported number, it is reproduced if one of them
# matches. Where it names readings of a method, the outcome is the one they all give (protocol,
# Reader, step 3). The readings of B1, B2, P4 and N2 apply to every claim that uses them.
#
# Tolerances. Decoding accuracies take the SD across participants the paper prints, its stated
# spread. Behavioural means on the same participants take the half-width of the 95% interval of the
# mean, 2 SD / sqrt(26), since the SD would pass almost any value. Everything else is 10% unless the
# criterion gives a reason.
#
# Numbers in the paper that do not agree with each other, all kept as printed.
# - The reduction of misclassifications from 219 to 119 is called 54.3%; it is 45.7% (119 is 54.3%
#   of 219).
# - Index finger keypresses are said to have the highest false positive rate (0.067), yet the range
#   for the other digits is 0.085 to 0.131; the Discussion says lowest.
# - C1, C2 and k of 0.5, 0.15 and 0.2 put 95% of the modelled gain at trial 15, not 11.
# - A gain of 0.68 with SD 0.56 in 26 participants gives t = 6.2, not 7.21.
# - Parcel-space accuracy has SD 7.11% in one place and 7.48% in another.
EOF
cat > $TMPDIR/w/gen.py <<'EOF'
import yaml,os,sys
C=[]
def q(quantity,value,tol,unit=None):
    d=dict(quantity=quantity,value=value,tolerance=tol)
    if unit:d['unit']=unit
    return d
def s(p,rel=None,about=None,test=None,stat=None,corrected=None,n=None):
    d={}
    if about:d['about']=about
    if test:d['test']=test
    if stat:d['statistic']=stat
    d['p']=p
    if rel:d['p_relation']=rel
    if corrected:d['corrected']=corrected
    if n:d['n']=n
    return d
def c(id,statement,source,quote=None,inferred=None,stats=None,expected=None,criterion=None,dep=None):
    d=dict(id=id,statement=statement,source=source)
    if quote:d['quote']=quote
    if inferred:d['inferred']=inferred
    if stats:d['statistics']=stats
    if expected:d['expected']=expected
    if criterion:d['criterion']=' '.join(criterion.split())
    if dep:d['depends_on']=dep
    C.append(d)
N='26 participants'; PT='paired t-test'
R0='Results, '; RK='Results, Keypress actions are represented in multi-scale hybrid-space manifolds, paragraph '
RI='Results, Inclusion of keypress sequence context location, paragraph '
RN='Results, Neural representation of keypress sequence location, paragraph '
# ---- behaviour
c('fig1b-early-learning-trial-11','Group skill reaches 95% of its Day 1 maximum by trial 11 of 36 and then stays on a plateau.',
 'Figure 1B; Figure 1 supplement 1A; Methods, Early learning',
 quote='participants on average reached 95% of peak performance during Day 1 Training by trial 11. Note that after trial 11, performance stabilizes around a plateau through trial 36',
 expected=q('first trial at 95% of the total skill performance',11,1,'trial'),
 criterion='''Group mean of the trial skill (B1) over trials 1 to 36, fitted by constrained nonlinear least squares with
 L(t) = C1 + C2 (1 - exp(-k t)); the cut-off is the first trial where 95% of the learning is achieved (Methods, Early learning).
 The bounds and starting values are not given; use positive bounds, a standard choice. What the 95% is of is open. The readings are
 (a) 95% of the fitted gain C2, (b) 95% of the fitted asymptote C1 + C2, (c) the first trial whose group mean is at least 95% of the
 highest group mean of the 36 trials ("95% of peak performance", Figure 1B legend). Reproduced when one reading gives trial 10, 11 or 12.
 The tolerance is 10% of 11, as whole trials. The fitted C1, C2 and k are reported next to the printed 0.5, 0.15 and 0.2, whose unit is not stated.''')
c('fig1b-micro-offline-accounts-for-learning','Total early learning is accounted for by micro-offline gains over rest. Cumulative micro-online gains are lower than both micro-offline gains and total learning, which do not differ from each other.',
 'Figure 1B, inset and legend; Results, paragraph 2',
 quote='At the group level, total early learning was exclusively accounted for by micro-offline gains during inter-practice rest intervals',
 stats=[s(3.86e-6,about='micro-online, micro-offline and total early learning',test='one-way ANOVA',stat='F(2,75) = 14.79',n=N),
  s(7.98e-6,about='micro-online against micro-offline',test='post hoc Tukey test',n=N),
  s(0.0002,about='micro-online against total',test='post hoc Tukey test',n=N),
  s(0.669,about='micro-offline against total',test='post hoc Tukey test',n=N)],
 criterion='''Per participant, micro-online gains, micro-offline gains and their sum over trials 1 to 11 (B1, B2), compared by a one-way ANOVA
 with participants as independent observations (the printed df are 2 and 75) and post hoc Tukey tests (Methods, Micro-offline and -online gains).
 Reproduced when the ANOVA has p < 0.05, micro-online is below micro-offline and below total at p < 0.05, and micro-offline against total has p > 0.05.
 Partially reproduced when micro-offline exceeds micro-online at p < 0.05 but another part fails.''')
c('fig1b-gains-not-preplanning','Cumulative micro-online and micro-offline gains do not change when the first 3 keypresses of each trial are left out.',
 'Figure 1B legend; Methods, Micro-offline and -online gains',
 quote='alternative measurements of cumulative micro-online and -offline gains remain unchanged after omission of the first 3 keypresses in each trial from the correct sequence speed computation',
 stats=[s(0.982,about='micro-online gains, all keypresses against first 3 omitted',test=PT,stat='t(25) = -0.0223',n=N),
  s(0.388,about='micro-offline gains, all keypresses against first 3 omitted',test=PT,stat='t(25) = -0.879',n=N)],
 criterion='''A claim of absence, on the paper's test. Cumulative gains over trials 1 to 11 (B1, B2) computed from all keypresses and again with the first
 3 keypresses of each trial omitted, compared by two-sided paired t-tests, one for micro-online and one for micro-offline.
 Reproduced when both have p > 0.05; partially reproduced when one does. The mean differences are given either way.''')
c('fig1c-ktt-pattern-stabilizes','The relative timing of the five keypress transitions within a sequence varies at first and becomes stable by trial 6, and stays so through Day 1 Training and Day 2 Retest.',
 'Figure 1C; Figure 1 supplement 1B; Results, paragraph 2',
 quote='Note that the initial variability of the five component transitions in the sequence (i.e. 4-1, 1-3, 3-2, 2-4, 4-4) stabilize by trial 6 in the early learning period and remain stable throughout the rest of Day 1 Training (through trial 36) and Day 2 Retest',
 criterion='''KTTs of correct sequence iterations divided by the participant's median correct sequence time (Figure 1 supplement 1B legend). The paper
 shows distributions and names no measure of variability and no test. The readings of variability, per trial, are (a) the SD over iterations
 within participant of each normalized KTT, averaged over the five transitions and then over participants ("more consistent across repeated
 sequence iterations", Results, paragraph 2), and (b) the SD of the normalized KTTs pooled over participants, averaged over transitions (the
 distributions drawn). Reproduced when the mean variability of trials 1 to 5 is higher than that of trials 6 to 36 and of the nine Retest trials, by
 paired t-tests over participants at p < 0.05 for (a), the paper's test for paired comparisons, and by the values alone for (b). The course over trials 6 to 36 is shown.''')
c('error-rate','On average 2.32% of keypresses are errors.','Results, paragraph 2',
 quote='On average across subjects, 2.32% ± 1.48% (mean ± SD) of all keypresses performed were errors',
 expected=q('mean percentage of keypresses that are errors',2.32,0.58,'%'),
 criterion='''Mean over the 26 participants of errors over all keypresses. How an error is counted is open, since the paper also says that 94.64% of
 keypresses belong to correct iterations, which leaves 5.36% outside them. The readings are (a) keypresses that are not correct under B1, and
 (b) keypresses that differ from the item due at the displayed position. The session is taken as Day 1 Training ("over the training session").
 Reproduced when one reading is within tolerance.''')
c('error-ratio-stable','Errors are spread evenly over the four keypress responses. They increase over trials in proportion to correct keypresses, so the ratio of correct to incorrect keypresses stays stable over training.',
 'Results, paragraph 2',
 quote='which were evenly distributed across the four possible keypress responses. While errors increased progressively over practice trials, they did so in proportion to the increase in correct keypresses, so that the overall ratio of correct-to-incorrect keypresses remained stable over the training session',
 criterion='''The paper names no test. Errors as in error-rate, both readings. Three parts, with the tests the paper uses elsewhere. (1) Even spread,
 a one-way ANOVA over the four fingers of each participant's share of errors has p > 0.05; the share is read as (a) of all the participant's errors, or
 (b) of the presses made with that finger. (2) A linear regression of the group mean number of errors on trial number (1 to 36) has a positive slope at
 p < 0.05. (3) The same regression of the group mean error percentage has p > 0.05; the percentage replaces the ratio, which is undefined in trials
 without errors. Reproduced when all three hold; partially reproduced when (2) and (3) hold alone.''')
c('keypress-counts','Over training each participant gives on average 219 little, 205 ring, 209 middle and 426 index finger samples, from correct sequence iterations that hold 94.64% of all keypresses.',
 'Methods, Decoding analysis',
 quote='the total number of individual keypress samples for the entire duration of training was 219 ± SD: 66 (keypress 1: little), 205 ± SD: 66 (keypress 2: ring), 209±66 (keypress 3: middle), and 426 ± SD: 131 (keypress 4: index) across participants. Only keypresses belonging to correctly typed sequence iterations (94.64% ± 4.04% of all keypresses) were considered',
 expected=[q('mean keypress 1 (little) samples',219,26),q('mean keypress 2 (ring) samples',205,26),q('mean keypress 3 (middle) samples',209,26),q('mean keypress 4 (index) samples',426,51),q('keypresses in correct sequence iterations',94.64,1.58,'%')],
 criterion='''Correct keypresses (B1) of the 36 Day 1 Training trials, counted by finger and averaged over the 26 participants. Whether the counts are of
 the whole training or of the samples used after the code's rule that drops everything in a trial after its first error (get_kp_MEG_data_post.m, break at NaN) is open;
 both are read. Reproduced when all five values are within tolerance under one reading; partially reproduced when three or four are.''')
c('figs1a-overnight-gain','Performance of the trained sequence is higher at Day 2 Retest than on Day 1, by 0.68 keypresses/s.',
 'Results, paragraph 3; Figure 1 supplement 1A',
 quote='an upward shift in performance of the trained sequence (0.68 ± SD 0.56 keypresses/s; t =7.21, p<0.001) was observed during Day 2 Retest , indicative of an overnight skill consolidation effect',
 stats=[s(0.001,'<',test='t-test',stat='t = 7.21',n=N)],
 expected=q('mean gain from Day 1 to Day 2 Retest',0.68,0.22,'keypresses/s'),
 criterion='''Difference of trial skill (B1) per participant, tested by a paired t-test. Which trials are compared is open. The readings are mean
 of the nine Retest trials minus (a) the mean of the last nine Day 1 trials, (b) trial 36, (c) the mean of the plateau trials 12 to 36; and (d) the first Retest
 trial minus trial 36. Reproduced when one reading is within tolerance with a gain at p < 0.05; partially reproduced when every reading shows a gain at p < 0.05 but none is within tolerance.''')
# ---- decoding
c('fig2a-broadband-over-narrowband','Decoders of the four fingers trained on broadband MEG are more accurate than decoders trained on any narrow band, in whole-brain voxel space (74.51%) and parcel space (70.11%).',
 'Figure 2A and legend; '+RK+'1',
 quote='decoding accuracy (i.e. test sample performance) was highest for whole-brain voxel-space (74.51% ± SD 7.34%, t =8.08, p<0.001) and parcel-space (70.11% ± SD 7.11%, t =13.22, p<0.001) MEG activity. Thus, decoders trained on whole-brain broadband data consistently outperformed those trained on narrowband activity',
 stats=[s(0.001,'<',about='voxel space, broadband against narrowband',test='t-test',stat='t = 8.08',n=N),s(0.001,'<',about='parcel space, broadband against narrowband',test='t-test',stat='t = 13.22',n=N)],
 expected=[q('voxel-space broadband accuracy',74.51,7.34,'%'),q('parcel-space broadband accuracy',70.11,7.11,'%')],
 criterion='''4-class decoding (P1 to P3, D1, D2) without dimension reduction, for broadband (1-100 Hz) and delta 1-3, theta 4-7, alpha 8-14, beta 15-24,
 gamma 25-50 and high gamma 51-100 Hz. Which band the printed t compares with is open. The readings are (a) each of the six bands and (b) the best of them.
 Reproduced when both accuracies are within tolerance and broadband is higher by a paired t-test at p < 0.05 in both spaces; partially reproduced when only the comparisons hold.''')
c('fig2d-whole-brain-over-regional','Whole-brain parcel-space and voxel-space decoders are more accurate than every decoder built from the voxels of one region, the best of which reaches 68.77%.',
 RK+'1; Figure 2A and 2D',
 quote='decoders exhibited greater accuracy than all regional voxel-space decoders constructed from individual brain areas ( Figure 2D ; maximum accuracy of 68.77% ± SD 7.6%',
 stats=[s(0.035,about='parcel space against regional voxel space',test='t-test',stat='t = 1.89, df = 25, Cohen\'s d = 0.17',n=N),
  s(0.001,'<',about='voxel space against regional voxel space',test='t-test',stat='t = 7.18, df = 25, Cohen\'s d = 0.76',n=N)],
 expected=q('accuracy of the best regional decoder',68.77,7.6,'%'),
 criterion='''Broadband 4-class accuracy of each of the 148 regional voxel-space decoders (Methods, Hybrid spatial approach; P3, D1, D2). The best region is
 the one with the highest group mean, and it is compared with the parcel-space and voxel-space decoders by paired t-tests, one-tailed as the printed p implies (D4).
 Reproduced when the best regional accuracy is within tolerance and both whole-brain decoders are higher at p < 0.05; partially reproduced when one of them is.''')
c('figs2-1-top-regions','Broadband regional decoding is best in bilateral superior frontal, middle frontal, pre-central and post-central cortex. In narrow bands only delta activity of bilateral superior frontal cortex reaches 60%.',
 'Figure 2D; Figure 2 supplement 1',
 quote='Optimal decoding performance for broadband regional voxel-space decoders was obtained from bilateral superior frontal ... middle frontal ... pre-central ... and post-central ... brain regions ... only Delta-band voxel-space activity from bilateral superior frontal regions achieved at least 60% decoding accuracy of keypresses',
 expected=[q('left superior frontal accuracy',68.77,7.6,'%'),q('right superior frontal accuracy',67.52,6.78,'%'),
  q('left middle frontal accuracy',63.41,7.58,'%'),q('right middle frontal accuracy',62.78,6.28,'%'),
  q('left pre-central accuracy',62.37,6.32,'%'),q('right pre-central accuracy',62.69,5.94,'%'),
  q('left post-central accuracy',61.71,6.62,'%'),q('right post-central accuracy',61.09,6.2,'%')],
 criterion='''Group mean accuracy of each regional decoder, as in fig2d-whole-brain-over-regional, for broadband and each narrow band. Reproduced when these eight
 regions are the eight highest in broadband, all eight values are within tolerance, and delta in left and right superior frontal cortex are the only
 narrowband decoders at 60% or more. Partially reproduced when at least six of the eight are among the eight highest. The printed SD for
 right middle frontal (76.94%) cannot be right, so its tolerance is 10%.''')
c('fig3b-hybrid-over-single-scale','A hybrid decoder that joins all parcels with the voxels of the top eight regions is more accurate (78.15%) than voxel-space and parcel-space decoders.',
 'Figure 3B; '+RK+'2',
 quote='Accuracy was higher for hybrid- (78.15% ± SD 7.03%; weighted mean F1 score of 0.78 ± SD 0.07) than for voxel- (74.51% ± SD 7.34%; paired t -test: t =6.30, p<0.001, df = 25, Cohen’s d =0.39) and parcel-space decoders (70.11% ± SD 7.48%; paired t -test: t =12.08, p<0.001, df = 25, Cohen’s d =0.98',
 stats=[s(0.001,'<',about='hybrid against voxel space',test=PT,stat="t = 6.30, df = 25, Cohen's d = 0.39",n=N),s(0.001,'<',about='hybrid against parcel space',test=PT,stat="t = 12.08, df = 25, Cohen's d = 0.98",n=N)],
 expected=[q('hybrid-space accuracy',78.15,7.03,'%'),q('hybrid-space weighted mean F1',0.78,0.07)],
 criterion='''Broadband 4-class decoding in hybrid space (P4, D1, D2) without dimension reduction, against the voxel and parcel decoders of fig2a-broadband-over-narrowband.
 Reproduced when both values are within tolerance and hybrid is higher than each at p < 0.05 by paired t-tests; partially reproduced when the comparisons hold but a value is outside.''')
c('figs3-1-hybrid-best-every-band','In sensor, parcel, voxel and hybrid space accuracy is highest for broadband and next for delta activity, and hybrid space is the most accurate in broadband and in every narrow band.',
 'Figure 3 supplement 1',
 quote='was highest for broadband MEG activity, followed by Delta-band activity. The hybrid approach resulted in the highest decoding accuracy, regardless of whether input features were broadband or narrowband-limited',
 criterion='''Group mean accuracy for the four spaces and seven bands, decoded as in fig2a-broadband-over-narrowband (sensor space has 272 channels). Reproduced when in
 each space broadband ranks first and delta second, and in each band hybrid ranks first. Partially reproduced when one of the two orderings holds throughout.
 The legend marks differences at p < 0.001 without naming the test; paired t-tests, as for Figure 3B, are shown.''')
c('figs3-1-sensor-parcel-voxel-similar','Sensor-space, parcel-space and voxel-space decoders have similar accuracy for broadband and for every narrow band.',
 'Figure 3 supplement 1',
 quote='Sensor-, parcel-, and voxel-space decoders displayed similar accuracy with respect to one another for broadband MEG activity, and also for all narrowband ranges assessed',
 criterion='''A claim of absence. The legend marks n.s. as p > 0.05 and does not name the test or a correction; the paired t-test of the Figure 3B comparisons is taken, uncorrected.
 For each of the seven bands, the three pairs among sensor, parcel and voxel space. Reproduced when none of the 21 differs at p < 0.05, not reproduced when any does; the mean differences are given either way.
 The printed broadband means are 74.51% for voxels and 70.11% for parcels. Tukey-corrected p-values are shown as a variant.''')
c('fig3b-lda-reduction-gains','LDA-based dimension reduction gives the largest gain, raising hybrid-space accuracy to 90.47% and parcel-space accuracy to 82.95%, while voxel-space accuracy falls to 40.38%.',
 'Figure 3B; '+RK+'3',
 quote='LDA-based manifold extraction led to the greatest classifier performance gains, improving keypress decoding accuracy to 90.47% ± SD 3.44% ... whole-brain parcel-space decoder performance also improved following LDA-based dimensionality reduction (82.95% ± SD 5.48%), while whole-brain voxel-space decoder accuracy dropped substantially (40.38% ± SD 6.78%',
 expected=[q('hybrid-space accuracy with LDA reduction',90.47,3.44,'%'),q('hybrid-space weighted mean F1 with LDA reduction',0.91,0.05),q('parcel-space accuracy with LDA reduction',82.95,5.48,'%'),q('voxel-space accuracy with LDA reduction',40.38,6.78,'%')],
 criterion='''4-class decoders with LDA reduction fitted on training data only (D1 to D3), per participant. Reproduced when the four values are within tolerance. Partially
 reproduced when accuracy rises in hybrid and parcel space and falls in voxel space against the decoders without reduction, but a value is outside. The
 code's variant, in which the reduction sees the test labels, is shown next to it and does not decide the outcome.''')
c('figs3-2-dimension-reduction-methods','PCA and LDA improve parcel-space decoding, no method improves voxel-space decoding, and PCA, MDS, MRMR and LDA all improve hybrid-space decoding, LDA the most.',
 'Figure 3 supplement 2',
 quote='For parcel-space input features, all these approaches increased the mean decoding accuracy with PCA and LDA ... showing statistically significant improvement ... For voxel-space features, there was no statistically significant improvement with any of the approaches (p>0.05) ... all dimensionality reduction techniques improved decoding performance significantly',
 stats=[s(0.001,'<',about='parcel space, all methods',test='one-way ANOVA',stat='F = 13.05',n=N),
  s(0.032,about='parcel space, PCA against all features (the legend prints the p before the method name)',test='post hoc Tukey test',n=N),
  s(0.001,'<',about='parcel space, LDA against all features (the legend prints the p before the method name)',test='post hoc Tukey test',n=N),
  s(0.14,about='voxel space, MRMR against all features',test='post hoc Tukey test',n=N),
  s(0.05,'<',about='hybrid space, each method against all features (one-way ANOVA F = 21.32)',test='post hoc Tukey test',n=N)],
 criterion='''4-class broadband accuracies with all features and after PCA, MDS, MRMR and LDA, each fitted on training data (D1 to D3), compared within each space by a one-way
 ANOVA and post hoc Tukey tests (legend). PCA components and MRMR features are added one by one until accuracy saturates (Methods, Dimension reduction);
 the saturation rule and the number of MDS dimensions are open, read as (a) the number with the best cross-validated training accuracy, or (b) the smallest number within 1 SE of it.
 Reproduced when, at p < 0.05, PCA and LDA improve parcel space and MDS and MRMR do not, nothing improves voxel space, and all four improve hybrid space with LDA highest. Partially reproduced when the hybrid-space part holds alone.''')
c('figs3-6-overlap-adds-information','The hybrid decoder that keeps the parcels overlapping its regional voxels is more accurate than one without those 8 parcels.',
 'Figure 3 supplement 6',
 quote='significantly outperforms the Hybrid Non-overlap approach (Wilcoxon signed rank test, z =3.7410, p=1.8326e-04), despite the removed features (n=8) only comprising less than 1% of the overall input feature space',
 stats=[s(0.00018326,test='Wilcoxon signed rank test',stat='z = 3.7410',n=N)],
 criterion='''4-class accuracy per participant of the hybrid decoder (P4) and of the same decoder without the 8 parcel features of its regions, on the same splits. Whether LDA reduction was
 applied is open, and both are run. Reproduced when the overlap decoder is higher at p < 0.05 by a two-sided Wilcoxon signed rank test.''')
c('figs3-5-best-window','Across participants the best decoding window lasts 200 ms and starts at the KeyDown event.',
 'Figure 3 supplement 5A',
 quote='The best decoding accuracy across subjects was obtained using a window duration of 200ms with the leading edge aligned to the KeyDown event',
 expected=[q('best window duration',200,25,'ms'),q('best window onset',0,10,'ms')],
 criterion='''Group mean 4-class accuracy for the windows of D1, in hybrid space; the best is the highest mean. The tolerance is one step of the
 paper's grid (25 ms and 10 ms). The legend does not say whether LDA reduction was applied to the heatmap; both are run. Reproduced when the best window is within tolerance in both values.''')
c('figs3-7-lda-best-classifier','Of the classifiers tried, LDA is the most accurate on average across participants.',
 'Figure 3 supplement 7',
 quote='The results show that the linear discriminant analysis (LDA) classifier outperformed other methods, on average, across the group',
 criterion='''Group mean 4-class accuracy of naive Bayes, decision tree, ensemble, KNN, SVM, neural network and LDA, with the settings of Methods, Machine learning classifiers.
 The legend does not name the input features; the readings are broadband hybrid space (a) without and (b) with LDA reduction. Reproduced when LDA has the highest mean under both.''')
c('fig3c-index-most-missed','Index finger keypresses, made at two places in the sequence, have the highest false negative rate of the four fingers in 4-class decoding (11.55%).',
 'Figure 3C and legend; '+RK+'4',
 quote='Please note that the index finger keypress had the highest false-negative misclassification rate (11.55%)',
 expected=[q('false negative rate of index finger keypresses',11.55,1.16,'%'),q('false positive rate of index finger keypresses, per prediction',0.067,0.0067)],
 criterion='''Confusion matrix of the hybrid decoder with LDA reduction (fig3b-lda-reduction-gains), test samples summed over participants and splits. False negatives are off-diagonal shares
 of a row and false positives of a column (legend). Reproduced when the index finger has the highest false negative rate and that rate is within tolerance; partially reproduced when it is highest
 but outside. The false positive rate is reported and does not decide, as the paper calls 0.067 the highest in the Results and the lowest in the Discussion. Summing one split or the mean over splits gives the same rates in expectation.''')
c('figs3-3-label-shuffle-chance','With test labels shuffled at random, the 4-class hybrid decoder falls to near chance, 22.12%.',
 RK+'4; Figure 3 supplement 3C',
 quote='after randomly shuffling keypress labels for held-out test data resulted in a performance drop approaching expected chance levels (22.12% ± SD 9.1%',
 expected=q('accuracy with shuffled test labels',22.12,9.1,'%'),
 criterion='''The decoder of fig3b-lda-reduction-gains tested on held-out keypresses whose labels are permuted. The number of shuffles is not given; 100 per split is a standard choice. Reproduced when the group mean is within tolerance.''')
c('figs3-3-artifact-components-chance','A 4-class decoder trained on the ICA components removed as artifacts does not exceed the chance level found by shuffling labels, and is below the MEG hybrid decoder in every participant.',
 'Figure 3 supplement 3B and 3C; '+RK+'4',
 quote='These components failed to predict keypress labels above empirically determined chance levels (as shown by decoding performance after random label shuffling). Note that in all cases, decoding performance from movement and physiological artifacts was substantially lower than 4-class MEG hybrid-space decoding for all participants',
 criterion='''Time series of the removed components (P1) as features, decoded as in D1 and D2. The paper gives no accuracy in the text and names no test against chance; the paper's
 paired t-test, one-tailed for accuracy above the shuffled-label accuracy of the same decoder, is taken. Reproduced when p > 0.05 and accuracy is below the hybrid decoder in all participants; partially reproduced
 when only the second holds. The components are open (P1). The readings are the artifact components (a) marked in the dataset, if any, and (b) chosen by the Methods' description (eye, muscle, cardiac, movement).''')
c('figs3-3-head-movement','Head movement between the start and the end of a recording averages 1.159 mm.',
 'Figure 3 supplement 3D; Methods, Experimental setup',
 quote='The mean measured head movement across the study group was 1.159 mm (±1.077 SD)',
 expected=q('mean head movement',1.159,0.42,'mm'),
 criterion='''Distance between head positions at the beginning and end of each recording, from the localization coils at nasion and left and right pre-auricular points (Methods, MEG acquisition). How the
 three coils are joined is open. The readings are (a) the mean displacement of the three coils, (b) the displacement of their centroid, (c) the largest of the three. Recordings are read as Day 1, or Day 1 and Day 2. Reproduced when one reading is within tolerance.''')
c('figs3-4-day2-generalization','The hybrid decoder built on Day 1 stays accurate on Day 2, at 87.11% for the trained sequence and 79.44% for untrained control sequences.',
 RK+'5; Figure 3 supplement 4',
 quote='The decoding accuracy for Day 2 MEG data remained high (87.11% ± SD 8.54% for the trained sequence during Retest , and 79.44% ± SD 5.54% for the untrained Control sequences',
 expected=[q('4-class accuracy, Day 2 Retest',87.11,8.54,'%'),q('4-class accuracy, Day 2 Control',79.44,5.54,'%')],
 criterion='''The 4-class hybrid decoder with LDA reduction (fig3b-lda-reduction-gains), trained on Day 1 and applied to the correct keypresses of the nine Retest trials and the nine Control trials. Which trained decoder is applied is open.
 The readings are (a) the mean accuracy of the decoders of the eight splits and (b) one decoder refitted on all Day 1 keypresses. Day 2 data go through the Day 1 pipeline (P1 to P4) with that day's head position. Reproduced when both values are within tolerance under one reading; partially reproduced when one value is.''')
c('fig4-importance-shift','Contralateral (right) pre-central cortex contributes most to decoding in early trials, and right superior and middle frontal cortex contribute most in later ones.',
 'Figure 4A, bottom row; Figure 4 supplement 1; Discussion, Neural representations of individual sequence actions, paragraph 2',
 quote='Note that the feature importance is initially higher for the contralateral pre-central cortex in early trials before shifting towards the contralateral middle and superior frontal cortex during later trials, as can be seen with the divergence of line plots beginning around trial 11',
 criterion='''MRMR feature importance (Methods, Feature importance scores) of the right superior frontal, middle frontal, pre-central and post-central parcels for the keypress label, computed in each Day 1 trial with the 200 ms window and averaged over participants. The
 paper gives no test. Periods from the Discussion, trials 1 to 10 and trials 15 to 36. Reproduced when pre-central has the highest mean score of the four in the first period, and superior and middle frontal the two highest in the second; partially reproduced when one holds.
 Whether scores are scaled within a trial before averaging is open; raw scores and scores divided by the trial's sum are both run.''')
c('fig4a-tsne-subclusters','In a representative participant the keypress representations separate with training, and index finger keypresses form two sub-clusters by ordinal position at trial 11 that remain at trial 36.',
 'Figure 4A, top row',
 quote='Individual keypress manifold representation clustering in trial 11 (top-center; end of early learning) depicts sub-clustering for the index finger keypress performed at the two different ordinal positions in the sequence (Index OP1 and Index OP5 ), which remains present by trial 36')
c('fig4b-context-improves-decoding','Splitting the index finger keypresses by sequence position (5-class decoding) raises accuracy from 90.47% to 94.15%.',
 'Figure 4B; '+RI+'2',
 quote='improved decoding accuracy ( t =7.09, p<0.001, df = 25, Cohen’s d =0.86, Figure 4B ) from 90.47% (± SD 3.44%) to 94.15% (± SD 4.84%; weighted mean F1 score: 0.94)',
 stats=[s(0.001,'<',about='5-class against 4-class accuracy',test='t-test',stat="t = 7.09, df = 25, Cohen's d = 0.86",n=N)],
 expected=[q('5-class accuracy',94.15,4.84,'%'),q('5-class weighted mean F1',0.94,0.094)],
 criterion='''5-class hybrid decoder (Index_OP1, Little, Middle, Ring, Index_OP5) with LDA reduction and no oversampling (Methods, Decoding sequence elements; D1 to D3), against the 4-class decoder of fig3b-lda-reduction-gains by a paired t-test. Reproduced when both values are within tolerance and 5-class
 is higher at p < 0.05; partially reproduced when it is higher at p < 0.05 but a value is outside.''')
c('fig4b-fewer-misclassifications','5-class decoding cuts all misclassifications from 219 to 119 and those of the index finger from 141 to 82.',
 'Figure 4B legend; '+RI+'2; Figure 3C',
 quote='and the misclassification of keypress 4 was significantly reduced (from 141 to 82) ... reduced overall misclassifications by 54.3% (from 219 to 119',
 expected=[q('misclassifications, 5-class over 4-class',0.543,0.054),q('index finger misclassifications, 5-class over 4-class',0.582,0.058)],
 criterion='''Sums of the off-diagonal entries of the group confusion matrices of the two decoders in fig4b-context-improves-decoding, on the same test keypresses. The counts depend on how many test samples the matrices hold, which the paper
 does not say, so the ratios are judged (119/219 and 82/141) and the counts reported. In the 5-class matrix, whether an Index_OP1 and Index_OP5 swap is an index finger error is open; both are counted. Reproduced when both ratios are within tolerance under one reading; partially reproduced when both are below 1 but outside.''')
c('fig4c-op1-op5-decoding-rises','Trial-by-trial 2-class decoding of Index_OP1 against Index_OP5 improves over early learning and is stable around 96% from trial 11.',
 'Figure 4C; Figure 4 supplement 2; Methods, Decoding during skill learning progression',
 quote='Decoder accuracy progressively improved over early learning, stabilizing around 96% by trial 11 (end of early learning)',
 expected=q('group mean 2-class accuracy at trial 11',96,9.6,'%'),
 criterion='''Hybrid features in the 200 ms window from KeyDown, LDA reduction, LDA classifier, accuracy per trial with the same number of first keypresses k in each trial (Methods). From do_contextualization.m, each trial is the test set of a decoder trained on the other 35. k is not given. The readings are
 the smallest number of index finger keypresses in any trial (a) of that participant and (b) of the group. Reduction is fitted on training trials (D3), and the code's fit on all trials with their labels is a variant. No test is reported; the rise is judged by a linear regression of group
 mean accuracy on trial number over trials 1 to 11 (the paper's tool for trends, Methods, Neural representation analysis). Reproduced when its slope is positive at p < 0.05 and both trial 11 and the mean of trials 12 to 36 are within 9.6 of 96%; partially reproduced when one part holds.''')
c('figs4-2-decoding-rises-all-windows','The same rise in 2-class accuracy is seen with windows of 50, 100, 150, 250 and 300 ms, with accuracy slightly lower than at 200 ms.',
 'Figure 4 supplement 2',
 quote='Similar results were observed for all other decoding window sizes (50, 100, 150, 250, and 300ms), with overall accuracy slightly lower compared to 200ms',
 criterion='''The analysis of fig4c-op1-op5-decoding-rises at each window length. Reproduced when the slope over trials 1 to 11 is positive at p < 0.05 for all five windows and each one's mean accuracy over the 36 trials is below that at 200 ms; partially reproduced when the rises hold but not the order.''')
c('figs4-3-five-class-shuffle-chance','With shuffled labels the 5-class hybrid decoder is near chance, 18.41% on Day 1.',
 RI+'2; Figure 4 supplement 3C',
 quote='the 5-class hybrid-space decoder performance approached chance levels when tested with randomly shuffled keypress labels (18.41% ± SD 7.4% for Day 1 data',
 expected=q('5-class accuracy with shuffled test labels',18.41,7.4,'%'),
 criterion='''The 5-class decoder of fig4b-context-improves-decoding tested on held-out keypresses with permuted labels, as in figs3-3-label-shuffle-chance. Reproduced when the group mean is within tolerance.''')
c('figs4-3-eye-movements-chance','A 5-class decoder built from three eye movement features performs at chance (accuracy 0.2181) and below the MEG hybrid decoder in all participants.',
 'Figure 4 supplement 3B and 3C; '+RI+'2',
 quote='an alternate 5-class decoder constructed from three eye movement features (gaze position at the KeyDown event, gaze position 200ms later, and peak eye movement velocity within this window; Figure 4—figure supplement 3A ) performed at chance levels (cross-validated test accuracy = 0.2181',
 expected=q('cross-validated accuracy from eye movement features',0.2181,0.0218),
 criterion='''LDA classifier (do_gaze_analysis.m) on the three features, z-scored, with five folds as printed in the legend. The readings are (a) one decoder on the keypresses of all participants and (b) one per participant, averaged, as the code has it. Variant, the code's gaze x and y alone.
 Reproduced when the accuracy is within tolerance under one reading and every participant's accuracy is below that of the 5-class MEG decoder.''')
c('day2-context-gain-trained-only','On Day 2 the 5-class decoder improves accuracy for the trained sequence only, from 87.11% to 90.22%, and is at most 30.22% for the control sequences.',
 RI+'3',
 quote='incorporating contextual information into the hybrid-space decoder enhanced classification accuracy for the trained sequence only (improving from 87.11% for 4-class to 90.22% for 5-class), while performing at or below-chance levels for the control sequences (≤30.22% ± SD 0.44%)',
 expected=q('5-class accuracy, Day 2 Retest',90.22,9.02,'%'),
 criterion='''The 5-class decoder trained on Day 1 (fig4b-context-improves-decoding) applied to Day 2, with the two readings of figs3-4-day2-generalization for which decoder is applied. No test is reported. How control keypresses are labelled is open. The readings are (a) by ordinal position, as the class of
 the trained sequence at that position, and (b) by finger, with index keypresses scored only at positions 1 and 5. Reproduced when Retest accuracy is within tolerance and above the 4-class value, and every control sequence has a group mean of at most 33.2% (the bound widened by 10%) under one
 reading. Partially reproduced when one of the two holds. The bound is the paper's; chance for five equal classes is 20%.''',
 dep=['figs3-4-day2-generalization'])
c('figs2-2-voxel-parcel-correlation','Voxels used in the hybrid decoder are less correlated with the time series of their own parcel than the voxels left out.',
 'Figure 2 supplement 2',
 quote='voxels included in the hybrid-space decoder (red) are correlated less overall (two-sample Kolmogorov-Smirnov test: D =0.2484, p<1 × 10 -10 ) with their respective parcel-space time-series relative to excluded voxels',
 stats=[s(1e-10,'<',test='two-sample Kolmogorov-Smirnov test',stat='D = 0.2484')],
 expected=q('Kolmogorov-Smirnov D',0.2484,0.0248),
 criterion='''Absolute correlation of each voxel's broadband time series with that of its parcel (P2, P3), voxels of all participants pooled, those of the 8 hybrid regions against the rest. The stretch of data correlated is open. The readings are (a) the whole Day 1 recording and (b) the practice periods. Reproduced when D
 is within tolerance at p < 0.05 and the included voxels have the lower median; partially reproduced when only the direction and p hold.''')
# ---- contextualization
early='Distances as in N1 and N2, per participant.'
c('fig5a-contextualization-rises-early','Online and offline distances between Index_OP1 and Index_OP5 representations increase over early learning and are then stable for the rest of Day 1 Training.',
 'Figure 5A; '+RN+'2',
 quote='Both online and offline contextualization between the two index finger representations increases sharply over Early Learning before stabilizing across later Day 1 Training trials',
 criterion=early+''' Online is sequence-based, the measure for which the supplement reports an increase (Figure 5 supplement 2B). No test is reported. The rise and the plateau are judged by linear regression of the group mean distance on trial or rest number, the
 paper's tool for trends (Methods, Neural representation analysis), over trials 1 to 11 and over trials 12 to 36. Reproduced when, for both measures, the early slope is positive at p < 0.05 and the later slope is smaller than it; partially reproduced when this holds for
 offline only.''')
c('fig5b-offline-exceeds-online','Cumulative contextualization during early learning is greater over rest (offline) than during practice (online).',
 'Figure 5B; '+RN+'2',
 quote='The cumulative neural representation differences during early learning were significantly greater over rest (Offline contextualization; right) than during practice (Online contextualization; left) periods (t=4.84, p<0.001, df = 25, Cohen’s d=1.2)',
 stats=[s(0.001,'<',about='cumulative offline against cumulative online contextualization',test=PT,stat="t = 4.84, df = 25, Cohen's d = 1.2",n=N)],
 criterion=early+''' Sequence-based online distances summed over trials 1 to 11, and offline distances summed over the rests of early learning, compared by a paired t-test (Methods, Neural representation analysis). What is summed is open. The readings are (a) the distances, over 10
 rests and 11 trials, (b) the distances, over 11 of each, (c) the changes of each distance from its first value, over the same trials, since the legend speaks of contextualization that develops. Reproduced when offline is greater at p < 0.05 under every reading.''')
c('figs5-2-trial-based-online-below-offline','Offline contextualization also exceeds online contextualization when the online distance spans a whole trial, which equals the time between the keypresses compared.',
 RN+'2; Figure 5 supplement 2B',
 quote='An alternative online contextualization determination equaling the time interval between online and offline comparisons ( Trial-based; 10 s between Index OP1 and Index OP5 observations in both cases) rendered a similar result',
 criterion='''As fig5b-offline-exceeds-online, with its three readings, and trial-based online distances (first Index_OP1 to last Index_OP5 of a trial). The paper gives no numbers for this version. Reproduced when offline is greater at p < 0.05 by a paired t-test under every reading.''')
c('figs5-2-trial-based-online-no-rise','Trial-based online contextualization does not increase over early learning, and ends early learning at a magnitude similar to the sequence-based measure.',
 'Figure 5 supplement 2B',
 quote='Note that the trial-based approach showed no increase in online contextualization over early learning. Importantly, the overall magnitude of online contextualization by the end of early learning was similar for both measurement approaches',
 criterion=early+''' A claim of absence for which the paper names no test. The readings are (a) linear regression of the group mean trial-based distance on trial number over trials 1 to 11 and (b) a paired t-test of trial 11 against trial 1. The magnitudes at trial 11 are compared by a paired t-test
 between the two approaches. Reproduced when neither (a) nor (b) finds an increase at p < 0.05 and the approaches do not differ at p < 0.05; partially reproduced when only the first part holds. Effect sizes are given either way.''')
c('figs5-1-offline-tracks-micro-offline','Over early learning, offline contextualization correlates with cumulative micro-offline gains (r = 0.903, R2 = 0.816).',
 'Figure 5 supplement 1A, inset; '+RN+'3',
 quote='Offline contextualization strongly correlated with cumulative micro-offline gains ( r =0.903, R² =0.816, p<0.001',
 stats=[s(0.001,'<',test='linear regression and Pearson correlation',stat='r = 0.903, R2 = 0.816',n='group means over the rests of early learning')],
 expected=[q('correlation coefficient r',0.903,0.09),q('R2',0.816,0.082)],
 criterion=early+''' Group mean offline distance at each rest of early learning against the group mean cumulative micro-offline gain (B1, B2) up to that rest (Methods, Neural representation analysis, paragraph 2). The points are the 10 or 11 rests of B2. The fit is open. The readings are
 (a) Pearson correlation with an ordinary fit and (b) fitlm with robust (IRLS) weights, as the Methods describe. Reproduced when r and R2 are within tolerance and p < 0.05 under one reading; partially reproduced when r is positive at p < 0.05 but outside.''')
c('figs5-1-robust-to-window','The relation between offline contextualization and micro-offline gains holds for windows of 50 to 250 ms (R2 from 0.598 to 0.816) and weakens at 300 ms (R2 = 0.284).',
 'Figure 5 supplement 1B and 1C; '+RN+'3',
 quote='This strong temporal relationship was observed for all window durations (0.598 ≥ R 2 ≥0.816), except for 300ms (R 2 =0.284) where temporal overlap of individual keypress features was most prominent',
 expected=q('R2 at 300 ms',0.284,0.028),
 criterion='''The analysis of figs5-1-offline-tracks-micro-offline with windows of 50, 100, 150, 200, 250 and 300 ms from KeyDown. Reproduced when R2 for 50 to 250 ms all lie between 0.538 and 0.898 (the printed range widened by 10% of each bound), and R2 at 300 ms is within tolerance. Partially
 reproduced when the relation is positive at p < 0.05 for 50 to 250 ms and R2 is lowest at 300 ms.''')
c('figs5-2-not-preplanning','Offline contextualization measured to the second sequence of the next trial, skipping the first, gives results comparable to the main measure.',
 RN+'3; Figure 5 supplement 2A',
 quote='The offline contextualization between the final sequence of each trial and the second sequence of the subsequent trial (excluding the first sequence) yielded comparable results. This indicates that pre-planning at the start of each practice trial did not directly influence the offline contextualization measure',
 criterion=early+''' Offline distance from the last Index_OP5 of a trial to the Index_OP1 of the second correct sequence of the next. "Comparable" is not defined and no number is given; it is judged by the two results the paper draws from the main measure. Reproduced when this measure also (1) correlates
 positively with cumulative micro-offline gains at p < 0.05 (figs5-1-offline-tracks-micro-offline) and (2) exceeds sequence-based online contextualization at p < 0.05 (fig5b-offline-exceeds-online); partially reproduced when one holds. The two curves are shown together.''')
c('figs5-3-online-not-related-to-micro-online','Online contextualization has no significant relation with micro-online learning over early learning, for the sequence-based or the trial-based measure.',
 'Figure 5 supplement 3; '+RN+'3',
 quote='There was no significant relationship between online learning and online contextualization regardless of the measurement approach',
 criterion=early+''' A claim of absence, on the paper's test, linear regression and Pearson correlation of the group mean online distance of trials 1 to 11 with the group mean cumulative micro-online gain (B1, B2; Methods, Neural representation analysis, paragraph 2). No p is printed; the threshold is the paper's
 0.05. Reproduced when p > 0.05 for both measures, not reproduced when either is significant. r and R2 are given either way.''')
c('figs5-4-within-subject-offline-correlation','Within participants, offline contextualization correlates with micro-offline gains, with a mean correlation above zero.',
 'Figure 5 supplement 4, left; '+RN+'3',
 quote='The average correlation between offline contextualization and micro-offline gains within individuals was significantly greater than zero ( Figure 5—figure supplement 4 , left; t =3.87, p=0.00035, df = 25, Cohen’s d =0.76)',
 stats=[s(0.00035,about='mean within-participant correlation against zero',test='t-test',stat="t = 3.87, df = 25, Cohen's d = 0.76",n=N)],
 criterion=early+''' For each participant, the Pearson correlation over the rests of early learning between offline distance and micro-offline gain, tested against zero by a one-sample t-test, one-tailed as the printed p implies. The gain is open. The readings are (a) the cumulative gain up to that rest, as in the Methods, and (b)
 the gain over that rest alone, as the legend can be read. Reproduced when the mean is above zero at p < 0.05. Whether the coefficients were Fisher-transformed is not said; they are used as they are.''')
c('figs5-4-offline-correlation-stronger','The within-participant correlation of offline contextualization with micro-offline gains is stronger than those of online contextualization with micro-online or micro-offline gains.',
 'Figure 5 supplement 4, middle and right; '+RN+'3',
 quote='stronger than correlations between online contextualization and either micro-online ( Figure 5—figure supplement 4 , middle; t =3.28, p=0.0015, df = 25, Cohen’s d =1.2) or micro-offline gains ( Figure 5—figure supplement 4 , right; t =3.7021, p=5.3013e-04, df = 25, Cohen’s d =0.69)',
 stats=[s(0.0015,about='against online contextualization with micro-online gains',test='t-test',stat="t = 3.28, df = 25, Cohen's d = 1.2",n=N),
  s(0.00053013,about='against online contextualization with micro-offline gains',test='t-test',stat="t = 3.7021, df = 25, Cohen's d = 0.69",n=N)],
 criterion='''Per-participant correlations as in figs5-4-within-subject-offline-correlation, with its two readings of the gain, compared by paired t-tests, one-tailed as the printed p implies. The online measure is not named; sequence-based and trial-based are both run. Online distance of a trial is paired with the micro-offline
 gain of (a) the rest after it or (b) the rest before it, which the paper leaves open. Reproduced when both comparisons have p < 0.05 under every reading; partially reproduced when one comparison does.''')
c('figs5-5-typing-rhythm','Changes in typing rhythm do not differ between online and offline periods, so they do not explain the difference in contextualization.',
 'Figure 5 supplement 5; '+RN+'3',
 quote='These findings were not explained by behavioral changes of typing rhythm ( t =-0.03, p=0.976',
 stats=[s(0.976,about='cumulative online against offline pattern distance',test='t-test',stat='t = -0.03',n=N)],
 criterion='''A claim of absence. For each correct sequence, the vector of KTTs as shares of the full sequence duration. Online pattern distance is the Euclidean distance between the first and last sequence of a trial, and offline between the last sequence of a trial and the first of the next, summed over all 45 trials of Days 1 and 2 (legend).
 Compared by a two-sided paired t-test, the paper's test for cumulative distances. The vector is open. The readings are (a) the four KTTs within a sequence and (b) five, with the 4-4 transition into the next sequence where there is one. The break between days is not a rest and is left out. Reproduced when p > 0.05, not reproduced otherwise.''')
c('figs5-6-adjacent-transitions','The time taken by adjacent index finger transitions explains almost none of the variance of online contextualization (R2 = 0.00507).',
 'Figure 5 supplement 6; '+RN+'3',
 quote='A simple linear regression between keypress transition time predictor and the online contextualization response variable showed a very weak linear relationship between the two (R 2 =0.00507, F[1,3202]=16.3)',
 expected=q('R2',0.00507,0.055),
 criterion=early+''' Sum of the 4-4 transition that ends a sequence and the 4-1 transition that starts the next, against online distance, both z-scored within participant and then pooled, by simple linear regression (legend). The paper calls the relation very weak and prints no p. The tolerance makes the bound 0.06, the largest R2 the paper itself
 calls low (Figure 5 supplement 7B). The 3204 observations are fewer than the sequences typed, and the paper does not say which are used. The readings are (a) every pair of consecutive correct sequences of Day 1 Training, (b) those of trials 1 to 11, (c) those of trials 12 to 36; and the distance is that of the sequence before or after
 the transition. Reproduced when R2 is at most 0.06 under every reading. The number of observations is reported next to 3204.''')
c('figs5-7-typing-speed-between-subjects','Across participants, plateau typing speed is not related to the degree of online contextualization (R2 = 0.028, p = 0.41).',
 'Figure 5 supplement 7A; '+RN+'3',
 quote='The plateau performance typing speed showed no significant relationship with the degree of online contextualization ( R 2 =0.028, p=0.41)',
 stats=[s(0.41,test='linear regression',stat='R2 = 0.028',n=N)],
 criterion=early+''' A claim of absence, on the paper's linear regression over the 26 participants of online contextualization on the maximum speed attained (legend). The contextualization that corresponds to it is open. The readings are the online distance (sequence-based) (a) in the trial where the participant's trial skill is highest and (b) averaged
 over the plateau trials 12 to 36. Reproduced when p > 0.05 under both, not reproduced when both are significant. R2 is given either way.''')
c('figs5-7-typing-speed-within-trials','In regressions made trial by trial, typing speed does not explain the degree of online contextualization (mean R2 = 0.06, p > 0.05).',
 'Figure 5 supplement 7B',
 quote='The R 2 values obtained for regression analyses performed on individual trials were also low and not statistically significant (mean R 2 =0.06; p>0.05)',
 stats=[s(0.05,'>',test='linear regression for each trial',stat='mean R2 = 0.06',n='26 participants in each trial')],
 criterion=early+''' A claim of absence. For each of the 36 Day 1 trials, linear regression over participants of online distance (sequence-based) on the median typing speed of that trial. Whether p > 0.05 is meant for every trial or for the set is open. The readings are (a) no trial has p < 0.05 and (b) no more trials than the 5% expected by chance, 2 of 36.
 Reproduced when both hold, not reproduced when both fail. The mean and median R2 are given next to 0.06.''')
c('fig5c-retained-on-day-2','Contextualization of the trained sequence gained on Day 1 is retained at Day 2 Retest.',
 'Figure 5C; '+RN+'4; Discussion, Differentiation of neural representations developed predominantly during rest, paragraph 2',
 quote='The neural representation differences assessed across both rest and practice for the trained sequence (4-1-3-2-4) were retained at Day 2 Retest',
 criterion=early+''' A claim of no loss. Mean over the nine Retest trials of online (sequence-based) and offline distances, against Day 1, by a paired t-test, the test the Methods name for the Day 2 comparisons; no result of it is printed. The Day 1 reference is open. The readings are (a) trial 11, the end of early learning, and (b) the mean of trials 11 to 36, which the
 Discussion calls stable. Reproduced when Retest is not lower at p < 0.05 for online and for offline distances under both readings; partially reproduced when that holds for one of the two distances. The change is given in percent.''')
c('fig5c-specific-to-trained-sequence','On Day 2, distances between two presses of the same finger in untrained sequences are lower than for the trained sequence, by 51.05% with another pattern between positions 1 and 5, 35.80% with another finger, and 22.06% with the index finger at other positions.',
 'Figure 5C and legend; '+RN+'4',
 quote='(Pattern Specificity Control: 4-2-3-1-4, 51.05% lower contextualization) ... (Finger Specificity Control: 2-1-3-4-2, 1-4-2-3-1 and 2-3-1-4-2; 35.80% lower contextualization) ... (Position Specificity Control: 4-2-4-3-1 and 1-4-3-4-2; 22.06% lower contextualization)',
 expected=[q('reduction, pattern specificity control',51.05,5.1,'%'),q('reduction, finger specificity control',35.80,3.58,'%'),q('reduction, position specificity control',22.06,2.21,'%')],
 criterion=early+''' For each control sequence, the mean distance within correct iterations between the two presses of the repeated finger (positions 1 and 5; 1 and 3 in 4-2-4-3-1; 2 and 4 in 1-4-3-4-2), averaged over the sequences of a control. Each is compared with Day 2 Retest by a paired t-test over participants (Methods, Neural representation analysis). The
 Retest value is open. The readings are (a) its online sequence-based distance, the measure the controls have, and (b) the mean of its online and offline distances ("across both rest and practice"). Reproduced when all three reductions are within tolerance under one reading. Partially reproduced when all three controls are lower at p < 0.05 but a value is outside.''')
out=dict(schema_version=2,paper='doi:10.7554/elife.102475',claims=C)
body=yaml.safe_dump(out,sort_keys=False,allow_unicode=True,width=98)
open('claims/dash-2025.yaml','w').write(open(os.environ['TMPDIR']+'/w/head.txt').read()+body)
t=open('claims/dash-2025.yaml').read()
print(len(C),'quotes',sum('quote' in x for x in C),'stats',sum('statistics' in x for x in C),'crit',sum('criterion' in x for x in C),'exp',sum('expected' in x for x in C))
ids={x['id'] for x in C}; assert len(ids)==len(C)
import re
for x in C:
    for m in re.findall(r'(?:fig|figs)\d[a-z0-9]*(?:-[a-z0-9]+)+|error-rate\b',x.get('criterion','')+' '+' '.join(x.get('depends_on',[]))):
        if m not in ids: print('BAD REF',x['id'],m)
print('emdash' , [l for l in t.splitlines() if '—' in l][:20]); print('rather',re.findall(r'.*\brather\b.*',t))
EOF
python $TMPDIR/w/gen.py && python tools/claims_check.py claims/dash-2025.yaml paper/10.7554-elife.102475.txt; git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 120,215p claims/dash-2025.yaml; grep -n -o -E '1.8326e-04|5.3013e-04' paper/*.txt | sort | uniq -c | head; awk 'length>110' claims/dash-2025.yaml | head; ls -la claims/dash-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/dash-2025.yaml` with 50 claims. It passes the schema, and the checker finds all 50 quotes. It still exits non-zero on two p-values, because it can't match the form they are printed in. I confirmed both by reading: 1.8326e-04 (Figure 3 supplement 6) and 5.3013e-04 (Figure 5 supplement 4).

## Read
- **Text:** the PubMed Central full text (PMC12431778), with Methods and every figure and supplement legend. The only additional file is the MDAR checklist, which I did not read and no result rests on.
- **Figures:** no PDF was supplied, so I saw no figure images.
- **Code:** the paper's GitHub repository at commit 11d27bc. It has no statistical tests, skill measures, Day 2 analysis or 5-class decoding script.
- **Dataset:** I did not look at its files. I did see the registry's own summary of it (title, MEG and MRI, 31 subjects).

## Counts

| | Claims |
|---|---|
| Total | 50 |
| With quotes | 50 |
| With statistics | 17 |
| With expected values | 25 |
| With criteria | 49 |

The claim without a criterion is the single-participant t-SNE example (`fig4a-tsne-subclusters`), for which the paper gives no measure or test.

## Left open, with the readings named
- **Behaviour:**
  - 4 or 5 transitions per sequence, and 10 or 11 rests in early learning
  - what "95%" refers to
  - how an error is counted
  - which trials define the overnight gain
- **Decoding:**
  - which atlas labels make up the 8 regions, and which ICA components were removed
  - which Day 1 decoder is applied to Day 2, and how control keypresses are labelled
  - the number of keypresses used per trial in 2-class decoding
- **Contextualization:**
  - distance in hybrid features or in the LDA space
  - what is summed for the offline against online test
  - cumulative or per-rest gains, and ordinary or robust fit
  - the Day 1 reference for retention, and the Retest value the controls are compared with

## Code departs from the Methods
The criteria follow the Methods and keep the code's choices as variants:
- It reports the best of 8 folds, not the mean over 8 splits.
- It fits the LDA reduction with the test labels included.
- It uses different windows for different fingers.
- It sets windows in samples, so "200" is 333 ms at 600 Hz.

## Missing or inconsistent in the paper
- **No test or p-value:** several trend, "similar" and "comparable" findings have none, nor do retention and the Day 2 control reductions. Those criteria use tests the paper applies elsewhere and say so.
- **No number in the text:** accuracy from the ICA artifact components appears only in a figure.
- **Conflicting numbers:** the file's header lists these, including:
  - the 54.3% drop in misclassifications, which works out to 45.7%
  - the index finger false positive rate, called both highest and lowest
  - model parameters that put 95% of the gain at trial 15, not 11

## End of run

20 turns, 5 minutes, $2.30 at API prices, result: success.
