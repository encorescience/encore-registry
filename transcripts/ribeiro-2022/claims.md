# ribeiro-2022 · claims · run 52452119556

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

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

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; wc docs/protocol.md; grep -n '^#' docs/protocol.md; ls claims/ribeiro* ; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 200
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
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.75722.txt",
 "limit": 130,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.75722.txt",
 "offset": 131,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The text is complete, with Methods and figure supplement legends. Next is the linked code.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q https://github.com/CIBIT-ICNAS/2021_Ribeiro_BrainVariability_Aging repo; cd repo && git log --oneline | head; git log -1 --format='%H %ad'; git ls-files | xargs wc -c
```

```
Exit code 123
e26e2e2 manuscript_revisions
4a6a7b8 revisions
6a75068 Update RTvsCueLockERP_per_task_residuals_bslnampphase.m
356f98e figures
98cb1d5 further revisions
add4f6f changed figures
cd00a19 ongoing revisions
a765887 add data with task parameters
c8b1fc6 Initial commit
e26e2e2ca77e95bdd1db48cb850273e6fd2c9940 Tue May 3 10:27:52 2022 +0100
    66 .gitattributes
  7527 Figure1/a1_RTandAccuracy_analysis_gng_withSlowTrials.m
  6389 Figure1/a2_RTandAccuracy_analysis_detection_withSlowTrials.m
 10877 Figure1/a3_SubjectsWithNoBehavioralData_AnalysisFromEEG.m
  6319 Figure1/a4_group_behavioral_analysis_witherrors_YvsO.m
  7397 Figure1/a5_plot_reaction_time_std.m
   707 Figure1/data_with_task_parameters_for_RT_analyses/AB10/D1/Imperative2WarningTime.mat
   707 Figure1/data_with_task_parameters_for_RT_analyses/AB10/D1/Warning2ImperativeTime.mat
   186 Figure1/data_with_task_parameters_for_RT_analyses/AB10/D1/anticipatory_keys.mat
[... 110 more lines not kept]
```

**Agent**

The repo also contains behavioural `.mat` data, which I won't open. I'll read only the scripts.

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; git ls-files | grep -v '\.mat$' | xargs -d '\n' wc -lc; git ls-files | grep '\.mat$' | grep -v data_with_task
```

```
2     66 .gitattributes
   201   7527 Figure1/a1_RTandAccuracy_analysis_gng_withSlowTrials.m
   173   6389 Figure1/a2_RTandAccuracy_analysis_detection_withSlowTrials.m
   223  10877 Figure1/a3_SubjectsWithNoBehavioralData_AnalysisFromEEG.m
   156   6319 Figure1/a4_group_behavioral_analysis_witherrors_YvsO.m
   168   7397 Figure1/a5_plot_reaction_time_std.m
   716  34710 Figure11_Figure11-supplement1/RTcorr_PupilBsln_PupilResid_bslnampphase.m
   953  41742 Figure11_Figure11-supplement1/RTvsCueLockERP_per_task_residuals_bslnampphase.m
  1393  67257 Figure12/RTvsCueLockERP_Pupil_per_task_residuals_bslnampphase.m
wc: '"Figure2_Figure2\342\200\223supplement1/Figure2A/eeglab_analysis_5_channellevel_FCz_CorrectTrialsNoErr.m"': No such file or directory
wc: '"Figure2_Figure2\342\200\223supplement1/Figure2B/eeglab_analysis_5_channellevel_AllChannels_CorrectNoErr_StDev.m"': No such file or directory
wc: '"Figure2_Figure2\342\200\223supplement1/Figure2C/CueLockERPamp_and_std_per_task.m"': No such file or directory
   667  29317 Figure3/RTvsCueLockERP_per_task.m
wc: '"Figure4_Figure4\342\200\223supplement1/pupil_std_percent_signal_change.m"': No such file or directory
  1103  54080 Figure5_Figure5-supplement1/foof_analysis_power_spectrum_thresh1_4pks_all_chans.m
   213   9878 Figure5_Figure5-supplement1/pre_stimulus_power_spectrum.m
   697  33881 Figure6_Figure6-supplement1/foof_analysis_pupil_PSD_20s_long_epochs.m
   179   8047 Figure6_Figure6-supplement1/pupil_spectrum_long_epochs.m
   375  18892 Figure7_Figure8/ERPvariability_adjusted4spectral_properties.m
   442  19326 Figure7_Figure8/ERPvariability_adjusted4spectral_properties_allchannels.m
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/Figure1; cat a1*.m a3*.m a4*.m a5*.m
```

```
<persisted-output>
Output too large (31.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e5c5e9bd-4237-431b-86c4-187f81561567/tool-results/bdan4e31s.txt

Preview (first 2KB):
% REACTION TIME ANALYSIS AND ACCURACY ANALYSIS - gng
% Maria Ribeiro Feb 2016 updated June 2016
% imperative times - reaction times go trials
% anticipatory_times - responses to cue (warning stimulus)
% slow responses with error warning imperative_times > 0.7 
% blank_times - trials with no imperative stimulus
% blank_keys - incorrectly pressed keys in blank trials
% nogo_keys - incorrect responses to no-go stimulus

clear
younger=[4 9 10 13 15 16 25 26 28 31 34 36 42 44 45 46 50 51 53 54 56 59 62 66 68 72 74 76 78 80 81 82 84 85]; % 33 behaviour not saved
older=[7 8	11	12	14	17	20	21	22	23	32	35	37	41	43	47 48 49 52 55	57	58	60	61	63	64  65	67	69	70	71	73	75  77  79 83   86]; % 19 behaviour not saved

Subjects_G_RT=zeros(11, 1);
participants=[younger older];
task={'D1', 'D2', 'G1', 'G2'};
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; echo $PWD; cat README.txt; sed -n 60,201p Figure1/a1*.m
```

```
/tmp/claude-1001/code/repo
Code for

Slow fluctuations in ongoing brain activity decrease in amplitude with ageing yet their impact on task-related evoked responses is dissociable from behaviour
Maria J. Ribeiro, Miguel Castelo-Branco
bioRxiv 2021.11.18.467545; doi: https://doi.org/10.1101/2021.11.18.467545 


Task and acquisition parameters are described in detail in
Age-related differences in event-related potentials and pupillary responses in cued reaction time tasks.
Maria J. Ribeiro, Miguel Castelo-Branco. Neurobiol Aging. 2019 Jan;73:177-189. doi: 10.1016/j.neurobiolaging.2018.09.028


Analyses scripts run on Matlab and depend on:

	eeglab functions - https://sccn.ucsd.edu/eeglab/index.php
		in topoplot function change line 275 to COLORARRAY  = { [0 0 0] [0.5 0 0] [0 0 0] }; to make circles black
	
	Pupillary waveform deblinking Matlab code stublinks.m from https://sites.pitt.edu/~gsiegle/

[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; cat Figure1/a4*.m; sed -n 1,223p Figure1/a3*.m
```

```
% Calculate group RT and accuracy
% Maria Ribeiro - June 2016

% correct reaction time
% median, mean and standard deviation

clear
young=[4	6	9	10	13	15	16	25	26	28	31	33	34	36	42	44	45	46	50	51	53	54	56	59	62	66	68	72	74	76	78	80	81	82	84	85];%33 behavior data not saved estimated from EEG!
older=[7	8	11	12	14	17	19	20	21	22	23	32	35	37	38  41	43	47	48	49	52	55	57	58	60	61	63	64	65	67	69	70	71	73	75	77	79	83  86]; % 19 and 38 behavior data not saved estimated from EEG

% younger group analysis
b=0;
for s=young
b=b+1;
clearvars -except young older b YoungerGroup_G_RT YoungerGroup_D_RT YoungerGroup_D_errors YoungerGroup_G_errors task s

cd(strcat('E:\ProjectAgingNeuromodulation\AuditoryResearch\AuditoryTask_EyeTracking_EEG_lab94\AB', num2str(s),'\BehavioralAnalysis'));
%% REACTION TIME ANALYSIS
% load reaction times
load D_RT_WithSlow.mat
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; cat Figure1/a5*.m; cat preprocessing_eeg/eeglab_analysis_1.m preprocessing_eeg/eeglab_analysis_2a.m preprocessing_eeg/eeglab_analysis_2b*.m  preprocessing_eeg/eeglab_analysis_3.m
```

```
% plots reaction time standard devisation both groups both tasks
% data calculated in G:\ProjectAgingNeuromodulation\AuditoryResearch\BehavioralAnalysis\group_behavioral_analysis_witherrors_YvsO.m
load_dir = 'G:\ProjectAgingNeuromodulation\AuditoryResearch\BehavioralAnalysis\';

load([load_dir, 'YoungerGroup_D_RT']); % median, mean, std
load([load_dir, 'YoungerGroup_G_RT']);
load([load_dir, 'OlderGroup_D_RT']);
load([load_dir, 'OlderGroup_G_RT']);

% plot_all_data_2tasks(YoungerGroup_D_RT(:, 3), YoungerGroup_G_RT(:, 3), OlderGroup_D_RT(:, 3), OlderGroup_G_RT(:, 3),...
%     'Reaction time SD (s)')
% plot_all_data_2tasks(YoungerGroup_D_RT(:, 1), YoungerGroup_G_RT(:, 1), OlderGroup_D_RT(:, 1), OlderGroup_G_RT(:, 1),...
%     'Reaction time (s)')

plot_all_data_onetask(YoungerGroup_G_RT(:, 1), OlderGroup_G_RT(:, 1), 'Reaction time (s)')
plot_all_data_onetask(YoungerGroup_G_RT(:, 3), OlderGroup_G_RT(:, 3), 'Reaction time SD (s)')
plot_all_data_onetask(YoungerGroup_G_RT(:, 3)./YoungerGroup_G_RT(:, 2), OlderGroup_G_RT(:, 3)./OlderGroup_G_RT(:, 2), 'Reaction time CV')

[H,P,CI,STATS] = ttest2(YoungerGroup_G_RT(:, 1), OlderGroup_G_RT(:, 1)) 
[H,P,CI,STATS] = ttest2(YoungerGroup_G_RT(:, 3), OlderGroup_G_RT(:, 3)) 
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; cat preprocessing_eeg/eeglab_analysis_4*.m; cat preprocessing_pupil/*.m
```

```
% behavioral analysis by eeg triggers - after rejection of periods with
% artifacts!
% Maria Ribeiro - May 2016
% Triggers 
% 9 - start recording StarRec
% 10 - end recording EndRec
% 8 - start recording inicrecordingposition
% 1 - cue
% 2 - target
% 3 - slow warning
% 4 - no-go stimulus
% 5 - response to target or cue
% 6 - impulsive response to no-go stimulus
% 7 - warning following impulsive response
% 11 - error warning after incorrect response to the cue or error responses between trials "ErrorWarning"
clear

younger=[4	6	9	10	13	15	16	25	26	28	31	33	34	36	42	44	45	46	50	51	53	54	56	59	62	66	68	72	74	76	78	80	81	82	84	85];
older=[7   8	11	12	14	17	19	20	21	22	23	32	35	37	38	41	43	47	48	49	52	55	57	58	61	63	64	65	67	69	70	71	73	75	77	79	83	86];

[... 467 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; cat Figure2*/Figure2A/*.m; cat Figure2*/Figure2B/*.m
```

```
<persisted-output>
Output too large (37.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e5c5e9bd-4237-431b-86c4-187f81561567/tool-results/bu6k9evxz.txt

Preview (first 2KB):
% STUDY = []; CURRENTSTUDY = 0; ALLEEG = []; EEG=[]; CURRENTSET=[];
clear; close all;
younger=[4	6	9	10	13	15	16	25	26	28	31	33	34	36	42	44	45	46	50	51	53	54	56	59	62	66	68	72	74	76	78	80	81	82	84	85];
older=[7   8	11	12	14	17	19	20	21	22	23	32	35	37	38	41	43	47	48	49	52	55	57	58	61	63	64	65	67	69	70	71	73	75	77	79	83	86];
x=0; y=0; z=0; w=0;
task_merged={'W', 'D', 'G'};

for p = [younger older]

participant=strcat('AB', num2str(p));
directory1=strcat('G:\ProjectAgingNeuromodulation\AuditoryResearch\AuditoryTask_EyeTracking_EEG_lab94\', participant, '\EEG\');
directory=strcat('G:\\ProjectAgingNeuromodulation\\AuditoryResearch\\AuditoryTask_EyeTracking_EEG_lab94\\', participant, '\\EEG\\');

cd(directory1);

% creating variable with FCz data
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; cat Figure2*/Figure2C/*.m | cut -c1-220 | head -c 29000; echo; echo =======; head -c 14000 Figure4*/*.m | cut -c1-220
```

```
<persisted-output>
Output too large (30KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e5c5e9bd-4237-431b-86c4-187f81561567/tool-results/btr6ma24t.txt

Preview (first 2KB):
% relies on 
% https://www.mathworks.com/matlabcentral/fileexchange/68546-crameri-perceptually-uniform-scientific-colormaps
% https://www.mathworks.com/matlabcentral/fileexchange/54585-mult_comp_perm_t2-data1-data2-n_perm-tail-alpha_level-mu-t_stat-reports-seed_state?s_tid=srchtitle

% change eeglab function topoplot so that electrode disks are plotted in
% black - line 275 COLORARRAY  = { [0 0 0] [0.5 0 0] [0 0 0] };

clear; close all;
% participants id
% eeg included participants
young_eeg=[4	6	9	10	13	15	16	25	26	28	31	33	34	36	42	44	45	46	50	51	53	54	56	59	62	66	68	72	74	76	78	80	81	82	84	85];
older_eeg=[7   8	11	12	14	17	19	20	21	22	23	32	35	37	38	41	43	47	48	49	52	55	57	58	61	63	64	65	67	69	70	71	73	75	77	79	83	86];

group = {young_eeg, older_eeg};
task={'D1', 'D2', 'G1', 'G2'};
number_of_trials_eeg = {};
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; sed -n 30,215p Figure2*/Figure2C/*.m | cut -c1-200; echo =====4; grep -v '^\s*%' Figure4*/*.m | head -230 | cut -c1-200
```

```
% create variable with data electrodes X time frames X trials -
        % starting at cue onset
        ERPs= {}; RT_incl = {}; number_of_trials = [];
       for t = 1:4
           % clear eeglab
            STUDY = []; CURRENTSTUDY = 0; ALLEEG = []; EEG=[]; CURRENTSET=[];
            % load file calculated in G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\eeglab_analysis_3.m
           filename=strcat('AB', num2str(p), '_', task{t}, '_Filt0_1_35Hz_Pupil_ManualArtRej_epochs_baselined.set');
           EEG = pop_loadset(filename, eeg_directory);
           
           % interpolate bad channels removed earlier
            if length(EEG.chanlocs)<67 && p ~= 6 && p~=38 % these participants do not have eyetracking data but have all channels ok
                [EEG] = interpol( EEG);
            end
           
                  
           % calculate reaction time for every trial and error trials to
           % exclude
            clear epoch_event;
            epoch_event=zeros(size(EEG.event, 2), 3);
[... 396 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; grep -v '^\s*$' Figure3/*.m | head -330 | cut -c1-200
```

```
% study of the factors affecting the variability in the ERP amplitude at FCz in correct go trials
% factors studied: time-on-task; pre-stim heart rate; pre-stim pupil
% diameter; pre-stim spectral parameters (exponent, alpha power)
clear; close all;
% participants id
% eeg included participants
young_eeg=[4	6	9	10	13	15	16	25	26	28	31	33	34	36	42	44	45	46	50	51	53	54	56	59	62	66	68	72	74	76	78	80	81	82	84	85];
older_eeg=[7   8	11	12	14	17	19	20	21	22	23	32	35	37	38	41	43	47	48	49	52	55	57	58	61	63	64	65	67	69	70	71	73	75	77	79	83	86];
group = {young_eeg, older_eeg};
task={'D1', 'D2', 'G1', 'G2'};
% open eeglab
[ALLEEG EEG CURRENTSET ALLCOM] = eeglab;
coeff_robust_chan = cell(2, 2);
for grp = 1:2
    part = 0;
    for p = group{grp}
        part = part + 1;
        % clear eeglab
        STUDY = []; CURRENTSTUDY = 0; ALLEEG = []; EEG=[]; CURRENTSET=[];
        % erp data - dependent variable
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; cut -c1-200 Figure5*/pre_stim*.m | head -150; echo ====6; cut -c1-200 Figure6*/pupil_spec*.m | head -140
```

