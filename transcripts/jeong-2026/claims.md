# jeong-2026 · claims · run 52422336132

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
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
grep -n "^#" docs/protocol.md; ls -la paper claims tools schemas; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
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
[... 333 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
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

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls claims/jeong* ; grep -rl "v9s4mw78c" --include=* . 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.93994.txt",
 "limit": 215,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/jeong-2026.yaml papers/match/dryad-v9s4mw78c.yaml; grep -n -B3 -A12 "v9s4mw78c" targets/dryad.json papers/manifest.yaml | cut -c1-2000; mkdir -p $TMPDIR/s; cd $TMPDIR/s; unzip -qo $OLDPWD/paper/*.docx; python3 -c "
import re;s=open('word/document.xml').read()
print(re.sub(r'<[^>]+>','',re.sub(r'</w:p>','\n',re.sub(r'</w:tc>',' | ',s))))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.93994.txt",
 "offset": 215,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -no "https\?://[^ ,)]*" paper/*.txt | head -40; grep -n -i "github\|code avail\|data avail\|osf\|source code" paper/*.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent**

The text is complete (version of record, with Methods and Supplementary File 1), so claims can be written. Next I'll read the paper's linked code.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q https://github.com/knowblesse/Lobster.git 2>&1 | tail -3; cd Lobster && git log -1 --format='%H %ad' && git ls-files | grep -v -i "apparatus" | grep -E "\.(py|m|md|txt|ipynb|csv|mat|json)$" | xargs -d '\n' wc -c | head -200
```

```
2b74d2c2f8d6574b6a1b75c0feb99af5e18bb678 Wed Dec 31 18:28:14 2025 +0900
48510182 MatlabCode/AllUnitData.mat
    1080 MatlabCode/Archived/JH/FindReponsiveCell.m
    1304 MatlabCode/Archived/JH/FiringRateCalculator.m
    1906 MatlabCode/Archived/JH/RVn1_locationParser.m
     559 MatlabCode/Archived/JH/getHeadDegree.m
    2973 MatlabCode/Archived/JH/locationParser.m
    4992 MatlabCode/Archived/JH/recoverLocData.m
    1644 MatlabCode/AutoencoderTest.m
     554 MatlabCode/BatchScript.m
   10352 MatlabCode/Behavior/BehavDataParser.m
     446 MatlabCode/Behavior/BehaviorScripts.m
    5910 MatlabCode/Behavior/ConcatAllBehaviors.m
    1531 MatlabCode/Behavior/DrawShut3Lob3RepresentativeTrajectoryData.m
    3457 MatlabCode/Behavior/PlotRepresentativeBehaviorData.m
    1798 MatlabCode/Behavior/SessionInfoExtractor.m
     339 MatlabCode/Behavior/getAttackSeconds.m
    1452 MatlabCode/Behavior/getMeanDevPath.m
    2572 MatlabCode/FeatureImportance/ClassifyUnits.m
    5307 MatlabCode/FeatureImportance/DrawStopInN.m
[... 68 more lines not kept]
```

**Agent**

The repository includes derived data (`AllUnitData.mat`, `is6SecAttackData.mat`). I won't open those, only the scripts.

**Agent calls Bash**

```bash
cd $TMPDIR/code/Lobster; cat README.md PythonCode/README.md MatlabCode/Spike/README.md; cat PythonCode/LocationRegression/LocationRegressor/LocationRegressor.py PythonCode/LocationRegression/LocationRegressor/LocationRegressionHelper.py
```

```
# Lobster

## Overview

Analysis scripts and schematics for Lobsterbot project

## Publication

This code accompanies the following paper:

**Population analyses reveal heterogeneous encoding in the medial prefrontal cortex during naturalistic foraging**  
Ji Hoon Jeong & June-Seek Choi  
*eLife*. DOI: https://doi.org/10.7554/eLife.93994.3

## Requirements

- MATLAB
- Autodesk Inventor (for schematics)
- Python
- Arduino IDE
[... 690 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Lobster; cat MatlabCode/ML/AnalyzeFineDistanceData.m
```

```
%% AnalyzeFineDistanceData

basePath = 'D:\Data\Lobster\FineDistanceResult_syncFixed_June';
behavDataPath = 'D:\Data\Lobster\BehaviorData';

filelist = dir(basePath);
sessionPaths = regexp({filelist.name},'^#\S*.mat','match');
sessionPaths = sessionPaths(~cellfun('isempty',sessionPaths));

load("Apparatus.mat");
px2cm = 0.169;
truncatedTimes_s = 10;
neural_data_rate = 20;

%% Load Behavior Data
numSession = numel(sessionPaths);
data_behav = cell(1,numSession);
for session = 1 : numSession
    TANK_name = cell2mat(sessionPaths{session});
    TANK_location = char(strcat(basePath, filesep, TANK_name));
[... 561 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Lobster; cat PythonCode/EventClassification/HierarchicalEventClassifier.py PythonCode/EventClassification/CalculateBalancedAccuracy.py; cat MatlabCode/ML/AnalyzeEventClassifierData.m MatlabCode/ML/generateEventClassifierDataset.m
```

```
"""
HierarchicalEventClassifier
@ 2022 Knowblesse
Using the preprocessed Neural Ensemble dataset with behavior labels, build and test the Bernoulli Naive Bayes Classifier
Along with the accuracy, feature importance is calculated.
Two classification is done.
    1) Is it HE or HW?
    2) Is it data from Avoidance trial or Escape trial?
- Description
    - .mat dataset must have two variable, X and y. (mind the case of the variable name)
    - using the sklearn BernulliNB class, build and test the classifier
    - for the evaluation, 5-fold Cross Validation method is used
"""
import numpy as np
from numpy.random import default_rng
from pathlib import Path
import sklearn
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import balanced_accuracy_score, log_loss
from sklearn.naive_bayes import BernoulliNB
[... 689 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Lobster/MatlabCode; cat FeatureImportance/{ClassifyUnits,FeatureImporatanceMainScript,Scripts,SummarizeSessionData,balanced_accuracy_score,groupUnits,oddRatio,permutation_feature_importance}.m
```

```
%% ClassifyUnits
% Classify units into groups

%% Load All Unit Data
dataset = load('..\AllUnitData.mat');
Unit = dataset.output;

%% Extract zscores
zscoreMatrixHE = zeros(632, 80);
zscoreMatrixHW = zeros(632, 80);
zscoreMatrixHW_A = zeros(632, 80);
zscoreMatrixHW_E = zeros(632, 80);

for cell = 1 : 632
    zscoreMatrixHE(cell,:) = Unit.Zscore{cell}.first_LICK;
    zscoreMatrixHW(cell,:) = Unit.Zscore{cell}.valid_IROF;
    zscoreMatrixHW_A(cell,:) = Unit.Zscore{cell}.valid_IROF_A;
    zscoreMatrixHW_E(cell,:) = Unit.Zscore{cell}.valid_IROF_E;
end

[... 562 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Lobster/MatlabCode; cat Spike/{loadAllUnitData,AlignEvent,SortedPETH_Scripts,drawPeakSortedPETH,LabelSTC,PETH_Scripts}.m; cat Behavior/{BehavDataParser,ConcatAllBehaviors,SessionInfoExtractor,getAttackSeconds,BehaviorScripts}.m
```

```
<persisted-output>
Output too large (39.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/643495c4-aa5e-4cc4-adf9-aba2b54193b5/tool-results/bu95gce7w.txt

Preview (first 2KB):
function output = loadAllUnitData()
%% LoadAllUnitData
% Load all unit data with corresponding behavior data

%% Define table variable for output
output = table('Size',[0, 9],'VariableTypes',["string", "string", "string", "double", "cell", "cell", "cell", "cell", "cell"],...
    'VariableNames', ["Subject", "Session", "Area", "Cell", "Data", "RawSpikeData", "BehavData", "AE", "Zscore"]);
i_output = 1;
basepath = strcat('D:\Data\Lobster\Lobster_Recording-200319-161008\Data');
filelist = dir(basepath);
workingfile = regexp({filelist.name},'^#\S*','match');
workingfile = workingfile(~cellfun('isempty',workingfile));
for f = 1 : numel(workingfile)
    TANK_name = cell2mat(workingfile{f});
    TANK_location = char(strcat(basepath,filesep, TANK_name));
    
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Lobster; cat MatlabCode/FeatureImportance/{DrawStopInN,EventDecoder_AW_timing,review_program}.m MatlabCode/ML/{DistractedDataScript,Batch_generateEventClassifierDataset,Batch_generateEventClassifierDataset_Multiple_Times,Batch_generateWholeSessionUnitdata,compare_other_decoders,HECPredictiveScripts}.m PythonCode/LocationRegression/LocationRegressor/TryOtherDecoders.py; grep -rn -il "pca\|centroid" --include=*.py --include=*.m .
```

```
%% DrawStopInN


%% Constants
px2cm = 0.169;
BasePath_Behavior = 'D:\Data\Lobster\BehaviorData';
BasePath_FDR = 'D:\Data\Lobster\FineDistanceResult_syncFixed_June';
BasePath_Original = 'D:\Data\Lobster\Lobster_Recording-200319-161008\Data';

TIMEWINDOW_LEFT = -2000;
TIMEWINDOW_RIGHT = +2000;
numBin = 80; % 50ms bin

filelist = dir(BasePath_Original);
sessionPaths = regexp({filelist.name},'^#\S*','match');
sessionPaths = sessionPaths(~cellfun('isempty',sessionPaths));
fprintf('%d sessions detected.\n', numel(sessionPaths));

numStopped = zeros(40,1);
OUT = zeros(632, numBin);
[... 577 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Lobster; cat .gitmodules 2>/dev/null; git ls-files | grep -iv apparatus | grep -vE "\.(m|py|mat|md)$" | head -40; grep -rln "analyticValueExtractor\|generateWholeSessionUnitdata\|getTimepointFromParsedData" . ; cat MatlabCode/Spike/{loadAllUnitData,AlignEvent,SortedPETH_Scripts}.m
```

```
.gitignore
ArduinoCode/Lobster_Model/Lobster_Model.ino
LICENSE
./MatlabCode/FeatureImportance/EventDecoder_AW_timing.m
./MatlabCode/ML/generateEventClassifierDataset.m
./MatlabCode/ML/AnalyzeFineDistanceData.m
./MatlabCode/ML/Batch_generateWholeSessionUnitdata.m
./MatlabCode/Spike/README.md
./MatlabCode/Spike/PETH_Scripts.m
./MatlabCode/Spike/FromHE2HW_PETH.m
./MatlabCode/Spike/loadAllUnitData.m
./MatlabCode/Spike/AlignEvent.m
./MatlabCode/Behavior/SessionInfoExtractor.m
./.git/index
function output = loadAllUnitData()
%% LoadAllUnitData
% Load all unit data with corresponding behavior data

%% Define table variable for output
output = table('Size',[0, 9],'VariableTypes',["string", "string", "string", "double", "cell", "cell", "cell", "cell", "cell"],...
[... 423 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Lobster; cat MatlabCode/Behavior/{BehavDataParser,ConcatAllBehaviors,SessionInfoExtractor,getAttackSeconds,BehaviorScripts}.m
```

```
function [ParsedData, Trials, IRs, Licks, Attacks, targetdir ] = BehavDataParser(targetdir)
%% BehavDataParser
% Import Event data from 1) Open Bridge extracted csv files or 2) Tank
% Invalid trial is automatically removed and the remaining is concatenated.
% Thus resulting trial number might differ from the original number.
% Created on 2018 Knowblesse
% Modified on 2021MAY14 Knowblesse
%% Constants
isTrainingSession = false;

%% Select folder
if exist('targetdir','var') <= 0
    global CURRENT_DIR;
    if ~isempty(CURRENT_DIR)
        targetdir = uigetdir(CURRENT_DIR);
    else
        targetdir = uigetdir();
    end
    if targetdir == 0
        error('BehavDataParser : User Cancelled');
[... 518 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Lobster/PythonCode; cat EventClassification/HierarchicalEventClassifier_noace.py | sed -n 20,140p; cat Switching/SwitchingHelper.py; grep -n -i -B3 -A25 "pca\|centroid" Switching/LDAScripts.py | head -330; ls LocationRegression/LocationRegressor; grep -n "FI_rank\|ace" LocationRegression/LocationRegressor/LocationRegressor_FI.py
```

```
# Check package version
if (sklearn.__version__ < '0.23.2'):
    raise Exception("scikit-learn package version must be at least 0.23.2")

rng = default_rng()

# SVC Event Classifier Function
def EventClassifier(matFilePath, numBin, numRepeat=10):
    # Input : matFilePath : Path object

    # Define classification function 
    def fitBNB(X, y, numUnit, numRepeat):
        CV_split = 5

        # Init. array to hold output info
        WholeTestResult = np.zeros([X.shape[0], 3]) # num data x [true, fake, pred]

        # Binarize y
        lb = LabelBinarizer()
        y = lb.fit_transform(y)
[... 566 more lines not kept]
```

**Agent calls WebFetch**

```json
{
 "url": "https://api.github.com/users/knowblesse/repos?per_page=100",
 "prompt": "List every repository name with its description."
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code/Lobster; git log --oneline | wc -l; for f in analyticValueExtractor getTimepointFromParsedData generateWholeSessionUnitdata centroid GeneratePCA Shuttling; do echo "== $f"; git log --all --format='%h %ad' --date=short --name-status -- "*$f*" | head -12; done; git log --all --format='%h %ad %s' --date=short -S"d_between" -- | head; git log --all --format='%h %ad %s' --date=short -S"getZonePCA" -- | head -5; git log --all --name-only --format= | sort -u | grep -v -i apparatus | grep -E "\.(m|py)$" | head -300 | tr '\n' ' '
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,glob
d=yaml.safe_load(open('claims/arbabi-2023.yaml')); print({k:(v if k!='claims' else len(v)) for k,v in d.items()})
E
head -90 claims/arbabi-2023.yaml; ls claims/*.yaml | wc -l; grep -L "^dataset:" claims/*.yaml | wc -l
```

```
568
== analyticValueExtractor
aae953e 2022-08-08

D	MatlabCode/Behavior/analyticValueExtractor.m
272597c 2020-12-27

M	MatlabCode/Behavior/analyticValueExtractor.m
720322b 2020-12-17

A	MatlabCode/Behavior/analyticValueExtractor.m
== getTimepointFromParsedData
aae953e 2022-08-08

D	MatlabCode/Spike/getTimepointFromParsedData.m
32635b3 2022-08-01

M	MatlabCode/Spike/getTimepointFromParsedData.m
5ae3ddc 2022-07-29

[... 36 more lines not kept]
```

```
{'schema_version': 2, 'paper': 'doi:10.1016/j.isci.2023.107329', 'claims': 30, 'checks': [{'date': datetime.date(2026, 12, 8), 'kind': 'agent', 'model': 'claude-opus-5-5', 'ready': True, 'changes': ['Header. The per-cell IPFX tables are committed under data/processed_ephys/ in the code repository at bb5c0e2; the header said they were not in the repository.', 'fig1-umap-clustering-by-contamination. The gene filter and Seurat settings are in 3-differential-expression-analysis.Rmd (^LOC, ^MT-, ^RP, ^BC, -PS removed; LogNormalize at 1e6; PCs 1 to 20; mouse resolution 0.5); the criterion called the filter open and took it from the plotting code.', 'fig1eh-mean-contamination-scores. Added the Scala SDs (0.14 and 0.14), which the paper prints alongside the Berg and Gouwens SDs that were already expected.', 'fig2a-donor-differences-human. Removed the n under statistics, which came from the code and not the paper; noted in the criterion that the code keeps only donors in pathology_scoring.csv.', 'fig2c-break-in-time and figs2b-seal-resistance. The text reports R without naming the test; removed "Pearson" from the statements and recorded the test as not named, Pearson in the code.', 'fig2f-human-variance-partition. The text puts only age, sex and soma depth under 1%; dropped IBA1 and GFAP from that condition. Added the Methods filter of t-types under 20 cells, which the human code does not apply, with the code as a variant.', 'fig2f-gouwens-variance-partition. Added the Methods filter of t-types under 20 cells.', 'figs5c-scala-ttype. Stated how Scala t-types are aggregated (code) and that the test is commented out in the code.', 'figs5d-gouwens-scala-matched-types. The code uses the median per t-type; the criterion called the summary open. Median followed, mean as a variant.', "fig3c-human-enrichment. The code calls hypeR without a background for these gene sets, so the default is followed; the criterion called it open. Added the code's restriction of Olah genes to those in t
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Lobster; for f in MatlabCode/Behavior/analyticValueExtractor.m MatlabCode/Spike/getTimepointFromParsedData.m MatlabCode/ML/generateWholeSessionUnitdata.m; do echo "=== $f"; git show aae953e^:$f; done; echo ======; cat PythonCode/Switching/LDABatchTesting.py; sed -n 100,150p PythonCode/LocationRegression/LocationRegressor/LocationRegressor_FI.py; tail -60 PythonCode/LocationRegression/LocationRegressor/LocationRegressor_FI.py
```

```
=== MatlabCode/Behavior/analyticValueExtractor.m
function [behaviorResult, ParsedData] = analyticValueExtractor(ParsedData, isSeparateEscape, isKeepOnlyAE)
%% analyticValueExtractor
% Returns Analytic Value(ie. avoid, escape) of each trials based on the
% variable "ParsedData"

%% Constants
MIN_1MIN_TIMEOUT_DURATION = 55; % if an animal does not lick after this seconds from TRON, the trial is considered "Time out"
SEPARATE_3SEC_6SEC_ESCAPE = isSeparateEscape; % separate 3sec escape and 6sec escape
KEEP_ONLY_A_AND_E = isKeepOnlyAE; % keep only avoid and escape trials

%% AnalyticValues
numTrial = size(ParsedData,1);
% Avoid / Escape
behaviorResult = char(zeros(numTrial,1)); % A : Avoid | E : Escape | M : 1min timeout | G : Give up| N : No Lick
% for every trials
for trial = 1 : size(ParsedData,1)
    Trial = ParsedData{trial,1};
    IR = ParsedData{trial,2};
    Lick = ParsedData{trial,3};
[... 460 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Lobster; cat MatlabCode/ML/{AddisAttackIn3SecInfo,saveFrameInfo}.m MatlabCode/BatchScript.m MatlabCode/Behavior/{DrawShut3Lob3RepresentativeTrajectoryData,getMeanDevPath}.m; git log --all --format='%h %ad %s' --date=short -S"dist_within" -- | head;  git log --all --format='%h %ad %s' --date=short -S"allHWTimes_6 = [allHWTimes_6" -- | head -3; grep -rn "0.169\|px2cm =" --include=*.m --include=*.py . | head; cat MatlabCode/Spike/drawPeakSortedPETH.m | head -60
```

```
%% Generate36data
% Script for making 36 attack data

basePath = 'D:\Data\Lobster\BehaviorData';

filelist = dir(basePath);
sessionPaths = regexp({filelist.name},'^#\S*','match');
sessionPaths = sessionPaths(~cellfun('isempty',sessionPaths));
fprintf('%d sessions detected.\n', numel(sessionPaths));

% Session
for session = 1 : numel(sessionPaths)
    load(fullfile(basePath, cell2mat(sessionPaths{session})));
    numTrial = size(ParsedData,1);
    isAttackIn3Sec = zeros(numTrial,1);
    for trial = 1 : numTrial
        if size(ParsedData{trial,4},1) > 1
            warning('multiple attack!');
        end
        attackTime = ParsedData{trial,4}(1) - ParsedData{trial,3}(1);
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Lobster; python3 -c "
from scipy.stats import chi2_contingency as c, pearsonr, t, f, ttest_ind_from_stats as ti
print('type1',c([[143,236],[156,97]],correction=False)[:2],c([[143,236],[156,97]])[:2])
print('type2',c([[75,304],[19,234]],correction=False)[:2],c([[75,304],[19,234]])[:2])
import math
for n in (632,626,620):
  r=.077;T=r*math.sqrt((n-2)/(1-r*r));print(n,2*t.sf(T,n-2))
print(ti(16.61,3.67,40,20.48,2.31,9)); print(.4838/3/((1-.4838)/45))
for a in (366,189,380,147,62): print(a/632)
for x in (5.381,5.328,4.61,4.631,4.544): print(x,2*t.sf(x,39))
print(299/380,94/147, 2.76/1.11,.43/.08)
" ; git show 2e792ed:MatlabCode/Behavior/ConcatAllBehaviors.m | sed -n 1,75p; git show 583149b --stat | head -20; cat MatlabCode/Spike/SpatialTuningCurve.m | sed -n 1,70p
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from scipy.stats import chi2_contingency as c, pearsonr, t, f, ttest_ind_from_stats as ti
ModuleNotFoundError: No module named 'scipy'
%% ConcatAllBehaviors
% Concat all behaviors (HW and Licks) in all sessions

basePath = 'D:\Data\Lobster\BehaviorData';

filelist = dir(basePath);
sessionPaths = regexp({filelist.name},'^#\S*','match');
sessionPaths = sessionPaths(~cellfun('isempty',sessionPaths));
fprintf('%d sessions detected.\n', numel(sessionPaths));

%% Outputs
allHWTimes_6 = []; % all last HW time (valid HW) during 6 sec attack trials
allHWTimes_3 = [];

allLickCounts_6 = []; % total number of licks per trial during 6 sec attack trials
allLickCounts_3 = [];
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Lobster; cat MatlabCode/Behavior/CalculateLatency.m 2>/dev/null; h=$(git log --all --format=%h -1 --diff-filter=D -- MatlabCode/Behavior/CalculateLatency.m); git show $h^:MatlabCode/Behavior/CalculateLatency.m | head -60; h=$(git log --all --format=%h -1 --diff-filter=D -- MatlabCode/Behavior/BehavStats.m); git show $h^:MatlabCode/Behavior/BehavStats.m | head -80; grep -n "Behavior\|shutt" -i MatlabCode/Behavior/PlotRepresentativeBehaviorData.m | head
```

```
ParsedData = BehavDataParser();
latency = 0;
for i = 1 : size(ParsedData,1)
    latency = latency + ParsedData{i,3}(1);
end
latency = latency / size(ParsedData,1)%% Plot Behav Stats
% Plotting behavior related data

%% Load Behavior event data
% for concatenating multiple files
NUM_FILES = 1;
filename_ = {};
ParsedData_ = {};
behaviorResult_ = [];
numIRClusters_ = [];
numLickClusters_ = [];
for f = 1 : NUM_FILES
    [ParsedData, ~, ~, ~, ~, filename] = BehavDataParser();
    behaviorResult = analyticValueExtractor(ParsedData, false, false);
    ParsedData_ = [ParsedData_;ParsedData];
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import math
def chi(a,b,c,d,y=0):
  n=a+b+c+d; return n*(max(0,abs(a*d-b*c)-y*n/2))**2/((a+b)*(c+d)*(a+c)*(b+d))
for nm,v in (('t1',(143,236,156,97)),('t2',(75,304,19,234))): print(nm,chi(*v),chi(*v,1))
# unpaired t from summary
s=math.sqrt((39*3.67**2+8*2.31**2)/47);print((20.48-16.61)/(s*math.sqrt(1/40+1/9)))
print(.4838/3/((1-.4838)/45)); print(2.76/1.11,.43/.08,.91/.92)
print([round(100*a/632,2) for a in (366,189,380,147,62,299,94)],299/380,94/147,143/379,75/379,156/253,19/253)
r=.077
for n in (632,626,619):
  T=r*math.sqrt((n-2)/(1-r*r)); print(n,T,math.erfc(T/math.sqrt(2)))
"
```

```
t1 34.85122511811989 33.89788876095992
t2 18.067384240209694 17.110584828734968
3.017506054484555
14.058504455637351
2.486486486486486 5.375 0.9891304347826086
[57.91, 29.91, 60.13, 23.26, 9.81, 47.31, 14.87] 0.7868421052631579 0.6394557823129252 0.37730870712401055 0.19788918205804748 0.616600790513834 0.07509881422924901
632 1.9384397089119534 0.05256959978736262
626 1.9291869605737382 0.05370765635043166
619 1.9183356822783468 0.05506846072353382
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/gen.py <<'EOF'
import yaml,sys
C=[]
def S(test,p,rel=None,stat=None,about=None,n=None,corr=None):
    d={}
    if about:d['about']=about
    d['test']=test
    if stat:d['statistic']=stat
    d['p']=p
    if rel:d['p_relation']=rel
    if corr:d['corrected']=corr
    if n:d['n']=n
    return d
def E(q,v,t=None,u=None):
    d={'quantity':q,'value':v,'tolerance':round(abs(v)*.1,4) if t is None else t}
    if u:d['unit']=u
    return d
def A(id,statement,source,quote,criterion,stats=None,exp=None,dep=None,inferred=None):
    d={'id':id,'statement':statement,'source':source}
    if quote:d['quote']=quote
    if inferred:d['inferred']=inferred
    if stats:d['statistics']=stats
    if exp:d['expected']=exp
    d['criterion']=criterion
    if dep:d['depends_on']=dep
    C.append(d)

R1='Results, Mix of avoidance and escape behaviors during naturalistic foraging under threat'
R2='Results, Population activity in the mPFC predicts the distance from the Lobsterbot while navigating in the arena'
R3='Results, Removing the Lobsterbot decreases spatial decoding accuracy'
R4='Results, Non-navigational behavior reduces the accuracy of decoded location'
R5='Results, Population analysis reveals a different functional mode in the E-zone'
R6='Results, Hierarchical clustering identifies functionally distinctive sub-populations in the E-zone'
R7='Results, Population activities in the E-zone encode success and failure of avoidance with high accuracy'
R8='Results, Overlapping populations of mPFC neurons adaptively encode spatial information and defensive decision'
L40='40 Lobsterbot recording sessions'

A('fig1s1-withdrawal-times-no-3s-peak',
 'In trials where the attack came at 6 s, head withdrawals did not become more frequent around 3 s, so the rats did not time the attack by a 3 s count.',
 'Figure 1-figure supplement 1; '+R1+', paragraph 5',
 "Despite the use of two distinct attack times (3 s and 6 s), there was no noticeable increase in head withdrawals around the 3 s mark in ‘Attack in 6 s’ trials",
 'Withdrawal time is the valid beam release (header, Events) minus the start of the trial\'s clock, pooled over all trials of all sessions, with trials split into 3 s and 6 s attacks by whether the attack came more than 4.5 s after the first lick (code, getAttackSeconds.m). Start of the clock, open in the text, has two readings, both in the code: (a) the first lick (ConcatAllBehaviors.m at 2e792ed); (b) the first beam break (AnalyzeEventClassifierData.m). Histogram in 0.2 s bins from 0 to 6.2 s (ConcatAllBehaviors.m). The paper judges this by eye and names no test or threshold. The rule used here is a choice the paper does not make: reproduced when, in 6 s trials, none of the four bins between 2.6 and 3.4 s has a count above the mean plus 2 SD of the other bins between 1 and 5 s; not reproduced when one does.')
A('fig1s2-behavior-changes-with-lobsterbot',
 'From the last shuttling session through the three Lobsterbot sessions before surgery, the number of approaches, the number of licks, the lick latency and the licks per trial all changed significantly.',
 R1+', paragraph 6; Figure 1-figure supplement 2A to 2D',
 'Comparing the last shuttling session (Sht3) with all pre-surgery Lobsterbot sessions (Lob1-Lob3) revealed significant changes in approach attempts',
 'For each of the five rats and each of Sht3, Lob1, Lob2 and Lob3, the number of trials, the number of licks, the licks per trial and the lick latency after gate opening (Results; Figure 1-figure supplement 2 legend). A Friedman test over the four sessions for each measure, at p < 0.05 (Methods, Statistical analysis). Reproduced when all four are significant, partially reproduced when two or three are. Open: whether licks per trial and latency are summarised by the mean or the median over trials (both run), and whether the p is exact or from the chi-square approximation (both given; with five rats they differ). Two of the five rats did not approach in Lob2 (Figure 1F legend); how their latency and licks per trial were entered is not stated. The readings are zero licks per trial with the session length as latency, and leaving those values out with the test the missing values allow.',
 [S('Friedman test',.017,stat='χ²(3) = 9.240',about='approach attempts, Sht3 and Lob1 to Lob3',n='5 rats'),
  S('Friedman test',.001,'<','χ²(3) = 12.60','number of licks','5 rats'),
  S('Friedman test',.044,stat='χ²(3) = 7.800',about='lick latency',n='5 rats'),
  S('Friedman test',.001,'<','χ²(3) = 13.08','licks per trial','5 rats')])
A('fig1s2-licks-drop-and-recover',
 'The number of licks and the licks per trial fell in the first Lobsterbot session and were back at the shuttling level by the third.',
 R1+', paragraph 6; Figure 1-figure supplement 2B and 2C',
 'both licks and licks per trial decreased during Lob1 ... and returned to shuttling-phase levels by Lob3',
 "Dunn's multiple comparisons test after the Friedman test of fig1s2-behavior-changes-with-lobsterbot, comparing Lob1 and Lob3 with Sht3 (Results). Reproduced when, for both measures, Lob1 is lower than Sht3 at corrected p < 0.05 and Lob3 against Sht3 is not significant; partially reproduced when this holds for one measure. The number of comparisons corrected for is open: each Lobsterbot session against Sht3 (three), or all pairs (six).",
 [S("Dunn's multiple comparisons test",.021,about='licks, Lob1 against Sht3',n='5 rats'),
  S("Dunn's multiple comparisons test",.043,about='licks per trial, Lob1 against Sht3',n='5 rats'),
  S("Dunn's multiple comparisons test",.999,'>',about='licks and licks per trial, Lob3 against Sht3 (both)',n='5 rats')],
 dep=['fig1s2-behavior-changes-with-lobsterbot'])
A('aw-ew-trial-proportions',
 'Rats licked until the gate closed on 88.96% of shuttling trials, while Lobsterbot trials were a mix of 65.11% avoidance and 34.89% escape withdrawals.',
 R1+', paragraph 7; Figure 1F',
 'where rats typically licked until the gate closed on nearly all trials (88.96%), the Lobsterbot phase featured a mix of AW and EW trials (65.11% and 34.89%, respectively)',
 'A trial is AW when the valid beam release comes before the attack and EW when it comes at or after it (header, Events). A shuttling trial counts as licking to gate closure when the last beam block that began before closure, 6 s after the first lick, ends at or after closure (code, SessionInfoExtractor.m; Methods for the 6 s). The text does not say which sessions or how they are averaged. Readings for the Lobsterbot value: (a) all trials pooled over the 40 recording sessions; (b) the mean of the session rates over those 40; (c) and (d) the same two over all Lobsterbot sessions, those before surgery included. Readings for the shuttling value: pooled or mean of session rates, over the three shuttling sessions before surgery of the five rats, of all eight rats, or over the control recording sessions. Reproduced when, under one reading each, both values are within tolerance; partially reproduced when one is.',
 exp=[E('shuttling trials with licking until gate closure',88.96,u='%'),E('Lobsterbot trials with avoidance withdrawal',65.11,u='%'),E('Lobsterbot trials with escape withdrawal',34.89,u='%')])
A('recorded-units-pl-il',
 'After sorting and exclusion, 632 units from five rats (57 to 198 per rat) were analysed, 379 from the PL and 253 from the IL, with 15.8 units per session on average.',
 R2+', paragraphs 1 and 4',
 '632 units (57~198 units per rat) from the PL (n=379) and the IL (n=253) were selected for ensemble analysis',
 'Counts of units over the 40 Lobsterbot recording sessions, with region taken from the session (the code reads PL or IL from the session name). The exclusions are those of the Methods (Data collection; Apparatus and procedures): units below 0.5 Hz or at exactly 60 Hz, sessions with fewer than 10 units, sessions with fewer than 20 approaches. Reproduced when all expected values are within tolerance. An exact match of the counts is reported, as later claims rest on the same units.',
 exp=[E('units',632),E('PL units',379),E('IL units',253),E('fewest units in a rat',57),E('most units in a rat',198),E('mean units per session',15.8)])
A('fig2b-few-units-spatial',
 'Most single units had no cohesive place field; a few changed their firing with location, with fields that were patchy or very broad.',
 R2+', paragraph 2; Figure 2B',
 'Although most neurons did not show cohesive place fields, a few neurons modulated their firing rates based on the rat’s current location',
 'Spatial firing maps as in the Methods (Spatial decoding data preparation): the normalised 50 ms activity averaged per pixel, then smoothed with a Gaussian of sigma 15 px and filter size 1001 px. The paper judges the maps by eye and gives no measure of a cohesive field, no test and no count, so this is open and no reading of the text fixes it. The maps of the units shown (Units 66 and 125, patchy; Units 26 and 56, broad) are compared with Figure 2B, if the unit numbers can be matched to the recorded units. If no defensible measure can be named, the claim is blocked as methods_underspecified with the maps shown.')
A('fig2d-distance-decoded-above-shuffle',
 "The rat's distance from the centre of the E-zone can be decoded from mPFC ensemble activity, with a mean absolute error of 16.61 cm, lower than that of a regressor trained on shuffled data.",
 R2+', paragraph 4; Figure 2D',
 'Compared to the control regressor trained on a shuffled dataset, the regressor with original data showed significantly lower errors',
 'ANN regressor (header, Regressor) for each of the 40 sessions; the MAE over all held-out time bins, original against shuffled, by a two-tailed paired t-test over sessions. Reproduced when the original error is lower at p < 0.05 and the mean MAE is within tolerance; partially reproduced when only the test holds. The tolerance is the spread the paper prints (a standard deviation, as the printed t(47) = 3.02 of fig2f-control-less-accurate follows from the printed spreads only if they are SDs).',
 [S('paired t-test',.001,'<','t(39) = 10.47',n=L40)],
 [E('mean absolute error, original data',16.61,3.67,'cm')])
A('fig2d-no-pl-il-difference-distance',
 'Distance decoding did not differ between PL and IL ensembles, nor did the advantage over shuffled data depend on the region.',
 R2+', paragraph 4; Figure 2D',
 'we did not observe a difference in decoding accuracy between the PL and IL ensembles, and there were no significant interactions between regressor type (shuffled vs. original) and regions',
 'A claim of absence, judged on the paper\'s test: a mixed-effects model of session MAE with regressor type (within session), region (between sessions) and their interaction, session as the random effect, Geisser-Greenhouse correction (Methods, Statistical analysis; it changes nothing with two levels). Reproduced when region and interaction both have p > 0.05, not reproduced when either is significant. The mean MAE of each region is given either way.',
 [S('mixed-effects model',.996,about='region, PL against IL',n=L40),S('mixed-effects model',.782,about='regressor type by region interaction',n=L40)],
 dep=['fig2d-distance-decoded-above-shuffle'])
A('fig2s1-ann-against-other-decoders',
 'The neural network and a random forest decoded distance with lower error than the other regressors tried on the same data.',
 'Figure 2-figure supplement 1; '+R2+', paragraph 3',
 'the artificial neural network (ANN) and the random forest regressor outperformed the others',
 'Session MAE for the ANN and for the four regressors of the code (TryOtherDecoders.py): linear regression, polynomial regression (called quadratic, coded with degree 3), a support vector regressor and a random forest, all with scikit-learn defaults, the same input, clipping and folds as the ANN. The text does not list the other algorithms or name a test. Reproduced when the mean MAE over sessions of both the ANN and the random forest is below that of each of the other three; partially reproduced when this holds for one of the two. Degree 2, as the name quadratic says, is a second reading. Paired t-tests of the ANN against each are reported, as the Results call its errors "significantly lower".',
 dep=['fig2d-distance-decoded-above-shuffle'])
A('fig2e-outbound-inbound-equal',
 'Within the F-zone, decoding accuracy was the same for outbound trips (nest to E-zone) and inbound trips (E-zone to nest).',
 R2+', paragraph 6; Figure 2E',
 'There was no significant difference in decoding accuracy between outbound vs. inbound trips',
 'A claim of absence, judged on the paper\'s test, a two-tailed paired t-test over 40 sessions of the MAE of F-zone bins on outbound and inbound paths, using the regressor of fig2d-distance-decoded-above-shuffle. The code defines the paths (AnalyzeFineDistanceData.m): outbound from gate opening to the first lick, first trial left out; inbound from the end of the last beam block to the next gate opening, last trial left out; F-zone bins only. Reproduced when p > 0.05, not reproduced when p < 0.05. The mean difference is given. Ending outbound at the first beam break, as the comment in the code says, is a variant.',
 [S('paired t-test',.136,stat='t(39) = 1.52',n=L40)],
 dep=['fig2d-distance-decoded-above-shuffle'])
A('door-closed-decoding',
 'With only the data from when the compartment door was closed, distance was decoded with an error of 12.14 cm, better than with shuffled data and better than with the full dataset.',
 R2+', paragraph 7',
 'Even under these conditions, the regressor decoded distance with a MAE of 12.14 (±3.046) cm ... the regressor’s performance was significantly higher with this subset than with the full dataset',
 'The regressor is trained and tested on the bins outside every trial\'s gate-open period, gate opening to gate closing, the first trial\'s period not removed (code, loadData with doorClosedOnly in LocationRegressionHelper.py). Two two-tailed paired t-tests over 40 sessions. The first, whose comparison the text does not name, is read as original against shuffled on this subset, as in the other decoding tests. The second is subset MAE against the MAE of the full-data regressor over all bins. Reproduced when both are significant in the stated direction and the mean MAE is within tolerance (the printed spread); partially reproduced when one test holds, or both without the value. The full-data regressor scored on door-closed bins only is a variant.',
 [S('paired t-test',.001,'<','t(39) = 12.17','door-closed subset, comparison not named (read as against shuffled)',L40),
  S('paired t-test',.001,'<','t(39) = 9.895','door-closed subset against the full dataset',L40)],
 [E('mean absolute error, door-closed data',12.14,3.046,'cm')],['fig2d-distance-decoded-above-shuffle'])
A('control-decoding-above-shuffle',
 'In the control experiment, where the Lobsterbot was removed after surgery, distance was still decoded better than from shuffled data (20.48 against 22.61 cm; 112 units in nine sessions of three rats).',
 R3+', paragraph 1',
 'the original dataset had significantly lower decoding errors (20.48±2.31 cm) compared to the shuffled dataset (22.61±1.95 cm',
 'The same regressor (header, Regressor) on the nine control sessions; a two-tailed paired t-test over sessions of original against shuffled MAE. Reproduced when the original error is lower at p < 0.05 and both means are within tolerance (the printed spreads); partially reproduced when only the test holds. The unit count is reported. Control sessions have no attack, so beam blocks alone define the E-zone used to stratify the folds.',
 [S('paired t-test',.001,'<','t(8) = 6.20',n='9 control sessions')],
 [E('control mean absolute error, original data',20.48,2.31,'cm'),E('control mean absolute error, shuffled data',22.61,1.95,'cm'),E('control units',112)])
A('fig2f-control-less-accurate',
 'Distance decoding was less accurate in the control experiment without the Lobsterbot than in the Lobsterbot experiment.',
 R3+', paragraph 1; Figure 2F',
 'when the error was compared with that of Lob-Exp, the Ctrl-Exp group showed a higher decoding error',
 'A two-tailed unpaired t-test of session MAE (original data), 9 control against 40 Lobsterbot sessions. Equal variances, as the printed 47 degrees of freedom require. Reproduced when the control error is higher at p < 0.05.',
 [S('unpaired t-test',.004,stat='t(47) = 3.02',n='40 Lobsterbot and 9 control sessions')],
 dep=['fig2d-distance-decoded-above-shuffle','control-decoding-above-shuffle'])
A('travel-distance-equal',
 'Total distance travelled did not differ between the Lobsterbot and control experiments.',
 R3+', paragraph 1',
 'there was no significant difference in total travel distance between the Lob-Exp and Ctrl-Exp groups',
 'A claim of absence, judged on the paper\'s test, a two-tailed unpaired t-test (47 degrees of freedom) over sessions. Travel distance is the summed displacement of the head position between successive 50 ms samples, times 0.169 cm per pixel (code, AnalyzeFineDistanceData.m, Get Moving Distance). Reproduced when p > 0.05. Group means are given.',
 [S('unpaired t-test',.941,stat='t(47) = 0.07',n='40 Lobsterbot and 9 control sessions')])
A('glm-decoding-error',
 "A linear model of decoding error on the Lobsterbot's presence, the number of units and the recording site was significant and explained 48.38% of the variance; error fell with more units and was higher without the Lobsterbot, while the site had no significant effect.",
 R3+', paragraph 2',
 'the presence of the Lobsterbot significantly decreased the overall decoding error, even after accounting for the number of recorded cells',
 'Ordinary least squares over the 49 sessions, error = b0 + b1 units + b2 experiment + b3 site, with experiment coded 0 for Lobsterbot and 1 for control and site coded 0 for PL and 1 for IL (Methods, Statistical analysis). With this coding the printed 2.76 is the extra error in the control sessions. The Methods write MSE for the outcome and the Results decoding error. Readings: (a) session MAE in cm, which the size of the coefficients fits; (b) session mean squared error. Reproduced when, under one reading, the experiment coefficient is positive and the units coefficient negative, both at p < 0.05, the site has p > 0.05, and R2 is within tolerance. Partially reproduced when the signs and significance of experiment and units hold but another part does not. Tolerances for the coefficients are the printed standard errors.',
 [S('generalized linear model, overall F test',.001,'<','F(3,45) = 14.06','whole model','49 sessions'),
  S('generalized linear model, coefficient',.016,stat='b = 2.76, SE = 1.11, t = 2.49',about='presence of the Lobsterbot (0 Lobsterbot, 1 control)',n='49 sessions'),
  S('generalized linear model, coefficient',.001,'<','b = -0.43, SE = 0.08, t = 5.29','number of units','49 sessions'),
  S('generalized linear model, coefficient',.329,stat='b = 0.91, SE = 0.92',about='recording site (0 PL, 1 IL)',n='49 sessions')],
 [E('variance explained',48.38,u='%'),E('coefficient, experiment',2.76,1.11,'cm'),E('coefficient, number of units',-.43,.08,'cm per unit')],
 ['fig2d-distance-decoded-above-shuffle','control-decoding-above-shuffle'])
A('fig3b-error-lowest-in-f-zone',
 'Decoding error differed between zones; it was lowest in the F-zone (13.86 cm) and higher in the N-zone (22.72 cm) and the E-zone (19.98 cm).',
 R4+', paragraph 1; Figure 3A and 3B',
 'Post hoc analysis showed that the MAE in the F-zone (13.86±2.56 cm) was significantly lower than that in the N-zone (22.72±6.38 cm ... and the E-zone (19.98±7.30 cm',
 "Session MAE per zone (header, Zones) from the regressor of fig2d-distance-decoded-above-shuffle. One-way repeated-measures ANOVA over 40 sessions with Geisser-Greenhouse correction, then Sidak's multiple comparisons (Methods, Statistical analysis; Figure 3B legend). Reproduced when the zone effect and both comparisons with the F-zone are significant at p < 0.05, the F-zone is lowest, and the three means are within tolerance (the printed spreads); partially reproduced when the tests hold but a mean does not, or one comparison holds.",
 [S('one-way repeated measures ANOVA',.001,'<','F(1.68, 65.52) = 40.36','effect of zone',L40),
  S("Sidak's multiple comparisons test",.001,'<','t(39) = 10.69','F-zone against N-zone',L40,'Sidak'),
  S("Sidak's multiple comparisons test",.001,'<','t(39) = 6.34','F-zone against E-zone',L40,'Sidak')],
 [E('F-zone mean absolute error',13.86,2.56,'cm'),E('N-zone mean absolute error',22.72,6.38,'cm'),E('E-zone mean absolute error',19.98,7.30,'cm')],
 ['fig2d-distance-decoded-above-shuffle'])
A('fig3b-n-and-e-zones-equal',
 'Decoding error did not differ significantly between the N-zone and the E-zone.',
 R4+', paragraph 1; Figure 3B',
 'there was no significant difference between the N- and E-zones',
 "A claim of absence, judged on the paper's test, the N-zone against E-zone comparison with Sidak's correction over three pairs, from the ANOVA of fig3b-error-lowest-in-f-zone. Reproduced when corrected p > 0.05, not reproduced otherwise. The mean difference is given.",
 [S("Sidak's multiple comparisons test",.081,stat='t(39) = 2.29',n=L40,corr='Sidak')],dep=['fig3b-error-lowest-in-f-zone'])
A('zone-error-equalized-visits',
 'With the training data equalised over distance, the F-zone (14.10 cm) still had lower error than the N-zone (19.52 cm) and the E-zone (26.13 cm).',
 R4+', paragraph 1',
 'Despite the correction, there was a significant main effect of the zone ... the MAEs in the N-zone (19.52±4.46 cm ... and the E-zone (26.13±7.57 cm ... had significantly higher errors when compared to the F-zone (14.10±1.64 cm)',
 'Distance is cut into five equally wide bins and the same number of data points is drawn from each (Methods, ANN regressor); the number is that of the smallest bin (code, useEqualyBin in LocationRegressor.py). The regressor is trained and tested on this subset, then tested as in fig3b-error-lowest-in-f-zone. Draws without replacement or with replacement (the code\'s call, which can place copies of a point in both training and test folds) are two readings, as the text does not say. Whether folds are stratified by zone (Methods) or by distance bin (code) is taken from the Methods, with the code as a variant. The code\'s other option, equal counts per zone (stratifyData), does not match the Methods and is a variant. Reproduced when the zone effect and both comparisons are significant at p < 0.05 with the F-zone lowest and the means within tolerance (the printed spreads); partially reproduced when the tests hold but a mean does not, or one comparison holds.',
 [S('one-way repeated measures ANOVA',.001,'<','F(1.16, 45.43) = 119.2','effect of zone',L40),
  S("Sidak's multiple comparisons test",.001,'<','t(39) = 10.45','F-zone against N-zone',L40,'Sidak'),
  S("Sidak's multiple comparisons test",.001,'<','t(39) = 11.40','F-zone against E-zone',L40,'Sidak')],
 [E('F-zone mean absolute error, equalised data',14.10,1.64,'cm'),E('N-zone mean absolute error, equalised data',19.52,4.46,'cm'),E('E-zone mean absolute error, equalised data',26.13,7.57,'cm')])
A('fig3d-non-navigational-behavior-higher-error',
 'Within the N-zone, decoding error was larger during non-navigational behaviours such as grooming, rearing and sniffing than during navigation.',
 R4+', paragraph 2; Figure 3D',
 'The paired t-test showed a significant difference between the MAEs during the non-navigational and navigational behaviors in the N-zone',
 'The authors labelled the behaviours by hand from video (Results), so the test needs their frame labels. N-zone bins of the full-data regressor are split by the label at the bin\'s video frame (code, DistractedDataScript.m), and session MAEs compared by a two-tailed paired t-test over the 21 sessions "each containing at least 20% of one type of behavior". That phrase is read as at least 20% of N-zone bins in each of the two classes; a second reading is at least 20% non-navigational. If the labels come only for the authors\' 21 sessions, those are used. Reproduced when the non-navigational error is higher at p < 0.05. The legend prints N = 40, the text t(20); the text is followed.',
 [S('paired t-test',.001,'<','t(20) = 9.381',n='21 sessions')],dep=['fig2d-distance-decoded-above-shuffle'])
A('fig3e-excluding-non-navigational-improves',
 'A regressor trained without the non-navigational data of the N-zone had a lower overall decoding error than one trained on all data.',
 R4+', paragraph 2; Figure 3E',
 'excluding the non-navigational data of the N-zone from the original dataset improved the overall accuracy of the regressor',
 'The regressor is retrained and tested without the labelled bins (code, removeWanderData in LocationRegressionHelper.py), in the 21 labelled sessions, and its overall MAE compared with that of the full-data regressor by a two-tailed paired t-test. The text does not say on which bins the full-data regressor is scored. Readings: (a) all its bins, as "overall" says; (b) the retained bins only. Reproduced when the error is lower without those data at p < 0.05. The legend prints N = 40, the text t(20); the text is followed.',
 [S('paired t-test',.001,'<','t(20) = 8.562',n='21 sessions')],dep=['fig3d-non-navigational-behavior-higher-error'])
A('pca-within-zone-closer',
 'Population activity vectors lay closer to the centroid of their own zone than to the centroids of the other zones.',
 R5+', paragraph 1; Methods, PCA',
 'A paired t -test revealed a significant difference between distances ( t (119) = 10.46, p<0.001), confirming that the neural activity within a given zone was distinct from those of other zones',
 'PCA per session on the 50 ms vectors (header, PCA). Within distance is the Euclidean distance of a vector to its own zone\'s centroid, between distance the mean of its distances to the other two centroids (Methods, PCA), each averaged over the vectors of the zone (code, LDABatchTesting.py). A two-tailed paired t-test over 120 pairs, which the printed 119 degrees of freedom and the code give as 40 sessions by 3 zones. The number of components kept is open, with two readings: (a) all components (LDABatchTesting.py); (b) the first two (getZonePCA in SwitchingHelper.py, used for Figure 4A). Reproduced when within is smaller than between at p < 0.05.',
 [S('paired t-test',.001,'<','t(119) = 10.46',n='120 pairs, read as 40 sessions by 3 zones')])
A('fig4b-e-zone-most-distinct',
 'The distances between zone centroids in the PCA space differed; N and F were closest (0.72), then F and E (0.94), then N and E (1.44), with N-E significantly larger than both others.',
 R5+', paragraph 2; Figure 4B',
 'a significant difference between N-F and N-E pairs (p<0.001) and N-E and F-E pairs (p<0.001) but not in N-F and F-E pairs (p=0.353), suggesting an ordinal similarity with N-F (D=0.72) being most similar, followed by F-E (D=0.94) and N-E (D=1.44',
 "Euclidean distances between the three zone centroids per session (header, PCA), a Friedman test over 40 sessions, then Dunn's multiple comparisons over the three pairs (Figure 4B legend). D is read as (a) the mean over sessions, as the bars are, or (b) the median, crossed with all components or the first two (as in pca-within-zone-closer). Reproduced when, under one reading, the Friedman test and both N-E comparisons are significant at p < 0.05, the order is N-F, F-E, N-E, and the three values are within tolerance; partially reproduced when the tests and the order hold without the values. The N-F against F-E comparison, not significant in the paper, is reported.",
 [S('Friedman test',.001,'<','χ²(2) = 51.05','three centroid pairs',L40),
  S("Dunn's multiple comparisons test",.001,'<',about='N-F against N-E',n=L40),
  S("Dunn's multiple comparisons test",.001,'<',about='N-E against F-E',n=L40),
  S("Dunn's multiple comparisons test",.353,about='N-F against F-E',n=L40)],
 [E('N-F centroid distance',.72),E('F-E centroid distance',.94),E('N-E centroid distance',1.44)])
A('fig4s1-distances-without-critical-events',
 'The same order of centroid distances was found after removing the data within 1 s of head entry and head withdrawal, so events alone do not make the E-zone distinct.',
 R5+', paragraph 4; Figure 4-figure supplement 1',
 'The results still demonstrated the same sequential ensemble differences ( F (1.57, 61.34)=73.56, p<0.001), indicating that the population differences are not driven by events specific to any zone',
 "Bins within 1 s of head entry or head withdrawal are dropped and the PCA recalculated (Results). The code takes the first beam break as head entry here and the valid beam release as withdrawal (LDABatchTesting.py). The Results print a repeated-measures ANOVA F, the legend names a Friedman test with Dunn's comparisons and says all pairs differ (p < 0.001). Both tests are run. Reproduced when, under all or the first two components, both overall tests are significant at p < 0.05 and the mean distances keep the order N-F, F-E, N-E; partially reproduced when the overall tests hold and N-E is largest but N-F and F-E change places. The three Dunn comparisons are reported.",
 [S('repeated measures ANOVA, as its F is printed',.001,'<','F(1.57, 61.34) = 73.56','three centroid pairs, critical event times removed',L40),
  S("Dunn's multiple comparisons test after a Friedman test",.001,'<',about='all pairs',n=L40)],dep=['fig4b-e-zone-most-distinct'])
A('fig5a-head-entry-anticipation',
 'The mean activity of head-entry responsive units peaked about 150 ms before head entry, with a broad peak (about 200 ms at half maximum).',
 R6+', paragraph 2; Figure 5A',
 'The mean activity showed a peak approximately 150ms before the head-entry, with the peak exhibiting substantial width (FWHM of ~200 ms)',
 'Event vectors and responsiveness as in the header (Event vectors), mean over head-entry responsive units. The peak is the time of the largest bin of the mean curve; the width is taken at half of the peak above zero. The zero level for the half maximum is not stated, and half of the height above the minimum of the curve is a second reading. Head entry is read both as the first lick and as the beam break (header, Events). Tolerances are one 50 ms bin, the resolution of the vectors, as the paper gives rounded values. Reproduced when both values are within tolerance under one reading; partially reproduced when the peak lies before head entry but a value does not match.',
 exp=[E('peak time from head entry',-150,50,'ms'),E('full width at half maximum',200,50,'ms')])
A('fig5c-head-withdrawal-peak',
 'Activity of head-withdrawal responsive units did not build up in advance; it rose sharply at the withdrawal, with a narrow peak at 0 ms (about 75 ms at half maximum).',
 R6+', paragraph 2; Figure 5C',
 'activity sharply increased around the event itself ( Figure 5C , top), producing a narrow peak at 0ms (FWHM = ~75 ms',
 'As fig5a-head-entry-anticipation, for head-withdrawal responsive units around the valid beam release. Tolerances are one 50 ms bin; the 75 ms width is below two bins, so it is read by linear interpolation between bin centres, a standard choice. Reproduced when both values are within tolerance; partially reproduced when the peak time is but the width is not. The withdrawal width against the head-entry width is reported.',
 exp=[E('peak time from head withdrawal',0,50,'ms'),E('full width at half maximum',75,50,'ms')])
A('fig5b-head-entry-clusters',
 'Clustering units by their activity around head entry gave two sub-populations, HE1 (366 units, 57.91%), which rose about 350 ms before entry and then stayed suppressed, and HE2 (189 units, 29.91%), with a concentrated increase around entry.',
 R6+', paragraph 3; Figure 5B',
 'The first sub-population (HE1: n=366, 57.91%) showed an anticipatory increase with a peak located at 350 ms before and a negative modulation after entry ... The other sub-population (HE2: n=189, 29.91%) showed a more concentrated positive modulation at around the time of entry',
 'Hierarchical clustering of the head-entry vectors of all 632 units (header, Clustering). Reproduced when exactly two clusters have 50 units or more, both sizes are within tolerance, the HE1 mean peaks within 50 ms (one bin) of -350 ms and is below zero on average over 0 to 2 s, and the HE2 mean is positive at entry. Partially reproduced when two clusters with these shapes are found but the sizes do not match. Head entry is read as the first lick and as the beam break.',
 exp=[E('HE1 units',366),E('HE2 units',189),E('HE1 peak time from head entry',-350,50,'ms')])
A('fig5d-head-withdrawal-clusters',
 'Clustering units by their activity around head withdrawal gave three sub-populations, HW1 (380 units, low before and peaking at withdrawal), HW2 (147 units, raised until withdrawal and back to baseline after) and HW3 (62 units, inhibited at withdrawal).',
 R6+', paragraph 3; Figure 5D',
 'The first (HW1: n=380, 60.13%) showed a complex modulation pattern ... The second (HW2: n=147, 23.26%) maintained increased activity until the onset of head-withdrawal and returned to zero afterward. The last sub-population, HW3, which consisted of a relatively small number of units (n=62, 9.81%), showed an inhibitory response at the time of head-withdrawal',
 'Hierarchical clustering of the head-withdrawal vectors of all 632 units (header, Clustering). Reproduced when exactly three clusters have 50 units or more, the sizes are within tolerance, and the means have the described shapes: HW1 below zero before and highest at withdrawal, HW2 above zero before withdrawal and lower after, HW3 below zero at withdrawal. Partially reproduced when clusters with the HW1 and HW2 shapes are found but the number or sizes differ.',
 exp=[E('HW1 units',380),E('HW2 units',147),E('HW3 units',62)])
A('fig5s1-run-and-stop-no-modulation',
 'Stopping after a run outside the E-zone did not change the activity of the head-entry sub-populations, so their responses are not simply motor.',
 R6+', paragraph 4; Figure 5-figure supplement 1',
 'there was no detectable neural modulation around the run-and-stop events',
 'Run-and-stop events as in the Methods: at least 7.5 cm/s for at least 2 s, followed by at most 5 cm/s for at least 1 s, outside the E-zone; vectors as for the other events, normalised by the same baseline. The code (DrawStopInN.m) uses displacement rules that differ (less than 5 cm in 1 s; two 1 s steps of over 7.5 cm; more than 400 px from the robot) and is a variant. How speed is smoothed, and the longest gap allowed between run and stop, are open; speed over 50 ms steps and over 1 s windows are both run. The paper judges by visual inspection and names no test. The threshold applied is the paper\'s own for a responsive unit: reproduced when the mean vectors of HE1 and HE2 stay within 3 sigma of baseline in all 80 bins and their largest deviation is smaller than around head entry; not reproduced otherwise.',
 dep=['fig5b-head-entry-clusters'])
A('fig5s2-type1-type2-overlap',
 'The two groupings overlapped; 78.68% of HW1 units (299) were HE1 (Type 1) and 63.95% of HW2 units (94) were HE2 (Type 2).',
 R6+', paragraph 5; Figure 5-figure supplement 2A',
 'In the HW1 group, 78.68% (n=299) of units were classified as HE1. On the other hand, 63.95% (n=94) of the HW2 units were from HE2',
 'Cross-tabulation of the two clusterings. Type 1 is HE1 and HW1, Type 2 is HE2 and HW2. Reproduced when both counts and both percentages are within tolerance; partially reproduced when the two types are still the largest overlap of HW1 and of HW2.',
 exp=[E('Type 1 units',299),E('Type 2 units',94),E('HW1 units that are HE1',78.68,u='%'),E('HW2 units that are HE2',63.95,u='%')],
 dep=['fig5b-head-entry-clusters','fig5d-head-withdrawal-clusters'])
A('fig5s2-type1-type2-dynamics',
 'Type 1 units peaked briefly about 200 ms before head entry and then dropped, while Type 2 units stayed highly active (z about 2) from head entry until head withdrawal.',
 R6+', paragraph 5; Figure 5-figure supplements 2B and 3',
 'Type 1 neurons exhibited a rapid decline in activity following a short peak 200ms before the head-entry, whereas Type 2 neurons displayed a sustained high peak activity (z ≈ 2) from the onset of the head-entry until the head-withdrawal',
 'Mean vectors of the two types around both events. The peak tolerance is one 50 ms bin. The Type 2 level is read as the mean z over 0 to 2 s after entry and over 2 to 0 s before withdrawal, the parts of the window inside the E-zone; the paper does not say how it was read. Its tolerance is 0.5, as "about 2" is read off a curve. Reproduced when the values are within tolerance and the Type 1 mean is below zero over 0 to 2 s after entry; partially reproduced when the shapes hold (Type 1 peak before entry then a drop, Type 2 above Type 1 from entry to withdrawal) without the values. Head entry is read as the first lick and as the beam break.',
 exp=[E('Type 1 peak time from head entry',-200,50,'ms'),E('Type 2 mean z between entry and withdrawal',2,.5)],dep=['fig5s2-type1-type2-overlap'])
A('type-proportions-pl-il',
 'Type 2 units were more common in the PL (19.79% against 7.51%) and Type 1 units more common in the IL (61.66% against 37.73%).',
 R6+', paragraph 6',
 'the PL contains a significantly higher proportion of Type 2 neurons (χ²(1, 632)=34.85, p<0.001), while the IL contains a significantly higher proportion of Type 1 neurons compared to the other region (χ²(1, 632)=18.07, p<0.001)',
 'Two chi-square tests on region by type membership over 632 units, without continuity correction. The printed counts give 34.85 for Type 1 and 18.07 for Type 2, so the paper appears to have exchanged the two statistics; either way both have p < 0.001. Reproduced when both tests are significant at p < 0.05 in the stated direction and the four percentages are within tolerance; partially reproduced when the tests hold without the percentages, or one test holds.',
 [S('Chi-square test',.001,'<','χ²(1, 632) = 34.85','Type 2, PL against IL (as printed)','379 PL and 253 IL units'),
  S('Chi-square test',.001,'<','χ²(1, 632) = 18.07','Type 1, IL against PL (as printed)','379 PL and 253 IL units')],
 [E('PL units of Type 1',37.73,u='%'),E('PL units of Type 2',19.79,u='%'),E('IL units of Type 1',61.66,u='%'),E('IL units of Type 2',7.51,u='%')],
 ['fig5s2-type1-type2-overlap'])
A('fig5s4-clusters-robust-to-hyperparameters',
 'Changing the number of initial clusters and the size cutoff changed the number of groups but not the response shapes of the two largest.',
 'Figure 5-figure supplement 4; Methods, Hierarchical cell clustering analysis, paragraph 2',
 'While changes in these variables affected the number of groups, the response characteristics of the top two groups (which were used to further classify Type 1 and Type2) remained consistent',
 'The clusterings of fig5b and fig5d repeated with other values of the two hyperparameters (main values 8 clusters and 50 units). The text does not list the values; those labelled in the figure are used when it can be read, and otherwise 6, 8, 10 and 12 clusters with cutoffs of 25, 50 and 75, a choice the paper does not make. Consistency was judged by eye and no measure is named. The rule used here is the paper\'s own similarity score, Pearson r: reproduced when, in every setting, the mean vectors of the two largest groups each correlate more with the matching main group than with the other, with r above 0.8 (the 0.8 is a choice made here).',
 dep=['fig5b-head-entry-clusters','fig5d-head-withdrawal-clusters'])
A('fig6b-aw-ew-decoded',
 'A naive Bayesian classifier told avoidance from escape withdrawals from 2 s of ensemble activity around the withdrawal with 72.71% accuracy, above the shuffled dataset (51.62%).',
 R7+', paragraph 1; Figure 6B',
 'the classifier based on the original dataset achieved a significantly higher prediction accuracy (72.71%) than a theoretical chance-level prediction (50%) or a shuffled dataset (51.62%',
 'Classifier as in the header (Classifier), window -1 to +1 s around the valid beam release (code, Batch_generateEventClassifierDataset.m; the Methods say 2 s around the onset). Balanced accuracy per session, original against shuffled, two-tailed paired t-test over 40 sessions. Reproduced when the original is higher at p < 0.05 and both means are within tolerance; partially reproduced when only the test holds.',
 [S('paired t-test',.001,'<','t(39) = 10.06','original against shuffled',L40)],
 [E('balanced accuracy, original data',72.71,u='%'),E('balanced accuracy, shuffled data',51.62,u='%')])
A('fig6b-no-pl-il-difference-event',
 'Classification of avoidance and escape did not differ between PL and IL sessions.',
 R7+', paragraph 1',
 'A repeated two-way ANOVA revealed no significant difference between recorded regions, nor any interaction',
 "A claim of absence, judged on the paper's test, a two-way ANOVA with data type (original, shuffled) repeated within session and region between sessions. Reproduced when region and interaction both have p > 0.05, not reproduced when either is significant. The mean accuracy of each region is given.",
 [S('repeated two-way ANOVA',.671,stat='F(1, 38) = 0.1828',about='region, PL against IL',n=L40),S('repeated two-way ANOVA',.690,stat='F(1, 38) = 0.1614',about='region by data type interaction',n=L40)],
 dep=['fig6b-aw-ew-decoded'])
win=[('-7 to -5 s',.001,'<','5.381'),('-6 to -4 s',.001,'<','5.328'),('-5 to -3 s',.001,'<','4.610'),('-4 to -2 s',.001,'<','4.631'),('-3 to -1 s',.008,None,'4.544'),('-2 to 0 s',.001,'<','4.544'),('-1 to +1 s',.001,'<','8.505'),('-31 to -29 s',.999,'>','0.24'),('-11 to -9 s',.701,None,'1.62')]
A('fig6c-prediction-6s-ahead',
 'Avoidance and escape could be told apart above the shuffled level from ensemble activity about 6 s before the withdrawal, and at every later window, but not 10 or 30 s before.',
 R7+', paragraph 2; Figure 6C; Supplementary file 1',
 'AW/EW discrimination accuracy began to increase above the chance level 6 s before the actual response and remained significant at all time points',
 'The classifier of fig6b-aw-ew-decoded on 2 s windows placed at the times of Supplementary file 1, trials whose window falls outside the recording left out (code, generateEventClassifierDataset.m). Two-tailed paired t-tests over 40 sessions, original against shuffled, with Sidak correction (Figure 6C legend). The number of tests corrected for is not stated; the file lists nine windows, the code makes ten (it adds -21 to -19 s), and the printed p = .701 for t = 1.62 fits ten. Ten is used, nine is a variant. Reproduced when all seven windows from -7 to -5 s onward are significant at corrected p < 0.05 with the original higher and the windows at -31 and -11 s are not; partially reproduced when the windows from -3 s onward are significant but some earlier one is not, or a far window is significant.',
 [S('paired t-test',p,r,f't(39) = {t}',f'window {w}',L40,'Sidak-Bonferroni') for w,p,r,t in win],dep=['fig6b-aw-ew-decoded'])
A('fig6d-type2-discriminates-aw',
 'Type 2 units had a class discrimination index above zero, meaning more activity before avoidance than before escape withdrawals; Type 1 units and the others did not.',
 R7+', paragraph 3; Figure 6D',
 'The results showed that Type 2 neurons had a significantly higher log odds ratio, indicating a high correlation between unit activity and success in avoidance, whereas no discriminatory modulation was observed for Type 1 neurons or others',
 'The classifier trained on -2 to 0 s before withdrawal (Methods). For each unit and fold the log likelihoods P(bin active | class) of its 40 bins are added, averaged over the five folds, and entered in the log odds ratio of the Methods, AW over EW (code, FeatureImporatanceMainScript.m and oddRatio.m). Two-tailed one-sample t-tests against zero for Type 1, Type 2 and the other units. Reproduced when Type 2 is above zero at p < 0.05 and the other two have p > 0.05; partially reproduced when Type 2 is but another group is significant as well. The code computes the index from a result file whose window may be -1 to +1 s; that window is a variant. The printed t(94) for 94 units should have 93 degrees of freedom.',
 [S('one sample t-test',.573,stat='t(298) = 0.564',about='Type 1',n='299 units'),S('one sample t-test',.001,'<','t(94) = 5.63','Type 2','94 units'),S('one sample t-test',.596,stat='t(238) = 0.531',about='other units',n='239 units')],
 dep=['fig5s2-type1-type2-overlap','fig6b-aw-ew-decoded'])
A('fig7b-distance-importance-small',
 'No single unit carried much of the distance signal; shuffling one unit raised the error by a median of 0.73 cm, and by less than 1.998 cm for 95% of units.',
 R8+', paragraph 3; Figure 7B',
 'the median permutation feature importance score was 0.73 cm ( Figure 7B ). This suggests that shuffling one unit’s neural activity increases the decoding error by less than 1 cm. Moreover, 95% of units exhibited a permutation feature importance score below 1.998 cm',
 'For each of the 632 units, the MAE after shuffling that unit\'s input over time in the trained regressor, minus the MAE with intact data, evaluated on the held-out folds and averaged over repeats (Results, paragraph 2; code, LocationRegressor.py and FeatureImporatanceMainScript.m). The repeats are 50, from a comment in the code. Reproduced when the median and the 95th percentile are within tolerance; partially reproduced when one is, or when both are below 2 cm.',
 exp=[E('median importance for distance',.73,u='cm'),E('95th percentile of importance for distance',1.998,u='cm')],dep=['fig2d-distance-decoded-above-shuffle'])
A('fig7c-distance-without-top-units',
 'After removing the 20% of units with the highest importance, the regressor had a larger error (17.35 cm) but still decoded distance better than with shuffled data.',
 R8+', paragraph 3; Figure 7C',
 'although removal significantly increased the decoding error, the regressor trained with the remaining data still achieved a significantly lower error (17.35 cm; Wilcoxon signed rank test, p<0.001)',
 'In each session the top 20% of units by importance, rounded to a whole number, are removed and the regressor retrained (code, LocationRegressor_FI.py). Lower error is against the shuffled regressor. The Results name a Wilcoxon signed-rank test and the Figure 7C legend a paired t-test; both are run over 40 sessions, two-tailed. The increase is read as against (a) the regressor with all units, or (b) the code\'s control, with as many randomly chosen other units removed. Reproduced when the error is below shuffled at p < 0.05 in both tests, above the comparison under one reading at p < 0.05, and the mean is within tolerance; partially reproduced when only the comparison with shuffled holds. The printed value has no spread, so the tolerance is 10%.',
 [S('Wilcoxon signed rank test (paired t-test in the legend)',.001,'<',about='without the top 20% of units, against shuffled',n=L40)],
 [E('mean absolute error without the top 20% of units',17.35,u='cm')],['fig7b-distance-importance-small'])
A('fig7d-event-importance-small',
 'No single unit carried much of the avoidance signal; the median importance was 0.01 and the 95th percentile 0.06 in accuracy.',
 R8+', paragraph 3; Figure 7D',
 'This analysis revealed a median permutation feature importance score of 0.01 and a 95th percentile of 0.06',
 'For each unit, balanced accuracy of the classifier of fig6b-aw-ew-decoded minus that after shuffling the unit over trials, on held-out folds, averaged over 10 repeats; units of sessions where the original accuracy does not exceed the shuffled one get zero (code, HierarchicalEventClassifier.py and permutation_feature_importance.m). What is shuffled is open: (a) the unit\'s 40 bins together (the code as committed); (b) each bin on its own (commented out in the code). Tolerances are 0.005, half of the last printed digit, as 10% would be finer than the paper\'s rounding. Reproduced when both values are within tolerance under one reading; partially reproduced when one is.',
 exp=[E('median importance for the event classifier',.01,.005),E('95th percentile of importance for the event classifier',.06,.005)],dep=['fig6b-aw-ew-decoded'])
A('fig7e-event-without-top-units',
 'After removing the 20% of units with the highest importance, the classifier still told avoidance from escape better than with shuffled data.',
 R8+', paragraph 3; Figure 7E',
 'We also tested the effect of removing the top 20% of neurons with the highest scores and found that the decoder still exhibited a significantly lower error',
 'As fig7c, for the classifier: the top 20% of units per session by accuracy importance, rounded, are removed and the classifier retrained (code, HierarchicalEventClassifier_noace.py). Two-tailed paired t-test over 40 sessions of balanced accuracy, original against shuffled. Reproduced when the original is higher at p < 0.05.',
 [S('paired t-test',.001,'<','t(39) = 6.899',n=L40)],dep=['fig7d-event-importance-small'])
A('fig7f-importance-scores-uncorrelated',
 'The importance of a unit for distance decoding was not correlated with its importance for the avoidance classifier, so there is no sign of two separate dedicated groups.',
 R8+', paragraph 4; Figure 7F',
 'there was no significant correlation between the feature importance scores of the two encoders',
 'A claim of absence, judged on the paper\'s test, Pearson\'s r between the two scores after leaving out "the 1% of outliers" (Methods, Statistical analysis), at p < 0.05. The Results say the correlation was calculated for each session, but one r is printed and the legend gives N = 632, so the test is pooled over units; r per session is a variant. How the outliers are found is open: (a) Prism\'s ROUT method at Q = 1%, as the statistics were done in Prism; (b) the 1% of units with the most extreme scores. Reproduced when p > 0.05 under both, not reproduced when p < 0.05 under both; if they differ, (b) is followed as the plainer sense of the words and the outcome rests on that. r is given. The code correlates the distance score with a cross-entropy score by session (FeatureImporatanceMainScript.m), a variant.',
 [S("Pearson's correlation",.062,stat='r = 0.077',n='632 units before outliers are left out')],dep=['fig7b-distance-importance-small','fig7d-event-importance-small'])
A('type-no-difference-distance-importance',
 'Type 1 and Type 2 units were neither more nor less important than other units for distance decoding.',
 R8+', paragraph 5',
 'we found no evidence that Type I or Type II neurons have statistically higher or lower feature importance in the distance regressor',
 'A claim of absence, but the paper names no test and prints no numbers. The code only lists the importance scores of Type 1, Type 2 and the remaining units (FeatureImporatanceMainScript.m). Readings: (a) a one-way ANOVA over the three groups with Sidak\'s comparisons, the correction the Methods name; (b) a two-tailed unpaired t-test of each type against all other units. Reproduced when neither finds a difference at p < 0.05, not reproduced when both do; if they differ the claim is blocked as methods_underspecified with both shown. Group means are given.',
 dep=['fig5s2-type1-type2-overlap','fig7b-distance-importance-small'])
A('distance-units-modulated-in-e-zone',
 'More than 80% of the units that encoded distance in the F-zone also changed their firing during defensive decisions in the E-zone.',
 'Discussion, paragraph 9',
 'over 80% of units that encoded distance in the F-zone modulated their firing during defensive decision-making in the E-zone',
 'The figure appears only in the Discussion, with no method. Modulated is read as responsive to head entry or head withdrawal by the 3 sigma rule of the Methods (4 in the code, a variant). A unit that encodes distance is not defined. Readings: (a) all units of the ensembles, as the text says most recorded neurons were recruited; (b) units with distance importance above zero; (c) units with importance above zero in F-zone bins alone. Reproduced when the share is above 80% under every reading, not reproduced when it is below under every reading; if they differ, (c) is followed as the closest to the words and the outcome rests on that.',
 dep=['fig7b-distance-importance-small'])

H=open(sys.argv[1]).read()
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
body=yaml.dump({'schema_version':2,'paper':'doi:10.7554/elife.93994','claims':C},Dumper=D,sort_keys=False,allow_unicode=True,width=98)
open('claims/jeong-2026.yaml','w').write(H+body)
print(len(C),sum('quote' in c for c in C),sum('statistics' in c for c in C),sum('criterion' in c for c in C),sum('expected' in c for c in C),sum(len(c.get('statistics',[])) for c in C))
EOF
cat > $TMPDIR/w/head.txt <<'EOF'
# Claims for Jeong & Choi, "Population analyses reveal heterogenous encoding in the medial prefrontal
# cortex during naturalistic foraging", eLife, doi:10.7554/elife.93994, tested on DRYAD:v9s4mw78c.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record, JATS XML from PubMed Central (PMC12768408), in
# paper/10.7554-elife.93994.txt: Results, all figure and figure supplement legends, Discussion,
# Materials and methods. Supplementary file 1 (a Word table of the tests of Figure 6C) was read too.
# No PDF or image was supplied, so values that only a figure shows were not read. The dataset is known
# here by its title and its entry in the paper alone; no data file and no archive file list was opened.
#
# Code read. github.com/knowblesse/Lobster at commit 2b74d2c (2025-12-31), the repository the paper
# links. It holds the ANN regressor (PythonCode/LocationRegression), the naive Bayes classifier
# (PythonCode/EventClassification), the PCA distances (PythonCode/Switching) and the MATLAB scripts for
# events, event vectors, clustering and feature importance (MatlabCode). Three functions that these
# scripts call were deleted from the repository in commit aae953e and were read from its parent
# (analyticValueExtractor.m, getTimepointFromParsedData.m, generateWholeSessionUnitdata.m);
# ConcatAllBehaviors.m was also read at 2e792ed. Statistics were run in Prism and are not in the code.
# The repository also holds derived data (MatlabCode/AllUnitData.mat, is6SecAttackData.mat), not opened.
#
# Data the paper used, as it reports them.
# - Subjects. Eight male Sprague Dawley rats, five in the Lobsterbot experiment (Lob-Exp), three in the
#   control experiment (Ctrl-Exp).
# - Task. An 80 by 48 cm arena with a nest (N), a foraging (F) and an encounter (E) zone. The rat leaves
#   the nest, licks sucrose at a port, and the Lobsterbot strikes 3 s (30%) or 6 s (70%) after the first
#   lick. The gate then closes until the rat returns to the nest. In shuttling sessions there is no robot
#   and the gate closes 6 s after the first lick. Sessions last 30 min.
# - Schedule. Habituation, three shuttling sessions (Sht1 to Sht3), three Lobsterbot sessions (Lob1 to
#   Lob3), surgery, then recording sessions (with the Lobsterbot, or shuttling for the controls).
# - Recordings. Tetrodes or a silicon probe moved from the prelimbic (PL) to the infralimbic (IL) cortex.
#   40 Lob-Exp sessions with 632 units (379 PL, 253 IL) and 9 Ctrl-Exp sessions with 112 units.
# - Measured variables. Spike times per unit; times of gate opening and closing, beam break and release
#   at the port, licks and attacks; head position from overhead video; hand labels of non-navigational
#   behaviour in the N-zone for 21 sessions.
#
# Method details used throughout. "Methods" is the paper's, "code" the repository above.
# - Events. A trial runs from gate opening to gate closing; trials without a beam break, a lick or an
#   attack, or whose first lick falls outside a beam break, are dropped (code, BehavDataParser.m). Head
#   withdrawal is the valid beam release, the end of the last beam block that began before the attack
#   (code). AW is a release before the attack, EW one at or after it (Results; code). Head entry is open.
#   The Results say entry into the port was detected by the beam sensor, while the code aligns head
#   entry to the first lick. Both are run where the timing matters: (HE-a) the first lick, the code's
#   choice, the main reading; (HE-b) the beam break that leads to the first lick.
# - Zones. The Methods give no boundaries. From the code, E-zone bins are those within a beam block,
#   N-zone bins have a column position below 225 px, all others are F-zone; 1 px is 0.169 cm.
# - Neural vectors (Methods, Spatial decoding data preparation). Spikes at 1000 Hz, Gaussian kernel (SD
#   100 ms, length 1000 ms), z-scored over the session, averaged in 50 ms bins. The code drops the first
#   and last 10 s of the session and clips values to -5 to 5. Position is interpolated to bin centres.
# - Regressor (Methods, ANN regressor). Input, one 50 ms value per unit; output, distance of the head from
#   the centre of the E-zone (row 280, column 640 px in the code). Four fully connected layers and two
#   dropout layers, weights drawn with mean 0 and SD 0.2, mean squared error, stochastic gradient descent.
#   From the code: layers of 100, 50, 50 and 1 units, dropout 0.2, ReLU, ReLU, tanh, full-batch training,
#   learning rate 0.005 with reduction on plateau, momentum 0.3, gradient norm clipped at 5, at most 20000
#   epochs. Stratified fivefold cross-validation by zone, shuffled. The control regressor is trained on
#   rows of the input shuffled against distance and tested on intact input. MAE is over all held-out bins.
#   The code stops early (patience 1000 epochs) on the loss of the test fold itself, for the original
#   network, and restores the control network from the same epoch. The Methods do not mention early
#   stopping. The code is followed; stopping on part of the training fold is a variant. Folds are of
#   single bins, so neighbouring bins fall in training and test; folds of contiguous blocks are a variant.
# - PCA (Methods, PCA; code, LDABatchTesting.py). On the same vectors, clipped, per session; the
#   centroid is the mean of a zone's projected vectors.
# - Event vectors (Methods, Behavior-responsive unit analysis; code, AlignEvent.m). Spike counts in 80
#   bins of 50 ms, 2 s either side of the event, averaged over trials, then normalised by the mean and SD
#   over the 80 bins of the trial-averaged vector around gate opening (the return to the nest). A unit is
#   responsive when any bin is beyond 3 sigma. The code for Figure 5 uses 4 (SortedPETH_Scripts.m), a
#   variant.
# - Clustering (Methods, Hierarchical cell clustering analysis). Similarity is Pearson's r between event
#   vectors; the most similar pair is merged into a pseudo-unit with "the average response of the two
#   units", until eight remain; those with 50 units or more are clusters, numbered by size. The code uses
#   average linkage on correlation distance (groupUnits.m), which averages pairwise distances and not
#   responses. The Methods are the main reading, with the average weighted by the number of units or
#   not (both run, as the text allows both); the code is named as a variant and always shown.
# - Classifier (Methods, Naive Bayes AW/EW classifier). Per trial, 2 s of spikes smoothed and normalised
#   as above (the kernel applied within the window), in 40 bins per unit. Bernoulli naive Bayes, uniform
#   prior, alpha 1. From the code: values clipped to -5 to 5, bins counted active above 0 (the
#   scikit-learn default). Stratified fivefold cross-validation; the control is trained on shuffled labels.
#   The Methods write the strata and the balanced accuracy in terms of head entry and head withdrawal;
#   for this classifier the classes are AW and EW, as in the code.
# - Random seeds. The code fixes the folds (random_state 622) and nothing else. The number of runs is not
#   stated; one run with a fixed seed is a standard choice, with the spread over a few seeds reported.
# - Tests are two-tailed at p < 0.05 (Methods, Statistical analysis). Spreads printed after means are
#   read as standard deviations.
#
# Points where the paper disagrees with itself, taken up in the claims they touch.
# - The chi-square values for Type 1 and Type 2 appear exchanged (type-proportions-pl-il).
# - The legends of Figure 3D and 3E give N = 40, the text 21 sessions.
# - The test of Figure 7C is Wilcoxon in the text and a paired t-test in the legend; that of Figure
#   4-figure supplement 1 is an ANOVA in the text and a Friedman test in the legend.
# - The Figure 6D legend says Type 2 units were discriminative and then that Type 2 and Others were not;
#   the text says Type 1 and others were not, and is followed.
# - Supplementary file 1 prints t(39) = 4.544 for both the -3 to -1 s window (p = .008) and the -2 to 0 s
#   window (p < .001); one of the two t values is probably a slip.
EOF
python3 $TMPDIR/w/gen.py $TMPDIR/w/head.txt && python tools/claims_check.py claims/jeong-2026.yaml paper/10.7554-elife.93994.txt; grep -n "—\|–" claims/jeong-2026.yaml | head; grep -nwi rather claims/jeong-2026.yaml; awk 'length>112' claims/jeong-2026.yaml | wc -l; git status --short; sed -n 118,175p claims/jeong-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

My YAML dumper's indent override broke the layout. I'm fixing that, plus two paragraph numbers in `source` fields that were off by one.

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
s=open('gen.py').read()
s=s.replace("    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)","    def ignore_aliases(self,data): return True")
assert s.count("R2+', paragraph 6; Figure 2E'")==1 and s.count("R2+', paragraph 7',")==1
s=s.replace("R2+', paragraph 6; Figure 2E'","R2+', paragraph 5; Figure 2E'").replace("R2+', paragraph 7',","R2+', paragraph 6',")
s=s.replace("half of the last printed digit","half a unit of the last printed digit")
open('gen.py','w').write(s)
E
cd - >/dev/null; python3 $TMPDIR/w/gen.py $TMPDIR/w/head.txt && python tools/claims_check.py claims/jeong-2026.yaml paper/10.7554-elife.93994.txt
grep -n "—\|–" claims/jeong-2026.yaml; grep -niw rather claims/jeong-2026.yaml
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/jeong-2026.yaml')); ids=[c['id'] for c in d['claims']]
print(len(ids),len(set(ids)),[x for c in d['claims'] for x in c.get('depends_on',[]) if x not in ids])
for c in d['claims']:
  for s in c.get('statistics',[]): print(c['id'],s.get('about'),s['p'],s.get('p_relation','='),s.get('statistic'))
E
sed -n 95,135p claims/jeong-2026.yaml; ls -la scripts | head -3; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

Those two p-values come from Supplementary File 1, not the main text, so I'm rerunning the checker with that table's text included.

**Agent calls Bash**

```bash
python3 -c "
import re,sys,zipfile
s=zipfile.ZipFile('paper/10.7554-elife.93994.supp-elife-93994-supp1.docx').read('word/document.xml').decode()
open(sys.argv[1],'w').write(re.sub(r'<[^>]+>','',re.sub(r'</w:p>|</w:tc>','\n',s)))" $TMPDIR/w/supp1.txt
python tools/claims_check.py claims/jeong-2026.yaml paper/10.7554-elife.93994.txt $TMPDIR/w/supp1.txt; git status --short claims paper docs tools
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/jeong-2026.yaml` with 43 claims from the full paper. The quote checker reports 0 problems when Supplementary File 1 is checked alongside the main text. Against the main text alone it flags two p-values, 0.008 and 0.701, which appear only in that supplement.

**Text read**
- **Paper:** the version of record (PMC12768408), with Results, Methods, Discussion and all legends, plus Supplementary File 1. No PDF or images were supplied, so values shown only in figures were not read.
- **Code:** `knowblesse/Lobster` at 2b74d2c. Three helper functions deleted from the repository were read from its history. I did not open the derived data files in that repository, or any Dryad data.

**Counts**

| Item | Claims |
|---|---|
| Total | 43 |
| With a quote | 43 |
| With statistics | 26 (56 entries) |
| With expected values | 20 |
| With a criterion | 43 |

**Details the paper leaves open, with the readings named**
- **Head entry:** first lick (the code) or beam break.
- **Avoidance and escape percentages:** which sessions, and whether trials are pooled or session rates averaged.
- **Pre-surgery behaviour:** mean or median, exact or approximate p, the number of Dunn comparisons, and how the two rats that made no approach in Lob2 were entered.
- **Withdrawal-time clock:** starts at the first lick or the first beam break.
- **Linear model outcome:** mean absolute or mean squared error.
- **Equalised data:** drawn with or without replacement.
- **Non-navigational behaviour:** what the 20% rule means, and which time bins the full-data regressor is scored on.
- **PCA:** all components or the first two; mean or median distance.
- **Clustering:** weighted or unweighted averaging of merged units; the code's average linkage is a variant.
- **Peak width and run-and-stop speed:** the zero level for half maximum, and how speed is smoothed.
- **Unit importance:** what is shuffled, what the 20% removal is compared with, and how the "1% of outliers" is chosen.
- **"Over 80% of units" (Discussion):** three readings of a distance-encoding unit.

**Missing from the paper**
- **No test or measure given:** single-unit place fields, the absence of a 3 s withdrawal peak, run-and-stop responses, clustering robustness, and importance by unit type. Where I had to supply a threshold, the criterion says so. The place-field claim may end up blocked.
- **Zone boundaries and most network settings:** these come only from the code. The code also stops training using the test fold.

**Inconsistencies in the paper, noted in the file**
- The two chi-square values for Type 1 and Type 2 units appear swapped: the printed counts give 34.85 for Type 1 and 18.07 for Type 2.
- The Figure 3D and 3E legends say N = 40, but the text uses 21 sessions.
- Text and legend name different tests for Figure 7C and Figure 4-figure supplement 1.
- The Figure 6D legend contradicts itself about Type 2 units.
- Supplementary File 1 prints the same t value with two different p-values.
- The Methods set the responsive-unit threshold at 3 sigma; the code uses 4. The file follows the Methods.

## End of run

32 turns, 6 minutes, $3.06 at API prices, result: success.
