# cavanagh-2018 · author · run 52949017603

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2f3096d-ecbe-4d68-98f4-a6b9815ef2b4/tool-results/b3am2ka8o.txt

Preview (first 2KB):
Thu Dec 31 10:55:32 UTC 2026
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
cat claims/cavanagh-2018.yaml; ls -R paper | head -50; ls; ls entries tools docs docs/archives; ls entries/fouke-2025; nproc; free -g
```

```
<persisted-output>
Output too large (61.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2f3096d-ecbe-4d68-98f4-a6b9815ef2b4/tool-results/by2fb4r0m.txt

Preview (first 2KB):
# Claims for Cavanagh et al. (2018), Clinical Neurophysiology, doi:10.1016/j.clinph.2017.11.023,
# "Diminished EEG habituation to novel events effectively classifies Parkinson's patients".
# Data in OPENNEURO:ds003490.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md. The dataset's files were not opened; its title and
# README text on the archive were read.
#
# Text read: the accepted author manuscript in PubMed Central (PMC5999543, JATS flattened), main text
# with Methods, Table 1 and figure legends. The text cites no supplement. No PDF or figure image was at
# hand, so values shown only inside the figures (the accuracies other than 82%, the correlations of
# Figures 5C and 6C, the extent of the significance bars) are not given here. The permutation results
# are printed without p values, so the claims that rest on them have no `statistics`.
#
# Code read: the paper says "All data and code for this experiment are available on the PRED+CT
# website: www.predictsite.com". Tool t001 there ("PD Oddball Classification", http://bit.ly/2qs4KTF, a
# shared folder without version or commit, files dated 2017-05-12 and 2017-08-11). Read:
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2f3096d-ecbe-4d68-98f4-a6b9815ef2b4/tool-results/bpw7j69n8.txt

Preview (first 2KB):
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
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,330p docs/protocol.md
```

```
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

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
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p docs/protocol.md
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c claims/cavanagh-2018.yaml; head -c 28000 claims/cavanagh-2018.yaml | tail -c +2000
```

```
51327 claims/cavanagh-2018.yaml
sed (Figures 5C, 6C)
# and the classification of the first and middle tertiles and of the tertile difference (Figure 6).
#
# DATA THE PAPER USED. 25 people with Parkinson's disease (PD; 16 M, 9 F) and 25 controls (CTL) matched
# one to one by sex and age. PD came twice, seven days apart, once ON medication and once OFF (15 hour
# withdrawal), 13 of them ON first; CTL came once. Subject numbers in the code: PD 804 to 811 and 813 to
# 829; CTL 890 to 893, 895 to 907, 909 to 914, 8060 and 8070. Per person: years since diagnosis, UPDRS
# motor score ON and OFF, levodopa-equivalent dose, MMSE, NAART, BDI, education, and the matched control.
# Task: three-stimulus auditory oddball, two blocks of 100 trials, 70% standards (440 Hz), 15% targets
# (660 Hz), 15% novel sounds, 200 ms each; targets counted silently. EEG: 64-channel Brain Vision,
# 500 Hz, 0.1 to 100 Hz, CPz reference, VEOG, and an accelerometer.
#
# SHARED METHODS. The criteria refer to these by letter. Source in brackets.
#   A Events. Codes S200 target, S201 standard, S202 novel (Step1, Step2). Standard and target tones
#     sounded 450 ms after their trigger, novel sounds at it, so time zero is trigger + 450 ms for
#     standards and targets and the trigger for novels (Methods, Auditory Oddball Task; Step2).
#   B Preprocessing [Methods, EEG Recording; Step1, APPLE_PDDys]. Epochs -2 to 2 s around the trigger;
#     60 scalp sites kept with CPz re-created (the "very ventral temporal" sites are dropped by index in
#     Step1, channels 5, 10, 21 and 27 of 64; it calls 10 and 21 mastoids. In the usual Brain Vision
[... 405 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28000 claims/cavanagh-2018.yaml | head -c 28000
```

```
ears since diagnosis in the
    OFF sessions is specific to frontal midline sites.
  source: Results, Habituation to Novel Events, paragraph 1; Figure 2C, topographic plots
  quote: This positive correlation in the OFF group was specific to frontal midline sites
  depends_on:
  - fig2c-off-habituation-years-dx
  criterion: >-
    The Spearman correlation of fig2c-off-habituation-years-dx at each of the 60 electrodes, p < 0.05
    without correction (Step3), with the sign of the change that makes the correlation at Fz positive.
    The paper gives no rule for "specific". Readings are (a) the electrode with the highest rho is Fz or
    FCz (O9), (b) Fz or FCz is significant and every electrode with a significant positive correlation is
    on the midline or next to it over frontal and central sites. Reproduced when one reading holds,
    partially reproduced when Fz or FCz is significant but neither reading holds. All significant
    electrodes are listed. Open details O1 and O2.
- id: habituation-novel-only
  statement: The change over trials for standards and for targets is not significant in any group and does
    not differ between groups.
  source: Results, Habituation to Novel Events, paragraph 1
  quote: No statistical contrasts for habituation to standard or target conditions were significantly
    different than chance or different between groups, as expected
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls -R paper | head -50; ls; ls entries tools docs docs/archives; ls entries/fouke-2025; nproc; free -g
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
[... 944 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1016-j.clinph.2017.11.023.txt').read()
print(len(t)); i=t.find('Methods'); print(t[:24000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1016-j.clinph.2017.11.023.txt').read()
print(t[24000:48000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -c 22000; ls papers | head; cat papers/datasets/cavanagh-2018.yaml; ls papers/author-notes; ls questions | head -3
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
[... 419 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import requests,json,os
q='{ snapshot(datasetId: "ds003490", tag: "1.1.0") { created description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } dataset(id:"ds003490"){ snapshots { tag created } } }'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
s=r['data']['snapshot'];print(s['description'],s['created'],r['data']['dataset'])
F=[f for f in s['files'] if not f.get('directory')]
json.dump(F,open(os.environ['TMPDIR']+'/w/files.json','w'))
print(len(F),sum(f['size'] for f in F)/1e9)
for f in F:
  if 'sub-' not in f['filename'] or 'sub-001/' in f['filename'] or 'sub-027/' in f['filename']: print(f['filename'],f['size'],f['annexed'])
for n in ['README','participants.tsv','participants.json','dataset_description.json','CHANGES']:
  f=[f for f in F if f['filename']==n]
  if f: print('=====',n);print(requests.get(f[0]['urls'][0]).text)
E
python3 -c "import requests" 2>/dev/null && python3 $TMPDIR/w/ls.py || uv run --no-project --with requests python $TMPDIR/w/ls.py
```

```
Installed 5 packages in 4ms
{'Name': "EEG: 3-Stim Auditory Oddball and Rest in Parkinson's", 'ReferencesAndLinks': ['PMID: 29294412'], 'HowToAcknowledge': None} 2021-01-27T18:23:22.000Z {'snapshots': [{'tag': '1.0.0', 'created': '2021-01-27T18:16:04.000Z'}, {'tag': '1.1.0', 'created': '2021-01-27T18:23:22.000Z'}]}
632 6.276775594
CHANGES 34 False
README 820 False
dataset_description.json 306 False
.gitattributes 284 False
participants.json 476 False
participants.tsv 1699 False
sub-027/ses-02/eeg/sub-027_ses-02_task-Rest_channels.tsv 787 False
sub-027/ses-02/eeg/sub-027_ses-02_task-Rest_coordsystem.json 141 False
sub-027/ses-02/eeg/sub-027_ses-02_task-Rest_eeg.fdt 83461900 True
sub-027/ses-02/eeg/sub-027_ses-02_task-Rest_eeg.json 548 False
sub-027/ses-02/eeg/sub-027_ses-02_task-Rest_eeg.set 1590448 True
sub-027/ses-02/eeg/sub-027_ses-02_task-Rest_electrodes.tsv 1486 False
sub-027/ses-02/eeg/sub-027_ses-02_task-Rest_events.json 137 False
sub-027/ses-02/eeg/sub-027_ses-02_task-Rest_events.tsv 17294 False
sub-027/ses-01/eeg/sub-027_ses-01_task-Rest_channels.tsv 787 False
sub-027/ses-01/eeg/sub-027_ses-01_task-Rest_coordsystem.json 141 False
sub-027/ses-01/eeg/sub-027_ses-01_task-Rest_eeg.fdt 86885600 True
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/cat.py <<'E'
import requests,json,os,sys
F={f['filename']:f for f in json.load(open(os.environ['TMPDIR']+'/w/files.json'))}
for n in sys.argv[1:]:
  print('=====',n);print(requests.get(F[n]['urls'][0]).content.decode('latin1'))
E
cd $TMPDIR/w; R="uv run --no-project --with requests python cat.py"
$R code/Step1_PreProcess_ODDBALL.m code/APPLE_PDDys.m code/Run_Thresh_1D.m code/Run_Thresh_2D.m
```

```
===== code/Step1_PreProcess_ODDBALL.m
%% PD Oddball
clear all; clc
startup
datalocation='Y:\EEG_Data\PDDys\EEG\ODDBALL\Raw BrainVision\';   % Data are here
cd(datalocation);
savedir='Y:\EEG_Data\PDDys\EEG\ODDBALL\Processed Data\';

PDsx=[804 805 806 807 808 809 810 811 813 814 815 816 817 818 819 820 821 822 823 824 825 826 827 828 829];   
CTLsx=[890 891 892 893 895 896 897 898 899 900 901 902 903 904 905 906 907 909 910 911 912 913 914 8060 8070];   

for subj=[PDsx,CTLsx]
    for session=1:2
        if (subj>850 && session==1) || subj<850  % If not ctl, do session 2
            if ~(exist([savedir,num2str(subj),'_',num2str(session),'_PDDys_ODDBALL.mat'])==2)
                disp(['Do Oddball --- Subno: ',num2str(subj),'      Session: ',num2str(session)]); disp(' ');
                
                % Data are 68 chans: 1=63 is EEG, 64 is VEOG, 66-68 is XYZ accelerometer.  Ref'd to CPz - - will want to retrieve that during re-referencing
                % Load BrainVision data
                if subj==810 && session==1
[... 455 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R="uv run --no-project --with requests python cat.py"
$R code/Step2_Get_Random_Effects_ERPs.m code/laplacian_perrinX.m code/startup.m; $R sub-001/ses-01/eeg/sub-001_ses-01_task-Rest_eeg.json sub-001/ses-01/eeg/sub-001_ses-01_task-Rest_channels.tsv sub-001/ses-01/eeg/sub-001_ses-01_task-Rest_electrodes.tsv  sub-001/ses-01/eeg/sub-001_ses-01_task-Rest_coordsystem.json sub-001/ses-01/eeg/sub-001_ses-01_task-Rest_events.json;  $R sub-001/ses-01/eeg/sub-001_ses-01_task-Rest_events.tsv | head -40
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R="uv run --no-project --with requests python cat.py"
$R code/Step4_Prep_For_Classification.m code/Step5_Classify.m code/CLASSIFY.m code/Step8_Classify_WithDecrements.m code/CLASSIFY_DECREMENT.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R="uv run --no-project --with requests python cat.py"
$R code/Step7_PCA_and_Laplace_During_Revisions.m
```

```
===== code/Step2_Get_Random_Effects_ERPs.m
%%
clear all; clc
addpath('Y:\EEG_Data\PDDys\EEG\ODDBALL\');
addpath(genpath('Y:\Programs\eeglab12_0_2_1b'));
savedir='Y:\EEG_Data\PDDys\EEG\ODDBALL\Processed Data\';
datalocation='Y:\EEG_Data\PDDys\EEG\ODDBALL\Processed Data\';   % Data are here
cd(datalocation);

PDsx=[804 805 806 807 808 809 810 811 813 814 815 816 817 818 819 820 821 822 823 824 825 826 827 828 829];
CTLsx=[890 891 892 893 895 896 897 898 899 900 901 902 903 904 905 906 907 909 910 911 912 913 914 8060 8070];

ENDER='_FCz.mat';                  
chani=36; % FCz

for subj=[PDsx,CTLsx]
    for session=1:2
        if (subj>850 && session==1) || subj<850  % If not ctl, do session 2
            if  1 % ~(exist([num2str(subj),'_',num2str(session),'_PDDys_ODDBALL_ALLTFs.mat'])==2);
                disp(['Oddball ERPs --- Subno: ',num2str(subj),'      Session: ',num2str(session)]); disp(' ');
[... 558 more lines not kept]
```

```
===== code/Step4_Prep_For_Classification.m
%%
clear all; clc
basepath='Y:\EEG_Data\PDDys\EEG\ODDBALL\';
datalocation=([basepath,'Processed Data\']);   % Data are here
cd(datalocation);

% Matrix for medication randomization (ON=on meds);
load([basepath,'ONOFF_4Oddball.mat']);

% Subject list - each with their matched control - and PD demographics
[data,hdr]=xlsread([basepath,'IMPORT_ME']);

PDsx=data(:,1);
CTLsx=data(:,4);

for subj=1:length(PDsx)
    for sessioni=1:3
        if sessioni==1 % PD ON
            temp=ONOFF_4Oddball(find(ONOFF_4Oddball(:,1)==PDsx(subj)),:);
[... 607 more lines not kept]
```

```
===== code/Step7_PCA_and_Laplace_During_Revisions.m
%%
clear all; clc
startup
datalocation='Y:\EEG_Data\PDDys\EEG\ODDBALL\';   % Data are here
cd(datalocation);
savedir=[datalocation,'Processed Data\'];

load('BV_Chanlocs_60.mat');
load('ONOFF_4Oddball.mat');
ONOFF=ONOFF_4Oddball;
BigN=size(ONOFF,1)./2;

% Subject list - each with their matched control - and PD demographics
[data,hdr]=xlsread([datalocation,'IMPORT_ME']);

% ###################
ENDER='_FCz.mat';
% ###################

[... 415 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R="uv run --no-project --with requests python cat.py"
$R code/Step3_Plot_TF_n_ERPs.m | grep -v '^ *$' | cut -c1-200 | head -330; cat > x.py <<'E'
import requests,json,os,io,pandas as pd,scipy.io as sio
F={f['filename']:f for f in json.load(open('files.json'))}
pd.set_option('display.width',300,'display.max_columns',50,'display.max_rows',100)
for n in ['code/IMPORT_ME.xlsx','code/PDDys_4BIDS.xlsx']:
  for k,d in pd.read_excel(io.BytesIO(requests.get(F[n]['urls'][0]).content),sheet_name=None,header=None).items(): print(n,k,d.shape);print(d.to_string())
for n in ['code/ONOFF_4Oddball.mat','code/BV_Chanlocs_60.mat']:
  m=sio.loadmat(io.BytesIO(requests.get(F[n]['urls'][0]).content),squeeze_me=True);print(n,m)
E
uv run --no-project --with requests,pandas,openpyxl,scipy python x.py
```

```
<persisted-output>
Output too large (46.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2f3096d-ecbe-4d68-98f4-a6b9815ef2b4/tool-results/bzwtvbu1z.txt

Preview (first 2KB):
===== code/Step3_Plot_TF_n_ERPs.m
%%
clear all; clc
startup
datalocation='Y:\EEG_Data\PDDys\EEG\ODDBALL\';   % Data are here
cd(datalocation);
savedir=[datalocation,'Processed Data\'];

load('BV_Chanlocs_60.mat');
load('ONOFF_4Oddball.mat');
ONOFF=ONOFF_4Oddball;
BigN=size(ONOFF,1)./2;

% Subject list - each with their matched control - and PD demographics
[data,hdr]=xlsread([datalocation,'IMPORT_ME']);

[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2f3096d-ecbe-4d68-98f4-a6b9815ef2b4/tool-results/bzwtvbu1z.txt; n=$(grep -n 'code/IMPORT_ME.xlsx' $f | head -1 | cut -d: -f1); echo $n; tail -n +$n $f | tr -s ' ' | head -c 26000
```

```
338
code/IMPORT_ME.xlsx Sheet1 (26, 16)
 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
0 PD_ID PD_Sex PD_Age CTL_ID CTL_Sex CTL_Age ON Blinks OFF Blinks LED mg Yrs Dx BDI MMSE NAART UPDRS ON UPDRS OFF UPDRS DIFF
1 804 2 75 906 2 77 2 6 600 6 13 29 42 18 10 8
2 805 2 79 903 2 83 4 3 250 2 3 28 37 32 21 11
3 806 1 79 8060 1 83 2 0 520 5 4 28 52 14 26 -12
4 807 1 72 893 1 64 18 11 550 9 1 30 54 13 23 -10
5 808 2 68 909 2 64 1 8 1150 10 10 28 46 5 12 -7
6 809 2 71 911 2 73 18 23 400 7 9 30 41 35 32 3
7 810 2 68 895 2 69 17 14 300 3 11 30 54 34 32 2
8 811 2 68 913 2 69 8 6 200 2 5 29 47 34 31 3
9 813 2 83 900 2 84 0 1 600 3 9 29 44 34 38 -4
10 814 2 61 896 2 58 17 4 1500 3 11 27 43 34 41 -7
11 815 2 55 899 2 52 12 17 500 7 13 29 16 33 29 4
12 816 1 49 914 1 48 18 22 400 3 12 28 28 18 22 -4
13 817 2 71 910 2 75 51 56 640 3 0 29 55 14 23 -9
14 818 1 74 890 1 66 18 22 600 3 5 27 54 22 12 10
15 819 2 76 891 2 80 7 5 600 6 5 30 53 32 33 -1
16 820 2 72 912 2 75 1 0 700 6 6 29 44 12 27 -15
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv run --no-project --with requests python cat.py code/Step3_Plot_TF_n_ERPs.m | grep -v '^ *$' | cut -c1-170 | grep -nE 'corr|years|data\(|1Hz|ENDER|ttest|P3a|site=|SITES|outl|Run_Thresh|32[0-9]|37[0-9]|FILT|load' | head -150
```

```
9:load('BV_Chanlocs_60.mat');
10:load('ONOFF_4Oddball.mat');
18:ENDER='_FCz.mat';
23:    disp([num2str(ONOFF(mi,1)),'_',num2str(ONOFF(mi,2)),'_PD_ODDBALL_',ENDER]);
24:    load([savedir,num2str(ONOFF(mi,1)),'_',num2str(ONOFF(mi,2)),'_PD_ODDBALL_',ENDER]);
58:    disp([num2str(CTLi),'_1_PD_ODDBALL_',ENDER]);
59:    load([savedir,num2str(CTLi),'_1_PD_ODDBALL_',ENDER]);
79:site=2;    % 36
92:plot([325 325],[2.5 3.5],'m'); plot([375 375],[2.5 3.5],'m');
97:site=45; % POz
111:topo1=find(tx2disp==324);
112:topo2=find(tx2disp==374);
125:SITES=[36;36;36];  % FCz for Novelty, POz for Target, FCz for Standard
132:    site=SITES(condi,:);
136:            if     groupi==1, TEMP1=ON.Std;  TEMP2=CTL.Std; ttesttype='between';
137:            elseif groupi==2, TEMP1=OFF.Std; TEMP2=ON.Std;  ttesttype='within';
138:            elseif groupi==3, TEMP1=CTL.Std; TEMP2=OFF.Std; ttesttype='between';
141:            if     groupi==1, TEMP1=ON.Target;  TEMP2=CTL.Target; ttesttype='between';
142:            elseif groupi==2, TEMP1=OFF.Target; TEMP2=ON.Target;  ttesttype='within';
143:            elseif groupi==3, TEMP1=CTL.Target; TEMP2=OFF.Target; ttesttype='between';
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv run --no-project --with requests python cat.py stimuli/Rest_With_3AOB.m code/Step6_Plot_Classify_Outputs.m| grep -v '^ *$' | head -260
```

**Agent calls Bash**

```bash
sed -n 1,80p entries/fouke-2025/omr.py; python3 tools/entry.py --help; ls schemas; date -u
```

```
===== stimuli/Rest_With_3AOB.m
%%  Resting EEG for Brain Vision with 3 sounds: JFC 4/24/15

% 1 min eyes close
% 1 min eyes open (can get blinks...)

clear all;
close all;

% *************************************  Initialize EEG triggers
ioObject = io64;
LTP1address = hex2dec('C050');
status = io64(ioObject);
io64(ioObject,LTP1address,0); 
% *************************************

InitializePsychSound(1);

% set the random seed
RandStream.setGlobalStream(RandStream('mt19937ar','seed',sum(100*clock)));
[... 241 more lines not kept]
```

```
"""Loading and measures for the freely swimming optomotor data of dandiset 001453.

Fouke, He, Loring & Naumann (2025), Current Biology, doi:10.1016/j.cub.2025.04.027.

Each NWB file holds one fish: x and y position (pixels), heading (`f0_theta`, radians), its
change per frame (`f0_vtheta`; the file says radians/s, the data show radians per frame),
velocity estimates, and per frame the stimulus code and trial number (`stim_index`). Files are
streamed from the archive at the pinned version; nothing is written to disk.

Where the parameters come from:

- Trial processing follows the paper's analysis notebook, Fig1-S1.ipynb, in
  https://gitlab.oit.duke.edu/ean26/danionella_omr_neuralcircuits2025 at commit
  33a5c297ff4ab6ff49f6bdd96139e9fdd867025c (the Methods give none of these): Savitzky-Golay
  smoothing of positions (21 frames, order 2); rejection of trials whose absolute cumulative
  heading change exceeds 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or
  whose mean speed exceeds 100 mm/s; measures from 3 s to 35 s after the first tracked frame;
  10 pixels per mm (the code divides pixels per second by 10 to give mm/s); per fish the median
  over trials. The 3 s stationary phase and the 32 s of motion are in the Methods.
- The names of the stimulus codes combine the protocol file sevenrep_twentyonestim.hdf of the
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/src; cd $TMPDIR/src
b=https://raw.githubusercontent.com/sccn/eeglab/2021.0/functions
for f in popfunc/pop_rejchan.m sigprocfunc/eegfilt.m sigprocfunc/eegfiltfft.m popfunc/pop_resample.m sigprocfunc/rejkurt.m popfunc/eeg_interp.m sigprocfunc/kurt.m popfunc/pop_runica.m popfunc/pop_epoch.m sigprocfunc/runica.m; do curl -sfL -o $(basename $f) $b/$f && echo ok $f || echo FAIL $f; done
for f in channel_properties epoch_properties hurst_exponent min_z; do for p in "https://raw.githubusercontent.com/hanwang-neuro/faster/master/$f.m" "https://raw.githubusercontent.com/jadesjardins/FASTER/master/$f.m" "https://raw.githubusercontent.com/nolanhu/FASTER/master/$f.m"; do curl -sfL -o $f.m $p && echo ok $p && break; done; done; ls -la
sed -n 60,400p pop_rejchan.m | grep -v '^%' | head -220
```

**Agent calls Bash**

```bash
curl -s "https://api.github.com/search/repositories?q=FASTER+eeglab+plugin" | grep full_name; curl -s "https://api.github.com/search/code?q=channel_properties+hurst" | head -5; curl -sI https://sourceforge.net/projects/faster/files/ | head -3; curl -sI "https://sourceforge.net/projects/faster/files/latest/download" | head -8; curl -s "https://sccn.ucsd.edu/eeglab/plugin_uploader/plugin_list_all.php" | grep -i faster | head
```

```
FAIL popfunc/pop_rejchan.m
FAIL sigprocfunc/eegfilt.m
FAIL sigprocfunc/eegfiltfft.m
FAIL popfunc/pop_resample.m
FAIL sigprocfunc/rejkurt.m
FAIL popfunc/eeg_interp.m
FAIL sigprocfunc/kurt.m
FAIL popfunc/pop_runica.m
FAIL popfunc/pop_epoch.m
FAIL sigprocfunc/runica.m
total 8
drwxr-xr-x 2 runner runner 4096 Dec 31 10:56 .
drwx------ 8 runner runner 4096 Dec 31 10:56 ..
sed: can't read pop_rejchan.m: No such file or directory
Shell cwd was reset to
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/src; curl -s https://api.github.com/repos/sccn/eeglab/tags?per_page=100 | grep '"name"' | tr -d '\n' | head -c 2500; echo
mkdir -p faster && cd faster && curl -sL -o f.zip https://sccn.ucsd.edu/eeglab/plugins/FASTER1.2.4.zip && unzip -qo f.zip && find . -name '*prop*' -o -name '*hurst*' -o -name '*min_z*'
cd ..; for t in 14.0.0b 14.0.0 eeglab14_0_0b master develop eeglab2021.0; do curl -sfI https://raw.githubusercontent.com/sccn/eeglab/$t/functions/popfunc/pop_rejchan.m | head -1 | sed "s/^/$t /"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/src; b=https://raw.githubusercontent.com/sccn/eeglab/2020.0/functions
for f in popfunc/pop_rejchan.m sigprocfunc/eegfilt.m sigprocfunc/eegfiltfft.m popfunc/pop_resample.m sigprocfunc/rejkurt.m popfunc/eeg_interp.m popfunc/pop_runica.m sigprocfunc/runica.m miscfunc/kurt.m popfunc/pop_interp.m; do curl -sfL -o $(basename $f) $b/$f || echo FAIL $f; done
echo ---- rejchan; grep -vE '^ *%|^ *$' pop_rejchan.m | head -190; echo --- rejkurt; grep -vE '^ *%|^ *$' rejkurt.m; echo --- eegfiltfft; grep -vE '^ *%|^ *$' eegfiltfft.m; echo --- eegfilt; grep -vE '^ *%|^ *$' eegfilt.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/src; grep -vE '^ *%|^ *$' pop_resample.m | sed -n '/filter/,$p' | head -230; echo ---- FASTER; cd faster/FASTER1.2.4; for f in channel_properties epoch_properties hurst_exponent; do echo "--- $f"; grep -vE '^ *%|^ *$' $f.m; done; cd ../..; echo ---interp;  grep -vE '^ *%|^ *$' eeg_interp.m | head -230
```

**Agent calls Bash**

```bash
cd $TMPDIR/src;  grep -vE '^ *%|^ *$' pop_runica.m | grep -nE "extended|options|runica|rank|center" | head -60; grep -nE "DEFAULT_|extended *=" runica.m | head -50; date -u
```

```
FAIL miscfunc/kurt.m
---- rejchan
function [EEG, indelec, measure, com] = pop_rejchan( EEG, varargin);
com = '';
indelec = [];
measure = [];
if nargin < 1
   help pop_rejchan;
   return;
end;  
if nargin < 2
	% which set to save
	% -----------------
    cb_select = [ 'if get(gcbo, ''value'') == 3,' ...
                  '   set(findobj(gcbf, ''tag'', ''spec''), ''enable'', ''on'');' ...
                  'else,' ...
                  '   set(findobj(gcbf, ''tag'', ''spec''), ''enable'', ''off'');' ...
                  'end;' ];
    cb_norm = [ 'if get(gcbo, ''value''),' ...
                  '   set(findobj(gcbf, ''tag'', ''normlab''), ''string'', ''Z-score threshold [max] or [min max]'');' ...
[... 401 more lines not kept]
```

```
error('Anti-aliasing filter cutoff freqeuncy out of range.')
end
if length(EEG) > 1
    if nargin < 2
        [ EEG command ] = eeg_eval( 'pop_resample', EEG, 'warning', 'on', 'params', { freq } );
    else
        [ EEG command ] = eeg_eval( 'pop_resample', EEG, 'params', { freq } );
    end
    return;
end
[p,q] = rat(freq/EEG.srate, 1e-12); % used! AW
EEG.data = reshape(EEG.data, EEG.nbchan, EEG.pnts, EEG.trials);
oldpnts  = EEG.pnts;
if isfield(EEG, 'event') && isfield(EEG.event, 'type') && ischar(EEG.event(1).type)
    tmpevent = EEG.event;
    bounds = strmatch('boundary', { tmpevent.type });
    if ~isempty(bounds),
        disp('Data break detected and taken into account for resampling');
        bounds = [ tmpevent(bounds).latency ];
        bounds(bounds <= 0 | bounds > size(EEG.data,2)) = []; % Remove out of range boundaries
[... 500 more lines not kept]
```

```
1:function [ALLEEG, com] = pop_runica( ALLEEG, varargin )
4:    help pop_runica;
7:allalgs   = { 'runica' 'binica' 'jader' 'jadeop' 'jade_td_p' 'MatlabshibbsR' 'fastica' ...
19:defaultopts = [ '''extended'', 1' ] ;
52:               '     set(findobj(gcbf, ''tag'', ''params''), ''string'', ''''''extended'''', 1'');' ...
57:                     { 'style' 'text'       'string' 'Commandline options (See help messages)' } ...
99:                             'helpcom', 'pophelp(''pop_runica'')', ...
100:                             'title', 'Run ICA decomposition -- pop_runica()', 'userdata', { alllabels alltypes } );
102:    options = { 'icatype' allalgs{result{1}} 'dataset' [1:length(ALLEEG)] 'options' eval( [ '{' result{2} '}' ]) 'reorder' fastif(result{3}, 'on', 'off') };
104:        if ~isempty(str2num(result{4})), options = { options{:} 'chanind' str2num(result{4}) };
105:        else                             options = { options{:} 'chanind' parsetxt(result{4}) }; 
109:        options = { options{:} 'concatenate' fastif(result{5}, 'on', 'off') };
110:        options = { options{:} 'concatcond'  fastif(result{6}, 'on', 'off') };
114:        options = { 'icatype' varargin{1:end} };
116:        options = varargin;
119:[ g, addoptions ] = finputcheck( options, { 'icatype'        'string'  allalgs   'runica'; ...
121:                            'options'        'cell'    []        {};
126:                            'pop_runica', 'ignore');
128:if ~isempty(addoptions), g.options = { g.options{:} addoptions{:}}; end
136:    [ ALLEEG, com ] = eeg_eval( 'pop_runica', ALLEEG, 'warning', 'off', 'params', ...
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/src/faster/FASTER1.2.4/distancematrix.m 2>/dev/null || find $TMPDIR/src/faster -name 'distancematrix*' -exec cat {} \;
mkdir -p $TMPDIR/venv && cd $TMPDIR && uv venv -q --python 3.12 venv/e 2>&1 | tail -1; VIRTUAL_ENV=$TMPDIR/venv/e uv pip install -q numpy scipy pandas requests numba python-picard matplotlib openpyxl scikit-learn 2>&1 | tail -2
cat > w/survey.py <<'E'
import requests,json,os,io,hashlib,pandas as pd,numpy as np,scipy.io as sio
from concurrent.futures import ThreadPoolExecutor
F={f['filename']:f for f in json.load(open(os.environ['TMPDIR']+'/w/files.json'))}
S=requests.Session()
recs=sorted(n[:-8] for n in F if n.endswith('_eeg.set'))
print(len(recs))
def one(r):
    m=sio.loadmat(io.BytesIO(S.get(F[r+'_eeg.set']['urls'][0]).content),squeeze_me=True,struct_as_record=False)
    E=m['EEG'] if 'EEG' in m else None
    if E is None:
        class X: pass
        E=X(); E.__dict__.update(m)
    ev=E.event; lat=np.array([e.latency for e in ev],float); typ=[str(e.type) for e in ev]
    t=pd.read_csv(io.StringIO(S.get(F[r+'_events.tsv']['urls'][0]).text),sep='\t')
    js=S.get(F[r+'_eeg.json']['urls'][0]).json()
    ch=pd.read_csv(io.StringIO(S.get(F[r+'_channels.tsv']['urls'][0]).text),sep='\t')
    head=S.get(F[r+'_eeg.fdt']['urls'][0],headers={'Range':'bytes=8000000-8268000'}).content
    return dict(rec=r[:14],nb=E.nbchan,pnts=E.pnts,sr=E.srate,ref=str(E.ref),trials=E.trials,fdt=F[r+'_eeg.fdt']['size'],lat=lat,typ=typ,tsv=t,js=js,ch=list(ch.name),labs=[c.labels for c in E.chanlocs],h=hashlib.md5(head).hexdigest(),id=F[r+'_eeg.fdt']['id'],fields=list(E.__dict__.keys()),hist=str(getattr(E,'history',''))[:300])
with ThreadPoolExecutor(8) as ex: R=list(ex.map(one,recs))
import pickle;pickle.dump(R,open(os.environ['TMPDIR']+'/w/survey.pkl','wb'))
print(R[0]['fields'],R[0]['hist'],R[0]['labs'][60:],R[0]['ch']==R[0]['labs'])
print('dups',len(set(r['h'] for r in R)),len(set(r['id'] for r in R)))
for r in R:
    T=pd.Series(r['typ']).str.replace(' ','').value_counts()
    ty=np.array([x.replace(' ','') for x in r['typ']]); st=np.isin(ty,['S200','S201','S202'])
    l=r['lat'][st]; tt=ty[st]; g=np.diff(l)/500; b=np.where(g>4)[0]
    blocks=[ (tt[i:j]=='S200').sum() for i,j in zip([0,*(b+1)],[*(b+1),len(tt)])]
    tv=r['tsv'].value.str.replace(' ',''); same=len(tv)==len(ty) and (tv.values==ty).all() and np.abs(r['tsv'].onset.values-(r['lat']-1)/500).max()
    print(r['rec'],r['nb'],r['sr'],round(r['pnts']/500,1),r['fdt']==r['nb']*r['pnts']*4,r['js']['RecordingDuration'],r['js']['SubjectArtefactDescription'],r['ch']==r['labs'],{k:int(T.get(k,0)) for k in ['S200','S201','S202','S1','S2','S3','S4','boundary']},[k for k in T.index if k not in ['S200','S201','S202','S1','S2','S3','S4','boundary']],'tgt/block',blocks,'tail',round((r['pnts']-l[-1])/500,1),'gap',round(np.median(g[g<4]),2),same)
E
time venv/e/bin/python w/survey.py; date -u
```

```
function [distmatrixpol distmatrixxyz distmatrixproj] = distancematrix(EEG,eeg_chans)

% Copyright (C) 2010 Hugh Nolan, Robert Whelan and Richard Reilly, Trinity College Dublin,
% Ireland
% [removed: an e-mail address], [removed: an e-mail address]
%
% This program is free software; you can redistribute it and/or modify
% it under the terms of the GNU General Public License as published by
% the Free Software Foundation; either version 2 of the License, or
% (at your option) any later version.
%
% This program is distributed in the hope that it will be useful,
% but WITHOUT ANY WARRANTY; without even the implied warranty of
% MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
% GNU General Public License for more details.
%
% You should have received a copy of the GNU General Public License
% along with this program; if not, write to the Free Software
% Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA  02111-1307  USA

[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/cavanagh-2018; cat > entries/cavanagh-2018/oddball.py <<'E'
"""Loading, preprocessing and measures for the auditory oddball EEG of OpenNeuro ds003490.

Cavanagh et al. (2018), Clinical Neurophysiology, doi:10.1016/j.clinph.2017.11.023.

Each recording is an EEGLAB `.set` header with a `.fdt` file of float32 samples (67 channels at
500 Hz: 63 scalp sites, VEOG and three accelerometer axes). A recording is read into memory from
its versioned address in snapshot 1.1.0, reduced to what the claims need, and dropped. Nothing is
written to disk.

Where the methods come from. "Step1" to "Step8", "APPLE_PDDys", "Run_Thresh_1D/2D", "CLASSIFY" and
"laplacian_perrinX" are the paper's scripts, which are in the dataset's `code/` folder; letters A to
G and O1 to O9 are the shared methods and open details of claims/cavanagh-2018.yaml.

- Epochs, references, the four dropped sites, the order of the steps: Step1, APPLE_PDDys (B).
- `channel_flags`, `epoch_flags`, `hurst`: the measures of FASTER 1.2.4 (channel_properties.m,
  epoch_properties.m, hurst_exponent.m), which APPLE_PDDys calls. pop_rejchan is called with its
  defaults, which in EEGLAB are the raw kurtosis over all samples and a threshold of 400.
- `interpolate`: EEGLAB's eeg_interp.m, spherical splines (m = 4, 7 terms).
- `infomax`: Step1 calls runica without options, which is logistic infomax. The same objective
  is maximised here with Picard (ortho=False, extended=False, tanh), started from the identity
  after whitening to the data's rank, so that no random number is used. A substitution of the
  optimiser, not of the model.
- Blink components (O1): `veog` and `template` are the two rules in APPLE_PDDys. The components the
  authors picked by eye are numbered for their own decomposition and cannot be followed.
- Filters: eegfilt.m (least-squares low-pass of order 75, run forward and backward) and eegfiltfft.m
  (Fourier coefficients up to the cutoff set to zero), both over the joined epochs, as Step2 calls
  them. Component removal is a fixed mixing of the channels, so it commutes with the filters and
  the averages and is applied after them (`Rec.P`).
- Wavelets: width 4/(2 pi f) and 1 to 50 Hz (Methods); 3 to 10 cycles (Step2) as a variant.
- 100 Hz epochs: pop_resample.m's anti-aliasing filter (cutoff 0.9 and transition 0.2 of the new
  Nyquist frequency), epoch by epoch, then the 0.1 Hz high-pass (Step4).
"""

from __future__ import annotations

import io
import os
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numba
import numpy as np
import pandas as pd
import requests
import scipy.fft as sfft
from scipy import ndimage, signal, stats
from scipy.io import loadmat
from scipy.special import eval_legendre

DATASET, TAG = "ds003490", "1.1.0"
GRAPHQL = "https://openneuro.org/crn/graphql"
FS = 500
CODES = {"S200": "target", "S201": "standard", "S202": "novel"}
CONDS = ["standard", "target", "novel"]
DROPPED = ["FT9", "TP9", "TP10", "FT10"]       # Step1, channels 5, 10, 21, 27 of 64
SOUND_DELAY = {"standard": 450, "target": 450, "novel": 0}   # ms after the trigger (A)
T = np.arange(-500, 1501, 2)                   # ms, ERP window
T0 = np.arange(0, 1501, 2)                     # ms, tested window
FREQS = np.logspace(0, np.log10(50), 50)       # Methods: 1 to 50 Hz, 50 logarithmic steps
FREQS_CODE = np.logspace(.01, 1.7, 50)         # Step2
CLASS_T = np.arange(250, 1001, 10)             # ms, 76 samples at 100 Hz (G)
BLINK = ["veog", "template"]                   # the two readings of O1
PAPER = "cavanagh-2018"


def rng_for(claim, offset=0, second=0):
    """The claim's generator (docs/protocol.md): crc32 of "<paper>/<claim>", plus an offset."""
    return np.random.default_rng(zlib.crc32(f"{PAPER}/{claim}".encode()) + second + offset)


# ---------------------------------------------------------------- the archive

def snapshot_files():
    """{filename: {size, id, url}} of the pinned snapshot."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls directory } } }' % (DATASET, TAG))
    r = requests.post(GRAPHQL, json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
            for f in r.json()["data"]["snapshot"]["files"] if not f.get("directory")}


def fetch(url, tries=5):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=300)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(fetch(files[name]["url"])), sep="\t", dtype=str,
                       keep_default_na=False)


def read_header(files, stem):
    """Header of one recording: channel names, positions and events (from the .set file)."""
    m = loadmat(io.BytesIO(fetch(files[stem + "_eeg.set"]["url"])), squeeze_me=True,
                struct_as_record=False)
    g = (lambda k: getattr(m["EEG"], k)) if "EEG" in m else m.__getitem__
    ev = g("event")
    return dict(n_ch=int(g("nbchan")), n=int(g("pnts")), fs=float(g("srate")),
                names=[c.labels for c in g("chanlocs")],
                types=np.array([str(e.type).replace(" ", "") for e in ev]),
                latency=np.array([float(e.latency) for e in ev]))


def channel_positions(files):
    """The 60 analysed sites, as the paper's own table code/BV_Chanlocs_60.mat lists them."""
    c = loadmat(io.BytesIO(fetch(files["code/BV_Chanlocs_60.mat"]["url"])), squeeze_me=True,
                struct_as_record=False)["BV_Chanlocs_60"]
    return dict(names=[x.labels for x in c], xyz=np.array([[x.X, x.Y, x.Z] for x in c], float),
                theta=np.array([x.theta for x in c], float),
                radius=np.array([x.radius for x in c], float))


# ---------------------------------------------------------------- artifacts (APPLE_PDDys, FASTER)

def hurst(x):
    """hurst_exponent.m: slope of log(bin * SD) on log(bin) as adjacent samples are averaged."""
    xs, ys, b = [], [], 1
    while x.size > 4:
        xs.append(b)
        ys.append(b * x.std(ddof=1))
        n = x.size // 2
        x = (x[:2 * n:2] + x[1:2 * n:2]) * .5
        b *= 2
    if min(ys) <= 0:
        return np.nan
    return np.polyfit(np.log(xs), np.log(ys), 1)[0]


def _z(m):
    """min_z_JFC: z over rows, not-a-number set to zero."""
    m = m - m.mean(0)
    with np.errstate(all="ignore"):
        return np.nan_to_num(m / m.std(0, ddof=1), nan=0., posinf=0., neginf=0.)


def channel_flags(x, pos, ref):
    """Channels flagged by pop_rejchan (kurtosis > 400) or FASTER (variance, Hurst, |z| > 3)."""
    th, r = np.deg2rad(pos["theta"]), pos["radius"]
    d = np.sqrt(np.maximum(r**2 + r[ref]**2 - 2 * r * r[ref] * np.cos(th - th[ref]), 0))
    v = x.var(1, ddof=1)
    v = v - np.polyval(np.polyfit(d, v, 2), d)      # corrected for distance from the reference
    h = np.array([hurst(c) for c in x])
    h = np.where(np.isnan(h), np.nanmean(h), h)
    faster = (np.abs(_z(np.c_[v, h])) > 3).any(1)
    c = x - x.mean(1, keepdims=True)
    with np.errstate(all="ignore"):
        k = (c**4).mean(1) / (c**2).mean(1)**2
    return faster | (np.nan_to_num(k) > 400)


def epoch_flags(e):
    """FASTER's epoch deviation, variance and amplitude range, |z| > 3. e: channel x time x epoch."""
    dev = np.abs(e.mean(1) - e.mean((1, 2))[:, None]).mean(0)
    p = np.c_[dev, e.var(1, ddof=1).mean(0), np.ptp(e, axis=1).mean(0)]
    return (np.abs(_z(p)) > 3).any(1)


def _legendre_sum(cosines, m, terms, power=None):
    n = np.arange(1, terms + 1)
    return sum((2 * k + 1) / (k * (k + 1.))**m * eval_legendre(k, cosines) for k in n) / (4 * np.pi)


def interpolate(x, bad, xyz):
    """eeg_interp.m, spherical: replace the bad rows of x by a spline through the others."""
    u = xyz / np.linalg.norm(xyz, axis=1, keepdims=True)
    # eeg_interp takes 1 minus the chord length, where Perrin et al. have the cosine
    ei = lambda a, b: np.clip(1 - np.linalg.norm(a[:, None] - b[None], axis=2), -1, 1)
    good = ~bad
    g = _legendre_sum(ei(u[good], u[good]), 4, 7)
    gb = _legendre_sum(ei(u[bad], u[good]), 4, 7)
    ng = good.sum()
    pinv = np.linalg.pinv(np.vstack([g, np.ones(ng)]))[:, :ng]
    centre = np.eye(ng) - 1. / ng
    w = gb @ pinv @ centre + 1. / ng
    x = x.copy()
    x[bad] = w @ x[good]
    return x


def infomax(x):
    """Unmixing W and mixing A (channel space) of logistic infomax ICA at the data's rank."""
    from picard import picard
    x = x - x.mean(1, keepdims=True)
    s, u = np.linalg.eigh(x @ x.T / x.shape[1])
    keep = s > s.max() * 1e-9
    k = u[:, keep] / np.sqrt(s[keep])
    n = int(keep.sum())
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        _, w, _, it = picard(k.T @ x, fun="tanh", ortho=False, extended=False, whiten=False,
                             centering=False, w_init=np.eye(n), max_iter=200, tol=1e-4,
                             return_n_iter=True)
    return w @ k.T, (u[:, keep] * np.sqrt(s[keep])) @ np.linalg.inv(w), it


def blink_components(w, a, x, veog, xyz):
    """The two rules of APPLE_PDDys: correlation with the VEOG, or with a frontopolar template."""
    s = w @ x
    r = np.abs(np.corrcoef(np.vstack([s, veog]))[-1, :-1])
    by_veog = np.abs(stats.zscore(r, ddof=1)) > 3
    if not by_veog.any():
        by_veog[np.argmax(r)] = True
    front = np.flatnonzero(np.isclose(xyz[:, 0], xyz[:, 0].max()))
    d2 = ((xyz[:, None] - xyz[front][None])**2).sum(2)
    tpl = np.exp(-d2 / (2 * 30.**2)).mean(1)
    c = np.array([np.corrcoef(a[:, i], tpl)[0, 1] for i in range(a.shape[1])])
    by_tpl = np.abs(stats.zscore(c, ddof=1)) > 3
    if not by_tpl.any():
        by_tpl[np.argmax(np.abs(c))] = True
    return {"veog": np.flatnonzero(by_veog), "template": np.flatnonzero(by_tpl)}, r


# ---------------------------------------------------------------- filters

def _firls_even(order, bands, desired):
    """Least-squares low-pass with an odd order (even length), as MATLAB's firls designs it."""
    n = (order + 1) // 2
    w = np.concatenate([np.linspace(lo, hi, 6000) for lo, hi in bands])
    dw = np.concatenate([np.full(6000, np.sqrt(hi - lo)) for lo, hi in bands])
    d = np.concatenate([np.full(6000, v) for v in desired])
    basis = 2 * np.cos(np.pi * w[:, None] * (np.arange(n) + .5))
    h = np.linalg.lstsq(basis * dw[:, None], d * dw, rcond=None)[0]
    return np.concatenate([h[::-1], h])


LOWPASS_20 = _firls_even(75, [(0, 20 / 250), (20 * 1.15 / 250, 1)], [1, 0])


def lowpass(x):
    """eegfilt(x, 500, [], 20): forward and backward."""
    return signal.filtfilt(LOWPASS_20, 1., x, axis=1, padlen=225)


def highpass(x, fs, cut):
    """eegfiltfft(x, fs, cut, []): Fourier coefficients up to the one nearest the cutoff are zeroed."""
    n = x.shape[1]
    f = sfft.rfft(x, axis=1)
    f[:, :int(np.argmin(np.abs(np.arange(n) * fs / n - cut))) + 1] = 0
    f[:, int(np.ceil(n / 2)) - 1:] = 0
    return sfft.irfft(f, n=n, axis=1)


def _resample_filter():
    fc, df = .9 / 5, .2 / 5
    m = int(np.ceil((-20 * np.log10(.002) - 7.95) / (2.285 * np.pi * df) / 2) * 2)
    k = np.arange(-m // 2, m // 2 + 1)
    b = fc * np.sinc(fc * k) * np.kaiser(m + 1, 5)
    return b / b.sum()


RESAMPLE = _resample_filter()


def to_100hz(e):
    """pop_resample(EEG, 100): each epoch padded with its end values, filtered, every fifth sample."""
    half = len(RESAMPLE) // 2
    p = np.concatenate([np.repeat(e[:, :1], half, 1), e, np.repeat(e[:, -1:], half, 1)], 1)
    return signal.oaconvolve(p, RESAMPLE[None, :, None], mode="valid", axes=1)[:, ::5]


# ---------------------------------------------------------------- one recording

def tertiles(n, how=round):
    """First, middle and last third of n trials in order of time (Step2; D)."""
    k = int(np.floor(n / 3 + .5)) if how is round else n // 3
    return [np.arange(0, k), np.arange(k, 2 * k), np.arange(2 * k, n)]


def itpc(x, sel, n_t, freqs, sigma):
    """Phase consistency from 0 to 1500 ms after novel sounds, for each list of epochs in sel."""
    n = x.size
    t = np.arange(-1000, 1001) / FS
    nfft = sfft.next_fast_len(n + t.size - 1)
    fx = sfft.fft(x, nfft)
    out = np.empty((len(sel), len(freqs), T0.size), np.float32)
    lo = (0 + 2000) // 2
    for i, (f, s) in enumerate(zip(freqs, sigma)):
        c = sfft.ifft(fx * sfft.fft(np.exp(2j * np.pi * f * t - t**2 / (2 * s**2)), nfft))
        c = c[1000:1000 + n].reshape(-1, n_t)[:, lo:lo + T0.size]
        c /= np.abs(c)
        for j, k in enumerate(sel):
            out[j, i] = np.abs(c[k].mean(0))
    return out


def process(files, stem, pos, want_raw=False):
    """Everything the claims need from one recording."""
    h = read_header(files, stem)
    raw = np.frombuffer(fetch(files[stem + "_eeg.fdt"]["url"]), "<f4").reshape(h["n"], h["n_ch"])
    names = h["names"]
    is_stim = np.isin(h["types"], list(CODES))
    onset = np.round(h["latency"][is_stim]).astype(int) - 1
    cond = np.array([CODES[c] for c in h["types"][is_stim]])
    inside = (onset >= 1000) & (onset + 1000 <= h["n"])
    n_all = {c: int((cond == c).sum()) for c in CONDS}
    order = np.flatnonzero(inside)                       # position of each epoch in the session
    onset, cond = onset[inside], cond[inside]
    idx = (onset[:, None] + np.arange(-1000, 1000)).ravel()
    n_t, n_e = 2000, onset.size

    scalp = raw[idx, :63].T.astype(np.float64)
    veog = raw[idx, names.index("VEOG")].astype(np.float64)
    raw_sd = float(np.median(scalp.std(1)))
    raw_range = (float(np.percentile(scalp, .1)), float(np.percentile(scalp, 99.9)))
    del raw
    keep = [names.index(c) for c in pos["names"][:-1]]
    x = np.vstack([scalp[keep], np.zeros(scalp.shape[1])])   # CPz, the recording reference, is zero
    x -= scalp.sum(0) / 64                                   # average of the 64 sites
    del scalp
    x -= x.mean(0)                                           # and again of the 60 kept
    x = x.reshape(60, n_e, n_t)
    x -= x.mean(2, keepdims=True)
    x = x.reshape(60, -1)
    fcz = pos["names"].index("FCz")
    x -= x[fcz].copy()                                       # referred to FCz for FASTER
    bad = channel_flags(x, pos, fcz)
    if bad.any():
        x = interpolate(x, bad, pos["xyz"])
    x -= x.mean(0)
    e = x.reshape(60, n_e, n_t)
    rej = epoch_flags(e.transpose(0, 2, 1))
    e = e[:, ~rej].copy()
    veog = veog.reshape(n_e, n_t)[~rej].ravel()
    cond, order = cond[~rej], order[~rej]
    n_e = cond.size
    x = e.reshape(60, -1)
    del e

    w, a, n_iter = infomax(x)
    comps, r = blink_components(w, a, x, veog, pos["xyz"])
    P = {k: np.eye(60) - a[:, c] @ w[c] for k, c in comps.items()}

    where = {c: np.flatnonzero(cond == c) for c in CONDS}
    out = dict(stem=stem, bad=[pos["names"][i] for i in np.flatnonzero(bad)], n_all=n_all,
               n_epochs=int(rej.size), n_rejected=int(rej.sum()), rank=w.shape[0], n_iter=n_iter,
               n_removed={k: len(c) for k, c in comps.items()}, top_veog_r=float(r.max()),
               same_components=set(comps["veog"]) == set(comps["template"]),
               n={c: len(k) for c, k in where.items()},
               order={c: order[k] for c, k in where.items()},
               P={k: p.astype(np.float32) for k, p in P.items()},
               raw_sd=raw_sd, raw_range=raw_range)

    # ERPs: channel x time, average-referenced, before component removal
    low = lowpass(x)
    sets = {(c, "all"): k for c, k in where.items()}
    for c, k in where.items():
        for j, part in enumerate(tertiles(k.size)):
            sets[c, j] = k[part]
    erp = {}
    for cut in (.1, 1.):
        y = highpass(low, FS, cut).reshape(60, n_e, n_t)
        for (c, part), k in sets.items():
            if cut == 1. and (c, part) != ("novel", "all"):
                continue
            z = (2000 + SOUND_DELAY[c]) // 2                 # sample of the sound
            m = y[:, k, z - 250:z + 751].mean(1)             # -500 to 1500 ms
            m -= m[:, 150:251].mean(1, keepdims=True)        # -200 to 0 ms
            erp[c, part, cut] = m.astype(np.float32)
    out["erp"] = erp
    del low, y

    # phase consistency at FCz, novel trials: all, first, middle and last third
    sel = [where["novel"]] + [sets["novel", j] for j in range(3)]
    s_paper = 4 / (2 * np.pi * FREQS)
    s_code = np.logspace(np.log10(3), 1, 50) / (2 * np.pi * FREQS_CODE)
    out["itpc"] = {}
    for k, p in P.items():
        f = p[fcz] @ x
        out["itpc"][k, "paper"] = itpc(f, sel, n_t, FREQS, s_paper)
        out["itpc"][k, "code"] = itpc(f, sel, n_t, FREQS_CODE, s_code)

    # 100 Hz epochs, 250 to 1000 ms, before component removal: trial x channel x time
    y = to_100hz(x.reshape(60, n_e, n_t).transpose(0, 2, 1)).transpose(0, 2, 1)
    y = highpass(y.reshape(60, -1), 100, .1).reshape(60, n_e, -1)
    out["trials"] = {}
    for c, k in where.items():
        z = (2000 + SOUND_DELAY[c]) // 10
        s = y[:, k] - y[:, k, z - 20:z + 1].mean(2, keepdims=True)
        out["trials"][c] = s[:, :, z + 25:z + 101].transpose(1, 0, 2).astype(np.float32)
    if want_raw:
        out["debug"] = dict(x=x, w=w, a=a, comps=comps, veog=veog)
    return out


def _job(args):
    return process(*args)


def process_all(files, stems, pos, workers=4):
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_job, [(files, s, pos) for s in stems]))
E
cat > $TMPDIR/w/t1.py <<'E'
import sys,time,resource;sys.path.insert(0,'entries/cavanagh-2018')
import oddball as o,numpy as np
f=o.snapshot_files();pos=o.channel_positions(f)
t=time.time();h=o.read_header(f,'sub-001/ses-01/eeg/sub-001_ses-01_task-Rest');print('hdr',time.time()-t)
import cProfile,pstats
p=cProfile.Profile();p.enable();t=time.time()
r=o.process(f,'sub-001/ses-01/eeg/sub-001_ses-01_task-Rest',pos,True);print('all',time.time()-t);p.disable()
pstats.Stats(p).sort_stats('cumtime').print_stats(22)
print({k:v for k,v in r.items() if k not in('P','erp','itpc','trials','debug','order')},r['debug']['comps'])
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
i=pos['names'].index('FCz')
for c in o.CONDS:
  y=(r['P']['veog']@r['erp'][c,'all',.1])[i];print(c,np.round(y[::25],1))
E
time $TMPDIR/venv/e/bin/python $TMPDIR/w/t1.py
```

```
hdr 0.4704904556274414
all 34.876402616500854
         790644 function calls (786348 primitive calls) in 34.875 seconds

   Ordered by: cumulative time
   List reduced from 2487 to 22 due to restriction <22>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.178    0.178   34.876   34.876 entries/cavanagh-2018/oddball.py:297(process)
        1    0.090    0.090   27.919   27.919 entries/cavanagh-2018/oddball.py:190(infomax)
        1    0.060    0.060   27.347   27.347 /tmp/claude-1001/venv/e/lib/python3.12/site-packages/picard/solver.py:16(picard)
        1    9.098    9.098   27.257   27.257 /tmp/claude-1001/venv/e/lib/python3.12/site-packages/picard/_core_picard.py:13(core_picard)
       80    6.224    0.078   12.277    0.153 /tmp/claude-1001/venv/e/lib/python3.12/site-packages/picard/_core_picard.py:195(_line_search)
      130    0.016    0.000    6.049    0.047 /tmp/claude-1001/venv/e/lib/python3.12/site-packages/picard/_core_picard.py:180(_loss)
       81    5.850    0.072    5.850    0.072 /tmp/claude-1001/venv/e/lib/python3.12/site-packages/picard/densities.py:50(score_and_der)
     7410    5.570    0.001    5.570    0.001 /tmp/claude-1001/venv/e/lib/python3.12/site-packages/picard/densities.py:43(log_lik)
      413    0.001    0.000    2.255    0.005 /tmp/claude-1001/venv/e/lib/python3.12/site-packages/scipy/fft/_backend.py:19(__ua_function__)
      410    0.002    0.000    1.995    0.005 /tmp/claude-1001/venv/e/lib/python3.12/site-packages/scipy/fft/_basic_backend.py:27(_execute_1D)
        2    0.000    0.000    1.862    0.931 entries/cavanagh-2018/oddball.py:86(fetch)
        2    0.000    0.000    1.862    0.931 /tmp/claude-1001/venv/e/lib/python3.12/site-packages/requests/api.py:74(get)
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
VIRTUAL_ENV=$TMPDIR/venv/e uv pip install -q numexpr; cat > $TMPDIR/w/t2.py <<'E'
import sys,time;sys.path.insert(0,'entries/cavanagh-2018')
import oddball as o,numpy as np,warnings
warnings.simplefilter('ignore')
f=o.snapshot_files();pos=o.channel_positions(f)
real=o.infomax; S={}
class Stop(Exception):pass
def grab(x): S['x']=x.copy(); raise Stop
o.infomax=grab
try:o.process(f,sys.argv[1]+'_task-Rest',pos)
except Stop:pass
from picard import picard
x=S['x']-S['x'].mean(1,keepdims=True)
s,u=np.linalg.eigh(x@x.T/x.shape[1]);k=s>s.max()*1e-9;K=u[:,k]/np.sqrt(s[k])
y=K.T@x; Ws=[]
for dt,tol in ((np.float64,1e-4),(np.float32,1e-4),(np.float32,1e-3)):
    t=time.time();z=y.astype(dt)
    _,w,_,it=picard(z,fun='tanh',ortho=False,extended=False,whiten=False,centering=False,w_init=np.eye(len(z)).astype(dt),max_iter=200,tol=tol,return_n_iter=True)
    A=np.linalg.inv(w.astype(float)); Ws.append(w.astype(float)); G=np.abs(Ws[0]@A); G/=np.linalg.norm(G,axis=1,keepdims=True)
    print(sys.argv[1][-14:],dt.__name__,tol,it,w.dtype,round(time.time()-t,1),'min match',np.sort(G.max(1))[:3].round(5),'same order',(G.argmax(1)==np.arange(len(G))).all(),flush=True)
E
for s in sub-001/ses-01/eeg/sub-001_ses-01 sub-030/ses-01/eeg/sub-030_ses-01 sub-010/ses-02/eeg/sub-010_ses-02; do NUMEXPR_NUM_THREADS=1 $TMPDIR/venv/e/bin/python $TMPDIR/w/t2.py $s & done; wait; date -u
```

```
sub-001_ses-01 float64 0.0001 80 float64 75.5 min match [1. 1. 1.] same order True
sub-030_ses-01 float64 0.0001 53 float64 80.3 min match [1. 1. 1.] same order True
sub-010_ses-02 float64 0.0001 91 float64 128.6 min match [1. 1. 1.] same order True
sub-001_ses-01 float32 0.0001 81 float64 75.6 min match [0.99999 0.99999 0.99999] same order True
sub-030_ses-01 float32 0.0001 53 float64 78.5 min match [0.99997 0.99997 1.     ] same order True
sub-001_ses-01 float32 0.001 68 float64 65.6 min match [0.98404 0.98757 0.98866] same order True
sub-030_ses-01 float32 0.001 45 float64 66.2 min match [0.9993  0.99934 0.99957] same order True
sub-010_ses-02 float32 0.0001 94 float64 116.0 min match [0.56239 0.74378 0.81874] same order False
sub-010_ses-02 float32 0.001 60 float64 63.3 min match [0.53702 0.68288 0.78244] same order False
Thu Dec 31 11:05:44 UTC 2026
```

**Agent**

Running fits in parallel is memory-bound: 75–128 s each, against 27 s alone. I'll write a cache-blocked version of the same optimiser and check it against Picard.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ica.py <<'E'
@numba.njit(cache=False, fastmath=True)
def _pass(w, x, chunk=2048):
    """Mean log cosh, tanh(y) y' and tanh'(y) (y^2)' over all samples, a cache-sized block at a time."""
    n, t = x.shape
    g, h, loss = np.zeros((n, n)), np.zeros((n, n)), 0.
    for i in range(0, t, chunk):
        y = np.dot(w, x[:, i:min(i + chunk, t)].copy())
        p, d = np.empty_like(y), np.empty_like(y)
        for a in range(n):
            s = np.float32(0)
            for b in range(y.shape[1]):
                v = np.exp(np.float32(-2) * np.abs(y[a, b]))
                q = (np.float32(1) - v) / (np.float32(1) + v)
                p[a, b] = q if y[a, b] > 0 else -q
                d[a, b] = np.float32(1) - q * q
                s += np.abs(y[a, b]) + np.log1p(v)
            loss += s
        g += np.dot(p, y.T)
        y *= y
        h += np.dot(d, y.T)
    return loss / t, g / t, h / t


def _ica(x, tol=1e-4, max_iter=300, memory=7):
    """Picard (Ablin et al. 2018): L-BFGS on relative updates, preconditioned by the block Hessian."""
    n = x.shape[0]
    eye, w = np.eye(n), np.eye(n)
    f = lambda m: _pass(m.astype(np.float32), x)
    loss, g, h = f(w)
    obj, g = loss, g - eye
    mem, it = [], 0
    for it in range(1, max_iter + 1):
        if np.abs(g).max() < tol:
            break
        lam = .5 * (h + h.T - np.sqrt((h - h.T)**2 + 4))
        hr = h + np.where(lam < .01, .01 - lam, 0)
        solve = lambda m: (hr.T * m - m.T) / (hr * hr.T - 1)
        q, al = g.copy(), []
        for s, y, r in reversed(mem):
            al.append(r * (s * q).sum())
            q -= al[-1] * y
        z = solve(q)
        for (s, y, r), a_ in zip(mem, reversed(al)):
            z += s * (a_ - r * (y * z).sum())
        for direction in (-z, -g):
            step = 1.
            for _ in range(10):
                w2 = (eye + step * direction) @ w
                loss, g2, h2 = f(w2)
                obj2 = loss - np.linalg.slogdet(w2)[1]
                if obj2 < obj + 1e-7 * abs(obj):
                    break
                step /= 2
            else:
                mem = []
                continue
            break
        else:
            break
        g2 = g2 - eye
        s, y = step * direction, g2 - g
        if (s * y).sum() > 0:
            mem = (mem + [(s, y, 1 / (s * y).sum())])[-memory:]
        w, obj, g, h = w2, obj2, g2, h2
    return w, it, float(np.abs(g).max())
E
cat > $TMPDIR/w/t3.py <<'E'
import sys,time;sys.path.insert(0,'entries/cavanagh-2018')
import oddball as o,numpy as np,warnings,os,numba
warnings.simplefilter('ignore')
exec(open(os.environ['TMPDIR']+'/w/ica.py').read())
f=o.snapshot_files();pos=o.channel_positions(f); S={}
class Stop(Exception):pass
def grab(x): S['x']=x.copy(); raise Stop
def grab2(w,a,x,v,p): S['v']=v; raise Stop
o.infomax=grab
try:o.process(f,sys.argv[1]+'_task-Rest',pos)
except Stop:pass
o.infomax=lambda x:(0,0,0); bc=o.blink_components; o.blink_components=grab2
try:o.process(f,sys.argv[1]+'_task-Rest',pos)
except Stop:pass
x=S['x'];xc=x-x.mean(1,keepdims=True)
s,u=np.linalg.eigh(xc@xc.T/x.shape[1]);k=s>s.max()*1e-9;K=u[:,k]/np.sqrt(s[k]);D=u[:,k]*np.sqrt(s[k])
y=(K.T@xc).astype(np.float32); _pass(np.eye(len(y),dtype=np.float32),y[:,:5000]); P={}
for st in (1,2):
    t=time.time();w,it,g=_ica(np.ascontiguousarray(y[:,::st]));dt=time.time()-t
    W=w@K.T;A=D@np.linalg.inv(w);c,r=bc(W,A,x,S['v'],pos['xyz'])
    P[st]={q:np.eye(60)-A[:,v]@W[v] for q,v in c.items()}
    print(sys.argv[1][-14:],'stride',st,'it',it,'g',round(g,6),round(dt,1),'s',{q:len(v) for q,v in c.items()},'top r',np.sort(r)[-3:].round(3),flush=True)
C=xc@xc.T/x.shape[1]
for q in P[1]:
    d=P[1][q]-P[2][q];print('   ',sys.argv[1][-14:],q,'cleaned-signal difference / cleaned SD at Fz',round(float(np.sqrt((d@C@d.T)[1,1]/(P[1][q]@C@P[1][q].T)[1,1])),4))
E
date -u; for s in sub-001/ses-01/eeg/sub-001_ses-01 sub-030/ses-01/eeg/sub-030_ses-01 sub-010/ses-02/eeg/sub-010_ses-02; do timeout 200 $TMPDIR/venv/e/bin/python $TMPDIR/w/t3.py $s & done; wait; date -u
```

```
Thu Dec 31 11:06:13 UTC 2026
sub-001_ses-01 stride 1 it 78 g 9.3e-05 34.4 s {'veog': 2, 'template': 1} top r [0.07  0.088 0.109]
sub-030_ses-01 stride 1 it 57 g 5.9e-05 38.1 s {'veog': 1, 'template': 1} top r [0.049 0.093 0.194]
sub-010_ses-02 stride 1 it 68 g 4.9e-05 45.8 s {'veog': 1, 'template': 1} top r [0.056 0.069 0.437]
sub-001_ses-01 stride 2 it 70 g 8.4e-05 17.2 s {'veog': 2, 'template': 1} top r [0.068 0.095 0.107]
    sub-001_ses-01 veog cleaned-signal difference / cleaned SD at Fz 0.0354
    sub-001_ses-01 template cleaned-signal difference / cleaned SD at Fz 0.0161
sub-030_ses-01 stride 2 it 56 g 7.3e-05 17.7 s {'veog': 1, 'template': 1} top r [0.049 0.092 0.194]
    sub-030_ses-01 veog cleaned-signal difference / cleaned SD at Fz 0.0089
    sub-030_ses-01 template cleaned-signal difference / cleaned SD at Fz 0.0089
sub-010_ses-02 stride 2 it 91 g 8.5e-05 19.4 s {'veog': 1, 'template': 1} top r [0.055 0.069 0.437]
    sub-010_ses-02 veog cleaned-signal difference / cleaned SD at Fz 0.0575
    sub-010_ses-02 template cleaned-signal difference / cleaned SD at Fz 0.0575
Thu Dec 31 11:07:30 UTC 2026
```

**Agent calls Bash**

```bash
$TMPDIR/venv/e/bin/python - <<'E'
import os
p='entries/cavanagh-2018/oddball.py';s=open(p).read();ica=open(os.environ['TMPDIR']+'/w/ica.py').read()
a=s.index('def infomax(x):');b=s.index('def blink_components')
new=ica+'''

def infomax(x):
    """Unmixing W and mixing A (channel space) of logistic infomax ICA at the data's rank."""
    x = x - x.mean(1, keepdims=True)
    s, u = np.linalg.eigh(x @ x.T / x.shape[1])
    keep = s > s.max() * 1e-9
    k = u[:, keep] / np.sqrt(s[keep])
    y = np.ascontiguousarray((k.T @ x[:, ::2]).astype(np.float32))
    w, it, grad = _ica(y)
    return w @ k.T, (u[:, keep] * np.sqrt(s[keep])) @ np.linalg.inv(w), (it, grad)


'''
s=s[:a]+new+s[b:]
s=s.replace('''  is maximised here with Picard (ortho=False, extended=False, tanh), started from the identity
  after whitening to the data's rank, so that no random number is used. A substitution of the
  optimiser, not of the model.''','''  is maximised here with the Picard algorithm (Ablin, Cardoso and Gramfort 2018), written out in
  `_ica` so that it works a cache-sized block at a time. It starts from the identity after
  whitening to the data's rank, so no random number is used, and it is fitted to every second
  sample (250 Hz, above twice the recording's 100 Hz band). A substitution of the optimiser, not
  of the model.''')
open(p,'w').write(s)
E
cat > $TMPDIR/w/run.py <<'E'
import sys,time,pickle,os;sys.path.insert(0,'entries/cavanagh-2018')
import oddball as o,resource
f=o.snapshot_files();pos=o.channel_positions(f);k=int(sys.argv[1])
st=sorted(n[:-8] for n in f if n.endswith('_eeg.set'));D=os.environ['TMPDIR']+'/cache/';os.makedirs(D,exist_ok=True)
for s in st[k::4]:
    q=D+s[-28:-10].replace('/','_')+'.pkl'
    if os.path.exists(q):continue
    t=time.time();r=o.process(f,s,pos);pickle.dump(r,open(q,'wb'))
    print(s[-28:-10],round(time.time()-t),len(r['bad']),r['n_rejected'],r['n'],r['n_iter'],r['n_removed'],round(r['top_veog_r'],2),round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2),flush=True)
E
date -u; for k in 0 1 2 3; do timeout 1500 $TMPDIR/venv/e/bin/python $TMPDIR/w/run.py $k & done; wait; date -u; ls $TMPDIR/cache | wc -l; du -sh $TMPDIR/cache
```

```
Thu Dec 31 11:07:41 UTC 2026
eeg/sub-001_ses-01 37 2 3 {'standard': 133, 'target': 30, 'novel': 29} (70, 8.376502990725676e-05) {'veog': 2, 'template': 1} 0.11 1.73
eeg/sub-002_ses-02 39 2 8 {'standard': 129, 'target': 29, 'novel': 29} (106, 3.604357510327018e-05) {'veog': 1, 'template': 1} 0.03 1.69
eeg/sub-002_ses-01 43 1 7 {'standard': 134, 'target': 28, 'novel': 28} (99, 7.270764802624896e-05) {'veog': 1, 'template': 1} 0.04 1.71
eeg/sub-001_ses-02 44 2 6 {'standard': 133, 'target': 29, 'novel': 29} (106, 8.171504954401776e-05) {'veog': 1, 'template': 1} 0.2 1.72
eeg/sub-003_ses-01 33 3 3 {'standard': 135, 'target': 29, 'novel': 30} (94, 7.459439936374768e-05) {'veog': 1, 'template': 1} 0.63 1.75
eeg/sub-005_ses-01 43 4 6 {'standard': 135, 'target': 29, 'novel': 29} (86, 6.311114217338876e-05) {'veog': 1, 'template': 1} 0.44 1.75
eeg/sub-004_ses-02 44 5 3 {'standard': 132, 'target': 29, 'novel': 30} (124, 9.282967931945052e-05) {'veog': 1, 'template': 1} 0.09 1.73
eeg/sub-004_ses-01 44 2 7 {'standard': 132, 'target': 30, 'novel': 28} (98, 4.571404708053617e-05) {'veog': 1, 'template': 1} 0.14 1.72
eeg/sub-006_ses-01 47 2 9 {'standard': 133, 'target': 30, 'novel': 27} (89, 8.916079872534066e-05) {'veog': 1, 'template': 1} 0.08 1.75
eeg/sub-007_ses-02 49 1 3 {'standard': 134, 'target': 30, 'novel': 30} (93, 4.34501097374973e-05) {'veog': 1, 'template': 1} 0.57 1.76
eeg/sub-006_ses-02 49 2 7 {'standard': 133, 'target': 28, 'novel': 30} (140, 9.406476245499285e-05) {'veog': 1, 'template': 1} 0.33 1.74
eeg/sub-007_ses-01 62 1 9 {'standard': 130, 'target': 30, 'novel': 28} (163, 9.661475648270468e-05) {'veog': 1, 'template': 1} 0.02 1.73
eeg/sub-008_ses-01 36 2 0 {'standard': 137, 'target': 30, 'novel': 30} (94, 9.466072508512724e-05) {'veog': 1, 'template': 1} 0.14 1.78
eeg/sub-009_ses-01 16 1 1 {'standard': 43, 'target': 9, 'novel': 8} (129, 6.60380045574005e-05) {'veog': 2, 'template': 1} 0.44 1.73
eeg/sub-009_ses-02 46 3 6 {'standard': 133, 'target': 30, 'novel': 
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/cavanagh-2018/oddball_stats.py <<'E'
"""Tests, component analysis and classification for the entry on Cavanagh et al. (2018).

Methods and their sources (letters and O-numbers as in claims/cavanagh-2018.yaml):

- `perm1d`, `perm2d`: Run_Thresh_1D and Run_Thresh_2D (E). Paired tests shuffle all rows without
  keeping the pairs, as the code does (`scheme="code"`); flipping signs within pairs is the
  variant (`scheme="pairs"`).
- `laplacian`: laplacian_perrinX.m with order 10, m = 4 and smoothing 1e-6 (Step7).
- `temporal_pca`: Methods, EEG Recording and Preprocessing, paragraph 2, and Step7. Promax as MATLAB's
  rotatefactors: varimax on row-normalised loadings, fourth-power target, oblique Procrustes. The
  sign of a rotated factor is arbitrary; each is turned so that its largest loading is positive,
  the convention of MATLAB's pca.
- `features`, `leave_pair_out`, `reduce_features`: Step4, CLASSIFY, Step8, CLASSIFY_DECREMENT (G).
  The SVM is the standard dual with box constraint 1, solved by sequential minimal optimisation to
  a gradient gap of 1e-3, the default of fitcsvm.
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numba
import numpy as np
from scipy import ndimage, signal, stats
from scipy.special import eval_legendre

ALPHA = .05
BOX = np.ones((3, 3))


# ---------------------------------------------------------------- permutation tests (E)

def t_two(a, b):
    na, nb = len(a), len(b)
    v = (a.var(0, ddof=1) * (na - 1) + b.var(0, ddof=1) * (nb - 1)) / (na + nb - 2)
    return (a.mean(0) - b.mean(0)) / np.sqrt(v * (1 / na + 1 / nb)), na + nb - 2


def t_one(d):
    with np.errstate(all="ignore"):
        return np.nan_to_num(d.mean(0) / (d.std(0, ddof=1) / np.sqrt(len(d)))), len(d) - 1


@numba.njit
def _max_mass_1d(t, crit):
    out = np.zeros(t.shape[0])
    for i in range(t.shape[0]):
        run = 0.
        for v in t[i]:
            run = run + abs(v) if abs(v) >= crit else 0.
            if run > out[i]:
                out[i] = run
    return out


def _max_mass(t, crit, shape):
    if len(shape) == 1:
        return _max_mass_1d(t.astype(float), crit)
    out = np.zeros(len(t))
    for i, row in enumerate(np.abs(t)):
        lab, n = ndimage.label((row >= crit).reshape(shape), BOX)
        if n:
            out[i] = np.bincount(lab.ravel(), row)[1:].max()
    return out


def _null(a, b, kind, rng, n_perm, scheme, crit, shape, chunk):
    na, x = len(a), np.concatenate([a, b]).astype(np.float32)
    n, res = len(x), []
    total, total2 = x.sum(0), (x**2).sum(0)
    for lo in range(0, n_perm, chunk):
        m = min(chunk, n_perm - lo)
        if kind == "between":
            pick = np.zeros((m, n), np.float32)
            pick[np.arange(m)[:, None], np.argsort(rng.random((m, n)), 1)[:, :na]] = 1
            sa = pick @ x
            ma, mb = sa / na, (total - sa) / (n - na)
            v = (total2 - na * ma**2 - (n - na) * mb**2) / (n - 2)
            t = (ma - mb) / np.sqrt(v * (1 / na + 1 / (n - na)))
        else:
            if scheme == "code":             # rows shuffled over both sets, then paired in order
                p = np.argsort(rng.random((m, n)), 1)
                i, j = np.sort(p[:, :na], 1), np.sort(p[:, na:], 1)
                s = np.zeros((m, n), np.float32)
                s[np.arange(m)[:, None], i], s[np.arange(m)[:, None], j] = 1, -1
                mean = s @ x / na
                cross = np.stack([np.einsum("ij,ij->j", x[p_], x[q_]) for p_, q_ in zip(i, j)])
                ss = total2 - 2 * cross
            else:                            # signs flipped within pairs
                d = (a - b).astype(np.float32)
                mean = rng.choice(np.float32([-1, 1]), (m, na)) @ d / na
                ss = (d**2).sum(0)
            with np.errstate(all="ignore"):
                t = np.nan_to_num(mean / np.sqrt((ss - na * mean**2) / (na - 1) / na))
        res.append(_max_mass(t, crit, shape))
    return np.sort(np.concatenate(res))


def cluster_test(a, b, kind, rng, n_perm=5000, scheme="code"):
    """Clusters of a - b with p <= 0.05, their masses, and the 95th percentile of the null.

    a, b: people x time, or people x frequency x time. b=None tests a against zero."""
    b = np.zeros_like(a) if b is None else b
    shape = a.shape[1:]
    a, b = a.reshape(len(a), -1), b.reshape(len(b), -1)
    t, df = t_two(a, b) if kind == "between" else t_one(a - b)
    crit = stats.t.ppf(1 - ALPHA / 2, df)
    null = _null(a, b, kind, rng, n_perm, scheme, crit, shape, 500 if len(shape) == 1 else 50)
    thr = null[n_perm - 1 - int(n_perm * .05)]
    t = t.reshape(shape)
    lab, n = ndimage.label(np.abs(t) >= crit, BOX if len(shape) == 2 else None)
    out = []
    for k in range(1, n + 1):
        w = lab == k
        mass = float(np.abs(t[w]).sum())
        out.append(dict(where=w, mass=mass, sig=mass > thr, p=float((null >= mass).mean())))
    return dict(t=t, crit=crit, thr=float(thr), clusters=sorted(out, key=lambda c: -c["mass"]))


def spans(res, times, only_sig=True):
    """Text list of 1D clusters: start to end in ms, direction, mass."""
    out = []
    for c in res["clusters"]:
        if c["sig"] or not only_sig:
            k = np.flatnonzero(c["where"])
            out.append(f"{times[k[0]]}-{times[k[-1]]} ms {'+' if res['t'][k].sum() > 0 else '-'}")
    return ", ".join(out) or "none"


def has_cluster(res, times, sign, lo=0, hi=1500, only_sig=True):
    """Is there a (significant) cluster with this sign at some sample from lo to hi ms?"""
    r = (times >= lo) & (times <= hi)
    return any((c["sig"] or not only_sig) and (np.sign(res["t"][c["where"] & r]) == sign).any()
               for c in res["clusters"])


# ---------------------------------------------------------------- Laplacian, PCA

def laplacian(x, xyz, smoothing=1e-6, order=10, m=4):
    """laplacian_perrinX.m. x: ... x channel x time."""
    u = xyz / np.linalg.norm(xyz, axis=1).max()
    c = 1 - ((u[:, None] - u[None])**2).sum(2) / 2
    n = np.arange(1, order + 1)
    leg = np.stack([eval_legendre(k, c) for k in n])
    g = np.tensordot((2 * n + 1) / (n * (n + 1.))**m, leg, 1) / (4 * np.pi)
    h = np.tensordot((2 * n + 1) / (n * (n + 1.))**(m - 1), leg, 1) / (4 * np.pi)
    gi = np.linalg.inv(g + np.eye(len(g)) * smoothing)
    s = gi.sum(0)
    w = h @ (gi - np.outer(s, s) / s.sum())
    return np.einsum("ij,...jt->...it", w, x)


def _varimax(a, tol=1e-10, max_iter=2000):
    h = np.sqrt((a**2).sum(1, keepdims=True))
    b, r, last = a / h, np.eye(a.shape[1]), 0
    for _ in range(max_iter):
        l = b @ r
        u, s, v = np.linalg.svd(b.T @ (l**3 - l * (l**2).mean(0)))
        r = u @ v
        if s.sum() - last < tol * s.sum():
            break
        last = s.sum()
    return a @ r


def temporal_pca(rows, n_keep=7):
    """Scaled promax loadings (time x factor) of rows (observations x time), and explained variance."""
    x = signal.detrend(rows.astype(float), axis=1)
    x -= x.mean(1, keepdims=True)
    ev, vec = np.linalg.eigh(np.cov(x.T))
    ev, vec = ev[::-1], vec[:, ::-1][:, :n_keep]
    b = _varimax(vec)
    q = np.linalg.lstsq(b, b * np.abs(b)**3, rcond=None)[0]
    q = q * np.sqrt(np.diag(np.linalg.inv(q.T @ q)))
    load = b @ q
    load = load * np.sign(load[np.abs(load).argmax(0), np.arange(n_keep)])
    return load * x.std(0, ddof=1)[:, None], ev[:n_keep] / ev.sum(), x


# ---------------------------------------------------------------- classification (G)

@numba.njit
def _smo(k, y, alpha, c, tol, max_iter):
    """Dual of the linear SVM from a feasible start; alpha is updated in place. Returns the bias."""
    n = y.size
    g = np.empty(n)                       # y * (gradient): y_i - sum_j a_j y_j K_ij
    for i in range(n):
        s = 0.
        for j in range(n):
            if alpha[j] > 0:
                s += alpha[j] * y[j] * k[i, j]
        g[i] = y[i] - s
    up, lo = 0., 0.
    for _ in range(max_iter):
        up, lo, i = -np.inf, np.inf, -1
        for t in range(n):
            if (y[t] > 0 and alpha[t] < c) or (y[t] < 0 and alpha[t] > 0):
                if g[t] > up:
                    up, i = g[t], t
        best, j = -1., -1
        for t in range(n):
            if (y[t] > 0 and alpha[t] > 0) or (y[t] < 0 and alpha[t] < c):
                if g[t] < lo:
                    lo = g[t]
                d = up - g[t]
                if d > 0:
                    q = max(k[i, i] + k[t, t] - 2 * k[i, t], 1e-12)
                    if d * d / q > best:
                        best, j = d * d / q, t
        if up - lo < tol or j < 0:
            break
        step = (up - g[j]) / max(k[i, i] + k[j, j] - 2 * k[i, j], 1e-12)
        step = min(step, c - alpha[i] if y[i] > 0 else alpha[i])
        step = min(step, alpha[j] if y[j] > 0 else c - alpha[j])
        alpha[i] += y[i] * step
        alpha[j] -= y[j] * step
        for t in range(n):
            g[t] -= step * (k[t, i] - k[t, j])
    return (up + lo) / 2


@numba.njit
def _folds(z, mask):
    """Kernel of every fold over the kept features. z: fold x person x feature, held-out pair last."""
    f, n, p = z.shape
    k = np.zeros((f, n, n))
    for i in range(f):
        s = z[i][:, mask]
        k[i] = np.dot(s, s.T)
    return k


@numba.njit
def _score(k, y, alpha, tol=1e-3, max_iter=100000):
    """Decision value of the two held-out people of every fold (patient, control)."""
    f, n = k.shape[0], k.shape[1] - 2
    out = np.empty((f, 2))
    for i in range(f):
        b = _smo(k[i, :n, :n], y, alpha[i], 1., tol, max_iter)
        for h in range(2):
            s = b
            for j in range(n):
                if alpha[i, j] > 0:
                    s += alpha[i, j] * y[j] * k[i, n + h, j]
            out[i, h] = s
    return out


@numba.njit
def _accuracy(s):
    c = 0
    for i in range(s.shape[0]):
        c += (s[i, 0] > 0) + (s[i, 1] <= 0)
    return c / (2 * s.shape[0])


@numba.njit
def _reduce(z, y, order):
    f, n, p = z.shape
    mask = np.ones(p, np.bool_)
    k = _folds(z, mask)
    alpha = np.zeros((f, n - 2))
    full = _accuracy(_score(k, y, alpha))
    k2, a2 = np.empty_like(k), np.empty_like(alpha)
    for j in order:
        for i in range(f):
            for a in range(n):
                for b in range(n):
                    k2[i, a, b] = k[i, a, b] - z[i, a, j] * z[i, b, j]
        a2[:] = alpha
        if _accuracy(_score(k2, y, a2)) / full >= .95:
            mask[j] = False
            k, k2 = k2, k
            alpha, a2 = a2, alpha
    return mask, full, _accuracy(_score(k, y, np.zeros_like(alpha)))


def _normalised(pd_x, ctl_x):
    """z-scores by the training pairs of every fold. Rows: training patients, controls, held-out pair."""
    n = len(pd_x)
    z = np.empty((n, 2 * n, pd_x[0].size))
    for i in range(n):
        tr = np.arange(n) != i
        t = np.concatenate([pd_x[tr], ctl_x[tr]])
        z[i] = (np.concatenate([t, pd_x[i:i + 1], ctl_x[i:i + 1]]) - t.mean(0)) / t.std(0, ddof=1)
    return z, np.r_[np.ones(n - 1), -np.ones(n - 1)]


def leave_pair_out(pd_x, ctl_x):
    """Accuracy, sensitivity, specificity and decision values (positive = PD) of the held-out people."""
    z, y = _normalised(pd_x.reshape(len(pd_x), -1).astype(float), ctl_x.reshape(len(ctl_x), -1).astype(float))
    s = _score(_folds(z, np.ones(z.shape[2], bool)), y, np.zeros((len(z), z.shape[1] - 2)))
    sens, spec = (s[:, 0] > 0).mean(), (s[:, 1] <= 0).mean()
    return dict(acc=100 * (sens + spec) / 2, sens=100 * sens, spec=100 * spec, score=s)


def reduce_features(pd_x, ctl_x, seeds):
    """Step8: one mask of kept features per seed sequence, with the full and the final accuracy."""
    z, y = _normalised(pd_x.reshape(len(pd_x), -1).astype(float), ctl_x.reshape(len(ctl_x), -1).astype(float))
    res = [_reduce(z, y, np.random.default_rng(s).permutation(z.shape[2])) for s in seeds]
    return np.array([r[0] for r in res]), res[0][1], np.array([r[2] for r in res])


def spectrum(x, power=False):
    """CLASSIFY: twice the absolute FFT of 76 samples, first 50 coefficients (O3 a), or its square (b)."""
    s = 2 * np.abs(np.fft.fft(x, axis=-1)[..., :50])
    return s**2 if power else s
E
cat > $TMPDIR/w/t4.py <<'E'
import sys,time;sys.path.insert(0,'entries/cavanagh-2018')
import numpy as np, oddball_stats as s
from sklearn.svm import SVC
r=np.random.default_rng(0)
A=r.normal(size=(25,60,50));B=r.normal(size=(25,60,50));A[:,:3,:4]+=.9
q=s.leave_pair_out(A,B);z,y=s._normalised(A.reshape(25,-1),B.reshape(25,-1));d=[]
for i in range(25):
    m=SVC(kernel='linear',C=1,tol=1e-6).fit(z[i,:48],y);d.append(m.decision_function(z[i,48:]))
print('svm max diff to sklearn',np.abs(np.array(d)-q['score']).max(),q['acc'])
# few features
z2=z[:,:,:12];sc=s._score(s._folds(z2,np.ones(12,bool)),y,np.zeros((25,48)))
d=[SVC(kernel='linear',C=1,tol=1e-6).fit(z2[i,:48],y).decision_function(z2[i,48:]) for i in range(25)];print('12 feat',np.abs(np.array(d)-sc).max())
s.reduce_features(A[:,:2],B[:,:2],[1])
t=time.time();m,f,a=s.reduce_features(A,B,[1,2]);print('reduce',m.sum(1),f,a,(time.time()-t)/2,'s each')
# false positive rates of cluster test
from collections import Counter
def ar(n):
    x=r.normal(size=(n,751+60));k=np.exp(-np.arange(-30,31)**2/200.);return np.apply_along_axis(lambda v:np.convolve(v,k,'valid'),1,x)
c=Counter();t=time.time()
for i in range(120):
    a,b=ar(25),ar(25)
    c['between']+=s.cluster_test(a,b,'between',r,500)['clusters'][:1]!=[] and s.cluster_test(a,b,'between',r,500)['clusters'][0]['sig']
    for sch in('code','pairs'):
        k=s.cluster_test(a,None,'within',r,500,sch)['clusters'];c['one '+sch]+=bool(k and k[0]['sig'])
print({k:v/120 for k,v in c.items()},round(time.time()-t,1))
t=time.time();s.cluster_test(r.normal(size=(25,50,751)),r.normal(size=(25,50,751)),'between',r,500);print('2d between /500',time.time()-t)
t=time.time();s.cluster_test(r.normal(size=(25,50,751)),r.normal(size=(25,50,751)),'within',r,500);print('2d within /500',time.time()-t)
E
timeout 300 $TMPDIR/venv/e/bin/python $TMPDIR/w/t4.py; date -u
```

```
svm max diff to sklearn 0.0001828917894672738 56.00000000000001
12 feat 0.006520370406302378
reduce [35 51] 0.56 [0.68 0.64] 0.6699955463409424 s each
{'between': np.float64(0.025), 'one code': 0.10833333333333334, 'one pairs': 0.025} 2.0
2d between /500 0.2722179889678955
2d within /500 0.4152820110321045
Thu Dec 31 11:22:26 UTC 2026
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb; cat > $TMPDIR/nb/a.py <<'E'
#%% code imports
import io, sys, time, warnings
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, replace

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from scipy.io import loadmat

import oddball as o
import oddball_stats as s

warnings.filterwarnings("ignore", message=".*Unknown extension.*")
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200, "display.max_colwidth", 90)
START = time.time()
#%% code files
files = o.snapshot_files()                      # OpenNeuro ds003490, snapshot 1.1.0
stems = sorted(f[:-8] for f in files if f.endswith("_eeg.set"))
people = o.read_tsv(files, "participants.tsv")
sheet = pd.read_excel(io.BytesIO(o.fetch(files["code/PDDys_4BIDS.xlsx"]["url"])), sheet_name="Meta")
sheet.columns = [" ".join(str(c).split()) for c in sheet.columns]
pairs = pd.read_excel(io.BytesIO(o.fetch(files["code/IMPORT_ME.xlsx"]["url"])))
pairs.columns = [" ".join(str(c).split()) for c in pairs.columns]
onoff = loadmat(io.BytesIO(o.fetch(files["code/ONOFF_4Oddball.mat"]["url"])))["ONOFF_4Oddball"].astype(int)
pos = o.channel_positions(files)
print(len(files), "files;", len(stems), "recordings;", len(people), "participants")
print("sheet columns:", list(sheet.columns))
print("pair table columns:", list(pairs.columns))
print("\nIdentifiers (checksums) of the files read:")
for f in ["participants.tsv", "code/PDDys_4BIDS.xlsx", "code/IMPORT_ME.xlsx", "code/ONOFF_4Oddball.mat", "code/BV_Chanlocs_60.mat"]:
    print(" ", f, files[f]["id"])
for st in stems:
    print(" ", st[-28:-10], files[st + "_eeg.set"]["id"], files[st + "_eeg.fdt"]["id"])
#%% code process
t = time.time()
records = {r["stem"].split("/")[-1][:14]: r for r in o.process_all(files, stems, pos)}
print(f"{len(records)} recordings read and preprocessed in {(time.time() - t) / 60:.1f} min")
#%% code tables
# Rows are the 25 pairs in the order of the paper's table IMPORT_ME.xlsx
sub_of = {int(r.Original_ID): r.participant_id for r in people.itertuples()}
session_on = {int(r.Original_ID): (1 if r.sess1_Med == "ON" else 2) for r in people.itertuples() if r.Group == "PD"}
session_on_code = {int(p): int(se) for p, se, on in onoff if on == 1}
PD, CTL = pairs["PD_ID"].astype(int).tolist(), pairs["CTL_ID"].astype(int).tolist()
years = pairs["Yrs Dx"].to_numpy(float)
SHORT = "sub-009_ses-01"                        # stops after 63 of 200 trials, see the data check
name = pos["names"]
FZ, FCZ, PZ, POZ = (name.index(c) for c in ("Fz", "FCz", "Pz", "POz"))


@dataclass(frozen=True)
class Reading:
    blink: str = "veog"        # O1: "veog" (a) or "template" (b)
    labels: str = "tsv"        # medication by participants.tsv, or by the paper's ONOFF_4Oddball.mat ("mat")
    short: bool = False        # use the cut recording in analyses of change over trials


MAIN = Reading()
READINGS = {"main: VEOG rule": MAIN, "O1(b): template rule": Reading(blink="template"),
            "medication as in the paper's code": Reading(labels="mat"),
            "cut recording kept for change": Reading(short=True)}


def recording(group, i, r):
    if group == "CTL":
        return f"{sub_of[CTL[i]]}_ses-01"
    on = (session_on if r.labels == "tsv" else session_on_code)[PD[i]]
    return f"{sub_of[PD[i]]}_ses-0{on if group == 'ON' else 3 - on}"


def rows(group, r, change=False):
    """Pairs used for a group: all 25, less the cut recording in analyses of change over trials."""
    return [i for i in range(25) if not (change and not r.short and recording(group, i, r) == SHORT)]


def erp(group, cond, r, part="all", cut=.1, idx=None):
    idx = rows(group, r, part != "all") if idx is None else idx
    recs = [records[recording(group, i, r)] for i in idx]
    return np.stack([q["P"][r.blink] @ q["erp"][cond, part, cut] for q in recs])


def change(group, cond, r, idx=None):
    """Last third minus first third (O2: the sign that fits the words of the Results)."""
    return erp(group, cond, r, 2, idx=idx) - erp(group, cond, r, 0, idx=idx)


def window(x, lo, hi):
    return x[..., (o.T >= lo) & (o.T <= hi)].mean(-1)


post = o.T >= 0
T0 = o.T[post]


def test(a, b, kind, rng, n_perm=5000, scheme="code"):
    """Shared method E on time courses (people x time over -500 to 1500 ms)."""
    return s.cluster_test(a[:, post], None if b is None else b[:, post], kind, rng, n_perm, scheme)


SEEDS = [0, 1000, 2000, 3000, 4000]
OUT, SENSITIVE, DIFFER = {}, {}, {}
SHORTNAME = {"R": "reproduced", "P": "partially_reproduced", "N": "not_reproduced"}


def judge(claim, fn, readings=READINGS, seeded=True, second=()):
    """Apply fn(reading, rng) -> (R|P|N, text) under every reading, and the main one under five seeds."""
    res = {}
    for k, r in readings.items():
        res[k] = fn(r, o.rng_for(claim))
        print(f"[{SHORTNAME[res[k][0]]}] {k}\n    {res[k][1]}")
    main = next(iter(res.values()))[0]
    if seeded:
        more = [fn(next(iter(readings.values())), o.rng_for(claim, x))[0] for x in SEEDS[1:]]
        print("main reading under the four further seeds:", [SHORTNAME[m] for m in more])
        SENSITIVE[claim] = any(m != main for m in more)
    OUT[claim] = SHORTNAME[main]
    DIFFER[claim] = [k for k, v in res.items() if v[0] != main]
    print(f"--> {claim}: {OUT[claim]}; readings that differ: {DIFFER[claim] or 'none'}")


#%% code sanity tag=sanity
rows_ = []
for k, r in records.items():
    rows_.append(dict(recording=k, group=people.set_index("participant_id").Group[k[:7]], **{f"{c} presented": r["n_all"][c] for c in o.CONDS},
                      **{f"{c} kept": r["n"][c] for c in o.CONDS}, bad_channels=len(r["bad"]), epochs_rejected=r["n_rejected"],
                      ica_rank=r["rank"], removed_veog=r["n_removed"]["veog"], removed_template=r["n_removed"]["template"],
                      same=r["same_components"], veog_r=round(r["top_veog_r"], 2), median_sd=round(r["raw_sd"], 1), ica_steps=r["n_iter"][0], ica_gradient=r["n_iter"][1]))
qc = pd.DataFrame(rows_).set_index("recording")
print(qc.drop(columns=["ica_gradient"]).to_string())
print("\nICA: largest remaining gradient", qc.ica_gradient.max(), "(tolerance 1e-4); steps", qc.ica_steps.min(), "to", qc.ica_steps.max())
full = qc.drop(SHORT)
print("Kept trials per complete recording:", {c: (int(full[f"{c} kept"].min()), int(full[f"{c} kept"].max())) for c in o.CONDS})
print("Bad channels per recording: median", qc.bad_channels.median(), "range", qc.bad_channels.min(), qc.bad_channels.max(),
      "| epochs rejected: median", qc.epochs_rejected.median(), "range", qc.epochs_rejected.min(), qc.epochs_rejected.max())
print("The two blink rules remove the same components in", int(qc.same.sum()), "of", len(qc), "recordings")
print("Raw amplitude, 0.1 to 99.9 percentile over recordings (stored numbers):", np.round([min(r["raw_range"][0] for r in records.values()), max(r["raw_range"][1] for r in records.values())]))
print("Medication by session, participants.tsv:", Counter(people[people.Group == "PD"].sess1_Med), "ON in session 1 or not")
print("Files with identical content:", len(stems) - len({files[x + '_eeg.fdt']['id'] for x in stems}))
g = sheet.set_index("ID").loc[PD + CTL]
p_ = people.assign(ID=people.Original_ID.astype(int)).set_index("ID").loc[PD + CTL]
print("Age and sex agree between participants.tsv and the sheet:", bool((g.Age.astype(int).values == p_.age.astype(int).values).all()), bool((g.Sex.values == p_.sex.values).all()))
q = pairs
print("Pair table and sheet agree (LED, years, UPDRS ON, UPDRS OFF, BDI, MMSE, NAART):",
      [bool((q[a].astype(float).values == g.loc[PD, b].astype(float).values).all()) for a, b in
       zip(["LED mg", "Yrs Dx", "UPDRS ON", "UPDRS OFF", "BDI", "MMSE", "NAART"], ["LED mg (total daily)", "Yrs Since Diagnosis", "UPDRS_ON", "UPDRS_OFF", "BDI", "MMSE", "NAART"])])
#%% code clock
# Clock check: the first negative peak after the sound, with tones taken at trigger + 450 ms and novels at the trigger
fig, ax = plt.subplots(1, 3, figsize=(15, 3.6), sharey=True)
every = [(k, r) for k, r in records.items()]
w = (o.T >= 50) & (o.T <= 200)
for a, c in zip(ax, o.CONDS):
    y = np.stack([(r["P"]["veog"] @ r["erp"][c, "all", .1])[FCZ] for _, r in every])
    lat = o.T[w][y[:, w].argmin(1)]
    lags = [np.argmax(np.correlate(v[250:500] - v[250:500].mean(), y.mean(0)[250:500] - y.mean(0)[250:500].mean(), "full")) - 249 for v in y]
    print(f"{c}: grand-mean N1 at {o.T[w][y.mean(0)[w].argmin()]} ms ({y.mean(0)[w].min():.2f}); per recording median {np.median(lat):.0f} ms, "
          f"5th to 95th percentile {np.percentile(lat, 5):.0f} to {np.percentile(lat, 95):.0f}; lag to the grand mean, median {2 * np.median(lags):.0f} ms, |lag| > 40 ms in {int((np.abs(lags) > 20).sum())} of {len(lags)}")
    for g_, col in (("CTL", "tab:blue"), ("ON", "k"), ("OFF", "tab:red")):
        m = erp(g_, c, MAIN)[:, POZ if c == "target" else FCZ].mean(0)
        a.plot(o.T, m, color=col, label=g_)
    a.set(title=f"{c} at {'POz' if c == 'target' else 'FCz'}", xlabel="ms from the sound", ylabel="stored units (consistent with microvolts)")
    a.axvline(0, color="grey", lw=.5); a.legend()
plt.show()
E
cat > $TMPDIR/nb/b.py <<'E'
#%% code table1 tag=claim:table1-groups-matched
num = lambda v: pd.to_numeric(v.astype(str).str.replace("+", "", regex=False), errors="coerce")
g = sheet.set_index("ID")
col = {"age": num(g["Age"]), "education": num(g["YrsEd Self"]), "parents' education": pd.concat([num(g["YrsEd Mother"]), num(g["YrsEd Father"])], axis=1).mean(axis=1),
       "MMSE": num(g["MMSE"]), "NAART": num(g["NAART"]), "BDI": num(g["BDI"])}
sig = []
for k, v in col.items():
    a, b = v[PD].dropna(), v[CTL].dropna()
    t_, p_v = stats.ttest_ind(a, b)
    sig.append(p_v < .05)
    print(f"{k:20s} PD {a.mean():6.2f} ({a.std():.2f}), CTL {b.mean():6.2f} ({b.std():.2f}); t({len(a) + len(b) - 2}) = {t_:.2f}, p = {p_v:.2f}")
men = [int((g.Sex[x] == "Male").sum()) for x in (PD, CTL)]
print("men:", men, "of 25 each; sexes equal within every pair:", bool((g.Sex[PD].values == g.Sex[CTL].values).all()),
      "; age difference within pairs, median", np.median(np.abs(col["age"][PD].values - col["age"][CTL].values)), "max", np.abs(col["age"][PD].values - col["age"][CTL].values).max())
ages = [col["age"][PD].mean(), col["age"][CTL].mean()]
OUT["table1-groups-matched"] = "reproduced" if not any(sig) and men == [16, 16] and abs(ages[0] - 69.68) <= 6.968 and abs(ages[1] - 69.32) <= 6.932 else "not_reproduced"
print("-->", OUT["table1-groups-matched"])
#%% code counts tag=claim:target-counts-accurate
c = sheet.set_index("ID").loc[PD + CTL, ["Group", "1st Visit Meds Status", "Oddball Count Block 1", "Oddball Count Block 2"]].copy()
c.columns = ["group", "first visit", "block 1", "block 2"]
c["set"] = np.where(c.group == "CTL", "CTL", c["first visit"])
print("targets presented per complete recording:", {int(r["n_all"]["target"]) for k, r in records.items() if k != SHORT}, "(15 in each block)")
res = {}
for k, d in c.groupby("set"):
    v = d[["block 1", "block 2"]].astype(float)
    miss = v.isna().any(axis=1)
    v = v[~miss]
    ok = (v - 15).abs() <= 1
    res[k] = [100 * ok.all(axis=1).mean(), 100 * ok.values.mean(), 100 * ((v.mean(axis=1) - 15).abs() <= 1).mean(), 100 * ((v.sum(axis=1) - 30).abs() <= 1).mean()]
    print(f"{k}: {len(v)} people with counts ({int(miss.sum())} without). Within one: (a) people, both blocks {res[k][0]:.1f}%, (b) blocks {res[k][1]:.1f}%, "
          f"(c) people, mean {res[k][2]:.1f}% or total {res[k][3]:.1f}%. Outside: {v[~ok.all(axis=1)].astype(int).to_dict('index')}")
match = {n: (res["ON"][j] == 100, res["CTL"][j] == 100, abs(res["OFF"][j] - 92) <= 4) for j, n in enumerate(["a", "b", "c mean", "c total"])}
print("ON, CTL and OFF values matched under each reading:", match)
fixed = c[c.set == "CTL"][["block 1", "block 2"]].astype(float).replace(75, 15).dropna()
print("CTL with the entry of 75 read as 15:", 100 * ((fixed - 15).abs() <= 1).all(axis=1).mean(), "%")
OUT["target-counts-accurate"] = "reproduced" if any(all(m) for m in match.values()) else ("partially_reproduced" if any(sum(m) == 2 for m in match.values()) else "not_reproduced")
print("-->", OUT["target-counts-accurate"])
#%% code updrs tag=claim:updrs-no-medication-change
on, off = pairs["UPDRS ON"].to_numpy(float), pairs["UPDRS OFF"].to_numpy(float)
t_, p_v = stats.ttest_rel(on, off)
print(f"UPDRS ON {on.mean():.2f} ({on.std(ddof=1):.2f}), OFF {off.mean():.2f} ({off.std(ddof=1):.2f}); paired t(24) = {t_:.2f}, p = {p_v:.2f}; difference {np.mean(on - off):.2f}")
OUT["updrs-no-medication-change"] = "reproduced" if p_v >= .05 and abs(on.mean() - 23.36) <= 2.336 and abs(off.mean() - 24.8) <= 2.48 else "not_reproduced"
print("-->", OUT["updrs-no-medication-change"])
#%% code led tag=claim:years-dx-levodopa-dose
led = pairs["LED mg"].to_numpy(float)
print(f"LED {led.mean():.0f} ({led.std(ddof=1):.0f}) mg; years since diagnosis {years.mean():.2f} ({years.std(ddof=1):.2f})")
v = {"(a) Pearson": stats.pearsonr(years, led), "(b) Spearman": stats.spearmanr(years, led)}
for k, x in v.items():
    print(f"{k}: {x[0]:.3f}, p = {x[1]:.4f}, n = {len(led)}")
OUT["years-dx-levodopa-dose"] = "reproduced" if any(abs(x[0] - .6) <= .06 and x[1] < .05 for x in v.values()) else "not_reproduced"
print("-->", OUT["years-dx-levodopa-dose"])
#%% code f1std tag=claim:fig1-standard-enhanced-in-pd
def fig1_standard(r, rng, n_perm=5000):
    txt, ok = [], []
    for g_ in ("ON", "OFF"):
        a, b = erp(g_, "standard", r)[:, FCZ], erp("CTL", "standard", r)[:, FCZ]
        q = test(a, b, "between", rng)
        ok.append(s.has_cluster(q, T0, 1, 400, 700))
        big = q["clusters"][0] if q["clusters"] else dict(mass=0, p=1)
        txt.append(f"{g_}-CTL: significant {s.spans(q, T0)}; all p<=.05 runs {s.spans(q, T0, False)}; largest mass {big['mass']:.0f} (threshold {q['thr']:.0f}, p = {big['p']:.3f}); "
                   f"400-700 ms difference {window(a, 400, 700).mean() - window(b, 400, 700).mean():.2f}, t = {stats.ttest_ind(window(a, 400, 700), window(b, 400, 700))[0]:.2f}")
    return "NPR"[sum(ok)], "\n    ".join(txt)
judge("fig1-standard-enhanced-in-pd", fig1_standard)
#%% code f1nov tag=claim:fig1-novel-enhanced-on
def fig1_novel(r, rng):
    c_ = erp("CTL", "novel", r)[:, FCZ]
    q, d, txt = {}, {}, []
    for g_ in ("ON", "OFF"):
        a = erp(g_, "novel", r)[:, FCZ]
        q[g_], d[g_] = test(a, c_, "between", rng), (a.mean(0) - c_.mean(0))[post]
        big = q[g_]["clusters"][0] if q[g_]["clusters"] else dict(mass=0, p=1)
        txt.append(f"{g_}-CTL: significant {s.spans(q[g_], T0)}; all p<=.05 runs {s.spans(q[g_], T0, False)}; largest mass {big['mass']:.0f} (threshold {q[g_]['thr']:.0f}, p = {big['p']:.3f})")
    up = [c for c in q["ON"]["clusters"] if c["sig"] and q["ON"]["t"][c["where"]].sum() > 0]
    if not up:
        return "N", "\n    ".join(txt)
    m = np.any([c["where"] for c in up], axis=0)
    txt.append(f"mean difference over the time of the ON cluster: ON {d['ON'][m].mean():.2f}, OFF {d['OFF'][m].mean():.2f}")
    off_sig = any(c["sig"] for c in q["OFF"]["clusters"])
    return ("R" if not off_sig and d["OFF"][m].mean() > 0 else "P"), "\n    ".join(txt)
judge("fig1-novel-enhanced-on", fig1_novel)
#%% code f1topo tag=claim:fig1-topography-frontal-midline
def fig1_topo(r, rng=None):
    pos_, sig_, txt = [], {"ON": False, "OFF": False}, []
    for g_ in ("ON", "OFF"):
        for c in o.CONDS:
            a, b = window(erp(g_, c, r), 400, 700), window(erp("CTL", c, r), 400, 700)
            t_, p_v = stats.ttest_ind(a, b)
            pos_.append(t_[FZ] > 0 and t_[FCZ] > 0)
            sig_[g_] |= bool(((p_v < .05) & (t_ > 0))[[FZ, FCZ]].any())
            txt.append(f"{g_}-CTL {c}: Fz {(a - b.mean(0)).mean(0)[FZ]:.2f} (t = {t_[FZ]:.2f}, p = {p_v[FZ]:.3f}), FCz {(a - b.mean(0)).mean(0)[FCZ]:.2f} (t = {t_[FCZ]:.2f}, p = {p_v[FCZ]:.3f}); "
                       f"significant, PD larger: {', '.join(n for n, x, y in zip(name, p_v, t_) if x < .05 and y > 0) or 'none'}; PD smaller: {', '.join(n for n, x, y in zip(name, p_v, t_) if x < .05 and y < 0) or 'none'}")
    out = "R" if all(pos_) and all(sig_.values()) else ("P" if sum(pos_) >= 4 and any(sig_.values()) else "N")
    return out, f"positive at both sites in {sum(pos_)} of 6; significant ON {sig_['ON']}, OFF {sig_['OFF']}\n    " + "\n    ".join(txt)
judge("fig1-topography-frontal-midline", fig1_topo, seeded=False)
#%% code p3a tag=claim:p3a-trend-larger-in-pd
PEAK, MEAN = (o.T >= 325) & (o.T <= 375), (o.T >= 324) & (o.T <= 376)
def p3a(r, cut, mean=False):
    f = (lambda x: x[:, FCZ][:, MEAN].mean(1)) if mean else (lambda x: x[:, FCZ][:, PEAK].max(1))
    v = {g_: f(erp(g_, "novel", r, cut=cut)) for g_ in ("ON", "OFF", "CTL")}
    return {g_: (*stats.ttest_ind(v[g_], v["CTL"]), v[g_].mean() - v["CTL"].mean()) for g_ in ("ON", "OFF")}
show = lambda q: "; ".join(f"{g_}-CTL t(48) = {t_:.2f}, p = {p_v:.2f}, difference {d:.2f}" for g_, (t_, p_v, d) in q.items())
def p3a_low(r, rng=None, mean=False):
    q = p3a(r, .1, mean)
    big, sig_ = [x[0] > 0 for x in q.values()], [x[1] < .05 for x in q.values()]
    return ("R" if all(big) and not any(sig_) else "P" if any(big) else "N"), show(q)
judge("p3a-trend-larger-in-pd", p3a_low, seeded=False)
for k, r in READINGS.items():
    print("variant, mean 324-376 ms (Step3),", k, "->", p3a_low(r, mean=True))
#%% code p3ahp tag=claim:p3a-highpass-1hz-reverses-trend
def p3a_high(r, rng=None, mean=False):
    q, base = p3a(r, 1., mean), p3a(r, .1, mean)
    neg, sig_ = [x[0] < 0 for x in q.values()], [x[1] < .05 for x in q.values()]
    fall = all(q[k][0] < base[k][0] for k in q)
    out = "R" if all(neg) and not any(sig_) else "P" if (sum(neg) == 1 or (not any(neg) and fall)) else "N"
    return out, show(q) + f"; both t values below those at 0.1 Hz: {fall}"
judge("p3a-highpass-1hz-reverses-trend", p3a_high, seeded=False)
for k, r in READINGS.items():
    print("variant, mean 324-376 ms (Step3),", k, "->", p3a_high(r, mean=True))
#%% code onoff tag=claim:no-on-off-eeg-differences
def on_off(r, rng, scheme="code"):
    both = [i for i in rows("ON", r, True) if i in rows("OFF", r, True)]
    lap = lambda g_: s.laplacian(change(g_, "novel", r, both), pos["xyz"])[:, FZ]
    sets = {"standard FCz": (erp("ON", "standard", r)[:, FCZ], erp("OFF", "standard", r)[:, FCZ]), "novel FCz": (erp("ON", "novel", r)[:, FCZ], erp("OFF", "novel", r)[:, FCZ]),
            "target POz": (erp("ON", "target", r)[:, POZ], erp("OFF", "target", r)[:, POZ]),
            "change Fz": (change("ON", "novel", r, both)[:, FZ], change("OFF", "novel", r, both)[:, FZ]), "change Fz, Laplacian": (lap("ON"), lap("OFF"))}
    txt, hit = [], False
    for k, (a, b) in sets.items():
        q = test(a, b, "within", rng, scheme=scheme)
        big = q["clusters"][0] if q["clusters"] else dict(mass=0, p=1)
        hit |= any(c["sig"] for c in q["clusters"])
        txt.append(f"{k} (n = {len(a)}): largest mass {big['mass']:.0f}, threshold {q['thr']:.0f}, p = {big['p']:.3f}; significant {s.spans(q, T0)}")
    return ("N" if hit else "R"), "\n    ".join(txt)
judge("no-on-off-eeg-differences", on_off)
print("variant, signs flipped within pairs ->", *on_off(MAIN, o.rng_for("no-on-off-eeg-differences"), "pairs"))
E
cat > $TMPDIR/nb/c.py <<'E'
#%% code f2ctl tag=claim:fig2a-controls-habituate
def one_group(group, lo, hi, sign, cond="novel", site=FZ):
    def fn(r, rng, scheme="code"):
        d = change(group, cond, r)[:, site]
        q = test(d, None, "within", rng, scheme=scheme)
        big = q["clusters"][0] if q["clusters"] else dict(mass=0, p=1)
        t_, p_v = stats.ttest_1samp(window(d, lo, hi), 0)
        txt = (f"{group} (n = {len(d)}), last minus first third: significant {s.spans(q, T0)}; all p<=.05 runs {s.spans(q, T0, False)}; largest mass {big['mass']:.0f} "
               f"(threshold {q['thr']:.0f}, p = {big['p']:.3f}); mean {lo}-{hi} ms {window(d, lo, hi).mean():.2f}, t = {t_:.2f}, p = {p_v:.3f}")
        if s.has_cluster(q, T0, sign, lo, hi):
            return "R", txt
        return ("P" if s.has_cluster(q, T0, -sign, lo, hi) or (p_v < .05 and np.sign(t_) == sign) else "N"), txt
    return fn
f = one_group("CTL", 400, 700, -1)
judge("fig2a-controls-habituate", f)
print("variant, signs flipped within people ->", *f(MAIN, o.rng_for("fig2a-controls-habituate"), "pairs"))
fig, ax = plt.subplots(1, 3, figsize=(15, 3.6), sharey=True)
for a, g_, col in zip(ax, ("CTL", "ON", "OFF"), ("tab:blue", "k", "tab:red")):
    for part, ls in ((0, "-"), (2, "--")):
        a.plot(o.T, erp(g_, "novel", MAIN, part)[:, FZ].mean(0), ls, color=col, label=["first third", "", "last third"][part])
    m = change(g_, "novel", MAIN)[:, FZ]
    a.fill_between(o.T, m.mean(0) - stats.sem(m), m.mean(0) + stats.sem(m), color="tab:green", alpha=.3, label="last - first, SEM")
    a.set(title=f"{g_}, novel sounds at Fz", xlabel="ms"); a.axhline(0, color="grey", lw=.5); a.axvspan(400, 700, color="m", alpha=.08); a.legend(fontsize=8)
plt.show()
#%% code f2on tag=claim:fig2a-on-sensitization
f = one_group("ON", 700, 900, 1)
judge("fig2a-on-sensitization", f)
print("variant, signs flipped within people ->", *f(MAIN, o.rng_for("fig2a-on-sensitization"), "pairs"))
print("OFF, for reference ->", one_group("OFF", 700, 900, 1)(MAIN, o.rng_for("fig2a-on-sensitization", second=1))[1])
#%% code f2diff tag=claim:fig2a-pd-ctl-change-differs
def pd_ctl_change(r, rng):
    c_ = change("CTL", "novel", r)
    txt, up, down = [], [], []
    for g_ in ("ON", "OFF"):
        d = change(g_, "novel", r)
        q = test(d[:, FZ], c_[:, FZ], "between", rng)
        t_, p_v = stats.ttest_ind(window(d, 400, 700), window(c_, 400, 700))
        up.append(s.has_cluster(q, T0, 1) and bool(((p_v < .05) & (t_ > 0))[[FZ, FCZ]].any()))
        down.append(s.has_cluster(q, T0, -1))
        big = q["clusters"][0] if q["clusters"] else dict(mass=0, p=1)
        txt.append(f"{g_}-CTL (n = {len(d)}, 25): significant {s.spans(q, T0)}; all p<=.05 runs {s.spans(q, T0, False)}; largest mass {big['mass']:.0f} (threshold {q['thr']:.0f}, p = {big['p']:.3f}); "
                   f"400-700 ms Fz {window(d, 400, 700).mean(0)[FZ] - window(c_, 400, 700).mean(0)[FZ]:.2f} (t = {t_[FZ]:.2f}, p = {p_v[FZ]:.3f}), FCz t = {t_[FCZ]:.2f}, p = {p_v[FCZ]:.3f}; "
                   f"significant sites, PD larger: {', '.join(n for n, x, y in zip(name, p_v, t_) if x < .05 and y > 0) or 'none'}")
    return ("R" if all(up) else "P" if any(up) or all(down) else "N"), "\n    ".join(txt)
judge("fig2a-pd-ctl-change-differs", pd_ctl_change)
#%% code f2lap tag=claim:fig2b-laplacian-frontal-midline
def lap_change(r, rng):
    v_c = window(change("CTL", "novel", r), 400, 700)
    l_c = s.laplacian(change("CTL", "novel", r), pos["xyz"])
    txt, ok = [], []
    for g_ in ("ON", "OFF"):
        d = change(g_, "novel", r)
        sign = np.sign(window(d, 400, 700).mean(0)[FZ] - v_c.mean(0)[FZ])       # the sign found in voltage
        l = s.laplacian(d, pos["xyz"])
        q = test(l[:, FZ], l_c[:, FZ], "between", rng)
        t_, p_v = stats.ttest_ind(window(l, 400, 700), window(l_c, 400, 700))
        a_, b_ = s.has_cluster(q, T0, sign), bool(((p_v < .05) & (np.sign(t_) == sign))[[FZ, FCZ]].any())
        ok.append(a_ or b_)
        txt.append(f"{g_}-CTL: sign in voltage {sign:+.0f}; (a) Fz cluster {a_} ({s.spans(q, T0)}; all runs {s.spans(q, T0, False)}); (b) map {b_}: Fz t = {t_[FZ]:.2f}, p = {p_v[FZ]:.3f}, FCz t = {t_[FCZ]:.2f}, p = {p_v[FCZ]:.3f}; "
                   f"significant sites ({int((p_v < .05).sum())}): {', '.join(f'{n}{chr(43) if y > 0 else chr(45)}' for n, x, y in zip(name, p_v, t_) if x < .05) or 'none'}")
    return "NPR"[sum(ok)], "\n    ".join(txt)
judge("fig2b-laplacian-frontal-midline", lap_change)
#%% code f2coff tag=claim:fig2c-off-habituation-years-dx
def years_corr(group, r):
    idx = rows(group, r, True)
    return window(change(group, "novel", r), 400, 700), years[idx], np.array(idx)
def corr_off(r, rng=None):
    d, y, _ = years_corr("OFF", r)
    keep = y < years.max()
    best, txt = "N", []
    for lab, sg in (("(a) first minus last", -1), ("(b) last minus first", 1)):
        x, x2 = stats.spearmanr(sg * d[:, FZ], y), stats.spearmanr(sg * d[keep][:, FZ], y[keep])
        txt.append(f"{lab}: rho = {x[0]:.2f}, p = {x[1]:.3f} (n = {len(y)}); without the outlier ({years.max():.0f} years) rho = {x2[0]:.2f}, p = {x2[1]:.3f}")
        if abs(x[0] - .5) <= .05 and abs(x2[0] - .43) <= .043 and max(x[1], x2[1]) < .05:
            best = "R"
        elif x[0] > 0 and x[1] < .05 and best != "R":
            best = "P"
    return best, "\n    ".join(txt)
judge("fig2c-off-habituation-years-dx", corr_off, seeded=False)
fig, ax = plt.subplots(1, 2, figsize=(9, 3.6), sharey=True)
for a, g_ in zip(ax, ("OFF", "ON")):
    d, y, _ = years_corr(g_, MAIN)
    a.plot(y, d[:, FZ], "o", color="k"); a.set(title=g_, xlabel="years since diagnosis", ylabel="last - first third, 400-700 ms, Fz"); a.axhline(0, color="grey", lw=.5)
plt.show()
#%% code f2con tag=claim:fig2c-on-no-correlation
def corr_on(r, rng=None):
    d, y, _ = years_corr("ON", r)
    x = stats.spearmanr(d[:, FZ], y)
    return ("R" if x[1] >= .05 else "N"), f"last minus first: rho = {x[0]:.2f}, p = {x[1]:.3f} (n = {len(y)}); first minus last: rho = {-x[0]:.2f}"
judge("fig2c-on-no-correlation", corr_on, seeded=False)
#%% code f2ctopo tag=claim:fig2c-off-correlation-frontal-midline
NEAR = {"AFz", "Fz", "F1", "F2", "FCz", "FC1", "FC2", "Cz", "C1", "C2"}      # midline or next to it, frontal and central
def corr_map(r, rng=None):
    d, y, _ = years_corr("OFF", r)
    v = np.array([stats.spearmanr(d[:, k], y) for k in range(60)])
    sg = np.sign(v[FZ, 0])
    rho, p_v = sg * v[:, 0], v[:, 1]
    top, sig_ = name[int(rho.argmax())], [n for n, a, b in zip(name, rho, p_v) if a > 0 and b < .05]
    front = bool({"Fz", "FCz"} & set(sig_))
    a_, b_ = top in ("Fz", "FCz"), front and set(sig_) <= NEAR
    return ("R" if a_ or b_ else "P" if front else "N"), (f"sign used: {'last minus first' if sg > 0 else 'first minus last'}; highest rho at {top} ({rho.max():.2f}); Fz {rho[FZ]:.2f} (p = {p_v[FZ]:.3f}), FCz {rho[FCZ]:.2f} (p = {p_v[FCZ]:.3f}); "
            f"significant positive: {', '.join(sig_) or 'none'}; negative: {', '.join(n for n, a, b in zip(name, rho, p_v) if a < 0 and b < .05) or 'none'}")
judge("fig2c-off-correlation-frontal-midline", corr_map, seeded=False)
#%% code f2other tag=claim:habituation-novel-only
def other_conditions(sites):
    def fn(r, rng, scheme="code"):
        txt, hit = [], []
        for c in ("standard", "target"):
            d = {g_: change(g_, c, r)[:, sites[c]] for g_ in ("ON", "OFF", "CTL")}
            for lab, a, b, kind in [(g_, d[g_], None, "within") for g_ in d] + [(f"{g_}-CTL", d[g_], d["CTL"], "between") for g_ in ("ON", "OFF")]:
                q = test(a, b, kind, rng, scheme=scheme)
                big = q["clusters"][0] if q["clusters"] else dict(mass=0, p=1)
                if any(x["sig"] for x in q["clusters"]):
                    hit.append(f"{c} {lab}")
                txt.append(f"{c} {name[sites[c]]} {lab}: mass {big['mass']:.0f}/{q['thr']:.0f}, p = {big['p']:.3f}, significant {s.spans(q, T0)}")
        return ("N" if hit else "R"), f"significant: {hit or 'none'}\n    " + "\n    ".join(txt)
    return fn
fa, fb = other_conditions(dict(standard=FZ, target=FZ)), other_conditions(dict(standard=FCZ, target=POZ))
judge("habituation-novel-only", fa)
print("\nreading (b), FCz for standards and POz for targets:")
for k, r in READINGS.items():
    q = fb(r, o.rng_for("habituation-novel-only", second=1)); print(f"[{SHORTNAME[q[0]]}] {k}\n    {q[1]}")
print("\nvariant, signs flipped within people, reading (a) ->", *fa(MAIN, o.rng_for("habituation-novel-only"), "pairs"))
E
cat > $TMPDIR/nb/run.py <<'E'
import sys,os,glob,pickle,re,time
sys.path.insert(0,'entries/cavanagh-2018');import matplotlib;matplotlib.use('Agg')
import oddball as o
def cached(files,stems,pos,workers=4): return [pickle.load(open(f,'rb')) for f in sorted(glob.glob(os.environ['TMPDIR']+'/cache/*.pkl'))]
o.process_all=cached
ns={'__name__':'__main__'};only=sys.argv[2:]
for f in ['a']+sys.argv[1].split(','):
    for c in re.split(r'^#%% ',open(os.environ['TMPDIR']+f'/nb/{f}.py').read(),flags=re.M)[1:]:
        h,b=c.split('\n',1); n=h.split()[1]
        if h.startswith('code') and (f=='a' or not only or n in only):
            if f=='a' and n in('sanity','clock') and sys.argv[1]!='a': continue
            t=time.time(); print(f'\n######## {n}',flush=True); exec(compile(b,n,'exec'),ns); print(f'({time.time()-t:.1f}s)',flush=True)
E
PY=$TMPDIR/venv/e/bin/python; cd $PWD; ($PY $TMPDIR/nb/run.py a > $TMPDIR/nb/a.out 2>&1 & $PY $TMPDIR/nb/run.py b > $TMPDIR/nb/b.out 2>&1 & $PY $TMPDIR/nb/run.py c > $TMPDIR/nb/c.out 2>&1 & wait); sed -n '/#### sanity/,$p' $TMPDIR/nb/a.out | tail -25; sed -n '/#### table1/,$p' $TMPDIR/nb/b.out; tail -3 $TMPDIR/nb/b.out; date -u
```

```
sub-043_ses-01   CTL                 135                30               30            132           30          30             2                3        57             1                 1   True    0.89      193.1         81
sub-044_ses-01   CTL                 137                30               30            132           30          28             3                7        56             1                 1   True    0.80      108.2        102
sub-045_ses-01   CTL                 133                30               30            127           28          30             1                8        58             1                 1  False    0.19      333.5        128
sub-046_ses-01   CTL                 136                30               30            132           30          30             1                4        58             2                 1  False    0.22      136.3        126
sub-047_ses-01   CTL                 138                30               30            133           30          29             1                6        58             1                 1   True    0.32       92.1         89
sub-048_ses-01   CTL                 135                30               30            132           30          29             3                4        56             1                 1   True    0.56      423.6        107
sub-049_ses-01   CTL                 139                30               30            139           30          30             3                0        56             1                 1   True    0.68      192.3         97
sub-050_ses-01   CTL                 138                30               30            131           30          30             3                7        56             1                 1   True    0.54      124.5        115

ICA: largest remaining gradient 9.72048441567619e-05 (tolerance 1e-4); steps 50 to 177
Kept trials per complete recording: {'standard': (127, 139), 'target': (28, 30), 'novel': (27, 30)}
Bad 
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/#### f2ctl/,$p' $TMPDIR/nb/c.out | cut -c1-900
```

```
######## f2ctl
[not_reproduced] main: VEOG rule
    CTL (n = 25), last minus first third: significant none; all p<=.05 runs 164-192 ms +, 38-42 ms +; largest mass 42 (threshold 122, p = 0.244); mean 400-700 ms 0.85, t = 1.48, p = 0.153
[not_reproduced] O1(b): template rule
    CTL (n = 25), last minus first third: significant none; all p<=.05 runs 470-570 ms +, 156-200 ms +, 602-646 ms +, 410-450 ms +, 224-250 ms +, 28-52 ms +; largest mass 128 (threshold 139, p = 0.057); mean 400-700 ms 1.30, t = 2.44, p = 0.022
[not_reproduced] medication as in the paper's code
    CTL (n = 25), last minus first third: significant none; all p<=.05 runs 164-192 ms +, 38-42 ms +; largest mass 42 (threshold 122, p = 0.244); mean 400-700 ms 0.85, t = 1.48, p = 0.153
[not_reproduced] cut recording kept for change
    CTL (n = 25), last minus first third: significant none; all p<=.05 runs 164-192 ms +, 38-42 ms +; largest mass 42 (threshold 122, p = 0.244); mean 400-700 ms 0.85, t = 1.48, p = 0.153
main reading under the four further seeds: ['not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
--> fig2a-controls-habituate: not_reproduced; readings that differ: none
variant, signs flipped within people -> N CTL (n = 25), last minus first third: significant none; all p<=.05 runs 164-192 ms +, 38-42 ms +; largest mass 42 (threshold 133, p = 0.255); mean 400-700 ms 0.85, t = 1.48, p = 0.153
(16.8s)

######## f2on
[partially_reproduced] main: VEOG rule
    ON (n = 24), last minus first third: significant 650-826 ms -; all p<=.05 runs 650-826 ms -, 582-612 ms -, 870-894 ms -; largest mass 284 (threshold 135, p = 0.010); mean 700-900 ms -1.95, t = -2.98, p = 0.007
[partially_reproduced] O1(b): template rule
    ON (n = 24), last minus first third: significant 654-826 ms -; all p<=.05 runs 654-826 ms -, 868-898 ms -; largest mass 243 (threshold 116, p = 0.012); mean 700-900 ms -1.72, t = -2.76, p = 0.011
[partially_reproduced] medication as in the paper's code
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; $TMPDIR/venv/e/bin/python cat.py code/Step3_Plot_TF_n_ERPs.m | tr -d '\r' | grep -v '^ *$' | cut -c1-210 > s3.txt; sed -n '274,365p;372,394p' s3.txt; echo; sed -n '597,640p' s3.txt; $TMPDIR/venv/e/bin/python - <<'E'
import pickle,glob,os,numpy as np
bad=0
for f in glob.glob(os.environ['TMPDIR']+'/cache/*.pkl'):
    r=pickle.load(open(f,'rb'));o=r['order']['novel'];bad+=not (np.diff(o)>0).all()
print('recordings with novel trials out of time order',bad, 'example first/last third positions',o[:10],o[-10:])
E
```

```
ttesttype='within';
[Corrected_P] = Run_Thresh_1D(TEMP1,TEMP2,site,ttesttype);
plot(tx2disp,-1.*Pline(2)*[NaN*ones(1,250),Corrected_P],'r','linewidth',2);  clear H P CI STATS TEMP*;
TEMP1=squeeze(CTL.TRI.Novelty(:,1,:,:)-CTL.TRI.Novelty(:,3,:,:));
TEMP2=0*TEMP1;
ttesttype='within';
[Corrected_P] = Run_Thresh_1D(TEMP1,TEMP2,site,ttesttype);
plot(tx2disp,-1.*Pline(3)*[NaN*ones(1,250),Corrected_P],'b','linewidth',2);  clear H P CI STATS TEMP*;
subplot(3,1,2); hold on
plot(tx2disp,squeeze(mean(ON.TRI.Novelty(:,1,site,:))),'k','linewidth',2);
plot(tx2disp,squeeze(mean(ON.TRI.Novelty(:,3,site,:))),'k:','linewidth',2);
plot(tx2disp,squeeze(mean(CTL.TRI.Novelty(:,1,site,:))),'b','linewidth',2);
plot(tx2disp,squeeze(mean(CTL.TRI.Novelty(:,3,site,:))),'b:','linewidth',2);
legend({'ON 1','ON 3','CTL 1','CTL 3'})
plot([-500 1000],[0 0],'k:'); plot([0 0],[-4 4],'k:');
plot([325 325],[2.5 3.5],'m'); plot([375 375],[2.5 3.5],'m');
set(gca,'ylim',[-4 4]);
subplot(3,1,3); hold on
plot(tx2disp,squeeze(mean(OFF.TRI.Novelty(:,1,site,:))),'r','linewidth',2);
plot(tx2disp,squeeze(mean(OFF.TRI.Novelty(:,3,site,:))),'r:','linewidth',2);
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/d.py <<'E'
#%% code f3a tag=claim:fig3a-novel-low-frequency-itpc
BAND = (o.FREQS >= 2) & (o.FREQS <= 4)
BAND_CODE = (o.FREQS_CODE >= 2) & (o.FREQS_CODE <= 4)
def phase(group, r, part=0, width="paper", idx=None):
    """ITPC at FCz of novel trials: people x frequency x time. part 0 all trials, 1 to 3 the thirds."""
    idx = rows(group, r, part > 0) if idx is None else idx
    return np.stack([records[recording(group, i, r)]["itpc"][r.blink, width][part] for i in idx]).astype(float)
def itpc_peak(groups, width="paper"):
    fr, band = (o.FREQS, BAND) if width == "paper" else (o.FREQS_CODE, BAND_CODE)
    def fn(r, rng=None):
        m = np.concatenate([phase(g_, r, 0, width) for g_ in groups]).mean(0)
        i, j = np.unravel_index(m.argmax(), m.shape)
        b = m[band].mean(1).max()
        out = "R" if 1.8 <= fr[i] <= 4.4 else "P" if m[band].max() > m.max() / 2 else "N"
        return out, f"maximum {m.max():.3f} at {fr[i]:.2f} Hz, {T0[j]} ms; largest value in 2-4 Hz {m[band].max():.3f}, time-average there {b:.3f}; map from {m.min():.3f} to {m.max():.3f}"
    return fn
judge("fig3a-novel-low-frequency-itpc", itpc_peak(["CTL"]), seeded=False)
print("reading (b), all sessions ->", itpc_peak(["CTL", "ON", "OFF"])(MAIN))
print("variant, code's wavelet width, controls ->", itpc_peak(["CTL"], "code")(MAIN), "| all sessions ->", itpc_peak(["CTL", "ON", "OFF"], "code")(MAIN))
fig, ax = plt.subplots(1, 3, figsize=(15, 3.6))
for a, g_ in zip(ax, ("CTL", "ON", "OFF")):
    m = phase(g_, MAIN).mean(0)
    h = a.pcolormesh(T0, o.FREQS, m, vmin=0, vmax=.5, shading="auto"); a.set(yscale="log", title=f"{g_}, ITPC of novel trials at FCz (max {m.max():.2f})", xlabel="ms", ylabel="Hz"); fig.colorbar(h)
plt.show()
#%% code f3helpers
def in_band(q, sign, band, only_sig=True):
    return any((c["sig"] or not only_sig) and (np.sign(q["t"][c["where"] & band[:, None]]) == sign).any() for c in q["clusters"])
def describe(q, fr):
    out = []
    for c in q["clusters"][:3]:
        f_, t_ = np.where(c["where"])
        out.append(f"{fr[f_.min()]:.1f}-{fr[f_.max()]:.1f} Hz, {T0[t_.min()]}-{T0[t_.max()]} ms, {'+' if q['t'][c['where']].sum() > 0 else '-'}, mass {c['mass']:.0f}, p = {c['p']:.3f}{' *' if c['sig'] else ''}")
    return f"threshold {q['thr']:.0f}; largest clusters: " + ("; ".join(out) or "none")
def drop_test(group, against=None, width="paper", n_perm=5000, scheme="code", kind=None):
    """First minus last third of ITPC, against zero change (paired) or between groups."""
    def fn(r, rng):
        a1, a3 = phase(group, r, 1, width), phase(group, r, 3, width)
        if against is None:
            q = s.cluster_test(a1, a3, "within", rng, n_perm, scheme)
        else:
            q = s.cluster_test(a1 - a3, phase(against, r, 1, width) - phase(against, r, 3, width), kind or "between", rng, n_perm, scheme)
        return q
    return fn
def third_sizes(r):
    return {g_: [f"{min(v)}-{max(v)}" for v in zip(*[[len(p) for p in o.tertiles(records[recording(g_, i, r)]["n"]["novel"])] for i in rows(g_, r, True)])] for g_ in ("CTL", "ON", "OFF")}
print("novel trials in the first, middle and last third, range over people:", third_sizes(MAIN))
n_ = np.array([len(p) for g_ in ("CTL", "ON", "OFF") for i in rows(g_, MAIN, True) for p in o.tertiles(records[recording(g_, i, MAIN)]["n"]["novel"])])
print(f"share of thirds with 9 or 10 trials: {100 * np.isin(n_, [9, 10]).mean():.0f}% (the paper: 95% of participants)")
#%% code f3bctl tag=claim:fig3b-controls-itpc-declines
def ctl_drop(r, rng, **kw):
    fr, band = (o.FREQS_CODE, BAND_CODE) if kw.get("width") == "code" else (o.FREQS, BAND)
    q = drop_test("CTL", **kw)(r, rng)
    out = "R" if in_band(q, 1, band) else "P" if in_band(q, 1, band, False) else "N"
    return out, f"CTL, first minus last third: {describe(q, fr)}; in 2-4 Hz t from {q['t'][band].min():.2f} to {q['t'][band].max():.2f}, p<=.05 with first higher at {int((q['t'][band] >= q['crit']).sum())} and last higher at {int((q['t'][band] <= -q['crit']).sum())} of {q['t'][band].size} points"
judge("fig3b-controls-itpc-declines", ctl_drop)
SEED = lambda c: o.rng_for(c)
print("variant, code's width ->", ctl_drop(MAIN, SEED("fig3b-controls-itpc-declines"), width="code"))
print("variant, 1000 permutations ->", ctl_drop(MAIN, SEED("fig3b-controls-itpc-declines"), n_perm=1000)[0])
print("variant, signs flipped within people ->", ctl_drop(MAIN, SEED("fig3b-controls-itpc-declines"), scheme="pairs"))
#%% code f3bpd tag=claim:fig3b-pd-itpc-no-change
def pd_drop(r, rng, **kw):
    fr = o.FREQS_CODE if kw.get("width") == "code" else o.FREQS
    q = {g_: drop_test(g_, **kw)(r, rng) for g_ in ("ON", "OFF")}
    hit = any(c["sig"] for v in q.values() for c in v["clusters"])
    return ("N" if hit else "R"), "\n    ".join(f"{g_}: {describe(v, fr)}" for g_, v in q.items())
judge("fig3b-pd-itpc-no-change", pd_drop)
print("variant, code's width ->", *pd_drop(MAIN, SEED("fig3b-pd-itpc-no-change"), width="code"))
print("variant, signs flipped within people ->", *pd_drop(MAIN, SEED("fig3b-pd-itpc-no-change"), scheme="pairs"))
#%% code f3c tag=claim:fig3c-ctl-off-itpc-change
def versus(group):
    def fn(r, rng, **kw):
        fr, band = (o.FREQS_CODE, BAND_CODE) if kw.get("width") == "code" else (o.FREQS, BAND)
        if kw.get("kind") == "within":                       # needs equal rows
            r = replace(r, short=True)
        q = drop_test("CTL", group, **kw)(r, rng)
        txt = f"(first minus last) CTL minus {group}: {describe(q, fr)}; in 2-4 Hz t from {q['t'][band].min():.2f} to {q['t'][band].max():.2f}, p<=.05 with CTL higher at {int((q['t'][band] >= q['crit']).sum())} of {q['t'][band].size} points"
        return in_band(q, 1, band), in_band(q, 1, band, False), txt
    return fn
def f3c(r, rng, **kw):
    a_, b_, txt = versus("OFF")(r, rng, **kw)
    return ("R" if a_ else "P" if b_ else "N"), txt
judge("fig3c-ctl-off-itpc-change", f3c)
for lab, kw in (("code's width", dict(width="code")), ("code's paired test", dict(kind="within")), ("code's width and paired test", dict(width="code", kind="within"))):
    print(f"variant, {lab} ->", *f3c(MAIN, SEED("fig3c-ctl-off-itpc-change"), **kw))
#%% code f3d tag=claim:fig3d-ctl-on-itpc-uncorrected
def f3d(r, rng, **kw):
    a_, b_, txt = versus("ON")(r, rng, **kw)
    return ("P" if a_ else "R" if b_ else "N"), txt
judge("fig3d-ctl-on-itpc-uncorrected", f3d)
for lab, kw in (("code's width", dict(width="code")), ("code's paired test", dict(kind="within")), ("code's width and paired test", dict(width="code", kind="within"))):
    print(f"variant, {lab} ->", *f3d(MAIN, SEED("fig3d-ctl-on-itpc-uncorrected"), **kw))
#%% code f4ab tag=claim:fig4ab-pca-factors
FRONT, BACK = {"Fz", "FCz", "Cz"}, {"CPz", "Pz", "POz"}
def factors(r, n_keep=7):
    e = {g_: erp(g_, "novel", r) for g_ in ("CTL", "ON", "OFF")}
    load, var, x = s.temporal_pca(np.concatenate([v.reshape(-1, o.T.size) for v in e.values()]), n_keep)
    grand = x.reshape(75, 60, -1).mean(0)
    info = []
    for k in range(n_keep):
        w_ = grand * load[:, k]
        jf, jp = int(w_[FZ].argmax()), int(w_[PZ].argmax())
        info.append(dict(k=k, peak=int(o.T[load[:, k].argmax()]), p3a=float(load[PEAK, k].max() / load[:, k].max()),
                         front=name[int(w_[:, jf].argmax())], t_front=int(o.T[jf]), back=name[int(w_[:, jp].argmax())], t_back=int(o.T[jp])))
    return load, var, info
def match(info, inside):
    """Best match: P3a-like, novelty-P3-like, P3b-like factor (in the claim's order), or two of the three."""
    p3a_ = [i for i in info if (325 <= i["peak"] <= 375 if inside else i["p3a"] >= .5) and i["front"] in FRONT]
    best = None
    for a in p3a_ or [None]:
        t_ = a["peak"] if a else 325
        late = [i for i in info if i is not a and i["peak"] > t_]
        backs, fronts = [i for i in late if i["back"] in BACK and i["peak"] <= 1000] or [None], [i for i in late if i["front"] in FRONT and i["peak"] <= 1000] or [None]
        for b in backs:
            for f_ in fronts:
                if b is not None and b is f_:
                    continue
                n_, order = sum(x is not None for x in (a, b, f_)), bool(b and f_ and f_["peak"] < b["peak"])
                if best is None or (n_, order) > best[0]:
                    best = ((n_, order), a, f_, b)
    return best
def pca_claim(r, rng=None, n_keep=7):
    load, var, info = factors(r, n_keep)
    txt = [f"factor {i['k'] + 1}: loading peaks at {i['peak']} ms, in 325-375 ms {i['p3a']:.2f} of its maximum; map at Fz peak ({i['t_front']} ms) largest at {i['front']}, at Pz peak ({i['t_back']} ms) largest at {i['back']}" for i in info]
    res = {}
    for lab, ins in (("(a) peak inside", True), ("(b) half maximum", False)):
        m = match(info, ins)
        res[lab] = "R" if m[0] == (3, True) else "P" if m[0][0] >= 2 else "N"
        txt.append(f"{lab}: {res[lab]}; P3a-like {m[1] and m[1]['k'] + 1}, novelty-P3-like {m[2] and m[2]['k'] + 1}, P3b-like {m[3] and m[3]['k'] + 1}")
    return max(res.values(), key="NPR".index), f"explained {np.round(100 * var, 1)}%\n    " + "\n    ".join(txt)
judge("fig4ab-pca-factors", pca_claim, seeded=False)
print("variant, ten factors as in Step7 ->", *pca_claim(MAIN, n_keep=10))
load, var, info = factors(MAIN)
fig, ax = plt.subplots(figsize=(8, 3.4))
for k in range(7):
    ax.plot(o.T, load[:, k], label=f"factor {k + 1} ({100 * var[k]:.0f}%)")
ax.axvspan(325, 375, color="c", alpha=.2); ax.axvspan(400, 700, color="m", alpha=.08); ax.legend(fontsize=7); ax.set(xlabel="ms", ylabel="scaled loading"); plt.show()
#%% code f4c tag=claim:fig4c-habituation-not-one-component
def pca_change(r, rng=None, n_keep=7):
    load, var, info = factors(r, n_keep)
    m = max((match(info, ins) for ins in (True, False)), key=lambda v: v[0])
    d = {}
    for g_ in ("ON", "OFF", "CTL"):
        idx = rows(g_, r, True)
        z = [erp(g_, "novel", r, p, idx=idx) for p in (0, 2)]
        d[g_] = (z[1] - z[1].mean(-1, keepdims=True)) - (z[0] - z[0].mean(-1, keepdims=True))
    ok, txt = [], []
    for lab, f_ in (("P3a-like", m[1]), ("novelty-P3-like", m[2]), ("P3b-like", m[3])):
        if f_ is None:
            txt.append(f"{lab}: no factor"); ok.append(False); continue
        w_ = {g_: window(v * load[:, f_["k"]], 400, 700) for g_, v in d.items()}
        same, sig_, row = [], [], []
        for g_ in ("ON", "OFF"):
            t_, p_v = stats.ttest_ind(w_[g_], w_["CTL"])
            v = window(d[g_], 400, 700).mean(0)[FZ] - window(d["CTL"], 400, 700).mean(0)[FZ]
            good = [np.sign(t_[k]) == np.sign(v) for k in (FZ, FCZ)]
            same.append(good[0]); sig_.append(any(p_v[k] < .05 and x for k, x in zip((FZ, FCZ), good)))
            row.append(f"{g_}-CTL Fz t = {t_[FZ]:.2f}, p = {p_v[FZ]:.3f}; FCz t = {t_[FCZ]:.2f}, p = {p_v[FCZ]:.3f}")
        ok.append(all(same) and any(sig_))
        txt.append(f"{lab} (factor {f_['k'] + 1}, peak {f_['peak']} ms): holds {ok[-1]}; " + "; ".join(row))
    return "NPR"[sum(ok[1:])], "\n    ".join(txt)
judge("fig4c-habituation-not-one-component", pca_change, seeded=False)
print("variant, ten factors as in Step7 ->", *pca_change(MAIN, n_keep=10))
E
cd - >/dev/null; $TMPDIR/venv/e/bin/python $TMPDIR/nb/run.py d f3a f4ab f4c > $TMPDIR/nb/d1.out 2>&1 &
cd  for x in f3bctl f3bpd f3c f3d; do [ $x = f3d ] && y="f3c f3d" || y=$x; $TMPDIR/venv/e/bin/python $TMPDIR/nb/run.py d f3a f3helpers $x > $TMPDIR/nb/d_$x.out 2>&1 & done; wait
sed -n '/#### f3a/,$p' $TMPDIR/nb/d1.out | cut -c1-700; for x in f3bctl f3bpd f3c f3d; do sed -n "/#### f3helpers/,\$p" $TMPDIR/nb/d_$x.out| cut -c1-800; done; date -u
```

```
/bin/bash: line 165: cd: OLDPWD not set
######## f3a
[reproduced] main: VEOG rule
    maximum 0.483 at 2.41 Hz, 350 ms; largest value in 2-4 Hz 0.483, time-average there 0.304; map from 0.109 to 0.483
[reproduced] O1(b): template rule
    maximum 0.481 at 2.61 Hz, 338 ms; largest value in 2-4 Hz 0.481, time-average there 0.305; map from 0.112 to 0.481
[reproduced] medication as in the paper's code
    maximum 0.483 at 2.41 Hz, 350 ms; largest value in 2-4 Hz 0.483, time-average there 0.304; map from 0.109 to 0.483
[reproduced] cut recording kept for change
    maximum 0.483 at 2.41 Hz, 350 ms; largest value in 2-4 Hz 0.483, time-average there 0.304; map from 0.109 to 0.483
--> fig3a-novel-low-frequency-itpc: reproduced; readings that differ: none
reading (b), all sessions -> ('R', 'maximum 0.444 at 2.41 Hz, 302 ms; largest value in 2-4 Hz 0.444, time-average there 0.310; map from 0.141 to 0.444')
variant, code's wavelet width, controls -> ('R', 'maximum 0.487 at 2.45 Hz, 328 ms; largest value in 2-4 Hz 0.487, time-average there 0.301; map from 0.109 to 0.487') | all sessions -> ('R', 'maximum 0.448 at 2.26 Hz, 316 ms; largest value in 2-4 Hz 0.448, time-average there 0.307; map from 0.139 to 0.448')
(0.1s)

######## f4ab
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/run.py", line 12, in <module>
    t=time.time(); print(f'\n######## {n}',flush=True); exec(compile(b,n,'exec'),ns); print(f'({time.time()-t:.1f}s)',flush=True)
                                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit.py <<'E'
import os
d=os.environ['TMPDIR']+'/nb/'
a=open(d+'a.py').read()
a=a.replace('''    short: bool = False        # use the cut recording in analyses of change over trials
''','''    short: str = "whole"       # the cut recording: used in whole-condition averages only ("whole"),
                               # also in analyses of change ("always"), or nowhere ("never")
''')
a=a.replace('''            "cut recording kept for change": Reading(short=True)}
''','''            "cut recording kept for change": Reading(short="always")}
WHOLE = {k: v for k, v in READINGS.items() if v.short == "whole"} | {"cut recording left out": Reading(short="never")}
''')
a=a.replace('''    return [i for i in range(25) if not (change and not r.short and recording(group, i, r) == SHORT)]''','''    out = r.short == "never" or (change and r.short == "whole")
    return [i for i in range(25) if not (out and recording(group, i, r) == SHORT)]''')
i=a.index('def judge(');j=a.index('#%% code sanity')
a=a[:i]+'''_TASK = {}


def _run(job):
    r, claim, offset = job
    return _TASK["fn"](r, o.rng_for(claim, offset))


def judge(claim, fn, readings=READINGS, seeded=True):
    """Apply fn(reading, rng) -> (R|P|N, text) under every reading, and the main one under five seeds."""
    keys, vals = list(readings), list(readings.values())
    jobs = [(r, claim, 0) for r in vals] + ([(vals[0], claim, x) for x in SEEDS[1:]] if seeded else [])
    _TASK["fn"] = fn
    if seeded:
        with ProcessPoolExecutor(4, mp_context=get_context("fork")) as ex:
            res = list(ex.map(_run, jobs))
    else:
        res = [_run(j) for j in jobs]
    for k, (q, txt) in zip(keys, res):
        print(f"[{SHORTNAME[q]}] {k}\\n    {txt}")
    main = res[0][0]
    if seeded:
        print("main reading under the four further seeds:")
        for x, (q, txt) in zip(SEEDS[1:], res[len(keys):]):
            print(f"  [{SHORTNAME[q]}] seed + {x}" + (f"\\n    {txt}" if q != main else ""))
        SENSITIVE[claim] = any(q != main for q, _ in res[len(keys):])
    OUT[claim] = SHORTNAME[main]
    DIFFER[claim] = [f"{k}: {SHORTNAME[q]}" for k, (q, _) in zip(keys, res) if q != main]
    print(f"--> {claim}: {OUT[claim]}; readings that differ: {DIFFER[claim] or 'none'}")


'''+a[j:]
a=a.replace('from dataclasses import dataclass, replace\n','from dataclasses import dataclass, replace\nfrom multiprocessing import get_context\n')
a=a.replace('SEEDS = [0,','PEAK, MEAN = (o.T >= 325) & (o.T <= 375), (o.T >= 324) & (o.T <= 376)   # P3a: Methods, Step3\nSEEDS = [0,')
open(d+'a.py','w').write(a)
b=open(d+'b.py').read()
b=b.replace('PEAK, MEAN = (o.T >= 325) & (o.T <= 375), (o.T >= 324) & (o.T <= 376)\n','')
b=b.replace('("fig1-standard-enhanced-in-pd", fig1_standard)','("fig1-standard-enhanced-in-pd", fig1_standard, WHOLE)').replace('("fig1-novel-enhanced-on", fig1_novel)','("fig1-novel-enhanced-on", fig1_novel, WHOLE)')
b=b.replace('fig1_topo, seeded','fig1_topo, WHOLE, seeded').replace('p3a_low, seeded','p3a_low, WHOLE, seeded').replace('p3a_high, seeded','p3a_high, WHOLE, seeded').replace('for k, r in READINGS.items():\n    print("variant, mean','for k, r in WHOLE.items():\n    print("variant, mean')
b=b.replace('t(48) = {t_:.2f}','t = {t_:.2f}')
# paired ON-OFF whole condition needs same rows
b=b.replace('''    sets = {"standard FCz": (erp("ON", "standard", r)[:, FCZ]''','''    whole = [i for i in rows("ON", r) if i in rows("OFF", r)]
    sets = {"standard FCz": (erp("ON", "standard", r)[:, FCZ]''')
open(d+'b.py','w').write(b)
dd=open(d+'d.py').read()
dd=dd.replace('SEED = lambda c: o.rng_for(c)\n','').replace('def in_band(','SEED = o.rng_for\ndef in_band(').replace('r = replace(r, short=True)','r = replace(r, short="always")')
dd=dd.replace('itpc_peak(["CTL"]), seeded','itpc_peak(["CTL"]), WHOLE, seeded').replace('pca_claim, seeded','pca_claim, WHOLE, seeded')
i=dd.index('def f3c(');v=dd.index('def versus(group):');w=dd.index('def f3c(')
ver=dd[v:w];dd=dd[:v]+dd[w:];k=dd.index('def third_sizes');dd=dd[:k]+ver+dd[k:]
dd=dd.replace('x=x','x=x')
dd=dd.replace('grand = x.reshape(75, 60, -1).mean(0)','grand = x.reshape(-1, 60, x.shape[1]).mean(0)')
open(d+'d.py','w').write(dd)
E
python3 $TMPDIR/w/edit.py
cat > $TMPDIR/nb/e.py <<'E'
#%% code clshelpers
CI = {"standard": 0, "target": 1, "novel": 2}
def _spectra(job):
    k, blink = job
    q = records[k]
    return {c: s.spectrum(np.einsum("ij,njt->nit", q["P"][blink], q["trials"][c])).astype(np.float32) for c in o.CONDS}
with ProcessPoolExecutor(4, mp_context=get_context("fork")) as ex:
    jobs = [(k, b) for b in o.BLINK for k in records]
    SPEC = dict(zip(jobs, ex.map(_spectra, jobs, chunksize=4)))      # trial x site x coefficient, twice the FFT amplitude
HZ = np.arange(50) * 100 / 76
print(f"FFT coefficients: {HZ[1]:.2f} Hz apart; numbers 1 to 50 are 0 to {HZ[-1]:.1f} Hz, those from number {int((HZ <= 50).sum()) + 1} on lie past the 50 Hz Nyquist limit and mirror lower ones")
m = SPEC["sub-001_ses-01", "veog"]["novel"][0, 0]
print("coefficient 40 equals coefficient 38 (mirror):", bool(np.isclose(m[39], m[37], rtol=1e-4)))
def choose_trials(r, rng, strict=False, code_order=False):
    """Shared method G: 30 random standards, then every condition of a matched set cut to the smallest count.

    The pair of the cut recording is matched without it (its OFF and CTL sets), and ON against CTL is cut to
    its few trials apart; strict=True cuts the whole set to it, as the code's rule read literally does.
    Returns {(contrast group, set, pair, condition): trial numbers in order of time}, and the counts."""
    out, count = {}, {}
    for i in range(25):
        recs = {g_: records[recording(g_, i, r)] for g_ in ("ON", "OFF", "CTL")}
        have = {(g_, c): np.arange(q["n"][c]) for g_, q in recs.items() for c in o.CONDS}
        for g_ in recs:
            have[g_, "standard"] = rng.permutation(have[g_, "standard"])[:30]
        cut_group = next((g_ for g_ in ("ON", "OFF") if recording(g_, i, r) == SHORT), None)
        use = [g_ for g_ in recs if strict or g_ != cut_group]
        n_ = min(len(have[g_, c]) for g_ in use for c in o.CONDS)
        count[i] = n_
        pick = {}
        for g_ in recs:
            for c in o.CONDS:
                v = have[g_, c]
                pick[g_, c] = v if len(v) <= n_ else rng.permutation(v)[:n_]
                if not code_order or c != "novel":
                    pick[g_, c] = np.sort(pick[g_, c])
        for con in ("ON", "OFF"):
            m_ = min(len(pick[con, c]) for c in o.CONDS) if con == cut_group else n_
            for g_ in (con, "CTL"):
                for c in o.CONDS:
                    v = pick[g_, c]
                    v = v if len(v) == m_ else np.sort(rng.permutation(v)[:m_])
                    out[con, g_, i, c] = v
    return out, count
def feature_set(con, r, pick, cond="novel", part="all", power=False, diff="a"):
    """Patient and control features (pairs x 60 x 50) for one contrast. part: all, 0, 1, 2 or "diff"."""
    idx = rows(con, r, part != "all")
    f = (lambda v: v**2) if power else (lambda v: v)
    res = []
    for g_ in (con, "CTL"):
        x = []
        for i in idx:
            k, sel = recording(g_, i, r), pick[con, g_, i, cond]
            th = o.tertiles(len(sel), "floor")
            sp = SPEC[k, r.blink][cond]
            if part == "all":
                x.append(f(sp[sel]).mean(0))
            elif part != "diff":
                x.append(f(sp[sel[th[part]]]).mean(0))
            elif diff == "a":
                x.append(f(sp[sel[th[2]]]).mean(0) - f(sp[sel[th[0]]]).mean(0))
            else:
                e_ = np.einsum("ij,njt->nit", records[k]["P"][r.blink], records[k]["trials"][cond][sel])
                n_ = len(th[0])
                x.append(s.spectrum(e_[th[2][:n_]] - e_[th[0]], power).mean(0) if diff == "b" else s.spectrum(e_[th[2]].mean(0) - e_[th[0]].mean(0), power))
        res.append(np.stack(x))
    return res[0], res[1], np.array(idx)
def classify(con, r, pick, **kw):
    a, b, idx = feature_set(con, r, pick, **kw)
    q = s.leave_pair_out(a, b)
    q["conf"], q["signed"], q["years"], q["n"] = np.abs(q["score"][:, 0]), q["score"][:, 0], years[idx], len(idx)
    return q
@dataclass(frozen=True)
class Class(Reading):
    power: bool = False        # O3: (a) twice the absolute value, (b) its square
    strict: bool = False       # cut the whole matched set of the cut recording to its few trials
    code_order: bool = False   # O8: tertiles from the shuffled order, as Step4 leaves it
    diff: str = "a"            # O7
CLASS = {"main: VEOG rule, amplitude": Class(), "O3(b): squared amplitude": Class(power=True), "O1(b): template rule": Class(blink="template"),
         "O1(b) and O3(b)": Class(blink="template", power=True), "medication as in the paper's code": Class(labels="mat"),
         "cut recording left out": Class(short="never"), "matched set cut to the short recording": Class(strict=True, short="always")}
THIRDS = CLASS | {"O7(b): spectrum of trial differences": Class(diff="b"), "O7(c): spectrum of the averaged difference": Class(diff="c"),
                  "O8: code's trial order": Class(code_order=True)}
counts = choose_trials(Class(), o.rng_for("fig5b-max-accuracy"))[1]
print("trials per condition after matching:", dict(sorted(Counter(counts.values()).items())), "(paper: 23 to 29, mode 28)")
#%% code f5b tag=claim:fig5b-max-accuracy
def accuracies(r, rng):
    pick, _ = choose_trials(r, rng, r.strict, r.code_order)
    return {(con, c): classify(con, r, pick, cond=c, power=r.power) for con in ("ON", "OFF") for c in o.CONDS}
def fig5b(r, rng):
    q = accuracies(r, rng)
    v = q["OFF", "novel"]
    top = max(q, key=lambda k: q[k]["acc"])
    k_ = int(round(v["acc"] / 100 * 2 * v["n"]))
    return ("R" if abs(v["acc"] - 82) <= 8.2 else "N"), (f"OFF novelty {v['acc']:.0f}% (sensitivity {v['sens']:.0f}, specificity {v['spec']:.0f}; binomial p against 50% = {stats.binomtest(k_, 2 * v['n'], .5, alternative='greater').pvalue:.4f}); "
           f"highest: {' '.join(top)} {q[top]['acc']:.0f}%; all: " + ", ".join(f"{a} {b} {x['acc']:.0f}" for (a, b), x in q.items()))
judge("fig5b-max-accuracy", fig5b, CLASS)
vals = [accuracies(Class(), o.rng_for("fig5b-max-accuracy", x))["OFF", "novel"]["acc"] for x in SEEDS]
print("OFF novelty accuracy under the five seeds:", np.round(vals, 1))
#%% code f5a tag=claim:fig5a-novelty-best-condition
def fig5a(r, rng):
    q = {k: v["acc"] for k, v in accuracies(r, rng).items()}
    best = [q[g_, "novel"] > max(q[g_, "standard"], q[g_, "target"]) for g_ in ("ON", "OFF")]
    gap = abs(q["ON", "novel"] - q["OFF", "novel"])
    return ("R" if all(best) and gap <= 8.2 else "P" if any(best) else "N"), "; ".join(f"{g_}: standard {q[g_, 'standard']:.0f}, target {q[g_, 'target']:.0f}, novelty {q[g_, 'novel']:.0f}" for g_ in ("ON", "OFF")) + f"; novelty highest ON {best[0]}, OFF {best[1]}; ON and OFF differ by {gap:.0f} points"
judge("fig5a-novelty-best-condition", fig5a, CLASS)
#%% code f5c tag=claim:fig5c-confidence-years-dx-on-only
CORR = {"Spearman": stats.spearmanr, "Pearson": stats.pearsonr}
def fig5c(r, rng):
    q = accuracies(r, rng)
    txt, grid = [], []
    for lab, f_ in CORR.items():
        v = {k: f_(x["conf"], x["years"]) for k, x in q.items()}
        up = {k: x[0] > 0 and x[1] < .05 for k, x in v.items()}
        any_ = {k: x[1] < .05 for k, x in v.items()}
        for rd, cs in (("(a)", ["novel"]), ("(b)", o.CONDS)):
            on_, off_ = any(up["ON", c] for c in cs), any(up["OFF", c] for c in cs)
            grid.append("P" if on_ and off_ else "R" if on_ else "N")
            txt.append(f"{lab} {rd}: {SHORTNAME[grid[-1]]}")
        txt.append(f"    {lab}: " + ", ".join(f"{a} {b} {x[0]:.2f} (p = {x[1]:.3f})" for (a, b), x in v.items()))
        no = {k: f_(x["conf"][x["years"] < years.max()], x["years"][x["years"] < years.max()]) for k, x in q.items()}
        sg = {k: f_(x["signed"], x["years"]) for k, x in q.items()}
        txt.append("    without the patient with most years: " + ", ".join(f"{a} {b} {x[0]:.2f} ({x[1]:.3f})" for (a, b), x in no.items()))
        txt.append("    signed score, positive = PD: " + ", ".join(f"{a} {b} {x[0]:.2f} ({x[1]:.3f})" for (a, b), x in sg.items()))
    return max(grid, key="NPR".index), "\n    ".join(txt)
judge("fig5c-confidence-years-dx-on-only", fig5c, CLASS)
#%% code f6b tag=claim:fig6b-tertiles-lower-difference-lowest
PARTS = {"first": 0, "middle": 1, "last": 2, "difference": "diff"}
def thirds(r, rng):
    pick, _ = choose_trials(r, rng, r.strict, r.code_order)
    q = {(con, "all"): classify(con, r, pick, power=r.power) for con in ("ON", "OFF")}
    q |= {(con, k): classify(con, r, pick, part=p, power=r.power, diff=r.diff) for con in ("ON", "OFF") for k, p in PARTS.items()}
    return q
line = lambda q: "; ".join(f"{g_}: " + ", ".join(f"{k} {q[g_, k]['acc']:.0f}" for k in ("all", *PARTS)) for g_ in ("ON", "OFF"))
def fig6b(r, rng):
    q = thirds(r, rng)
    m = {k: (q["ON", k]["acc"] + q["OFF", k]["acc"]) / 2 for k in ("all", *PARTS)}
    a_, b_ = np.mean([m[k] for k in ("first", "middle", "last")]) < m["all"], m["difference"] < min(m[k] for k in ("first", "middle", "last"))
    return "NPR"[a_ + b_], line(q) + "; mean: " + ", ".join(f"{k} {v:.0f}" for k, v in m.items()) + f"; thirds below all {a_}; difference below each third {b_}"
judge("fig6b-tertiles-lower-difference-lowest", fig6b, THIRDS)
#%% code f6binc tag=claim:fig6b-accuracy-increases-over-tertiles
def fig6b_rise(r, rng):
    q = thirds(r, rng)
    v = {g_: [q[g_, k]["acc"] for k in ("first", "middle", "last")] for g_ in ("ON", "OFF")}
    v["mean"] = list(np.mean([v["ON"], v["OFF"]], 0))
    rise = {k: x[2] > x[0] and x[0] <= x[1] <= x[2] for k, x in v.items()}
    up = [v[g_][2] > v[g_][0] for g_ in ("ON", "OFF")]
    a_, b_ = rise["ON"] and rise["OFF"], rise["mean"]
    return ("R" if a_ or b_ else "P" if any(up) else "N"), "; ".join(f"{k}: {x[0]:.0f}, {x[1]:.0f}, {x[2]:.0f}" for k, x in v.items()) + f"; reading (a) {a_}, (b) {b_}"
judge("fig6b-accuracy-increases-over-tertiles", fig6b_rise, THIRDS)
#%% code f6coff tag=claim:fig6c-off-correlation-grows
def conf_corr(q, g_, f_):
    v = {k: f_(q[g_, k]["conf"], q[g_, k]["years"]) for k in PARTS}
    return v, ", ".join(f"{k} {x[0]:.2f} (p = {x[1]:.3f})" for k, x in v.items())
def fig6c_off(r, rng):
    q, res, txt = thirds(r, rng), [], []
    for lab, f_ in CORR.items():
        v, t_ = conf_corr(q, "OFF", f_)
        a, b, c, d = (v[k][0] for k in PARTS)
        res.append("R" if a < b < c and c > 0 and d > 0 else "P" if c > a else "N")
        txt.append(f"{lab}: {SHORTNAME[res[-1]]}; {t_}")
    return res[0], "\n    ".join(txt)
judge("fig6c-off-correlation-grows", fig6c_off, THIRDS)
#%% code f6con tag=claim:fig6c-on-correlation-falls
def fig6c_on(r, rng):
    q, res, txt = thirds(r, rng), [], []
    for lab, f_ in CORR.items():
        v, t_ = conf_corr(q, "ON", f_)
        a, b, c, d = (v[k][0] for k in PARTS)
        res.append("R" if a > b > c else "P" if c < a else "N")
        txt.append(f"{lab}: {SHORTNAME[res[-1]]}; {t_}")
    return res[0], "\n    ".join(txt)
judge("fig6c-on-correlation-falls", fig6c_on, THIRDS)
E
cat > $TMPDIR/nb/f.py <<'E'
#%% code f7run
CONTRASTS = [("OFF", "all"), ("ON", "all"), ("OFF", 2), ("ON", 2)]            # Step8: all novel trials, and the last third
CNAME = {c: f"{c[0]}-CTL, {'all novel trials' if c[1] == 'all' else 'last third'}" for c in CONTRASTS}
F7 = "fig7-about-thirty-features"
def _reduce_job(job):
    r, offset, con, reps = job
    pick, _ = choose_trials(r, o.rng_for(F7, offset), r.strict, r.code_order)
    a, b, _i = feature_set(con[0], r, pick, part=con[1], power=r.power)
    base = int(o.rng_for(F7, offset, second=1).integers(2**31))
    return s.reduce_features(a, b, [[base, CONTRASTS.index(con), k] for k in reps])
def reduce_all(settings, n_rep=50, block=10):
    """{setting: {contrast: (masks, accuracy with all features, accuracy after)}}"""
    jobs = [(k, r, x, con, range(lo, min(lo + block, n_rep))) for k, (r, x) in settings.items() for con in CONTRASTS for lo in range(0, n_rep, block)]
    with ProcessPoolExecutor(4, mp_context=get_context("fork")) as ex:
        res = list(ex.map(_reduce_job, [j[1:] for j in jobs]))
    out = {}
    for k in settings:
        out[k] = {}
        for con in CONTRASTS:
            v = [x for j, x in zip(jobs, res) if j[0] == k and j[3] == con]
            out[k][con] = (np.concatenate([x[0] for x in v]).reshape(-1, 60, 50), v[0][1], np.concatenate([x[2] for x in v]))
    return out
t = time.time()
F7SET = {k: (r, 0) for k, r in CLASS.items()} | {"O8: code's trial order": (Class(code_order=True), 0)} | {f"seed + {x}": (Class(), x) for x in SEEDS[1:]}
MASKS = reduce_all(F7SET)
print(f"{len(F7SET)} settings x 4 contrasts x 50 repeats x 3000 features in {(time.time() - t) / 60:.1f} min")
def judge7(claim, fn):
    res = {k: fn(MASKS[k]) for k in F7SET}
    main = next(iter(res.values()))[0]
    for k, (q, txt) in res.items():
        print(f"[{SHORTNAME[q]}] {k}\n    {txt}")
    SENSITIVE[claim] = any(q != main for k, (q, _) in res.items() if k.startswith("seed"))
    OUT[claim] = SHORTNAME[main]
    DIFFER[claim] = [f"{k}: {SHORTNAME[q]}" for k, (q, _) in res.items() if q != main and not k.startswith("seed")]
    print(f"--> {claim}: {OUT[claim]}; sensitive to the seed: {SENSITIVE[claim]}; readings that differ: {DIFFER[claim] or 'none'}")
#%% code f7n tag=claim:fig7-about-thirty-features
def n_features(m):
    k = {c: v[0].sum((1, 2)) for c, v in m.items()}
    med = {c: float(np.median(x)) for c, x in k.items()}
    all_ = float(np.median(np.concatenate(list(k.values()))))
    ok = [abs(x - 30) <= 5 for x in med.values()]
    return ("R" if all(ok) or abs(all_ - 30) <= 5 else "P" if any(ok) else "N"), f"(b) median over 200 repeats {all_:.1f} ({100 * all_ / 3000:.1f}% of 3000); (a) " + "; ".join(
        f"{CNAME[c]}: {med[c]:.1f} (quartiles {np.percentile(k[c], 25):.0f} to {np.percentile(k[c], 75):.0f}), accuracy {100 * m[c][1]:.0f}% with all, median {100 * np.median(m[c][2]):.0f}% after" for c in m)
judge7(F7, n_features)
#%% code f7delta tag=claim:fig7-delta-most-discriminating
BANDS = {"delta": slice(0, 4), "theta": slice(4, 8), "alpha": slice(8, 12), "beta": slice(12, 30), "gamma": slice(30, 50)}
TRUE = {"delta": (0, 4), "theta": (4, 8), "alpha": (8, 12), "beta": (12, 30), "gamma": (30, 50.01)}
def delta(m, true=False):
    n_, txt = 0, []
    for c, v in m.items():
        p_ = v[0].mean((0, 1))
        b = {k: p_[(HZ >= lo) & (HZ < hi)].mean() for k, (lo, hi) in TRUE.items()} if true else {k: p_[x].mean() for k, x in BANDS.items()}
        n_ += max(b, key=b.get) == "delta"
        txt.append(f"{CNAME[c]}: " + ", ".join(f"{k} {100 * x:.2f}%" for k, x in b.items()))
    return ("R" if n_ == 4 else "P" if n_ >= 2 else "N"), f"delta highest in {n_} of 4\n    " + "\n    ".join(txt)
judge7("fig7-delta-most-discriminating", delta)
print("variant, bands by true frequency ->", *delta(MASKS[next(iter(F7SET))], True))
#%% code f7mid tag=claim:fig7-midline-features
MID = [name.index(x) for x in ("Fz", "FCz", "Cz", "CPz", "Pz", "POz")]
def midline(m):
    n_, txt = 0, []
    for c, v in m.items():
        p_ = v[0][:, :, :4].mean((0, 2))
        a, b = p_[MID].mean(), np.delete(p_, MID).mean()
        n_ += a > b
        top = np.argsort(-p_)[:6]
        txt.append(f"{CNAME[c]}: midline {100 * a:.2f}%, others {100 * b:.2f}%; Fz {100 * p_[FZ]:.2f}, Cz {100 * p_[name.index('Cz')]:.2f}, Pz {100 * p_[PZ]:.2f}; highest {', '.join(f'{name[k]} {100 * p_[k]:.1f}' for k in top)}")
    return ("R" if n_ == 4 else "P" if n_ >= 2 else "N"), f"midline higher in {n_} of 4\n    " + "\n    ".join(txt)
judge7("fig7-midline-features", midline)
E
P=$TMPDIR/venv/e/bin/python; N=$TMPDIR/nb
sed -i "s/for f in \['a'\]+sys.argv\[1\].split(',')/for f in ['a']+sys.argv[1].split(',')/; s/(f=='a' or not only or n in only)/(f=='a' or not only or n in only or n.endswith('helpers'))/" $N/run.py
date -u
$P $N/run.py d f4ab f4c > $N/d1.out 2>&1 & $P $N/run.py e f5b f5a f5c f6b f6binc f6coff f6con > $N/e.out 2>&1 & wait
date -u; sed -n '/#### f4ab/,$p' $N/d1.out | cut -c1-420; sed -n '/#### clshelpers/,$p' $N/e.out | cut -c1-520
```

```
Thu Dec 31 11:30:37 UTC 2026
Thu Dec 31 11:30:43 UTC 2026
######## f4ab
[reproduced] main: VEOG rule
    explained [24.2 21.8  7.   6.3  4.   3.1  2.3]%
    factor 1: loading peaks at 680 ms, in 325-375 ms 0.02 of its maximum; map at Fz peak (132 ms) largest at FCz, at Pz peak (676 ms) largest at Pz
    factor 2: loading peaks at 364 ms, in 325-375 ms 1.00 of its maximum; map at Fz peak (374 ms) largest at FCz, at Pz peak (148 ms) largest at FC3
    factor 3: loading peaks at 510 ms, in 325-375 ms 0.18 of its maximum; map at Fz peak (442 ms) largest at Fz, at Pz peak (600 ms) largest at Pz
    factor 4: loading peaks at 236 ms, in 325-375 ms 0.21 of its maximum; map at Fz peak (292 ms) largest at FC6, at Pz peak (378 ms) largest at Oz
    factor 5: loading peaks at 1038 ms, in 325-375 ms -0.18 of its maximum; map at Fz peak (1432 ms) largest at CPz, at Pz peak (1428 ms) largest at CPz
    factor 6: loading peaks at -482 ms, in 325-375 ms -0.14 of its maximum; map at Fz peak (-104 ms) largest at Fz, at Pz peak (338 ms) largest at Oz
    factor 7: loading peaks at 850 ms, in 325-375 ms 0.29 of its maximum; map at Fz peak (366 ms) largest at FCz, at Pz peak (836 ms) largest at Pz
    (a) peak inside: R; P3a-like 2, novelty-P3-like 3, P3b-like 1
    (b) half maximum: R; P3a-like 2, novelty-P3-like 3, P3b-like 1
[reproduced] O1(b): template rule
    explained [23.7 21.6 10.4  6.1  5.3  2.8  2.1]%
    factor 1: loading peaks at 784 ms, in 325-375 ms 0.03 of its maximum; map at Fz peak (1048 ms) largest at FC4, at Pz peak (776 ms) largest at Pz
    factor 2: loading peaks at 368 ms, in 325-375 ms 1.00 of its maximum; map at Fz peak (374 ms) largest at FCz, at Pz peak (174 ms) largest at CP1
    factor 3: loading peaks at 1032 ms, in 325-375 ms -0.04 of its maximum; map at Fz peak (1474 ms) largest at CPz, at Pz peak (1410 ms) largest at CPz
    factor 4: loading peaks at 604 ms, in 325-375 ms -0.39 of its maximum; map at Fz peak (474 ms) largest at Fz, at Pz peak (670 ms) 
[... 104 more lines not kept]
```

**Agent**

PCA factors reproduce, including the paper's order (novelty P3 before P3b). The pickling error comes from my dev runner, not the notebook, so I'll fix the runner and run the classification.

**Agent calls Bash**

```bash
N=$TMPDIR/nb; P=$TMPDIR/venv/e/bin/python; sed -i "s/^ns={'__name__':'__main__'};/ns=globals();/; s/for c in re.split/for c_ in re.split/; s/h,b=c.split/h,b=c_.split/; s/for f in \['a'\]/for f_ in ['a']/; s#/nb/{f}.py#/nb/{f_}.py#; s/(f=='a'/(f_=='a'/; s/if f=='a' and/if f_=='a' and/" $N/run.py
sed -i "s/n=h.split()\[1\]/n_=h.split()[1]/; s/n in only or n.endswith/n_ in only or n_.endswith/; s/and n in('sanity'/and n_ in('sanity'/; s/######## {n}'/######## {n_}'/; s/compile(b,n,'exec')/compile(b,n_,'exec')/; s/t=time.time(); print/t_0=time.time(); print/; s/time.time()-t:/time.time()-t_0:/" $N/run.py; cat $N/run.py | tail -9
date -u; $P $N/run.py e f5b f5a f5c f6b f6binc f6coff f6con > $N/e.out 2>&1; date -u; sed -n '/#### clshelpers/,$p' $N/e.out | cut -c1-560
```

```
def cached(files,stems,pos,workers=4): return [pickle.load(open(f,'rb')) for f in sorted(glob.glob(os.environ['TMPDIR']+'/cache/*.pkl'))]
o.process_all=cached
ns=globals();only=sys.argv[2:]
for f_ in ['a']+sys.argv[1].split(','):
    for c_ in re.split(r'^#%% ',open(os.environ['TMPDIR']+f'/nb/{f_}.py').read(),flags=re.M)[1:]:
        h,b=c_.split('\n',1); n_=h.split()[1]
        if h.startswith('code') and (f_=='a' or not only or n_ in only or n_.endswith('helpers')):
            if f_=='a' and n_ in('sanity','clock') and sys.argv[1]!='a': continue
            t_0=time.time(); print(f'\n######## {n_}',flush=True); exec(compile(b,n_,'exec'),ns); print(f'({time.time()-t_0:.1f}s)',flush=True)
Thu Dec 31 11:30:50 UTC 2026
Thu Dec 31 11:31:06 UTC 2026
######## clshelpers
FFT coefficients: 1.32 Hz apart; numbers 1 to 50 are 0 to 64.5 Hz, those from number 40 on lie past the 50 Hz Nyquist limit and mirror lower ones
coefficient 40 equals coefficient 38 (mirror): True
trials per condition after matching: {27: 1, 28: 13, 29: 11} (paper: 23 to 29, mode 28)
(1.3s)

######## f5b
[reproduced] main: VEOG rule, amplitude
    OFF novelty 84% (sensitivity 80, specificity 88; binomial p against 50% = 0.0000); highest: OFF novel 84%; all: ON standard 56, ON target 56, ON novel 68, OFF standard 80, OFF target 72, OFF novel 84
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
N=$TMPDIR/nb; P=$TMPDIR/venv/e/bin/python; sed -i 's/return "NPR"\[a_ + b_\]/return "NPR"[int(a_) + int(b_)]/' $N/e.py
date -u; $P $N/run.py e f6b f6binc f6coff f6con > $N/e2.out 2>&1; sed -n '/#### f6b/,$p' $N/e2.out | cut -c1-330
sed 's/F7SET = {k: (r, 0) for k, r in CLASS.items()}.*/F7SET = {"main": (Class(), 0)}/' $N/f.py > $N/ftest.py; $P $N/run.py e,ftest f7run f7n f7delta f7mid > $N/f.out 2>&1;  sed -n '/#### f7run/,$p' $N/f.out | cut -c1-700; date -u
```

```
Thu Dec 31 11:31:12 UTC 2026
######## f6b
[reproduced] main: VEOG rule, amplitude
    ON: all 68, first 65, middle 62, last 54, difference 42; OFF: all 80, first 64, middle 74, last 80, difference 42; mean: all 74, first 64, middle 68, last 67, difference 42; thirds below all True; difference below each third True
[reproduced] O3(b): squared amplitude
    ON: all 64, first 58, middle 65, last 56, difference 38; OFF: all 82, first 68, middle 74, last 76, difference 58; mean: all 73, first 63, middle 69, last 66, difference 48; thirds below all True; difference below each third True
[reproduced] O1(b): template rule
    ON: all 66, first 60, middle 69, last 58, difference 42; OFF: all 84, first 68, middle 74, last 80, difference 46; mean: all 75, first 64, middle 71, last 69, difference 44; thirds below all True; difference below each third True
[reproduced] O1(b) and O3(b)
    ON: all 66, first 65, middle 62, last 54, difference 48; OFF: all 82, first 68, middle 72, last 76, difference 60; mean: all 74, first 66, middle 67, last 65, difference 54; thirds below all True; difference below each third True
[reproduced] medication as in the paper's code
    ON: all 68, first 65, middle 67, last 54, difference 42; OFF: all 82, first 68, middle 72, last 82, difference 54; mean: all 75, first 66, middle 69, last 68, difference 48; thirds below all True; difference below each third True
[reproduced] cut recording left out
    ON: all 67, first 65, middle 62, last 54, difference 42; OFF: all 80, first 64, middle 74, last 80, difference 42; mean: all 73, first 64, middle 68, last 67, difference 42; thirds below all True; difference below each third True
[reproduced] matched set cut to the short recording
    ON: all 66, first 60, middle 62, last 58, difference 42; OFF: all 80, first 64, middle 74, last 80, difference 44; mean: all 73, first 62, middle 68, last 69, difference 43; thirds below all True; difference below each third True
[partially_reproduced] O7(b): spectrum of tr
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
N=$TMPDIR/nb; P=$TMPDIR/venv/e/bin/python
python3 - <<'E'
import os
p='entries/cavanagh-2018/oddball.py';s=open(p).read()
s=s.replace('''    for cut in (.1, 1.):
        y = highpass(low, FS, cut).reshape(60, n_e, n_t)
''','''    for cut in (.1, 1.):
        y = highpass(low, FS, cut).reshape(60, n_e, n_t)
        if cut == 1.:                                        # does each rule remove the blinks?
            eye = highpass(lowpass(veog[None]), FS, 1.)[0]
            fp = [pos["names"].index(c) for c in ("Fp1", "Fp2")]
            m = {"before": np.eye(60), **P}
            out["blink_r"] = {k: float(np.abs(np.corrcoef((p[fp] @ y.reshape(60, -1)).mean(0), eye)[0, 1]))
                              for k, p in m.items()}
''')
open(p,'w').write(s)
f=os.environ['TMPDIR']+'/nb/f.py';s=open(f).read()
s=s.replace('''def reduce_all(settings, n_rep=50, block=10):
    """{setting: {contrast: (masks, accuracy with all features, accuracy after)}}"""
    jobs = [(k, r, x, con, range(lo, min(lo + block, n_rep)))''','''def reduce_all(settings, block=10):
    """{setting: {contrast: (masks, accuracy with all features, accuracy after)}}"""
    jobs = [(k, r, x, con, range(lo, lo + block))''').replace('for k, (r, x) in settings.items() for con in CONTRASTS for lo','for k, (r, x, n_rep) in settings.items() for con in CONTRASTS for lo')
a=s.index('F7SET = ');b=s.index('MASKS = ')
s=s[:a]+'''KEY = {k: r for k, r in CLASS.items() if r.labels == "tsv" and r.short == "whole"}                    # O1 and O3
F7SET = ({k: (r, 0, 50) for k, r in KEY.items()} | {f"seed + {x}": (Class(), x, 50) for x in SEEDS[1:]}
         | {f"{k} (20 repeats)": (r, 0, 20) for k, r in CLASS.items() if k not in KEY} | {"O8: code's trial order (20 repeats)": (Class(code_order=True), 0, 20)})
'''+s[b:]
s=s.replace('{len(F7SET)} settings x 4 contrasts x 50 repeats x 3000 features','{len(F7SET)} settings x 4 contrasts x 50 or 20 repeats x 3000 features').replace('median over 200 repeats','median over all repeats')
open(f,'w').write(s)
E
$P $N/run.py e f5c f6coff f6con > $N/e3.out 2>&1 &
cat > $TMPDIR/w/t5.py <<'E'
import sys,time;sys.path.insert(0,'entries/cavanagh-2018')
import oddball as o,numpy as np,json
f=o.snapshot_files();pos=o.channel_positions(f)
for k in sys.argv[1:]:
    t=time.time();r=o.process(f,k+'_task-Rest',pos);print(k[-14:],{a:round(b,2) for a,b in r['blink_r'].items()},r['n_removed'],round(r['top_veog_r'],2),round(time.time()-t))
E
$P $TMPDIR/w/t5.py sub-007/ses-01/eeg/sub-007_ses-01 & $P $TMPDIR/w/t5.py sub-031/ses-01/eeg/sub-031_ses-01 & 
cat > $TMPDIR/w/ev.py <<'E'
import sys;sys.path.insert(0,'entries/cavanagh-2018')
import oddball as o,json,pandas as pd
f=o.snapshot_files()
for k in ('sub-009/ses-01/eeg/sub-009_ses-01','sub-033/ses-01/eeg/sub-033_ses-01','sub-001/ses-01/eeg/sub-001_ses-01'):
    e=o.read_tsv(f,k+'_task-Rest_events.tsv');print(k[-14:],e.groupby(['value','trial_type']).size().to_dict());print(e.tail(2).to_string())
print({x.split('_task-')[1] for x in f if '_task-' in x})
print(set(o.fetch(f[x]['url']).decode() for x in list(f) if x.endswith('events.json')))
E
$P $TMPDIR/w/ev.py; wait; sed -n '/#### f6coff/,$p' $N/e3.out | cut -c1-260; date -u
```

```
sub-009_ses-01 {('S  1', 'Eyes Open: Every 1000 ms'): 30, ('S  2', 'Eyes Open: Every 1000 ms'): 30, ('S  3', 'Eyes Closed: Every 1000 ms'): 30, ('S  4', 'Eyes Closed: Every 1000 ms'): 30, ('S200', 'Target Tone'): 10, ('S201', 'Standard Tone'): 44, ('S202', 'Novel Tone'): 9, ('boundary', 'STATUS'): 1}
              onset duration sample     trial_type response_time stim_file value
182  474.7240000000      n/a    n/a  Standard Tone           n/a       n/a  S201
183  475.8000000000      n/a    n/a    Target Tone           n/a       n/a  S200
sub-033_ses-01 {('S  1', 'Eyes Open: Every 1000 ms'): 30, ('S  2', 'Eyes Open: Every 1000 ms'): 30, ('S  3', 'Eyes Closed: Every 1000 ms'): 30, ('S  4', 'Eyes Closed: Every 1000 ms'): 31, ('S 85', 'STATUS'): 1, ('S200', 'Target Tone'): 30, ('S201', 'Standard Tone'): 136, ('S202', 'Novel Tone'): 30, ('S255', 'STATUS'): 1, ('boundary', 'STATUS'): 1}
              onset duration sample     trial_type response_time stim_file value
318  914.8420000000      n/a    n/a  Standard Tone           n/a       n/a  S201
319  916.3000000000      n/a    n/a    Target Tone           n/a       n/a  S200
sub-001_ses-01 {('S  1', 'Eyes Open: Every 1000 ms'): 30, ('S  2', 'Eyes Open: Every 1000 ms'): 30, ('S  3', 'Eyes Closed: Every 1000 ms'): 30, ('S  4', 'Eyes Closed: Every 1000 ms'): 30, ('S200', 'Target Tone'): 30, ('S201', 'Standard Tone'): 135, ('S202', 'Novel Tone'): 30, ('boundary', 'STATUS'): 1}
              onset duration sample     trial_type response_time stim_file value
314  574.6200000000      n/a    n/a  Standard Tone           n/a       n/a  S201
315  575.6900000000      n/a    n/a    Target Tone           n/a       n/a  S200
{'Rest_events.json', 'Rest_events.tsv', 'Rest_electrodes.tsv', 'Rest_eeg.fdt', 'Rest_eeg.json', 'Rest_channels.tsv', 'Rest_coordsystem.json', 'Rest_eeg.set'}
{'{\r\n  "onset": {\r\n    "Description": "Event onset",\r\n    "Units": "seconds"\r\n  },\r\n  "value": {\r\n    "Description": "Trigger Code"\r\n  }\r\n}'}
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '####' $TMPDIR/nb/e3.out; tail -5 $TMPDIR/nb/e3.out | cut -c1-300; $TMPDIR/venv/e/bin/python $TMPDIR/nb/run.py e f5c f6coff f6con > $TMPDIR/nb/e3.out 2>&1; sed -n '/#### f6coff/,$p' $TMPDIR/nb/e3.out | cut -c1-260
```

```
2:######## imports
5:######## files
93:######## process
97:######## tables
100:######## clshelpers
106:######## f5c
127:    t_0=time.time(); print(f'\n######## {n_}',flush=True); exec(compile(b,n_,'exec'),ns); print(f'({time.time()-t_0:.1f}s)',flush=True)
    return self.__get_result()
           ^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 401, in __get_result
    raise self._exception
NameError: name 'accuracies' is not defined
```

**Agent calls Bash**

```bash
sed -i 's/^CORR = .*$//' $TMPDIR/nb/e.py; sed -i 's/^#%% code f5b tag/CORR = {"Spearman": stats.spearmanr, "Pearson": stats.pearsonr}      # O6\n#%% code f5b tag/; s/^#%% code f6b tag=claim:fig6b-tertiles.*$/#%% code thirdshelpers\nTHIRDS_MARK\n&/' $TMPDIR/nb/e.py
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/nb/e.py';s=open(p).read()
a=s.index('PARTS = {"first"');b=s.index('def fig6b(r, rng)');blk=s[a:b];s=s[:a]+s[b:]
s=s.replace('THIRDS_MARK\n',blk);open(p,'w').write(s)
E
$TMPDIR/venv/e/bin/python $TMPDIR/nb/run.py e f6coff f6con > $TMPDIR/nb/e3.out 2>&1; sed -n '/#### f6coff/,$p' $TMPDIR/nb/e3.out | cut -c1-260; $TMPDIR/venv/e/bin/python $TMPDIR/nb/run.py d f3bctl f3bpd f3c f3d > $TMPDIR/nb/d2.out 2>&1;  sed -n '/#### f3bpd/,$p' $TMPDIR/nb/d2.out | grep -E '^\[|^-->|variant|^  \[|^\(|####|OFF:|ON:' | cut -c1-420;date -u
```

```
######## f6coff
[reproduced] main: VEOG rule, amplitude
    Spearman: reproduced; first 0.14 (p = 0.497), middle 0.35 (p = 0.085), last 0.52 (p = 0.007), difference 0.12 (p = 0.559)
    Pearson: reproduced; first 0.04 (p = 0.867), middle 0.37 (p = 0.069), last 0.69 (p = 0.000), difference 0.13 (p = 0.548)
[partially_reproduced] O3(b): squared amplitude
    Spearman: partially_reproduced; first 0.18 (p = 0.393), middle -0.03 (p = 0.887), last 0.53 (p = 0.007), difference 0.28 (p = 0.172)
    Pearson: partially_reproduced; first 0.25 (p = 0.236), middle -0.08 (p = 0.696), last 0.80 (p = 0.000), difference 0.76 (p = 0.000)
[reproduced] O1(b): template rule
    Spearman: reproduced; first 0.22 (p = 0.300), middle 0.34 (p = 0.097), last 0.52 (p = 0.007), difference 0.28 (p = 0.171)
    Pearson: reproduced; first 0.10 (p = 0.625), middle 0.29 (p = 0.161), last 0.70 (p = 0.000), difference 0.33 (p = 0.102)
[partially_reproduced] O1(b) and O3(b)
    Spearman: partially_reproduced; first 0.26 (p = 0.216), middle 0.06 (p = 0.781), last 0.52 (p = 0.008), difference 0.26 (p = 0.207)
    Pearson: partially_reproduced; first 0.36 (p = 0.077), middle -0.00 (p = 0.997), last 0.80 (p = 0.000), difference 0.77 (p = 0.000)
[reproduced] medication as in the paper's code
    Spearman: reproduced; first 0.18 (p = 0.393), middle 0.33 (p = 0.110), last 0.55 (p = 0.005), difference 0.06 (p = 0.780)
    Pearson: reproduced; first 0.09 (p = 0.679), middle 0.34 (p = 0.093), last 0.70 (p = 0.000), difference 0.11 (p = 0.600)
[reproduced] cut recording left out
    Spearman: reproduced; first 0.14 (p = 0.497), middle 0.35 (p = 0.085), last 0.52 (p = 0.007), difference 0.12 (p = 0.559)
    Pearson: reproduced; first 0.04 (p = 0.867), middle 0.37 (p = 0.069), last 0.69 (p = 0.000), difference 0.13 (p = 0.548)
[reproduced] matched set cut to the short recording
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
tail -4 $TMPDIR/nb/d2.out | cut -c1-500; sed -n '/#### f3helpers/,$p' $TMPDIR/nb/d2.out | grep -vE '^    ' | cut -c1-420 | head -60; $TMPDIR/venv/e/bin/python $TMPDIR/nb/run.py d f3c f3d > $TMPDIR/nb/d3.out 2>&1; sed -n '/#### f3c/,$p' $TMPDIR/nb/d3.out | cut -c1-520;date -u
```

```
^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 401, in __get_result
    raise self._exception
NameError: name 'BAND' is not defined
######## f3helpers
novel trials in the first, middle and last third, range over people: {'CTL': ['9-10', '9-10', '9-10'], 'ON': ['9-10', '9-10', '9-10'], 'OFF': ['9-10', '9-10', '9-10']}
share of thirds with 9 or 10 trials: 100% (the paper: 95% of participants)
(0.0s)

######## f3bctl
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 264, in _process_worker
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 213, in _process_chunk
  File "tables", line 75, in _run
  File "f3bctl", line 2, in ctl_drop
NameError: name 'BAND' is not defined
"""

[... 55 more lines not kept]
```

**Agent**

That was only my selective runner skipping cells other cells depend on. I'll run everything in notebook order from the cached derivatives so I have complete numbers to write from.

**Agent calls Bash**

```bash
N=$TMPDIR/nb; P=$TMPDIR/venv/e/bin/python
cat >> $N/c.py <<'E'
#%% code nullcheck
# How often does each way of permuting call a cluster significant when there is no change?
# Controls' change at Fz with each person's sign flipped at random has mean zero and the real shape of the noise.
rng = o.rng_for("fig2a-controls-habituate", second=1)
d0 = change("CTL", "novel", MAIN)[:, FZ]
hits = Counter()
for _ in range(400):
    d_ = (d0 - d0.mean(0)) * rng.choice([-1, 1], (25, 1))
    for sch in ("code", "pairs"):
        hits[sch] += any(c["sig"] for c in test(d_, None, "within", rng, 500, sch)["clusters"])
print("share of 400 simulated groups without a change that get a significant cluster:", {k: f"{v / 4:.1f}%" for k, v in hits.items()}, "(nominal 5%)")
E
(time $P $N/run.py b > $N/b.out 2>&1) 2> $N/b.t & (time $P $N/run.py d > $N/d.out 2>&1) 2>$N/d.t & wait
$P $N/run.py c nullcheck > $N/c2.out 2>&1; tail -3 $N/c2.out
cat $N/b.t $N/d.t | grep real; grep -E '^-->|Error' $N/b.out $N/d.out; grep -A12 '#### f3c' $N/d.out | cut -c1-430; sed -n '/#### f3d/,/#### f4ab/p' $N/d.out | cut -c1-430; grep -B1 -A9 'cut recording left out' $N/b.out | cut -c1-330; date -u
```

```
######## nullcheck
share of 400 simulated groups without a change that get a significant cluster: {'code': '7.2%', 'pairs': '6.0%'} (nominal 5%)
(7.6s)
real	1m53.558s
real	3m39.673s
/tmp/claude-1001/nb/b.out:--> reproduced
/tmp/claude-1001/nb/b.out:--> partially_reproduced
/tmp/claude-1001/nb/b.out:--> reproduced
/tmp/claude-1001/nb/b.out:--> reproduced
/tmp/claude-1001/nb/b.out:--> fig1-standard-enhanced-in-pd: partially_reproduced; readings that differ: none
/tmp/claude-1001/nb/b.out:--> fig1-novel-enhanced-on: reproduced; readings that differ: none
/tmp/claude-1001/nb/b.out:--> fig1-topography-frontal-midline: partially_reproduced; readings that differ: ['O1(b): template rule: reproduced']
/tmp/claude-1001/nb/b.out:--> p3a-trend-larger-in-pd: reproduced; readings that differ: none
/tmp/claude-1001/nb/b.out:--> p3a-highpass-1hz-reverses-trend: partially_reproduced; readings that differ: none
/tmp/claude-1001/nb/b.out:--> no-on-off-eeg-differences: reproduced; readings that differ: none
/tmp/claude-1001/nb/d.out:--> fig3a-novel-low-frequency-itpc: reproduced; readings that differ: none
/tmp/claude-1001/nb/d.out:--> fig3b-controls-itpc-declines: reproduced; readings that differ: none
/tmp/claude-1001/nb/d.out:--> fig3b-pd-itpc-no-change: reproduced; readings that differ: none
/tmp/claude-1001/nb/d.out:--> fig3c-ctl-off-itpc-change: reproduced; readings that differ: ['O1(b): template rule: partially_reproduced', "medication as in the paper's code: partially_reproduced"]
/tmp/claude-1001/nb/d.out:--> fig3d-ctl-on-itpc-uncorrected: reproduced; readings that differ: none
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
N=$TMPDIR/nb; P=$TMPDIR/venv/e/bin/python
python3 - <<'E'
import os
f=os.environ['TMPDIR']+'/nb/f.py';s=open(f).read()
a=s.index('KEY = ');b=s.index('MASKS = ')
s=s[:a]+'''MAINKEY = next(iter(CLASS))
F7SET = ({MAINKEY: (Class(), 0, 50)} | {f"seed + {x}": (Class(), x, 50) for x in SEEDS[1:]}
         | {f"{k} (20 repeats)": (r, 0, 20) for k, r in CLASS.items() if k != MAINKEY} | {"O8: code's trial order (20 repeats)": (Class(code_order=True), 0, 20)})
'''+s[b:]
open(f,'w').write(s)
E
date -u; $P $N/run.py e,f f7run f7n f7delta f7mid > $N/f.out 2>&1; date -u; sed -n '/#### f7run/,$p' $N/f.out | cut -c1-640
```

```
Thu Dec 31 11:39:16 UTC 2026
Thu Dec 31 11:50:40 UTC 2026
######## f7run
12 settings x 4 contrasts x 50 or 20 repeats x 3000 features in 11.3 min
(679.9s)

######## f7n
[reproduced] main: VEOG rule, amplitude
    (b) median over all repeats 30.0 (1.0% of 3000); (a) OFF-CTL, all novel trials: 16.0 (quartiles 11 to 22), accuracy 80% with all, median 82% after; ON-CTL, all novel trials: 50.0 (quartiles 38 to 61), accuracy 68% with all, median 76% after; OFF-CTL, last third: 29.0 (quartiles 21 to 39), accuracy 82% with all, median 82% after; ON-CTL, last third: 36.5 (quartiles 23 to 50), accuracy 60% with all, median 69% after
[partially_reproduced] seed + 1000
    (b) median over all repeats 24.0 (0.8% of 3000); (a) OFF-CTL, all novel trials: 20.0 (quartiles 16 to 25), accuracy 82% with all, median 82% after; ON-CTL, all novel trials: 56.5 (quartiles 42 to 75), accuracy 68% with all, median 76% after; OFF-CTL, last third: 27.0 (quartiles 22 to 34), accuracy 80% with all, median 82% after; ON-CTL, last third: 14.0 (quartiles 9 to 21), accuracy 56% with all, median 67% after
[reproduced] seed + 2000
    (b) median over all repeats 25.0 (0.8% of 3000); (a) OFF-CTL, all novel trials: 23.5 (quartiles 16 to 28), accuracy 82% with all, median 84% after; ON-CTL, all novel trials: 39.0 (quartiles 23 to 53), accuracy 66% with all, median 74% after; OFF-CTL, last third: 37.5 (quartiles 28 to 44), accuracy 84% with all, median 85% after; ON-CTL, last third: 8.0 (quartiles 4 to 14), accuracy 52% with all, median 64% after
[reproduced] seed + 3000
    (b) median over all repeats 26.0 (0.9% of 3000); (a) OFF-CTL, all novel trials: 21.0 (quartiles 16 to 25), accuracy 82% with all, median 82% after; ON-CTL, all novel trials: 52.0 (quartiles 38 to 66), accuracy 68% with all, median 76% after; OFF-CTL, last third: 30.5 (quartiles 22 to 37), accuracy 84% with all, median 86% after; ON-CTL, last third: 17.5 (quartiles 8 to 27), accuracy 56% with all, median 69% after
[reproduced] seed + 40
[... 174 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

I am the **author** of a reproduction attempt in the reproduction registry (repo checked out at ` branch `attempt/cavanagh-2018`). Task from the user (one message, full text in section 6): follow `docs/protocol.md` (version **`pilot-20`**) exactly, do Author steps 1 to 5 for paper doi:10.1016/j.clinph.2017.11.023 (Cavanagh et al. 2018) on OPENNEURO:ds003490 snapshot 1.1.0, then run `python tools/entry.py handover entries/cavanagh-2018` (step 6). Do not verify own work, do not commit or push. Final message is a concise report with 4 parts (outcome table; dataset findings, assumptions, questions for paper's authors, reader questions; numbered protocol problems and what I did; runtime and failures).

Deliverables still to be written: notebook `entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb`, `entry.yaml`, `requirements.in`, `README.md`, lock file, `attempts/cavanagh-2018-01.yaml`, executed copy, handover package.

Time: run started 10:38 UTC, hard stop 15:38 UTC, stop analysing at 14:53 UTC. Last clock reading 11:39 UTC 2026-12-31.

## 2. Key Technical Concepts

- Protocol rules to respect: stream data, no files to disk, no embedded numbers/arrays; seeds `zlib.crc32(b"cavanagh-2018/<claim id>")`, second generator +1, four more seeds +1000..+4000, `seed_sensitive: true` when the five differ; every reading run, outcome is what all give, otherwise adopt best-supported choice with a deviation stating the assumption and `assumed: true`, plus a question for the paper's authors in notes and a `methods_unavailable` finding (about: paper). Notebook parts in order: header (paper, dataset and version, why pinned, text the claims were written from, table of claims tested/blocked, file ids); `sanity`-tagged data check; one section per claim quoting the claim, cells tagged `claim:<id>`, ending with markdown beginning `**Result: ...**` whose every sentence is backed by printed numbers; `## Summary` table of all claims/outcomes, differences from the paper's method, dataset findings. Finding cells tagged `finding-<short-name>`, self-contained few lines, loading only what they need. Sentence required in README and notebook summary since there are not_/partially_reproduced outcomes: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- Attempt record: `schema_version: 3`, id `cavanagh-2018-01`, `datasets` (archive openneuro, id ds003490, version 1.1.0, doi 10.18112/openneuro.ds003490.v1.1.0, relation primary), paper, date 2026-12-31, entry, provenance (kind agent; accountable name CatalystNeuro; agent harness "Claude Code", model "claude-opus-5-6", protocol pilot-20; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52949017603"), `inputs` (none needed so far, all from dataset; methods sources EEGLAB/FASTER are software references), `outcomes` (claim, outcome, notebook, output `claim:<id>`, measured, notes, deviations, assumed, seed_sensitive), `findings` (kind, about, severity for data findings, notebook, output, statement). Check `schemas/attempt.schema.json` and `schemas/entry.schema.json`; format examples: `entries/fouke-2025/entry.yaml` (schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks path/title/runtime_minutes, helpers list, related: id/relation uses_data and `doi:...` reproduces; here the data id is `openneuro:ds003490/1.1.0`), `attempts/fouke-2025-01.yaml`, README of fouke-2025. YAML plain scalars must not contain ": ".
- Severity: critical = data wrong with nothing in files showing it; major = main analysis blocked/changed or undefined column needed; minor = evident/easy.
- Methods: port of authors' MATLAB pipeline (in the dataset's `code/` folder) to Python: FASTER flags, spherical interpolation, logistic infomax ICA (own cache-blocked Picard, every 2nd sample), blink removal by VEOG rule (O1 a, main) or frontopolar template rule (O1 b), ERPs, thirds, 1D/2D cluster permutation tests, Laplacian, temporal PCA promax, ITPC wavelets, leave-pair-out linear SVM (numba SMO), feature reduction.
- Readings: main = VEOG rule, medication by participants.tsv, cut recording (sub-009_ses-01) used in whole-condition averages but left out of first-vs-last-third analyses (ON n = 24). Alternatives: template rule; medication from `ONOFF_4Oddball.mat`; cut recording kept for change; cut recording left out everywhere; O3(b) squared amplitude; O7(b),(c); O8 code order; matched set cut to short recording. The VEOG rule was chosen before seeing results (listed first, direct eye recording) and must not be switched now; say honestly that it was fixed a priori and that raw VEOG drift makes its correlation low in many recordings.

## 3. Files and Code Sections

**Created in the repo (by me):**
- `entries/cavanagh-2018/oddball.py`: loading (`snapshot_files, fetch, read_tsv, read_header, channel_positions`), preprocessing (`hurst, channel_flags, epoch_flags, interpolate, _pass/_ica/infomax, blink_components`), filters (`lowpass, highpass, to_100hz`), `tertiles, itpc, process, process_all(files, stems, pos, workers=4)`, `rng_for(claim, offset, second)`, constants (`CONDS, T, T0, FREQS, FREQS_CODE, CLASS_T, BLINK`). `process` returns per recording: stem, bad, n_all, n_epochs, n_rejected, rank, n_iter, n_removed, top_veog_r, same_components, n, order, P{veog,template}, raw_sd, raw_range, erp{(cond, part, cut)}, itpc{(blink,width)}, trials{cond}, and newly **`blink_r`** ({before, veog, template}: |corr| of Fp1/Fp2 with VEOG, both 1 to 20 Hz). The cached dev pickles do NOT contain `blink_r` (added later); the sanity cell should print it in the real run (e.g. medians before/after each rule).
- `entries/cavanagh-2018/oddball_stats.py`: `cluster_test(a,b,kind,rng,n_perm,scheme)`, `spans`, `has_cluster`, `laplacian`, `temporal_pca`, `_smo`/`leave_pair_out`/`reduce_features`, `spectrum`.

**Dev files in `$TMPDIR` (= /tmp/claude-1001; not in repo):**
- `$TMPDIR/nb/a.py` (imports, files, process, tables incl. `Reading`, `READINGS`, `WHOLE`, `judge`, sanity, clock), `b.py` (table1 … no-on-off), `c.py` (fig2a … habituation-novel-only, plus `nullcheck` appended at the end), `d.py` (fig3, fig4), `e.py` (classification fig5, fig6), `f.py` (fig7). Cells are separated by `#%% code <name> [tag=<tag>]`; these are the notebook's code cells in final order a,b,c,d,e,f. Notebook must be built from them (nbformat; put `nullcheck` right after the fig2a-controls cell or keep at the end of c) with markdown added. `ftest.py` is a one-setting copy for testing only.
- `$TMPDIR/nb/run.py`: dev runner using cached pickles `$TMPDIR/cache/*.pkl` (75 files, 646 MB): `$TMPDIR/venv/e/bin/python $TMPDIR/nb/run.py e f5b f5a`; selecting cells skips others they depend on (only names ending in `helpers` always run).
- Outputs with all numbers: `$TMPDIR/nb/b.out` (all of b), `d.out` (all of d), `c.out` (c except nullcheck), `c2.out` (nullcheck), `e.out` (fig5b, 5a, 5c), `e2.out` (fig6b, 6b-rise), `e3.out` (fig6c off/on), `f.out` (fig7 main only), `a.out` (sanity, clock).
- venv `$TMPDIR/venv/e` (python 3.12: numpy scipy pandas requests numba python-picard matplotlib openpyxl scikit-learn numexpr). requirements.in for the entry should be: matplotlib, numba, numpy, openpyxl, pandas, requests, scipy (picard, numexpr and scikit-learn not needed; ipykernel only if the tool requires it, compare fouke-2025's requirements.in, which has none).
- EEGLAB 2020.0 and FASTER 1.2.4 sources in `$TMPDIR/src` (reference only).

**Read:** docs/protocol.md, docs/archives/openneuro.md, claims/cavanagh-2018.yaml, paper text, authors' scripts, fouke-2025 entry/attempt. README.md and docs/design.md only partly seen (output truncated). No existing repo file was changed by me; `papers/author-notes` does not exist.

## 4. Errors and fixes

- `PEAK`, `SEED`, `CORR`, `BAND`, `accuracies`, `versus` NameErrors came from running cells selectively; definitions moved to earlier cells (`PEAK/MEAN` into tables, `SEED = o.rng_for` and `versus` into f3helpers, `CORR` before fig5b, thirds helpers into `thirdshelpers`). `BAND` is defined in the f3a cell and `accuracies` in fig5b, fine in notebook order.
- Pickling error in `_spectra`: only the dev runner (namespace not `__main__`), fixed by `ns=globals()`.
- `"NPR"[a_ + b_]` with numpy bools: fixed with int().
- Picard slowed 3 to 5 times in parallel (memory-bound): replaced with own cache-blocked implementation at stride 2.
- System notices (not from the user) repeatedly asked to make slow commands finish sooner: split into parallel independent parts, aim for about a minute per script unless a longer run is needed for reliability, keep running all checks, do not overload the machine, look before deleting things I did not create.
- README/yaml style: no em dashes, never the word "rather", no bold except Result openers. Check the notebook text and module docstrings for these too.

## 5. Problem Solving: checks run and results

**Checks (all run):**
- ICA own version vs Picard: same number of iterations and components at stride 1; stride 2 changes the cleaned Fz signal by 1 to 6% of SD on 3 recordings (3.5/1.6%, 0.9%, 5.8%). All 75 fits converged (largest gradient 9.7e-5, tolerance 1e-4, 50 to 177 steps).
- SVM vs scikit-learn: max difference 0.0002 (3000 features), 0.0065 (12 features). 
- Cluster-test false positives, synthetic noise 120 sims: between 2.5%, one-sample code scheme 10.8%, pairs 2.5%; notebook `nullcheck` with real noise, 400 sims: code 7.2%, pairs 6.0% (nominal 5%), so the difference is small; do not overclaim.
- Novel trials are in time order in all recordings (0 out of order).
- 75 recordings, no duplicate content; .set events equal events.tsv; durations, sampling rate, channel names agree; age and sex in participants.tsv equal the sheet; pair table equals sheet.
- Full processing of 75 recordings: 13 min on 4 workers, about 1.8 GB per process. b cells 1.9 min, d cells 3.7 min, c about 1.5 min, e about 0.5 min, fig7 1.6 min per setting of 50 repeats (planned 8 settings x 50 + 4 or 5 settings x 20, about 16 min). Expected notebook total about 40 min (<60).
- blink_r tried on two recordings: sub-031 0.96 before, 0.04 after both rules; sub-007 0.11 before, 0.13 (veog), 0.09 (template).
- NOT yet run: fig7 with all settings and seeds, the real notebook end to end, `entry.py lock/check/run/handover`.

**Sanity numbers:** kept trials per complete recording standard 127-139, target 28-30, novel 27-30; bad channels median 2 (0-5); epochs rejected median 5 (0-10); blink rules remove the same components in 53 of 75; N1 grand mean 138 ms standard, 140 target, 128 novel (tones taken at trigger + 450 ms), supporting the delay; raw stored amplitudes 0.1 to 99.9 percentile -439960 to 46865 (DC offsets), consistent with microvolts; sizes of thirds 9-10 in 100%. Matching: trials per condition 27:1, 28:13, 29:11 pairs (paper 23 to 29, mode 28).

**Outcomes under main reading (dev runs):**
| claim | outcome | key numbers / readings that differ |
|---|---|---|
| table1-groups-matched | reproduced | 16/16 men; age 69.68/69.32 t(48)=0.14; education 17.24/16.40 t=0.98 (paper 16.42; one "16+" read as 16); parents 12.92/11.98 t(46)=1.07 p=.29 (paper 12.98/12.11, df 48; two people lack values); MMSE t=-0.27; NAART -0.37; BDI 1.31; measured 16,16,69.68,69.32 |
| target-counts-accurate | partially_reproduced | ON 100% (13), OFF 91.7% (11 of 12; 817 counted 19), CTL 95.8% (23 of 24; 892 has 75 in block 1, 896 none); with 75 read as 15 CTL 100%; counts exist for first visit only |
| updrs-no-medication-change | reproduced | 23.36/24.80, t(24)=-1.02, p=.32 |
| years-dx-levodopa-dose | reproduced | Pearson .596 p=.0017; Spearman .553 p=.004 |
| fig1-standard-enhanced-in-pd | partially_reproduced | ON 262-1500 ms, mass 1933 vs 290; OFF none (largest 36 vs 238; 400-700 ms diff 1.15, t=1.96); all readings, seeds same |
| fig1-novel-enhanced-on | reproduced | ON 130-296 and 1050-1500 ms; OFF none, same sign (2.10 vs 1.34); all same |
| fig1-topography-frontal-midline | partially_reproduced | positive 6 of 6; ON significant at FCz (t 3.20, 2.37, 3.01); OFF not (FCz standard p=.056, Fz target p=.078); template rule gives reproduced (assumed) |
| p3a-trend-larger-in-pd | reproduced | ON t=1.59 p=.12; OFF t=1.00 p=.32 |
| p3a-highpass-1hz-reverses-trend | partially_reproduced | ON t=0.36, OFF t=0.65, both fell but positive |
| no-on-off-eeg-differences | reproduced | no cluster in five contrasts; all same |
| fig2a-controls-habituate | not_reproduced | last-first 400-700 ms +0.85, t=1.48, p=.15, no cluster at the range; template +1.30 p=.022 (still opposite sign, no cluster); all readings N |
| fig2a-on-sensitization | partially_reproduced | significant 650-826 ms with OPPOSITE sign (700-900 mean -1.95, t=-2.98, p=.007); all readings same |
| fig2a-pd-ctl-change-differs | not_reproduced | ON-CTL 578-732 ms negative (sig.), Fz 400-700 t=-2.54; OFF-CTL no cluster (80 vs 122), Fz t=-2.44 p=.018; template rule gives partially (both clusters opposite sign) (assumed) |
| fig2b-laplacian-frontal-midline | reproduced | sign negative (as in voltage); ON map Fz t=-2.32 p=.025; OFF Fz t=-3.28 and cluster 374-710; all same |
| fig2c-off-habituation-years-dx | not_reproduced | first-last rho=.39 p=.054; without outlier .32 p=.13; template (.41 p=.044) and code medication labels (.40 p=.049) give partially (assumed); positive sign only for first minus last, i.e. more years, more decline; measured 0.39, 0.32 |
| fig2c-on-no-correlation | reproduced | rho .29 (first-last), p=.17, n=24 |
| fig2c-off-correlation-frontal-midline | not_reproduced | top C5 (.46), sig. C5, PO7; Fz p=.054; template and code labels partially (assumed) |
| habituation-novel-only | reproduced | none under (a) and (b); template rule not_reproduced (standard CTL Fz 1058-1374; target ON POz) (assumed) |
| fig3a-novel-low-frequency-itpc | reproduced | max .483 at 2.41 Hz, 350 ms; all sessions .444 at 2.41 Hz |
| fig3b-controls-itpc-declines | reproduced | 1.4-4.2 Hz, 0-1072 ms, mass 10450 vs 4151, p=.003; all same |
| fig3b-pd-itpc-no-change | reproduced | ON p=.55, OFF p=.86; all same |
| fig3c-ctl-off-itpc-change | reproduced | 1.5-3.3 Hz, 14-750 ms, 4224 vs 3382, p=.028; template (p=.055) and code labels (p=.068) partially (assumed) |
| fig3d-ctl-on-itpc-uncorrected | reproduced | 420 of 6759 points p<=.05, no cluster; all same |
| fig4ab-pca-factors | reproduced | P3a-like peak 364 ms FCz, novelty-P3-like 510 ms Fz, P3b-like 680 ms Pz; 10 factors same |
| fig4c-habituation-not-one-component | reproduced | both late factors hold (opposite direction to paper's words, same sign as voltage); template partially (assumed) |
| fig5b-max-accuracy | reproduced | OFF novelty 84% (sens 80, spec 88), five seeds 84,80,84,84,82; highest of six; all readings 80-86 |
| fig5a-novelty-best-condition | partially_reproduced | novelty highest in both, ON 68 vs OFF 80, 12 points; all same |
| fig5c-confidence-years-dx-on-only | reproduced | ON novel Spearman .42 p=.038, OFF .22 p=.30; seed sensitive (seeds +2000,+3000 not_reproduced); O3(b) partially; Pearson not (assumed, seed_sensitive) |
| fig6b-tertiles-lower-difference-lowest | reproduced | mean all 74, thirds 64/68/67, difference 42; O7(b),(c) partially (72, 65) (assumed) |
| fig6b-accuracy-increases-over-tertiles | reproduced | reading (b) mean 63,70,71; ON falls 62,67,58, OFF rises 64,74,84; seed +3000 partially (seed_sensitive) |
| fig6c-off-correlation-grows | reproduced | Spearman .14,.35,.52, difference .12; O3(b) partially; O8 code order not_reproduced; seed +4000 partially (assumed, seed_sensitive) |
| fig6c-on-correlation-falls | partially_reproduced | Spearman .31,.33,.16; Pearson reproduced; O3(b), O8 not; code labels, matched cut reproduced; seeds +1000,+2000 reproduced (assumed, seed_sensitive) |
| fig7-about-thirty-features | reproduced (main only run) | median over 200 repeats 30.0; per contrast 16, 50, 29, 36.5 |
| fig7-delta-most-discriminating | reproduced (main only) | delta highest 4 of 4 |
| fig7-midline-features | partially_reproduced (main only) | midline higher 3 of 4 (not OFF last third 1.25 vs 1.44%) |

No claim blocked.

**Key insight:** the direction reversal. Step3 plots and tests first minus last third (`TRI.Novelty(:,1)-TRI.Novelty(:,3)`) for Figure 2, while the Figure 2 legend says last minus first and the Results read the plot as control decline and PD enhancement. In the data, controls' ERP at Fz tends to grow and ON patients' shrinks, matching the paper's curves only if they are first minus last. So the paper's words on ERP direction look reversed (ITPC decline in controls does reproduce as stated).

**Findings to record (with finding cells to write):**
- data: `finding-cut-recording` sub-009/ses-01 (patient 810, ON) holds 63 of 200 trials (10 target, 44 standard, 9 novel; ends 0.8 s after the last trial); Step1 merges a second file `810_1_ODDBALLb` that is not in the dataset (data_missing, major).
- data: `finding-medication-label` sub-018 (820) session 1 ON in participants.tsv and PDDys_4BIDS.xlsx, OFF in code/ONOFF_4Oddball.mat; the paper's 13 ON-first fits participants.tsv; paper's analysis may have used swapped sessions (metadata_error, major).
- data: `finding-sound-delay` onsets of standards and targets in events.tsv (trial_type "Standard Tone"/"Target Tone") are triggers, sounds come 450 ms later; not documented in README/events.json, only in Step2 and the paper (metadata_insufficient, major).
- data: `finding-target-count` 892 block 1 count 75 (15 targets presented) and 896 none; counts only for first visit, no second-session counts (minor / data_missing).
- data: `finding-task-label` task named Rest though recordings also hold the oddball; channels.tsv types and units all n/a (minor). Also minor oddities: sub-005 only 2/3 eyes-closed markers, sub-019 ses-01 rest done twice, sub-033 stray triggers S85, S255.
- paper: sign reversal/inconsistency (paper_inconsistency); code_mismatch (Step7 keeps 10 factors vs 7 in Methods; P3a window mean vs peak; wavelet width; 1000 vs 5000 permutations; paired t test between separate groups; paired tests shuffle without pairs; Step4 leaves trials shuffled so thirds are not in time order; FFT amplitude vs power); paper_inconsistency: "1 to 50 Hz" coefficients are 0 to 64.5 Hz, numbers 40 to 50 mirror 38 down (past Nyquist); target count percentages are of first visits only (12 OFF, 13 ON), not stated; methods_unavailable questions for authors on O1 (blink components by eye), O3, O6, O7, O8, sign O2, medication of 820.

**Deviations to state:** other ICA optimiser and stride 2; blink rule in place of components picked by eye; cut recording handling (n=24, and pair 810 matched apart); no question to a reader needed so far; PCA factor matching restricted to loading peaks up to 1000 ms and maps at the Fz/Pz peak times (my choices); NEAR electrode set for "midline or next to it"; wavelet frequencies 1 to 50 Hz; fig7 variants with 20 repeats; fig7 delta and midline claims share the masks and seed of fig7-about-thirty-features.

## 6. All user messages

One user message (plus system reminders on git status and commit attribution). Its text, essentially verbatim:

"You are the author of a reproduction attempt in the reproduction registry. The repository is checked out in the current directory. Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough.

Target: paper doi:10.1016/j.clinph.2017.11.023, "Diminished EEG habituation to novel events effectively classifies Parkinson's patients", on OPENNEURO:ds003490. A reader has written the claims file in `claims/cavanagh-2018.yaml` from the paper, and a second reader has checked it. The paper's full text is under `paper/`: read it to understand the claims. The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6). Read the files of the pinned snapshot (1.1.0, DOI 10.18112/openneuro.ds003490.v1.1.0) anonymously, as docs/archives/openneuro.md says: list them by POSTing to https://openneuro.org/crn/graphql the query snapshot(datasetId: "ds003490", tag: "1.1.0") { files(recursive: true) { filename size annexed id urls } }, and open each file at its urls[0], which is pinned to that snapshot, with pandas (sep="\t" for TSV) or fsspec, reading into memory. The dataset is BIDS: start from dataset_description.json, README, participants.tsv and the *_events.tsv files and JSON sidecars, and read only the parts of large recordings or images a claim needs. Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it.

Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Do not commit or push: the workflow commits your changes.

Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52949017603". Date 2026-12-31.

Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper.

Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise.

Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole (docs/protocol.md, "Develop on a subset").

Time: this run started at 10:38 UTC and is stopped at 15:38 UTC, 5 h 00 min after it started; work not recorded by then is lost. Check the clock with `date -u` between steps. At 14:53 UTC stop analysing and finish, as docs/protocol.md says under "Author", "Time": record each claim not yet tested as blocked (`too_large` where the computation stopped it, with how far it got), write the record, and run the entry's checks."

Standing constraints from the system: never put the user's name, project or email in requests to outside services; work inside the sandbox, use `$TMPDIR` for temporary files, no `git add -A`; use they/them for people whose pronouns are not stated.

## 7. Pending Tasks

1. Add `blink_r` to the sanity printout (a.py) and write the `finding-*` cells.
2. Build the notebook from a,b,c,d,e,f with header, claim quotes, `**Result: ...**` conclusions and `## Summary` (outcome table can be printed from `OUT`, `DIFFER`, `SENSITIVE`).
3. Write entry.yaml (helpers: oddball.py, oddball_stats.py), requirements.in, README.md.
4. `python tools/entry.py lock entries/cavanagh-2018`, then `all` (one real run of about 40 min; script needs pyyaml, jsonschema, nbformat), read the executed copy, correct conclusions (especially fig7 across all settings and seeds), re-run if edited.
5. Write `attempts/cavanagh-2018-01.yaml`, run `check`.
6. `python tools/entry.py handover entries/cavanagh-2018`.
7. Final report. Protocol points to list so far: `with_labels`/which reading is "main" when readings multiply (label conflicts between dataset files are not covered); how to treat a truncated recording in a matched design; no rule for claims whose criterion direction conflicts with the code's sign beyond O2; count of seeds x readings not specified (I ran seeds only on the main reading); criteria without a partial outcome (target counts) while two of three values match; shared generator for claims that depend on one computation (fig7); the dataset's own code folder holding paper code and demographic tables (treated as dataset, not outside input).

## 8. Current Work

All claims have been analysed in development from cached derivatives, except fig7's extra settings and seeds. I had just run b and d completely and the `nullcheck` cell in the dev runner (all passed without error, outcomes as in the table) and was about to write the conclusions and assemble the notebook.

## 9. Optional Next Step

Assemble the notebook. My last stated plan was: "I'll run everything in notebook order from the cached derivatives so I have complete numbers to write from." That is done for a to e (and fig7 main), so next: optionally run fig7 with all settings in the dev runner (`run.py e,f f7run f7n f7delta f7mid`, about 16 min) or leave it to the first full `entry.py all` run, write the notebook builder with markdown and finding cells, then lock and run the entry, per the user's instruction "Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`".

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2f3096d-ecbe-4d68-98f4-a6b9815ef2b4.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

I have every number now, so next I assemble the notebook. First I'll re-read the protocol, the claims and my cells.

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

**Agent calls Bash**

```bash
cat claims/cavanagh-2018.yaml
```

```
<persisted-output>
Output too large (50.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2f3096d-ecbe-4d68-98f4-a6b9815ef2b4/tool-results/bwjvwswlq.txt

Preview (first 2KB):
# Claims for Cavanagh et al. (2018), Clinical Neurophysiology, doi:10.1016/j.clinph.2017.11.023,
# "Diminished EEG habituation to novel events effectively classifies Parkinson's patients".
# Data in OPENNEURO:ds003490.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md. The dataset's files were not opened; its title and
# README text on the archive were read.
#
# Text read: the accepted author manuscript in PubMed Central (PMC5999543, JATS flattened), main text
# with Methods, Table 1 and figure legends. The text cites no supplement. No PDF or figure image was at
# hand, so values shown only inside the figures (the accuracies other than 82%, the correlations of
# Figures 5C and 6C, the extent of the significance bars) are not given here. The permutation results
# are printed without p values, so the claims that rest on them have no `statistics`.
#
# Code read: the paper says "All data and code for this experiment are available on the PRED+CT
# website: www.predictsite.com". Tool t001 there ("PD Oddball Classification", http://bit.ly/2qs4KTF, a
# shared folder without version or commit, files dated 2017-05-12 and 2017-08-11). Read:
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/nb/a.py $TMPDIR/nb/b.py; ls -la $TMPDIR/nb entries/cavanagh-2018
```

```
#%% code imports
import io, sys, time, warnings
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, replace
from multiprocessing import get_context

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from scipy.io import loadmat

import oddball as o
import oddball_stats as s

warnings.filterwarnings("ignore", message=".*Unknown extension.*")
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200, "display.max_colwidth", 90)
START = time.time()
#%% code files
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/nb/c.py $TMPDIR/nb/d.py
```

```
#%% code f2ctl tag=claim:fig2a-controls-habituate
def one_group(group, lo, hi, sign, cond="novel", site=FZ):
    def fn(r, rng, scheme="code"):
        d = change(group, cond, r)[:, site]
        q = test(d, None, "within", rng, scheme=scheme)
        big = q["clusters"][0] if q["clusters"] else dict(mass=0, p=1)
        t_, p_v = stats.ttest_1samp(window(d, lo, hi), 0)
        txt = (f"{group} (n = {len(d)}), last minus first third: significant {s.spans(q, T0)}; all p<=.05 runs {s.spans(q, T0, False)}; largest mass {big['mass']:.0f} "
               f"(threshold {q['thr']:.0f}, p = {big['p']:.3f}); mean {lo}-{hi} ms {window(d, lo, hi).mean():.2f}, t = {t_:.2f}, p = {p_v:.3f}")
        if s.has_cluster(q, T0, sign, lo, hi):
            return "R", txt
        return ("P" if s.has_cluster(q, T0, -sign, lo, hi) or (p_v < .05 and np.sign(t_) == sign) else "N"), txt
    return fn
f = one_group("CTL", 400, 700, -1)
judge("fig2a-controls-habituate", f)
print("variant, signs flipped within people ->", *f(MAIN, o.rng_for("fig2a-controls-habituate"), "pairs"))
fig, ax = plt.subplots(1, 3, figsize=(15, 3.6), sharey=True)
for a, g_, col in zip(ax, ("CTL", "ON", "OFF"), ("tab:blue", "k", "tab:red")):
    for part, ls in ((0, "-"), (2, "--")):
        a.plot(o.T, erp(g_, "novel", MAIN, part)[:, FZ].mean(0), ls, color=col, label=["first third", "", "last third"][part])
[... 276 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/nb/e.py $TMPDIR/nb/f.py; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | cut -c1-400 | head -150
```

```
#%% code clshelpers
CI = {"standard": 0, "target": 1, "novel": 2}
def _spectra(job):
    k, blink = job
    q = records[k]
    return {c: s.spectrum(np.einsum("ij,njt->nit", q["P"][blink], q["trials"][c])).astype(np.float32) for c in o.CONDS}
with ProcessPoolExecutor(4, mp_context=get_context("fork")) as ex:
    jobs = [(k, b) for b in o.BLINK for k in records]
    SPEC = dict(zip(jobs, ex.map(_spectra, jobs, chunksize=4)))      # trial x site x coefficient, twice the FFT amplitude
HZ = np.arange(50) * 100 / 76
print(f"FFT coefficients: {HZ[1]:.2f} Hz apart; numbers 1 to 50 are 0 to {HZ[-1]:.1f} Hz, those from number {int((HZ <= 50).sum()) + 1} on lie past the 50 Hz Nyquist limit and mirror lower ones")
m = SPEC["sub-001_ses-01", "veog"]["novel"][0, 0]
print("coefficient 40 equals coefficient 38 (mirror):", bool(np.isclose(m[39], m[37], rtol=1e-4)))
def choose_trials(r, rng, strict=False, code_order=False):
    """Shared method G: 30 random standards, then every condition of a matched set cut to the smallest count.

    The pair of the cut recording is matched without it (its OFF and CTL sets), and ON against CTL is cut to
    its few trials apart; strict=True cuts the whole set to it, as the code's rule read literally does.
    Returns {(contrast group, set, pair, condition): trial numbers in order of time}, and the counts."""
    out, count = {}, {}
[... 439 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/cavanagh-2018.yaml'))
print(d.keys())
for c in d['claims']:
    print('##',c['id'],'|',c.get('source'),'|',c.get('data'),'\nS:',c['statement'],'\nC:',(c.get('criterion') or '')[:900],'\nE:',c.get('expected'),c.get('depends_on'))
E
```

```
<persisted-output>
Output too large (29.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2f3096d-ecbe-4d68-98f4-a6b9815ef2b4/tool-results/bh8374639.txt

Preview (first 2KB):
Thu Dec 31 11:52:13 UTC 2026
dict_keys(['schema_version', 'paper', 'claims', 'checks'])
## table1-groups-matched | Table 1; Methods, Experimental Design, paragraph 2 | None 
S: The PD and control groups are matched in sex (16 men and 9 women each) and do not differ in age, education, parental education, MMSE, premorbid intelligence (NAART) or depression score (BDI). 
C: A claim of absence, judged on the paper's test, a two-sample t test with 48 degrees of freedom (Table 1) at p < 0.05, for each measure. Reproduced when no measure differs, the counts by sex match exactly (they describe the same participants) and the mean ages are within tolerance. Not reproduced when any test is significant. A measure that is not in the dataset is named in the notes and the rest are judged. The quote covers only education and premorbid intelligence. The other measures and the counts by sex are read from Table 1. 
E: [{'quantity': 'men in PD', 'value': 16, 'tolerance': 0}, {'quantity': 'men in CTL', 'value': 16, 'tolerance': 0}, {'quantity': 'mean age, PD', 'value': 69.68, 'tolerance': 6.968, 'unit': 'years'}, {'quantity': 'mean age, CTL', 'value': 69.32, 'tolerance': 6.932, 'unit': 'years'}] None
## target-counts-accurate | Results, paragraph 1 | None 
S: Participants counted the targets accurately. All ON and CTL counts were within one of the true number, and 92% of OFF counts were. 
C: Reported counts were taken after each of the two blocks (Methods, Auditory Oddball Task). The paper does not say what the percentage is of. Readings are (a) participants whose counts are within one in both blocks, (b) all blocks, two per participant, (c) participants whose average or total count is within one. Reproduced when all three values match under one reading. The
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '26,175p' claims/cavanagh-2018.yaml | grep '^#'; cat $TMPDIR/nb/run.py; cat $TMPDIR/nb/b.out | sed -n '/table1/,$p' | cut -c1-420
```

```
#
# DATA THE PAPER USED. 25 people with Parkinson's disease (PD; 16 M, 9 F) and 25 controls (CTL) matched
# one to one by sex and age. PD came twice, seven days apart, once ON medication and once OFF (15 hour
# withdrawal), 13 of them ON first; CTL came once. Subject numbers in the code: PD 804 to 811 and 813 to
# 829; CTL 890 to 893, 895 to 907, 909 to 914, 8060 and 8070. Per person: years since diagnosis, UPDRS
# motor score ON and OFF, levodopa-equivalent dose, MMSE, NAART, BDI, education, and the matched control.
# Task: three-stimulus auditory oddball, two blocks of 100 trials, 70% standards (440 Hz), 15% targets
# (660 Hz), 15% novel sounds, 200 ms each; targets counted silently. EEG: 64-channel Brain Vision,
# 500 Hz, 0.1 to 100 Hz, CPz reference, VEOG, and an accelerometer.
#
# SHARED METHODS. The criteria refer to these by letter. Source in brackets.
#   A Events. Codes S200 target, S201 standard, S202 novel (Step1, Step2). Standard and target tones
#     sounded 450 ms after their trigger, novel sounds at it, so time zero is trigger + 450 ms for
#     standards and targets and the trigger for novels (Methods, Auditory Oddball Task; Step2).
#   B Preprocessing [Methods, EEG Recording; Step1, APPLE_PDDys]. Epochs -2 to 2 s around the trigger;
#     60 scalp sites kept with CPz re-created (the "very ventral temporal" sites are dropped by index in
#     Step1, channels 5, 10, 21 and 27 of 64; it calls 10 and 21 mastoids. In the usual Brain Vision
#     order these are FT9, TP9, TP10 and FT10, which is this reader's inference); bad channels interpolated, bad epochs rejected,
#     blink components removed after ICA, average reference. The Methods say "a conjunction" of FASTER
#     and pop_rejchan. The code settles it: channels flagged by either are interpolated (FASTER on
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/#### f2ctl/,$p' $TMPDIR/nb/c.out | cut -c1-520
```

```
######## f2ctl
[not_reproduced] main: VEOG rule
    CTL (n = 25), last minus first third: significant none; all p<=.05 runs 164-192 ms +, 38-42 ms +; largest mass 42 (threshold 122, p = 0.244); mean 400-700 ms 0.85, t = 1.48, p = 0.153
[not_reproduced] O1(b): template rule
    CTL (n = 25), last minus first third: significant none; all p<=.05 runs 470-570 ms +, 156-200 ms +, 602-646 ms +, 410-450 ms +, 224-250 ms +, 28-52 ms +; largest mass 128 (threshold 139, p = 0.057); mean 400-700 ms 1.30, t = 2.44, p = 0.022
[not_reproduced] medication as in the paper's code
    CTL (n = 25), last minus first third: significant none; all p<=.05 runs 164-192 ms +, 38-42 ms +; largest mass 42 (threshold 122, p = 0.244); mean 400-700 ms 0.85, t = 1.48, p = 0.153
[not_reproduced] cut recording kept for change
    CTL (n = 25), last minus first third: significant none; all p<=.05 runs 164-192 ms +, 38-42 ms +; largest mass 42 (threshold 122, p = 0.244); mean 400-700 ms 0.85, t = 1.48, p = 0.153
main reading under the four further seeds: ['not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
--> fig2a-controls-habituate: not_reproduced; readings that differ: none
variant, signs flipped within people -> N CTL (n = 25), last minus first third: significant none; all p<=.05 runs 164-192 ms +, 38-42 ms +; largest mass 42 (threshold 133, p = 0.255); mean 400-700 ms 0.85, t = 1.48, p = 0.153
(16.8s)

######## f2on
[partially_reproduced] main: VEOG rule
    ON (n = 24), last minus first third: significant 650-826 ms -; all p<=.05 runs 650-826 ms -, 582-612 ms -, 870-894 ms -; largest mass 284 (threshold 135, p = 0.010); mean 700-900 ms -1.95, t = -2.98, p = 0.007
[partially_reproduced] O1(b): template rule
    ON (n = 24), last minus first third: significant 654-826 ms -; all p<=.05 runs 654-826 ms -, 868-898 ms -; largest mass 243 (threshold 116, p = 0.012); mean 700-900 ms -1.72, t = -2.76, p = 0.011
[partially_reproduced] medication as in the paper's code
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/#### f3a/,$p' $TMPDIR/nb/d.out | cut -c1-560
```

```
######## f3a
[reproduced] main: VEOG rule
    maximum 0.483 at 2.41 Hz, 350 ms; largest value in 2-4 Hz 0.483, time-average there 0.304; map from 0.109 to 0.483
[reproduced] O1(b): template rule
    maximum 0.481 at 2.61 Hz, 338 ms; largest value in 2-4 Hz 0.481, time-average there 0.305; map from 0.112 to 0.481
[reproduced] medication as in the paper's code
    maximum 0.483 at 2.41 Hz, 350 ms; largest value in 2-4 Hz 0.483, time-average there 0.304; map from 0.109 to 0.483
[reproduced] cut recording left out
    maximum 0.483 at 2.41 Hz, 350 ms; largest value in 2-4 Hz 0.483, time-average there 0.304; map from 0.109 to 0.483
--> fig3a-novel-low-frequency-itpc: reproduced; readings that differ: none
reading (b), all sessions -> ('R', 'maximum 0.444 at 2.41 Hz, 302 ms; largest value in 2-4 Hz 0.444, time-average there 0.310; map from 0.141 to 0.444')
variant, code's wavelet width, controls -> ('R', 'maximum 0.487 at 2.45 Hz, 328 ms; largest value in 2-4 Hz 0.487, time-average there 0.301; map from 0.109 to 0.487') | all sessions -> ('R', 'maximum 0.448 at 2.26 Hz, 316 ms; largest value in 2-4 Hz 0.448, time-average there 0.307; map from 0.139 to 0.448')
(0.1s)

######## f3helpers
novel trials in the first, middle and last third, range over people: {'CTL': ['9-10', '9-10', '9-10'], 'ON': ['9-10', '9-10', '9-10'], 'OFF': ['9-10', '9-10', '9-10']}
share of thirds with 9 or 10 trials: 100% (the paper: 95% of participants)
(0.0s)

######## f3bctl
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; for f in e e2 e3; do echo "=== $f"; grep -n '####' $f.out | tail -8; done; sed -n '/#### f5b/,$p' e.out | cut -c1-420; sed -n '/#### f6b/,$p' e2.out | cut -c1-420; sed -n '/#### f6coff/,$p' e3.out | cut -c1-300; sed -n '/#### nullcheck/,$p' c2.out
```

```
<persisted-output>
Output too large (33.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2f3096d-ecbe-4d68-98f4-a6b9815ef2b4/tool-results/bjc5sx5lt.txt

Preview (first 2KB):
=== e
97:######## tables
100:######## clshelpers
106:######## f5b
130:######## f5a
153:######## f5c
259:######## f6b
271:    t_0=time.time(); print(f'\n######## {n_}',flush=True); exec(compile(b,n_,'exec'),ns); print(f'({time.time()-t_0:.1f}s)',flush=True)
280:    t_0=time.time(); print(f'\n######## {n_}',flush=True); exec(compile(b,n_,'exec'),ns); print(f'({time.time()-t_0:.1f}s)',flush=True)
=== e2
5:######## files
93:######## process
97:######## tables
100:######## clshelpers
106:######## f6b
135:######## f6binc
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/cavanagh-2018/oddball.py; sed -n 1,60p entries/cavanagh-2018/oddball_stats.py
```

```
"""Loading, preprocessing and measures for the auditory oddball EEG of OpenNeuro ds003490.

Cavanagh et al. (2018), Clinical Neurophysiology, doi:10.1016/j.clinph.2017.11.023.

Each recording is an EEGLAB `.set` header with a `.fdt` file of float32 samples (67 channels at
500 Hz: 63 scalp sites, VEOG and three accelerometer axes). A recording is read into memory from
its versioned address in snapshot 1.1.0, reduced to what the claims need, and dropped. Nothing is
written to disk.

Where the methods come from. "Step1" to "Step8", "APPLE_PDDys", "Run_Thresh_1D/2D", "CLASSIFY" and
"laplacian_perrinX" are the paper's scripts, which are in the dataset's `code/` folder; letters A to
G and O1 to O9 are the shared methods and open details of claims/cavanagh-2018.yaml.

- Epochs, references, the four dropped sites, the order of the steps: Step1, APPLE_PDDys (B).
- `channel_flags`, `epoch_flags`, `hurst`: the measures of FASTER 1.2.4 (channel_properties.m,
  epoch_properties.m, hurst_exponent.m), which APPLE_PDDys calls. pop_rejchan is called with its
  defaults, which in EEGLAB are the raw kurtosis over all samples and a threshold of 400.
- `interpolate`: EEGLAB's eeg_interp.m, spherical splines (m = 4, 7 terms).
- `infomax`: Step1 calls runica without options, which is logistic infomax. The same objective
  is maximised here with the Picard algorithm (Ablin, Cardoso and Gramfort 2018), written out in
[... 511 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2f3096d-ecbe-4d68-98f4-a6b9815ef2b4/tool-results; tail -c +1500 $D/bh8374639.txt | head -c 15000
```

```
ot say what the percentage is of. Readings are (a) participants whose counts are within one in both blocks, (b) all blocks, two per participant, (c) participants whose average or total count is within one. Reproduced when all three values match under one reading. The tolerance is zero for the two values of 100% and one participant of 25 for OFF, since these are counts of the same people. 
E: [{'quantity': 'ON counts within one of the true number', 'value': 100, 'tolerance': 0, 'unit': 'percent'}, {'quantity': 'CTL counts within one of the true number', 'value': 100, 'tolerance': 0, 'unit': 'percent'}, {'quantity': 'OFF counts within one of the true number', 'value': 92, 'tolerance': 4, 'unit': 'percent'}] None
## updrs-no-medication-change | Results, paragraph 1; Table 1, rows UPDRS ON and UPDRS OFF | None 
S: UPDRS motor scores did not differ significantly between the ON and OFF sessions (23.36 against 24.80). 
C: A claim of absence. Paired t test of the ON against the OFF score over the 25 PD participants, which the 24 degrees of freedom imply, two-tailed at p < 0.05. Reproduced when it is not significant and both means are within tolerance; not reproduced when it is significant. 
E: [{'quantity': 'mean UPDRS motor score, ON', 'value': 23.36, 'tolerance': 2.336}, {'quantity': 'mean UPDRS motor score, OFF', 'value': 24.8, 'tolerance': 2.48}] None
## years-dx-levodopa-dose | Results, paragraph 1 | None 
S: Years since diagnosis correlate positively with the daily levodopa-equivalent dose (r = .60). 
C: The coefficient is not named. Readings are (a) Pearson, since the paper prints r here and rho for its Spearman correlations, (b) Spearman, as Step3 uses with years diagnosed. Reproduced when under one reading the value is within tolerance and p < 0.05. 
E: {'quantity': 'correlation of years since diagnosis with levodopa-equivalent dose', 'value': 0.6, 'tolerance': 0.06} None
## fig1-standard-enhanced-in-pd | Results, ERPs, paragraph 1; Figure 1, standard panel | None 
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2f3096d-ecbe-4d68-98f4-a6b9815ef2b4/tool-results; tail -c +16500 $D/bh8374639.txt
```

```
, mass the sum of absolute t, against the 95th percentile of the largest mass over 5000 permutations (Methods, Statistical Analyses; Run_Thresh_2D, which uses 1000). Reproduced when a significant cluster with the first third higher includes part of the 2 to 4 Hz band. Partially reproduced when a point in that band has p <= 0.05 with the first third higher but no cluster survives. The number of trials in each third is reported, as ITPC depends on it. Open detail O1. 
E: None None
## fig3b-pd-itpc-no-change | Results, Habituation to Novel Events, paragraph 2; Figure 3 legend, B | None 
S: In the PD group phase consistency to novel sounds does not change significantly over trials, either ON or OFF medication. 
C: A claim of absence, judged on the paper's test, that of fig3b-controls-itpc-declines, in the ON and in the OFF sessions. Reproduced when neither has a significant cluster, not reproduced when either has. The largest cluster and its threshold are given for each. Open detail O1. 
E: None None
## fig3c-ctl-off-itpc-change | Results, Habituation to Novel Events, paragraph 2; Figure 3C | None 
S: The decline of phase consistency over novel trials is significantly greater in controls than in PD OFF medication. 
C: First third minus last third of the ITPC of fig3b-controls-itpc-declines, CTL against OFF, with the two-dimensional permutation test and a two-sample t test. The code's paired t test between these separate groups is a variant. Reproduced when a significant cluster with CTL higher includes part of the 2 to 4 Hz band. Partially reproduced when a point in that band has p <= 0.05 with CTL higher but no cluster survives. Open detail O1. 
E: None None
## fig3d-ctl-on-itpc-uncorrected | Results, Habituation to Novel Events, paragraph 2; Figure 3D | None 
S: The decline of phase consistency over novel trials is also greater in controls than in PD ON medication, but this contrast does not survive correction for multiple comparisons. 
C: The test of fig3c-ctl-off-it
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; sed -n '/#### f5b/,/#### f6b/p' e.out | sed -n '10,60p' | cut -c1-330;  sed -n '/#### f5c/,/#### f6b/p' e.out | grep -v 'without the pat\|signed score' | cut -c1-260 | head -70; sed -n '/#### f5c/,$p' e.out | sed -n 1,16p
```

```
[reproduced] medication as in the paper's code
    OFF novelty 84% (sensitivity 80, specificity 88; binomial p against 50% = 0.0000); highest: OFF novel 84%; all: ON standard 62, ON target 60, ON novel 66, OFF standard 80, OFF target 68, OFF novel 84
[reproduced] cut recording left out
    OFF novelty 84% (sensitivity 80, specificity 88; binomial p against 50% = 0.0000); highest: OFF novel 84%; all: ON standard 56, ON target 52, ON novel 67, OFF standard 80, OFF target 72, OFF novel 84
[reproduced] matched set cut to the short recording
    OFF novelty 82% (sensitivity 76, specificity 88; binomial p against 50% = 0.0000); highest: OFF novel 82%; all: ON standard 62, ON target 58, ON novel 68, OFF standard 74, OFF target 72, OFF novel 82
main reading under the four further seeds:
  [reproduced] seed + 1000
  [reproduced] seed + 2000
  [reproduced] seed + 3000
  [reproduced] seed + 4000
--> fig5b-max-accuracy: reproduced; readings that differ: none
OFF novelty accuracy under the five seeds: [84. 80. 84. 84. 82.]
(8.7s)

######## f5a
[partially_reproduced] main: VEOG rule, amplitude
    ON: standard 58, target 54, novelty 68; OFF: standard 78, target 74, novelty 80; novelty highest ON True, OFF True; ON and OFF differ by 12 points
[partially_reproduced] O3(b): squared amplitude
    ON: standard 56, target 56, novelty 64; OFF: standard 66, target 64, novelty 78; novelty highest ON True, OFF True; ON and OFF differ by 14 points
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; sed -n '/#### f6b/,/#### f6coff/p' e2.out | cut -c1-330; sed -n '/#### f6coff/,$p' e3.out | cut -c1-260; tail -12 c2.out | cut -c1-300; grep -n "Step\|810\|ODDBALLb" $TMPDIR/nb/a.out | head; ls $TMPDIR $TMPDIR/src | head -60
```

```
######## f6b
[reproduced] main: VEOG rule, amplitude
    ON: all 68, first 65, middle 62, last 54, difference 42; OFF: all 80, first 64, middle 74, last 80, difference 42; mean: all 74, first 64, middle 68, last 67, difference 42; thirds below all True; difference below each third True
[reproduced] O3(b): squared amplitude
    ON: all 64, first 58, middle 65, last 56, difference 38; OFF: all 82, first 68, middle 74, last 76, difference 58; mean: all 73, first 63, middle 69, last 66, difference 48; thirds below all True; difference below each third True
[reproduced] O1(b): template rule
    ON: all 66, first 60, middle 69, last 58, difference 42; OFF: all 84, first 68, middle 74, last 80, difference 46; mean: all 75, first 64, middle 71, last 69, difference 44; thirds below all True; difference below each third True
[reproduced] O1(b) and O3(b)
    ON: all 66, first 65, middle 62, last 54, difference 48; OFF: all 82, first 68, middle 72, last 76, difference 60; mean: all 74, first 66, middle 67, last 65, difference 54; thirds below all True; difference below each third True
[reproduced] medication as in the paper's code
    ON: all 68, first 65, middle 67, last 54, difference 42; OFF: all 82, first 68, middle 72, last 82, difference 54; mean: all 75, first 66, middle 69, last 68, difference 48; thirds below all True; difference below each third True
[reproduced] cut recording left out
    ON: all 67, first 65, middle 62, last 54, difference 42; OFF: all 80, first 64, middle 74, last 80, difference 42; mean: all 73, first 64, middle 68, last 67, difference 42; thirds below all True; difference below each third True
[reproduced] matched set cut to the short recording
    ON: all 66, first 60, middle 62, last 58, difference 42; OFF: all 80, first 64, middle 74, last 80, difference 44; mean: all 73, first 62, middle 68, last 69, difference 43; thirds below all True; difference below each third True
[partially_reproduced] O7(b): spectrum of trial differences
    ON: all 6
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/attempt.schema.json | head -330; cat schemas/entry.schema.json | head -120; sed -n 1,80p tools/entry.py; cat papers/datasets/cavanagh-2018.yaml
```

```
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
  ],
  "properties": {
    "schema_version": {
      "const": 3
    },
    "id": {
[... 456 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/g.py <<'E'
#%% code finding-cut-recording tag=finding-cut-recording
# sub-009, session 1: how much of the task its files hold, next to the same person's other session
fl = o.snapshot_files()
for ses in ("ses-01", "ses-02"):
    st = f"sub-009/{ses}/eeg/sub-009_{ses}_task-Rest"
    h, ev = o.read_header(fl, st), o.read_tsv(fl, st + "_events.tsv")
    stim = h["latency"][np.isin(h["types"], list(o.CODES))] / h["fs"]
    print(ses, "| length", round(h["n"] / h["fs"], 1), "s | sounds", len(stim), {o.CODES[c]: int((h["types"] == c).sum()) for c in o.CODES}, "| last sound code at", round(stim[-1], 1), "s | rows in events.tsv", len(ev))
code = {k: o.fetch(fl[k]["url"]).decode("latin-1") for k in fl if k.startswith("code/") and k.endswith("Step1_PreProcess_ODDBALL.m")}
for k, v in code.items():
    print(k, "->", [ln.strip() for ln in v.splitlines() if "ODDBALLb" in ln])
print("files in the snapshot whose name holds 810 or ODDBALLb:", [k for k in fl if "810" in k or "ODDBALLb" in k] or "none")
#%% code finding-medication-label tag=finding-medication-label
# Which session of each patient was ON medication, in the three files of the dataset that say so
fl = o.snapshot_files()
tsv = o.read_tsv(fl, "participants.tsv").query("Group == 'PD'").set_index("Original_ID")
xls = pd.read_excel(io.BytesIO(o.fetch(fl["code/PDDys_4BIDS.xlsx"]["url"])), sheet_name="Meta").set_index("ID")
xls.columns = [" ".join(str(c).split()) for c in xls.columns]
mat = pd.DataFrame(loadmat(io.BytesIO(o.fetch(fl["code/ONOFF_4Oddball.mat"]["url"])))["ONOFF_4Oddball"].astype(int), columns=["ID", "session", "on"])
first = pd.DataFrame({"participants.tsv": tsv.sess1_Med, "participant_id": tsv.participant_id}).rename(index=int)
first["PDDys_4BIDS.xlsx"] = xls["1st Visit Meds Status"]
first["ONOFF_4Oddball.mat"] = mat[mat.session == 1].set_index("ID").on.map({1: "ON", 0: "OFF"})
print(first[(first["participants.tsv"] != first["ONOFF_4Oddball.mat"]) | (first["participants.tsv"] != first["PDDys_4BIDS.xlsx"])])
print("ON first:", {k: int((first[k] == "ON").sum()) for k in ("participants.tsv", "PDDys_4BIDS.xlsx", "ONOFF_4Oddball.mat")}, "(the paper: 13 of 25)")
#%% code finding-sound-delay tag=finding-sound-delay
# Onsets in events.tsv against the sound: what the files say about the 450 ms
fl = o.snapshot_files()
st = "sub-001/ses-01/eeg/sub-001_ses-01_task-Rest"
ev = o.read_tsv(fl, st + "_events.tsv")
print(ev[ev.trial_type.str.contains("Tone|Novel", case=False)].drop_duplicates("trial_type").to_string(index=False))
for k in sorted(k for k in fl if k in ("README", "dataset_description.json") or k.endswith("events.json") and "sub-001" in k or k == "task-Rest_events.json"):
    txt = o.fetch(fl[k]["url"]).decode()
    print(k, "| mentions 450:", "450" in txt, "| delay:", "delay" in txt.lower())
code = [k for k in fl if k.endswith("Step2_Get_Random_Effects_ERPs.m")][0]
print(code, "->", [ln.strip()[:150] for ln in o.fetch(fl[code]["url"]).decode("latin-1").splitlines() if "450" in ln][:4])
#%% code finding-target-count tag=finding-target-count
# Reported target counts in the dataset's sheet: 15 targets were played in each block
fl = o.snapshot_files()
xls = pd.read_excel(io.BytesIO(o.fetch(fl["code/PDDys_4BIDS.xlsx"]["url"])), sheet_name="Meta")
xls.columns = [" ".join(str(c).split()) for c in xls.columns]
cnt = xls[["ID", "Group", "1st Visit Meds Status", "Oddball Count Block 1", "Oddball Count Block 2"]]
print(cnt[(pd.to_numeric(cnt.iloc[:, 3], errors="coerce").sub(15).abs() > 1) | cnt.iloc[:, 3].isna()].to_string(index=False))
print("rows per person:", int(cnt.ID.value_counts().max()), "| count columns:", [c for c in xls.columns if "Count" in c])
#%% code finding-task-label tag=finding-task-label
# The task's name, and the channel table
fl = o.snapshot_files()
print("task names in the file names:", {k.split("_task-")[1].split("_")[0] for k in fl if "_task-" in k})
st = "sub-001/ses-01/eeg/sub-001_ses-01_task-Rest"
print("trial types in one recording:", o.read_tsv(fl, st + "_events.tsv").trial_type.value_counts().to_dict())
ch = o.read_tsv(fl, st + "_channels.tsv")
print("channels.tsv:", {c: sorted(ch[c].unique())[:3] for c in ch.columns if c != "name"}, "| last names", ch.name.tolist()[-4:])
E
sed 's/^from collections/&/' /dev/null; cat > $TMPDIR/nb/tf.py <<'E'
import sys,re,os,io
sys.path.insert(0,'entries/cavanagh-2018')
import numpy as np,pandas as pd,oddball as o
from scipy.io import loadmat
import warnings;warnings.filterwarnings('ignore');pd.set_option("display.width",220)
for c in re.split(r'^#%% ',open(os.environ['TMPDIR']+'/nb/g.py').read(),flags=re.M)[1:]:
    h,b=c.split('\n',1);print('##',h)
    try: exec(b,dict(np=np,pd=pd,o=o,io=io,loadmat=loadmat))
    except Exception as e: import traceback;traceback.print_exc()
fl=o.snapshot_files();print([k for k in fl if not k.startswith('sub-')])
E
$TMPDIR/venv/e/bin/python $TMPDIR/nb/tf.py; date -u
```

```
## code finding-cut-recording tag=finding-cut-recording
ses-01 | length 476.6 s | sounds 63 {'target': 10, 'standard': 44, 'novel': 9} | last sound code at 475.8 s | rows in events.tsv 184
ses-02 | length 581.6 s | sounds 198 {'target': 30, 'standard': 138, 'novel': 30} | last sound code at 562.8 s | rows in events.tsv 319
code/Step1_PreProcess_ODDBALL.m -> ["B = pop_loadbv(datalocation,[num2str(subj),'_',num2str(session),'_ODDBALLb.vhdr']);"]
files in the snapshot whose name holds 810 or ODDBALLb: none
## code finding-medication-label tag=finding-medication-label
            participants.tsv participant_id PDDys_4BIDS.xlsx ONOFF_4Oddball.mat
Original_ID                                                                    
820                       ON        sub-018               ON                OFF
ON first: {'participants.tsv': 13, 'PDDys_4BIDS.xlsx': 13, 'ONOFF_4Oddball.mat': 12} (the paper: 13 of 25)
## code finding-sound-delay tag=finding-sound-delay
         onset duration sample    trial_type response_time stim_file value
303.0560000000      n/a    n/a Standard Tone           n/a       n/a  S201
305.1200000000      n/a    n/a    Novel Tone           n/a       n/a  S202
308.7020000000      n/a    n/a   Target Tone           n/a       n/a  S200
README | mentions 450: False | delay: False
dataset_description.json | mentions 450: False | delay: False
sub-001/ses-01/eeg/sub-001_ses-01_task-Rest_events.json | mentions 450: False | delay: False
sub-001/ses-02/eeg/sub-001_ses-02_task-Rest_events.json | mentions 450: False | delay: False
code/Step2_Get_Random_Effects_ERPs.m -> ['STb1=find(tx==-200+450);  STb2=find(tx==0+450);', 'STb1_TF=find(tx==-300+450); STb2_TF=find(tx==-200+450);', 'STt1=find(tx==-500+450);  STt2=find(tx==1500+450); % for Std & Target']
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python3 - <<'E'
s=open('a.py').read()
s=s.replace('''            print(f"  [{SHORTNAME[q]}] seed + {x}" + (f"\\n    {txt}" if q != main else ""))''','''            print(f"  [{SHORTNAME[q]}] seed + {x}\\n    {txt}")''')
s=s.replace('''print("Raw amplitude,''','''eye = pd.DataFrame([r["blink_r"] for r in records.values()], index=list(records))
print("|r| of Fp1 and Fp2 with the VEOG, 1 to 20 Hz, median (90th percentile, highest) over recordings:",
      {k: f"{eye[k].median():.2f} ({eye[k].quantile(.9):.2f}, {eye[k].max():.2f})" for k in eye},
      "| still above 0.5:", {k: int((eye[k] > .5).sum()) for k in eye}, "| highest correlation of a component with the VEOG, median", qc.veog_r.median())
print("Raw amplitude,''')
assert 'eye = pd' in s and 'seed + {x}\\n' in s
open('a.py','w').write(s)
g=open('g.py').read()
g=g.replace('''print(k, "->", [ln.strip() for ln in v.splitlines() if "ODDBALLb" in ln])''','''ln = v.splitlines()
    at = [i for i, x in enumerate(ln) if "ODDBALLb" in x]
    print(k, "->", [x.strip() for i in at for x in ln[max(i - 3, 0):i + 2]])
print("sub-009 is the paper's number", people.set_index("participant_id").Original_ID["sub-009"])''')
g=g.replace('''cnt = xls[["ID",''','''xls = xls[xls.ID.isin(o.read_tsv(fl, "participants.tsv").Original_ID.astype(int))]
cnt = xls[["ID",''')
g=g.replace('''print("sub-009 is the paper's number", people.set_index("participant_id").Original_ID["sub-009"])''','''print("sub-009 is the paper's number", o.read_tsv(fl, "participants.tsv").set_index("participant_id").Original_ID["sub-009"])''')
open('g.py','w').write(g)
r=open('run.py').read()
r=r.replace("def cached(files,stems,pos,workers=4): return [pickle.load(open(f,'rb')) for f in sorted(glob.glob(os.environ['TMPDIR']+'/cache/*.pkl'))]","def cached(files,stems,pos,workers=4): return [{'blink_r':dict(before=0.,veog=0.,template=0.),**pickle.load(open(f,'rb'))} for f in sorted(glob.glob(os.environ['TMPDIR']+'/cache/*.pkl'))]")
open('run.py','w').write(r)
E
cd - >/dev/null; $TMPDIR/venv/e/bin/python $TMPDIR/nb/tf.py | head -12
time $TMPDIR/venv/e/bin/python $TMPDIR/nb/run.py a > $TMPDIR/nb/a2.out 2>&1; tail -28 $TMPDIR/nb/a2.out | cut -c1-600
for x in b c d e; do $TMPDIR/venv/e/bin/python $TMPDIR/nb/run.py $x > $TMPDIR/nb/$x.full 2>&1; done; date -u; grep -h -e '^-->' -e Error $TMPDIR/nb/?.full
```

```
## code finding-cut-recording tag=finding-cut-recording
ses-01 | length 476.6 s | sounds 63 {'target': 10, 'standard': 44, 'novel': 9} | last sound code at 475.8 s | rows in events.tsv 184
ses-02 | length 581.6 s | sounds 198 {'target': 30, 'standard': 138, 'novel': 30} | last sound code at 562.8 s | rows in events.tsv 319
code/Step1_PreProcess_ODDBALL.m -> ['% Load BrainVision data', 'if subj==810 && session==1', "A = pop_loadbv(datalocation,[num2str(subj),'_',num2str(session),'_ODDBALL.vhdr']);", "B = pop_loadbv(datalocation,[num2str(subj),'_',num2str(session),'_ODDBALLb.vhdr']);", 'EEG=pop_mergeset(A,B); clear A B;']
sub-009 is the paper's number 810
files in the snapshot whose name holds 810 or ODDBALLb: none
## code finding-medication-label tag=finding-medication-label
            participants.tsv participant_id PDDys_4BIDS.xlsx ONOFF_4Oddball.mat
Original_ID                                                                    
820                       ON        sub-018               ON                OFF
ON first: {'participants.tsv': 13, 'PDDys_4BIDS.xlsx': 13, 'ONOFF_4Oddball.mat': 12} (the paper: 13 of 25)
## code finding-sound-delay tag=finding-sound-delay

real	0m4.287s
user	0m2.856s
sys	0m0.778s
sub-041_ses-01   CTL                 135                30               30            131           28          29             2                7        57             1                 1   True    0.26      190.0        117
sub-042_ses-01   CTL                 137                30               30            130           29          30             3                8        56             1                 1   True    0.18      129.8         65
sub-043_ses-01   CTL                 135                30               30            132           30          30             2                3        57             1                 1   True    0.89      193.1         81
sub-044_ses-01   CTL                 137                30               30            132      
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; for x in b c d e; do echo "=== $x"; awk '/^main reading under the four/{p=1} /^--> /{p=0; print} /^#### /{print} p' $x.full | grep -v 'without the pat\|signed score' | cut -c1-430; done
```

```
<persisted-output>
Output too large (31.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c2f3096d-ecbe-4d68-98f4-a6b9815ef2b4/tool-results/bvooakp3l.txt

Preview (first 2KB):
=== b
--> reproduced
--> partially_reproduced
--> reproduced
--> reproduced
main reading under the four further seeds:
  [partially_reproduced] seed + 1000
    ON-CTL: significant 262-1500 ms +; all p<=.05 runs 262-1500 ms +, 124-208 ms +, 0-42 ms +, 78-110 ms +; largest mass 1933 (threshold 236, p = 0.002); 400-700 ms difference 1.52, t = 3.20
    OFF-CTL: significant none; all p<=.05 runs 398-430 ms +, 300-328 ms +, 134-156 ms +, 912-934 ms +, 582-602 ms +, 702-720 ms +, 524-536 ms +, 828-830 ms +; largest mass 36 (threshold 193, p = 0.175); 400-700 ms difference 1.15, t = 1.96
  [partially_reproduced] seed + 2000
    ON-CTL: significant 262-1500 ms +; all p<=.05 runs 262-1500 ms +, 124-208 ms +, 0-42 ms +, 78-110 ms +; largest mass 1933 (threshold 230, p = 0.001); 400-700 ms difference 1.52, t = 3.20
    OFF-CTL: significant none; all p<=.05 runs 398-430 ms +, 300-328 ms +, 134-156 ms +, 912-934 ms +, 582-602 ms +, 702-720 ms +, 524-536 ms +, 828-830 ms +; largest mass 36 (threshold 244, p = 0.183); 400-700 ms difference 1.15, t = 1.96
  [partially_reproduced] seed + 3000
    ON-CTL: significant 262-1500 ms +; all p<=.05 runs 262-1500 ms +, 124-208 ms +, 0-42 ms +, 78-110 ms +; largest mass 1933 (threshold 231, p = 0.001); 400-700 ms difference 1.52, t = 3.20
    OFF-CTL: significant none; all p<=.05 runs 398-430 ms +, 300-328 ms +, 134-156 ms +, 912-934 ms +, 582-602 ms +, 702-720 ms +, 524-536 ms +, 828-830 ms +; largest mass 36 (threshold 272, p = 0.180); 400-700 ms difference 1.15, t = 1.96
  [partially_reproduced] seed + 4000
[... 5 more lines not kept]
```

**Agent**

The cluster thresholds move more between seeds (193 to 300) than 5000 permutations should allow. I'm checking the permutation code before I rely on those tests.

**Agent calls Bash**

```bash
sed -n 60,175p entries/cavanagh-2018/oddball_stats.py; grep -o "OFF-CTL: .*threshold [0-9]*" $TMPDIR/nb/b.full | grep -o "largest mass.*" | head -12
```

```
if len(shape) == 1:
        return _max_mass_1d(t.astype(float), crit)
    out = np.zeros(len(t))
    for i, row in enumerate(np.abs(t)):
        lab, n = ndimage.label((row >= crit).reshape(shape), BOX)
        if n:
            out[i] = np.bincount(lab.ravel(), row)[1:].max()
    return out


def _null(a, b, kind, rng, n_perm, scheme, crit, shape, chunk):
    na, x = len(a), np.concatenate([a, b]).astype(np.float32)
    n, res = len(x), []
    total, total2 = x.sum(0), (x**2).sum(0)
    for lo in range(0, n_perm, chunk):
        m = min(chunk, n_perm - lo)
        if kind == "between":
            pick = np.zeros((m, n), np.float32)
            pick[np.arange(m)[:, None], np.argsort(rng.random((m, n)), 1)[:, :na]] = 1
            sa = pick @ x
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/h.py <<'E'
#%% code thr
a, b = erp("OFF","standard",MAIN)[:,FCZ][:,post], erp("CTL","standard",MAIN)[:,FCZ][:,post]
crit = stats.t.ppf(.975, 48)
N = [s._null(a, b, "between", np.random.default_rng(k), 5000, "code", crit, (751,), 500) for k in range(12)]
print("q95 by seed", [round(float(n[4749])) for n in N])
al = np.sort(np.concatenate(N)); print("pooled quantiles", {q: round(float(np.quantile(al,q))) for q in (.8,.9,.93,.94,.945,.95,.955,.96,.97,.99)})
print("share above pooled q95", [round(float((n>np.quantile(al,.95)).mean()),4) for n in N], "binomial SE", round((.05*.95/5000)**.5,4))
# independent plain check
r=np.random.default_rng(1); x=np.r_[a,b].astype(float); m=[]
for _ in range(3000):
    p=r.permutation(50); t_=stats.ttest_ind(x[p[:25]],x[p[25:]])[0]; run=best=0
    for v in np.abs(t_):
        run = run+v if v>=crit else 0; best=max(best,run)
    m.append(best)
print("plain loop, share above the same value", np.mean(np.array(m)>np.quantile(al,.95)))
E
time $TMPDIR/venv/e/bin/python $TMPDIR/nb/run.py h | tail -7
```

```
######## thr
q95 by seed [317, 281, 236, 292, 331, 233, 316, 307, 254, 263, 232, 278]
pooled quantiles {0.8: 31, 0.9: 86, 0.93: 151, 0.94: 191, 0.945: 222, 0.95: 278, 0.955: 339, 0.96: 432, 0.97: 676, 0.99: 1519}
share above pooled q95 [0.0524, 0.0504, 0.047, 0.052, 0.0538, 0.0458, 0.053, 0.0526, 0.0482, 0.0494, 0.045, 0.0504] binomial SE 0.0031
plain loop, share above the same value 0.05433333333333333
(2.2s)

real	0m5.073s
user	0m5.232s
sys	0m0.498s
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python3 - <<'E'
import re
for f in 'bcde':
    t=open(f+'.full').read()
    for sec in re.split(r'^######## ',t,flags=re.M)[1:]:
        n=sec.split('\n')[0]
        if 'four further seeds' not in sec or n in('f5c',): continue
        main=sec.split('\n[')[1]; seeds=sec.split('four further seeds:')[1].split('\n-->')[0].split('\n  [')[1:]
        print('##',n)
        L=[main.split('\n')[1:]]+[x.split('\n')[1:] for x in seeds]
        for k in range(len(L[0])):
            rows=[l[k] for l in L if k<len(l)]
            lab=re.split(r'[:(]',rows[0].strip())[0][:28]
            nums=[re.findall(r'-?\d+\.?\d*',r) for r in rows]
            if n in('f1std','f1nov','onoff','f2ctl','f2on','f2diff','f2lap','f2other','f3bctl','f3bpd','f3c','f3d'):
                th=[re.findall(r'threshold (\d+)|mass \d+/(\d+)',r) for r in rows]; p=[re.findall(r'p = (\d\.\d+)',r)[0] if re.findall(r'p = (\d\.\d+)',r) else '' for r in rows]
                sig=[re.findall(r'significant ([^;]*)|\*',r)[:1] for r in rows]
                print('  ',lab,'thr',[ (x[0][0] or x[0][1]) if x else '' for x in th],'p',p, 'spans' if n=='f2lap' else '', [re.findall(r'cluster (True|False)',r) for r in rows] if n=='f2lap' else '')
            else:
                for r in rows: print('     ',r.strip()[:240])
E
grep -A30 'main reading under the four further seeds' e.full | grep -A0 zzz; awk '/#### f5c/{p=1} /#### thirds/{p=0} p' e.full | sed -n '/four further/,$p' | grep '  Spearman:\|seed'
```

```
## f1std
   ON-CTL thr ['290', '236', '230', '231', '232'] p ['0.002', '0.002', '0.001', '0.001', '0.002']  
   OFF-CTL thr ['238', '193', '244', '272', '300'] p ['0.181', '0.175', '0.183', '0.180', '0.183']  
## f1nov
   ON-CTL thr ['215', '207', '205', '229', '208'] p ['0.014', '0.016', '0.015', '0.017', '0.016']  
   OFF-CTL thr ['218', '249', '238', '264', '197'] p ['0.095', '0.105', '0.102', '0.104', '0.083']  
   mean difference over the tim thr ['', '', '', '', ''] p ['', '', '', '', '']  
## onoff
   standard FCz  thr ['195', '200', '170', '162', '167'] p ['1.000', '1.000', '1.000', '1.000', '1.000']  
   novel FCz  thr ['196', '196', '201', '228', '209'] p ['0.408', '0.406', '0.414', '0.419', '0.420']  
   target POz  thr ['189', '219', '195', '237', '180'] p ['1.000', '1.000', '1.000', '1.000', '1.000']  
   change Fz  thr ['122', '120', '124', '129', '120'] p ['0.562', '0.571', '0.561', '0.565', '0.561']  
   change Fz, Laplacian  thr ['314', '339', '344', '332', '354'] p ['1.000', '1.000', '1.000', '1.000', '1.000']  
## f2ctl
   CTL  thr ['122', '125', '135', '128', '121'] p ['0.244', '0.242', '0.255', '0.254', '0.241']  
## f2on
   ON  thr ['135', '132', '131', '124', '132'] p ['0.010', '0.010', '0.011', '0.009', '0.010']  
## f2diff
   ON-CTL  thr ['145', '132', '142', '146', '147'] p ['0.031', '0.030', '0.033', '0.033', '0.030']  
   OFF-CTL  thr ['122', '133', '124', '123', '138'] p ['0.109', '0.115', '0.103', '0.113', '0.121']  
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -A3 "habituation to novel events\|we thank\|limitation" paper/*.txt | cut -c1-900 | head -40; ls paper; python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/cavanagh-2018.yaml'))
for c in d['claims'][:3]+d['claims'][10:12]: print({k:v for k,v in c.items() if k not in('criterion','statement')})
print([c['id'] for c in d['claims'] if not c.get('quote')])
print(d['schema_version'],d['checks'])
E
python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d['properties']['findings'],indent=0)[:4500])"
```

Result: not kept, because it reads the paper's text.

**Agent**

The seed ranges are in and every outcome is stable against the dev run. Now I'm writing the conclusions and record text once, in a single source that builds both the notebook and the attempt YAML.

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/out.py <<'E'
# one source for the notebook's conclusions and the attempt record
R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
ICA = ("The components are fitted with another optimiser of the same model (logistic infomax by Picard, on every second sample) in place of runica, "
       "which the paper's code calls without options.")
BL = "Open detail O1. The authors picked blink components by eye, numbered for their own decomposition (Step1), so the two automatic rules in their APPLE_PDDys.m are run in place of it"
BL_same = BL + "; both give this outcome."
BL_as = BL + ", and they give different outcomes. Assumed is the rule on the correlation with the VEOG (z over 3, or the largest), because it is listed first and uses a direct recording of the eye. It was fixed before any result was seen."
CUT_W = "Session 1 of sub-009 (ON) holds 63 of 200 trials, as the second file that Step1 merges for it is not in the dataset. It is kept in averages over all trials; leaving it out gives the same outcome."
CUT_C = "Session 1 of sub-009 (ON) stops after 63 of 200 trials and has no last third of the task, so it is left out of analyses of change over trials (24 ON sessions, where the paper has 25). Keeping it gives the same outcome."
CUT_K = "The pair of the cut recording (sub-009, session 1) is matched without it, and its ON contrast is cut to its few trials apart; it is left out of the analyses of thirds (24 pairs ON). Step4 read literally would cut the whole matched set to 9 trials per condition, which is shown as a variant."
MED_same = "The dataset disagrees with itself on which session of sub-018 (820) was ON. participants.tsv is followed; the label in the paper's ONOFF_4Oddball.mat gives the same outcome."
MED_as = "The dataset disagrees with itself on which session of sub-018 (820) was ON. Assumed is participants.tsv, because it agrees with PDDys_4BIDS.xlsx and with the paper's 13 patients who were ON first. The label in the paper's ONOFF_4Oddball.mat gives a different outcome."
PERM = "The paired permutations shuffle all rows without keeping the pairs, as Run_Thresh_1D.m does; flipping signs within people, the standard choice, gives the same outcome."
Q1 = " Question for the authors: which components were removed from each recording, and what did they look like (Step1 lists them by number only)?"
Q2 = " Question for the authors: is Figure 2A first minus last third, as the Methods and Step3 have it, or last minus first, as its legend says?"
QM = " Question for the authors: in which session was patient 820 ON medication, and which label did the published analysis use?"
O3 = "Open detail O3. The Methods say power, the code takes twice the absolute value of the FFT coefficient. "
O8 = "Trials are put in order of time before they are split in thirds, as the Methods say. Step4 leaves the trials of a set that was cut to size in shuffled order (O8)"
SVM = "The support vector machine is solved with an own implementation of the standard dual (box constraint 1), in place of MATLAB's fitcsvm."
F20 = "Variants are run with 20 repeats per contrast, the main reading and its seeds with the paper's 50."
F7D = "The three claims on Figure 7 describe one computation, so they share the generator of fig7-about-thirty-features."

C = {}
def add(id, title, outcome, test, result, notes, dev=(), measured=None, assumed=False, seed=False):
    C[id] = dict(title=title, outcome=outcome, test=test, result=result, notes=notes, dev=list(dev), measured=measured, assumed=assumed, seed=seed)

add("table1-groups-matched", "Groups matched in sex, age, education, MMSE, NAART and BDI", R,
 "Two-sample t test for each measure of Table 1 that the dataset holds, from the sheet `code/PDDys_4BIDS.xlsx`. Parental education is the mean of the mother's and the father's years, or the one that is given.",
 "No measure differs between the groups (smallest p 0.20, for BDI). Each group has 16 men, sexes are equal within every pair, and the mean ages are 69.68 and 69.32 years, the paper's values. The t values for age, education, MMSE, NAART, BDI and parental education are the paper's to two decimals. Two people have no parental education, so that test has 46 degrees of freedom.",
 "16 and 16 men, 9 and 9 women; mean age 69.68 and 69.32 years, t(48) = 0.14, p = 0.89. Education 17.24 and 16.40 years (paper 17.24 and 16.42), t = 0.98, p = 0.33. Parental education 12.92 and 11.98 (paper 12.98 and 12.11), t(46) = 1.07, p = 0.29. MMSE t = -0.27, NAART t = -0.37, BDI t = 1.31, p = 0.20. The t values equal those of Table 1.",
 ["One entry of education, 16+, is read as 16.", "Parental education is missing for two people (46 degrees of freedom, where the paper has 48), and how the paper combined the two parents is not stated; their mean is used."], [16, 16, 69.68, 69.32])
add("target-counts-accurate", "Target counts within one: ON and CTL 100%, OFF 92%", P,
 "Reported counts in `code/PDDys_4BIDS.xlsx`, one per block, against the 15 targets of each block, under the three readings of the percentage.",
 "Two of the three values match under every reading. ON is 100% (13 people) and OFF is 91.7% (11 of 12, the paper has 92%). CTL is 95.8% by people (23 of 24), below the paper's 100%, because of one entry of 75 for participant 892. Read as 15, that entry gives 100%, so a typing error in the sheet would explain the difference; the data cannot show that it is one. Counts exist for the first visit only, so the ON and OFF values are of different people.",
 "Reading (a), people within one in both blocks, gives ON 100% (13 people), CTL 95.8% (23 of 24) and OFF 91.7% (11 of 12); (b) blocks 100, 97.9 and 95.8%; (c) mean count 100, 95.8 and 91.7%, total count 100, 91.7 and 91.7%. ON and OFF match under each and CTL under none. The CTL value fails on one entry, 75 for participant 892 in block 1 (15 targets were played); with it read as 15, CTL is 100%. The criterion names no partial outcome; two of its three values match, so the effect holds in part.",
 ["The criterion lists three readings of the percentage; none matches all three values, and all three match ON and OFF.", "Counts are in the dataset for each patient's first visit only, so ON is of 13 people and OFF of 12, where the paper does not say so.", "One control (896) has no counts and is left out."], [100, 95.8, 91.7])
add("updrs-no-medication-change", "UPDRS does not differ between ON and OFF", R,
 "Paired t test of the UPDRS motor scores in `code/IMPORT_ME.xlsx`, which agree with `code/PDDys_4BIDS.xlsx`.",
 "The scores do not differ significantly: ON 23.36, OFF 24.80, t(24) = -1.02, p = 0.32. These are the paper's values.",
 "ON 23.36 (SD 9.87), OFF 24.80 (8.66), paired t(24) = -1.02, p = 0.32, difference -1.44; equal to the paper's values.", [], [23.36, 24.8])
add("years-dx-levodopa-dose", "Years since diagnosis correlate with levodopa dose", R,
 "Years since diagnosis against the levodopa-equivalent dose in `code/IMPORT_ME.xlsx`, by Pearson and by Spearman.",
 "The Pearson correlation is 0.596 (p = 0.0017), the paper's .60. Spearman gives 0.553 (p = 0.0041), also within tolerance.",
 "Pearson r = 0.596, p = 0.0017; Spearman 0.553, p = 0.0041; n = 25. Both readings match .60.", ["The coefficient is not named in the paper; both readings are shown and both match."], 0.596)

add("fig1-standard-enhanced-in-pd", "Late standard ERP larger in PD, ON and OFF", P,
 "ERP to standards at FCz, 0 to 1500 ms, two-sample cluster permutation tests against controls (shared methods A, B, C, E).",
 "ON medication the ERP to standards at FCz is larger than in controls from 262 to 1500 ms (cluster mass 1933 against a threshold of 290, p = 0.002). OFF medication no cluster survives: the largest has mass 36 against 238. The OFF difference over 400 to 700 ms has the same direction and is smaller (1.15 against 1.52, t = 1.96 against 3.20). All four readings and all five seeds give this outcome.",
 "ON against CTL, a cluster from 262 to 1500 ms with PD larger (mass 1933, threshold 290, p = 0.002). OFF against CTL, no significant cluster (largest mass 36, threshold 238, p = 0.18), although the mean from 400 to 700 ms is larger by 1.15 (t = 1.96; ON 1.52, t = 3.20). Under the five seeds the thresholds are 230 to 290 (ON) and 193 to 300 (OFF), p 0.001 to 0.002 and 0.175 to 0.183, and the outcome is the same.",
 [ICA, BL_same, CUT_W, MED_same])
add("fig1-novel-enhanced-on", "Novel ERP larger ON, a trend OFF", R,
 "As for standards, on the ERP to novel sounds at FCz.",
 "ON medication the novel ERP at FCz is larger than in controls from 130 to 296 ms and from 1050 to 1500 ms. OFF medication no cluster is significant (largest mass 111 against 218), and the difference over the time of the ON clusters has the same sign (1.34, ON 2.10). All readings and seeds agree.",
 "ON against CTL, clusters from 1050 to 1500 ms (mass 538, threshold 215, p = 0.014) and 130 to 296 ms, PD larger. OFF against CTL, none (largest mass 111, threshold 218, p = 0.095); over the time of the ON clusters the mean difference is 2.10 ON and 1.34 OFF. Over the five seeds p is 0.014 to 0.017 (ON) and 0.083 to 0.105 (OFF), same outcome.",
 [ICA, BL_same, CUT_W, MED_same])
add("fig1-topography-frontal-midline", "PD larger at frontal midline sites in every condition", P,
 "Mean from 400 to 700 ms per electrode, two-sample t tests without correction, read at Fz and FCz (shared method F).",
 "The PD minus control difference is positive at Fz and FCz in all six contrasts. It is significant at FCz in all three conditions ON medication (t = 3.20, 2.37 and 3.01) and at neither site OFF medication (smallest p 0.056, standards at FCz). Under the template rule for blinks, the OFF difference to targets at Fz reaches p = 0.047, which would make the claim reproduced. The outcome rests on the choice of blink rule, and on a p value close to the threshold.",
 "Positive at both sites in 6 of 6 contrasts. ON significant at FCz for standards (t = 3.20, p = 0.002), targets (2.37, 0.022) and novels (3.01, 0.004). OFF not significant at either site (FCz standards p = 0.056, Fz targets p = 0.078). With the template rule for blinks OFF targets at Fz have p = 0.047 and the outcome is reproduced; the other readings give the same as the main one. PD is larger at central sites near the midline (CP1, C1, CPz, C3, CP3, Cz) as well." + Q1,
 [ICA, BL_as, CUT_W, MED_same], assumed=True)
add("p3a-trend-larger-in-pd", "P3a tends to be larger in PD, not significantly", R,
 "Highest value from 325 to 375 ms of each person's novel ERP at FCz, two-sample t tests.",
 "The P3a is larger in both medication states and in neither significantly: ON t = 1.59, p = 0.12, OFF t = 1.00, p = 0.32 (the paper has 1.90 and 1.56). The code's measure, the mean from 324 to 376 ms, gives 1.48 and 0.81. All readings agree.",
 "ON t(48) = 1.59, p = 0.12, difference 0.91; OFF t(48) = 1.00, p = 0.32, difference 0.68. The paper has 1.90 and 1.56. With the mean from 324 to 376 ms (Step3) 1.48 and 0.81.",
 [ICA, BL_same, CUT_W, MED_same])
add("p3a-highpass-1hz-reverses-trend", "A 1 Hz high-pass reverses the P3a trend", P,
 "The same measure and test on data high-pass filtered at 1 Hz with the filter of Step2.",
 "Both t values fall when the high-pass filter is raised to 1 Hz (ON 0.36, OFF 0.65), and the group difference is nearly gone, but it stays positive where the paper reports -.25 and -.75. All readings give this. With the code's measure and the cut recording left out, the ON value is -0.02.",
 "ON t = 0.36, p = 0.72, OFF t = 0.65, p = 0.52, against 1.59 and 1.00 at 0.1 Hz; the paper has -.25 and -.75. The trend goes away and does not reverse. With the mean from 324 to 376 ms 0.21 and 0.30.",
 [ICA, BL_same, CUT_W, MED_same, "No script of the paper makes the 1 Hz files. As the criterion says, the filter of Step2 (eegfiltfft) with its cutoff changed is used."])
add("no-on-off-eeg-differences", "No EEG contrast differs between ON and OFF", R,
 "Paired cluster permutation tests of ON against OFF: standard and novel ERPs at FCz, target ERP at POz, and the change over novel trials at Fz in voltage and with the Laplacian.",
 "None of the five contrasts has a significant cluster. The largest is in the novel ERP (mass 21 against 196, p = 0.41). All readings and seeds agree, and so does flipping signs within pairs.",
 "Largest cluster mass and threshold: standard FCz 0 and 195, novel FCz 21 and 196, target POz 0 and 189, change at Fz 20 and 122, change at Fz with the Laplacian 0 and 314. The nearest to significance under any reading is the change at Fz with the code's medication labels (97 against 126, p = 0.088). Over the five seeds the p values move by at most 0.014.",
 [ICA, BL_same, CUT_C, MED_same, PERM])

add("fig2a-controls-habituate", "Controls' novel ERP gets smaller, 400 to 700 ms", N,
 "Last minus first third of novel trials at Fz in controls (O2, the sign that fits the words of the Results), against zero with the single-group test of Run_Thresh_1D.",
 "The controls' ERP at Fz does not get smaller. From 400 to 700 ms it is 0.85 higher in the last third than in the first (t = 1.48, p = 0.15), and no cluster in the whole epoch is significant (largest mass 42 against 122). Under the template rule for blinks the increase is larger (1.30, p = 0.022) and still no cluster survives. The direction is opposite to the paper's words, and fits its curves only if they show first minus last third, as the paper's Methods and Step3 have it. Simulated groups without a change get a significant cluster in 7.2% of cases with the code's permutation and 6.0% with sign flips, so the way of permuting does not explain the result.",
 "Mean from 400 to 700 ms, last minus first third, +0.85 (t(24) = 1.48, p = 0.153). No significant cluster (largest mass 42, threshold 122, p = 0.24; over five seeds thresholds 121 to 135, p 0.241 to 0.255, same outcome). Template rule for blinks +1.30, t = 2.44, p = 0.022, largest mass 128 against 139. The sign is opposite to the claim's; Step3 computes first minus last, so the paper's words and its computation may disagree." + Q2,
 [ICA, BL_same, "The change is last minus first third, the sign that fits the words of the Results (O2). The Methods, the code and the first sentence of the Results give first minus last.", PERM])
add("fig2a-on-sensitization", "ON, the novel ERP gets larger, 700 to 900 ms", P,
 "The same test in the ON sessions.",
 "ON medication the ERP at Fz changes over the task at about the paper's time, in the opposite direction. It is lower in the last third from 650 to 826 ms (mass 284 against 135, p = 0.010), and the mean from 700 to 900 ms falls by 1.95 (t = -2.98, p = 0.007). The criterion counts a cluster of opposite sign as partial, because the sign the paper used is in doubt. OFF medication no cluster is significant. All readings and seeds agree.",
 "A cluster from 650 to 826 ms with the last third lower (mass 284, threshold 135, p = 0.010; over five seeds thresholds 124 to 135, p 0.009 to 0.011). Mean from 700 to 900 ms -1.95, t(23) = -2.98, p = 0.007. The timing is the paper's and the direction is opposite to its words, which is the partial outcome the criterion names. OFF has no cluster (mass 46 against 106; mean -0.73, p = 0.165)." + Q2,
 [ICA, BL_same, CUT_C, MED_same, "The change is last minus first third (O2); see fig2a-controls-habituate.", PERM])
add("fig2a-pd-ctl-change-differs", "PD change over trials larger than controls'", N,
 "Last minus first third at Fz, ON and OFF against controls, two-sample cluster tests, and the 400 to 700 ms map.",
 "PD and controls differ in the direction opposite to the paper's words: the change at Fz is lower in PD, by 2.08 ON (t = -2.54, p = 0.015) and 1.62 OFF (t = -2.44, p = 0.018) over 400 to 700 ms. ON the cluster from 578 to 732 ms is significant (mass 197 against 145); OFF none is (80 against 122). At FCz neither contrast differs (p = 0.51 and 0.86). Under the template rule for blinks both contrasts have a significant cluster of opposite sign, which the criterion counts as partial. A group difference in the change over trials at Fz is therefore in the data, and its direction and its strength OFF medication are what fail.",
 "ON against CTL, a cluster from 578 to 732 ms with PD lower (mass 197, threshold 145, p = 0.031); OFF against CTL none (mass 80, threshold 122, p = 0.109). Mean from 400 to 700 ms at Fz -2.08 (t = -2.54, p = 0.015) and -1.62 (t = -2.44, p = 0.018); FCz t = -0.67 and 0.17. Over five seeds p is 0.030 to 0.033 and 0.103 to 0.121, same outcome. With the template rule both have clusters of opposite sign (454 to 738 and 410 to 666 ms) and the outcome is partially reproduced." + Q1 + Q2,
 [ICA, BL_as, CUT_C, MED_same, "The change is last minus first third (O2); see fig2a-controls-habituate."], assumed=True)
add("fig2b-laplacian-frontal-midline", "Group difference over frontal midline after a Laplacian", R,
 "Surface Laplacian (laplacian_perrinX.m) of the thirds, then the tests of the claim before, with the sign found there in voltage.",
 "With the Laplacian the group difference is still found at Fz, with the sign found in voltage (PD lower). ON it is significant in the 400 to 700 ms map (t = -2.32, p = 0.025) and not as a cluster. OFF it is significant in both, with a cluster from 374 to 710 ms and t = -3.28. Few other sites are significant: P3 ON, PO3 and AF4 OFF, all of opposite sign. FCz does not differ. All readings and seeds agree. The direction is again opposite to the paper's words.",
 "The sign in voltage is negative (PD lower) for both. ON, no significant cluster at Fz, map at Fz t = -2.32, p = 0.025; significant sites Fz and, with opposite sign, P3. OFF, a cluster from 374 to 710 ms at Fz, map t = -3.28, p = 0.002; significant sites Fz and, with opposite sign, PO3 and AF4. FCz is not significant (p = 0.73 and 0.74). The five seeds give the same clusters and outcome.",
 [ICA, BL_same, CUT_C, MED_same])
add("fig2c-off-habituation-years-dx", "OFF, change correlates with years since diagnosis", N,
 "Spearman correlation of the change at Fz (400 to 700 ms) with years since diagnosis, with both signs of the change, with and without the patient with most years.",
 "OFF medication, rho is 0.39 (p = 0.054) with the change as first minus last third, and 0.32 (p = 0.13) without the patient diagnosed 20 years ago. The paper has .50 and .43. The correlation has the paper's sign only for first minus last, where more years go with a larger decline of the ERP. The outcome rests on two assumptions, as the template rule for blinks (0.41, p = 0.044) and the code's medication labels (0.40, p = 0.049) bring the first value just under 0.05, which would be partial.",
 "First minus last third, rho = 0.39, p = 0.054 (n = 25); without the outlier (20 years) 0.32, p = 0.132. Last minus first gives the same values with a negative sign. A positive correlation (first minus last) means that more years go with a larger drop of the voltage at Fz, not with less habituation. Template rule 0.41 (p = 0.044) and 0.33; code's medication labels 0.40 (p = 0.049) and 0.32; both partially reproduced. The result is close to the threshold in every reading." + Q1 + Q2 + QM,
 [ICA, BL_as, MED_as], [0.39, 0.32], assumed=True)
add("fig2c-on-no-correlation", "ON, no correlation with years since diagnosis", R,
 "The same correlation in the ON sessions.",
 "ON medication the correlation is not significant: rho = 0.29 for first minus last third, p = 0.17 (n = 24). The paper has .10. All readings agree. The value is not far below the OFF one (0.39), so the data do not show that the two states differ.",
 "rho = 0.29 (first minus last), p = 0.171, n = 24; with the cut recording 0.29, p = 0.154, n = 25. The paper has .10. The OFF value is 0.39, and the difference between the states is not tested.",
 [ICA, BL_same, CUT_C, MED_same])
add("fig2c-off-correlation-frontal-midline", "OFF correlation specific to frontal midline", N,
 "The same correlation at each of the 60 electrodes, p < 0.05 without correction, with the sign that makes Fz positive.",
 "The correlation is not specific to frontal midline sites. It is highest at C5 (0.46), significant at C5 and PO7, and below the threshold at Fz (0.39, p = 0.054). FCz shows none (0.06). The template rule for blinks and the code's medication labels bring Fz just under 0.05, which would be partial, with C5 and PO7 still in the list. With 60 electrodes and no correction, about three are expected below 0.05 by chance.",
 "Sign first minus last. Highest rho at C5 (0.46); significant positive C5 and PO7, negative P4 and C2; Fz 0.39 (p = 0.054), FCz 0.06. With the template rule Fz, C5 and PO7 are significant and the highest is PO7 (0.46); with the code's medication labels likewise; both partially reproduced. Readings (a) and (b) of the criterion hold under none." + Q1 + QM,
 [ICA, BL_as, MED_as, "The electrodes next to the midline over frontal and central sites are read as AFz, Fz, F1, F2, FCz, FC1, FC2, Cz, C1 and C2, a choice made here. It does not decide the outcome."], assumed=True)
add("habituation-novel-only", "No change over trials for standards and targets", R,
 "Last minus first third of standards and of targets, each group against zero and PD against controls, at Fz (a) and at the sites of Figure 1 (b).",
 "None of the twenty tests of the two readings of the site has a significant cluster. The nearest is the controls' change to standards at Fz (mass 116 against 130, p = 0.058). The outcome depends on the blink rule: with the template rule, controls change to standards at Fz from 1058 to 1374 ms, and ON patients to targets at POz from 1412 to 1500 ms, which would be not reproduced.",
 "Reading (a), Fz for both, no significant cluster in ten tests; the largest relative to its threshold is CTL standards (116 against 130, p = 0.058; over five seeds p 0.055 to 0.068, never significant). Reading (b), FCz and POz, none in ten. With the template rule for blinks CTL standards at Fz (1058 to 1374 ms, p = 0.013) and ON targets at POz (1412 to 1500 ms, p = 0.042) are significant and the outcome is not reproduced." + Q1,
 [ICA, BL_as, CUT_C, MED_same, PERM], assumed=True)

add("fig3a-novel-low-frequency-itpc", "Phase consistency to novels at 2 to 4 Hz", R,
 "ITPC at FCz over all novel trials, wavelets of width 4/(2 pi f) at 50 frequencies from 1 to 50 Hz.",
 "The controls' phase consistency at FCz is highest at 2.41 Hz, 350 ms after the sound (0.483). Over all sessions the maximum is at the same frequency (0.444). All readings and the code's wavelet width put it between 2.2 and 2.7 Hz.",
 "Controls, maximum 0.483 at 2.41 Hz and 350 ms; all sessions 0.444 at 2.41 Hz and 302 ms; code's wavelet width 0.487 at 2.45 Hz and 0.448 at 2.26 Hz.",
 [ICA, BL_same, CUT_W, MED_same])
add("fig3b-controls-itpc-declines", "Controls' phase consistency declines", R,
 "Paired t tests of the first against the last third at each frequency and time, with the two-dimensional cluster permutation test.",
 "In controls phase consistency is higher in the first third than in the last over a cluster from 1.4 to 4.2 Hz and 0 to 1072 ms (mass 10450 against 4151, p = 0.003). A later cluster at 2.1 to 4.9 Hz has the opposite sign and is not significant (p = 0.082). All readings, seeds, the code's wavelet width, 1000 permutations and sign flips agree.",
 "Cluster from 1.4 to 4.2 Hz, 0 to 1072 ms, first third higher, mass 10450, threshold 4151, p = 0.003; over five seeds thresholds 3922 to 4178, p 0.002 to 0.005. A cluster of opposite sign, 2.1 to 4.9 Hz and 934 to 1486 ms, has p = 0.082. Each third holds 9 or 10 trials in every person.",
 [ICA, BL_same, PERM.replace("Run_Thresh_1D", "Run_Thresh_2D")])
add("fig3b-pd-itpc-no-change", "PD phase consistency does not change", R,
 "The same test in the ON and in the OFF sessions.",
 "Neither PD state has a significant cluster: ON the largest mass is 928 against 3830 (p = 0.55), OFF 492 against 3738 (p = 0.86). All readings, seeds and variants agree.",
 "ON largest mass 928, threshold 3830, p = 0.550 (five seeds 0.542 to 0.560); OFF 492, 3738, p = 0.857 (0.852 to 0.858).",
 [ICA, BL_same, CUT_C, MED_same, PERM.replace("Run_Thresh_1D", "Run_Thresh_2D")])
add("fig3c-ctl-off-itpc-change", "Decline larger in controls than OFF", R,
 "First minus last third, controls against OFF, two-sample t tests with the two-dimensional cluster test.",
 "The decline is larger in controls than OFF medication over a cluster from 1.5 to 3.3 Hz and 14 to 750 ms (mass 4224 against 3382, p = 0.028). The five seeds and the code's own test and wavelet width agree. The result is not far from the threshold, and two readings miss it: the template rule for blinks (p = 0.055) and the code's medication labels (p = 0.068), which would be partial.",
 "Cluster from 1.5 to 3.3 Hz, 14 to 750 ms, controls higher, mass 4224, threshold 3382, p = 0.028 (five seeds 0.026 to 0.031). Code's width p = 0.017, code's paired test p = 0.019. Template rule for blinks p = 0.055 and code's medication labels p = 0.068, both partially reproduced." + Q1 + QM,
 [ICA, BL_as, MED_as], assumed=True)
add("fig3d-ctl-on-itpc-uncorrected", "Decline larger in controls than ON, only uncorrected", R,
 "The same test, controls against ON.",
 "In the 2 to 4 Hz band 420 of 6759 points have p <= 0.05 with the larger decline in controls, and no cluster survives correction (largest mass 469 against 3607, p = 0.86). All readings, seeds and variants agree. The uncorrected part is weak evidence: 6.2% of the points, where 2.5% are expected in this direction by chance.",
 "420 of 6759 points in the 2 to 4 Hz band with p <= 0.05 and controls higher (highest t 2.57); largest cluster 1.9 to 2.2 Hz, mass 469, threshold 3607, p = 0.861 (five seeds 0.857 to 0.865).",
 [ICA, BL_same, CUT_C, MED_same])
add("fig4ab-pca-factors", "Three PCA factors: P3a, P3b and novelty P3", R,
 "Temporal PCA of the novel ERPs of all sets with seven promax-rotated factors; factors matched by the latency of their loading and by their map.",
 "Three factors match. One has its loading at 364 ms and its map largest at FCz (P3a-like), one at 510 ms and Fz (novelty-P3-like), and one at 680 ms and Pz (P3b-like). Both readings of the P3a range, all readings of the preprocessing, and ten factors in place of seven agree.",
 "Of seven factors (24.2, 21.8, 7.0, 6.3, 4.0, 3.1 and 2.3% of variance), factor 2 peaks at 364 ms with its map largest at FCz, factor 3 at 510 ms with Fz, factor 1 at 680 ms with Pz. With ten factors, as in Step7, the peaks are 352, 510 and 678 ms with the same sites.",
 [ICA, BL_same, CUT_W, MED_same, "The two later factors must have their loading peak by 1000 ms, and maps are read at the time the factor's ERP peaks at Fz or Pz. The paper gives no rule for the match; the limit is a choice made here.", "Step7 keeps ten factors where the Methods say seven. Seven is the main result."])
add("fig4c-habituation-not-one-component", "Change differs in both P3b-like and novelty-P3-like factors", R,
 "The loadings of the matched factors applied to the first and last thirds; the change from 400 to 700 ms, PD against controls at Fz and FCz.",
 "Both later factors carry the group difference with the sign found in voltage (PD lower). At Fz the novelty-P3-like factor gives t = -2.66 ON and -2.80 OFF, and the P3b-like factor -3.04 ON and -1.93 OFF (p = 0.060). The P3a-like factor shows none (t = 0.32 and 0.26). With the template rule for blinks only the novelty-P3-like factor holds, which would be partial. The direction is opposite to the paper's words, as in Figure 2.",
 "PD minus CTL at Fz: novelty-P3-like factor ON t = -2.66, p = 0.011, OFF t = -2.80, p = 0.007; P3b-like factor ON t = -3.04, p = 0.004, OFF t = -1.93, p = 0.060; P3a-like factor ON t = 0.32, OFF t = 0.26. The signs are those of the voltage. With the template rule the P3b-like factor (peak 784 ms) does not hold and the outcome is partially reproduced. Ten factors give the same as seven." + Q1,
 [ICA, BL_as, CUT_C, MED_same, "The sign required is the one found in voltage in this attempt (PD lower), as the criterion says, although fig2a-pd-ctl-change-differs is not reproduced."], assumed=True)

add("fig5b-max-accuracy", "Highest accuracy 82%, OFF, novel sounds", R,
 "Linear support vector machine on 60 x 50 FFT features, leaving out one matched pair at a time (shared method G).",
 "OFF medication against controls in the novelty condition is classified with 84% accuracy (sensitivity 80, specificity 88), where the paper has 82%. It is the highest of the six contrasts. Every reading gives 80 to 86%, and the five seeds 80 to 84%; under one seed the OFF standard condition is higher (84 against 82).",
 "Total accuracy 84% (sensitivity 80, specificity 88; binomial p against 50% below 0.0001). Five seeds 84, 80, 84, 84 and 82%. Others under the claim's seed: ON standard 56, ON target 56, ON novel 68, OFF standard 80, OFF target 72. OFF novelty is the highest in all readings and in four of the five seeds (under seed + 4000 OFF standard has 84). Squared amplitude 80%, template rule 86%, both together 80%. Matched trials per condition are 27 to 29 (paper 23 to 29).",
 [ICA, BL_same, O3 + "Both are run and both match.", CUT_K, MED_same, SVM, "The first 50 coefficients run from 0 to 64.5 Hz, not 1 to 50 Hz as the paper says; those past number 39 mirror lower ones (O4)."], 84.0)
add("fig5a-novelty-best-condition", "Novel sounds classify best, alike ON and OFF", P,
 "The six accuracies of the claim before, under this claim's own seed.",
 "Novel sounds give the highest accuracy in both states: ON 68% (standards 58, targets 54) and OFF 80% (standards 78, targets 74). The two states are not alike, as OFF is 12 points higher and the criterion allows 8.2. All readings and seeds agree, with differences of 12 to 22 points. OFF, the lead over standards is one or two people.",
 "ON standard 58, target 54, novelty 68%; OFF 78, 74 and 80%. Novelty is highest in both and the states differ by 12 points (criterion 8.2). Over five seeds the difference is 12 to 18 points, over the readings 12 to 22.",
 [ICA, BL_same, O3 + "Both are run and agree.", CUT_K, MED_same, SVM])
add("fig5c-confidence-years-dx-on-only", "Classifier confidence follows years since diagnosis, ON only", R,
 "Absolute distance of each held-out patient from the decision boundary against years since diagnosis, by Spearman and Pearson, in novelty (a) or any condition (b).",
 "ON medication, confidence in the novelty condition correlates with years since diagnosis (Spearman 0.42, p = 0.038), and OFF medication no condition does (0.22 to 0.38, p from 0.064). The support is weak. Pearson gives no significant correlation, squared amplitude gives an OFF correlation as well, and two of the five seeds give p = 0.052 and 0.054 for ON. The OFF values are close to the ON ones.",
 "Spearman, ON novel 0.42 (p = 0.038), standard 0.37 (0.068), target 0.25 (0.223); OFF novel 0.22 (0.297), standard 0.38 (0.064), target 0.34 (0.092). Reproduced under Spearman with readings (a) and (b); not under Pearson (ON novel 0.30, p = 0.143). Without the patient with most years ON novel is 0.43 (p = 0.038). ON novel over the five seeds 0.42, 0.42, 0.39, 0.39 and 0.42 (p 0.036 to 0.054), reproduced, reproduced, not, not, reproduced. Squared amplitude gives partially reproduced (OFF also significant). The signed score gives nothing (ON novel 0.09). Question for the authors: which correlation was used, and is the feature the amplitude or its square?",
 [ICA, BL_same, O3 + "Assumed is the amplitude, because the paper's code computes it; its square gives partially reproduced.", "Open detail O6. The correlation is not named. Reproduced under Spearman, which Step3 uses with years since diagnosis, and not under Pearson.", CUT_K, MED_same, SVM], assumed=True, seed=True)

add("fig6b-tertiles-lower-difference-lowest", "Thirds classify less well, their difference worst", R,
 "Features from the first, middle and last thirds of the matched novel trials, and from the last minus the first.",
 "In the mean over ON and OFF, all novel trials give 74%, the thirds 64, 68 and 67%, and the difference between last and first 42%, below chance. All seeds agree. The second part depends on how the difference is formed. With the spectra of trial-by-trial differences it gives 72%, and with the spectrum of the averaged difference 65%, and then it is not the lowest.",
 "ON all 68, first 65, middle 62, last 54, difference 42; OFF all 80, first 64, middle 74, last 80, difference 42; means 74, 64, 68, 67 and 42%. Over five seeds the mean for the difference is 40 to 45% and the outcome is the same. O7(b), spectrum of trial differences, gives 72% and O7(c), spectrum of the averaged difference, 65% for the difference; both partially reproduced. Question for the authors: how was the difference between thirds formed for classification?",
 [ICA, BL_same, O3 + "Both are run and agree.", "Open detail O7. Assumed is the difference of mean spectra (last minus first third), because the Methods take the difference between sets and the features are spectra, as the criterion says. The two other readings give partially reproduced.", O8 + "; the code's order gives the same outcome.", CUT_K, MED_same, SVM], assumed=True)
add("fig6b-accuracy-increases-over-tertiles", "Accuracy rises from the first to the last third", R,
 "The accuracies of the three thirds, for each state (a) and for their mean (b).",
 "The mean over ON and OFF rises from 63 to 70 and 71%, so the claim holds under reading (b). It comes from OFF medication alone, 64, 74 and 84%. ON medication accuracy is 62, 67 and 58%, lower in the last third than in the first, so reading (a) fails. All readings of the methods agree. One of the five seeds gives a mean of 65, 68 and 68% that does not rise at the end, which would be partial.",
 "Mean 63, 70 and 71% (reading b). OFF 64, 74 and 84; ON 62, 67 and 58 (reading a fails). Mean of the last third over the five seeds 68 to 71%; seed + 3000 gives 65, 68 and 68 (partially reproduced), the others reproduced. With the code's trial order both states rise (ON 56, 60, 65; OFF 64, 70, 80).",
 [ICA, BL_same, O3 + "Both are run and agree.", O8 + "; the code's order gives the same outcome.", CUT_K, MED_same, SVM, "The legend does not say whether the rise is in each state or in their mean. Reproduced under the mean (b), not under each (a)."], seed=True)
add("fig6c-off-correlation-grows", "OFF, confidence and years: correlation grows over thirds", R,
 "Confidence of the classifiers of each third and of the difference against years since diagnosis, OFF.",
 "OFF medication, the Spearman correlation rises from 0.14 to 0.35 and 0.52 (p = 0.007 in the last third), and is positive but small for the difference (0.12, p = 0.56). Pearson gives the same pattern. The rise depends on choices: squared amplitude has no steady rise, one of the five seeds has none by Spearman, and with the trial order the paper's code leaves, the pattern is gone (0.42, 0.17, 0.36).",
 "Spearman 0.14, 0.35 and 0.52 (p = 0.497, 0.085, 0.007), difference 0.12 (p = 0.559); Pearson 0.04, 0.37 and 0.69, difference 0.13. Last third over the five seeds 0.50 to 0.52; seed + 4000 gives 0.30, 0.28 and 0.50 (partially reproduced), the others reproduced. Squared amplitude 0.18, -0.03 and 0.53 (partially reproduced). Difference measure under O7(b) 0.53, under O7(c) 0.06. Code's trial order 0.42, 0.17, 0.36 and -0.05 (not reproduced). Questions for the authors: were the thirds of Figure 6 in order of time (Step4 leaves cut sets shuffled), which correlation was used, and is the feature the amplitude or its square?",
 [ICA, BL_same, O3 + "Assumed is the amplitude, because the paper's code computes it; its square gives partially reproduced.", "Open detail O6. Assumed is Spearman, which Step3 uses with years since diagnosis; Pearson gives the same outcome under the main reading.", "Open detail O7. The difference of mean spectra is used; both other readings give the same outcome.", O8 + "; that order gives not reproduced, and the order of time is assumed because the Methods describe it.", CUT_K, MED_same, SVM], assumed=True, seed=True)
add("fig6c-on-correlation-falls", "ON, the same correlation falls over thirds", P,
 "The same correlations ON medication.",
 "ON medication, the Spearman correlation is 0.31, 0.33 and 0.16 over the thirds. The last third is below the first without a steady fall, which is partial. None of the three is significant. Pearson falls steadily (0.38, 0.20, 0.03). Readings and seeds disagree: two of the five seeds, the code's medication labels, and the matched set cut to the short recording give a steady fall, and squared amplitude and the code's trial order give no fall.",
 "Spearman 0.31, 0.33 and 0.16 (p = 0.143, 0.121, 0.467), difference 0.41 (p = 0.048); Pearson 0.38, 0.20 and 0.03, difference 0.43. Last third over the five seeds 0.07 to 0.24; seeds + 1000 and + 2000 give reproduced (0.48, 0.43, 0.07 and 0.40, 0.39, 0.24), the others partially reproduced. Pearson, the code's medication labels and the strict matching give reproduced; squared amplitude (0.18, 0.45, 0.27) and the code's trial order (0.20, 0.02, 0.52) not reproduced. Questions for the authors: as for fig6c-off-correlation-grows." + QM,
 [ICA, BL_same, O3 + "Assumed is the amplitude, because the paper's code computes it; its square gives not reproduced.", "Open detail O6. Assumed is Spearman, which Step3 uses with years since diagnosis; Pearson gives reproduced.", O8 + "; that order gives not reproduced, and the order of time is assumed because the Methods describe it.", CUT_K + " It gives reproduced here, and is not adopted because it discards most trials of three complete recordings.", MED_as, SVM], assumed=True, seed=True)

add("fig7-about-thirty-features", "About 30 of 3000 features are enough", R,
 "Features removed one at a time in random order, and put back when the accuracy falls below 95% of the accuracy with all 3000; 50 repeats for each of four contrasts.",
 "The median over all 200 repeats is 30.0 features, 1.0% of 3000, as in the paper. The contrasts differ, with medians of 16 and 29 OFF (all novel trials, last third) and 50 and 36.5 ON, so reading (a) fails and (b) holds. The five seeds give 24 to 31.5, one of them (24.0) outside the tolerance of 25 to 35. Of the variants, the template rule with squared amplitude (24.0), the code's trial order (20.0) and the code's medication labels (23.0) fall below it. That about 1% of the features is enough holds in all of them (0.7 to 1.1%).",
 "Median over 200 repeats 30.0 (reading b); by contrast 16.0 (OFF, all novel), 50.0 (ON, all novel), 29.0 (OFF, last third) and 36.5 (ON, last third). Five seeds 30.0, 24.0, 25.0, 26.0 and 31.5; seed + 1000 is partially reproduced, the others reproduced. Median accuracy after removal is 69 to 82%, not below that with all features. Variants 20.0 to 29.5; code's medication labels 23.0 (not reproduced), template rule with squared amplitude 24.0 and code's trial order 20.0 (partially reproduced)." + QM,
 [ICA, BL + "; alone, both give this outcome.", O3 + "Alone, both give this outcome.", MED_as, CUT_K, O8 + "; that order gives partially reproduced.", F20, SVM, "The 5% is taken as a ratio, as in Step8. The Methods can be read as 5 percentage points, which was not run."], 30.0, assumed=True, seed=True)
add("fig7-delta-most-discriminating", "Delta band holds the most discriminating features", R,
 "Share of repeats in which a feature is kept, averaged over electrodes and the coefficients of each band.",
 "Delta has the highest share of kept features in all four contrasts (1.18, 2.67, 1.42 and 1.77%, against at most 2.08% in any other band of the same contrast). The five seeds agree, and so do bands by true frequency. Three variants give three of four contrasts: the code's medication labels, the matched set cut to the short recording, and the code's trial order. The lead is often small, 1.42 against 1.37% for theta in one contrast.",
 "Delta against the next band: OFF all novel 1.18 and 0.60%, ON all novel 2.67 and 2.08%, OFF last third 1.42 and 1.37%, ON last third 1.77 and 1.41%. Delta is highest in 4 of 4 contrasts under all five seeds. In 3 of 4 with the code's medication labels, the strict matching and the code's trial order (20 repeats each)." + QM,
 [ICA, BL_same, O3 + "Both are run and agree.", MED_as, CUT_K + " It gives partially reproduced here.", O8 + "; that order gives partially reproduced.", F20, F7D, SVM], assumed=True)
add("fig7-midline-features", "Midline areas heavily represented", P,
 "Delta-band share of kept features at Fz, FCz, Cz, CPz, Pz and POz against the other electrodes.",
 "Midline sites keep more delta features than the others in three of four contrasts (1.33 against 1.17, 3.33 against 2.59 and 3.17 against 1.62%), and fewer in the last third OFF (1.25 against 1.44%). The result is not stable: over the five seeds midline is higher in 3, 4, 4, 1 and 3 contrasts, so two seeds give reproduced and one not reproduced. Pz is at or below the mean of the other sites in all four contrasts, so parietal midline is not heavily represented here.",
 "Midline against other sites: OFF all novel 1.33 and 1.17%, ON all novel 3.33 and 2.59%, OFF last third 1.25 and 1.44%, ON last third 3.17 and 1.62%. Fz 1.00, 2.00, 1.00 and 4.00; Cz 1.00, 4.00, 1.50 and 6.00; Pz 0.50, 0.50, 0.50 and 0.00. Contrasts with midline higher over the five seeds 3, 4, 4, 1 and 3 (partially, reproduced, reproduced, not, partially). The readings give 2 or 3 of 4; the code's trial order gives 4 of 4.",
 [ICA, BL_same, O3 + "Both are run and agree.", MED_same, CUT_K, O8 + "; that order gives reproduced.", F20, F7D, SVM], seed=True)

D = "data"
FIND = [
 dict(kind="data_missing", about="data", severity="major", output="finding-cut-recording", statement="Session 1 of sub-009 (patient 810, ON medication) holds 63 of 200 sounds (44 standards, 10 targets, 9 novels) and ends 0.8 s after the last. The paper's code (code/Step1_PreProcess_ODDBALL.m) merges a second file, 810_1_ODDBALLb, for this session, and that file is not in the dataset. No analysis of change over the task can use this session. Nothing in the README or participants.tsv says that it is cut."),
 dict(kind="metadata_error", about="data", severity="major", output="finding-medication-label", statement="The files disagree on which session of sub-018 (patient 820) was ON medication. participants.tsv and code/PDDys_4BIDS.xlsx say session 1, code/ONOFF_4Oddball.mat, which the paper's scripts read, says session 2. Thirteen patients ON first, as the paper states, fits the first two (13 against 12). If the scripts were run with this file, the paper's ON and OFF sets have this patient's sessions exchanged. Three claims (fig2c-off-habituation-years-dx, fig2c-off-correlation-frontal-midline, fig3c-ctl-off-itpc-change) change outcome with the label."),
 dict(kind="metadata_insufficient", about="data", severity="major", output="finding-sound-delay", statement="The onsets of standard and target tones in the events.tsv files are the triggers, and the tones sounded 450 ms later; novel sounds started at their trigger. The README, dataset_description.json and the events.json sidecars do not say so. It is stated only in the paper and used in code/Step2_Get_Random_Effects_ERPs.m. The responses to all three sounds are aligned (first negative peak at 128 to 140 ms) only when it is applied. ERPs made from the onsets as given are 450 ms late for standards and targets and not for novels."),
 dict(kind="metadata_error", about="data", severity="minor", output="finding-target-count", statement="In code/PDDys_4BIDS.xlsx participant 892 has a target count of 75 for block 1, in which 15 targets were played (their block 2 count is 16), and participant 896 has none. Counts are given for one visit only, so there are none for the patients' second sessions."),
 dict(kind="metadata_insufficient", about="data", severity="minor", output="finding-task-label", statement="The task is named Rest in every file name, although each recording also holds the auditory oddball task (about 200 sounds). In channels.tsv the types and units of all channels are n/a, including the VEOG and the three accelerometer axes."),
 dict(kind="paper_inconsistency", about="paper", statement="The sign of the change over novel trials. The Methods, the first sentence of the Results on habituation and the code (Step3) take the first third minus the last; the Figure 2 legend says last minus first, and the words (controls' amplitudes diminish, PD enhanced over time) fit only that. In this attempt the voltage at Fz tends to rise over trials in controls and falls ON medication, so the paper's curves would be matched as first minus last, and its words on the direction of the ERP effects would be reversed. The decline of phase consistency in controls does reproduce as worded."),
 dict(kind="code_mismatch", about="paper", statement="The code differs from the Methods in several places. Step7 keeps ten factors, the Methods say seven. The P3a is a mean from 324 to 376 ms in Step3 and a peak in the Methods. Step2 uses wavelets of 3 to 10 cycles, the Methods 4/(2 pi f). Step3 runs 1000 permutations of the time-frequency tests, the Methods say 5000, and a paired t test between separate groups. The paired permutation tests shuffle all rows without keeping pairs. The classification features are amplitudes in Step4 and power in the Methods. None of these but the last changes an outcome here."),
 dict(kind="code_mismatch", about="paper", statement="Step4 leaves the trials of a set that was cut to the smallest count in shuffled order, and Step8 then takes their first, middle and last thirds, so for those people the thirds are not in order of time, as the Methods say. With that order the OFF correlation with years since diagnosis does not grow over the thirds and the ON one does not fall (fig6c-off-correlation-grows, fig6c-on-correlation-falls)."),
 dict(kind="paper_inconsistency", about="paper", statement="The classification features are called 1 to 50 Hz. With 76 samples at 100 Hz the first 50 FFT coefficients are 1.32 Hz apart and run from 0 to 64.5 Hz; those from number 40 on lie past the 50 Hz Nyquist limit and repeat lower ones, so about 11 of 50 features per electrode are copies."),
 dict(kind="paper_inconsistency", about="paper", statement="The Results give the accuracy of target counts for ON, OFF and CTL as if for all sessions. In the dataset counts exist for first visits only, and 100% ON and 92% OFF match the 13 and 12 patients who had that state first."),
 dict(kind="methods_unavailable", about="paper", statement="Question for the authors on O1. Blink components were chosen by eye and are listed by number for a decomposition that is not deposited. Which components were removed from each recording, and could the ICA weights be shared? The two automatic rules in APPLE_PDDys.m give different outcomes for seven claims (fig1-topography-frontal-midline, fig2a-pd-ctl-change-differs, fig2c-off-habituation-years-dx, fig2c-off-correlation-frontal-midline, habituation-novel-only, fig3c-ctl-off-itpc-change, fig4c-habituation-not-one-component)."),
 dict(kind="methods_unavailable", about="paper", statement="Question for the authors on O2. Do the curves and maps of Figure 2 show the first third minus the last, or the last minus the first? Which of the two correlates positively with years since diagnosis?"),
 dict(kind="methods_unavailable", about="paper", statement="Question for the authors on classification (O3, O6, O7, O8). Were the features the amplitude or the power of the FFT? Which correlation relates confidence to years since diagnosis in Figures 5C and 6C? How was the difference between the last and first thirds formed? Were the thirds in order of time? The answers bear on fig5c-confidence-years-dx-on-only, fig6b-tertiles-lower-difference-lowest, fig6c-off-correlation-grows and fig6c-on-correlation-falls."),
 dict(kind="methods_unavailable", about="paper", statement="Question for the authors on patient 820. In which session was this patient ON medication, and which label did the published analysis use? And can the second file of patient 810's first session be added to the dataset?"),
]
E
python3 - <<'E'
import os,yaml
ns={};exec(open(os.environ['TMPDIR']+'/nb/out.py').read(),ns);C=ns['C']
ids=[c['id'] for c in yaml.safe_load(open('claims/cavanagh-2018.yaml'))['claims']]
print(len(ids),set(ids)^set(C)); t=open(os.environ['TMPDIR']+'/nb/out.py').read()
print('—' in t,'rather' in t.lower())
from collections import Counter;print(Counter(c['outcome'] for c in C.values()),sum(c['assumed'] for c in C.values()),[k for k,c in C.items() if c['seed']])
E
date -u
```

```
35 set()
False False
Counter({'reproduced': 23, 'partially_reproduced': 8, 'not_reproduced': 4}) 13 ['fig5c-confidence-years-dx-on-only', 'fig6b-accuracy-increases-over-tertiles', 'fig6c-off-correlation-grows', 'fig6c-on-correlation-falls', 'fig7-about-thirty-features', 'fig7-midline-features']
Thu Dec 31 12:01:44 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python3 - <<'E'
p='out.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("OFF, the lead over standards is one or two people.","OFF, the lead over standards is 2 points, one person of 50.")
r("Three claims (fig2c-off-habituation-years-dx, fig2c-off-correlation-frontal-midline, fig3c-ctl-off-itpc-change) change outcome with the label.","Six claims change outcome with the label (fig2c-off-habituation-years-dx, fig2c-off-correlation-frontal-midline, fig3c-ctl-off-itpc-change, fig6c-on-correlation-falls, fig7-about-thirty-features, fig7-delta-most-discriminating).")
r("None of these but the last changes an outcome here.","Of those run here as variants, only the last changes an outcome.")
open(p,'w').write(s)
E
cd - >/dev/null
python3 - <<'E'
p='entries/cavanagh-2018/oddball_stats.py';s=open(p).read()
s=s.replace("- `perm1d`, `perm2d`: Run_Thresh_1D and Run_Thresh_2D (E).","- `cluster_test`: Run_Thresh_1D and Run_Thresh_2D (E).")
s=s.replace("- `features`, `leave_pair_out`","- `spectrum`, `leave_pair_out`")
open(p,'w').write(s)
E
grep -n "Rec\.P\|rather\|—" entries/cavanagh-2018/*.py; sed -i 's/(`Rec.P`)/(`P` in what `process` returns)/' entries/cavanagh-2018/oddball.py
cat > $TMPDIR/nb/build.py <<'E'
import os,re,sys,yaml,nbformat as nf,textwrap
B=os.environ['TMPDIR']+'/nb/'; E_='entries/cavanagh-2018/'
ns={};exec(open(B+'out.py').read(),ns);C,FIND=ns['C'],ns['FIND']
claims={c['id']:c for c in yaml.safe_load(open('claims/cavanagh-2018.yaml'))['claims']}
exec(open(B+'text.py').read())
cells=[]
def md(t): cells.append(nf.v4.new_markdown_cell(t.strip()))
def code(b,tag=None):
    c=nf.v4.new_code_cell(b.strip('\n')); c.metadata['tags']=[tag] if tag else []; cells.append(c)
def load(f):
    out=[]
    for c in re.split(r'^#%% ',open(B+f+'.py').read(),flags=re.M)[1:]:
        h,b=c.split('\n',1); h=h.split(); out.append((h[1],next((x[4:] for x in h if x.startswith('tag=')),None),b))
    return out
label={'reproduced':'reproduced','partially_reproduced':'partially reproduced','not_reproduced':'not reproduced'}
A={n:(t,b) for n,t,b in load('a')}
rows='\n'.join(f"| `{k}` | {C[k]['title']} | {claims[k]['source']} | tested |" for k in claims)
md(HEAD.replace('@ROWS@',rows))
code(A['imports'][1]); code(A['files'][1]); md(PRE); code(A['process'][1]); md(READ); code(A['tables'][1])
md(SANITY_HEAD); code(A['sanity'][1],'sanity'); code(A['clock'][1]); md(SANITY)
md(FINDHEAD)
for n,t,b in load('g'):
    md(FT[n]); code(b,t)
null=[x for x in load('c') if x[0]=='nullcheck'][0]
for f in 'bcdef':
    md(PART[f])
    for n,t,b in load(f):
        if n=='nullcheck': continue
        if t is None:
            md(HELP[n]); code(b); continue
        k=t[6:]; c=claims[k]; q=C[k]
        a='An assumption is involved: see the notes in the attempt record.' 
        md(f"### {q['title']}\n\n> {c['quote']}\n>\n> ({c['source']})\n\nClaim `{k}`: {c['statement']}\n\nTest: {q['test']}")
        code(b,t)
        if k=='fig2a-controls-habituate': code(null[2])
        extra=''
        if q['assumed']: extra+=' The outcome rests on an assumption, as readings give different outcomes.'
        if q['seed']: extra+=' It depends on the seed: the five seeds do not all give it.'
        md(f"**Result: {label[q['outcome']]}.** {q['result']}{extra}")
S='| Claim | Outcome | Rests on an assumption | Depends on the seed |\n|---|---|---|---|\n'+'\n'.join(f"| {C[k]['title']} (`{k}`) | {label[C[k]['outcome']]} | {'yes' if C[k]['assumed'] else ''} | {'yes' if C[k]['seed'] else ''} |" for k in claims)
md(SUMMARY.replace('@TABLE@',S)); code(SUMCODE); md(SUMEND)
nb=nf.v4.new_notebook(cells=cells); nb.metadata['kernelspec']=dict(name='python3',display_name='Python 3',language='python'); nb.metadata['language_info']=dict(name='python')
for i,c in enumerate(nb.cells): c['id']=f'c{i:03d}'
txt='\n'.join(c.source for c in cells); assert '—' not in txt and '–' not in txt.replace('','') or print('DASH',[l for l in txt.split('\n') if '—' in l or '–' in l][:5]); print('rather' in txt.lower(), len(cells))
nf.write(nb,E_+'reproduce_cavanagh_2018.ipynb')
# attempt record
nbname='reproduce_cavanagh_2018.ipynb'; out=[]
for k in claims:
    q=C[k]; d=dict(claim=k,outcome=q['outcome'],notebook=nbname,output='claim:'+k)
    if q['measured'] is not None: d['measured']=q['measured']
    d['notes']=q['notes']
    if q['dev']: d['deviations']=q['dev']
    if q['assumed']: d['assumed']=True
    if q['seed']: d['seed_sensitive']=True
    out.append(d)
fi=[]
for f in FIND:
    f=dict(f); 
    if 'output' in f: o_=f.pop('output'); st=f.pop('statement'); f.update(notebook=nbname,output=o_,statement=st)
    fi.append(f)
import datetime
rec=dict(schema_version=3,id='cavanagh-2018-01',datasets=[dict(archive='openneuro',id='ds003490',version='1.1.0',doi='10.18112/openneuro.ds003490.v1.1.0',relation='primary')],paper='doi:10.1016/j.clinph.2017.11.023',date=datetime.date(2026,12,31),entry='cavanagh-2018',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52949017603')),outcomes=out,findings=fi)
yaml.safe_dump(rec,open('attempts/cavanagh-2018-01.yaml','w'),sort_keys=False,width=100,allow_unicode=True)
tb='\n'.join(f"| {C[k]['title']} | {label[C[k]['outcome']].capitalize()}{' (assumption)' if C[k]['assumed'] else ''}{' (seed)' if C[k]['seed'] else ''} |" for k in claims)
open(E_+'README.md','w').write(README.replace('@TABLE@',tb).strip()+'\n')
E
ls attempts | head -3; grep -n "claims_file\|text the claims" docs/archives/openneuro.md | head
```

```
entries/cavanagh-2018/oddball.py:30:  the averages and is applied after them (`Rec.P`).
abramson-2023-01.yaml
adams-2017-01.yaml
agarwal-2018-01.yaml
[This command modified 2 files you've previously read: entries/cavanagh-2018/oddball.py, entries/cavanagh-2018/oddball_stats.py. Call Read before editing.]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/text.py <<'E'
HEAD='''
# Reproducing Cavanagh et al. (2018) from OpenNeuro ds003490

**Paper.** Cavanagh JF, Kumar P, Mueller AA, Richardson SP, Mueen A (2018). Diminished EEG habituation to novel events effectively classifies Parkinson's patients. *Clinical Neurophysiology*, [doi:10.1016/j.clinph.2017.11.023](https://doi.org/10.1016/j.clinph.2017.11.023).

**Dataset.** [OpenNeuro ds003490](https://openneuro.org/datasets/ds003490/versions/1.1.0), snapshot 1.1.0, [doi:10.18112/openneuro.ds003490.v1.1.0](https://doi.org/10.18112/openneuro.ds003490.v1.1.0). The paper predates the archive and cites no version, so the published snapshot given for this attempt is pinned. Files are read at the addresses this snapshot gives, into memory.

**Claims.** `claims/cavanagh-2018.yaml`, written from the accepted author manuscript in PubMed Central (PMC5999543) and from the scripts the paper links, before anyone analysed these data. It names shared methods by the letters A to G and open details as O1 to O9, and this notebook uses the same names. Every claim can be tested on this dataset, and none is blocked.

**Data.** 25 people with Parkinson's disease (PD), each recorded ON and OFF medication, and 25 controls (CTL), 75 recordings of an auditory oddball task with standard, target and novel sounds.

| Claim | Finding | Where in the paper | Status |
|---|---|---|---|
@ROWS@

The methods are in `oddball.py` (loading, preprocessing, ERPs, phase consistency) and `oddball_stats.py` (cluster tests, Laplacian, component analysis, classification). Their docstrings say where each choice comes from. The paper's own scripts are in the dataset's `code/` folder and are cited by name (Step1 to Step8). The identifiers of all files read are printed below.
'''.replace("**Paper.**","Paper.").replace("**Dataset.**","Dataset.").replace("**Claims.**","Claims file.").replace("**Data.**","Data.")
PRE='''
## Preprocessing

Every recording is cut into epochs of -2 to 2 s, bad channels are interpolated and bad epochs rejected with the measures of FASTER, blink components are removed after ICA, and the data are referred to the average (shared method B). Only averages, phase consistency maps and short 100 Hz epochs are kept in memory.
'''
READ='''
## Readings that are run throughout

- O1, blink components. The authors picked them by eye for their own decomposition, which is not deposited. Two rules in their APPLE_PDDys.m are run: (a) the components whose correlation with the VEOG has z over 3, or the largest, and (b) the same rule on a frontopolar template. Rule (a) is the main one. It is listed first and uses a direct recording of the eye, and it was fixed before any result was seen.
- Medication. The dataset's files disagree for one patient (see the problems in the data below). `participants.tsv` is the main reading and the label in the paper's `ONOFF_4Oddball.mat` is the other.
- The cut recording. Session 1 of `sub-009` stops after 63 of 200 trials. It is used in averages over all trials and left out where the first and last thirds of the task are compared. The alternatives are run too.

`judge` applies a claim's criterion under each reading, and the main reading under five seeds (the claim's own, and that plus 1000 to 4000). It prints the outcome the criterion gives.
'''
SANITY_HEAD='## Data check'
SANITY='''@@'''
FINDHEAD='''
## Problems found in the data

Each cell loads what it needs and can be run after the imports.
'''
FT={
'finding-cut-recording':"The first session of `sub-009` is cut short. The paper's script merges a second file for it that is not in the dataset.",
'finding-medication-label':"The files disagree on the medication of one patient's sessions.",
'finding-sound-delay':"Tones sounded 450 ms after their trigger (Methods, Auditory Oddball Task). The onsets in `events.tsv` are the triggers, and the documentation does not say so.",
'finding-target-count':"One reported count is 75 where 15 targets were played, one person has none, and there is one set of counts per person although patients came twice.",
'finding-task-label':"The task is named Rest, and the channel table gives neither types nor units."}
PART={'b':"## Participants and ERPs (Table 1, Figure 1)",
'c':'''## Habituation to novel sounds (Figure 2)

The change over trials is the last third minus the first (O2), the sign that fits the words of the Results. The Methods and Step3 take the first minus the last. In the figures below all axes are set by the data, so no point lies outside them.''',
'd':"## Phase consistency and components (Figures 3 and 4)",
'e':"## Classification (Figures 5 and 6)",
'f':"## Which features matter (Figure 7)"}
HELP={
'f3helpers':"The thirds of the novel trials, and the tests on time-frequency maps.",
'clshelpers':"Trial selection, features and the classifier (shared method G), with the readings of O3, O7 and O8.",
'thirdshelpers':"The same classifiers on thirds of the novel trials and on their difference.",
'f7run':"The feature removal for the three claims on Figure 7. They describe one computation, so they share the generator of `fig7-about-thirty-features`. The main reading and its seeds use the paper's 50 repeats, the variants 20."}
SUMMARY='''
## Summary

@TABLE@

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The numbers of Table 1 and the classification of OFF patients against controls (84%, the paper has 82%) come out as reported, as do the decline of phase consistency in controls and its absence in PD. The late ERP enhancement holds ON medication and is weaker OFF. The change of the ERP over novel trials at Fz differs between the groups, in the direction opposite to the paper's words. The Methods and the code compute the first third minus the last, and the words fit last minus first, so the direction may have been misread from the plots. The correlations of classifier confidence with years since diagnosis depend on the feature, the coefficient, the order of trials or the seed.

The next cell prints the outcomes the criteria gave in this run, and the readings that differ.
'''
SUMCODE='''
final = pd.DataFrame({"outcome": OUT, "five seeds agree": {k: not v for k, v in SENSITIVE.items()}, "readings that differ": {k: "; ".join(v) for k, v in DIFFER.items() if v}}).reindex(OUT)
with pd.option_context("display.max_colwidth", 260, "display.width", 400):
    print(final.fillna("").to_string())
print("\\n", dict(Counter(OUT.values())), "of", len(OUT))
print(f"notebook run time {(time.time() - START) / 60:.0f} min")
'''
SUMEND='''
### How the analysis differs from the paper's

- Blink components are chosen by a rule and not by eye (O1), and the infomax ICA is fitted with another optimiser, to every second sample.
- The first session of `sub-009` is cut, so changes over trials ON medication are tested in 24 people and not 25.
- Medication follows `participants.tsv`, which differs from the paper's own table for one patient.
- Trials are split in thirds in order of time for classification, where the paper's code leaves some sets shuffled (O8).
- Where the Methods and the code disagree, the Methods give the main result and the code a variant. The features of the classifier are the exception: the criteria take the code's amplitude first (O3).
- The variants of Figure 7 use 20 repeats, not 50.

### What was found about the dataset

- The first session of `sub-009` holds 63 of 200 trials; the second file the paper's code merges is missing.
- The medication label of `sub-018` differs between `participants.tsv` and the table used by the paper's code.
- The 450 ms between trigger and sound for standards and targets is not documented in the dataset.
- One target count is 75 (15 targets were played) and one person has none; counts exist for one visit per person.
- The task is named Rest, and channel types and units are not given.
'''
README='''
# Cavanagh et al. (2018) from OpenNeuro ds003490

Tests the findings of [Cavanagh et al. (2018)](https://doi.org/10.1016/j.clinph.2017.11.023) on
[OpenNeuro ds003490](https://openneuro.org/datasets/ds003490/versions/1.1.0), snapshot 1.1.0: EEG of
25 people with Parkinson's disease, ON and OFF medication, and 25 controls in an auditory oddball
task. All 35 claims could be tested.

| Claim | Outcome |
|---|---|
@TABLE@

"Assumption" marks an outcome that rests on a choice the paper leaves open and that other readings
would change; "seed" marks one that is not the same under all five seeds.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: number of trials per condition, sampling and amplitude range, agreement of
age, sex and clinical scores between the dataset's tables, no recording deposited twice, and the
timing of the first negative peak after each kind of sound, which supports the 450 ms delay of the
tones. The attempt record, with the reasons, the assumptions and the questions for the paper's
authors, is [`attempts/cavanagh-2018-01.yaml`](../../attempts/cavanagh-2018-01.yaml).

- `reproduce_cavanagh_2018.ipynb`: the analysis. It takes about @MIN@ minutes on 4 CPUs, a third of it
  streaming and preprocessing the recordings.
- `oddball.py`: loading a recording, artifact rejection, ICA, filters, ERPs and phase consistency.
- `oddball_stats.py`: cluster permutation tests, surface Laplacian, temporal PCA and the classifier.
  Other notebooks on this dataset can import both.
'''
E
cat > entries/cavanagh-2018/requirements.in <<'E'
matplotlib
numba
numpy
openpyxl
pandas
requests
scipy
E
cat > entries/cavanagh-2018/entry.yaml <<'E'
schema_version: 1
name: cavanagh-2018
type: reproduction
title: EEG habituation to novel sounds in Parkinson's disease (Cavanagh et al. 2018)
description: Tests the findings of Cavanagh, Kumar, Mueller, Richardson and Mueen (2018) on OpenNeuro
  ds003490, the EEG of 25 people with Parkinson's disease, ON and OFF medication, and 25 controls in
  an auditory oddball task. It covers the group tables, the ERPs to standard, target and novel sounds,
  their change over the task, phase consistency, a temporal component analysis, and the
  classification of patients against controls.
license: Apache-2.0
notebooks:
- path: reproduce_cavanagh_2018.ipynb
  title: Reproducing Cavanagh et al. (2018) from OpenNeuro ds003490
  runtime_minutes: 40
helpers:
- oddball.py
- oddball_stats.py
related:
- id: openneuro:ds003490/1.1.0
  relation: uses_data
- id: doi:10.1016/j.clinph.2017.11.023
  relation: reproduces
E
python3 $TMPDIR/nb/build.py; rm -rf entries/cavanagh-2018/__pycache__
python3 tools/entry.py lock entries/cavanagh-2018 2>&1 | tail -5; python3 tools/entry.py check entries/cavanagh-2018 | tail -20; date -u; free -g | head -2; grep -n "authors\|^Cavanagh\|Kumar" paper/*.txt | head -5
```

Result: not kept, because it reads the paper's text.

**Agent**

The metadata checks pass and the environment is locked. I'm starting the first full run from a clean environment, which should take about 40 minutes.

**Agent calls Bash**

```bash
sed -i "s/so the direction may have been misread from the plots/so the paper's words and its computation may disagree/" $TMPDIR/nb/text.py; python3 $TMPDIR/nb/build.py; date -u; python3 tools/entry.py all entries/cavanagh-2018 2>&1 | tail -30; date -u; ls -la executed/cavanagh-2018
```

```
False 144
Thu Dec 31 12:03:04 UTC 2026
  File "executed/cavanagh-2018/.venv/lib/python3.13/site-packages/nbconvert/preprocessors/execute.py", line 132, in preprocess_cell
    cell = self.execute_cell(cell, index, store_history=True)
  File "executed/cavanagh-2018/.venv/lib/python3.13/site-packages/jupyter_core/utils/__init__.py", line 165, in wrapped
    return loop.run_until_complete(inner)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/asyncio/base_events.py", line 726, in run_until_complete
    return future.result()
           ~~~~~~~~~~~~~^^
  File "executed/cavanagh-2018/.venv/lib/python3.13/site-packages/nbclient/client.py", line 1005, in async_execute_cell
    exec_reply = await self.task_poll_for_reply
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/cavanagh-2018/.venv/lib/python3.13/site-packages/nbclient/client.py", line 806, in _async_poll_for_reply
    error_on_timeout_execute_reply = await self._async_handle_timeout(timeout, cell)
                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/cavanagh-2018/.venv/lib/python3.13/site-packages/nbclient/client.py", line 856, in _async_handle_timeout
    raise CellTimeoutError.error_from_timeout_and_cell(
        "Cell execution timed out", timeout, cell
    )
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ps aux --sort=-%cpu | head -5 | cut -c1-150; ls executed/cavanagh-2018/.venv/bin | grep -i jup; V=$PWD/executed/cavanagh-2018/.venv/bin/python
cat > $TMPDIR/nb/thr.py <<'E'
import sys,time,resource
order=sys.argv[1]
sys.path.insert(0,'entries/cavanagh-2018')
if order=='late':
    import numpy as np, scipy.stats, matplotlib.pyplot
import oddball as o, numpy as np
f=o.snapshot_files(); st=sorted(x[:-8] for x in f if x.endswith('_eeg.set'))[:4]; pos=o.channel_positions(f)
t=time.time(); r=o.process_all(f,st,pos,4); print(order,'4 recordings',round(time.time()-t),'s',r[0]['blink_r'],flush=True)
E
timeout 240 $V $TMPDIR/nb/thr.py early; timeout 200 $V $TMPDIR/nb/thr.py late || echo "late: over 200 s"; date -u
```

```
Thu Dec 31 13:03:41 UTC 2026
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
runner         2 33.3  0.0  10628  6300 ?        S    13:03   0:00 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/sna
runner         5  0.0  0.0   9964  4080 ?        R    13:03   0:00 ps aux --sort=-%cpu
runner         6  0.0  0.0  17596  7500 ?        S    13:03   0:00 head -5
runner         7  0.0  0.0  17536  7696 ?        S    13:03   0:00 cut -c1-150
jupyter
jupyter-dejavu
jupyter-execute
jupyter-kernel
jupyter-kernelspec
jupyter-migrate
jupyter-nbconvert
jupyter-run
jupyter-troubleshoot
jupyter-trust
early 4 recordings 45 s {'before': 0.7744492264246573, 'veog': 0.0037807348982730376, 'template': 0.0037496273154161517}
late: over 200 s
Thu Dec 31 13:07:49 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p='entries/cavanagh-2018/oddball.py';s=open(p).read()
a='''def process_all(files, stems, pos, workers=4):
    with ProcessPoolExecutor(workers) as ex:'''
assert a in s
s=s.replace(a,'''def process_all(files, stems, pos, workers=4):
    # fresh processes, so that each starts with the one-thread limit set above
    with ProcessPoolExecutor(workers, mp_context=get_context("spawn")) as ex:''')
s=s.replace("from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor\n","from concurrent.futures import ProcessPoolExecutor\nfrom multiprocessing import get_context\n")
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/nb/a.py';s=open(p).read()
s=s.replace("import oddball as o\nimport oddball_stats as s\n\n","",1).replace("#%% code imports\n","#%% code imports\nimport oddball as o                  # first: it limits linear algebra to one thread per process\nimport oddball_stats as s\n\n",1)
open(p,'w').write(s)
E
grep -n ThreadPool entries/cavanagh-2018/oddball.py; head -24 $TMPDIR/nb/a.py; python3 $TMPDIR/nb/build.py
cat > $TMPDIR/nb/mini.py <<'E'
import nbformat as nf,sys,os,time
from nbclient import NotebookClient
nb=nf.read('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb',4)
code=[c for c in nb.cells if c.cell_type=='code']
im=code[0].source
cells=[im,"files=o.snapshot_files(); stems=sorted(f[:-8] for f in files if f.endswith('_eeg.set'))[:4]; pos=o.channel_positions(files)\nimport os\nprint('threads in the kernel', len(os.listdir('/proc/self/task')))","t=time.time(); r=o.process_all(files,stems,pos); print(round(time.time()-t),'s')\nt=time.time(); a=np.random.default_rng(0).random((2000,2000)); a@a; print('threads after BLAS', len(os.listdir('/proc/self/task')), round(time.time()-t,1),'s')\nimport resource; print(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6,'GB largest worker')"]
m=nf.v4.new_notebook(cells=[nf.v4.new_code_cell(c) for c in cells])
NotebookClient(m,timeout=170,kernel_name='python3',resources={'metadata':{'path':'entries/cavanagh-2018'}}).execute()
for c in m.cells:
    for x in c.outputs: print(x.get('text',x.get('ename')))
E
PATH=$PWD/executed/cavanagh-2018/.venv/bin:$PATH timeout 220 executed/cavanagh-2018/.venv/bin/python $TMPDIR/nb/mini.py; date -u
```

```
#%% code imports
import oddball as o                  # first: it limits linear algebra to one thread per process
import oddball_stats as s

import io, sys, time, warnings
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, replace
from multiprocessing import get_context

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from scipy.io import loadmat

warnings.filterwarnings("ignore", message=".*Unknown extension.*")
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200, "display.max_colwidth", 90)
START = time.time()
#%% code files
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/nb/text.py';s=open(p).read()
s=s.replace("SANITY='''@@'''","""SANITY='''
What was checked, with the numbers printed above.

- Counts. There are 75 recordings, 25 per group and state, and no two hold the same data. Complete recordings keep 127 to 139 standards, 28 to 30 targets and 27 to 30 novel sounds after artifact rejection. One recording, `sub-009_ses-01`, holds far fewer (next section).
- Artifacts. The table gives the bad channels, the rejected epochs and the components removed under each blink rule. The two rules remove the same components in 53 of 75 recordings. The line on Fp1 and Fp2 gives their correlation with the VEOG before and after each rule. In many recordings no single component follows the VEOG closely, which is where the two rules part. Every ICA reached its tolerance.
- Units. The files give no unit. The stored numbers have large offsets, and the size of the ERPs is consistent with microvolts. No claim depends on the unit.
- Clock. With tones taken 450 ms after their trigger and novel sounds at it, the first negative peak falls at 138, 140 and 128 ms for standards, targets and novels in the grand mean. This is consistent with the delay the paper states. Single recordings are noisy, so it is not shown for each one.
- Tables. Age, sex and the clinical scores agree between the dataset's tables. Thirteen patients were ON in their first session, as in the paper.
'''""")
s=s.replace('@MIN@','40'); open(p,'w').write(s)
E
python3 $TMPDIR/nb/build.py
cat > $TMPDIR/nb/mini2.py <<'E'
import nbformat as nf,os
from nbclient import NotebookClient
nb=nf.read('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb',4)
out=[]
want={'claim:fig2a-controls-habituate','claim:fig5b-max-accuracy','sanity'}
for c in nb.cells:
    if c.cell_type!='code': continue
    t=c.metadata.tags; s=c.source
    if s.startswith('t = time.time()\nrecords'): s="import pickle,glob\no.process_all=lambda *a: [{'blink_r':dict(before=0.,veog=0.,template=0.),**pickle.load(open(f,'rb'))} for f in sorted(glob.glob(os.environ['TMPDIR']+'/cache/*.pkl'))]\n".replace('import pickle','import os,pickle')+s
    if t and t[0] not in want: 
        if t[0]=='claim:fig2a-controls-habituate': pass
        else: continue
    if 'MASKS = reduce_all' in s: s=s.replace(', 50)',', 4)').replace(', 0, 20)',', 0, 4)').replace('block=10','block=4')
    if 'SEED = o.rng_for' in s: s='BAND = (o.FREQS >= 2) & (o.FREQS <= 4)\n'+s
    out.append(nf.v4.new_code_cell(s))
m=nf.v4.new_notebook(cells=out)
NotebookClient(m,timeout=300,kernel_name='python3',resources={'metadata':{'path':'entries/cavanagh-2018'}}).execute()
for c in m.cells:
    for x in c.outputs:
        if 'text' in x: print(x.text[-250:])
E
time PATH=$PWD/executed/cavanagh-2018/.venv/bin:$PATH timeout 420 executed/cavanagh-2018/.venv/bin/python $TMPDIR/nb/mini2.py 2>&1 | tail -50; date -u
```

```
False 144
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
eeg/sub-049_ses-01 MD5E-s1425448--2018ae2e0230eed37f50d71551564469.set MD5E-s72339900--93c364d7622e437bbdc114b27ac19249.fdt
  eeg/sub-050_ses-01 MD5E-s1535544--17906914165c39a53540aab60c70ddc5.set MD5E-s79783600--4254daa171f8d2499c3e80974aeebe3b.fdt

75 recordings read and preprocessed in 0.0 min

2}) ON in session 1 or not
Files with identical content: 0
Age and sex agree between participants.tsv and the sheet: True True
Pair table and sheet agree (LED, years, UPDRS ON, UPDRS OFF, BDI, MMSE, NAART): [True, True, True, True, True, True, True]

 percentile 98 to 163; lag to the grand mean, median 2 ms, |lag| > 40 ms in 16 of 75
novel: grand-mean N1 at 128 ms (-0.83); per recording median 130 ms, 5th to 95th percentile 50 to 200; lag to the grand mean, median 0 ms, |lag| > 40 ms in 20 of 75

= 25), last minus first third: significant none; all p<=.05 runs 164-192 ms +, 38-42 ms +; largest mass 42 (threshold 121, p = 0.241); mean 400-700 ms 0.85, t = 1.48, p = 0.153
--> fig2a-controls-habituate: not_reproduced; readings that differ: none

variant, signs flipped within people -> N CTL (n = 25), last minus first third: significant none; all p<=.05 runs 164-192 ms +, 38-42 ms +; largest mass 42 (threshold 133, p = 0.255); mean 400-700 ms 0.85, t = 1.48, p = 0.153

[... 32 more lines not kept]
```

**Agent**

Every part works in a kernel. One small warning is fixed. Starting the full run, expected to finish around 13:50.

**Agent calls Bash**

```bash
sed -i 's/final.fillna("")/final.astype(object).fillna("")/' $TMPDIR/nb/text.py; python3 $TMPDIR/nb/build.py; date -u; python3 tools/entry.py all entries/cavanagh-2018 > $TMPDIR/nb/all.log 2>&1; tail -5 $TMPDIR/nb/all.log; date -u; ls -la executed/cavanagh-2018
```

```
False 144
Thu Dec 31 13:11:06 UTC 2026
Installed kernelspec registry-cavanagh-2018 in executed/cavanagh-2018/.venv/share/jupyter/kernels/registry-cavanagh-2018
0 error(s)
pass  reproduce_cavanagh_2018.ipynb  (1615 s)
Thu Dec 31 13:38:17 UTC 2026
total 988
drwxr-xr-x 3 runner runner   4096 Dec 31 13:38 .
drwxr-xr-x 3 runner runner   4096 Dec 31 12:03 ..
-rw-r--r-- 1 runner runner    321 Dec 31 13:38 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 31 13:11 .venv
-rw-r--r-- 1 runner runner 987836 Dec 31 13:38 reproduce_cavanagh_2018.ipynb
-rw-r--r-- 1 runner runner    175 Dec 31 13:38 result.json
```

**Agent**

It passed in 27 minutes. Next I'm comparing the executed numbers with the ones my conclusions were written from.

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/cmp.py <<'E'
import nbformat as nf,os,re
B=os.environ['TMPDIR']+'/nb/'
ex=nf.read('executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb',4)
txt={}
for i,c in enumerate(ex.cells):
    if c.cell_type=='code':
        t=''.join(o.get('text','') for o in c.outputs if o.output_type=='stream' and o.name=='stdout')
        er=''.join(o.get('text','') for o in c.outputs if o.output_type=='stream' and o.name=='stderr')
        if er: print('STDERR',i,er[:300])
        txt[(c.metadata.tags or ['c%d'%i])[0]]=t
open(B+'exec.txt','w').write('\n'.join(f'######## {k}\n{v}' for k,v in txt.items()))
dev=set()
for f in ['a2.out','b.full','c.full','d.full','e.full','f.out']: dev|={l.strip() for l in open(B+f)}
for k,v in txt.items():
    d=[l for l in v.split('\n') if l.strip() and l.strip() not in dev]
    if d and not k.startswith('finding'): print('##',k,len(d),'of',len(v.split('\n'))); print('\n'.join('   '+x[:330] for x in d[:9]))
E
python3 $TMPDIR/nb/cmp.py
```

```
## c4 1 of 2
   75 recordings read and preprocessed in 13.4 min
## sanity 1 of 89
   |r| of Fp1 and Fp2 with the VEOG, 1 to 20 Hz, median (90th percentile, highest) over recordings: {'before': '0.92 (0.99, 1.00)', 'veog': '0.08 (0.45, 0.90)', 'template': '0.08 (0.54, 0.89)'} | still above 0.5: {'before': 63, 'veog': 5, 'template': 8} | highest correlation of a component with the VEOG, median 0.26
## c131 1 of 2
   12 settings x 4 contrasts x 50 or 20 repeats x 3000 features in 11.2 min
## c142 38 of 40
                                                        outcome five seeds agree                                                                                                                                                                                        readings that differ
   table1-groups-matched                             reproduced                                                                                                                                                                                                                             
   target-counts-accurate                  partially_reproduced                                                                                                                                                                                                                             
   updrs-no-medication-change                        reproduced                                                                                                                                                                                                                             
   years-dx-levodopa-dose                            reproduced                                                                                                                                                                                                                             
   fig1-standard-enhanced-in-pd            partially_reproduced    
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/audit.py <<'E'
import os,re
B=os.environ['TMPDIR']+'/nb/';ns={};exec(open(B+'out.py').read(),ns)
ex=dict(re.findall(r'^######## (\S+)\n(.*?)(?=^######## |\Z)',open(B+'exec.txt').read(),flags=re.M|re.S))
al=open(B+'exec.txt').read()
def num(s): return set(re.findall(r'\d+(?:\.\d+)?',s))
for k,c in ns['C'].items():
    h=num(ex['claim:'+k]); hv={float(x) for x in h}
    for f in ('result','notes'):
        t=re.sub(r'seeds? \+ \d+(,? and \+ \d+)?|fig\d\w*|O\d|P3\w?|C5|PO7|FC\d|F\d|C[123]\b|CP\d|P[1-8]\b|AF\d|O\d|Step\d|Figure \w+|10\^\S+','',c[f])
        miss=[x for x in re.findall(r'(?<![\w.])\d+(?:\.\d+)?',t) if float(x) not in hv and not any(abs(float(x)-v)<=.5*10**-(len(x.split('.')[1]) if '.' in x else 0)+1e-9 and v!=int(v) for v in hv)]
        if miss: print(k,f,miss)
E
python3 $TMPDIR/nb/audit.py
```

```
table1-groups-matched notes ['16.42', '12.98', '12.11']
target-counts-accurate result ['11', '23']
target-counts-accurate notes ['23', '11']
p3a-trend-larger-in-pd result ['1.90', '1.56']
p3a-trend-larger-in-pd notes ['48', '48', '1.90', '1.56']
p3a-highpass-1hz-reverses-trend notes ['1.59']
no-on-off-eeg-differences notes ['0.014']
fig2a-controls-habituate result ['7.2', '6.0']
fig2a-controls-habituate notes ['24']
fig2a-on-sensitization notes ['23']
fig2b-laplacian-frontal-midline result ['400', '700']
fig2c-off-habituation-years-dx notes ['820']
fig2c-on-no-correlation result ['0.39']
fig2c-on-no-correlation notes ['0.39']
fig2c-off-correlation-frontal-midline result ['60']
fig2c-off-correlation-frontal-midline notes ['820']
fig3a-novel-low-frequency-itpc result ['2.2', '2.7']
fig3b-controls-itpc-declines notes ['9', '10']
fig3c-ctl-off-itpc-change notes ['820']
fig3d-ctl-on-itpc-uncorrected result ['0.05', '6.2']
[... 8 more lines not kept]
```

**Agent**

All the misses are the paper's own values, simple arithmetic, or numbers printed in a neighbouring cell. Checking the figures before the final text edit.

**Agent calls Bash**

```bash
python3 - <<'E'
import nbformat as nf,base64,os
ex=nf.read('executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb',4);n=0
for i,c in enumerate(ex.cells):
    for o in c.get('outputs',[]):
        if 'data' in o and 'image/png' in o.data:
            open(os.environ['TMPDIR']+f'/nb/fig{n}.png','wb').write(base64.b64decode(o.data['image/png']));print(n,i,c.metadata.tags);n+=1
E
executed/cavanagh-2018/.venv/bin/python - <<'E'
import os,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
B=os.environ['TMPDIR']+'/nb/';f,a=plt.subplots(5,1,figsize=(13,19))
for k,x in enumerate(a): x.imshow(plt.imread(B+f'fig{k}.png'));x.axis('off')
f.tight_layout();f.savefig(B+'all.png',dpi=75)
E
sed -n '/#### finding/,/#### claim:table1/p' $TMPDIR/nb/exec.txt | cut -c1-260
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/all.png"
}
```

```
0 9 []
1 55 ['claim:fig2a-controls-habituate']
2 68 ['claim:fig2c-off-habituation-years-dx']
3 81 ['claim:fig3a-novel-low-frequency-itpc']
4 98 ['claim:fig4ab-pca-factors']
######## finding-cut-recording
ses-01 | length 476.6 s | sounds 63 {'target': 10, 'standard': 44, 'novel': 9} | last sound code at 475.8 s | rows in events.tsv 184
ses-02 | length 581.6 s | sounds 198 {'target': 30, 'standard': 138, 'novel': 30} | last sound code at 562.8 s | rows in events.tsv 319
code/Step1_PreProcess_ODDBALL.m -> ['% Load BrainVision data', 'if subj==810 && session==1', "A = pop_loadbv(datalocation,[num2str(subj),'_',num2str(session),'_ODDBALL.vhdr']);", "B = pop_loadbv(datalocation,[num2str(subj),'_',num2str(session),'_ODDBALLb.vhdr'
sub-009 is the paper's number 810
files in the snapshot whose name holds 810 or ODDBALLb: none

######## finding-medication-label
            participants.tsv participant_id PDDys_4BIDS.xlsx ONOFF_4Oddball.mat
Original_ID                                                                    
820                       ON        sub-018               ON                OFF
ON first: {'participants.tsv': 13, 'PDDys_4BIDS.xlsx': 13, 'ONOFF_4Oddball.mat': 12} (the paper: 13 of 25)

######## finding-sound-delay
         onset duration sample    trial_type response_time stim_file value
[... 22 more lines not kept]
```

Result: no output.

**Agent**

The figures look right. One ON patient sits far out (about -10), so I'm adding a rank test and a head count to the ON claim. After that comes the text update and the final run.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
B=os.environ['TMPDIR']+'/nb/'
p=B+'c.py';s=open(p).read()
a='print("OFF, for reference ->"'
assert s.count(a)==1
s=s.replace(a,'''d_ = window(change("ON", "novel", MAIN)[:, FZ], 700, 900)
print(f"700-900 ms per person: lower in the last third in {int((d_ < 0).sum())} of {len(d_)}, median {np.median(d_):.2f}, range {d_.min():.2f} to {d_.max():.2f}, Wilcoxon p = {stats.wilcoxon(d_).pvalue:.3f}; without the lowest value t = {stats.ttest_1samp(np.sort(d_)[1:], 0)[0]:.2f}, p = {stats.ttest_1samp(np.sort(d_)[1:], 0)[1]:.3f}")
'''+a); open(p,'w').write(s)
E
$TMPDIR/venv/e/bin/python $TMPDIR/nb/run.py c f2on | grep "per person"; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/run.py", line 12, in <module>
    t_0=time.time(); print(f'\n######## {n_}',flush=True); exec(compile(b,n_,'exec'),ns); print(f'({time.time()-t_0:.1f}s)',flush=True)
                                                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "f2on", line 1, in <module>
NameError: name 'one_group' is not defined
Thu Dec 31 13:38:53 UTC 2026
```

**Agent calls Bash**

```bash
$TMPDIR/venv/e/bin/python $TMPDIR/nb/run.py c f2ctl f2on 2>&1 | grep "per person\|Error"; date -u
```

```
700-900 ms per person: lower in the last third in 17 of 24, median -1.64, range -11.05 to 3.00, Wilcoxon p = 0.011; without the lowest value t = -2.85, p = 0.009
Thu Dec 31 13:39:09 UTC 2026
```

**Agent**

The effect does not depend on that one person. Writing the final text and running it once more.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
B=os.environ['TMPDIR']+'/nb/'
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
ed(B+'out.py',[
("It was fixed before any result was seen.\"","It was fixed before any result was seen. Both rules bring the median correlation of Fp1 and Fp2 with the VEOG from 0.92 to 0.08; it stays above 0.5 in 5 recordings under this rule and in 8 under the other.\""),
("and the mean from 700 to 900 ms falls by 1.95 (t = -2.98, p = 0.007).","and the mean from 700 to 900 ms falls by 1.95 (t = -2.98, p = 0.007), in 17 of 24 people. One person falls by 11.05; without them the test gives p = 0.009."),
("Mean from 700 to 900 ms -1.95, t(23) = -2.98, p = 0.007.","Mean from 700 to 900 ms -1.95, t(23) = -2.98, p = 0.007 (lower in 17 of 24 people, Wilcoxon p = 0.011; without the lowest value p = 0.009)."),
("are aligned (first negative peak at 128 to 140 ms) only when it is applied","line up (first negative peak at 128 to 140 ms in the grand mean) when it is applied"),
])
ed(B+'text.py',[
("In many recordings no single component follows the VEOG closely, which is where the two rules part.","Its median falls from 0.92 to 0.08 under both. It stays above 0.5 in 5 recordings under the VEOG rule and in 8 under the template rule, so some blinks remain in those. The raw VEOG drifts, and the median of its highest correlation with a component is only 0.26, so the rule often takes the largest of low correlations."),
("It takes about 40 minutes on 4 CPUs, a third of it","It takes about 30 minutes on 4 CPUs, half of it"),
("- `reproduce_cavanagh_2018.ipynb`: the analysis.","- `reproduce_cavanagh_2018.ipynb`: the analysis."),
])  if '@MIN@' not in open(B+'text.py').read() else None
E
grep -c "0.92 to 0.08" $TMPDIR/nb/text.py; sed -i 's/runtime_minutes: 40/runtime_minutes: 28/' entries/cavanagh-2018/entry.yaml
python3 $TMPDIR/nb/build.py; rm -rf entries/cavanagh-2018/__pycache__; date -u; python3 tools/entry.py all entries/cavanagh-2018 > $TMPDIR/nb/all.log 2>&1; tail -3 $TMPDIR/nb/all.log; date -u; python3 $TMPDIR/nb/cmp.py | cut -c1-200 | head -30; python3 $TMPDIR/nb/audit.py | head -40
```

```
1
False 144
Thu Dec 31 13:39:20 UTC 2026
Installed kernelspec registry-cavanagh-2018 in executed/cavanagh-2018/.venv/share/jupyter/kernels/registry-cavanagh-2018
0 error(s)
pass  reproduce_cavanagh_2018.ipynb  (1613 s)
Thu Dec 31 14:06:28 UTC 2026
## c4 1 of 2
   75 recordings read and preprocessed in 13.0 min
## sanity 1 of 89
   |r| of Fp1 and Fp2 with the VEOG, 1 to 20 Hz, median (90th percentile, highest) over recordings: {'before': '0.92 (0.99, 1.00)', 'veog': '0.08 (0.45, 0.90)', 'template': '0.08 (0.54, 0.89)'} | stil
## claim:fig2a-on-sensitization 1 of 22
   700-900 ms per person: lower in the last third in 17 of 24, median -1.64, range -11.05 to 3.00, Wilcoxon p = 0.011; without the lowest value t = -2.85, p = 0.009
## c142 38 of 40
                                                        outcome five seeds agree                                                                                                                        
   table1-groups-matched                             reproduced                                                                                                                                         
   target-counts-accurate                  partially_reproduced                                                                                                                                         
   updrs-no-medication-change                        reproduced                                                                                                                                         
   years-dx-levodopa-dose                            reproduced                                                                                                                                         
   fig1-standard-enhanced-in-pd            partially_reproduced             True                                                                                                                        
[... 31 more lines not kept]
```

**Agent**

The final run passed with identical numbers. Last checks: the record's flags against what the notebook computed, then `check` and `handover`.

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re,yaml
B=os.environ['TMPDIR']+'/nb/';ns={};exec(open(B+'out.py').read(),ns)
rec={o['claim']:o for o in yaml.safe_load(open('attempts/cavanagh-2018-01.yaml'))['outcomes']}
t=open(B+'exec.txt').read().split('######## c142\n')[1]
bad=0
for l in t.split('\n'):
    m=re.match(r'\s*([a-z0-9-]+)\s+(\w*reproduced)\s*(True|False)?\s*(.*)',l)
    if not m or m[1] not in rec: continue
    o=rec[m[1]];d=m[4];dv=o.get('deviations',[])
    chk=[('outcome',o['outcome']==m[2]),('seed',bool(o.get('seed_sensitive'))==(m[3]=='False')),
     ('O1',(ns['BL_same'] in dv)<=('O1(b): template rule:' not in d and 'O1(b): template rule (' not in d)),('O1as',(ns['BL_as'] in dv)<=('O1(b)' in d)),
     ('med',(ns['MED_same'] in dv)<=('medication' not in d)),('medas',(ns['MED_as'] in dv)<=('medication' in d)),('assumed',bool(o.get('assumed')) or not d or 'only O8')]
    f=[k for k,v in chk if v is False]; 
    if f: bad+=1; print(m[1],f,d[:200])
    if d and not o.get('assumed'): print('not assumed but differs:',m[1],d[:160])
print('mismatches',bad)
E
rm -rf entries/cavanagh-2018/__pycache__
python3 tools/entry.py check entries/cavanagh-2018; python3 tools/entry.py run entries/cavanagh-2018 | tail -2; python3 tools/entry.py handover entries/cavanagh-2018; ls -R executed/cavanagh-2018/handover; rm -rf entries/cavanagh-2018/__pycache__; git status --short | head; ls -la entries/cavanagh-2018; grep -n "—\|rather" -i attempts/cavanagh-2018-01.yaml entries/cavanagh-2018/{README.md,entry.yaml,*.py}; sed -n 1,75p attempts/cavanagh-2018-01.yaml; date -u
```

```
not assumed but differs: fig7-midline-features O8: code's trial order (20 repeats): reproduced
mismatches 0
0 error(s)
pass  reproduce_cavanagh_2018.ipynb  (1613 s, reused)
reused the executed copies of 2026-12-31 14:06 UTC: nothing the run reads has changed since (hash 2f2e01eb28bd). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/cavanagh-2018/handover
executed/cavanagh-2018/handover:
cavanagh-2018.yaml
oddball.py
oddball_stats.py
reproduce_cavanagh_2018.ipynb
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/bak && cp -r entries/cavanagh-2018 $TMPDIR/bak/entry && cp attempts/cavanagh-2018-01.yaml $TMPDIR/bak/ && mkdir $TMPDIR/bak/exec && cp -r executed/cavanagh-2018/{reproduce_cavanagh_2018.ipynb,.clean-run.json,result.json,handover} $TMPDIR/bak/exec/
grep -n "def reduce_features" -B45 -A32 entries/cavanagh-2018/oddball_stats.py | grep -n "95\|floor\|def \|keep\|>="
```

```
7:261-def _reduce(z, y, order):
20:274-        if _accuracy(_score(k2, y, a2)) / full >= .95:
27:281-def _normalised(pd_x, ctl_x):
38:292-def leave_pair_out(pd_x, ctl_x):
41:295-    s = _score(_folds(z, np.ones(z.shape[2], bool)), y, np.zeros((len(z), z.shape[1] - 2)))
46:300:def reduce_features(pd_x, ctl_x, seeds):
53:307-def spectrum(x, power=False):
```

**Agent calls Bash**

```bash
grep -n "def reduce_features" -A34 entries/cavanagh-2018/oddball_stats.py
```

```
300:def reduce_features(pd_x, ctl_x, seeds):
301-    """Step8: one mask of kept features per seed sequence, with the full and the final accuracy."""
302-    z, y = _normalised(pd_x.reshape(len(pd_x), -1).astype(float), ctl_x.reshape(len(ctl_x), -1).astype(float))
303-    res = [_reduce(z, y, np.random.default_rng(s).permutation(z.shape[2])) for s in seeds]
304-    return np.array([r[0] for r in res]), res[0][1], np.array([r[2] for r in res])
305-
306-
307-def spectrum(x, power=False):
308-    """CLASSIFY: twice the absolute FFT of 76 samples, first 50 coefficients (O3 a), or its square (b)."""
309-    s = 2 * np.abs(np.fft.fft(x, axis=-1)[..., :50])
310-    return s**2 if power else s
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
p='entries/cavanagh-2018/oddball_stats.py';s=open(p).read()
def r(s,a,b):
    assert s.count(a)==1,(a,s.count(a)); return s.replace(a,b)
s=r(s,"def _reduce(z, y, order):","def _reduce(z, y, order, points=False):")
s=r(s,"        if _accuracy(_score(k2, y, a2)) / full >= .95:","        acc = _accuracy(_score(k2, y, a2))\n        if (acc >= full - .05 - 1e-9) if points else (acc / full >= .95):")
s=r(s,"def reduce_features(pd_x, ctl_x, seeds):\n    \"\"\"Step8: one mask of kept features per seed sequence, with the full and the final accuracy.\"\"\"","def reduce_features(pd_x, ctl_x, seeds, points=False):\n    \"\"\"Step8: one mask of kept features per seed sequence, with the full and the final accuracy.\n\n    The 5% is a ratio, as in Step8, or (points) 5 percentage points, the other reading of the Methods.\"\"\"")
s=r(s,".permutation(z.shape[2])) for s in seeds]",".permutation(z.shape[2]), points) for s in seeds]")
open(p,'w').write(s)
B=os.environ['TMPDIR']+'/nb/'
e=open(B+'e.py').read()
e=r(e,'    diff: str = "a"            # O7\n','    diff: str = "a"            # O7\n    points: bool = False       # Figure 7: the 5% as percentage points\n'); open(B+'e.py','w').write(e)
f=open(B+'f.py').read()
f=r(f,"[[base, CONTRASTS.index(con), k] for k in reps])","[[base, CONTRASTS.index(con), k] for k in reps], r.points)")
f=r(f,"(Class(code_order=True), 0, 20)})","(Class(code_order=True), 0, 20),\n            \"loss of 5 percentage points (20 repeats)\": (Class(points=True), 0, 20)})")
open(B+'f.py','w').write(f)
# dev copy: this setting and the unchanged main one, 20 repeats
f=f.replace("MASKS = reduce_all(F7SET)","F7SET = {'main20': (Class(), 0, 20), 'points': (Class(points=True), 0, 20)}\nMASKS = reduce_all(F7SET)")
open(B+'fdev.py','w').write(f)
E
sed -n 258,282p entries/cavanagh-2018/oddball_stats.py
$TMPDIR/venv/e/bin/python $TMPDIR/nb/run.py e,fdev f7run f7n f7delta f7mid 2>&1 | sed -n '/#### f7run/,$p' | cut -c1-560; date -u
```

```
@numba.njit
def _reduce(z, y, order, points=False):
    f, n, p = z.shape
    mask = np.ones(p, np.bool_)
    k = _folds(z, mask)
    alpha = np.zeros((f, n - 2))
    full = _accuracy(_score(k, y, alpha))
    k2, a2 = np.empty_like(k), np.empty_like(alpha)
    for j in order:
        for i in range(f):
            for a in range(n):
                for b in range(n):
                    k2[i, a, b] = k[i, a, b] - z[i, a, j] * z[i, b, j]
        a2[:] = alpha
        acc = _accuracy(_score(k2, y, a2))
        if (acc >= full - .05 - 1e-9) if points else (acc / full >= .95):
            mask[j] = False
            k, k2 = k2, k
            alpha, a2 = a2, alpha
    return mask, full, _accuracy(_score(k, y, np.zeros_like(alpha)))
[... 52 more lines not kept]
```

**Agent**

The percentage-point reading gives 26.5 features and the same outcome for all three claims. Adding it to the notebook and doing the final run, which ends around 14:37, before the cutoff.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/nb/out.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("The 5% is taken as a ratio, as in Step8. The Methods can be read as 5 percentage points, which was not run.","The 5% is taken as a ratio, as in Step8. The Methods can also be read as 5 percentage points; that reading gives a median of 26.5 (20 repeats) and the same outcome for all three claims on Figure 7.")
r("Of the variants, the template rule","Taking the 5% as percentage points gives 26.5. Of the variants, the template rule")
open(p,'w').write(s)
E
python3 $TMPDIR/nb/build.py; rm -rf entries/cavanagh-2018/__pycache__; date -u; python3 tools/entry.py all entries/cavanagh-2018 > $TMPDIR/nb/all.log 2>&1; tail -2 $TMPDIR/nb/all.log; date -u; python3 $TMPDIR/nb/cmp.py | cut -c1-240 | head -24; python3 $TMPDIR/nb/audit.py | grep fig7; grep -A3 "percentage points" $TMPDIR/nb/exec.txt | cut -c1-200; python3 tools/entry.py handover entries/cavanagh-2018; rm -rf entries/cavanagh-2018/__pycache__; python3 tools/entry.py check entries/cavanagh-2018; git status --short entries attempts claims questions; ls executed/cavanagh-2018/handover; date -u
```

```
False 144
Thu Dec 31 14:09:01 UTC 2026
0 error(s)
pass  reproduce_cavanagh_2018.ipynb  (1662 s)
Thu Dec 31 14:37:00 UTC 2026
## c4 1 of 2
   75 recordings read and preprocessed in 13.4 min
## sanity 1 of 89
   |r| of Fp1 and Fp2 with the VEOG, 1 to 20 Hz, median (90th percentile, highest) over recordings: {'before': '0.92 (0.99, 1.00)', 'veog': '0.08 (0.45, 0.90)', 'template': '0.08 (0.54, 0.89)'} | still above 0.5: {'before': 63, 'veog': 5, '
## claim:fig2a-on-sensitization 1 of 22
   700-900 ms per person: lower in the last third in 17 of 24, median -1.64, range -11.05 to 3.00, Wilcoxon p = 0.011; without the lowest value t = -2.85, p = 0.009
## c131 1 of 2
   13 settings x 4 contrasts x 50 or 20 repeats x 3000 features in 11.8 min
## claim:fig7-about-thirty-features 2 of 28
   [reproduced] loss of 5 percentage points (20 repeats)
       (b) median over all repeats 26.5 (0.9% of 3000); (a) OFF-CTL, all novel trials: 19.0 (quartiles 15 to 26), accuracy 80% with all, median 82% after; ON-CTL, all novel trials: 36.0 (quartiles 24 to 49), accuracy 68% with all, median 75
## claim:fig7-delta-most-discriminating 3 of 85
   [reproduced] loss of 5 percentage points (20 repeats)
       ON-CTL, all novel trials: delta 2.12%, theta 1.62%, alpha 1.54%, beta 1.32%, gamma 1.11%
       ON-CTL, last third: delta 1.21%, theta 1.19%, alpha 0.94%, beta 0.94%, gamma 0.71%
[... 35 more lines not kept]
```

**Agent**

The reproduction attempt for Cavanagh et al. (2018) is finished. All 35 claims were tested: 23 reproduced, 8 partially reproduced, 4 not reproduced, none blocked. The final clean run and `entry.py check` pass with 0 errors, and the handover package is built. Nothing is committed, and I did not verify my own work.

## 1. Outcomes

"A" means the outcome rests on an assumption, because other readings of the method change it. "S" means the five seeds do not all give the same outcome.

| Claim | Outcome | |
|---|---|---|
| table1-groups-matched | reproduced | |
| target-counts-accurate (ON 100, CTL 95.8, OFF 91.7%) | partially | |
| updrs-no-medication-change | reproduced | |
| years-dx-levodopa-dose (r = 0.596) | reproduced | |
| fig1-standard-enhanced-in-pd (ON only) | partially | |
| fig1-novel-enhanced-on | reproduced | |
| fig1-topography-frontal-midline | partially | A |
| p3a-trend-larger-in-pd | reproduced | |
| p3a-highpass-1hz-reverses-trend (trend shrinks, does not reverse) | partially | |
| no-on-off-eeg-differences | reproduced | |
| fig2a-controls-habituate | **not reproduced** | |
| fig2a-on-sensitization (same time, opposite direction) | partially | |
| fig2a-pd-ctl-change-differs (opposite direction) | **not reproduced** | A |
| fig2b-laplacian-frontal-midline | reproduced | |
| fig2c-off-habituation-years-dx (0.39 and 0.32; paper .50 and .43) | **not reproduced** | A |
| fig2c-on-no-correlation | reproduced | |
| fig2c-off-correlation-frontal-midline | **not reproduced** | A |
| habituation-novel-only | reproduced | A |
| fig3a-novel-low-frequency-itpc | reproduced | |
| fig3b-controls-itpc-declines | reproduced | |
| fig3b-pd-itpc-no-change | reproduced | |
| fig3c-ctl-off-itpc-change | reproduced | A |
| fig3d-ctl-on-itpc-uncorrected | reproduced | |
| fig4ab-pca-factors | reproduced | |
| fig4c-habituation-not-one-component | reproduced | A |
| fig5b-max-accuracy (84%; paper 82%) | reproduced | |
| fig5a-novelty-best-condition (ON 68%, OFF 80%) | partially | |
| fig5c-confidence-years-dx-on-only | reproduced | A, S |
| fig6b-tertiles-lower-difference-lowest | reproduced | A |
| fig6b-accuracy-increases-over-tertiles | reproduced | S |
| fig6c-off-correlation-grows | reproduced | A, S |
| fig6c-on-correlation-falls | partially | A, S |
| fig7-about-thirty-features (median 30.0) | reproduced | A, S |
| fig7-delta-most-discriminating | reproduced | A |
| fig7-midline-features | partially | S |

The main disagreement is direction. Over novel trials, the ERP at Fz tends to rise in controls and falls in patients ON medication, the opposite of the paper's wording. The Methods and code compute first minus last third, while the Figure 2 legend says last minus first. The paper's words on direction may therefore be reversed.

## 2. Dataset, assumptions and questions

**Problems in the data**
- **Cut recording (major):** `sub-009` session 1 holds 63 of 200 trials. The second file that the paper's code merges is missing.
- **Medication label (major):** the files disagree on which session of `sub-018` was ON.
- **Sound delay (major):** standard and target tones sounded 450 ms after their logged onsets, and the dataset does not say so.
- **Target counts (minor):** one entry is 75 where 15 targets were played, one person has none, and there are counts for one visit only.
- **Labels (minor):** the task is named "Rest", and channel types and units are missing.

**Assumptions**
- Blink components are picked by their correlation with the eye channel. I fixed this before seeing results.
- Medication follows `participants.tsv`.
- Classifier features are FFT amplitudes, as in the code.
- Correlations with classifier confidence are Spearman.
- The difference between thirds is a difference of mean spectra, and thirds are in time order.

**Questions for the paper's authors**
- Which blink components were removed?
- What is the sign of the change in Figure 2?
- Were the features amplitude or power, which correlation was used, how was the difference between thirds formed, and were the thirds in time order?
- When was patient 820 ON medication, and can the missing file for patient 810 be added?

I asked no reader questions.

## 3. Protocol problems

1. **Conflicting labels inside the dataset** are not covered. I took the best-supported file as an assumption and ran the other.
2. **A truncated recording in a matched design** is not covered. I used it in whole-task averages, left it out of change analyses, and ran the alternatives.
3. **How seeds and readings combine** is not stated. I ran the five seeds on the main reading only.
4. **The target-count criterion has no partial outcome.** Two of its three values match, so I recorded "partially".
5. **Claims sharing one computation** (Figure 7) conflict with one generator per claim. They share the generator of the first claim.
6. **The paper's code and tables sit inside the dataset.** I treated them as dataset files, not outside inputs.
7. **Fewer repeats for costly variants** has no rule. The Figure 7 variants use 20 repeats and the main reading and its seeds use 50, stated as a deviation.
8. **Handover removes conclusions but not outcome labels.** My cells print the criterion's result, so the verifier will see it in round 1. I left this as it is.

## 4. Runtime and failures

- The final notebook run took 28 minutes, about half of it streaming and preprocessing.
- The first full run failed after 60 minutes. The notebook loaded numpy before the one-thread limit was set, which slowed preprocessing badly. I fixed the import order and the way workers start, and three full runs then passed with matching numbers.
- Blinks may remain in some recordings: the eye correlation stays above 0.5 in 5 of 75 after cleaning.

## End of run

91 turns, 222 minutes, $12.10 at API prices, result: success.