```
% calculation of pre-stimulus data spectra 1 sec before cue onset
% for calculation of pre-stimulus alpha amplitude - Maria Ribeiro 21May2020
clear; close all;

younger=[4	6	9	10	13	15	16	25	26	28	31	33	34	36	42	44	45	46	50	51	53	54	56	59	62	66	68	72	74	76	78	80	81	82	84	85];
older=[7   8	11	12	14	17	19	20	21	22	23	32	35	37	38	41	43	47	48	49	52	55	57	58	61	63	64	65	67	69	70	71	73	75	77	79	83	86];
participants = {younger, older}; task={'W1', 'D1', 'D2', 'G1', 'G2'};
% start eeglab
[ALLEEG EEG CURRENTSET ALLCOM] = eeglab;

for group = 2%1:2
    count = 0;
    for p = participants{group}
        count = count+1;
        participant=strcat('AB', num2str(p));
        dir_data=strcat('G:\ProjectAgingNeuromodulation\AuditoryResearch\AuditoryTask_EyeTracking_EEG_lab94\', participant, '\EEG\');
        for t = 1:5
            % clear eeglab
            STUDY = []; CURRENTSTUDY = 0; ALLEEG = []; EEG=[]; CURRENTSET=[];
            %load file - from eeglab_analysis_2b_synchronize_pupil
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; grep -v '^\s*$' Figure5*/foof*.m | head -420 | cut -c1-190
```

```
% fooof analysis at chosen electrode - pre-stimulus epoch 3.5 sec before cue
% onset
clear; close all
% load data - data were calculated here:
% G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\pre_stimulus_power_spectrum.m
cd 'G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\three_seconds_baseline_power_spectra';
load PowerSpectralDensity_Young; load PowerSpectralDensity_Older; load Frequencies;
load('G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\chanlocs.mat');
% loop through electrodes
for chan = 1:59
    % avg power spectrum across trials
    % group: 1 = young; 2 = older; task: 1 = passive; 2 = simple RT; 3 = gng
    for p = 1:size(PowerSpectralDensity_Young, 1)
        avg_power_spectrum_young(1, p, :) = mean(PowerSpectralDensity_Young{p, 1, chan}, 2);
        avg_power_spectrum_young(2, p, :) = mean([PowerSpectralDensity_Young{p, 2, chan} PowerSpectralDensity_Young{p, 3, chan}], 2);
        avg_power_spectrum_young(3, p, :) = mean([PowerSpectralDensity_Young{p, 4, chan} PowerSpectralDensity_Young{p, 5, chan}], 2);
    end
    for p = 1:size(PowerSpectralDensity_Older, 1)
        avg_power_spectrum_older(1, p, :) = mean(PowerSpectralDensity_Older{p, 1, chan}, 2);
        avg_power_spectrum_older(2, p, :) =  mean([PowerSpectralDensity_Older{p, 2, chan} PowerSpectralDensity_Older{p, 3, chan}], 2);
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; grep -v '^\s*$' Figure6*/foof*.m | head -330 | cut -c1-190
```

```
% fooof analysis pupil
% onset
clear; close all
% load data - data were calculated here:
% G:\ProjectAgingNeuromodulation\AuditoryResearch\PupilDilation_analysis\PupilVariability\pupil_spectrum_long_epochs.m
cd('G:\ProjectAgingNeuromodulation\AuditoryResearch\PupilDilation_analysis\PupilVariability\');
load Pupil_PSD_20s_epochs_Young; load Pupil_PSD_20s_epochs_Older; load Frequencies_20s_epochs;
Frequencies = Frequencies_20s_epochs;
% avg power spectrum across runs of same task condition
% group: 1 = young; 2 = older; task: 1 = passive; 2 = simple RT; 3 = gng
% Pupil_PSD_Young = task run x participant x frequencies
PSD_per_condition_young(1, :, :) = Pupil_PSD_20s_epochs_Young(1, :, :);
PSD_per_condition_young(2, :, :) = mean(Pupil_PSD_20s_epochs_Young(2:3, :, :), 1);
PSD_per_condition_young(3, :, :) = mean(Pupil_PSD_20s_epochs_Young(4:5, :, :), 1);
PSD_per_condition_older(1, :, :) = Pupil_PSD_20s_epochs_Older(1, :, :);
PSD_per_condition_older(2, :, :) = mean(Pupil_PSD_20s_epochs_Older(2:3, :, :), 1);
PSD_per_condition_older(3, :, :) = mean(Pupil_PSD_20s_epochs_Older(4:5, :, :), 1);
%% fooof analyses
% best settings to avoid overfitting:
% https://fooof-tools.github.io/fooof/auto_tutorials/plot_07-TroubleShooting.html#sphx-glr-auto-tutorials-plot-07-troubleshooting-py
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; grep -v '^\s*$' Figure7_Figure8/ERPvariability_adjusted4spectral_properties.m | head -200 | cut -c1-260; echo; echo ====P; grep -v '^\s*$' Figure7_Figure8/Pupil*.m | head -170 | cut -c1-260
```

```
% regress out or adjust for spectral properties in pre-stim EEG out of ERP
% variability - 26Nov2002 - Maria Ribeiro
clear; close all
% load ERP variability variables calculated in
% G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\eeglab_analysis_5_channellevel_AllChannels_CorrectNoErr_StDev.m
cd('G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\ERP_variability\');
load_dir = 'G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\ERP_variability\';
load([load_dir 'ERP_avg_amp_stdev_young']);
load([load_dir 'ERP_avg_amp_stdev_older']);
% load PSD fooof variables for regression - FCz fitting with 4 peaks
% calculated in foof_analysis_power_spectrum_FCz_thresh1_4pks
table_dir = 'G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\three_seconds_baseline_power_spectra\';
filename = 'foof_results_FCz_thresh1_width8_4pks.xlsx';
T = readtable([table_dir filename]);
% exclude outliers with R2 z-score (calculated in the fisher r-to-z
% transformed) >2.5
% outliers_young = find(abs(T.zscore_fisherR2Z_simpleRT(T.group==1))>2.5);
% outliers_older = find(abs(T.zscore_fisherR2Z_simpleRT(T.group==2))>2.5);
% T(abs(T.zscore_fisherR2Z_simpleRT)>2.5, :) = [];
% ERP_avg_amp_stdev_young(:, outliers_young, :) = [];
[... 353 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; grep -n -A45 'function scatter_and_corr' Figure7_Figure8/ERPvariability_adjusted4spectral_properties.m; echo ====7A; grep -v '^\s*$' Figure7_Figure8/Figure7A/corr_aperiodic_spect_ERPstdev.m | cut -c1-230 | head -110; echo ==; grep -v '^\s*$' Figure7_Figure8/Figure7A/corr_aperiodic_spect_Pupilstdev.m | cut -c1-230| head -100
```

```
281:function scatter_and_corr(X, Y, ylabel_txt, xlabel_txt, title_txt, incl_txt, xlim_min)
282-    [r, p] = corrcoef(X, Y);
283-    figure;
284-    plot(X, Y, 'o', 'color', 'k',  'MarkerSize',12, 'LineWidth', 1.5); 
285-    if p(1, 2)<.05
286-        lsline;
287-    end
288-    box off
289-    ax = gca; ax.FontSize = 24; ax.FontName = 'Arial';ax.Color = 'none';
290-    ax.LineWidth = 2.5; 
291-    ylabel(ylabel_txt, 'FontSize', 32, 'FontWeight','normal');
292-    xlabel(xlabel_txt, 'FontSize', 32, 'FontWeight','normal');
293-    title(title_txt, 'FontSize', 32, 'FontWeight','normal');
294-    axis([xlim_min inf -inf inf])
295-    xl = xlim; yl = ylim;
296-    xt = .1*(xl(2)-xl(1))/4+xl(1); yt = 3.5*(yl(2)-yl(1))/4+yl(1);
297-    str = {['r = ' num2str(r(1, 2))], ['p = ' num2str(p(1, 2))]}
298-    if incl_txt
299-        text(xt,yt,str,'FontSize',14)
300-    end
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; grep -v '^\s*$' Figure7_Figure8/ERPvariability_adjusted4spectral_properties_allchannels.m | cut -c1-230 | head -260
```

```
% correlations between spectral parameters from fooof analysis and CNV
% variability for all EEG channels
clear; close all
% start eeglab
[ALLEEG EEG CURRENTSET ALLCOM] = eeglab;
% load spectral parameters
% calculated in C:\Users\Maria Ribeiro\Documents\GitHub\2021_Ribeiro_BrainVariability_Aging\Figure5\foof_analysis_power_spectrum_thresh1_4pks_all_chans.m
cd 'G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\fooof_all_channels';
load r_squared_error_older % (task, p, chan, r2 and error)
load r_squared_error_young
load exponent_young; load exponent_older; load offset_young; load offset_older; 
load oscillations_power_young; load oscillations_power_older
% load CNV variability data
% load ERP variability variables calculated in
% C:\Users\Maria Ribeiro\Documents\GitHub\2021_Ribeiro_BrainVariability_Aging\Figure2\Figure2C
load_dir = 'G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\ERP_variability\';
load([load_dir 'ERP_std']); % group x task - participant x channel
% % find outliers - did not exclude outliers!
% for task = 1:3
%     for chan = 1:59
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; grep -v '^\s*$' Figure9_Figure10/Figure9_Figure10A/CueLockFCzvsTimeOnTask_AlphaPOz_FCzbslnampphase_per_task.m | cut -c1-230 | head -270
```

```
% study of the factors affecting the variability in the ERP amplitude at FCz in correct go trials
% factors studied: time-on-task; pre-stim spectral
% parameters (alpha power); pre-stim eeg phase
% amplitude
clear; close all;
% participants id
% eeg included participants
young_eeg=[4	6	9	10	13	15	16	25	26	28	31	33	34	36	42	44	45	46	50	51	53	54	56	59	62	66	68	72	74	76	78	80	81	82	84	85];
older_eeg=[7   8	11	12	14	17	19	20	21	22	23	32	35	37	38	41	43	47	48	49	52	55	57	58	61	63	64	65	67	69	70	71	73	75	77	79	83	86];
group = {young_eeg, older_eeg};
task={'D1', 'D2', 'G1', 'G2'}; % two runs simple RT and two runs gng
% load epochs included in pre-stim spectral analysis - L:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\pre_stimulus_power_spectrum.m
load('G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\three_seconds_baseline_power_spectra\epochs_prestim_older.mat');
load('G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\three_seconds_baseline_power_spectra\epochs_prestim_young.mat');
% alpha power in POz calculated in G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\foof_single_trial_spectrum_POz.m
alpha_dir = 'G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\three_seconds_baseline_power_spectra\single_trial_pre_stim_spectra_POz';
% open eeglab
[ALLEEG EEG CURRENTSET ALLCOM] = eeglab;
betas_young = cell(2, 1); betas_older = cell(2, 1); erp_resd_alpha_bslnphase_std = cell(2, 2); eeg_model_rsquared = cell(2, 2);
for grp = 1:2
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; grep -v '^\s*$' Figure9_Figure10/Figure9_Figure10B/GLM_CueLPupilPerc_time_on_task_alpha_pupilBslnphase_gng.m | cut -c1-230 | head -240; echo =====BSLN; grep -v '^\s*$' Figure9_Figure10/Figure9_Figure10B/test*/*.m | cut -c1-230 | sed -n '130,300p'
```

```
% GLMs to investigate effect of run, time-on-run, pre-stim alpha and
% pre-stim pupil ou cue-locked pupil response
clear; close all;
% participants id
% eeg included participants - for alpha analysis
young_eeg=[4	6	9	10	13	15	16	25	26	28	31	33	34	36	42	44	45	46	50	51	53	54	56	59	62	66	68	72	74	76	78	80	81	82	84	85];
older_eeg=[7   8	11	12	14	17	19	20	21	22	23	32	35	37	38	41	43	47	48	49	52	55	57	58	61	63	64	65	67	69	70	71	73	75	77	79	83	86];
% pupil included participants
young_pupil = [4	9	10	13	15	16	25	26	28	31	33	34	36	42	44	45	46 50 51 53 54 56	59	62 66	68	72	74	76  78  80 81   82  84  85];
older_pupil = [7  8	11	12	14	17	19	20	21	22	23	32	35	37	41	43	47 48 49 52 55	57	58	60	61	63	64  65	67	69	70	71	73	75  77 79   83  86];
% find participants with eeg and pupil data
young = mintersect(young_eeg, young_pupil);
older = mintersect(older_eeg, older_pupil);
group = {young, older};
task={'D1', 'D2', 'G1', 'G2'};
% load epochs included in pre-stim spectral analysis - L:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\pre_stimulus_power_spectrum.m
load('G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\three_seconds_baseline_power_spectra\epochs_prestim_older.mat');
load('G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\three_seconds_baseline_power_spectra\epochs_prestim_young.mat');
% alpha power in POz calculated in G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\foof_single_trial_spectrum_POz.m
alpha_dir = 'G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\three_seconds_baseline_power_spectra\single_trial_pre_stim_spectra_POz';
[... 393 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; grep -v '^\s*$' Figure11*/RTcorr*.m | cut -c1-230 | head -330
```

```
% across trials standard deviation of amplitude of cue-locked pupil
% response durign the preparatory period before target onset
clear; close all;
younger=[4 9 10 13 15 16 25 26 28 31 33 34 36 42 44 45 46 50 51 53 54 56 59 62 66 68 72 74 76 78 80 81 82 84 85];
older=[7 8	11	12	14	17	19	20	21	22	23	32	35	37	41	43	47 48 49 52 55	57	58	60	61	63	64  65	67	69	70	71	73	75  77  79 83   86];
task={'D1', 'D2', 'G1', 'G2'};
group = {younger older};
% std_pupil = cell(2, 5); std_pupil_avg_response = cell(2, 2); pupil_avg_response = cell(2, 2);
% pupil_cuelocked_response = cell(2, 2);
% pupil_percent_signal_change = cell(2, 5); 
% open eeglab
[ALLEEG EEG CURRENTSET ALLCOM] = eeglab;
for grp = 1:2
    count = 0;
    for p = group{grp}
        count = count + 1;
        pupil_directory=strcat('G:\ProjectAgingNeuromodulation\AuditoryResearch\AuditoryTask_EyeTracking_EEG_lab94\AB', num2str(p), '\ET\');
        load([pupil_directory, 'RejectEpochsCorrect']); % data from G:\ProjectAgingNeuromodulation\AuditoryResearch\PupilDilation_analysis\pupil_analysis_3b_RejectedEpochs_SaveRunData.m
%         if intersect(p, [8, 11, 14, 15]) % in these participants use second repetition of recordign due to technical problems
%             task = {'W2', 'D1', 'D2', 'G1', 'G2'};
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; grep -v '^\s*$' Figure11*/RTvs*.m | cut -c1-230 | sed -n '20,60p;105,400p'
```

```
eeg_directory = strcat('G:\ProjectAgingNeuromodulation\AuditoryResearch\AuditoryTask_EyeTracking_EEG_lab94\AB', num2str(p), '\EEG\');
        % create variable with data electrodes X time frames X trials -
        % starting at cue onset
        epochs_erp = {}; FCz_erp = {}; RT_incl = {}; cue2target_interval_inc = {};
       for t = 1:4
             % clear eeglab
            STUDY = []; CURRENTSTUDY = 0; ALLEEG = []; EEG=[]; CURRENTSET=[];
            %load file - from eeglab_analysis_2b_synchronize_pupil
            % _RefM1M2_RemEKG_EMG_Fps_ChanLocs_RemBadCh_ica_ArtICsRem_Filt0_1_35Hz_Pupil.set
            % manual/visual removal of periods with artifacts
            % save as ..._Filt0_1_35Hz_Pupil_ManualArtRej.set
            if p == 77 && ismember(t, [1, 2])
                filename=strcat('AB', num2str(p), '_', task{t}, '_Filt0_1_35Hz_Pupil_ManualArtRej_HEO.set');
            else
                filename=strcat('AB', num2str(p), '_', task{t}, '_Filt0_1_35Hz_Pupil_ManualArtRej.set');
            end
            EEG = pop_loadset(filename, eeg_directory);
            % epoch data
            EEG = pop_epoch( EEG, {  '1'  }, [-.2  6]);
           % interpolate bad channels removed earlier
[... 319 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; grep -v '^\s*$' Figure12/*.m | cut -c1-230 | sed -n '20,330p'
```

