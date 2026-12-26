# solyga-2021 · claims · run 51839845344

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper; wc paper/*.txt; ls claims | head -50
```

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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper; wc paper/*.txt; ls claims schemas; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*[Rr]eader/{p=1} p{print} /^#+ .*[Aa]uthor/{if(p)exit}' docs/protocol.md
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
[... 137 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.72240.txt",
 "limit": 170,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers/datasets/ | grep -i solyga; cat papers/datasets/solyga-2021.yaml; grep -rl -i "41ns1rnfg\|72240" --include=* papers docs targets 2>/dev/null | head
```

```
solyga-2021.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.7554/elife.72240
title: Emergence and function of cortical offset responses in sound termination detection
datasets:
- archive: dryad
  id: 41ns1rnfg
  relation: primary
papers/manifest.yaml
papers/match/dryad-41ns1rnfg.yaml
papers/datasets/solyga-2021.yaml
papers/triage.yaml
papers/keys.yaml
targets/dryad.json
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.72240.txt",
 "offset": 170,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/dryad-41ns1rnfg.yaml; grep -n -A12 72240 papers/manifest.yaml papers/triage.yaml; grep -n -B3 -A12 41ns1rnfg targets/dryad.json; grep -oiE "[^ ]*(github|gitlab|osf\.io|zenodo|dryad)[^ ]*" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -m 60 "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.41ns1rnfg" | python3 -I -c "
import json,sys,re
d=json.load(sys.stdin)
for k in ('title','abstract','methods','usageNotes','versionNumber','relatedWorks'): print(k,':',re.sub('<[^>]+>',' ',str(d.get(k))))"
echo; curl -sL -m 60 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8673837" -o e.xml; ls -l e.xml; grep -o '<mml:math.\{0,1500\}' e.xml | head -c 3000
echo; curl -sL -m 60 "https://raw.githubusercontent.com/NeuromatchAcademy/course-content/master/tutorials/README.md" | grep -n -i -A12 'generalized' | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sL -m 40 https://zenodo.org/api/records/5773734 | python3 -I -c "
import json,sys
d=json.load(sys.stdin); m=d['metadata']; print(m['title'],m.get('version'),m.get('description'))
for f in d['files']: print(f['key'],f['size'],f['links'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -m 40 "https://raw.githubusercontent.com/NeuromatchAcademy/course-content/main/tutorials/W1D3_GeneralizedLinearModels/student/W1D3_Tutorial2.ipynb" -o t2.ipynb; python3 -I -c "
import json
d=json.load(open('t2.ipynb'))
for c in d['cells']:
  s=''.join(c['source'])
  if c['cell_type']=='code' and any(k in s for k in ('LogisticRegression','cross_val')): print(s[:1800]);print('-----')"; curl -s -m 30 "https://api.github.com/repos/NeuromatchAcademy/course-content/commits?per_page=1" | grep -m1 '"sha"'
```

Result: the fetched text is not kept.

**Agent**

The Zenodo record is a small archive containing only code (0.7 MB). I'll list its contents before opening anything, so I read only source files.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && curl -sL -m 50 https://zenodo.org/api/records/5773734/files/Code.zip/content -o ../Code.zip && md5sum ../Code.zip && unzip -l ../Code.zip
```

Result: the fetched text is not kept.

**Agent**

It's all source files. The notebook carries saved outputs computed from the data, so I'll skip it and read the `.py` export instead.

**Agent calls Bash**

```bash
cd $TMPDIR/code && unzip -qo ../Code.zip -x '*.ipynb' && cd Code && cat main.m Figure1/Fig1ephysBehPvChr2slowRamp.m Figure2/Fig2BehRamps.m Figure3/Fig3decoderAccuracy.m Figure4/*.m; for p in "Figure1/Fig1ephysBehPvChr2slowRamp.m Figure1/Fig1ephysBehPvChR2slowRampSustainedLaser.m" "Figure1/Fig1ephysBehPvChr2slowRamp.m Figure1/Fig1ephysBehWTslowRamp.m" "Figure1/Fig1ephysBehPvChr2slowRamp.m Figure2/Fig2ephysBehPvChr2fastRamp.m" "Figure2/Fig2ephysBehPvChr2fastRamp.m Figure2/Fig2ephysBehWTfastRamp.m"; do echo "=== $p"; diff -w $p; done
```

```
Exit code 1
% Program to generate all figures 

% Written on 210518 by MS

%% Prepare workspace

clear all
close all

%% 
figuresList = ["Figure1","Figure2","Figure3","Figure4","Figure5","Figure6","Figure7","Figure8"];

p = matlab.desktop.editor.getActiveFilename;
[fPath, fName, fExt] = fileparts(p);
parentDirectory = fileparts(cd);

for figure = 1 : length(figuresList)
    addpath(fullfile(fPath,'\',figuresList(figure)))
    addpath(fullfile(parentDirectory,'\Solyga&Barkat2021_Data','\',figuresList(figure)))
[... 370 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code && cat Figure3/*.py
```

```
# -*- coding: utf-8 -*-
"""MS_logisticRegression_AAF_offset_OriginalMagda

Automatically generated by Colaboratory.

Original file is located at
    https://colab.research.google.com/drive/1BiI6oQBZPxWFwUtMv_ekKrXlMo8cFEHm

[link text](https://)# Neuromatch Academy: Week 1, Day 4, Tutorial 2
# Machine Learning: Classifiers and regularizers

__Content creators:__ Pierre-Etienne H. Fiquet, Ari Benjamin, Jakob Macke

__Content reviewers:__ Davide Valeriani, Alish Dipani, Michael Waskom

This is part 2 of a 2-part series about Generalized Linear Models (GLMs), which are a fundamental framework for supervised learning. In part 1, we learned about and implemented GLMs. In this tutorial, we’ll implement logistic regression, a special case of GLMs used to model binary outcomes.
Oftentimes the variable you would like to predict takes only one of two possible values. Left or right? Awake or asleep? Car or bus? In this tutorial, we will decode a mouse's left/right decisions from spike train data. Our objectives are to:
1.	Learn about logistic regression, how it is derived within the GLM theory, and how it is implemented in scikit-learn
2.	Apply logistic regression to decode choies from neural responses
3.	Learn about regularization, including the different approaches and the influence of hyperparameters
[... 454 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code && cat Figure5/*.m Figure6/Fig6ephysDurationAAF.m; echo =====DIFF; cat Figure6/Fig6ephysDurationMGB.m
```

```
% Program to identify antidromically activated cells in MGB
% Written on 210518 by MS

%% Prepare workspace
clear all
%close all

%% Load data

load('MGBantidromicData.mat')

%% Plot first spike jitter, first spike mean latency and antidromic spikes number 
% Only for cells with correct wave shape: 2 criteria: 
% (1) existance of peak
% (2) Signal amplitude cannot exceed 200 (or -200uV) - highly possible the
% artifact affected those spikes

n = 1;
MGBcells = {};
skipPlotting = 0;
[... 733 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code && cat Figure7/*AAF.m Figure7/*MGB.m Figure8/*AAF.m; diff -w Figure8/*AAF.m Figure8/*MGB.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code && cat README.txt
```

```
% Program to analyze offset responses evoked by PT and WN of 500 ms
% for chosen temporal clusters (onset-offset, onset, sustained, supressed etc.) 

% Written on 210518 by MS

%% Clear workspace

clear all
%close all

%% Load AAF data 

load('AAFdataSpectralComplexity.mat')

%% Find IDs of offset responsive cells 

offClusters = AAF.clusters.offset; % clusters of offset responsive cells
clusterID = AAF.clusterID;
cellsID=[];

[... 645 more lines not kept]
```

```
These data and code accompany the publication Solyga & Barkat (2021) "Emergence and function of cortical offset responses in sound termination detection."

To generate all manuscript figures run: main.m

The subfolders contained within Solyga&Barkat2021 correspond to each figure in the paper. 

All "Figure#" code used for the particular figure. 

Prefixes used through the figure’s folders:

"Beh" – behavior data only
"ephysBeh" – combined electrophysiology and behavior data
"…PvChr2" – data for the animals with channelrhodopsin expressed in PV cells
"…WT…" - data for the wild type animals 
"…sustainedLaser…" - data acquired during experiments where laser was applied during sound
"…fastRamps…" - data acquired for sounds switched off with fast ramp (0.01 ms)
"…slowRamps…"- data acquired for sounds switched off with slow ramp (10 ms)
"…PT…" - responses evoked by pure tones
"…HARM…" - responses evoked by harmonic tones
"…WM…" - responses evoked by white noise bursts
[... 416 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code && sed -n '130,175p' Figure1/Fig1ephysBehPvChr2slowRamp.m; echo =====; cat Figure2/Fig2BehRamps.m; echo ====; cat Figure3/*.m; echo =====; cat Figure4/*.m | cut -c1-200
```

```
set(gca,'FontSize',10,'fontweight','bold','LineWidth',1)
legend ([off on],'Laser off','Laser on')


%% Calculate difference in ODI between laser off and laser on sessions

ODIDifferenceSlow = [];

for session=1:length(ODI)
    ODIDifferenceSlow{session} = ODI{1, session}.slowRamp - ODI{1, session}.slowRampLaser;
    ODIDifferenceSlowEnd(session) = ODI{1, session}.slowRamp(end) - ODI{1, session}.slowRampLaser(end);
end

%% Figure 1 g-h

exampleSession = 10;

subplot(1,4,3)
plot(ODI{1, exampleSession}.slowRamp,'k','LineWidth',1.5)
hold on
[... 304 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code && diff -w Figure1/Fig1ephysBehPvChr2slowRamp.m Figure1/Fig1ephysBehPvChR2slowRampSustainedLaser.m; grep -n "signrank\|friedman\|ranksum\|kruskal\|dunn\|corr(\|kmeans\|evalclusters" -r . --include=*.m; cd ~/work/encore-registry/encore-registry; grep -l "dryad" claims/*.yaml | tail -3; git log --oneline | head -3; head -60 claims/laquitaine-2024.yaml
```

```
16c16
< load('dataEphysBehPVChr2.mat')
---
> load('dataEphysBehPvChR2_sustainedLaser.mat')
25,29c25,29
< for sessions = 1 : length(compareNeuralActivity)
<     allPsthFast = [allPsthFast;compareNeuralActivity{1, sessions}.psthFast];
<     allPsthFastLaser = [allPsthFastLaser; compareNeuralActivity{1, sessions}.psthFastLaser];
<     allPsthSlow = [allPsthSlow; compareNeuralActivity{1, sessions}.psthSlow];
<     allPsthSlowLaser = [allPsthSlowLaser; compareNeuralActivity{1, sessions}.psthSlowLaser];
---
> for session = 1 : length(compareNeuralActivity)
>     allPsthFast = [allPsthFast;compareNeuralActivity{1, session}.psthFast];
>     allPsthFastLaser = [allPsthFastLaser; compareNeuralActivity{1, session}.psthFastLaser];
>     allPsthSlow = [allPsthSlow; compareNeuralActivity{1, session}.psthSlow];
>     allPsthSlowLaser = [allPsthSlowLaser; compareNeuralActivity{1, session}.psthSlowLaser];
35,38c35,38
< for cell = 1 : length(allPsthFast)
<     noLaserSpikeRate = mean(allPsthFast(cell,250:270));
<     LaserSpikeRate = mean(allPsthFastLaser(cell,250:270));
[... 134 more lines not kept]
```

**Agent**

I've got everything I need: the full text, the ODI formula and the paper's code. Now writing the claims file.

**Agent calls Write**

```json
{
 "file_path": "claims/solyga-2021.yaml",
 "content": "# Claims for Solyga & Barkat (2021), \"Emergence and function of cortical offset responses in sound\n# termination detection\", eLife, doi:10.7554/elife.72240, on DRYAD:41ns1rnfg.\n# Written by an agent (model \"claude-opus-5-6\", Claude Code, runner \"GitHub Actions\"), 2026-12-25,\n# protocol as stated in docs/protocol.md, Reader steps 1 to 4.\n#\n# Text read: paper/10.7554-elife.72240.txt, the version of record, flattened from the PubMed Central\n# JATS XML (PMC8673837): main text, Methods and the legends of all figure supplements. The paper has\n# no other supplement that a result rests on. No PDF was stored, so no figure was seen; values shown\n# only in a figure are not recorded. The fraction bar of the ODI formula is lost in the text; the\n# same JATS XML, read at NCBI, gives ODI = (Hit + Correct Rejection) / (Miss + False Alarm).\n#\n# Code read: the paper says \"Original spike data and code are available on Dryad\". The code part of\n# that deposit is a separate Zenodo record, doi:10.5281/zenodo.5773734 (Code.zip, md5\n# f07f8d831ceba293bf8e4c3899237fc9; no repository, no commit). It holds one MATLAB script per\n# figure, the decoder of Figure 3 (a notebook and its .py export) and README.txt. The scripts load\n# processed variables (PSTHs, spike rates, cluster indexes, moving-average ODI) and plot them. They\n# do not hold spike sorting, k-means itself, the ODI computation, or any statistical test except the\n# Spearman correlations of Figure 6g and 6h; the tests were run in GraphPad Prism 7.03 (Methods,\n# Statistical analysis). There is no code for the figure supplements.\n# What the reader saw of the dataset: its title and description on the archive, and README.txt of the\n# code record, which describes the variables of the data files. The Figure 3 notebook was not opened,\n# as it stores outputs computed from the data (its .py export was read). No data file was opened.\n# The decoder's origin, the Neuromatch Academy GLM tutorial 2 (course-content, main branch at\n# 3c4a24ce27e6badb32583f1ee103e8f0c2e3b859), was read too; it adds nothing the .py export lacks.\n#\n# The data the paper used (39 mice, 7 to 12 weeks, both sexes).\n# - Sound termination detection task, head-fixed mice, 9 kHz tones of 1, 1.5 or 2 s, fall-ramp 0.01 ms\n#   (fast) or 10 ms (slow), rise-ramp 10 ms, 1 s reward window; training at 80 dB SPL, test at 60 dB\n#   SPL with extracellular recording in the anterior auditory field (AAF). Groups: PV-ChR2 mice with\n#   laser for 200 ms from sound termination (28 sessions, 6 mice); wild-type mice with the same laser\n#   (14 sessions, 3 mice); PV-ChR2 mice with laser for 200 ms starting 200 ms after sound onset (20\n#   sessions, 4 mice); ramp comparison (28 sessions, 10 mice). Laser in half of the test trials.\n# - Decoding: 59 sessions, 12 mice, 5076 cells; 48 sessions kept.\n# - Passive awake recordings in AAF (6 mice, 346 units) and the medial geniculate body (MGB; 6 mice in\n#   the Results and legends, 5 in Methods, Recordings; 779 units): 50 ms tones of 4 to 48.5 kHz at 0\n#   to 80 dB SPL; tones and white noise (WN) of 50, 100, 150, 250, 350 and 500 ms with intervals (ISI)\n#   of 50, 100, 250, 500, 1000 and 2000 ms, 10 repetitions, 60 dB SPL; a sound of 20, 14 and 9 kHz\n#   components ending at 300, 400 and 500 ms, 60 repetitions; ramps of 0.01 to 200 ms, 50 repetitions.\n# - Antidromic stimulation of AAF with MGB recording (5 mice, 1548 units).\n#\n# Points shared by several criteria.\n# - Offset cells. Figures 6 to 8 use onset-offset cells, \"clustering based on Figure 4\". The paper's\n#   counts do not agree: 33.0% of 779 MGB units is 257 and 83.2% of 346 AAF units is 288, but Figures\n#   6 and 7 use 307 and 285, and Figure 8 uses 275 and 284. The paper does not explain this. The code\n#   takes, for each figure, the units whose cluster index is in that data set's own list of offset\n#   clusters (clusters.offset); that selection is followed.\n# - Offset rate is the spike rate 6 to 56 ms after sound termination (Methods, Tone duration\n#   responses; Spectral complexity). README.txt calls it a 50 ms window.\n# - Fast spiking (FS) is a spike peak-to-trough time under 0.55 ms (Results; code), else regular\n#   spiking (RS).\n# - Layers. The text puts L2/3 at 150 to 300 um and L4 at 300 to 500 um, within recordings of 150 to\n#   600 um. The code splits at 350 um. The two counts, 87 and 198, sum to all 285 cells, so no cell\n#   was dropped for being deeper than 500 um.\n# - End of session ODI is the last value of each condition's moving average (code, slowRamp(end) and\n#   fastRamp(end)). Figure 1 is the 10 ms ramp and Figure 2 the 0.01 ms ramp (code; the Figure 1\n#   legend does not name the ramp).\n# - \"1 sample Wilcoxon test\" is read as a signed-rank test of the per-session differences against zero;\n#   the paper does not state the reference value, and a difference allows no other.\nschema_version: 2\ndataset:\n  archive: dryad\n  id: 41ns1rnfg\n  doi: 10.5061/dryad.41ns1rnfg\npaper: doi:10.7554/elife.72240\nclaims:\n- id: fig1s1-a1-no-offset\n  statement: >-\n    A 0.5 s, 9 kHz tone at 60 dB SPL evokes a transient offset response in the averaged population\n    activity of AAF neurons but not of A1 neurons in awake mice.\n  source: Results, Cortical offset responses improve sound termination detection, paragraph 1; Figure 1 figure supplement 1\n  quote: >-\n    at the cortical level, transient offset responses cluster within AAF rather than A1 ... and are\n    absent in the averaged population activity of A1 neurons in response to 9 kHz PT in awake\n    preparations\n  criterion: >-\n    Population mean PSTH of AAF and of A1 neurons to the 0.5 s, 9 kHz, 60 dB SPL tone (legend).\n    The paper gives no test and no measure for this figure. The measure is taken from its Methods,\n    the offset rate 6 to 56 ms after sound termination against the spontaneous rate 150 to 50 ms\n    before onset (Tuning receptive fields), compared by the paired Wilcoxon test the Statistical\n    analysis section names for paired values. Reproduced when the offset rate exceeds spontaneous\n    at p < 0.05 in AAF and does not in A1. Which neurons enter the average is open; the readings are\n    all recorded neurons, or the sound-responsive ones.\n- id: fig1s2-hit-above-chance\n  statement: >-\n    After training, mice detect sound termination above chance, for both fall-ramps, in the last\n    training days and in the test sessions, with and without laser.\n  source: Results, Cortical offset responses improve sound termination detection, paragraph 1; Figure 1 figure supplement 2e to 2m\n  quote: >-\n    a significant difference between hit rate and licks at the chance level ... reflected successful\n    learning after which animals were moved to the test phase\n  statistics:\n  - about: 0.01 ms ramp, three last training days\n    test: Wilcoxon test\n    p: 0.0001\n    p_relation: \"<\"\n  - about: 10 ms ramp, three last training days\n    test: Wilcoxon test\n    p: 0.0001\n  - about: 0.01 ms ramp, all test days\n    test: Wilcoxon test\n    p: 0.0001\n    p_relation: \"<\"\n  - about: 10 ms ramp, all test days\n    test: Wilcoxon test\n    p: 0.0001\n    p_relation: \"<\"\n  - about: laser-on trials\n    test: Wilcoxon test\n    p: 0.0001\n    p_relation: \"<\"\n  criterion: >-\n    Hit rate against the chance level, which is the hit rate in a late window after the end of the\n    reward window (Results; legend, panel e), by a paired Wilcoxon test, per ramp; trials with licks\n    before sound termination are discarded (Methods, Sound termination detection task). Reproduced\n    when hit rate is higher at p < 0.05 for both ramps in training, in laser-off test trials and in\n    laser-on test trials; partially reproduced when that holds for some of these. Two details are\n    open. The late window's position and length are not given; the reading the text allows is a window\n    as long as the reward window (1 s) that starts when it ends. The unit of the test is not given;\n    the readings are one value per session, or one per animal and day.\n- id: fig1s2-learning\n  statement: >-\n    Over the training days the hit rate for offset detection rises and the reaction time falls.\n  source: Results, Cortical offset responses improve sound termination detection, paragraph 1; Figure 1 figure supplement 2b\n  quote: >-\n    An increase in correct offset detection (hit rate), a decrease in reaction time over the training\n    sessions\n  criterion: >-\n    Mean hit rate and mean reaction time of the 6 animals per training day (legend, panel b). The\n    paper gives no test. Reproduced when the hit rate is higher and the reaction time shorter on the\n    last training day than on the first, in the mean over animals; partially reproduced when one of\n    the two holds. Which days are plotted is open, because the reward window shrank from 3 s to 1 s;\n    the readings are all training days, or the days with the final 1 s window.\n- id: fig1f-laser-suppresses-offset\n  statement: >-\n    Laser light for 200 ms from sound termination in PV-ChR2 mice activates PV+ cells and\n    significantly reduces the offset responses of the other AAF cells.\n  source: Results, Cortical offset responses improve sound termination detection, paragraph 2; Figure 1f; Figure 2g\n  quote: >-\n    a laser light (473 nm) was delivered above AAF for 200 ms starting at sound termination ... to\n    activate PV+ cells ... and to significantly reduce offset responses in non-PV+ cells\n  expected:\n  - quantity: number of PV+ cells\n    value: 336\n    tolerance: 34\n    unit: cells\n  - quantity: number of other cells\n    value: 2249\n    tolerance: 225\n    unit: cells\n  criterion: >-\n    Cells of the 28 sessions pooled. The text does not say how PV+ cells were identified; the code\n    calls a cell PV+ when its mean rate 0 to 200 ms after termination of the fast-ramp tone (PSTH bins\n    250 to 270 of 10 ms) is higher with laser than without. PV+ activation is therefore true by\n    construction and is only shown. The finding is the reduction in the other cells, laser-on against\n    laser-off, by the paired Wilcoxon test (Statistical analysis); the paper prints no p-value.\n    Reproduced when the reduction has p < 0.05 for both the 10 ms ramp (Figure 1f) and the 0.01 ms\n    ramp (Figure 2g) and both cell counts are within tolerance; partially reproduced when the\n    reduction holds and a count does not. The response window is open; the readings are 6 to 56 ms\n    (the paper's offset window) and 0 to 200 ms (the laser window). As non-PV+ cells are those not\n    raised by the laser with the fast ramp, the test on the fast ramp is biased towards a reduction;\n    the notebook says so.\n- id: fig1h-odi-laser-offset\n  statement: >-\n    Suppressing AAF offset responses with the laser lowers the offset detection index (ODI) at the end\n    of the session for tones with the 10 ms fall-ramp, by 0.23 on average.\n  source: Results, Cortical offset responses improve sound termination detection, paragraph 2; Figure 1h\n  quote: >-\n    preventing AAF offset responses significantly decreased the performance to detect sound\n    termination\n  statistics:\n  - test: 1 sample Wilcoxon test\n    p: 0.0005\n    n: 28 sessions, 6 animals\n  expected:\n    quantity: mean ODI difference, laser-off minus laser-on, 10 ms ramp\n    value: 0.23\n    tolerance: 0.06\n    unit: ODI\n  criterion: >-\n    ODI = (Hit + Correct Rejection) / (Miss + False Alarm), where Hit and Miss are the percent of 1 s\n    trials with and without a lick between 1 and 2 s, and False Alarm and Correct Rejection the percent\n    of 2 s trials with and without a lick between 1 and 2 s. Trials with licks within 1 s of onset and\n    1.5 s tones are left out. Moving average over 10 adjacent trials, using only those of the condition\n    (Methods, Sound termination detection task). Per session, the last laser-off value minus the last\n    laser-on value for the 10 ms ramp (code). Tolerance is the paper's SEM. Reproduced when the\n    1 sample Wilcoxon test gives p < 0.05 with laser-off higher and the mean is within tolerance;\n    partially reproduced when only the test holds. How sessions with an infinite ODI (no Miss and no\n    False Alarm in the window) enter the test and mean is open; the readings are to drop them, or to\n    keep them in the rank test and drop them from the mean.\n- id: fig1l-odi-laser-control\n  statement: >-\n    In wild-type mice the laser after sound termination does not change the ODI (10 ms ramp; mean\n    difference 0.15, SEM 0.11).\n  source: Results, Cortical offset responses improve sound termination detection, paragraph 2; Figure 1l\n  quote: >-\n    The laser alone had no effect, neither at the neural ... nor at the behavior level\n  statistics:\n  - test: 1 sample Wilcoxon test\n    p: 0.24\n    n: 14 sessions, 3 animals\n  criterion: >-\n    A claim of absence, judged on the paper's test alone. The ODI difference is computed as in\n    fig1h-odi-laser-offset. Reproduced when the 1 sample Wilcoxon test gives p of 0.05 or more, not\n    reproduced below. The mean and SEM are given either way beside the paper's 0.15 and 0.11.\n- id: fig1j-control-neural\n  statement: >-\n    In wild-type mice the laser does not change the activity of putative fast or regular spiking AAF\n    neurons after sound termination.\n  source: Results, Cortical offset responses improve sound termination detection, paragraph 2; Figure 1j; Figure 2k\n  quote: >-\n    The laser alone had no effect, neither at the neural ... nor at the behavior level\n  expected:\n  - quantity: number of putative fast spiking cells\n    value: 103\n    tolerance: 10\n    unit: cells\n  - quantity: number of regular spiking cells\n    value: 930\n    tolerance: 93\n    unit: cells\n  criterion: >-\n    A claim of absence for which the paper names no test. The Statistical analysis section gives the\n    paired Wilcoxon test for paired values and the 0.05 threshold, and these are used, laser-on against\n    laser-off, for FS (peak-to-trough under 0.55 ms, code) and RS cells of the 14 sessions, at each\n    ramp. Reproduced when no comparison has p < 0.05 and the counts are within tolerance; not\n    reproduced when one does. The effect size is given either way. The response window is open;\n    the readings are 6 to 56 ms and 0 to 200 ms after termination. If they give different outcomes,\n    the 200 ms laser window is the better supported, as the panel is about the laser.\n- id: fig1n-sustained-laser-neural\n  statement: >-\n    Laser light for 200 ms during the tone in PV-ChR2 mice activates PV+ cells and suppresses the\n    activity of the other AAF cells.\n  source: Results, Cortical offset responses improve sound termination detection, paragraph 2; Figure 1n; Figure 2o\n  quote: >-\n    The laser light activated PV+ cells in AAF, which in turn suppressed the activity of other AAF cells\n  expected:\n  - quantity: number of PV+ cells\n    value: 269\n    tolerance: 27\n    unit: cells\n  - quantity: number of other cells\n    value: 1414\n    tolerance: 141\n    unit: cells\n  criterion: >-\n    The laser starts 200 ms after sound onset and lasts 200 ms (Results; the legend says only \"following\n    sound onset\"). The code calls a cell PV+ when its mean rate 200 to 400 ms after onset of the\n    fast-ramp tone (bins 70 to 90 of 10 ms, PSTH from -0.5 s) is higher with laser than without, so\n    PV+ activation is true by construction. The finding is the lower rate of the other cells in the\n    same window, by the paired Wilcoxon test (Statistical analysis; the paper prints no p-value).\n    Reproduced when it has p < 0.05 for both ramps and the counts are within tolerance; partially\n    reproduced when the suppression holds and a count does not. The fast-ramp test is biased towards\n    suppression by the selection.\n- id: fig1p-odi-laser-sustained\n  statement: >-\n    Laser suppression of AAF during the ongoing tone does not change the ODI (10 ms ramp; mean\n    difference -0.02, SEM 0.12).\n  source: Results, Cortical offset responses improve sound termination detection, paragraph 2; Figure 1p\n  quote: >-\n    The laser presentation during the ongoing sound did not result in any significant change in the\n    animals’ performance\n  statistics:\n  - test: 1 sample Wilcoxon test\n    p: 0.67\n    n: 20 sessions, 4 animals\n  criterion: >-\n    A claim of absence, judged on the paper's test alone. The ODI difference is computed as in\n    fig1h-odi-laser-offset. Reproduced when the 1 sample Wilcoxon test gives p of 0.05 or more, not\n    reproduced below. The mean and SEM are given either way beside the paper's -0.02 and 0.12.\n- id: fig1s3-hit-rate-laser-offset\n  statement: >-\n    Suppressing AAF offset responses also lowers the hit rate at the end of the session, for both\n    fall-ramps.\n  source: Figure 1 figure supplement 3c and 3e\n  quote: >-\n    The overall difference in correct hit rate for laser-off and laser-on trials at the end of the\n    training (mean ± standard error of mean [SEM]), *p = 0.0264 ... Difference in correct hit rate for\n    laser-off and laser-on trials at the end of the training (mean ± SEM), ***p = 0.0006\n  statistics:\n  - about: panel c\n    test: 1 sample Wilcoxon test\n    p: 0.0264\n    n: 28 sessions, 6 animals\n  - about: panel e\n    test: 1 sample Wilcoxon test\n    p: 0.0006\n    n: 28 sessions, 6 animals\n  criterion: >-\n    Hit rate per condition as a moving average over 10 adjacent trials, using only those of the\n    condition and discarding trials with licks before sound termination (Methods, Sound termination\n    detection task); per session, the last laser-off value minus the last laser-on value; 1 sample\n    Wilcoxon test. Reproduced when both ramps give p < 0.05 with laser-off higher, partially\n    reproduced when one does. Which panel is which ramp is not stated; the order of Figures 1 and 2\n    suggests c is 10 ms and e is 0.01 ms, and the outcome does not depend on it. The tone durations\n    used are open; the readings are all three durations, or the 1 s trials that define Hit in the ODI.\n- id: fig1s3-hit-rate-controls\n  statement: >-\n    The hit rate does not change significantly with the laser in wild-type mice, nor with the laser\n    during the tone in PV-ChR2 mice, for either fall-ramp.\n  source: Figure 1 figure supplement 3h, 3j, 3m and 3o\n  quote: >-\n    Difference in correct hit rate for control animals in laser-off and laser-on trials at the end of\n    the training (mean ± SEM), p = 0.058 ... p = 0.0906 ... p = 0.2611 ... p = 0.3683\n  statistics:\n  - about: wild-type, panel h\n    test: 1 sample Wilcoxon test\n    p: 0.058\n    n: 14 sessions, 3 animals\n  - about: wild-type, panel j\n    test: 1 sample Wilcoxon test\n    p: 0.0906\n    n: 14 sessions, 3 animals\n  - about: laser during the tone, panel m\n    test: 1 sample Wilcoxon test\n    p: 0.2611\n    n: 20 sessions, 4 animals\n  - about: laser during the tone, panel o\n    test: 1 sample Wilcoxon test\n    p: 0.3683\n    n: 20 sessions, 4 animals\n  criterion: >-\n    A claim of absence, judged on the paper's test. Hit rate differences are computed as in\n    fig1s3-hit-rate-laser-offset. Reproduced when all four 1 sample Wilcoxon tests give p of 0.05 or\n    more; partially reproduced when three do; not reproduced otherwise. The mean differences are given\n    either way.\n- id: fig1s4-reaction-time-laser\n  statement: >-\n    Reaction times to sound termination are longer in laser-on than in laser-off trials.\n  source: Results, Cortical offset responses improve sound termination detection, paragraph 2; Figure 1 figure supplement 4\n  quote: reaction times were significantly longer in laser-on compared to laser-off trials\n  statistics:\n  - test: Wilcoxon test\n    p: 0.0218\n  criterion: >-\n    Reaction time of hits, laser-on against laser-off, in the 28 PV-ChR2 sessions with the laser at\n    sound termination, by a paired Wilcoxon test (legend). Reproduced when p < 0.05 with laser-on\n    longer. The legend gives one p-value for a figure with two ramps, so the comparison it belongs to\n    is open; the readings are the 0.01 ms ramp, the 10 ms ramp, and both ramps pooled. The value per\n    session is also open; the readings are the mean and the median over the session's hits.\n- id: fig1s4-reaction-time-ramps\n  statement: Reaction times do not differ between the two fall-ramps.\n  source: Results, Larger offset responses correlate with better detection of sound termination, paragraph 2; Figure 1 figure supplement 4\n  quote: There was no significant difference in the reaction times for both tested ramps\n  criterion: >-\n    A claim of absence, judged on the figure's test, a paired Wilcoxon test at 0.05 (legend; no p-value\n    is printed). Reaction time of hits, 0.01 ms against 10 ms ramp, in laser-off trials. Reproduced\n    when p is 0.05 or more, not reproduced below; the mean difference is given either way. The value\n    per session (mean or median over hits) is open, as in fig1s4-reaction-time-laser; if the two\n    differ, the mean is taken, as the paper reports means throughout.\n- id: fig2ab-fast-ramp-larger-offset\n  statement: >-\n    A 0.01 ms fall-ramp evokes larger offset responses in AAF than a 10 ms fall-ramp, in passive\n    recordings and during the task.\n  source: Results, Larger offset responses correlate with better detection of sound termination, paragraph 1; Figure 2a and 2b\n  quote: >-\n    fast fall-ramps (0.01 ms) lead to significantly higher offset responses than longer ones (10.0 ms),\n    as tested during awake passive recordings ... or when animals were performing a behavioral task\n  criterion: >-\n    Offset response per neuron at the two ramps, compared by the paired Wilcoxon test (Statistical\n    analysis; no p-value is printed), in passive AAF recordings and in the neurons recorded during the\n    task (n = 169, 2 animals, legend). Reproduced when the fast ramp is higher at p < 0.05 in both\n    recordings; partially reproduced when in one. For passive recordings the measure is the peak\n    amplitude in the first 100 ms after offset (Methods, Sound rise- to fall-time study). For the task\n    it is open; the readings are that peak amplitude and the mean rate 6 to 56 ms after termination.\n- id: fig2s1-ramp-effect-in-mgb\n  statement: >-\n    The dependence of offset responses on the fall-ramp is already present in the MGB.\n  source: Figure 2 figure supplement 1\n  quote: >-\n    Offset responses evoked by sounds terminated with different fall-ramps emerge already in medial\n    geniculate body (MGB)\n  criterion: >-\n    MGB neurons, 500 ms tones at offset best frequency, 60 dB SPL, fall-ramps of 0.01, 1, 2, 4, 10, 50,\n    100 and 200 ms, 50 repetitions; peak amplitude in the first 100 ms after offset (Methods, Sound\n    rise- to fall-time study). The legend gives neither a test nor a direction. Reproduced when the\n    offset peak is larger for 0.01 ms than for 10 ms, the pair the paper compares in AAF, by the paired\n    Wilcoxon test (Statistical analysis) at p < 0.05. The cells are open; the readings are all MGB\n    neurons, or the onset-offset cells.\n- id: fig2s2e-splatter-best-frequency\n  statement: >-\n    Neurons whose best frequency lies in the range of the fast ramp's spectral splatter (6 to 30 kHz)\n    do not have larger offset responses than other neurons.\n  source: Results, Larger offset responses correlate with better detection of sound termination, paragraph 1; Figure 2 figure supplement 2e\n  quote: >-\n    We did not observe any increased offset response in those neurons compared to neurons with other BF\n  criterion: >-\n    Peak offset amplitude (first 100 ms after offset, Methods, Sound rise- to fall-time study) at the\n    0.01 ms ramp, in neurons with onset best frequency from 6 to 30 kHz against the others. The paper\n    names no test for it; its Statistical analysis gives the Mann-Whitney test for unpaired values.\n    Reproduced when neurons inside the range are not higher at p < 0.05, not reproduced when they are;\n    the difference is given either way.\n- id: fig2s2f-ramp-correlation\n  statement: >-\n    Across neurons, offset responses to the fast and the slower fall-ramp are highly correlated\n    (Spearman rho 0.71).\n  source: Results, Larger offset responses correlate with better detection of sound termination, paragraph 1; Figure 2 figure supplement 2f\n  quote: >-\n    We showed that the offset responses to fast and slow ramps correlated highly\n  statistics:\n  - test: Spearman correlation\n    statistic: rho = 0.71\n    p: 0.0001\n    p_relation: \"<\"\n  expected:\n    quantity: Spearman rho between offset peak amplitudes at the two ramps\n    value: 0.71\n    tolerance: 0.071\n  criterion: >-\n    Peak offset amplitude per neuron in the first 100 ms after offset (Methods, Sound rise- to fall-time\n    study). Reproduced when rho is within tolerance and p < 0.05. The slow ramp is given in two ways, and\n    both are readings; the legend says 1 ms, and the Results use \"slow\" for 10 ms. The legend's is the\n    better supported, as it describes the plot.\n- id: fig2s2g-onset-suppression\n  statement: >-\n    The onset response to a tone is suppressed by a preceding onset response but not by a preceding\n    offset response, even at a 50 ms interval.\n  source: Results, Larger offset responses correlate with better detection of sound termination, paragraph 1; Figure 2 figure supplement 2g\n  quote: >-\n    We found that onset responses were suppressed by preceding onset responses but not affected by\n    preceding offset responses ... even when the interval was as short as 50 ms\n- id: fig2e-odi-ramps-end\n  statement: >-\n    At the end of the test sessions the ODI does not differ between the 0.01 ms and the 10 ms ramps\n    (mean difference -0.01, SEM 0.05).\n  source: Results, Larger offset responses correlate with better detection of sound termination, paragraph 2; Figure 2e\n  quote: >-\n    no significant difference in ODI between the two ramps were observed at the end of the test sessions\n  statistics:\n  - test: 1 sample Wilcoxon test\n    p: 0.99\n    p_relation: \">\"\n    n: 28 sessions, 10 animals\n  criterion: >-\n    A claim of absence, judged on the paper's test alone. Per session, the last value of the\n    moving-average ODI for the 0.01 ms ramp minus that for the 10 ms ramp (code, Fig2BehRamps.m), with\n    ODI as in fig1h-odi-laser-offset. Reproduced when the 1 sample Wilcoxon test gives p of 0.05 or\n    more, not reproduced below. The mean and SEM are given either way beside -0.01 and 0.05.\n- id: fig2d-odi-ramps-start\n  statement: >-\n    At the beginning of the test sessions mice detect sound offset better when the fall-ramp is fast.\n  source: Results, Larger offset responses correlate with better detection of sound termination, paragraph 2; Figure 2d\n  quote: >-\n    at the beginning of the test sessions, mice were better at detecting sound offset when the ramp was\n    fast\n  criterion: >-\n    Mean over the 28 sessions of the moving-average ODI at 0.01 ms minus that at 10 ms, every 10 trials\n    from trial 10 to 300, infinite differences dropped (code, Fig2BehRamps.m). The paper gives no test,\n    so the sign of the mean is judged. Reproduced when the mean difference is above zero at the\n    beginning and larger there than at the end of the session. \"Beginning\" is not defined; the readings\n    are trial 10, the first point the code computes, and trial 20, the first point inside its plotted\n    range (20 to 300). The SEM at each point is shown.\n- id: fig2i-odi-laser-offset-fast\n  statement: >-\n    Suppressing the larger offset responses evoked by the 0.01 ms ramp lowers the ODI at the end of the\n    session, by 0.25 on average.\n  source: Results, Larger offset responses correlate with better detection of sound termination, paragraph 3; Figure 2i\n  quote: >-\n    Minimizing high amplitude offset responses in AAF significantly decreased the performance to detect\n    sound termination\n  statistics:\n  - test: 1 sample Wilcoxon test\n    p: 0.0095\n    n: 28 sessions, 6 animals\n  expected:\n    quantity: mean ODI difference, laser-off minus laser-on, 0.01 ms ramp\n    value: 0.25\n    tolerance: 0.09\n    unit: ODI\n  criterion: >-\n    As fig1h-odi-laser-offset, for the 0.01 ms ramp (code, fastRamp and fastRampLaser), with the same\n    readings for infinite ODI values. Tolerance is the paper's SEM. Reproduced when the 1 sample Wilcoxon\n    test gives p < 0.05 with laser-off higher and the mean is within tolerance; partially reproduced\n    when only the test holds.\n- id: fig2m-odi-laser-control-fast\n  statement: >-\n    In wild-type mice the laser does not change the ODI for the 0.01 ms ramp (mean difference -0.04, SEM\n    0.09).\n  source: Results, Larger offset responses correlate with better detection of sound termination, paragraph 3; Figure 2m\n  quote: >-\n    The laser alone had no effect, neither at the neural ( Figure 2k ) nor at the behavior level\n  statistics:\n  - test: 1 sample Wilcoxon test\n    p: 0.41\n    n: 14 sessions, 3 animals\n  criterion: >-\n    A claim of absence, judged on the paper's test alone, computed as in fig2i-odi-laser-offset-fast.\n    Reproduced when the 1 sample Wilcoxon test gives p of 0.05 or more, not reproduced below. The mean\n    and SEM are given either way beside -0.04 and 0.09.\n- id: fig2r-odi-laser-sustained-fast\n  statement: >-\n    Laser suppression of AAF during the tone does not change the ODI for the 0.01 ms ramp (mean\n    difference 0.06, SEM 0.14).\n  source: >-\n    Results, Larger offset responses correlate with better detection of sound termination, paragraph 3;\n    Figure 2r (the Results cite it as 2q)\n  quote: >-\n    The laser presentation during the ongoing sound did not result in any significant change in the\n    animals’ performance ( Figure 2p, q\n  statistics:\n  - test: 1 sample Wilcoxon test\n    p: 0.74\n    n: 20 sessions, 4 animals\n  criterion: >-\n    A claim of absence, judged on the paper's test alone, computed as in fig2i-odi-laser-offset-fast.\n    Reproduced when the 1 sample Wilcoxon test gives p of 0.05 or more, not reproduced below. The mean\n    and SEM are given either way beside 0.06 and 0.14.\n- id: fig3b-decoding-above-shuffled\n  statement: >-\n    The mouse's action (hit or miss) can be decoded from single-trial AAF offset responses better than\n    from data with shuffled labels.\n  source: Figure 3b; Discussion, paragraph 2\n  quote: >-\n    Classification accuracy based on offset responses (mean ± SEM) for real and shuffled data ... We also\n    used logistic regression to show that AAF activity during a single trial could be predictive of the\n    animal’s performance\n  criterion: >-\n    Decoder and sessions as in fig3c-offset-late-decode-better, on the offset response, with trial labels\n    shuffled 10 times. The paper prints no test for this panel. Reproduced when, over the kept sessions,\n    accuracy is higher for real than for shuffled labels by the paired Wilcoxon test (Statistical\n    analysis) at p < 0.05.\n- id: fig3c-offset-late-decode-better\n  statement: >-\n    Offset and late responses of AAF neurons predict hit or miss better than spontaneous or sustained\n    activity (accuracy 59.8% spontaneous, 63.1% onset, 60.8% sustained, 66.4% offset, 76.7% late).\n  source: Results, The activity of AAF neurons in a sound termination detection task can be predictive of the animal's performance; Figure 3c\n  quote: >-\n    offset and late responses allowed for significantly better action decoding than spontaneous or\n    sustained responses ... Spont.: 59.8% ± 1.4%, Onset: 63.1% ± 1.5%, Sustained: 60.8% ± 1.5%, Offset:\n    66.4% ± 1.5%, Late: 76.7% ± 1.2%\n  statistics:\n  - about: spontaneous against offset\n    test: Friedman test with multiple comparisons\n    p: 0.027\n    n: 48 sessions, 12 animals\n  - about: offset against sustained\n    test: Friedman test with multiple comparisons\n    p: 0.037\n    n: 48 sessions, 12 animals\n  - about: spontaneous against late\n    test: Friedman test with multiple comparisons\n    p: 0.0001\n    p_relation: \"<\"\n    n: 48 sessions, 12 animals\n  expected:\n  - quantity: accuracy, spontaneous\n    value: 59.8\n    tolerance: 1.4\n    unit: percent\n  - quantity: accuracy, onset\n    value: 63.1\n    tolerance: 1.5\n    unit: percent\n  - quantity: accuracy, sustained\n    value: 60.8\n    tolerance: 1.5\n    unit: percent\n  - quantity: accuracy, offset\n    value: 66.4\n    tolerance: 1.5\n    unit: percent\n  - quantity: accuracy, late\n    value: 76.7\n    tolerance: 1.2\n    unit: percent\n  criterion: >-\n    Fast-ramp sessions, equal numbers of hits and misses (Results). Logistic regression per session and\n    window, scikit-learn, lbfgs, L2, eightfold cross-validation, each neuron z-scored, C from 0.0001 to\n    10,000 (nine log-spaced values, code) chosen by best cross-validated accuracy, mean of 10 repetitions\n    (Methods, Decoding population activity). Windows are 50 to 100 ms before onset, 0 to 50 ms from\n    onset, 500 to 450 ms before offset, 0 to 50 ms from offset, and 500 to 550 ms after offset. Sessions\n    are kept when accuracy on the late response differs from shuffled (59 to 48 sessions). Friedman test\n    over the five windows with Dunn's comparisons (Statistical analysis). Tolerances are the paper's\n    SEMs. Reproduced when offset and late each exceed spontaneous and sustained at p < 0.05 and all five\n    means are within tolerance; partially reproduced when the four comparisons hold and a mean does not,\n    or when at least two of the four hold. Three details are open. What is repeated 10 times: the Methods\n    say trial subsampling, while the code reshuffles trial order over all the trials given; both are\n    readings. The session test: the code has a rank-sum test of the 10 real against 10 shuffled\n    accuracies at 0.05 with real higher, commented out in the deposited version; it is the only one the\n    sources offer. How C is chosen: the Methods say on the validation data, and the code uses the same\n    folds that give the accuracy, which is followed.\n- id: fig3c-offset-onset-similar\n  statement: Decoding accuracy does not differ between the offset and the onset window.\n  source: Results, The activity of AAF neurons in a sound termination detection task can be predictive of the animal's performance; Figure 3c\n  quote: >-\n    the classifier accuracy was not significantly different between the offset and onset windows\n  criterion: >-\n    A claim of absence, judged on the paper's test, the Friedman test over the five windows with Dunn's\n    multiple comparisons at 0.05, on the accuracies of fig3c-offset-late-decode-better. Reproduced when\n    offset against onset has p of 0.05 or more, not reproduced below. The difference is given either way.\n  depends_on:\n  - fig3c-offset-late-decode-better\n- id: fig4s1-nine-clusters\n  statement: >-\n    The Davies-Bouldin index of the k-means clustering of MGB and AAF responses is lowest for five and\n    nine clusters.\n  source: Figure 4 figure supplement 1; Results, AAF is highly specialized for processing information on sound termination, paragraph 2\n  quote: The minimum value is reached for five and nine clusters.\n  criterion: >-\n    K-means on the averaged PSTHs of the 779 MGB and 346 AAF units pooled, 25 to 75 ms from onset of the\n    50 ms tones, 5 ms bins (Results), scored by the Davies-Bouldin index per number of clusters.\n    Reproduced when the two lowest values are at five and nine; partially reproduced when one of them is\n    among the two lowest. The range of cluster numbers is not given in the text; the smallest that can\n    test the claim, 2 to 10, is used and stated as an assumption. The scaling of the PSTHs is open; the\n    readings are the spontaneous rate subtracted and divided by the maximum (as the code does for the\n    PSTHs of Figure 5, and as the \"Normalized spike count\" axis of its Figure 4 suggests), and unscaled\n    PSTHs. Distance and number of starts are not given; squared Euclidean distance, MATLAB's default, and\n    many starts are the standard choice.\n- id: fig4b-onset-offset-aaf-mgb\n  statement: >-\n    Onset-offset cells make up 83.2% of AAF units but 33.0% of MGB units.\n  source: Results, AAF is highly specialized for processing information on sound termination, paragraph 2; Figure 4b\n  quote: >-\n    In AAF, most cells were onset–offset responsive (83.2%) ... The overrepresentation of onset–offset\n    responses in AAF compared to the preceding nucleus of the auditory pathway indicates that AAF is\n    highly specialized in processing information on sound termination\n  expected:\n  - quantity: onset-offset share of AAF units\n    value: 83.2\n    tolerance: 8.3\n    unit: percent\n  - quantity: onset-offset share of MGB units\n    value: 33.0\n    tolerance: 3.3\n    unit: percent\n  criterion: >-\n    Nine clusters from k-means on the pooled units (n = 346 AAF, 779 MGB), 25 to 75 ms, 5 ms bins\n    (Results); clusters D to G are merged as onset-offset. The assignment of clusters to classes was made\n    by eye. The code fixes it for the authors' own indexes, onset-offset being 1, 3, 6 and 8, onset-only 7,\n    late-onset 5, sustained 4 and suppressed 2 and 9. Two readings are judged, the authors' cluster\n    indexes, and a new k-means run with the scalings of fig4s1-nine-clusters and classes assigned from\n    each cluster's mean PSTH as in Figure 4a. The first is the paper's own result and the better\n    supported. Reproduced when both shares are within tolerance; partially reproduced when AAF has the\n    larger share but a value is out of tolerance.\n- id: fig4b-other-classes\n  statement: >-\n    The other response classes are, in MGB, onset-only 40.1%, late-onset 10.2%, sustained 4.4% and\n    suppressed 12.3%, and in AAF, onset-only 3.2%, late-onset 6.1%, sustained 7.5% and no suppressed cells.\n  source: Results, AAF is highly specialized for processing information on sound termination, paragraph 2; Figure 4b\n  quote: >-\n    Suppressed responses were found in 12.3%, late-onset responses in 10.2%, and sustained in 4.4% of\n    cells ... Other categories were represented in much smaller proportions: onset-only (3.2%), late-onset\n    (6.1%), and sustained (7.5%). In contrast to MGB, no suppressed cells were recorded in AAF.\n  expected:\n  - quantity: onset-only share of MGB units\n    value: 40.1\n    tolerance: 4.0\n    unit: percent\n  - quantity: late-onset share of MGB units\n    value: 10.2\n    tolerance: 1.0\n    unit: percent\n  - quantity: sustained share of MGB units\n    value: 4.4\n    tolerance: 0.44\n    unit: percent\n  - quantity: suppressed share of MGB units\n    value: 12.3\n    tolerance: 1.2\n    unit: percent\n  - quantity: onset-only share of AAF units\n    value: 3.2\n    tolerance: 0.32\n    unit: percent\n  - quantity: late-onset share of AAF units\n    value: 6.1\n    tolerance: 0.61\n    unit: percent\n  - quantity: sustained share of AAF units\n    value: 7.5\n    tolerance: 0.75\n    unit: percent\n  - quantity: number of suppressed AAF units\n    value: 0\n    tolerance: 0\n    unit: cells\n  criterion: >-\n    Clusters, classes and readings as in fig4b-onset-offset-aaf-mgb. Reproduced when all eight values are\n    within tolerance, partially reproduced when at least five are. The suppressed count in AAF has no\n    tolerance because the paper says there were none.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig4s2-anatomical-clusters\n  statement: >-\n    Onset-only and onset-offset cells occupy separate places within the MGB.\n  source: Results, AAF is highly specialized for processing information on sound termination, paragraph 2; Figure 4 figure supplement 2\n  quote: >-\n    Cells with these two temporal response patterns also revealed separate anatomical clusters within MGB\n  criterion: >-\n    The paper shows maps of 4 experiments with a 64-channel electrode (16 x 4 sites) and gives no measure\n    or test, so this is judged by inspection only. Map each onset-only and onset-offset cell to its\n    electrode site per experiment. Reproduced when the two classes lie in visibly separate regions in most\n    of the 4 experiments. No quantitative method is in the paper or its code, and any added is marked as\n    an assumption.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig5e-aaf-projecting-mgb-cells\n  statement: >-\n    Of the MGB cells that project directly to AAF, identified by antidromic stimulation, 82% are\n    onset-offset cells, 9% sustained and 9% onset cells.\n  source: Results, Onset-offset-responsive cells are the main inputs from MGB to AAF; Figure 5d and 5e\n  quote: >-\n    These MGB cells were clustered mainly as onset–offset cells (82%). We also identified some sustained\n    (9%) and onset (9%) cells projecting from MGB to AAF\n  expected:\n  - quantity: onset-offset share of AAF-projecting MGB cells\n    value: 82\n    tolerance: 8.2\n    unit: percent\n  - quantity: sustained share\n    value: 9\n    tolerance: 0.9\n    unit: percent\n  - quantity: onset share\n    value: 9\n    tolerance: 0.9\n    unit: percent\n  criterion: >-\n    MGB cells that fire to the first AAF pulse in at least 50% of the 20 trials, with first-spike latency\n    of 1 to 3 ms and jitter under 0.3 ms (Results). The Figure 5d legend and the code leave the latency\n    limit out, and that is a variant. Clusters with electric artifacts are removed (Methods, Antidromic\n    stimulation); the code requires a waveform trough at sample 50 at least 20 below samples 40 and 60,\n    and values between -150 and 150 in samples 40 to 60, and counts a repeated cell once. Only auditory\n    responsive cells count (legend, d); in the code, the mean PSTH of 5 ms bins in bins 21 to 31 or 61 to\n    71 exceeds the mean of bins 1 to 11 by 2 SD. Classes come from k-means on the 1548 units' responses to\n    200 ms tones (Figure 5 figure supplement 1). Reproduced when the three shares are within tolerance;\n    partially reproduced when onset-offset cells are the majority. The paper does not give the number of\n    cells; it is reported. The window and number of clusters for this k-means are not given; the readings\n    are the authors' classes where they can be read from their own output, and a class assigned from each\n    cell's PSTH against the three patterns of Figure 5d.\n- id: fig6b-mgb-duration\n  statement: >-\n    In MGB onset-offset cells the offset spike rate depends only very weakly on tone duration between 50\n    and 500 ms (Spearman rho 0.05).\n  source: Results, Offset responses increase with sound duration mainly in AAF, paragraph 1; Figure 6b\n  quote: >-\n    The correlation between sound duration and offset spike rate evoked by tones in onset–offset cells was\n    very weak in MGB but much stonger in AAF\n  statistics:\n  - about: duration against offset rate\n    test: Spearman correlation\n    statistic: rho = 0.05\n    p: 0.019\n    n: 307 units, 6 animals\n  - about: 50 against 100 ms\n    test: Dunn's multiple comparisons test\n    p: 0.08\n  - about: 50 against 150 ms\n    test: Dunn's multiple comparisons test\n    p: 1\n  - about: 50 against 250 ms\n    test: Dunn's multiple comparisons test\n    p: 0.032\n  - about: 50 against 350 ms\n    test: Dunn's multiple comparisons test\n    p: 0.7\n  - about: 50 against 500 ms\n    test: Dunn's multiple comparisons test\n    p: 0.91\n  expected:\n    quantity: Spearman rho, MGB tones\n    value: 0.05\n    tolerance: 0.005\n  criterion: >-\n    Onset-offset cells (header, Offset cells); offset rate 6 to 56 ms after termination (Methods, Tone\n    duration responses); Spearman correlation over all cell by duration pairs, one mean rate per cell and\n    duration, as the code does for Figure 6g and 6h. Reproduced when rho is within tolerance; partially\n    reproduced when it is not but is below 0.1 and below the AAF value of fig6e-aaf-duration. The legend's\n    \"across all ISI of 2000 ms\" is ambiguous; the readings are the 2000 ms interval alone, and all six\n    intervals. The first is better supported, by the legends of Figure 6g and 6h, the code, and the printed\n    p-value, which fits 307 x 6 pairs and not 307 x 36. The Dunn comparisons, after a Friedman test over\n    the durations, are reported beside the paper's.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig6e-aaf-duration\n  statement: >-\n    In AAF onset-offset cells the offset spike rate increases with tone duration (Spearman rho 0.25), and\n    is higher after the longest tones than after 50 ms tones.\n  source: Results, Offset responses increase with sound duration mainly in AAF, paragraph 1; Figure 6e\n  quote: >-\n    In AAF, however, differences in tone duration were significantly reflected by increased offset spike\n    rates for the longest sounds\n  statistics:\n  - about: duration against offset rate\n    test: Spearman correlation\n    statistic: rho = 0.25\n    p: 0.0001\n    p_relation: \"<\"\n    n: 285 units, 6 animals\n  - about: 50 against 100 ms\n    test: Dunn's multiple comparisons test\n    p: 0.57\n  - about: 50 against 150 ms\n    test: Dunn's multiple comparisons test\n    p: 0.99\n    p_relation: \">\"\n  - about: 50 against 250 ms\n    test: Dunn's multiple comparisons test\n    p: 0.082\n  - about: 50 against 350 ms\n    test: Dunn's multiple comparisons test\n    p: 0.041\n  - about: 50 against 500 ms\n    test: Dunn's multiple comparisons test\n    p: 0.0001\n    p_relation: \"<\"\n  expected:\n    quantity: Spearman rho, AAF tones\n    value: 0.25\n    tolerance: 0.025\n  criterion: >-\n    As fig6b-mgb-duration, for AAF and 9 kHz tones, with the same two readings of the interval. Reproduced\n    when rho is within tolerance with p < 0.05 and Dunn's test after a Friedman test gives a higher rate at\n    500 ms than at 50 ms at p < 0.05; partially reproduced when the correlation is positive at p < 0.05 but\n    one of the other parts fails.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig6cf-p2t-distributions\n  statement: >-\n    Spike peak-to-trough times are unimodal in the MGB, which lacks fast spiking units, and have two peaks\n    in AAF with the minimum between them at 0.55 ms.\n  source: Results, Offset responses increase with sound duration mainly in AAF, paragraph 3; Figure 6c and 6f\n  quote: >-\n    FS units were defined as having a p2t smaller than the minimum between the two peaks of the p2t\n    distribution (0.55 ms) ... The unimodal distribution of p2t in MGB confirmed the lack of FS in this\n    region\n  expected:\n    quantity: minimum between the two peaks of the AAF distribution\n    value: 0.55\n    tolerance: 0.055\n    unit: ms\n  criterion: >-\n    Histogram of peak-to-trough times of all recorded units of each region, 40 bins (code). The paper names\n    no test of modality; the shapes are read from the histogram. Reproduced when the AAF histogram has two\n    peaks with the minimum within tolerance and the MGB histogram has one peak; partially reproduced when\n    one region matches. Any smoothing used to find peaks is an assumption and is stated.\n- id: fig6g-duration-layers\n  statement: >-\n    The increase of the offset rate with tone duration is present in both L2/3 (rho 0.26) and L4 (rho 0.24)\n    of AAF.\n  source: Results, Offset responses increase with sound duration mainly in AAF, paragraph 2; Figure 6g\n  quote: >-\n    A significant correlation was present both in L2/3 and L4, suggesting that the increase in offset\n    response amplitude with sound duration is not unique to one layer\n  statistics:\n  - about: L2/3\n    test: Spearman correlation\n    statistic: rho = 0.26\n    p: 0.0001\n    p_relation: \"<\"\n    n: 87 units\n  - about: L4\n    test: Spearman correlation\n    statistic: rho = 0.24\n    p: 0.0001\n    p_relation: \"<\"\n    n: 198 units\n  expected:\n  - quantity: Spearman rho, L2/3\n    value: 0.26\n    tolerance: 0.026\n  - quantity: Spearman rho, L4\n    value: 0.24\n    tolerance: 0.024\n  criterion: >-\n    AAF onset-offset cells, offset rate 6 to 56 ms after 9 kHz tones, 2000 ms interval, Spearman over cell\n    by duration pairs per layer (legend; code). Reproduced when both correlations have p < 0.05 and are\n    within tolerance; partially reproduced when both are positive at p < 0.05. The layer border is given in\n    two ways, 300 um in the text and 350 um in the code, and both are readings, with every deeper cell\n    counted as L4 (header, Layers). The one that gives 87 and 198 cells is the one the paper used.\n  depends_on:\n  - fig6e-aaf-duration\n- id: fig6h-duration-fs-rs\n  statement: >-\n    The increase of the offset rate with tone duration is present in both fast spiking (rho 0.29) and\n    regular spiking (rho 0.24) AAF neurons.\n  source: Results, Offset responses increase with sound duration mainly in AAF, paragraph 3; Figure 6h\n  quote: >-\n    We found a significant correlation between offset spike rate and sound duration in FS and RS neurons\n  statistics:\n  - about: FS\n    test: Spearman correlation\n    statistic: rho = 0.29\n    p: 0.0001\n    n: 28 units\n  - about: RS\n    test: Spearman correlation\n    statistic: rho = 0.24\n    p: 0.0001\n    p_relation: \"<\"\n    n: 257 units\n  expected:\n  - quantity: Spearman rho, FS\n    value: 0.29\n    tolerance: 0.029\n  - quantity: Spearman rho, RS\n    value: 0.24\n    tolerance: 0.024\n  criterion: >-\n    As fig6g-duration-layers, with cells split at a peak-to-trough time of 0.55 ms (Results; code) in place\n    of layers. Reproduced when both correlations have p < 0.05 and are within tolerance; partially\n    reproduced when both are positive at p < 0.05.\n  depends_on:\n  - fig6e-aaf-duration\n- id: fig7c-mgb-tone-offset\n  statement: >-\n    In MGB onset-offset cells a 500 ms tone evokes an offset response above the spontaneous rate and above\n    the response to white noise.\n  source: Results, Offset responses to WN stimulation are present in AAF but not in MGB, paragraph 1; Figure 7c\n  quote: >-\n    In MGB, 500 ms WN evoked no offset responses above spontaneous activity, unlike PT of the same length\n  statistics:\n  - about: tone against spontaneous rate\n    test: Friedman test with multiple comparisons\n    p: 0.0079\n    n: 307 units\n  - about: tone against white noise\n    test: Friedman test with multiple comparisons\n    p: 0.0037\n    n: 307 units\n  criterion: >-\n    Per onset-offset cell, the spontaneous rate and the offset rates 6 to 56 ms after 500 ms tone and white\n    noise (Methods, Spectral complexity), at the 2000 ms interval (code). Friedman test over the three with\n    Dunn's comparisons (legend; Statistical analysis). Reproduced when tone exceeds spontaneous and tone\n    exceeds white noise, each at p < 0.05; partially reproduced when one does. The window of the spontaneous\n    rate is given only for the tuning recordings (150 to 50 ms before onset, Methods, Tuning receptive\n    fields) and is used here.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig7c-mgb-no-noise-offset\n  statement: In MGB a 500 ms white noise burst evokes no offset response above spontaneous activity.\n  source: Results, Offset responses to WN stimulation are present in AAF but not in MGB, paragraph 1; Figure 7c\n  quote: >-\n    In MGB, 500 ms WN evoked no offset responses above spontaneous activity\n  statistics:\n  - test: Friedman test with multiple comparisons\n    p: 0.99\n    p_relation: \">\"\n    n: 307 units\n  criterion: >-\n    A claim of absence, judged on the paper's test, the white noise against spontaneous comparison of the\n    Friedman test with Dunn's comparisons in fig7c-mgb-tone-offset. Reproduced when p is 0.05 or more, not\n    reproduced when white noise is higher at p < 0.05. A rate below spontaneous at p < 0.05 is still no\n    offset response above it, and is noted. The mean difference is given either way.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig7d-aaf-tone-noise-offset\n  statement: >-\n    In AAF onset-offset cells both 500 ms tones and white noise evoke offset responses above spontaneous\n    activity, and the two differ.\n  source: Results, Offset responses to WN stimulation are present in AAF but not in MGB, paragraph 1; Figure 7d\n  quote: In AAF, however, both PT and WN did evoke offset responses\n  statistics:\n  - about: tone against spontaneous rate\n    test: Friedman test with multiple comparisons\n    p: 0.0001\n    p_relation: \"<\"\n    n: 285 units\n  - about: white noise against spontaneous rate\n    test: Friedman test with multiple comparisons\n    p: 0.0001\n    p_relation: \"<\"\n    n: 285 units\n  - about: tone against white noise\n    test: Friedman test with multiple comparisons\n    p: 0.0001\n    p_relation: \"<\"\n    n: 285 units\n  criterion: >-\n    Measures and test as in fig7c-mgb-tone-offset, for AAF. Reproduced when tone and white noise each exceed\n    spontaneous and differ from each other, all at p < 0.05; partially reproduced when white noise exceeds\n    spontaneous but another comparison fails; not reproduced when white noise does not exceed spontaneous.\n    The text does not state which of tone and white noise is larger; the direction is reported.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig7e-noise-sustained-l4\n  statement: >-\n    During white noise, sustained activity of AAF cells is higher in L4 than in L2/3.\n  source: Results, Offset responses to WN stimulation are present in AAF but not in MGB, paragraph 2; Figure 7e\n  quote: responses to WN were significantly more sustained in L4 than in L2/3\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.0003\n    n: 87 L2/3 and 198 L4 units\n  criterion: >-\n    Response 100 to 500 ms after onset of the 500 ms white noise per onset-offset cell (Results; legend),\n    L4 against L2/3, Mann-Whitney test. Reproduced when L4 is higher at p < 0.05. Layer border readings as\n    in fig6g-duration-layers. The measure is open between the text, which gives only the window, and the\n    code, which averages the PSTH normalized to each cell's maximum (5 ms bins 60 to 140); the readings are\n    the normalized response and the spike rate. The code's is the better supported, as it draws the panel.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig7f-noise-offset-layers\n  statement: Offset responses to white noise do not differ between L2/3 and L4 of AAF.\n  source: Results, Offset responses to WN stimulation are present in AAF but not in MGB, paragraph 2; Figure 7f\n  quote: despite having similar offset responses in both layers\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.3\n    n: 87 L2/3 and 198 L4 units\n  criterion: >-\n    A claim of absence, judged on the paper's Mann-Whitney test at 0.05, L2/3 against L4. Reproduced when p\n    is 0.05 or more, not reproduced below; the difference is given either way. The code draws the panel from\n    the normalized PSTH 0 to 50 ms after termination (bins 140 to 150), and the Methods give the spike rate\n    6 to 56 ms after it. The Methods come first; the code's measure is the variant. The layer border is as in\n    fig6g-duration-layers, and the one that gives 87 and 198 cells is used.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig7s1-fs-larger-faster-tone\n  statement: >-\n    After tone termination, offset responses of AAF fast spiking neurons are larger and faster than those of\n    regular spiking neurons.\n  source: Results, Offset responses to WN stimulation are present in AAF but not in MGB, paragraph 2; Figure 7 figure supplement 1b and 1c\n  quote: >-\n    offset responses were more prominent and faster in FS than RS neurons following PT termination\n  statistics:\n  - about: offset spike rate\n    test: Mann-Whitney test\n    p: 0.0001\n    p_relation: \"<\"\n  - about: offset latency\n    test: Mann-Whitney test\n    p: 0.0006\n  criterion: >-\n    FS against RS onset-offset cells of AAF (split at 0.55 ms) after 500 ms tones, Mann-Whitney test, for the\n    offset rate 6 to 56 ms after termination (Methods, Spectral complexity) and the offset latency.\n    Reproduced when FS has the higher rate and the shorter latency, each at p < 0.05; partially reproduced\n    when one does. Latency is defined only for the tuning recordings, as the time of the maximum of the PSTH\n    in 5 ms bins smoothed with a 9-point Hann kernel (Methods, Tuning receptive fields), and is taken from\n    there. The interval is open; the readings are 2000 ms, as in the code for the rest of Figure 7, and\n    500 to 2000 ms, as in the legend's panel a.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig7s1-fs-rs-similar-noise\n  statement: >-\n    After white noise termination, offset spike rate and latency do not differ between fast and regular\n    spiking AAF neurons.\n  source: Results, Offset responses to WN stimulation are present in AAF but not in MGB, paragraph 2; Figure 7 figure supplement 1b and 1c\n  quote: >-\n    there was not a significant difference in spike rate and latency between FS and RS neurons following WN\n    termination\n  criterion: >-\n    A claim of absence, judged on the paper's Mann-Whitney test at 0.05 with the measures of\n    fig7s1-fs-larger-faster-tone, for 500 ms white noise. No p-value is printed. Reproduced when neither\n    rate nor latency differs at p < 0.05; partially reproduced when one does; not reproduced when both do.\n    The differences are given either way.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig7i-offset-onset-ratio\n  statement: >-\n    With white noise, the ratio of offset to onset response is smaller in fast spiking than in regular\n    spiking AAF neurons.\n  source: Results, Offset responses to WN stimulation are present in AAF but not in MGB, paragraph 2; Figure 7i\n  quote: >-\n    the ratio for FS neurons was significantly smaller than the ratio for RS neurons with WN stimulation\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.02\n    n: 28 FS and 246 RS units\n  criterion: >-\n    Per onset-offset cell, offset rate over onset rate for 500 ms white noise at the 2000 ms interval, with\n    infinite ratios dropped (code; undefined ratios cannot enter the test). Offset window 6 to 56 ms after\n    termination (Methods, Spectral complexity); onset window 6 to 56 ms after onset (Methods, Tuning receptive\n    fields; the code's README says 50 ms after onset). FS against RS, Mann-Whitney test. Reproduced when FS is\n    smaller at p < 0.05. The same comparison for tones is reported.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig7j-rate-before-offset\n  statement: >-\n    In the 50 ms before sound termination, AAF neurons of both types fire more during white noise than during\n    tones.\n  source: Results, Offset responses to WN stimulation are present in AAF but not in MGB, paragraph 3; Figure 7j\n  quote: >-\n    Comparing the firing rate of FS and RS cells in AAF 50 ms before the sound termination revealed that they\n    were significantly stronger for WN than PT stimulation\n  statistics:\n  - about: RS\n    test: Wilcoxon test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 257 units\n  - about: FS\n    test: Wilcoxon test\n    p: 0.0013\n    n: 28 units\n  criterion: >-\n    Spike rate 450 to 500 ms after onset of the 500 ms sounds at the 2000 ms interval (legend; code), white\n    noise against tone per onset-offset cell, paired Wilcoxon test, for FS and RS cells split at 0.55 ms.\n    Reproduced when white noise is higher at p < 0.05 in both types, partially reproduced when in one.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig7-noise-rebound\n  statement: >-\n    White noise evokes in AAF a sharp onset response, a suppression, a rebound at around 200 ms, a second\n    suppression and another rebound.\n  source: Results, Offset responses to WN stimulation are present in AAF but not in MGB, paragraph 3; Figure 7b\n  quote: >-\n    WN gave rise to sharp onset responses followed by suppression, and then an activity rebound at around 200\n    ms followed by a second suppression phase and another rebound\n  expected:\n    quantity: time of the first rebound peak after onset\n    value: 200\n    tolerance: 20\n    unit: ms\n  criterion: >-\n    Population mean PSTH of AAF onset-offset cells to 500 ms white noise, 5 ms bins (legend, 7b). The paper\n    describes the shape and gives no measure or test. Reproduced when, after the onset peak and before 500 ms,\n    the PSTH falls, has a local peak within tolerance, falls again and rises to another local peak; partially\n    reproduced when only the first rebound is found. The PSTH scaling is open; the readings are normalized to\n    each cell's maximum (as Figure 7b) and spike rate (as Figure 7g and 7h). Any smoothing is an assumption\n    and is stated.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig7s2-noise-no-duration-increase\n  statement: >-\n    Offset responses to white noise do not increase with sound duration in MGB (rho -0.08) or AAF (rho 0.01).\n  source: Results, Offset responses to WN stimulation are present in AAF but not in MGB, paragraph 3; Figure 7 figure supplement 2c and 2f\n  quote: >-\n    Offset responses evoked by WN were not increasing as a function of sound duration in neither MGB nor AAF\n  statistics:\n  - about: MGB\n    test: Spearman correlation\n    statistic: rho = -0.08\n    p: 0.0001\n    p_relation: \"<\"\n  - about: AAF\n    test: Spearman correlation\n    statistic: rho = 0.01\n    p: 0.0001\n    p_relation: \"<\"\n  expected:\n  - quantity: Spearman rho, MGB white noise\n    value: -0.08\n    tolerance: 0.008\n  - quantity: Spearman rho, AAF white noise\n    value: 0.01\n    tolerance: 0.005\n  criterion: >-\n    Offset rate 6 to 56 ms after white noise of 50 to 500 ms, onset-offset cells, Spearman correlation with\n    duration \"across all ISI\" (legend). Judged on the size of rho, because the paper calls the AAF value no\n    increase while printing p < 0.0001 for it; that p does not fit rho = 0.01 with 285 cells and 36 conditions,\n    and it is recorded as printed. The AAF tolerance is 0.005, the rounding of the printed value, as 10%\n    would be finer than its last digit. Reproduced when both are within tolerance; partially reproduced when\n    neither region has a positive correlation at p < 0.05 but a value is out of tolerance. The readings of\n    \"across all ISI\" are every cell by duration by interval value, and each cell's mean over intervals per\n    duration. The 2000 ms interval alone, as in Figure 6, is shown as a variant.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig8g-mgb-components\n  statement: >-\n    In the MGB population, removing each of the three frequency components of a sound evokes a response above\n    spontaneous activity.\n  source: Results, Offset responses encode more than just silence; Figure 8g\n  quote: >-\n    at the population level, the termination of all three components was significantly encoded in both MGB and\n    AAF activities\n  statistics:\n  - about: spontaneous against 20 kHz removal\n    test: Friedman test with multiple comparisons\n    p: 0.0011\n    n: 275 units, 6 animals\n  - about: spontaneous against 14 kHz removal\n    test: Friedman test with multiple comparisons\n    p: 0.0001\n    p_relation: \"<\"\n    n: 275 units, 6 animals\n  - about: spontaneous against 9 kHz removal\n    test: Friedman test with multiple comparisons\n    p: 0.0001\n    p_relation: \"<\"\n    n: 275 units, 6 animals\n  criterion: >-\n    Onset-offset cells (code); rates 306 to 356, 406 to 456 and 506 to 556 ms after onset (Methods, Offset\n    detection in ongoing sound) and the spontaneous rate (window as in fig7c-mgb-tone-offset). Friedman test\n    over the four with Dunn's comparisons (legend; Statistical analysis). Reproduced when all three exceed\n    spontaneous at p < 0.05; partially reproduced when one or two do.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig8h-aaf-components\n  statement: >-\n    In the AAF population, removing each of the three frequency components of a sound evokes a response above\n    spontaneous activity.\n  source: Results, Offset responses encode more than just silence; Figure 8h\n  quote: >-\n    at the population level, the termination of all three components was significantly encoded in both MGB and\n    AAF activities\n  statistics:\n  - test: Friedman test with multiple comparisons\n    p: 0.0001\n    p_relation: \"<\"\n    n: 284 units, 6 animals\n  criterion: >-\n    As fig8g-mgb-components, for AAF. Reproduced when all three exceed spontaneous at p < 0.05; partially\n    reproduced when one or two do. The legend prints one p-value without saying which comparisons it covers.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig8gh-component-order\n  statement: >-\n    Removing the first component (20 kHz) evokes the smallest offset response; the largest follows removal of\n    the last component (9 kHz) in MGB and of the second (14 kHz) in AAF.\n  source: Results, Offset responses encode more than just silence; Figure 8g and 8h\n  quote: >-\n    removing the first frequency component (20 kHz) evoked the most negligible offset response ... Removal of\n    the last component (9 kHz), followed by silence, evoked the highest offset response within MGB neurons. In\n    contrast, the highest offset response was present in AAF after the removal of the second component (14 kHz).\n  criterion: >-\n    Mean rate over cells for each component removal, measured as in fig8g-mgb-components. The paper gives no\n    test between components, so the order of the means is judged. Reproduced when 20 kHz has the lowest mean in\n    both regions, 9 kHz the highest in MGB and 14 kHz the highest in AAF; partially reproduced when two or\n    three of these four orderings hold. Dunn's comparisons between components are shown.\n  depends_on:\n  - fig8g-mgb-components\n  - fig8h-aaf-components\n- id: fig8-single-neuron-components\n  statement: >-\n    Single MGB neurons usually encode the removal of one or two components, while most AAF neurons encode the\n    removal of all three.\n  source: Results, Offset responses encode more than just silence; Figure 8a to 8f\n  quote: >-\n    A single MGB neuron usually encoded the removal of one or two frequency components. In contrast, most AAF\n    neurons encoded the removal of all frequency components.\n  criterion: >-\n    Per onset-offset cell, the number of components whose removal evokes a response in the windows of\n    fig8g-mgb-components. Reproduced when more than half of the AAF cells respond to all three and, in MGB, cells\n    responding to one or two outnumber those responding to three; partially reproduced when one holds. Neither\n    the paper nor its code says when a single cell encodes a removal. The one single-cell rule the sources\n    offer is that of the code for Figure 5, a response above the spontaneous mean plus 2 SD. It is borrowed as\n    an assumption, with the SD taken either over the bins of the spontaneous window or over trials, and the\n    outcome rests on it.\n  depends_on:\n  - fig4b-onset-offset-aaf-mgb\n- id: fig8s1-offset-tuning-width\n  statement: >-\n    Offset tuning at 60 dB SPL is narrow in MGB neurons and wide in AAF neurons.\n  source: Results, Offset responses increase with sound duration mainly in AAF, paragraph 1; Figure 8 figure supplement 1d\n  quote: >-\n    because of narrow offset tuning of MGB neurons); for AAF, a fixed PT of 9 kHz was used (as most of the\n    widely tuned cells were responding to this frequency)\n  criterion: >-\n    Bandwidth at 60 dB SPL of the offset tuning receptive field, from 50 ms tones of 4 to 48.5 kHz, rate 56 to\n    106 ms after onset, smoothed with a 4 x 4 median filter and thresholded at 0.2 of the peak (Methods, Tuning\n    receptive fields), MGB against AAF neurons by the Mann-Whitney test, which the Statistical analysis section\n    names for comparing the two regions. Reproduced when AAF is wider at p < 0.05. The legend marks\n    significance only by stars whose comparison the text does not say. The cells are open; the readings are all\n    units and the onset-offset cells. How disjoint bands are counted is open; the readings are the full span\n    and the summed width above threshold.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/solyga-2021.yaml paper/10.7554-elife.72240.txt; grep -n "—" claims/solyga-2021.yaml; grep -niw "rather" claims/solyga-2021.yaml; python - <<'E'
import yaml
c=yaml.safe_load(open('claims/solyga-2021.yaml'))['claims'];ids=[x['id'] for x in c]
print(len(ids),len(set(ids)),[k+':'+str(sum(k in x for x in c)) for k in('quote','statistics','criterion','expected')],[x['id'] for x in c if 'criterion' not in x],[d for x in c for d in x.get('depends_on',[]) if d not in ids])
from scipy.stats import t
for r,n in((.05,1842),(.0549,1842),(.05,11052),(.01,10260)):
  print(r,n,2*t.sf(r*((n-2)/(1-r*r))**.5,n-2))
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

All 52 quotes check out. Three fixes remain: one quote contains the banned word, one claim has no criterion, and the reaction-time criterion assumes a mouse group the legend doesn't name.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/solyga-2021.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""transient offset responses cluster within AAF rather than A1 ... and are
    absent""","""transient offset responses cluster within AAF ... and are
    absent""")
r("""    preceding offset responses ... even when the interval was as short as 50 ms
""","""    preceding offset responses ... even when the interval was as short as 50 ms
  criterion: >-
    The onset rate of a tone that follows another sound, against the interval between them. The paper gives
    no test, no measure and no stimulus details for this panel, and there is no code for it. The measures
    nearest to it are the onset window, 6 to 56 ms after onset (Methods, Tuning receptive fields), and the
    paired Wilcoxon test for paired values (Statistical analysis). Reproduced when the onset response is lower
    than without a preceding response at p < 0.05 after a preceding onset response, and not lower after a
    preceding offset response at 50 ms; partially reproduced when one of the two holds. How the two kinds of
    preceding response are told apart is open; the readings are short against long preceding tones at one
    interval, so that the last response before the second tone is an onset or an offset, and cells grouped
    by whether they have an offset response. If neither can be defended on the recordings, the claim is
    blocked as methods_underspecified.
""")
r("""in the 28 PV-ChR2 sessions with the laser at
    sound termination, by a paired Wilcoxon test (legend).""","""by a paired Wilcoxon test (legend).
    The legend does not name the mice; the Results report it with the PV-ChR2 sessions with the laser at
    sound termination (28 sessions, 6 mice), and these are used.""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/solyga-2021.yaml paper/10.7554-elife.72240.txt; grep -niwE "rather" claims/solyga-2021.yaml; grep -n "—" claims/solyga-2021.yaml; grep -c "  criterion:" claims/solyga-2021.yaml; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/solyga-2021.yaml` with 52 claims. It passes `tools/claims_check.py` with 0 problems. Nothing is committed.

**Text read**
- I read the version of record (JATS text from PMC8673837): main text, Methods and all figure-supplement legends. No separate supplement carries results.
- No PDF was stored, so I saw no figures, and values shown only in a figure are not recorded.
- The ODI formula had lost its fraction bar. I restored it from the same XML at NCBI.

**Code read**
- I read the paper's code from Zenodo doi:10.5281/zenodo.5773734, which is separate from the Dryad data file. It has no k-means, no ODI computation, no code for the figure supplements, and no tests except the Figure 6g/h correlations.
- I opened no data file and skipped the notebook, which stores computed outputs. The code's README does describe the dataset's variables, and I read it; the file's header says so.

**Counts**

| | Claims |
|---|---|
| Total | 52 |
| With quotes | 52 |
| With statistics | 28 |
| With expected values | 17 |
| With criteria | 52 |

**Details left open, with the readings named in each criterion**
- **ODI and hit rate:** how infinite ODI values are handled, which tone durations enter the hit rate, and the chance window.
- **Laser effects on firing:** 6 to 56 ms or 0 to 200 ms after termination. The code defines PV+ cells by the laser effect itself, so their activation is true by construction.
- **Reaction times:** which ramp the single p-value belongs to, and mean or median per session.
- **Start of session (2d):** trial 10 or trial 20. The paper gives no test.
- **Decoder:** trial subsampling (Methods) or reshuffled trial order (code). The session-selection test is commented out in the code.
- **Clustering:** PSTH scaling, and the authors' cluster labels or a new k-means run.
- **Duration correlations:** 2000 ms interval only, or all intervals. The printed p-value in 6b fits the first.
- **Layer border:** 300 µm (text) or 350 µm (code).
- **Slow ramp in the 0.71 correlation:** 1 ms (legend) or 10 ms (Results).
- **Other choices:** which cells enter some supplement panels, the latency interval, sustained-activity scaling and bandwidth measure.

**Missing from or inconsistent in the paper**
- **Single-cell encoding (Figure 8):** there is no rule for when one neuron "encodes" a removal. The criterion borrows a 2 SD rule from the Figure 5 code, marked as an assumption.
- **Onset suppression (Figure 2 supplement 2g):** no stimulus details, measure or test are given, so this claim may end up blocked.
- **Offset cell counts:** the Figure 4 shares imply 257 MGB and 288 AAF cells, but Figures 6 and 7 use 307 and 285, and Figure 8 uses 275 and 284.
- **White noise in AAF:** rho = 0.01 is printed with p < 0.0001, which does not fit the sample size. I recorded it as printed.
- **Antidromic cells:** the number of cells behind the 82%, 9% and 9% is not given.
- **Figure 8 supplement 1:** the latency and decay comparisons have no claims, because the text never gives their direction.

## End of run

23 turns, 6 minutes, $2.49 at API prices, result: success.
