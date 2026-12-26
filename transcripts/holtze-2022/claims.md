# holtze-2022 · claims · run 51937321652

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls . paper claims tools | head -80; wc paper/*.txt; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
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
[... 413 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnins.2022.869426.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls paper; grep -n '^#' docs/protocol.md; cat schemas/claims.schema.json; grep -rl ds004015 --include=* papers queue targets entries attempts claims questions 2>/dev/null | head
```

```
10.3389-fnins.2022.869426.supp-Data_Sheet_1.docx
10.3389-fnins.2022.869426.txt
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
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^## /{p=0} /^## .*[Rr]eader/{p=1} p' docs/protocol.md
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/holtze-2022.yaml; mkdir -p $TMPDIR/code; cd $TMPDIR/code; curl -sSL https://zenodo.org/api/records/6379903 -o rec.json; python3 -I -c "
import json;r=json.load(open('rec.json'));print(r['metadata'].get('title'),r['metadata'].get('version'),r['metadata'].get('related_identifiers'),r['metadata'].get('description'));print([(f['key'],f['size'],f['checksum'],f['links']) for f in r['files']])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code; curl -sSL "https://zenodo.org/api/records/6379903/files/BjoernHoltze/EarEEGAuditoryAttentionMeasures-v1.1.zip/content" -o c.zip; mkdir -p x; unzip -q -o c.zip -d x; md5sum c.zip; find x -type f | xargs wc; unzip -z c.zip | tail -2; curl -s "https://api.github.com/repos/BjoernHoltze/EarEEGAuditoryAttentionMeasures/git/refs/tags/v1.1"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code/x/*/; cat bjh_00_0_main_cEEGrid.m README.txt
```

```
%% Analysis Pipeline - Holtze et al. (2022)
% author: Bj�rn Holtze
% date: 14.01.2022

MAINPATH = [pwd,filesep,'..',filesep];
BIDS_folder_name = 'bjh_cEEGrid_attention';
CONFIGPATH = [MAINPATH,BIDS_folder_name,filesep,'sourcedata',filesep];

% add EEGLAB to MATLAB path
addpath(fullfile([MAINPATH,'software',filesep,'eeglab2020_0',filesep]));
% add cEEGrid plugin
addpath(fullfile([MAINPATH,'software',filesep,'eeglab2020_0',filesep,'plugins',filesep,...
    'ceegridplugin-master',filesep,'ceegridplugin-master',filesep]));
% open and close EEGLAB so that functions are included in path as well
eeglab; close 'EEGLAB v2020.0';
% add mTRF Toolbox
addpath(genpath([MAINPATH,'software',filesep,'mTRF-Toolbox-2.1',filesep,...
    'mickcrosse-mTRF-Toolbox-a2806ca',filesep]));