```
part = 0;
    for p = group{grp}
        part = part + 1;
        % clear eeglab
        STUDY = []; CURRENTSTUDY = 0; ALLEEG = []; EEG=[]; CURRENTSET=[];
        % erp data
        eeg_directory = strcat('G:\ProjectAgingNeuromodulation\AuditoryResearch\AuditoryTask_EyeTracking_EEG_lab94\AB', num2str(p), '\EEG\');
        epochs_erp = {}; RT_eeg = {}; RT_pupil = {}; ERPs = {}; EEG_phase_bsln = {}; EEG_amplit_bsln = {};
       for t = 1:4 % task runs 2 simple RT + 2 gng
             % clear eeglab
            STUDY = []; CURRENTSTUDY = 0; ALLEEG = []; EEG=[]; CURRENTSET=[];
            %load file - from eeglab_analysis_2b_synchronize_pupil
            % _RefM1M2_RemEKG_EMG_Fps_ChanLocs_RemBadCh_ica_ArtICsRem_Filt0_1_35Hz_Pupil.set
            % manual/visual removal of periods with artifacts
            % save as ..._Filt0_1_35Hz_Pupil_ManualArtRej.set
            if p == 77 && ismember(t, [1, 2])
                filename=strcat('AB', num2str(p), '_', task{t}, '_Filt0_1_35Hz_Pupil_ManualArtRej_HEO.set');
            else
                filename=strcat('AB', num2str(p), '_', task{t}, '_Filt0_1_35Hz_Pupil_ManualArtRej.set');
            end
[... 293 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; grep -v '^\s*$' Figure12/*.m | cut -c1-230 | sed -n '331,640p'
```

```
end
         % create variables for multiple regression
         % ERP residuals for each channel and pupil response residuals (earlier time window) as
         % independent variables
         % dependent variable RT
         % simple RT
        y = [RT_eeg{1}; RT_eeg{2}];
        for chan = 1:size(ERPs{1}, 1)
            x = [Res_erp_simpleRT(:, chan), Res_pupil_simpleRT{1}, ones(length(y), 1)];
%           [b,bint,r,rint,stats] = regress(y,X)
            [coeff_rt_erp_pupil_phaseresid{grp, 1}(part, chan, :),~,~,~,stats_rt_erp_pupil_phaseresid{grp, 1}(part, chan, :)] = regress(y,x);
            [coeff_rt_erp_phaseresid{grp, 1}(part, chan, :),~,~,~,stats_rt_erp_phaseresid{grp, 1}(part, chan, :)] = regress(y,x(:, [1 3]));
            % within-subject correlation between pupil response amplitude
            % residuals and ERP residuals
            for time_wind = 1:3
                [r,~,~,~,~,~] = skipped_correlation(Res_erp_simpleRT(:, chan), Res_pupil_simpleRT{time_wind},0);
                coeff_erp_pupil_phaseresid{grp, 1, time_wind}(part, chan) = r.Pearson;
            end
        end
        [coeff_rt_pupil_phaseresid{grp, 1}(part, :),~,~,~,stats_rt_pupil_phaseresid{grp, 1}(part, :)] = regress(y,x(:, [2 3]));
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; grep -v '^\s*$' "Figure9_Figure10/alpha power in POz/foof_single_trial_spectrum_POz.m" | cut -c1-200 | head -110; echo ====2B; grep -v '^\s*$' Figure2*/Figure2B/*.m | grep -n -i 'std\|mean(\|ttest\|perm' | cut -c1-220 | head -60; ls $PWD/../../ ; grep -rn "FT7\|corr_type\|1:240\|passive\|n_trials\|for .*=1:[0-9]*" task_code_five_runs/TESTE_W.m | head -20
```

```
% fooof analysis electrode POz - pre-stimulus epoch 3.5 sec before cue
% onset
clear; close all
% participants id
younger=[4	6	9	10	13	15	16	25	26	28	31	33	34	36	42	44	45	46	50	51	53	54	56	59	62	66	68	72	74	76	78	80	81	82	84	85];
older=[7   8	11	12	14	17	19	20	21	22	23	32	35	37	38	41	43	47	48	49	52	55	57	58	61	63	64	65	67	69	70	71	73	75	77	79	83	86];
save_dir = 'G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\three_seconds_baseline_power_spectra\single_trial_pre_stim_spectra_POz';
% load data - data were calculated here:
% G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\pre_stimulus_power_spectrum.m
cd 'G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\three_seconds_baseline_power_spectra';
load PowerSpectralDensity_Young; load PowerSpectralDensity_Older; load Frequencies;
% PowerSpectralDensity_Young = frequencies x trials
load('G:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\chanlocs.mat');
% power spectrum at POz electrode
% find channel index
for c = 1:length(chanlocs)
    if strcmp(chanlocs(c).labels, 'POz')
        chan = c;
    end
end
[... 163 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; F=Figure9_Figure10/Figure9_Figure10A/CueLockFCzvsTimeOnTask_AlphaPOz_FCzbslnampphase_gng_graphs.m; grep -a -v '^\s*$' $F | grep -a -n -i "quint\|/5\|/3\|sortrows\|linspace\|mean(.*bsln\|include\|error" | cut -c1-260 | head -40; echo; echo ==pupil; grep -a -n -i "/5\|/3\|sortrows\|RejectEpochs" Figure9_Figure10/Figure9_Figure10B/GLM_Pupil*.m | cut -c1-240 | head -30; echo ==12rest; grep -a -v '^\s*$' Figure12/*.m | cut -c1-230 | sed -n '640,800p'
```

```
7:% eeg included participants
10:% pupil included participants
13:% % heart rate included participants
21:% load epochs included in pre-stim spectral analysis - L:\ProjectAgingNeuromodulation\AuditoryResearch\EEGLAB_analysis\pre-stimulus_alpha\pre_stimulus_power_spectrum.m
173:       included_epochs = {};
175:            included_epochs{t} = mintersect(epochs_prestim_spectra{t}(:, 2), epochs_erp{t}(:, 2));
176:            % delete epochs not to include
178:            index2delete = []; epochs2delete = setdiff(epochs_prestim_spectra{t}(:, 2), included_epochs{t});
191:            index2delete = []; epochs2delete = setdiff(epochs_erp{t}(:, 2), included_epochs{t});
208:        total_length = length(included_epochs{1}) + length(included_epochs{2}) + length(included_epochs{3}) + length(included_epochs{4});
212:%         continuous_variable(: ,1) = zscore([included_epochs{1}; included_epochs{2}; included_epochs{3}; included_epochs{4}]);
213:        continuous_variable(: ,1) = [included_epochs{1}; included_epochs{2}; included_epochs{3}; included_epochs{4}];
237:            % include only go/no-go task
239:%              mean(correct_go_trials_data(length([FCz_erp_bsln{1}; FCz_erp_bsln{2}])+1:end, 241:240*1.5), 2), 'o', 'color', [0 0 0], 'MarkerSize', 10, 'LineWidth', 1.5)
250:        data_sorted = sortrows([continuous_variable(:, 6), continuous_variable(:, 5)], 2);
251:        Bsln_amplitude_sorted{grp}(count, 1, :) = mean(data_sorted(1:floor(size(data_sorted, 1)/5), 1:end-1), 1);
252:        Bsln_amplitude_sorted{grp}(count, 2, :) = mean(data_sorted(floor(size(data_sorted, 1)/5)+1:2*floor(size(data_sorted, 1)/5), 1:end-1), 1);
253:        Bsln_amplitude_sorted{grp}(count, 3, :) = mean(data_sorted(2*floor(size(data_sorted, 1)/5)+1:3*floor(size(data_sorted, 1)/5), 1:end-1), 1);
254:        Bsln_amplitude_sorted{grp}(count, 4, :) = mean(data_sorted(3*floor(size(data_sorted, 1)/5)+1:4*floor(size(data_sorted, 1)/5), 1:end-1), 1);
255:        Bsln_amplitude_sorted{grp}(count, 5
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; F="Figure9_Figure10/Figure9_Figure10A/testing the model including only amplitude at baseline not phase/CueLockFCzvsTimeOnTask_AlphaPOz_FCzbslnamp_per_task.m"; grep -a -n "ttest\|continuous_variable(:\|std(\|mean(" "$F" | cut -c1-220; echo ==11tail; grep -a -v '^\s*$' Figure11*/RTvs*.m | sed -n '400,480p' | cut -c1-220; echo ==2Ccomb; grep -a -n "error_trials\|include_epochs" Figure9_Figure10/Figure9_Figure10A/*.m | head; echo == R2; grep -a -n -i "fisherz\|r_squared.*ttest\|mult_comp" Figure5*/foof*.m | cut -c1-230; echo; grep -n "Trials\|blank" task_code_five_runs/TESTE_G1.m | head -30; grep -n "Trials *=" task_code_five_runs/*.m; cd  ls papers/datasets/ribeiro-2022.yaml && cat papers/datasets/ribeiro-2022.yaml; ls -t claims | head -5; git log --format=%s -3
```

```
174:            correct_go_trials_data(:, 1)=[mean(FCz_erp{task_runs(tsk, 1)}(601:850, :), 1)'; mean(FCz_erp{task_runs(tsk, 2)}(601:850, :), 1)'];
183:    %         continuous_variable(: ,1) = zscore([included_epochs{1}; included_epochs{2}; included_epochs{3}; included_epochs{4}]);
184:            continuous_variable(: ,1) = [included_epochs{task_runs(tsk, 1)}; included_epochs{task_runs(tsk, 2)}];
187:    %         continuous_variable(:, 2) = zscore([alpha_power{1}; alpha_power{2}; alpha_power{3}; alpha_power{4}]);
188:            continuous_variable(:, 2) = [alpha_power{task_runs(tsk, 1)}; alpha_power{task_runs(tsk, 2)}];
191:            continuous_variable(:, 3) = [FCz_erp_bslnamp{task_runs(tsk, 1)}.*cos(FCz_erp_bsln{task_runs(tsk, 1)}); FCz_erp_bslnamp{task_runs(tsk, 2)}.*cos(FCz_erp_bsln{task_runs(tsk, 2)})];
204:            erp_resd_alpha_bslnphase_std{tsk, grp} = [erp_resd_alpha_bslnphase_std{tsk, grp}; std(g.Residuals.Raw)];
216:% [h,p,ci,stats] = ttest(betas_young)
218:% [h,p,ci,stats] = ttest(betas_older)
220:% [h,p,ci,stats] = ttest2(betas_young, betas_older)
222:% [h,p,ci,stats] = ttest([betas_young; betas_older])
236:[h,p,ci,stats] = ttest([rsquared_withoutsintheta{2, 1}(:, 1); rsquared_withoutsintheta{2, 2}(:, 1)],...
239:mean(rsquared_withoutsintheta{2, 1}(:, 1))
240:std(rsquared_withoutsintheta{2, 1}(:, 1))
241:mean(rsquared_withoutsintheta{2, 2}(:, 1))
242:std(rsquared_withoutsintheta{2, 2}(:, 1))
268:        yMean=nanmean(data_grp1);
269:    y_se = std(data_grp1)/sqrt(length(data_grp1));
292:    yMean=nanmean(data_grp2);
293:    y_se = std(data_grp2)/sqrt(length(data_grp2));
[... 155 more lines not kept]
```

**Agent**

Now I have the paper and the code, including several places where they differ. Next I'll write the claims file.

**Agent calls Bash**

```bash
cat > claims/ribeiro-2022.yaml <<'EOF'
# Claims for Ribeiro & Castelo-Branco (2022) eLife, doi:10.7554/elife.75722.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md. The dataset's data and files were not looked at.
#
# TEXT READ. The version of record as served by PubMed Central (PMC9129875, JATS flattened to text),
# main text, Methods and the legends of all figure supplements. The paper has no separate supplement.
# No PDF or image was at hand, so nothing here is read from a plotted point. What only a figure shows
# (the lists of marked electrodes, the r and p values printed in Figure 7, which star belongs to
# which panel of Figure 5B) is named as such in the claims.
#
# CODE READ. https://github.com/CIBIT-ICNAS/2021_Ribeiro_BrainVariability_Aging at commit
# e26e2e2ca77e95bdd1db48cb850273e6fd2c9940 (the commit the paper archives), the Matlab scripts only.
# It holds the task code, the EEG and pupil preprocessing and one folder per figure. It also holds
# behavioural .mat files, which were not opened. The repeated measures ANOVAs and Mann-Whitney
# tests were run in SPSS (Methods, Software) and have no code. "Code" below means this repository.
#
# DATA THE PAPER USED. 36 young adults (23 +- 3 years, 29 women) and 39 older adults (60 +- 5 years,
# 31 women), EEG and pupil recorded together. Five runs each: one passive run of about 4 min (30 cue
# tones, no task; code TESTE_W), two runs of a cued simple RT task (code D1, D2) and two runs of a
# cued go/no-go task (code G1, G2; about 8 min each, 60 trials per run in the task code). The
# go/no-go task has 80 go and 20 no-go trials (Methods); the task code adds 20 trials with a cue and
# no target, which gives the "120 trials" of the Results. Cue 1500 Hz, go 1700 Hz, no-go 1300 Hz.
# Cue to target interval 1.5 s or longer. All claims are on the go/no-go task unless they say
# otherwise. EEG: 64 channels, 500 Hz, 59 scalp channels analysed. Pupil diameter of the right eye:
# 240 Hz. Event codes in the code: 1 cue, 2 go, 4 no-go, 5 response, 3 slow or miss warning,
# 6 response to no-go, 7 and 11 error warnings.
# EEG sample: 36 young and 38 older (one older adult left out). Pupil sample: 35 young and 38 older
# (one young and one older adult with light eyes left out). Both signals: 35 young and 37 older.
# (Methods, Participants; the participant lists in the code agree with these numbers.)
#
# SHARED METHODS, cited here once and used in the criteria by name.
# [EEG data] Methods, EEG data acquisition and pre-processing; code preprocessing_eeg. Reference to the
#   linked earlobes or mastoids (M1, M2); FP1, FPz, FP2 left out; ICA fitted on data filtered at 1 to
#   100 Hz with the runs merged, artefact components removed from the unfiltered data, then a 0.1
#   to 35 Hz band pass; periods with artefacts removed by hand; bad channels interpolated (code).
# [EEG trials] Methods, Single-trial amplitude; code Figure2C. Cue-locked epochs, mean of the 200 ms
#   before the cue subtracted, single-trial amplitude = mean from 1 to 1.5 s after the cue. Correct go
#   trials only (go stimulus and one response, no warning), so without misses, slow responses (over
#   700 ms), responses to the cue, multiple responses, no-go and cue-only trials, and without the trial
#   that follows an error. Both go/no-go runs pooled. CNV amplitude of a participant = mean over
#   trials; CNV variability = SD over trials.
# [Pupil data] Methods, Pupil data acquisition; code Figure4 and preprocessing_pupil. Horizontal diameter
#   of the right eye (code), blinks interpolated and data smoothed with a 3-point average applied
#   twice, each run divided by its own mean. (A script in preprocessing_pupil divides by the baseline
#   of each trial instead; the figure scripts and the Methods do not.)
# [Pupil trials] Methods, as above; code Figure4. Cue-locked epochs, 200 ms baseline subtracted, epochs
#   with artefacts left out by eye, correct go trials only and not the trial after an error. PD amplitude
#   of a trial = mean from 1 to 1.5 s after the cue. PD amplitude and PD variability of a participant =
#   mean and SD over trials of both go/no-go runs.
# [EEG spectra] Methods, Spectral analyses; code Figure5. Epochs of 3.5 s before each cue of the go/no-go
#   runs, all epochs free of artefacts whatever the response (code), Welch PSD per epoch with
#   Matlab pwelch defaults (code; 8 segments with 50% overlap, Hamming window, bins of 0.977 Hz),
#   averaged over epochs, FOOOF with peak width [1 8], peak threshold 1, fixed aperiodic mode, minimum
#   peak height 0.1, at most 4 peaks, range 1 to 35 Hz. Alpha peak 7 to 14 Hz, beta 14 to 30 Hz, the
#   highest peak in the band, power 0 when there is none (code), except in the FCz graphs of Figure 5B,
#   which leave those participants out (legend). Participants with poor fits were kept (code).
# [Pupil spectra] Methods, Spectral analyses; code Figure6. The passive run, from first to last trigger
#   (code), divided by its mean, cut into consecutive 20 s epochs, pwelch defaults (code; bins of
#   0.117 Hz), averaged over epochs, FOOOF with peak width [-inf 0.25], peak threshold 3.5, fixed mode,
#   minimum peak height 0.2, at most 4 peaks, range 0.05 to 6 Hz.
# [Slow phase] Methods, Estimation of the phase; code Figure9_Figure10. Continuous signal of the run,
#   EEG band passed 0.1 to 2 Hz (the code low passes the 0.1 to 35 Hz data at 2 Hz, which is the same
#   band), pupil 0.1 to 0.9 Hz, Hilbert transform, phase theta and envelope r at cue onset, predictors
#   r cos(theta) and r sin(theta).
# [Adjusted amplitudes] Methods, Adjusting single-trial amplitude; code Figure11. For each participant (and
#   channel), residuals of a linear regression of the single-trial amplitudes of both runs on
#   r cos(theta), r sin(theta) and a constant.
# [tmax] Methods, Single-trial amplitude; code mult_comp_perm_t1, mult_comp_perm_t2 and mult_comp_perm_corr
#   by D. Groppe. Permutation test on the t (or r) statistic, two-sided, family-wise alpha 0.05 by
#   the maximum statistic over the 59 channels. The number of permutations and the seed are not
#   given; at least 5000 permutations with any seed is a standard choice.
# [Skipped r] Methods, Correlation between single trial amplitude and reaction time; Pearson's skipped
#   correlation of the Robust Correlation toolbox, per participant over trials of both runs.
# Group t tests are young minus older (code), two-sided, equal variances (Matlab ttest2), alpha 0.05.
#
# DETAILS LEFT OPEN by paper and code, with the readings allowed. Criteria name them by letter.
# [A] Artefact removal by hand. The ICA components, the EEG periods and the pupil epochs that were rejected
#   were chosen by eye and neither the rule nor the lists are published. The Methods allow two
#   readings of the components, (A1) ocular components only and (A2) all components classed as not
#   brain ("nonbrain artefacts"). For periods and pupil epochs the marks of the authors are used when
#   the deposit has them. Otherwise any automatic rule is an assumption, and the result is shown
#   with the rule and without any rejection.
# [B] Trials in the regression models of Figure 10. The Methods speak of "single-trial amplitude of the
#   cue-locked evoked responses" and give one set of trial numbers, which is that of correct go trials.
#   The code uses other trials. (B1) correct go trials as in [EEG trials] and [Pupil trials];
#   (B2) the code, which for the EEG takes every epoch free of artefacts (go, no-go, cue-only and error
#   trials), and for the pupil takes correct go and cue-only trials.
# [C] Slow responses in the reaction time results. The Methods call responses slower than 700 ms errors; the
#   code (Figure1/a1) keeps them in the reaction times and drops the trial after them. (C1) slow
#   responses kept, as the code; (C2) slow responses left out.
# [D] Alpha band in single trials. (D1) 8 to 13 Hz with peak width [1 inf] and at most 2 peaks, as the
#   code for POz; (D2) 7 to 14 Hz with the settings of [EEG spectra], as the Methods give them.
# [E] Regions of the scalp. "Left central", "frontal", "parieto-occipital" and "posterior" are not defined
#   by electrode lists. Readings by the 10-20 names are given in each criterion.
#
# DISAGREEMENTS TO KNOW OF. Some degrees of freedom do not fit the stated samples (t(70) for the pupil
# spectra where 73 participants give 71; F(1, 70) for the CNV adjusted for slow power where 74 give
# 72; F(2, 70) in Figure 12B where 72 give 140). They are recorded as printed and are not targets.
# In code Figure7_Figure8/ERPvariability_adjusted4spectral_properties.m the table passed to SPSS
# holds, under the go/no-go CNV variability adjusted for offset, the residuals of the simple RT
# task (Res(:, 1) in place of Res(:, 2)). See fig8-cnv-adjustment-interaction.
#
# TOLERANCES. 10% of the reported value unless a claim says otherwise. The "+-" of the R2 values is
# labelled SE in the text and is 8 to 11 points for the EEG and 1 point for the pupil, while the code
# prints the SD for both, so it is not used as an uncertainty.
schema_version: 2
paper: doi:10.7554/elife.75722
claims:
- id: fig1b-rt-median-no-difference
  statement: Older participants were on average slower to respond to the go stimulus, but the group
    difference in median reaction time was not significant.
  source: Results, Behavioral variability is increased in older adults, paragraph 1; Figure 1B left
  quote: The older participants were on average slower responding to the go stimulus; however, this
    difference was not statistically significant [ t (73) =–1.84, p= 0.070]
  statistics:
  - test: independent samples t-test
    statistic: t(73) = -1.84
    p: 0.07
    n: 36 young and 39 older adults
  criterion: A claim of absence. Median reaction time per participant over correct go trials of both
    go/no-go runs, without trials that follow an error (code Figure1/a1 and a5). Slow responses are
    kept as in the code (C1); leaving them out (C2) is shown as a variant. Independent samples t-test,
    two-sided (Figure 1B legend). Reproduced when p is 0.05 or more, not reproduced when p < 0.05. The
    difference of the group means is given either way, with whether the older group is the slower one.
- id: fig1b-rt-variability-higher
  statement: Reaction time variability (within-subject SD across trials) was higher in the older
    group.
  source: Results, Behavioral variability is increased in older adults, paragraph 1; Figure 1B right
  quote: Nevertheless, reaction time variability (within-subject across trials SD) was significantly
    higher in the older group [ t (73) =–2.53, p= 0.013]
  statistics:
  - test: independent samples t-test
    statistic: t(73) = -2.53
    p: 0.013
    n: 36 young and 39 older adults
  criterion: SD of reaction time per participant over the trials of fig1b-rt-median-no-difference,
    independent samples t-test, two-sided (Results; code Figure1/a4 and a5). Reproduced when the older
    mean is higher with p < 0.05. Whether slow responses belong in the SD is open, with readings C1 and
    C2 of the header; both are run.
- id: rt-coefficient-of-variation-no-difference
  statement: The coefficient of variation of reaction time (SD over mean) did not differ
    significantly between the groups.
  source: Results, Behavioral variability is increased in older adults, paragraph 1
  quote: Reaction time coefficient of variation was not significantly different across groups [ t (73)
    =–1.57, p= 0.120]
  statistics:
  - test: independent samples t-test
    statistic: t(73) = -1.57
    p: 0.12
    n: 36 young and 39 older adults
  criterion: A claim of absence. SD divided by mean of reaction time per participant, trials as in
    fig1b-rt-median-no-difference with slow responses kept (C1, code Figure1/a5) and C2 as a variant.
    Independent samples t-test, two-sided. Reproduced when p is 0.05 or more. The size of the
    difference is given either way.
- id: errors-total-low
  statement: The total number of errors was low, with a median of 2 in the young and 4 in the older
    group out of 120 trials.
  source: Results, Behavioral variability is increased in older adults, paragraph 2
  quote: Total number of errors were low (median of 2 and 4 in young and older groups, out of 120
    trials)
  expected:
  - quantity: median number of errors per participant, young group
    value: 2
    tolerance: 0.2
    unit: errors
  - quantity: median number of errors per participant, older group
    value: 4
    tolerance: 0.4
    unit: errors
  criterion: Errors per participant summed over both go/no-go runs, then the median in each group. Which
    errors enter the total is open. The readings are (a) the three kinds the sentence before lists,
    responses to the no-go stimulus, missed go trials and responses to the cue; (b) these and
    responses slower than 700 ms, as the Methods (Task design) define error trials; (c) these and
    also responses in cue-only trials, the five kinds counted in code Figure1/a4. Reproduced when both
    medians match under one reading.
- id: errors-commission-no-difference
  statement: The number of responses to the no-go stimulus did not differ between groups, with a
    median of one per participant and 64% of young and 66% of older participants responding at least
    once.
  source: Results, Behavioral variability is increased in older adults, paragraph 2
  quote: The number of errors of commission was not significantly different across groups ( U =627,
    p=0.400; median of one error of commission across participants in each group, with 64% and 66% of
    young and older participants responding at least once to the no-go stimulus)
  statistics:
  - test: Mann-Whitney test
    statistic: U = 627
    p: 0.4
    n: 36 young and 39 older adults
  expected:
  - quantity: young participants with at least one response to the no-go stimulus
    value: 64
    tolerance: 6.4
    unit: "%"
  - quantity: older participants with at least one response to the no-go stimulus
    value: 66
    tolerance: 6.6
    unit: "%"
  - quantity: median number of errors of commission, young group
    value: 1
    tolerance: 0.1
    unit: errors
  - quantity: median number of errors of commission, older group
    value: 1
    tolerance: 0.1
    unit: errors
  criterion: Responses to the no-go stimulus per participant over both go/no-go runs, compared between
    groups with a two-sided Mann-Whitney test (Methods, Task design). As a claim of absence it is
    reproduced when p is 0.05 or more and the four values are within tolerance, partially reproduced
    when only the test agrees, and not reproduced when p < 0.05.
- id: errors-misses-more-in-older
  statement: Missed go trials were more frequent in the older group, 38% of whom missed at least one
    trial against 22% of the young.
  source: Results, Behavioral variability is increased in older adults, paragraph 2
  quote: Mann-Whitney tests revealed a significant effect of group for the number of misses ( U =552,
    p=0.050, 22% of young participants presented at least one missed trial in comparison with 38% of
    older participants)
  statistics:
  - test: Mann-Whitney test
    statistic: U = 552
    p: 0.05
    n: 36 young and 39 older adults
  expected:
  - quantity: young participants with at least one missed trial
    value: 22
    tolerance: 2.2
    unit: "%"
  - quantity: older participants with at least one missed trial
    value: 38
    tolerance: 3.8
    unit: "%"
  criterion: Go trials without any response, per participant over both go/no-go runs (code Figure1/a1),
    two-sided Mann-Whitney test. The paper counts p = 0.050 as significant, so the test agrees when
    p rounds to 0.050 or less at three decimals with more misses in the older group. Reproduced
    when the test agrees and both percentages are within tolerance, partially reproduced when one of the
    two parts holds.
- id: errors-responses-to-cue-more-in-older
  statement: Responses to the cue were more frequent in the older group, 36% of whom made at least one
    against 14% of the young.
  source: Results, Behavioral variability is increased in older adults, paragraph 2
  quote: responses to the cue ( U =538, p=0.022, 14% of young participants incorrectly responded to the
    cue stimuli at least once in comparison with 36% of older participants)
  statistics:
  - test: Mann-Whitney test
    statistic: U = 538
    p: 0.022
    n: 36 young and 39 older adults
  expected:
  - quantity: young participants with at least one response to the cue
    value: 14
    tolerance: 1.4
    unit: "%"
  - quantity: older participants with at least one response to the cue
    value: 36
    tolerance: 3.6
    unit: "%"
  criterion: Trials with a response after the cue and before the target, per participant over both
    go/no-go runs, two-sided Mann-Whitney test. Responses in cue-only trials are counted apart in the
    code (Figure1/a1, responses2blanks) and are not included. Reproduced when the older group has more
    with p < 0.05 and both percentages are within tolerance, partially reproduced when one of the two
    parts holds.
- id: included-trial-numbers
  statement: The number of trials included in the evoked response analyses did not differ between
    groups, with means of 72 (young) and 71 (older) for the EEG and 66 and 62 for the pupil.
  source: Methods, Single-trial amplitude and variability of evoked responses in the EEG and pupil
    signals
  quote: "The numbers of included trials did not differ significantly across groups (mean ± SD of number of
    trials included: EEG - young group = 72 ± 7; older group = 71 ± 7; pupil - young group = 66 ± 10;
    older group = 62 ± 12)"
  expected:
  - quantity: mean number of EEG trials, young group
    value: 72
    tolerance: 7
    unit: trials
  - quantity: mean number of EEG trials, older group
    value: 71
    tolerance: 7
    unit: trials
  - quantity: mean number of pupil trials, young group
    value: 66
    tolerance: 10
    unit: trials
  - quantity: mean number of pupil trials, older group
    value: 62
    tolerance: 12
    unit: trials
  criterion: Trials kept per participant under [EEG trials] and [Pupil trials], which depends on the
    rejection by hand (open detail A). Tolerances are the SDs the paper states. Groups compared with an
    independent samples t-test (code Figure2C). Reproduced when the four means are within tolerance and
    neither test has p < 0.05, partially reproduced when only one of these holds.
- id: fig2b-cnv-amplitude-fcz-no-difference
  statement: CNV amplitude at FCz did not differ significantly between groups after correction across
    channels.
  source: Figure 2B left and its legend (the panel title of Figure 2 gives the ** to variability,
    which leaves "ns" for amplitude)
  quote: ( B ) Left, FCz CNV amplitude. Right, FCz CNV variability (across trials SD). ... ** p<0.01; ns
    = not significant, in independent samples t -tests comparing across groups after controlling for
    multiple comparisons across EEG channels
  criterion: A claim of absence. CNV amplitude per participant and channel from [EEG trials], group
    comparison with [tmax] over 59 channels. Reproduced when the corrected p at FCz is 0.05 or more.
    The group means at FCz and the uncorrected t are given either way.
- id: fig2d-cnv-amplitude-stronger-left-central
  statement: The CNV was on average stronger (more negative) in the older group, with significant group
    differences that were largest in left central electrodes.
  source: Results, Variability in the amplitude of preparatory evoked responses, paragraph 1; Figure 2D
  quote: Although the amplitude of this evoked response was on average stronger (more negative) in the
    older group ... CNV amplitude presented strongest group difference in left central electrodes
  statistics:
  - test: independent samples t-test per channel, permutation test with tmax
    p: 0.05
    p_relation: "<"
    corrected: tmax over 59 channels
    n: 36 young and 38 older adults
  criterion: CNV amplitude per participant and channel from [EEG trials], group comparison with [tmax].
    Reproduced when at least one left central channel differs significantly with a more negative older
    mean and the channel with the largest absolute t is left central. Partially reproduced when a left
    central channel is significant but the largest t is elsewhere. "Left central" (open detail E) is read
    as (a) C1, C3 and C5, or (b) these with FC1, FC3, FC5, CP1, CP3 and CP5. The electrodes marked in
    Figure 2D are not listed in the text.
- id: fig2b-cnv-variability-fcz
  statement: Trial-by-trial variability of the CNV amplitude at FCz was lower in the older group.
  source: Figure 2B right; Results, Variability in the amplitude of preparatory evoked responses,
    paragraph 1
  quote: trial-by-trial variability (across trials standard deviation) was reduced in the older group
  statistics:
  - test: independent samples t-test, permutation test with tmax
    p: 0.01
    p_relation: "<"
    corrected: tmax over 59 channels
    n: 36 young and 38 older adults
  criterion: CNV variability per participant and channel from [EEG trials], group comparison with [tmax].
    Reproduced when the older mean at FCz is lower with corrected p < 0.05.
- id: fig2f-cnv-variability-parieto-occipital
  statement: The group difference in CNV variability was largest in parieto-occipital electrodes, a
    different distribution from that of the CNV amplitude.
  source: Results, Variability in the amplitude of preparatory evoked responses, paragraph 1; Figure 2F
  quote: the group differences showed different topographic distributions ... CNV variability presented
    strongest group difference in parieto-occipital electrodes
  statistics:
  - test: independent samples t-test per channel, permutation test with tmax
    p: 0.05
    p_relation: "<"
    corrected: tmax over 59 channels
    n: 36 young and 38 older adults
  criterion: The t values of fig2b-cnv-variability-fcz at all channels. Reproduced when the channel with
    the largest absolute t is parieto-occipital, the older group is lower there with corrected p < 0.05,
    and that channel is not the one with the largest t for CNV amplitude. "Parieto-occipital" (open detail
    E) is read as (a) the PO channels, or (b) the P, PO, O and CB channels. The legend swaps the letters
    of panels D and E, which changes nothing here.
  depends_on:
  - fig2d-cnv-amplitude-stronger-left-central
- id: fig3a-cnv-rt-correlation
  statement: Single-trial CNV amplitude correlated with reaction time in a left frontocentral cluster of
    electrodes that includes C5, over all participants.
  source: Results, Variability in the amplitude of preparatory evoked responses, paragraph 2; Figure 3A
  quote: The correlation values were significantly different from zero in a left frontocentral cluster of
    electrodes (one-sample t -tests including all participants; Figure 3A )
  statistics:
  - about: correlation coefficients at C5 against zero
    test: one-sample t-test, permutation test with tmax
    p: 0.01
    p_relation: "<"
    corrected: tmax over 59 channels
    n: 74 participants
  criterion: [placeholder]
- id: fig3a-cnv-rt-correlation-no-group-difference
  statement: The correlation between CNV amplitude and reaction time was on average closer to zero in the
    young group but did not differ significantly between groups.
  source: Results, Variability in the amplitude of preparatory evoked responses, paragraph 2; Figure 3A
  quote: Although, the correlation coefficients were on average smaller (closer to zero) in the young
    group, these did not differ significantly across groups (| t s|<2.6)
  criterion: A claim of absence. The coefficients of fig3a-cnv-rt-correlation compared between groups with
    the two-sample [tmax] test (code Figure3). Reproduced when no channel has corrected p < 0.05. The
    largest absolute t (paper, below 2.6) and the group means are given either way.
  depends_on:
  - fig3a-cnv-rt-correlation
- id: fig3b-fast-responses-more-negative-cnv
  statement: At C5, fast responses went with more negative CNV amplitudes in both groups.
  source: Figure 3B and its legend
  quote: ERPs at electrode C5 divided within each participant in quintiles according to reaction time.
    Fast responses were associated with more negative CNV amplitudes in both groups
  criterion: Trials of [EEG trials] sorted by reaction time within each participant and split in quintiles
    (legend; code Figure3), and the ERP at C5 averaged per quintile. The paper gives no test for this
    panel. Reproduced when, in each group, the mean amplitude from 1 to 1.5 s is more negative in the
    fastest than in the slowest quintile, partially reproduced when this holds in one group. The five
    means and their SEM are shown.
- id: fig4a-pd-peak-time
  statement: The cue elicited a pupil dilation response that peaked around 3 s after cue onset.
  source: Results, Variability in the amplitude of preparatory evoked responses, paragraph 3; Figure 4A
  quote: The warning cue elicited a pupil dilation response that peaked around 3 s after cue-onset
  expected:
    quantity: time of the peak of the mean cue-locked pupil response
    value: 3
    tolerance: 0.3
    unit: s
  criterion: Mean cue-locked pupil response of [Pupil trials] from 0 to 6 s, averaged over trials and then
    over the participants of each group (Figure 4A). The time of the maximum is read (a) in each group's
    mean or (b) in the mean over all participants. Reproduced when all peaks of one reading are within
    tolerance.
- id: fig4b-pd-amplitude-no-difference
  statement: The amplitude of the pupil dilation response did not differ significantly between groups.
  source: Results, Variability in the amplitude of preparatory evoked responses, paragraph 3; Figure 4B
    left
  quote: PD response amplitude was not significantly different across groups [ t (71) =–1.82, p=0.073]
  statistics:
  - test: independent samples t-test
    statistic: t(71) = -1.82
    p: 0.073
    n: 35 young and 38 older adults
  criterion: A claim of absence. PD amplitude per participant from [Pupil trials], independent samples
    t-test, two-sided. Reproduced when p is 0.05 or more. The size of the difference is given either way.
- id: fig4b-pd-variability-reduced
  statement: Trial-by-trial variability of the pupil dilation response was lower in the older group.
  source: Results, Variability in the amplitude of preparatory evoked responses, paragraph 3; Figure 4B
    right
  quote: The variability of PD response amplitude was, however, significantly reduced in the older group [
    t (71) =6.05, p<0.001
  statistics:
  - test: independent samples t-test
    statistic: t(71) = 6.05
    p: 0.001
    p_relation: "<"
    n: 35 young and 38 older adults
  criterion: PD variability per participant from [Pupil trials], independent samples t-test, two-sided.
    Reproduced when the older mean is lower with p < 0.05.
- id: pd-rt-no-correlation-unadjusted
  statement: Without adjustment, single-trial pupil dilation amplitude did not correlate with reaction
    time, and the coefficients did not differ between groups.
  source: Results, Variability in the amplitude of preparatory evoked responses, paragraph 4
  quote: Preparatory pupil dilation responses did not correlate with reaction time. Within-subject
    correlation coefficients were not significantly different across groups [ t (71) =1.10, p=0.276] or
    significantly different from zero [one-sample t -test including all participants, t (72) = 0.670,
    p=0.505]
  statistics:
  - about: coefficients against zero, all participants
    test: one-sample t-test
    statistic: t(72) = 0.670
    p: 0.505
    n: 73 participants
  - about: coefficients, young against older
    test: independent samples t-test
    statistic: t(71) = 1.10
    p: 0.276
    n: 35 young and 38 older adults
  criterion: A claim of absence. [Skipped r] between PD amplitude and reaction time over [Pupil trials],
    then a one-sample t-test of the coefficients of all participants against zero and an independent
    samples t-test between groups (code Figure4). Reproduced when both p are 0.05 or more, not
    reproduced when the one-sample test has p < 0.05, partially reproduced when only the group test does.
- id: fig5b-exponent-reduced
  statement: The spectral exponent of the EEG before the cue was lower in the older group (a flatter
    spectrum).
  source: Results, Spectral properties of the ongoing EEG and pupil signals, paragraph 2; Figure 5B
  quote: "the spectral exponent (a measure of how steep the spectrum is) and the offset (which reflects the
    uniform shift of power across frequencies). Both were significantly reduced in the older group (
    Figure 5B )"
  criterion: Aperiodic exponent per participant and channel from [EEG spectra], group comparison with [tmax]
    (code Figure5). Reproduced when the older mean is lower at FCz, the channel graphed in Figure 5B, with
    corrected p < 0.05. The number of significant channels is reported. The legend gives stars of p < 0.01
    and p < 0.001 without saying in words which panel has which.
- id: fig5b-offset-reduced
  statement: The aperiodic offset of the EEG spectrum before the cue was lower in the older group (less
    power at low frequencies).
  source: Results, Spectral properties of the ongoing EEG and pupil signals, paragraph 2; Figure 5B
  quote: The ongoing EEG signal of older adults presented power spectral density (PSD) data that are less
    steep, with reduced offset (reduced amplitude at low frequencies)
  criterion: Aperiodic offset per participant and channel from [EEG spectra], judged as
    fig5b-exponent-reduced.
- id: fig5b-alpha-power-reduced-occipital
  statement: Alpha power before the cue was lower in the older group, mainly in occipital channels.
  source: Results, Spectral properties of the ongoing EEG and pupil signals, paragraph 2; Figure 5B
  quote: Occipital alpha power was reduced in older individuals mainly in occipital channels
  criterion: Power of the alpha peak per participant and channel from [EEG spectra], 0 when no peak is found
    (code Figure5), group comparison with [tmax]. Reproduced when at least one occipital channel is
    lower in the older group with corrected p < 0.05 and at least half of all significant channels are
    occipital. Partially reproduced when an occipital channel is significant but most significant
    channels are elsewhere. "Occipital" (open detail E) is read as (a) the O and CB channels, or (b) the
    PO, O and CB channels. "Mainly" as half or more is the plain sense of the word; the paper
    gives no number.
- id: fig5b-beta-power-increased
  statement: Beta power before the cue was higher in the older group in frontal and central channels.
  source: Results, Spectral properties of the ongoing EEG and pupil signals, paragraph 2; Figure 5B
  quote: In contrast, beta power in frontal and central EEG channels was increased in the older group
  criterion: Power of the beta peak per participant and channel from [EEG spectra], 0 when no peak is found
    (code Figure5), group comparison with [tmax]. Reproduced when at least one frontal channel (names in
    F or FC) and one central channel (names in C) are higher in the older group with corrected p < 0.05,
    partially reproduced when only one of the two regions has such a channel (open detail E).
- id: fig5s1-eeg-fit-quality
  statement: The FOOOF fits of the EEG spectra were good in both groups (mean R2 of 0.99 and 0.97) but
    significantly worse in the older group in most electrodes.
  source: Methods, Spectral analyses of ongoing signals, paragraph 4; Figure 5—figure supplement 1A and
    1B
  quote: average R 2 across electrodes and across participants was 0.99 for the young group and 0.97 for
    the older group ... they were significantly lower in the older group, in most EEG electrodes
  statistics:
  - about: R (Fisher's Z) at FCz, young against older
    test: independent samples t-test
    p: 0.001
    p_relation: "<"
    n: 36 young and 38 older adults
  expected:
  - quantity: mean R2 of the EEG fits, young group
    value: 0.99
    tolerance: 0.01
  - quantity: mean R2 of the EEG fits, older group
    value: 0.97
    tolerance: 0.01
  criterion: R2 of the fits of [EEG spectra], averaged over channels and participants, and Fisher's Z of the
    square root of R2 per channel compared between groups with [tmax] (code Figure5). The tolerance is one
    unit of the last printed digit, as 10% would admit any good fit. Reproduced when both means are within
    tolerance and the older group is lower with corrected p < 0.05 in more than half of the 59
    channels, partially reproduced when one of the two holds.
- id: fig5s1-eeg-fit-quality-correlates
  statement: Participants with lower R2 of the EEG fits had lower exponents and offsets, in both groups.
  source: Methods, Spectral analyses of ongoing signals, paragraph 4; Figure 5—figure supplement 1C
  quote: the model R 2 correlated with the estimated values for exponent and offset – lower R 2 values
    were associated with lower exponents and offsets ... This relationship was evident in both groups of
    participants
  criterion: At FCz, Pearson correlation of Fisher's Z of R with exponent and with offset across the
    participants of each group (figure supplement 1C; code Figure5). The threshold is not stated for this
    test; p < 0.05 is the one used throughout. Reproduced when all four correlations are positive with
    p < 0.05, partially reproduced when all are positive and two or three are significant.
- id: fig6-pupil-exponent-reduced
  statement: The spectral exponent of the ongoing pupil signal in the passive run was lower in the older
    group.
  source: Results, Spectral properties of the ongoing EEG and pupil signals, paragraph 3; Figure 6
  quote: "The aperiodic parameters were significantly decreased in the older group [exponent: t (70) = 7.48,
    p<0.001; offset: t (70) = 4.17, p<0.001]"
  statistics:
  - test: independent samples t-test
    statistic: t(70) = 7.48
    p: 0.001
    p_relation: "<"
    n: not stated; the pupil sample is 35 young and 38 older adults
  criterion: Exponent per participant from [Pupil spectra], independent samples t-test, two-sided.
    Reproduced when the older mean is lower with p < 0.05. For four participants the code takes a
    second recording of the passive run because of technical problems with the first.
- id: fig6-pupil-offset-reduced
  statement: The aperiodic offset of the ongoing pupil signal in the passive run was lower in the older
    group.
  source: Results, Spectral properties of the ongoing EEG and pupil signals, paragraph 3; Figure 6
  quote: the older group presented a flatter pupil spectrum with lower amplitude at the low frequencies
  statistics:
  - test: independent samples t-test
    statistic: t(70) = 4.17
    p: 0.001
    p_relation: "<"
    n: not stated; the pupil sample is 35 young and 38 older adults
  criterion: Offset per participant from [Pupil spectra], independent samples t-test, two-sided. Reproduced
    when the older mean is lower with p < 0.05.
- id: fig6-pupil-spectrum-aperiodic
  statement: The spectrum of the ongoing pupil signal followed a 1/f distribution, with no obvious peaks.
  source: Results, Spectral properties of the ongoing EEG and pupil signals, paragraph 3; Figure 6
  quote: The spectra of the ongoing pupillary signal followed a 1 /f distribution, with power decreasing with
    increasing frequency ... No obvious peaks were detected in the pupil spectra
  criterion: FOOOF with the settings of [Pupil spectra]. How "no obvious peaks" was judged is open. The
    readings are (a) no peak is found in the mean spectrum of either group, and (b) no peak is found in
    more than half of the participants of each group. Reproduced when one reading holds and the group mean
    exponents are above zero.
- id: fig6s1-pupil-fit-quality
  statement: The FOOOF fits of the pupil spectra were equally good in both groups (mean R2 of 0.99 and
    0.98).
  source: Figure 6—figure supplement 1; Methods, Spectral analyses of ongoing signals, paragraph 4
  quote: "Goodness-of-fit of FOOOF model fitting to spectral pupil data, R (transformed into Fisher’s Z) was
    similar across groups [independent t -test: t (71) = 1.45, p=0.151]"
  statistics:
  - test: independent samples t-test
    statistic: t(71) = 1.45
    p: 0.151
    n: 35 young and 38 older adults
  expected:
  - quantity: mean R2 of the pupil fits, young group
    value: 0.99
    tolerance: 0.01
  - quantity: mean R2 of the pupil fits, older group
    value: 0.98
    tolerance: 0.01
  criterion: A claim of absence. Fisher's Z of the square root of R2 per participant from [Pupil spectra],
    independent samples t-test (code Figure6). The tolerance is one unit of the last printed digit.
    Reproduced when p is 0.05 or more and both means are within tolerance, partially reproduced when only
    the test agrees, not reproduced when p < 0.05.
- id: fig6s1-pupil-fit-quality-correlates
  statement: The R of the pupil fits correlated with the offset but not with the exponent.
  source: Figure 6—figure supplement 1
  quote: Pupil power spectral density (PSD) offset but not the PSD exponent correlated with the R values
    (transformed into Fisher’s Z)
  criterion: Pearson correlation of Fisher's Z of R with offset and with exponent over all participants of
    both groups together, those with a z-score of R beyond 2.5 in their group left out (code Figure6, which
    notes there were none). Reproduced when p < 0.05 for the offset and 0.05 or more for the
    exponent, not reproduced when the offset does not correlate, partially reproduced when both do.
- id: fig7a-cnv-variability-aperiodic-fcz
  statement: Participants with a higher exponent and offset of the EEG spectrum at FCz had higher CNV
    variability.
  source: Results, Reduced variability in the evoked responses of older adults, paragraph 1; Figure 7A
  quote: Participants with higher spectral offset and exponent presented higher CNV and PD variability (
    Figure 7 )
  criterion: Pearson correlation, within each group, of CNV variability at FCz [EEG trials] with exponent and
    with offset at FCz [EEG spectra], p not corrected (legend; code Figure7_Figure8). Reproduced when all
    four correlations are positive with p < 0.05, partially reproduced when all are positive and at least
    two are significant. The r and p values are printed in the figure only.
- id: fig7b-alpha-only-young-posterior
  statement: Alpha power correlated positively with CNV variability only in the young group and in
    posterior channels.
  source: Results, Reduced variability in the evoked responses of older adults, paragraph 1; Figure 7B
  quote: Alpha power presented a positive association with CNV variability only in the young group and in
    posterior EEG channels ( Figure 7B )
  criterion: Pearson correlation per channel and group of CNV variability with alpha power of the same channel
    (0 when no peak), corrected with [tmax] on r (legend of Figure 7B; code
    ERPvariability_adjusted4spectral_properties_allchannels). Reproduced when the young group has at least
    one significant positive channel, all its significant channels are posterior, and the older group
    has none. Partially reproduced when the older group has none and the young group has significant
    channels both inside and outside the region. "Posterior" (open detail E) is read as (a) P, PO, O and
    CB channels, or (b) these with the CP and TP channels.
- id: fig7b-beta-not-associated
  statement: Beta power was not associated with CNV variability.
  source: Results, Reduced variability in the evoked responses of older adults, paragraph 1; Figure 7A and
    7B
  quote: Beta power was not associated with CNV variability
  criterion: A claim of absence. As fig7b-alpha-only-young-posterior with beta power, in each group.
    Reproduced when no channel in either group has corrected p < 0.05. The uncorrected correlation at
    FCz (Figure 7A) is given as well.
- id: fig7c-pd-variability-aperiodic
  statement: Participants with a higher exponent and offset of the ongoing pupil spectrum had higher
    variability of the pupil dilation response.
  source: Results, Reduced variability in the evoked responses of older adults, paragraph 1; Figure 7C
  quote: Participants with higher spectral offset and exponent presented higher CNV and PD variability (
    Figure 7 )
  criterion: Pearson correlation, within each group, of PD variability [Pupil trials] with exponent and with
    offset of the passive run [Pupil spectra], p not corrected (code Figure7_Figure8). Reproduced when all
    four correlations are positive with p < 0.05, partially reproduced when all are positive and at least
    two are significant. The r and p values are printed in the figure only.
- id: fig7s1-cnv-variability-low-frequencies
  statement: CNV variability correlated most strongly with EEG power at the lowest frequencies, in both the
    aperiodic fit and the raw spectrum, with the maximum at 1 Hz, the lowest frequency analysed.
  source: Results, Reduced variability in the evoked responses of older adults, paragraph 1; Figure 7—figure
    supplement 1A and 1B
  quote: the correlation between variability in the amplitude of the evoked responses and the amplitude of
    the power spectra was particularly strong in the lower frequencies ... the correlations were
    significant in both the aperiodic component of the fitted (FOOOF) spectra and in the raw (total) power
    spectra ... In the EEG analyses, correlation was highest at 1 Hz, the lowest frequency analysed
  statistics:
  - test: Pearson correlation per frequency, permutation test with the maximum statistic
    p: 0.05
    p_relation: "<"
    corrected: maximum statistic over frequencies
  criterion: Per group at FCz, Pearson correlation of CNV variability with log10 power at each frequency below
    35 Hz, for the raw PSD and for the aperiodic fit (offset minus exponent times log10 frequency),
    corrected by the maximum statistic over frequencies (legend; code Figure7A). Reproduced when, in both
    groups and both spectra, the correlation at the lowest frequency is positive and significant and
    the highest r of the raw spectrum is at the lowest frequency. Partially reproduced when the lowest
    frequency is significant throughout but is not the maximum. The lowest frequency is open, as the bin
    nearest 1 Hz is 0.977 Hz and code Figure7A keeps only bins above 1 Hz. The readings are (a) from the
    0.977 Hz bin and (b) from the 1.95 Hz bin.
- id: fig7s1-pd-variability-slow-frequency
  statement: The variability of the pupil dilation response correlated most strongly with raw pupil power
    around 0.44 Hz, less so at lower frequencies.
  source: Results, Reduced variability in the evoked responses of older adults, paragraph 1; Figure 7—figure
    supplement 1A and 1C
  quote: In the total spectral power, the correlation between PD variability and spectral power was highest
    around 0.44 Hz and decreased for lower frequencies
  statistics:
  - test: Pearson correlation per frequency, permutation test with the maximum statistic
    p: 0.05
    p_relation: "<"
    corrected: maximum statistic over frequencies
  expected:
    quantity: frequency of the highest correlation between raw pupil power and PD variability, mean of
      the two groups
    value: 0.44
    tolerance: 0.12
    unit: Hz
  criterion: Per group, Pearson correlation of PD variability with log10 of the raw PSD of the passive run at
    each frequency above 0 and below 2 Hz, corrected by the maximum statistic (code Figure7A). The code
    (Pupil_variability_adjusted4spectral_properties) calls 0.4394 Hz the average of the peaks, so the
    peak frequency is averaged over the groups; the legend of the supplement gives 0.4 Hz. The tolerance is
    one frequency bin (0.117 Hz), as the peak cannot be read more finely. Reproduced when the mean peak is
    within tolerance, the correlation there is positive and significant in both groups, and r is lower at
    the lowest bin.
- id: fig8-cnv-adjustment-interaction
  statement: Adjusting CNV variability at FCz for the spectral exponent, offset or slow power markedly
    reduced the group difference, shown by adjustment x group interactions.
  source: Results, Reduced variability in the evoked responses of older adults, paragraph 2; Figure 8 top
  quote: "The group differences in CNV and PD variability were markedly reduced once the effect of the
    spectral exponent, offset or slow spectral power were regressed out ( Figure 8 ). This was evident in
    the significant interaction effects observed in repeated measures ANOVAs"
  statistics:
  - about: adjustment x group, adjusting for exponent
    test: repeated measures ANOVA
    statistic: F(1, 72) = 47.2
    p: 0.001
    p_relation: "<"
  - about: adjustment x group, adjusting for offset
    test: repeated measures ANOVA
    statistic: F(1, 72) = 14.3
    p: 0.001
    p_relation: "<"
  - about: adjustment x group, adjusting for slow spectral power
    test: repeated measures ANOVA
    statistic: F(1, 70) = 13.4
    p: 0.001
    p_relation: "<"
  criterion: CNV variability at FCz, go/no-go task, regressed over all participants of both groups together on
    the spectral parameter of FCz and a constant (code Figure7_Figure8), once each for exponent, offset
    and slow power (log10 of the raw PSD in the bin nearest 1 Hz, 0.977 Hz, legend of Figure 8 and code).
    Mixed ANOVA with adjustment (raw value, residual) within and group between subjects. Reproduced when all
    three interactions have p < 0.05 with a smaller group difference after adjustment, partially
    reproduced when one or two do. In the code the table for the offset ANOVA holds the residuals of
    the simple RT task, so the ANOVA with those is shown as a variant for the offset.
  depends_on:
  - fig2b-cnv-variability-fcz
- id: fig8-cnv-adjusted-no-group-difference
  statement: After adjusting for exponent, offset or slow power, CNV variability at FCz no longer differed
    between groups.
  source: Results, Reduced variability in the evoked responses of older adults, paragraph 2; Figure 8 top
  quote: "after adjusting for the confounds, the CNV variability was no longer significantly different across
    groups [adjusting for exponent t (72) = 0.661, p=0.511; adjusting for offset t (72) = 0.243, p=0.809;
    adjusting for slow spectral power t (72) = 0.979, p=0.331"
  statistics:
  - about: adjusted for exponent, young against older
    test: independent samples t-test
    statistic: t(72) = 0.661
    p: 0.511
    n: 36 young and 38 older adults
  - about: adjusted for offset, young against older
    test: independent samples t-test
    statistic: t(72) = 0.243
    p: 0.809
    n: 36 young and 38 older adults
  - about: adjusted for slow spectral power, young against older
    test: independent samples t-test
    statistic: t(72) = 0.979
    p: 0.331
    n: 36 young and 38 older adults
  criterion: A claim of absence. The residuals of fig8-cnv-adjustment-interaction compared between groups
    with independent samples t-tests, two-sided. Reproduced when all three p are 0.05 or more, partially
    reproduced when one or two are, not reproduced when none is. The differences are given either way.
  depends_on:
  - fig8-cnv-adjustment-interaction
- id: fig8-cnv-adjusted-other-channels
  statement: Over all channels, a group difference in CNV variability remained after adjusting for the
    exponent only in PO8 and CB2, and in no channel after adjusting for offset or slow power.
  source: Results, Reduced variability in the evoked responses of older adults, paragraph 2
  quote: After adjusting for the exponent, group differences in CNV variability were observed only in two
    posterior EEG channels (PO8 and CB2). No channels showed group differences after adjusting for offset
    or slow spectral power
  statistics:
  - about: adjusted for exponent, PO8 and CB2
    test: independent samples t-test per channel, permutation test with tmax
    p: 0.05
    p_relation: "<"
    corrected: tmax over 59 channels
  criterion: The regression of fig8-cnv-adjustment-interaction run per channel with the spectral parameter of
    that channel, and the residuals compared between groups with [tmax] (code
    ERPvariability_adjusted4spectral_properties_allchannels). Reproduced when no channel is significant for
    offset and slow power and at most two are for the exponent, both among the P, PO, O and CB channels.
    Partially reproduced when this holds for one or two of the three parameters. Whether PO8 and CB2 are
    the ones is reported. In this script the slow power comes from the second simple RT run and the first
    go/no-go run (run indices 3 and 4 of five), against its own comment; the go/no-go runs are used
    here and the code's choice is a variant.
- id: fig8-pd-adjustment-interaction
  statement: Adjusting pupil dilation variability for the exponent, offset or slow power of the ongoing pupil
    signal reduced the group difference, shown by adjustment x group interactions.
  source: Results, Reduced variability in the evoked responses of older adults, paragraph 2; Figure 8
    bottom
  quote: PD variability adjustment x group interaction effect when adjusting for exponent F (1, 71) =54,
    p<0.001, offset F (1, 71) =19, p<0.001, or slow spectral power F (1, 71) =62, p<0.001
  statistics:
  - about: adjustment x group, adjusting for exponent
    test: repeated measures ANOVA
    statistic: F(1, 71) = 54
    p: 0.001
    p_relation: "<"
    n: 35 young and 38 older adults
  - about: adjustment x group, adjusting for offset
    test: repeated measures ANOVA
    statistic: F(1, 71) = 19
    p: 0.001
    p_relation: "<"
    n: 35 young and 38 older adults
  - about: adjustment x group, adjusting for slow spectral power
    test: repeated measures ANOVA
    statistic: F(1, 71) = 62
    p: 0.001
    p_relation: "<"
    n: 35 young and 38 older adults
  criterion: As fig8-cnv-adjustment-interaction, with PD variability [Pupil trials] and the parameters of the
    passive run [Pupil spectra]. Slow power is log10 of the raw PSD at 0.44 Hz (legend of Figure 8), for
    which the code takes the bin at 0.469 Hz. Reproduced when all three interactions have p < 0.05 with a
    smaller group difference after adjustment, partially reproduced when one or two do.
  depends_on:
  - fig4b-pd-variability-reduced
- id: fig8-pd-slow-power-explains-difference
  statement: After adjusting for the power of slow pupil fluctuations, pupil dilation variability no longer
    differed between groups.
  source: Results, Reduced variability in the evoked responses of older adults, paragraph 2; Figure 8
    bottom right
  quote: "The group difference in the PD variability was also completely explained by the power of slow
    fluctuations observed in the ongoing pupillary signal [ t -test group comparison no longer
    significant: t (71) = 1.54, p=0.129"
  statistics:
  - test: independent samples t-test
    statistic: t(71) = 1.54
    p: 0.129
    n: 35 young and 38 older adults
  criterion: A claim of absence. Residuals of PD variability on slow power (fig8-pd-adjustment-interaction)
    compared between groups with an independent samples t-test, two-sided. Reproduced when p is 0.05 or
    more. The difference is given either way.
  depends_on:
  - fig8-pd-adjustment-interaction
- id: fig8-pd-exponent-offset-not-enough
  statement: After adjusting for the exponent or the offset, pupil dilation variability was still lower in the
    older group.
  source: Results, Reduced variability in the evoked responses of older adults, paragraph 2; Figure 8
    bottom left and centre
  quote: adjusting for spectral exponent or offset did not completely explain the group difference [adjusting
    for exponent t (71) = 2.45, p=0.017; adjusting for offset t (71) = 3.65, p<0.001]
  statistics:
  - about: adjusted for exponent, young against older
    test: independent samples t-test
    statistic: t(71) = 2.45
    p: 0.017
    n: 35 young and 38 older adults
  - about: adjusted for offset, young against older
    test: independent samples t-test
    statistic: t(71) = 3.65
    p: 0.001
    p_relation: "<"
    n: 35 young and 38 older adults
  criterion: Residuals of PD variability on exponent and on offset (fig8-pd-adjustment-interaction), independent
    samples t-tests, two-sided. Reproduced when the older mean is lower with p < 0.05 in both, partially
    reproduced when in one.
  depends_on:
  - fig8-pd-adjustment-interaction
- id: fig9-evoked-amplitude-depends-on-phase
  statement: The amplitude of the evoked EEG and pupil responses depended on the phase of the slow ongoing
    fluctuation at cue onset, as expected if response and ongoing signal add up, being more positive when
    the ongoing signal is rising and more negative when it is falling.
  source: Results, Factors that contribute to trial-by-trial variability in evoked responses, paragraph 1;
    Figure 9; Discussion, paragraph 2
  quote: The evoked responses showed a dependence on the phase of the ongoing fluctuations in line with what
    would be expected if the measured evoked responses were the summation of an evoked response with an
    ongoing fluctuating signal ( Figure 9B and C ) ... if the ongoing signal is increasing in amplitude,
    then the evoked response shows a more positive amplitude and vice-versa
  criterion: Per participant, trials sorted by theta at cue onset [Slow phase] and split in quintiles, and the
    mean single-trial amplitude (1 to 1.5 s) taken per quintile, at FCz for the EEG and for the pupil
    (legend of Figure 9C; code Figure9_Figure10). The paper presents this as an illustration and gives
    no test. The signal rises at negative theta and falls at positive theta. Reproduced when, for both
    signals and both groups, the group mean of the second quintile (rising) is above that of the
    fourth (falling), partially reproduced when for one signal only. Which trials enter is open, with
    readings B1 and B2.
- id: fig10-full-model-explained-variance
  statement: Models with time-on-task, alpha power, run and the slow ongoing fluctuation at cue onset
    explained most of the trial-by-trial variance of the evoked responses, with mean R2 of 67% (EEG young),
    63% (EEG older), 73% (pupil young) and 67% (pupil older).
  source: Results, Factors that contribute to trial-by-trial variability in evoked responses, paragraph 2
  quote: "These models explained a large amount of the evoked responses variance ( R 2 mean ± SE: EEG young
    67% ± 8%; EEG older 63% ± 8%; pupil young 73% ± 1%; pupil older 67% ± 1%)"
  expected:
  - quantity: mean R2 of the EEG model, young group
    value: 67
    tolerance: 6.7
    unit: "%"
  - quantity: mean R2 of the EEG model, older group
    value: 63
    tolerance: 6.3
    unit: "%"
  - quantity: mean R2 of the pupil model, young group
    value: 73
    tolerance: 7.3
    unit: "%"
  - quantity: mean R2 of the pupil model, older group
    value: 67
    tolerance: 6.7
    unit: "%"
  criterion: One linear model per participant and signal (Methods, The effect of pre-stimulus variables; code
    fitglm, normal distribution). Response, the single-trial amplitude from 1 to 1.5 s, at FCz for the EEG.
    Predictors, run (categorical), trial number within the run, alpha power of the 3.5 s before the cue
    at POz from FOOOF of the single trial (0 when no peak), r cos(theta) and r sin(theta) of the same signal
    [Slow phase]. Ordinary R2 (code), averaged over participants. The pupil models need alpha power and so
    use the participants with both signals. Reproduced when all four means are within tolerance,
    partially reproduced when two or three are. The trials are open (readings B1 and B2), as is the alpha
    band (D1 and D2).
- id: fig10-model-without-phase-explains-less
  statement: Without the r sin(theta) predictor, which carries the phase, the models explained much less
    variance, with mean R2 of 27%, 28%, 40% and 37%.
  source: Results, Factors that contribute to trial-by-trial variability in evoked responses, paragraph 2
  quote: "The explained variances were significantly decreased in the alternative model without the r • sin θ
    predictor that captured the effect of the ongoing signal phase [R 2 mean ± SE without r • sin θ: EEG
    young 27% ± 11%; EEG older 28% ± 10%; pupil young 40% ± 1%; pupil older 37% ± 1%, paired t -test
    comparing the two models’ explained variance: EEG t (73) = –26.8, p<0.001; pupil t (71) = –22.9,
    p<0.001]"
  statistics:
  - about: R2 without against with r sin(theta), EEG
    test: paired t-test
    statistic: t(73) = -26.8
    p: 0.001
    p_relation: "<"
    n: 74 participants
  - about: R2 without against with r sin(theta), pupil
    test: paired t-test
    statistic: t(71) = -22.9
    p: 0.001
    p_relation: "<"
    n: 72 participants
  expected:
  - quantity: mean R2 without r sin(theta), EEG, young group
    value: 27
    tolerance: 2.7
    unit: "%"
  - quantity: mean R2 without r sin(theta), EEG, older group
    value: 28
    tolerance: 2.8
    unit: "%"
  - quantity: mean R2 without r sin(theta), pupil, young group
    value: 40
    tolerance: 4
    unit: "%"
  - quantity: mean R2 without r sin(theta), pupil, older group
    value: 37
    tolerance: 3.7
    unit: "%"
  criterion: The models of fig10-full-model-explained-variance without r sin(theta), ordinary R2 compared
    with that of the full model by a paired t-test over all participants. Reproduced when both tests have
    p < 0.05 with a lower R2 and all four means are within tolerance, partially reproduced when both tests
    hold and not all means do. A model with fewer predictors cannot have a higher ordinary R2, so the means
    carry the weight. Readings B1, B2, D1 and D2 as there.
  depends_on:
  - fig10-full-model-explained-variance
- id: fig10-explained-variance-higher-in-young
  statement: The full models explained more variance in the young than in the older group, for both signals.
  source: Methods, The effect of pre-stimulus variables on single trial amplitude of evoked responses,
    paragraph 2
  quote: "the explained variance was higher in the young than in the older group [independent samples t -test
    comparing the models’ R 2 of both groups: EEG t (72) = 2.11 p=0.039; pupil t (70) = 2.88, p=0.005]"
  statistics:
  - about: R2 of the EEG models, young against older
    test: independent samples t-test
    statistic: t(72) = 2.11
    p: 0.039
    n: 36 young and 38 older adults
  - about: R2 of the pupil models, young against older
    test: independent samples t-test
    statistic: t(70) = 2.88
    p: 0.005
    n: 35 young and 37 older adults
  criterion: Ordinary R2 of fig10-full-model-explained-variance, independent samples t-tests, two-sided.
    Reproduced when the young mean is higher with p < 0.05 for both signals, partially reproduced when for
    one. Readings B1, B2, D1 and D2 as there.
  depends_on:
  - fig10-full-model-explained-variance
- id: fig10a-cnv-time-on-task
  statement: The CNV became less negative with time-on-task.
  source: Results, Factors that contribute to trial-by-trial variability in evoked responses, paragraph 2;
    Figure 10A (the text says Figure 9A)
  quote: The EEG GLM revealed that the CNV amplitude depended on time-on-task [it became less negative with
    time-on-task; t (73) = 2.84, p=0.006
  statistics:
  - test: one-sample t-test
    statistic: t(73) = 2.84
    p: 0.006
    n: 74 participants
  criterion: Coefficients of trial number in the EEG models of fig10-full-model-explained-variance, one-sample
    t-test over all participants. Reproduced when the mean is positive with p < 0.05. Readings B1, B2, D1
    and D2 as there.
  depends_on:
  - fig10-full-model-explained-variance
- id: fig10a-cnv-time-on-task-stronger-in-young
  statement: The effect of time-on-task on the CNV was stronger in the young than in the older group.
  source: Results, Factors that contribute to trial-by-trial variability in evoked responses, paragraph 2;
    Figure 10A
  quote: "Time-on-task had a stronger effect on the evoked responses of the young group in comparison with the
    older group [independent samples t -test: t (72) = 3.74, p<0.001]"
  statistics:
  - test: independent samples t-test
    statistic: t(72) = 3.74
    p: 0.001
    p_relation: "<"
    n: 36 young and 38 older adults
  criterion: The coefficients of fig10a-cnv-time-on-task, independent samples t-test, two-sided. Reproduced when
    the young mean is higher with p < 0.05. Readings B1, B2, D1 and D2 as there.
  depends_on:
  - fig10a-cnv-time-on-task
- id: fig10a-cnv-slow-fluctuation-effect
  statement: The CNV amplitude depended strongly and negatively on both the cosine and the sine terms of the
    slow EEG fluctuation at cue onset.
  source: Results, Factors that contribute to trial-by-trial variability in evoked responses, paragraph 2;
    Figure 10A
  quote: on the phase of the ongoing fluctuations at cue-onset captured by the cosine [ t (73) =–36.3,
    p<0.001] and the sine [ t (73) =–81.7, p<0.001] functions ( Figure 10A )
  statistics:
  - about: coefficient of r cos(theta) against zero
    test: one-sample t-test
    statistic: t(73) = -36.3
    p: 0.001
    p_relation: "<"
    n: 74 participants
  - about: coefficient of r sin(theta) against zero
    test: one-sample t-test
    statistic: t(73) = -81.7
    p: 0.001
    p_relation: "<"
    n: 74 participants
  criterion: Coefficients of r cos(theta) and r sin(theta) in the EEG models of
    fig10-full-model-explained-variance, one-sample t-tests over all participants. Reproduced when both
    means are negative with p < 0.05, partially reproduced when one is. Readings B1, B2, D1 and D2 as
    there.
  depends_on:
  - fig10-full-model-explained-variance
- id: fig10a-cnv-run-and-alpha-no-effect
  statement: The CNV amplitude did not depend on run or on alpha power before the cue.
  source: Results, Factors that contribute to trial-by-trial variability in evoked responses, paragraph 2;
    Figure 10A
  quote: It was independent of run [ t (73) =0.035, p=0.973] and pre-stimulus alpha power [ t (73) =–0.530,
    p=0.598]
  statistics:
  - about: coefficient of run against zero
    test: one-sample t-test
    statistic: t(73) = 0.035
    p: 0.973
    n: 74 participants
  - about: coefficient of alpha power against zero
    test: one-sample t-test
    statistic: t(73) = -0.530
    p: 0.598
    n: 74 participants
  criterion: A claim of absence. Coefficients of run and alpha power in the EEG models of
    fig10-full-model-explained-variance, one-sample t-tests over all participants. Reproduced when both p
    are 0.05 or more, partially reproduced when one is. Judged on correct go trials (B1), the set the
    Methods describe, with the code's alpha band (D1); B2 and D2 are shown as variants.
  depends_on:
  - fig10-full-model-explained-variance
- id: fig10a-cnv-coefficients-no-group-difference
  statement: Apart from time-on-task, the coefficients of the EEG models did not differ between groups.
  source: Results, Factors that contribute to trial-by-trial variability in evoked responses, paragraph 2;
    Figure 10A
  quote: "The other coefficients did not present significant effects of group [run: t (72) = 1.98, p=0.051;
    pre-stimulus alpha: t (72) = –0.098, p=0.923; cosine: t (72) = 0.189, p=0.851; sine: t (72) = –0.007,
    p=0.994]"
  statistics:
  - about: run, young against older
    test: independent samples t-test
    statistic: t(72) = 1.98
    p: 0.051
  - about: alpha power, young against older
    test: independent samples t-test
    statistic: t(72) = -0.098
    p: 0.923
  - about: r cos(theta), young against older
    test: independent samples t-test
    statistic: t(72) = 0.189
    p: 0.851
  - about: r sin(theta), young against older
    test: independent samples t-test
    statistic: t(72) = -0.007
    p: 0.994
  criterion: A claim of absence. Coefficients of the EEG models of fig10-full-model-explained-variance,
    independent samples t-tests, two-sided, no correction. Reproduced when all four p are 0.05 or more,
    partially reproduced when three are. Judged on B1 with D1, with B2 and D2 as variants.
  depends_on:
  - fig10-full-model-explained-variance
- id: fig10b-pd-slow-fluctuation-effect
  statement: The pupil dilation amplitude depended strongly and negatively on both the cosine and the sine
    terms of the slow pupil fluctuation at cue onset.
  source: Results, Factors that contribute to trial-by-trial variability in evoked responses, paragraph 2;
    Figure 10B
  quote: "the only predictors that significantly contributed towards trial-by-trial PD variability were the
    cosine and the sine of the pre-stimulus phase [one-sample t -test testing estimated coefficients
    against zero - cosine: t (71) = –38.2, p<0.001; sine: t (71) = –51.3, p<0.001]"
  statistics:
  - about: coefficient of r cos(theta) against zero
    test: one-sample t-test
    statistic: t(71) = -38.2
    p: 0.001
    p_relation: "<"
    n: 72 participants
  - about: coefficient of r sin(theta) against zero
    test: one-sample t-test
    statistic: t(71) = -51.3
    p: 0.001
    p_relation: "<"
    n: 72 participants
  criterion: Coefficients of r cos(theta) and r sin(theta) in the pupil models of
    fig10-full-model-explained-variance, one-sample t-tests over all participants. Reproduced when both
    means are negative with p < 0.05, partially reproduced when one is. Readings B1, B2, D1 and D2 as
    there.
  depends_on:
  - fig10-full-model-explained-variance
- id: fig10b-pd-other-predictors-no-effect
  statement: Run, time-on-task and alpha power did not contribute to the pupil dilation amplitude.
  source: Results, Factors that contribute to trial-by-trial variability in evoked responses, paragraph 2;
    Figure 10B
  quote: "The other predictors were not significantly different from zero [run: t (71) = 1.88, p=0.064;
    time-on-task: t (71) = –1.34, p=0.185; alpha power: t (71) = –0.061, p=0.952]"
  statistics:
  - about: coefficient of run against zero
    test: one-sample t-test
    statistic: t(71) = 1.88
    p: 0.064
    n: 72 participants
  - about: coefficient of time-on-task against zero
    test: one-sample t-test
    statistic: t(71) = -1.34
    p: 0.185
    n: 72 participants
  - about: coefficient of alpha power against zero
    test: one-sample t-test
    statistic: t(71) = -0.061
    p: 0.952
    n: 72 participants
  criterion: A claim of absence. Coefficients of the pupil models of fig10-full-model-explained-variance,
    one-sample t-tests over all participants. Reproduced when all three p are 0.05 or more, partially
    reproduced when one or two are. Judged on B1 with D1, with B2 and D2 as variants.
  depends_on:
  - fig10-full-model-explained-variance
- id: fig10b-pd-coefficients-no-group-difference
  statement: None of the coefficients of the pupil models differed between groups.
  source: Results, Factors that contribute to trial-by-trial variability in evoked responses, paragraph 2;
    Figure 10B
  quote: "None of the coefficients showed a significant group difference [run: t (70) = –0.198, p=0.844;
    time-on-task: t (71) = –1.00, p=0.321; alpha power: t (70) = 1.68, p=0.098; cosine: t (70) = –0.143,
    p=0.887; sine: t (70) = –0.396, p=0.693]"
  statistics:
  - about: run, young against older
    test: independent samples t-test
    statistic: t(70) = -0.198
    p: 0.844
  - about: time-on-task, young against older
    test: independent samples t-test
    statistic: t(71) = -1.00
    p: 0.321
  - about: alpha power, young against older
    test: independent samples t-test
    statistic: t(70) = 1.68
    p: 0.098
  - about: r cos(theta), young against older
    test: independent samples t-test
    statistic: t(70) = -0.143
    p: 0.887
  - about: r sin(theta), young against older
    test: independent samples t-test
    statistic: t(70) = -0.396
    p: 0.693
  criterion: A claim of absence. Coefficients of the pupil models of fig10-full-model-explained-variance,
    independent samples t-tests, two-sided, no correction. Reproduced when all five p are 0.05 or more,
    partially reproduced when three or four are. Judged on B1 with D1, with B2 and D2 as variants.
  depends_on:
  - fig10-full-model-explained-variance
- id: fig11a-adjusted-cnv-rt-more-electrodes
  statement: After regressing out the slow fluctuation, CNV amplitude correlated with reaction time in more
    electrodes than before, including frontal electrodes where no correlation was seen without the
    adjustment.
  source: Results, Factors that contribute to trial-by-trial variability in evoked responses, paragraph 3;
    Figure 11A
  quote: the CNV amplitude residuals correlated with reaction time in a larger number of electrodes than
    without the adjustment and unmasked a significant relationship between the CNV amplitude and reaction
    time in frontal electrodes that was not observed without the adjustment
  statistics:
  - about: correlation coefficients at C5 against zero, with adjustment
    test: one-sample t-test, permutation test with tmax
    p: 0.001
    p_relation: "<"
    corrected: tmax over 59 channels
    n: 74 participants
  criterion: "[Skipped r] between the [Adjusted amplitudes] of each channel and reaction time, tested against
    zero over all participants with [tmax] (code Figure11). Reproduced when more channels are significant
    than in fig3a-cnv-rt-correlation and at least one frontal channel is significant only with the
    adjustment, partially reproduced when only the number is higher. \"Frontal\" (open detail E) is read as
    (a) the AF and F channels, or (b) these with the FC channels. The electrodes are marked in the figure
    only."
  depends_on:
  - fig3a-cnv-rt-correlation
- id: fig11a-adjustment-increases-cnv-rt-correlation
  statement: The correlation of CNV amplitude with reaction time was slightly more positive with the adjustment
    than without it, significantly so in three channels (F4, C1 and C4).
  source: Results, Factors that contribute to trial-by-trial variability in evoked responses, paragraph 3
  quote: On average the correlation coefficients with the adjustment were slightly more positive than without
    the adjustment. This difference was significantly different in three EEG channels (F4, C1, and C4) after
    correcting for multiple comparisons
  statistics:
  - about: coefficients with minus without adjustment, F4, C1 and C4
    test: paired comparison per channel, permutation test with tmax
    p: 0.05
    p_relation: "<"
    corrected: tmax over 59 channels
    n: 74 participants
  criterion: Per channel, coefficient with adjustment minus coefficient without, over all participants, tested
    against zero with [tmax] (code Figure11). Reproduced when the mean difference over channels is positive
    and at least one channel has a significant positive difference and none a negative one, partially
    reproduced when the mean difference is positive and no channel is significant. Which of F4, C1 and C4
    are significant is reported.
  depends_on:
  - fig3a-cnv-rt-correlation
  - fig11a-adjusted-cnv-rt-more-electrodes
- id: fig11b-adjusted-pd-rt-correlation
  statement: After regressing out the slow pupil fluctuation, larger pupil dilation responses went with faster
    reaction times.
  source: Results, Factors that contribute to trial-by-trial variability in evoked responses, paragraph 3;
    Figure 11B (the text says Figure 11C)
  quote: "the PD amplitude residuals correlated with reaction time [ Figure 11C ; one-sample t -test: t (72) =
    –4.77, p<0.001]"
  statistics:
  - test: one-sample t-test
    statistic: t(72) = -4.77
    p: 0.001
    p_relation: "<"
    n: 73 participants
  criterion: "[Skipped r] between the [Adjusted amplitudes] of the pupil and reaction time, one-sample t-test over
    all participants (code Figure11). Reproduced when the mean is negative with p < 0.05."
- id: fig11b-adjustment-changes-pd-rt-correlation
  statement: The correlation of pupil dilation amplitude with reaction time was significantly more negative with
    the adjustment than without it.
  source: Results, Factors that contribute to trial-by-trial variability in evoked responses, paragraph 3
  quote: "the correlation coefficients with the adjustment for the phase of the ongoing signal were
    significantly different from the coefficients without the adjustment [paired t -test comparing with
    and without adjustment: t (72) = –5.08, p<0.001]"
  statistics:
  - test: paired t-test
    statistic: t(72) = -5.08
    p: 0.001
    p_relation: "<"
    n: 73 participants
  criterion: Coefficients of fig11b-adjusted-pd-rt-correlation against those of
    pd-rt-no-correlation-unadjusted, paired t-test over all participants. Reproduced when the adjusted
    ones are lower with p < 0.05.
  depends_on:
  - pd-rt-no-correlation-unadjusted
  - fig11b-adjusted-pd-rt-correlation
- id: fig11s1a-adjusted-cnv-variability-still-reduced
  statement: After regressing out the slow fluctuation at cue onset, CNV variability was still lower in the
    older group.
  source: Figure 11—figure supplement 1A; Results, Factors that contribute to trial-by-trial variability in
    evoked responses, paragraph 4
  quote: after regressing out the effect of the ongoing signal’s phase at cue-onset, the variability of the
    evoked responses was still significantly reduced in the older group ( Figure 11—figure supplement 1 )
  statistics:
  - about: SD of the adjusted CNV amplitude at FCz, young against older
    test: independent samples t-test
    p: 0.05
    p_relation: "<"
    n: 36 young and 38 older adults
  criterion: SD over trials of the [Adjusted amplitudes] of the CNV per channel, group comparison with [tmax]
    (code Figure11). Reproduced when the older mean at FCz is lower with p < 0.05. Whether the star at FCz is
    for the corrected p is open (the legend says "independent samples t-tests"), so the readings are (a) the
    corrected and (b) the uncorrected p. The number of significant channels is reported. The legend's
    stars are matched to the panels by the *** that panel B's t-test has.
- id: fig11s1b-adjusted-pd-variability-still-reduced
  statement: After regressing out the slow fluctuation at cue onset, the variability of the pupil dilation
    response was still lower in the older group.
  source: Figure 11—figure supplement 1B
  quote: Pupil dilation (PD) response SD after regressing out the effect of the phase of ongoing pupil slow
    fluctuations at cue-onset. Independent samples t -test revealed a significant effect of group [ t (71)
    =4.68, p<0.001]
  statistics:
  - test: independent samples t-test
    statistic: t(71) = 4.68
    p: 0.001
    p_relation: "<"
    n: 35 young and 38 older adults
  criterion: SD over trials of the [Adjusted amplitudes] of the pupil, independent samples t-test, two-sided
    (code Figure11). Reproduced when the older mean is lower with p < 0.05.
- id: fig12a-cnv-pd-correlation
  statement: Single-trial CNV and pupil dilation amplitudes were significantly correlated, most strongly in
    posterior channels.
  source: Results, Joint contribution of pupil dilation and CNV responses to reaction time variability,
    paragraph 1; Figure 12A
  quote: the single trial measurements of the CNV and pupil responses were significantly correlated with
    stronger correlation coefficients observed in posterior channels ( Figure 12A and B )
  statistics:
  - test: one-sample t-test per channel, permutation test with tmax
    p: 0.05
    p_relation: "<"
    corrected: tmax over 59 channels
    n: 72 participants
  criterion: "Trials kept in both [EEG trials] and [Pupil trials], matched by trial number (code Figure12). Per
    participant and channel, [Skipped r] between CNV amplitude (1 to 1.5 s) and PD amplitude in each of three
    windows (1 to 1.5, 1.5 to 2 and 2 to 2.5 s), with and without the adjustment, tested against zero over
    all participants with [tmax]. Reproduced when, with the adjustment, each window has significant channels
    and the channel with the largest absolute mean r is posterior. Partially reproduced when channels are
    significant but the largest is not posterior, or only some windows have any. \"Posterior\" (open detail
    E) is read as (a) P, PO, O and CB channels, or (b) these with the CP and TP channels. The sign is not
    stated in the text; it is reported."
- id: fig12b-cnv-pd-correlation-window-and-adjustment
  statement: The CNV and pupil correlation was strongest for the pupil window 500 ms after the CNV window and
    stronger after adjustment; the effect of window was stronger in the older group and the effect of
    adjustment stronger for the later windows.
  source: Results, Joint contribution of pupil dilation and CNV responses to reaction time variability,
    paragraph 1; Figure 12B
  quote: The correlation coefficients were stronger when the pupil response was measured 500ms after the CNV
    measurements. Just like for the correlations with task performance, these correlations were stronger
    after adjusting for the ongoing slow signal fluctuations. The effect of pupil time window was stronger
    in the older group and the correlation coefficients showed a stronger effect of adjustment for the
    later time windows
  statistics:
  - about: main effect of pupil time window
    test: repeated measures ANOVA
    statistic: F(2, 70) = 9.43
    p: 0.001
    p_relation: "<"
  - about: main effect of adjustment
    test: repeated measures ANOVA
    statistic: F(1, 70) = 4.59
    p: 0.036
  - about: time window x group
    test: repeated measures ANOVA
    statistic: F(2, 70) = 3.26
    p: 0.041
  - about: time window x adjustment
    test: repeated measures ANOVA
    statistic: F(2, 140) = 7.890
    p: 0.001
    p_relation: "<"
  criterion: The coefficients of fig12a-cnv-pd-correlation averaged over the 59 channels, mixed ANOVA with
    window (3) and adjustment (2) within and group between subjects. Reproduced when the four effects have
    p < 0.05, the mean r is furthest from zero for the 1.5 to 2 s window and it is further from zero with the
    adjustment. Partially reproduced when at least two effects hold in the stated direction. Whether p was
    corrected for sphericity is not said; the printed degrees of freedom are whole numbers, so
    uncorrected p is used and the Greenhouse-Geisser p shown.
  depends_on:
  - fig12a-cnv-pd-correlation
- id: fig12b-cnv-pd-correlation-no-group-effect
  statement: The mean CNV and pupil correlation showed no effect of group, no group x adjustment and no
    three-way interaction.
  source: Results, Joint contribution of pupil dilation and CNV responses to reaction time variability,
    paragraph 1; Figure 12B
  quote: The across channels average correlation coefficients showed no effect of group [ F (1, 70) =1.17,
    p=0.283], and no group x adjustment interaction [ F (1, 70) =0.661, p=0.419] and no three-way interaction
    pupil time window x adjustment x group [ F (2, 140) =2.43, p=0.092]
  statistics:
  - about: main effect of group
    test: repeated measures ANOVA
    statistic: F(1, 70) = 1.17
    p: 0.283
  - about: group x adjustment
    test: repeated measures ANOVA
    statistic: F(1, 70) = 0.661
    p: 0.419
  - about: time window x adjustment x group
    test: repeated measures ANOVA
    statistic: F(2, 140) = 2.43
    p: 0.092
  criterion: A claim of absence. The ANOVA of fig12b-cnv-pd-correlation-window-and-adjustment. Reproduced when
    the three effects have p of 0.05 or more, partially reproduced when one or two do.
  depends_on:
  - fig12b-cnv-pd-correlation-window-and-adjustment
- id: fig12c-rt-variance-explained
  statement: Models of single-trial reaction time explained on average 2% (young) and 2% (older) of the
    variance with the adjusted pupil response, 2% and 4% with the adjusted CNV, and 4% and 7% with
    both.
  source: Results, Joint contribution of pupil dilation and CNV responses to reaction time variability,
    paragraph 2; Figure 12C
  quote: "R 2 across participants mean ± SD: pupil only model young group = 2% ± 3%; pupil only model older
    group = 2% ± 3%; CNV only model young group (average across channels)=2% ± 2%; CNV only model older
    group (average across channels)=4% ± 4%; pupil +CNV model young group (average across channels)=4% ±
    3%; pupil +CNV model older group (average across channels)=7% ± 4 %"
  expected:
  - quantity: mean R2, pupil only, young group
    value: 2
    tolerance: 0.5
    unit: "%"
  - quantity: mean R2, pupil only, older group
    value: 2
    tolerance: 0.5
    unit: "%"
  - quantity: mean R2, CNV only, young group
    value: 2
    tolerance: 0.5
    unit: "%"
  - quantity: mean R2, CNV only, older group
    value: 4
    tolerance: 0.5
    unit: "%"
  - quantity: mean R2, pupil and CNV, young group
    value: 4
    tolerance: 0.5
    unit: "%"
  - quantity: mean R2, pupil and CNV, older group
    value: 7
    tolerance: 0.7
    unit: "%"
  criterion: Per participant, linear regression of reaction time on the [Adjusted amplitudes] of the pupil (1 to
    1.5 s), of the CNV, or of both, on the trials of fig12a-cnv-pd-correlation (Methods, Measurement of
    reaction time variance; code Figure12). Models with the CNV are run per channel and their R2 averaged
    over the 59 channels. Tolerance is 10% or half a unit of the printed whole percent, whichever is
    larger, because 10% of 2% is finer than the rounding. Reproduced when all six are within tolerance,
    partially reproduced when three to five are.
- id: fig12c-joint-model-explains-more
  statement: The model with both CNV and pupil responses explained more reaction time variance than either
    alone, so each contributes independently.
  source: Results, Joint contribution of pupil dilation and CNV responses to reaction time variability,
    paragraph 2; Figure 12C
  quote: Post hoc tests revealed that the CNV and pupil model had significantly higher R 2 in comparison with
    the pupil only model and the CNV only model (ps <0.001)
  statistics:
  - about: main effect of model
    test: repeated measures ANOVA
    statistic: F(2, 140) = 33.5
    p: 0.001
    p_relation: "<"
  - about: joint model against each single model
    test: post hoc test
    p: 0.001
    p_relation: "<"
  criterion: R2 of fig12c-rt-variance-explained, mixed ANOVA with model (3) within and group between subjects,
    then pairwise comparisons of the models. Reproduced when the effect of model has p < 0.05 and the
    joint model is higher than each single model with p < 0.05. The post hoc correction is not named. The
    readings are (a) none (LSD, the SPSS default) and (b) Bonferroni. A model with more predictors cannot
    have a lower ordinary R2, so the test favours the joint model; the comparison is shown with
    adjusted R2 as a variant.
  depends_on:
  - fig12c-rt-variance-explained
- id: fig12c-single-models-no-difference
  statement: The reaction time variance explained by the pupil only and the CNV only models did not differ, and
    there was no group x model interaction.
  source: Results, Joint contribution of pupil dilation and CNV responses to reaction time variability,
    paragraph 2; Figure 12C
  quote: no group x model interaction [ F (2, 140) =3.06, p=0.050] ... the reaction time variances explained by
    the pupil only and CNV only models were not significantly different (p=0.056)
  statistics:
  - about: pupil only against CNV only
    test: post hoc test
    p: 0.056
  - about: group x model
    test: repeated measures ANOVA
    statistic: F(2, 140) = 3.06
    p: 0.05
  criterion: A claim of absence. The ANOVA and pairwise comparison of fig12c-joint-model-explains-more, the
    latter judged without correction (LSD, the SPSS default, as no correction is named) and shown with
    Bonferroni. Both agree with the paper when p is above 0.05, and for the interaction also when p rounds
    to 0.050, which the paper counts as no interaction (it counts the same value as significant for the
    misses). Reproduced when both agree, partially reproduced when one does.
  depends_on:
  - fig12c-joint-model-explains-more
- id: fig12c-explained-variance-higher-in-older
  statement: The evoked responses explained more reaction time variance in the older than in the young group.
  source: Results, Joint contribution of pupil dilation and CNV responses to reaction time variability,
    paragraph 2; Figure 12C
  quote: a significant group effect [ F (1, 70) =6.14, p=0.016] with the older group presenting higher R 2
    values
  statistics:
  - about: main effect of group
    test: repeated measures ANOVA
    statistic: F(1, 70) = 6.14
    p: 0.016
    n: 35 young and 37 older adults
  criterion: Main effect of group in the ANOVA of fig12c-joint-model-explains-more. Reproduced when p < 0.05 with
    a higher older mean.
  depends_on:
  - fig12c-joint-model-explains-more
- id: prestim-eeg-sine-predicts-rt
  statement: The sine term of the slow EEG fluctuation at cue onset predicted reaction time in two left temporal
    channels (FT7 and T7), with negative coefficients, so faster responses came in the descending phase.
  source: Results, Pre-stimulus pupil size and EEG fluctuations are associated with reaction time
  quote: the estimated coefficients for the sine function were significantly different from zero in two left
    temporal channels (FT7 and T7) after controlling for multiple comparisons. The coefficients were
    negative suggesting that faster reaction times occurred during the descending phase of these slow
    fluctuations
  statistics:
  - about: coefficients of r sin(theta) at FT7 and T7 against zero
    test: one-sample t-test, permutation test with tmax
    p: 0.05
    p_relation: "<"
    corrected: tmax over 59 channels
    n: 74 participants
  criterion: Per participant and channel, regression of reaction time on r cos(theta), r sin(theta) of that
    channel [Slow phase] and a constant, over [EEG trials], and the sine coefficients of all participants
    tested against zero with [tmax] (code Figure11). Reproduced when FT7 and T7 are both significant and
    negative. Partially reproduced when one of them is, or when neither is but another left temporal
    channel (FT7, T7, TP7) is.
- id: prestim-eeg-cosine-and-groups-no-effect
  statement: The cosine term of the slow EEG fluctuation did not predict reaction time in any channel, and
    neither term differed between groups.
  source: Results, Pre-stimulus pupil size and EEG fluctuations are associated with reaction time
  quote: The estimated coefficients for the cosine function were not significantly different from zero. The
    coefficients were also not significantly different across groups, after controlling for multiple
    comparisons
  criterion: A claim of absence. The regressions of prestim-eeg-sine-predicts-rt, cosine coefficients against zero
    over all participants, and both sets of coefficients between groups, each with [tmax] (code Figure11).
    Reproduced when no channel has corrected p < 0.05 in any of the three tests, partially reproduced when
    one or two tests have none.
  depends_on:
  - prestim-eeg-sine-predicts-rt
- id: prestim-pupil-cosine-predicts-rt
  statement: Larger pupils at cue onset (the cosine term of the slow pupil fluctuation) went with faster
    responses.
  source: Results, Pre-stimulus pupil size and EEG fluctuations are associated with reaction time
  quote: the estimated coefficients were significantly different from zero for the cosine function, that
    captures fluctuations in amplitude and is equivalent to pupil size at baseline [one-sample t -test
    including all participants - t (72) = –3.30, p=0.002]
  statistics:
  - test: one-sample t-test
    statistic: t(72) = -3.30
    p: 0.002
    n: 73 participants
  criterion: Per participant, regression of reaction time on r cos(theta), r sin(theta) of the pupil [Slow phase]
    and a constant, over [Pupil trials] (code Figure11), and the cosine coefficients of all participants
    tested with a one-sample t-test. Reproduced when the mean is negative with p < 0.05.
- id: prestim-pupil-cosine-controls-time-on-task
  statement: The association of pupil size at cue onset with reaction time held when time-on-task was controlled
    for.
  source: Results, Pre-stimulus pupil size and EEG fluctuations are associated with reaction time
  quote: We therefore repeated this analysis now controlling for the effect of time-on-task, yet, this
    relationship between the cosine values and reaction time was still significant [one-sample t -tests
    including all participants - t (72) = –3.70, p<0.001]
  statistics:
  - test: one-sample t-test
    statistic: t(72) = -3.70
    p: 0.001
    p_relation: "<"
    n: 73 participants
  criterion: The regression of prestim-pupil-cosine-predicts-rt with the trial number within the run added as a
    predictor (code Figure11; Methods define time-on-task so). Reproduced when the mean cosine coefficient is
    negative with p < 0.05.
  depends_on:
  - prestim-pupil-cosine-predicts-rt
- id: prestim-pupil-sine-and-groups-no-effect
  statement: The sine term of the slow pupil fluctuation did not predict reaction time, and neither term differed
    between groups.
  source: Results, Pre-stimulus pupil size and EEG fluctuations are associated with reaction time
  quote: "The sine function estimated coefficients were not significantly different from zero [ t (72) =–0.863,
    p=0.391]. Neither set of coefficients showed a significant effect of group [independent samples t
    -tests - cosine: t (71) = –0.449, p=0.655; sine: t (71) = 0.546, p=0.587]"
  statistics:
  - about: sine coefficients against zero
    test: one-sample t-test
    statistic: t(72) = -0.863
    p: 0.391
    n: 73 participants
  - about: cosine coefficients, young against older
    test: independent samples t-test
    statistic: t(71) = -0.449
    p: 0.655
    n: 35 young and 38 older adults
  - about: sine coefficients, young against older
    test: independent samples t-test
    statistic: t(71) = 0.546
    p: 0.587
    n: 35 young and 38 older adults
  criterion: A claim of absence. The regressions of prestim-pupil-cosine-predicts-rt. Reproduced when the three p
    are 0.05 or more, partially reproduced when one or two are.
  depends_on:
  - prestim-pupil-cosine-predicts-rt
- id: simple-rt-pd-correlates-with-rt
  statement: In the simple RT task, unlike the go/no-go task, pupil dilation amplitude correlated with reaction
    time even without the adjustment, and the correlation was significantly stronger after it.
  source: Methods, Task design, paragraph 1
  quote: Equivalent results were obtained with the data from the simple RT task with the exception that PD
    amplitude, without the adjustment for the slow ongoing fluctuations, correlated with reaction time.
    Nevertheless, after the adjustment the correlation was significantly stronger
  criterion: The analyses of pd-rt-no-correlation-unadjusted and fig11b-adjustment-changes-pd-rt-correlation run
    on the two simple RT runs (code Figure4 and Figure11, task 1). No statistics are printed. Reproduced
    when the coefficients without adjustment differ from zero by a one-sample t-test with p < 0.05 and
    those with it are further from zero in the same direction by a paired t-test with p < 0.05, partially
    reproduced when one of the two holds. The other equivalent results are not claimed one by one, as the
    paper shows none of them.
EOF
python - <<'EOF'
p='claims/ribeiro-2022.yaml'
s=open(p).read()
s=s.replace('''  criterion: [placeholder]
''','''  criterion: "[Skipped r] between CNV amplitude and reaction time over [EEG trials], per participant and channel, and
    the coefficients of all participants tested against zero with [tmax] (Methods, Correlation between single
    trial amplitude and reaction time; code Figure3). Reproduced when C5 is significant and most of the
    significant channels are left frontocentral, partially reproduced when C5 is significant and most are
    elsewhere. \\"Left frontocentral\\" (open detail E) is read as (a) the odd-numbered F, FC and C channels, or
    (b) these with FCz, Cz, FT7 and T7. The electrodes are marked in the figure only. The sign is positive in
    the paper's sense, as fast responses go with a more negative CNV (Figure 3B)."
''')
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/ribeiro-2022.yaml paper/10.7554-elife.75722.txt
grep -n -i 'rather\|—\|–' claims/ribeiro-2022.yaml | grep -v 't (\|quote' 
python -c "
import yaml;d=yaml.safe_load(open('claims/ribeiro-2022.yaml'))['claims'];ids={c['id'] for c in d}
print(len(d),*[sum(k in c for c in d) for k in('quote','statistics','criterion','expected','inferred')], len(ids))
for c in d:
  for x in c.get('depends_on',[]): assert x in ids,x
  if 'criterion' not in c: print('nocrit',c['id'])"; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'EOF'
import re
p='claims/ribeiro-2022.yaml'
L=open(p).read().split('\n'); f=None
for i,l in enumerate(L):
    m=re.match(r'  (\w+):',l) or re.match(r'- id:',l)
    if m: f=m.group(0).strip()
    if f=='source:' : L[i]=l.replace('—figure',', figure')
open(p,'w').write('\n'.join(L))
EOF
python tools/claims_check.py claims/ribeiro-2022.yaml paper/10.7554-elife.75722.txt; grep -n '—' claims/ribeiro-2022.yaml; grep -nic 'rather' claims/ribeiro-2022.yaml; rm -rf $TMPDIR/code; ls -la scripts | head -3; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/ribeiro-2022.yaml`. The quote checker reports 0 problems, and I made no commit. I did not look at the dataset's data or files.