% indicate which steps to skip (which steps have been computed before)
[... 456 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/x/*/; cat bjh_01_AAD_01* bjh_01_AAD_02* bjh_01_AAD_03* bjh_01_AAD_04* bjh_01_AAD_05*
```

```
function [ALLEEG_select_and_reref] = bjh_01_AAD_01_select_and_reref(MAINPATH,CONFIGPATH)
%% selects relevant blocks, and references to linked mastoids
% epochs according to 10 minute blocks ([-10, 610]), removes DC
% offset (first 500 ms of each epoch), keeps only the previously selected 
% 10 minute blocks (3 blocks per participants) and converts epochs data
% back to continuous data. Lastly, the data is rereferenced to linked 
% mastoid and channel L04A is removed to have same number of channels
% on the left and right side.
% 
% input:    MAINPATH:   [string] path used to load .set files
%           CONFIGPATH: [string] path where subj_info.mat is stored
% 
% output:   ALLEEG_imp: structure array containing EEG structures as 
%                       subfields
%
% author: Bj�rn Holtze
% date: 14.01.22

% load subject information (id, attended channel, selected blocks)
load([CONFIGPATH,'subj_info.mat'],'subj_info');
[... 367 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/x/*/; cat bjh_01_AAD_06*; sed -n 1,226p bjh_01_AAD_07*
```

```
function [results] = bjh_01_AAD_06_backward_mTRF_val_test_mix(ALLEEG_env,params)
%% computes the correlation as a function of time lag windows and lambdas
% In particular the correlation between the attended and the reconstructed
% speech envelope as well as the correlation between the ignored and the
% reconstructed speech envelope is computed for different time lag windows.
% The reconstructed envelope is generated using a backward model trained on
% the attended speech envelope in a cross-validation procedure (mTRFattncrossval.m)
% For that, the continuous data of a participant is first partitioned into trials 
% using the mTRFpartition.m function. This procedure is done for each participant 
% separately. 
% 
% input:    ALLEEG_env:     structure containing preprocessed EEG data and
%                           speech envelope as subfiled (similar to ALLEEG
%                           in EEGLAB)
%           file_out_time_lag: filename including full path of mat files to
%                           be stored (without .mat extension)
%           params:         structure containing the following relevant
%                           subfield: 
%                           - trial_len: length of a trial in s
%                           - tlag_min: vector containing lower boundaries 
[... 481 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/x/*/; cat bjh_02_ISC_01* bjh_02_ISC_02* bjh_02_ISC_03* bjh_02_ISC_04*
```

```
function [ALLEEG_ISC_select_and_reref] = bjh_02_ISC_01_select_and_reref(MAINPATH,CONFIGPATH)
%% selects first block, and references to linked mastoids
% epochs according to 10 minute blocks ([-10, 610]), removes DC
% offset (first 500 ms of each epoch), keeps only first 10 minute blocks 
% Lastly, the data is rereferenced to linked mastoid and channel L04A is 
% removed to have same number of channels on the left and right side.
% 
% input:    MAINPATH:   [string] path where .xdf files are stored
%           CONFIGPATH: [string] path where subj_info.mat is stored
%
% output:   ALLEEG_ISC_select_and_reref: 
%                       structure array containing EEG structures as 
%                       subfields (only first block and rereferenced)
%
% author: Bj�rn Holtze
% date: 14.01.22

% load subject information (id, attended channel, selected blocks)
load([CONFIGPATH,'subj_info.mat'],'subj_info');

[... 558 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/x/*/; cat bjh_02_ISC_05_plot_ISC_figure.m; cat bjh_03_SpE_0[1-4]*
```

```
function bjh_02_ISC_05_plot_ISC_figure(CONFIGPATH,fileout_plot_ISC_figure,ISC_same_ind,ISC_other_ind,ALLEEG_ISC_filt,...
                ISC_same_ind_chance,ISC_other_ind_chance,ISC_left_ind,ISC_right_ind,A_cond_indep,params)

% load subject information (id, attended channel, selected blocks)
load([CONFIGPATH,'subj_info.mat'],'subj_info');

attended_ch = [subj_info.attended_ch];

%% define function parameters
    figure('Units','centimeters','Position',[5,2,18,19]);

%% ISc same/other
    ISC_same_score = sum(ISC_same_ind(1:params.Ncomp,:),1);
    ISC_other_score = sum(ISC_other_ind(1:params.Ncomp,:),1);

    pure_red_0_5 = [236,168,139]/255;
    pure_blue_0_5 = [127,184,222]/255; 
    pure_red = [0.8500, 0.3250, 0.0980];  
    pure_blue = [0,0.4470,0.7410]; 
    
[... 490 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/x/*/; cat bjh_03_SpE_05* bjh_04*  significant_stars.m; sed -n 1,164p check_classifier.m
```

```
function bjh_03_SpE_05_plot_entropy_figure(fileout_SpE_plot_figure,SpE_results,params)
%% plots spectra and their entropy over time for different EEG channels
% 
% input:    SpE_results.freq_vec:       frequency vector of computed spectrum 
%           SpE_results.psd_norm:       normed power spectral density
%                                       (subj x seg x freq x chan)
%           SpE_results.entropy_norm:   normed spectral entropy 
%                                       (subj x seg x chan)
% author: Bj�rn Holtze
% date: 14.01.22

%% define figure parameters
    figure('units','centimeters','outerposition',[10 2 8.5 20])
    pure_blue = [0,0.4470,0.7410]; 

%% grand average time-frequency plot
    nb_seg = size(SpE_results.entropy_norm,2);
    trial_no = 1:nb_seg;
    % plot spectrum
    sp1 = subplot(3,1,1);
[... 439 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds004015.yaml; ls -t claims | head -3; for f in $(grep -L '^dataset:' claims/*.yaml | head -400 | tail -1); do echo $f; head -60 $f; done; mkdir -p $TMPDIR/docx && unzip -q -o paper/*.docx -d $TMPDIR/docx && ls -la $TMPDIR/docx/word/media
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/docx/word/media; ls -la *.png; python3 -c "
import re;s=open('image6.svg').read();t=re.findall(r'>([^<>]*rho[^<>]*)<',s);print(len(t),t)"; pwd
```

```
-rw-r--r-- 1 runner runner  69094 Jan  1  1980 image1.png
-rw-r--r-- 1 runner runner 335106 Jan  1  1980 image3.png
-rw-r--r-- 1 runner runner 264459 Jan  1  1980 image5.png
-rw-r--r-- 1 runner runner  64714 Jan  1  1980 image7.png
36 ['rho: -0.27 n.s.', 'rho: 0.11 n.s.', 'rho: -0.31 n.s.', 'rho: -0.53 **', 'rho: -0.32 n.s.', 'rho: -0.53 **', 'rho: -0.14 n.s.', 'rho: 0.62 ***', 'rho: 0.34 n.s.', 'rho: -0.51 **', 'rho: 0.12 n.s.', 'rho: 0.57 **', 'rho: 0.26 n.s.', 'rho: -0.82 ***', 'rho: -0.22 n.s.', 'rho: -0.76 ***', 'rho: -0.25 n.s.', 'rho: 0.17 n.s.', 'rho: -0.78 ***', 'rho: 0.29 n.s.', 'rho: -0.32 n.s.', 'rho: -0.31 n.s.', 'rho: 0.29 n.s.', 'rho: 0.01 n.s.', 'rho: -0.62 ***', 'rho: 0.62 ***', 'rho: -0.24 n.s.', 'rho: -0.32 n.s.', 'rho: -0.4 *', 'rho: -0.64 ***', 'rho: -0.27 n.s.', 'rho: -0.77 ***', 'rho: 0.04 n.s.', 'rho: -0.75 ***', 'rho: -0.65 ***', 'rho: -0.36 n.s.']
/tmp/claude-1001/docx/word/media
Shell cwd was reset to
```

**Agent**

Supplementary Figure 3 seems to disagree with the text: it marks 3 significant increases, and the Results say 5. I'll check that against the figure image.

**Agent calls Bash**

```bash
cp $TMPDIR/docx/word/media/image5.png $TMPDIR/s3.png; cp $TMPDIR/docx/word/media/image3.png $TMPDIR/s2.png; echo $TMPDIR; python3 -c "
import re;s=open('$TMPDIR/docx/word/media/image6.svg').read();t=re.findall(r'rho: (\S+) (\S+?)<',s);n=[(float(a),b) for a,b in t];print(sum(a<0 and '*' in b for a,b in n),sum(a>0 and '*' in b for a,b in n),sum('*' not in b for a,b in n))"
```

```
/tmp/claude-1001
12 3 21
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/word/media/image5.png"
}
```

Result: no output.

## Prompt

[Image: original 2101x2500, displayed at 1681x2000. Multiply coordinates by 1.25 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/word/media/image3.png"
}
```

Result: no output.

**Message**

[Image: original 2500x1667, displayed at 2000x1334. Multiply coordinates by 1.25 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/word/media/image1.png"
}
```

Result: no output.

**Message**

[Image: original 2500x1084, displayed at 2000x867. Multiply coordinates by 1.25 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sSL "https://github.com/mickcrosse/mTRF-Toolbox/archive/refs/tags/v2.1.zip" -o m.zip; mkdir -p mt; unzip -q -o m.zip -d mt; cd mt/*/; ls; F=$(find . -name mTRFattncrossval.m); sed -n 1,400p $F; sed -n '/^function/,$p' $(find . -name mTRFpartition.m) | head -150
```

Result: the fetched text is not kept.

**Agent**

Both the figure image and its vector labels show 12 decreases, 3 increases and 21 non-significant, against 12, 5 and 19 in the Results. The claim will carry both counts. Writing the file now.

**Agent calls Bash**

```bash
cat > claims/holtze-2022.yaml <<'EOF'
# Claims for Holtze, Rosenkranz, Jaeger, Debener & Mirkovic (2022), Frontiers in Neuroscience,
# "Ear-EEG Measures of Auditory Attention to Continuous Speech", doi:10.3389/fnins.2022.869426.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The published article, as JATS text from Europe PMC (PMC9111016): main text, Methods and
# figure legends, with the supplement (Data_Sheet_1.docx: Supplementary Figures 1 to 4, legends and
# images). No PDF and no images of the main figures were available to this run.
#
# Code read. https://github.com/BjoernHoltze/EarEEGAuditoryAttentionMeasures, tag v1.1, commit
# 95debb08b6d5f10bfefcde0386f19cc1997e9394, archived as doi:10.5281/zenodo.6379903 (the DOI the paper
# gives). It holds the MATLAB pipeline from the archived recordings to every figure, and no stored
# results. It does not hold the block selection of the Jaeger participants, the 54 and 70 ms delay
# correction, or the correlation of envelope tracking with entropy within participants. Files are
# cited below without their prefix "bjh_". Also read: mTRF-Toolbox v2.1 (mTRFattncrossval.m,
# mTRFpartition.m), which the Methods name.
# The dataset's files were not looked at. Its title and the description quoted in
# papers/match/openneuro-ds004015.yaml were.
#
# Data the paper used, as it reports them. 36 participants (mean age 23.6 years, 25 females), native
# German speakers with normal hearing: 15 from Jaeger et al. (2020) and 21 from Holtze et al. (2021).
# Two cEEGrids per participant (10 electrodes around each ear), 500 Hz, reference R4b, ground R4a.
# Each participant attended to the same one of two simultaneous audio books throughout, one from the
# left and one from the right (loudspeakers at 45 degrees in the Jaeger study, earphones and a head
# related transfer function at 30 degrees in the Holtze study). Blocks of 10 min: six in the Jaeger
# study, five in the Holtze study. Three blocks per participant are analysed (30 min), always
# including the first, all with both books equally loud. Also needed: the block onset markers, the
# attended side, the list of selected blocks, and the audio of both books (for the envelopes).
# The code takes the attended side and the selected blocks from sourcedata/subj_info.mat and the
# audio from stimuli/Stream*_fs32k.wav, both inside the archived dataset's folder.
#
# Methods common to several claims, and details left open. The criteria refer to these by name.
#
# PREP (Methods, Preprocessing; 01_AAD_01, 02_ISC_01, 03_SpE_01). Per block, -5 to 605 s around the
#   onset marker, minus the mean of the first 500 ms (code); selected blocks concatenated;
#   re-referenced to half of channel L4b; L4a removed, leaving 16 channels.
#   Open, D1, the delay. The Methods shift the cEEGrid data by 54 ms (Jaeger) and 70 ms (Holtze); the
#   code applies no shift. Readings: (a) the archived recordings or markers are already shifted, so
#   nothing is applied, as in the code; (b) they are not, and the shift is applied by study. The
#   dataset's own documentation decides, if it says. D1 bears on all envelope tracking claims.
#   Open, D2, the blocks of the Jaeger participants, "pseudo-randomly" selected. The list in
#   subj_info.mat is the paper's selection. Without it the selection cannot be repeated.
#
# ASR (Methods, Artifact Correction; 01_AAD_02_clean_rawdata). clean_rawdata 2.4 on the PREP data:
#   high-pass with a 0.25 to 0.75 Hz transition band, burst criterion 10, calibration data chosen by
#   the function from the recording, no removal of flat lines, channels or windows. Another
#   implementation of ASR is a deviation.
#
# DECODE (Methods, Speech Envelope Tracking; 01_AAD_03 to 01_AAD_06). Envelope: audio divided by its
#   standard deviation, absolute Hilbert transform, 8 Hz low-pass (Butterworth, order 3; filtfilt in
#   the code), 64 Hz. EEG: low-pass 8 Hz (FIR, Hann, order 100), high-pass 2 Hz (order 500), divided
#   by its standard deviation (one value over all channels, code), 64 Hz, 0 to 600 s of each block.
#   30 segments of 60 s per participant. Backward model on the attended envelope with
#   mTRFattncrossval 2.1, leave one out, Tikhonov regularization, multi-lag, zero-padded (code).
#   A segment is correct when the Pearson correlation of the reconstruction with the attended
#   envelope exceeds that with the ignored one. Accuracy is the percentage of correct segments.
#   Grid: 47 windows of 45 ms, starting from -115 to 575 ms in 15 ms steps, by 11 values of lambda,
#   10^-5 to 10^5. Legends of Figure 5 and Supplementary Figure 4 call the correlations Spearman;
#   the Methods and the code use Pearson, which is followed, with Spearman as a variant.
#   GROUP hyperparameters: the pair with the largest accuracy averaged over participants. Ties: the
#   first in the code's order (smallest lambda, then earliest window).
#   INDIVIDUAL hyperparameters: the participant's pair with the highest accuracy; ties by the lowest
#   prediction error (mean squared error, averaged over segments in the code).
#
# ISC (Methods, Intersubject Correlations; 02_ISC_01 to 02_ISC_04). First block only, PREP and ASR on
#   that block alone (code), low-pass 40 Hz (FIR, Hann, order 100), high-pass 1 Hz (order 500),
#   250 Hz. The Methods filter and then down-sample; the code down-samples between the two filters,
#   which gives the high-pass a different transition band. The Methods' order is the main result and
#   the code's a variant. Correlated components: eigenvectors of the between-participant covariance
#   against the within-participant covariance, the latter shrunk with gamma = 0.4 (code; the Methods
#   do not give gamma), sorted by ISC. The projection is computed without the participant being
#   scored. A participant's ISC per component is the projected between-participant covariance over the
#   projected within-participant covariance, summed over the reference group. ISC sum score: the
#   three strongest components.
#
# ENTROPY (Methods, Spectral Entropy; 03_SpE_01 to 03_SpE_05). PREP and ASR on the three blocks;
#   channels correlating less than 0.6 with their robust estimate (clean_channels) are artifactual
#   (one channel in each of three participants). The code then filters 1 to 40 Hz (FIR, Hann, orders
#   100 for the low-pass and 776 for the high-pass), which the Methods do not mention; it is
#   followed. Per 60 s segment and channel, MATLAB pmtm with 7 tapers (time-halfbandwidth 4), read at
#   0.5 Hz steps from 8 to 32 Hz (49 bins, code), divided by the sum over these bins; entropy is the
#   sum of p*log(1/p) over log(49). Mean of the channels' entropies. The Methods average over
#   non-artifactual channels; the code averages entropy over all 16 (figures 4B, S3, S4). The Methods
#   are the main result and the code a variant.
#
# Tests. Wilcoxon signed rank tests use the normal approximation (01_AAD_07). t-tests are paired and
#   two-sided (ttest, 02_ISC_05). Spearman correlations are two-sided except that of Figure 5, which
#   the code tests one-sided (04_BTW_01_plot_AAD_ISC_figure). The threshold is 0.05
#   (significant_stars.m; figure legends).
# Tolerances are 10% of the reported value.
schema_version: 2
paper: doi:10.3389/fnins.2022.869426
claims:
- id: fig2a-decoding-above-chance
  statement: The attended speaker is identified from artifact-corrected cEEGrid data, with a grand
    average decoding accuracy of 72.13% for 60 s segments, above the chance level.
  source: Results, Speech Envelope Tracking, paragraph 1; Figure 2A
  quote: Removing artifacts with ASR resulted in a grand average decoding accuracy of 72.13%
  expected:
  - quantity: grand average decoding accuracy, with ASR, group-level hyperparameters
    value: 72.13
    tolerance: 7.213
    unit: '%'
  criterion: PREP, ASR and DECODE with the GROUP hyperparameters, accuracy averaged over the 36
    participants. Reproduced when it is within tolerance and above the chance level drawn in Figure
    2A, a "binomial significance threshold" for 30 segments (Methods). The code computes it with
    check_classifier.m as an adjusted Wald limit at alpha 0.05 (64.1%); the exact binomial threshold
    (20 of 30, 66.7%) is the other reading of the Methods. The number of participants above chance is
    reported. Open detail D1.
- id: fig2a-asr-no-effect
  statement: Artifact correction with ASR does not significantly increase the decoding accuracy (71.3%
    without, 72.13% with).
  source: Results, Speech Envelope Tracking, paragraph 1; Figure 2A
  quote: When performing speech envelope tracking without artifact correction, the grand average
    decoding accuracies reached 71.3% ... Removing artifacts with ASR resulted in a grand average
    decoding accuracy of 72.13%, which was, however, not significantly higher
  statistics:
  - test: Wilcoxon signed rank test
    statistic: Z = 0.84
    p: 0.4
    n: 36 participants
  expected:
  - quantity: grand average decoding accuracy, without ASR
    value: 71.3
    tolerance: 7.13
    unit: '%'
  - quantity: grand average decoding accuracy, with ASR
    value: 72.13
    tolerance: 7.213
    unit: '%'
  criterion: A claim of absence, judged on the paper's test, a Wilcoxon signed rank test (normal
    approximation) of the participants' accuracies without against with ASR, each with group-level
    hyperparameters. The data without ASR go from PREP directly to the 2 to 8 Hz filters (code).
    Reproduced when p is 0.05 or more, not reproduced when p < 0.05 with ASR higher. The two
    accuracies and their difference are reported against the expected values. The code selects the
    group hyperparameters separately for each version of the data, and this is the test; the legend
    of Figure 2A says one pair (95 to 140 ms, 10^-2) was used for all models, and that pair applied
    to both versions is shown as a variant.
- id: fig2b-group-hyperparameters
  statement: The group-level optimum is a time lag window from 95 to 140 ms and a regularization
    parameter of 10^-2.
  source: Results, Speech Envelope Tracking, paragraph 1; Figure 2B, black rectangle
  quote: the group-level chosen time lag window from 95 to 140 ms and a regularization parameter of 10
    –2 were used
  expected:
  - quantity: start of the group-level time lag window
    value: 95
    tolerance: 9.5
    unit: ms
  - quantity: end of the group-level time lag window
    value: 140
    tolerance: 14
    unit: ms
  - quantity: group-level regularization parameter
    value: 0.01
    tolerance: 0.001
  criterion: The GROUP hyperparameters of DECODE on ASR-corrected data (the code draws Figure 2B from
    them). Because the grid has steps of 15 ms and factors of 10, the tolerances admit only the
    reported pair. Reproduced when that pair has the largest grand average accuracy. Partially
    reproduced when the time lag window is the same and the regularization parameter differs. The
    accuracy of the reported pair and its distance from the best are reported. Open detail D1, which
    moves the window directly.
- id: figs1-asr-power-change
  statement: ASR leaves most of the data nearly unchanged. Spectral power changes by less than 0.1 dB
    in 73.41% of all 1 s segments, and by more than 3 dB in only 6.12%.
  source: Results, Speech Envelope Tracking, paragraph 1; Supplementary Figure 1
  quote: the change in spectral power (8–12 Hz) due to ASR was less than ±0.1 dB in 73.41% of all 1-s
    segments. In only 6.12% of all 1-s segments, the spectral power was changed more than ±3 dB
  expected:
  - quantity: segments with a power change of less than 0.1 dB in either direction
    value: 73.41
    tolerance: 7.341
    unit: '%'
  - quantity: segments with a power change of more than 3 dB in either direction
    value: 6.12
    tolerance: 0.612
    unit: '%'
  criterion: PREP data with and without ASR, 0 to 600 s of the selected blocks, filtered 2 to 8 Hz with
    the filters of DECODE, cut into consecutive 1 s segments; FFT power summed from 2 to 8 Hz,
    averaged over channels, and the change taken as 10*log10(corrected/uncorrected), over all
    segments of all participants (Methods, Effect of Artifact Correction; 01_AAD_02_comp_raw_and_clean).
    The Results sentence says 8 to 12 Hz. The Methods, the legend and title of Supplementary Figure 1
    and the code all say 2 to 8 Hz, which is followed; 8 to 12 Hz is shown as a variant. Reproduced
    when both percentages are within tolerance, partially reproduced when one is.
- id: fig2c-individual-hyperparameters-better
  statement: With standard leave-one-out cross-validation, individually chosen hyperparameters give
    higher decoding accuracies (82.59%) than group-level ones.
  source: Results, Speech Envelope Tracking, paragraph 1; Figure 2C
  quote: Using individually chosen hyperparameters instead of group level chosen ones significantly
    increased the decoding accuracies to 82.59%
  statistics:
  - test: Wilcoxon signed rank test
    statistic: Z = 5.04
    p: 0.001
    p_relation: "<"
    n: 36 participants
  expected:
  - quantity: grand average decoding accuracy, with ASR, individual hyperparameters
    value: 82.59
    tolerance: 8.259
    unit: '%'
  criterion: PREP, ASR and DECODE; each participant's accuracy with INDIVIDUAL against GROUP
    hyperparameters, Wilcoxon signed rank test (normal approximation). Reproduced when the individual
    accuracies are higher with p < 0.05 and their mean is within tolerance; partially reproduced when
    only the test holds. The individual accuracy is the maximum over a grid that contains the group
    pair, so it cannot be lower for any participant; the note on the result should say so.
- id: fig2d-nested-cv-group-better
  statement: With nested cross-validation the decoding accuracies drop, and group-level hyperparameters
    outperform individually chosen ones.
  source: Results, Speech Envelope Tracking, paragraph 1; Figure 2D
  quote: when further controlling for overfitting with nested cross-validation the decoding accuracies
    dropped substantially and the group-level chosen hyperparameters outperformed those of
    individually chosen hyperparameters
  statistics:
  - test: Wilcoxon signed rank test
    statistic: Z = -3.88
    p: 0.001
    p_relation: "<"
    n: 36 participants
  criterion: PREP, ASR and DECODE, with nested cross-validation (Methods, Effect of Individually Chosen
    Hyperparameters; 01_AAD_06_backward_mTRF_val_test_sep). Fifty times, 10 of the 30 segments are
    drawn at random and held out; hyperparameters are chosen by leave one out on the other 20, once
    per participant and once for the group; a model trained on the 20 is tested on the 10; accuracies
    are averaged over the 50 repeats. Reproduced when the group-level accuracies are higher by a
    Wilcoxon signed rank test (normal approximation) at p < 0.05 and both mean accuracies are below
    their standard cross-validation values (claim fig2c). Partially reproduced when only the test
    holds. The text gives no nested accuracies. The code draws the same segments for all participants
    in a repeat, where the Methods say "per participant"; both are run, the Methods' first. The
    Methods break ties by the lowest prediction error; the code's indexing takes the error of a
    single segment, not the mean over segments, and this is a variant. The random seed is not given.
  depends_on:
  - fig2c-individual-hyperparameters-better
- id: fig3a-isc-same-higher
  statement: ISC sum scores are higher with participants attending to the same audio book than with
    those attending to the other one.
  source: Results, Intersubject Correlations, paragraph 1; Figure 3A
  quote: ISC scores were significantly higher for participants attending to the same audio book than for
    those attending to different audio books ( Figures 3A,C ). This was the case for the ISC sum
    scores
  statistics:
  - test: paired sample t-test
    statistic: t = 8.24
    p: 0.001
    p_relation: "<"
    n: 36 participants
  criterion: ISC, with the projection computed on all other participants, of both books (Methods,
    Attentional Effect on Intersubject Correlations; 02_ISC_04_same_other). ISC sum score of each
    participant with those attending to the same book against those attending to the other. Reproduced
    when the same score is higher by a paired two-sided t-test at p < 0.05.
- id: fig3a-isc-same-higher-33-of-36
  statement: The ISC sum score is higher in the same than in the other condition for 33 of the 36
    participants.
  source: Discussion, Intersubject Correlation, paragraph 1; Figure 3A
  quote: the ISC sum scores were higher in the same than in the other condition for 33 out of 36
    participants
  expected:
  - quantity: participants with a higher ISC sum score in the same condition
    value: 33
    tolerance: 3.3
    unit: participants
  depends_on:
  - fig3a-isc-same-higher
- id: fig3c-components-1-2-higher
  statement: The attentional effect on ISC is present in each of the first two components.
  source: Results, Intersubject Correlations, paragraph 1; Figure 3C
  quote: as well as for the ISC scores of the first two components
  statistics:
  - about: component 1, same against other
    test: paired sample t-test
    statistic: t = 7.93
    p: 0.001
    p_relation: "<"
    n: 36 participants
  - about: component 2, same against other
    test: paired sample t-test
    statistic: t = 6.2
    p: 0.001
    p_relation: "<"
    n: 36 participants
  criterion: As fig3a-isc-same-higher, for the ISC scores of components 1 and 2 separately. Reproduced
    when the same score is higher at p < 0.05 for both, partially reproduced when for one. No
    correction for multiple comparisons is reported or in the code.
  depends_on:
  - fig3a-isc-same-higher
- id: fig3c-component-3-no-difference
  statement: For the third component there is no evidence of a difference in ISC between the same and
    other conditions.
  source: Results, Intersubject Correlations, paragraph 1; Figure 3C
  quote: For the third component there was no evidence for a difference in ISC scores between the same
    and other conditions
  statistics:
  - test: paired sample t-test
    statistic: t = 1.5
    p: 0.14
    n: 36 participants
  criterion: A claim of absence, judged on the paper's test, a paired two-sided t-test of the third
    component's ISC scores, same against other. Reproduced when p is 0.05 or more, not reproduced when
    p < 0.05. The mean difference is reported either way.
  depends_on:
  - fig3a-isc-same-higher
- id: fig3c-components-above-chance
  statement: Of the three strongest components, only the first and second have ISC scores above chance.
  source: Results, Intersubject Correlations, paragraph 1; Figure 3C
  quote: Only the ISC score of the first and second component revealed above chance level effects
  criterion: Chance is the 95th percentile of ISC scores from 100 repeats in which each participant's
    data are circularly shifted by a random amount, all channels together, for each component and
    condition (Methods, Attentional Effect on Intersubject Correlations). As in the code
    (02_ISC_05_plot_ISC_figure), the percentile is taken over all participants and repeats pooled, and
    the mean ISC score over participants is compared with it. The text does not say in which condition
    a component must exceed chance. The readings are (a) in the same condition; (b) in both
    conditions; (c) in at least one. Reproduced when, under one reading, components 1 and 2 are above
    chance and component 3 is not. The random seed is not given.
  depends_on:
  - fig3a-isc-same-higher
- id: fig3b-classify-left
  statement: Participants attending to the left story are identified from their ISC sum score with
    left-attending participants with an accuracy (area under the ROC curve) of 97.83%, above the
    chance level of 65.94%.
  source: Results, Intersubject Correlations, paragraph 1; Figure 3B
  quote: Classifying whether participants attended to the left story, using their ISC sum score with
    participants who attended to the left story, yielded an accuracy of 97.83% ... Both classification
    accuracies were clearly above chance level, which was at 65.94%
  expected:
  - quantity: area under the ROC curve, left story
    value: 97.83
    tolerance: 9.783
    unit: '%'
  - quantity: chance level of the area under the ROC curve
    value: 65.94
    tolerance: 6.594
    unit: '%'
  criterion: ISC, with a projection computed only on left-attending participants, the scored one left
    out (Methods, Attentional Effect on Intersubject Correlations; 02_ISC_04_left_right). The ISC sum
    scores of all 36 participants with the left-attending ones classify left against right. Chance is
    the 95th percentile of the area under the curve over 1000 random permutations of the labels; the
    code pools the permutations of the left and right classifications into one level. Reproduced when
    the area is within tolerance and above the chance level computed. The random seed is not given.
- id: fig3b-classify-right
  statement: Participants attending to the right story are identified from their ISC sum score with
    right-attending participants with an accuracy (area under the ROC curve) of 80.05%, above the
    chance level of 65.94%.
  source: Results, Intersubject Correlations, paragraph 1; Figure 3B
  quote: Classifying whether participants attended to the right story, using their ISC sum score with
    participants who attended to the right story, yielded an accuracy of 80.05%. Both classification
    accuracies were clearly above chance level, which was at 65.94%
  expected:
  - quantity: area under the ROC curve, right story
    value: 80.05
    tolerance: 8.005
    unit: '%'
  - quantity: chance level of the area under the ROC curve
    value: 65.94
    tolerance: 6.594
    unit: '%'
  criterion: As fig3b-classify-left, with the projection and the scores computed on right-attending
    participants. Reproduced when the area is within tolerance and above the chance level computed.
- id: figs2-patterns-similar
  statement: Apart from their sign, the spatial patterns of the ISC components do not differ strongly
    between left-attending participants, right-attending participants and all participants.
  source: Results, Intersubject Correlations, paragraph 1; Figure 3D and Supplementary Figure 2
  quote: Keeping in mind sign ambiguities, the spatial patterns of the left and right condition did not
    differ strongly from each other, nor from the condition-independent patterns
  criterion: ISC projections computed on the left-attending, the right-attending and all participants,
    none left out, and turned into spatial patterns A = Rw*W/(W'*Rw*W), with Rw the unshrunk
    within-participant covariance (Methods, Attentional Effect on Intersubject Correlations;
    02_ISC_04_fmodel). The three strongest components are compared, as in the figures. The paper
    compares the maps by eye, and neither the text nor the code gives a measure or a threshold. The
    readings of "did not differ strongly" are (a) each component resembles the component of the same
    rank in the other two sets, once signs are aligned; (b) the same three patterns occur in each set,
    whatever their rank. The maps are shown sign-aligned for both, and the pattern correlations over
    the 16 channels are given as a description only, since the paper sets no value for them to reach.
- id: disc-isc-less-above-chance-than-cap
  statement: ISC sum scores, and the scores of individual components, are less often above chance for
    cEEGrid data than for the cap EEG recorded at the same time.
  source: Discussion, Intersubject Correlation, paragraph 1
  quote: When comparing the ISC sum scores of cap-EEG with those of cEEGrid data, it becomes apparent
    that the cEEGrid based ISC sum scores are less often above chance. This is also the case for the
    ISC scores of the individual components
  data: with_inputs
  criterion: The number of participants whose ISC sum score, and the number of components whose mean
    score, exceed the chance level of fig3c-components-above-chance (for the sum score, the 95th
    percentile of the shifted sum scores, 02_ISC_05_plot_ISC_figure), against the same counts for cap
    EEG in Rosenkranz et al. (2021). The paper gives neither count and does not say where the cap
    EEG data are. Reproduced when both cEEGrid counts are the lower ones, in the same and in the other
    condition. The cEEGrid counts alone cannot decide the claim.
  depends_on:
  - fig3c-components-above-chance
- id: fig4b-entropy-decreases
  statement: The grand average spectral entropy decreases over the 30 min (rho = -0.81).
  source: Results, Spectral Entropy, paragraph 1; Figure 4B
  quote: The grand average spectral entropy decreased over time
  statistics:
  - test: Spearman rank correlation
    statistic: rho = -0.81
    p: 0.001
    p_relation: "<"
    n: 30 one-minute segments
  expected:
  - quantity: Spearman correlation of grand average spectral entropy with segment number
    value: -0.81
    tolerance: 0.081
  criterion: ENTROPY, averaged over the 36 participants, correlated with the segment number 1 to 30.
    Reproduced when rho is within tolerance with p < 0.05; partially reproduced when it is negative
    with p < 0.05 outside the tolerance. The average over all 16 channels, as in the code, is shown
    as a variant.
- id: figs3-entropy-individual
  statement: Within participants, spectral entropy decreases significantly over time in 12, increases in
    5 and does not change in 19.
  source: Results, Spectral Entropy, paragraph 1; Supplementary Figure 3
  quote: On an individual level the spectral entropy significantly decreased over time for 12
    participants while it significantly increased for 5 participants. For the remaining 19 participants
    there was no significant change over time
  expected:
  - quantity: participants with a significant decrease
    value: 12
    tolerance: 1.2
    unit: participants
  - quantity: participants with a significant increase
    value: 5
    tolerance: 0.5
    unit: participants
  - quantity: participants with no significant change
    value: 19
    tolerance: 1.9
    unit: participants
  criterion: ENTROPY per participant, Spearman correlation with the segment number, two-sided, p <= 0.05
    without correction (03_SpE_05_plot_entropy_supp_figure; significant_stars.m). The paper disagrees
    with itself. The panel titles of Supplementary Figure 3 show 12 significant decreases, 3
    significant increases (rho 0.62, 0.57 and 0.62) and 21 panels marked n.s., where the Results say 12, 5
    and 19. The readings are (a) the counts of the Results; (b) the counts of the figure, 12, 3 and
    21, each with a 10% tolerance. Reproduced when all three counts match under one reading, and the
    notes say which. Partially reproduced when the number of decreases is within tolerance and
    exceeds the number of increases. The average over all 16 channels, as in the code that draws the
    figure, is shown as a variant.
- id: fig4c-alpha-increases
  statement: The grand average normalized alpha power (8 to 12 Hz) increases over the 30 min (rho =
    0.82).
  source: Results, Spectral Entropy, paragraph 1; Figure 4C
  quote: the grand average alpha power significantly increased over time
  statistics:
  - test: Spearman rank correlation
    statistic: rho = 0.82
    p: 0.001
    p_relation: "<"
    n: 30 one-minute segments
  expected:
  - quantity: Spearman correlation of grand average alpha power with segment number
    value: 0.82
    tolerance: 0.082
  criterion: The normalized power of ENTROPY, averaged over the bins from 8 to 12 Hz, non-artifactual
    channels and participants, correlated with the segment number (Methods, Spectral Entropy;
    03_SpE_05_plot_entropy_figure). Reproduced when rho is within tolerance with p < 0.05; partially
    reproduced when it is positive with p < 0.05 outside the tolerance.
- id: fig5-gain-isc-correlate
  statement: Across participants, the attentional gain in speech envelope tracking correlates positively
    with the attentional effect on ISC sum scores (rho = 0.3).
  source: Results, Relation Between Attentional Measures, paragraph 1; Figure 5
  quote: The attentional gain observed in speech envelope tracking (Corr att –Corr ign ) correlated
    positively with the attentional effect observed in the ISC sum scores
  statistics:
  - test: Spearman rank correlation
    statistic: rho = 0.3
    p: 0.04
    n: 36 participants
  expected:
  - quantity: Spearman correlation of attentional gain with the ISC same minus other effect
    value: 0.3
    tolerance: 0.03
  criterion: Per participant, the attended minus ignored correlation of DECODE (ASR, INDIVIDUAL
    hyperparameters, standard cross-validation) averaged over the 30 segments, against the ISC sum
    score same minus other (Methods, Relation Between Attentional Measures). The paper does not say
    that its test is one-sided; the code tests for a positive correlation only, and the printed p
    agrees with that (a two-sided test of rho = 0.3 with 36 participants gives p of about 0.075).
    Judged on the one-sided test, as the code settles it. Reproduced when rho is within tolerance with
    p < 0.05; partially reproduced when it is positive with p < 0.05 outside the tolerance. The
    two-sided p is reported beside it. Open detail D1.
  depends_on:
  - fig2c-individual-hyperparameters-better
  - fig3a-isc-same-higher
- id: figs4a-gain-entropy-none
  statement: Across participants there is no evidence of a relation between the attentional gain in
    speech envelope tracking and the spectral entropy (rho = -0.22).
  source: Results, Relation Between Attentional Measures, paragraph 1; Supplementary Figure 4A
  quote: There was no evidence for a relation between the attentional gain observed in speech envelope
    tracking and the spectral entropy, neither for any individual participant nor for the time
    aggregated analysis
  statistics:
  - test: Spearman rank correlation
    statistic: rho = -0.22
    p: 0.19
    n: 36 participants
  criterion: A claim of absence, judged on the paper's test, a two-sided Spearman correlation
    (04_BTW_01_plot_AAD_ISC_SpE_supp_figure) of the gain of fig5-gain-isc-correlate with ENTROPY
    averaged over the 30 segments. Reproduced when p is 0.05 or more, not reproduced when p < 0.05.
    Rho is reported either way, as is the average over all 16 channels, which the code uses.
  depends_on:
  - fig2c-individual-hyperparameters-better
- id: results-gain-entropy-none-within
  statement: In no individual participant is there evidence of a relation over time between the
    attentional gain in speech envelope tracking and the spectral entropy.
  source: Results, Relation Between Attentional Measures, paragraph 1
  quote: There was no evidence for a relation between the attentional gain observed in speech envelope
    tracking and the spectral entropy, neither for any individual participant
  criterion: A claim of absence. For each participant, the Spearman correlation over the 30 segments of
    the attended minus ignored correlation (ASR, INDIVIDUAL hyperparameters, standard
    cross-validation) with ENTROPY (Methods, Relation Between Attentional Measures, first analysis).
    The paper reports no values, and the code does not hold this analysis. It mentions no correction
    for the 36 tests, so the test is taken as written, uncorrected at 0.05 and two-sided like the
    code's other test of these two measures. Reproduced when no participant has p < 0.05, not
    reproduced when any does. The number of such participants is reported, with the number that remain
    after a Bonferroni correction as a variant.
  depends_on:
  - fig2c-individual-hyperparameters-better
- id: figs4b-isc-entropy-none
  statement: Across participants there is no evidence of a relation between the attentional effect on ISC
    sum scores and the spectral entropy (rho = 0.06).
  source: Results, Relation Between Attentional Measures, paragraph 1; Supplementary Figure 4B
  quote: There was no evidence for a relation between the attentional effect observed in ISC sum scores
    and the spectral entropy values averaged over time
  statistics:
  - test: Spearman rank correlation
    statistic: rho = 0.06
    p: 0.73
    n: 36 participants
  criterion: A claim of absence, judged on the paper's test, a two-sided Spearman correlation
    (04_BTW_01_plot_AAD_ISC_SpE_supp_figure) of the ISC sum score same minus other with ENTROPY
    averaged over the 30 segments. Reproduced when p is 0.05 or more, not reproduced when p < 0.05.
    Rho is reported either way, as is the average over all 16 channels, which the code uses.
  depends_on:
  - fig3a-isc-same-higher
EOF
python tools/claims_check.py claims/holtze-2022.yaml paper/10.3389-fnins.2022.869426.txt
python -c "
import yaml;c=yaml.safe_load(open('claims/holtze-2022.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')])
from scipy.stats import t;T=.3*(34/.91)**.5;print(2*t.sf(T,34))"
grep -n -i -e '—' -e rather claims/holtze-2022.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
from math import *
T=.3*sqrt(34/.91);n=34;c=gamma(17.5)/(sqrt(n*pi)*gamma(17));h=1e-4
print(2*sum(c*(1+(T+i*h)**2/n)**-17.5*h for i in range(400000)), .5+1.644854*sqrt(.25/34))
b=lambda k:sum(comb(30,i) for i in range(k,31))/2**30
print(b(19),b(20))"
```

```
0.07546478300341049 0.6410450668829981
0.10024421103298664 0.04936857335269451
```

**Agent**

I wrote `claims/holtze-2022.yaml` with 22 claims. It passes the checker with 0 problems and is not committed.

## Text read
- **Paper:** the published article from Europe PMC (PMC9111016), including the main text, Methods and figure legends.
- **Supplement:** `Data_Sheet_1.docx`, legends plus the images of Supplementary Figures 1 to 3. Figure 4 I read from its legend only.
- **Code:** the paper's v1.1 (commit 95debb0, Zenodo 6379903), and `mTRFattncrossval.m` and `mTRFpartition.m` from mTRF-Toolbox v2.1.
- **Dataset:** I did not look at its files.

## Counts
| Field | Claims |
|---|---|
| Quote | 22 |
| Statistics | 11 (12 tests) |
| Criterion | 21 |
| Expected values | 12 |

The claim without a criterion (33 of 36 participants) is settled by its expected value.

## Details left open, with the readings named
- **Delay correction (54 and 70 ms):** either already applied in the archived data, or still to be applied. The code applies none. This affects every envelope tracking claim.
- **Block selection, Jaeger participants:** described only as pseudo-random. The code reads the list from the dataset's `subj_info.mat`; without it the selection cannot be repeated.
- **Intersubject correlation (ISC) components above chance:** in the same condition, in both, or in at least one.
- **Similarity of spatial patterns:** component by component, or the same set of patterns in any order. The paper gives no measure or threshold.
- **Entropy and tracking within participants:** no values, correction or code given. It is judged uncorrected at 0.05, with Bonferroni as a variant.
- **Chance level for decoding:** the code's adjusted Wald limit (64.1%) or an exact binomial threshold (66.7%).
- **Nested cross-validation:** segments drawn separately per participant (Methods) or shared across participants (code).

## Where the paper disagrees with itself or its code
- **Participants with rising entropy:** the Results say 12 decreases, 5 increases and 19 unchanged. Supplementary Figure 3 shows 12, 3 and 21. Both are named as readings.
- **Figure 5, p = 0.04:** the code uses a one-sided test, which the paper does not say. The two-sided p for rho = 0.3 is about 0.075.
- **Power change after artifact correction:** the Results say 8 to 12 Hz; the Methods, supplement and code say 2 to 8 Hz, which I followed.
- **Entropy average:** the Methods exclude artifactual channels, but the code averages all 16. The Methods are followed, with the code as a variant.
- **Smaller differences, named as variants:** ISC filter order, the nested tie-break, Spearman or Pearson in the legends, and the hyperparameters used without artifact correction.

## Missing from the paper
- The mean accuracies under nested cross-validation are not in the text.
- The cap EEG counts and their data location are missing, so the cEEGrid versus cap comparison cannot be decided from this dataset alone (marked `with_inputs`).
- There was no PDF and no main-figure images, so I could not check values shown only in Figures 2 to 5.

## End of run

26 turns, 3 minutes, $1.89 at API prices, result: success.