**Text read**
- I read the eLife version of record as served by PubMed Central (PMC9129875): main text, Methods and all figure supplement legends. The text mentions no separate supplement.
- I read the linked GitHub code at commit `e26e2e2c`, scripts only. The repository also holds behavioural `.mat` files, which I did not open.

**Claims**

| | Count |
|---|---|
| Claims | 73 |
| With a quote | 73 |
| With a criterion | 73 |
| With statistics | 51 |
| With expected values | 12 |

**Details the paper leaves open, with the readings named in the file**
- **Hand rejection (A):** the rejected ICA components, EEG periods and pupil epochs are not published. For components the readings are ocular only, or all non-brain. For periods and epochs, the authors' marks are used if deposited. Otherwise any automatic rule is an assumption, shown next to no rejection.
- **Trials in the Figure 10 models (B):** either correct go trials, or the code's sets. The code takes every artefact-free epoch for the EEG, and correct go plus cue-only trials for the pupil.
- **Responses slower than 700 ms (C):** kept in the reaction times (code) or left out.
- **Single-trial alpha band (D):** 8 to 13 Hz (code) or 7 to 14 Hz (Methods).
- **Scalp regions (E):** a narrow and a wide electrode set for each region except the frontal and central beta claim, which has one definition by electrode name.
- **Smaller points, each with readings in its own claim:**
  - which errors count in the total
  - how "no obvious peaks" was judged
  - the lowest EEG frequency tested (0.977 or 1.95 Hz)
  - how the 3 s pupil peak is read
  - the post hoc correction
  - whether the star at FCz in Figure 11, supplement 1A, is for a corrected p

For claims of absence, one reading is fixed as the paper's test and the others are shown as variants, as the protocol asks.

**Conflicts recorded in the file**
- The code's table for the offset-adjusted CNV ANOVA holds the simple RT residuals under the go/no-go label. That may affect the printed F(1, 72) = 14.3.
- The all-channel slow-power script takes the second simple RT run and the first go/no-go run, against its own comment.
- Some printed degrees of freedom do not fit the stated samples.

**Missing from the paper as supplied**
- There was no PDF and no figure images. The electrodes marked in the scalp maps, the r and p values printed in Figure 7, and which star belongs to which panel of Figure 5B could not be read.
- The affected claims say so and are judged on direction, significance and region. No claim had to be dropped for this.
- The ANOVAs and Mann-Whitney tests were run in SPSS and have no code.

## End of run

35 turns, 7 minutes, $3.93 at API prices, result: success.
