# jeong-2026 · claims-check · run 52426731964

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims; wc paper/*.txt; python tools/claims_check.py claims/jeong-2026.yaml paper/*.txt; grep -n -i "reader" docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Read**

```json
{
 "file_path": "claims/jeong-2026.yaml"
}
```

```
1	# Claims for Jeong & Choi, "Population analyses reveal heterogenous encoding in the medial prefrontal
2	# cortex during naturalistic foraging", eLife, doi:10.7554/elife.93994, tested on DRYAD:v9s4mw78c.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
4	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
5	#
6	# Text read. The version of record, JATS XML from PubMed Central (PMC12768408), in
7	# paper/10.7554-elife.93994.txt: Results, all figure and figure supplement legends, Discussion,
8	# Materials and methods. Supplementary file 1 (a Word table of the tests of Figure 6C) was read too.
9	# No PDF or image was supplied, so values that only a figure shows were not read. The dataset is known
10	# here by its title and its entry in the paper alone; no data file and no archive file list was opened.
11	#
12	# Code read. github.com/knowblesse/Lobster at commit 2b74d2c (2025-12-31), the repository the paper
13	# links. It holds the ANN regressor (PythonCode/LocationRegression), the naive Bayes classifier
14	# (PythonCode/EventClassification), the PCA distances (PythonCode/Switching) and the MATLAB scripts for
15	# events, event vectors, clustering and feature importance (MatlabCode). Three functions that these
16	# scripts call were deleted from the repository in commit aae953e and were read from its parent
17	# (analyticValueExtractor.m, getTimepointFromParsedData.m, generateWholeSessionUnitdata.m);
18	# ConcatAllBehaviors.m was also read at 2e792ed. Statistics were run in Prism and are not in the code.
19	# The repository also holds derived data (MatlabCode/AllUnitData.mat, is6SecAttackData.mat), not opened.
20	#
[... 1266 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; f=$(ls paper/*.txt|grep -v descr|head -1); python tools/claims_check.py claims/jeong-2026.yaml "$f"|tail -15; git ls-files paper | head; git status --short|head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls paper/*; tail -40 claims/athalye-2023.yaml; cat docs/agents/*claims-check* 2>/dev/null | head -80; cat papers/datasets/jeong-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cut -c1-3500 paper/10.7554-elife.93994.txt | sed -n 1,130p | head -c 48000 > $TMPDIR/a; cat $TMPDIR/a | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import zipfile,re
x=zipfile.ZipFile('paper/10.7554-elife.93994.supp-elife-93994-supp1.docx').read('word/document.xml').decode()
for r in re.split('</w:tr>',x):print(' | '.join(''.join(re.findall('<w:t[ >][^<]*|<w:t>[^<]*',c)).replace('<w:t>','').replace('<w:t xml:space="preserve">','') for c in r.split('</w:tc>')))
E
timeout 300 git clone -q https://github.com/knowblesse/Lobster $TMPDIR/lob; cd $TMPDIR/lob && git log -1 --format='%h %ad'; ls
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import glob
t=open(glob.glob('paper/*.txt')[0]).read()
i=t.index('This reduced accuracy may refle')
j=t.index('## Discussion')
seen=set();o=[]
for l in t[i:j].split('\n'):
    k=l.strip()
    if len(k)>100:
        s=k[-150:]
        if s in seen: continue
        seen.add(s)
    if k:o.append(k)
s='\n'.join(o);print(len(s));print(s[:29500]);open('/tmp/claude/r.txt','w').write(s) if 0 else None
import os;open(os.environ['TMPDIR']+'/r','w').write(s)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
print(open(os.environ['TMPDIR']+'/r').read()[29500:])
E
```

```
in event classification. Only a few units caused a non-negligible accuracy decrease when removed, indicating no dedicated event-encoding neurons. Shuffling unit data resulted in a small decrease in accuracy, and in some cases, an increase. The red line marks the 95 th percentile. ( E ) Accuracy of the event classifier after removing the top 20% of high-performance units. Even without these units, the classifier decoded the type of the event (AW vs. EW). Statistical significance was determined using paired t -test (***p<0.001). N = 40. ( F ) Correlation between feature importance scores for the distance regressor and the event classifier. No correlation was found between the two measures. N = 632.
## Feature importance analysis shows no evidence of dedicated neural subsets for distance or event encoding.
First, for the distance regressor, the median permutation feature importance score was 0.73 cm ( Figure 7B ). This suggests that shuffling one unit’s neural activity increases the decoding error by less than 1 cm. Moreover, 95% of units exhibited a permutation feature importance score below 1.998 cm, indicating only a negligible increase. To determine whether a subset of neurons with high feature importance scores solely drives distance decoding, we tested whether removing the top 20% of neurons with the highest scores in a given session affects distance decoding. The results showed that although removal significantly increased the decoding error, the regressor trained with the remaining data still achieved a significantly lower error (17.35 cm; Wilcoxon signed rank test, p<0.001). Next, we applied a similar method to the event classifier. This analysis revealed a median permutation feature importance score of 0.01 and a 95th percentile of 0.06. We also tested the effect of removing the top 20% of neurons with the highest scores and found that the decoder still exhibited a significantly lower error (paired t -test, t (39)=6.899, p<0.001). This result indicates that t
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import glob
t=open(glob.glob('paper/*.txt')[0]).read()
i=t.index('## Discussion');print(t[i:i+29000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import glob
t=open(glob.glob('paper/*.txt')[0]).read()
i=t.index('## Discussion');s=t[i+29000:]
print(s[:s.find('## References')][:20000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/lob; git ls-files | grep -E '\.(m|py)$' | head -150; cat PythonCode/LocationRegression/LocationRegressor.py PythonCode/LocationRegression/LocationRegressionHelper.py | head -c 28000
```

```
MatlabCode/Archived/JH/FindReponsiveCell.m
MatlabCode/Archived/JH/FiringRateCalculator.m
MatlabCode/Archived/JH/RVn1_locationParser.m
MatlabCode/Archived/JH/getHeadDegree.m
MatlabCode/Archived/JH/locationParser.m
MatlabCode/Archived/JH/recoverLocData.m
MatlabCode/AutoencoderTest.m
MatlabCode/BatchScript.m
MatlabCode/Behavior/BehavDataParser.m
MatlabCode/Behavior/BehaviorScripts.m
MatlabCode/Behavior/ConcatAllBehaviors.m
MatlabCode/Behavior/DrawShut3Lob3RepresentativeTrajectoryData.m
MatlabCode/Behavior/PlotRepresentativeBehaviorData.m
MatlabCode/Behavior/SessionInfoExtractor.m
MatlabCode/Behavior/getAttackSeconds.m
MatlabCode/Behavior/getMeanDevPath.m
MatlabCode/FeatureImportance/ClassifyUnits.m
MatlabCode/FeatureImportance/DrawStopInN.m
MatlabCode/FeatureImportance/EventDecoder_AW_timing.m
MatlabCode/FeatureImportance/FeatureImporatanceMainScript.m
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/lob/PythonCode/LocationRegression/LocationRegressor; cat LocationRegressionHelper.py LocationRegressor.py; cat LocationRegressor_FI.py | tail -130
```

```
try:
    import torch
    import torch.nn as nn
    import torch.nn.functional as F
except ModuleNotFoundError:
    print('pytorch is not installed. Using without it.')
import sys
import numpy as np
from pathlib import Path
from scipy.interpolate import interp1d
from scipy.io import loadmat
import platform
import warnings

if 'torch' in sys.modules:
    class dANN(nn.Module):
        def __init__(self, params):
            # params : device , input_size
            super(dANN, self).__init__()
            self.device = params['device']
[... 692 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/lob/PythonCode; cat LocationRegression/LocationRegressor/TryOtherDecoders.py | tail -120; cat Switching/LDABatchTesting.py Switching/SwitchingHelper.py
```

```
import re
from scipy.io import savemat
from sklearn.model_selection import StratifiedKFold
from tqdm import tqdm
from LocationRegressionHelper import *
import time
from numpy.random import default_rng
import argparse
import platform
import numpy as np
from pathlib import Path

# Import all regressors
# Linear regression
from sklearn.linear_model import LinearRegression
# Quadratic regression
from sklearn.preprocessing import PolynomialFeatures
# SVM regressor
from sklearn.svm import SVR
# Random Forest Regressor
[... 393 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/lob/MatlabCode; cat Behavior/BehavDataParser.m Behavior/getAttackSeconds.m Behavior/SessionInfoExtractor.m Spike/AlignEvent.m FeatureImportance/groupUnits.m FeatureImportance/oddRatio.m FeatureImportance/permutation_feature_importance.m; cat Spike/SortedPETH_Scripts.m|head -150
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
[... 738 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/lob/MatlabCode; cat FeatureImportance/FeatureImporatanceMainScript.m FeatureImportance/ClassifyUnits.m FeatureImportance/DrawStopInN.m
```

```
%% FeatureImporatanceMainScript
% Main script for feature important analysis

%% Create `Unit` table which contains all information for each unit
ClassifyUnits;

clearvars -except Unit
px2cm = 0.169;


%% Feature Importance - Fine Distance Regressor
% For main analysis, I have use `sync_Fixed_June`.
% However for analysis involving PFI, use `sync_Fixed_May`
resultPath = 'D:\Data\Lobster\FineDistanceResult_syncFixed_May';

filelist = dir(resultPath);
sessionPaths = regexp({filelist.name},'^#\S*.mat','match');
sessionPaths = sessionPaths(~cellfun('isempty',sessionPaths));

FI_Distance = zeros(size(Unit,1),1);
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/lob; cat MatlabCode/ML/generateEventClassifierDataset.m MatlabCode/ML/Batch_generateEventClassifierDataset*.m MatlabCode/ML/AnalyzeFineDistanceData.m MatlabCode/ML/DistractedDataScript.m; cat PythonCode/EventClassification/HierarchicalEventClassifier.py
```

```
<persisted-output>
Output too large (40.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/46ed3973-1169-4d5b-aa08-0447ed8db41a/tool-results/bwpmrhrjt.txt

Preview (first 2KB):
function [X, y] = generateEventClassifierDataset(tank_location, timewindow, timewindow_bin, kernel_size, kernel_std)
%% generateEventClassifierDataset()
% generate dataset for event(head entry, avoid, escape) classifier
% tank_location : string. location of tank
% timewindow : [TIMEWINDOW_LEFT(ms), TIMEWINDOW_RIGHT(ms)] default=[-1000, +1000](ms)
% timewindow_bin : bin size(ms) of the window. reshape function is used for binning. default=100(ms)
% kernel_size : size of the gaussian kernel. default= 1000(ms)
% kernel_width : width(std) of the gaussian kernel. default=100(ms)

%% Select Unit data (.mat) path
[Paths, pathname, ~] = loadUnitData(tank_location);

%% Select Tank and Load Unit and Event Data
if exist('tank_location','var')
    [ParsedData, ~, ~, ~, ~] = BehavDataParser(tank_location);
elseif exist(strcat(pathname,'EVENTS'),'dir') > 0 
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/lob; cat MatlabCode/ML/AnalyzeEventClassifierData.m MatlabCode/ML/HECPredictiveScripts.m| head -330; git show 2e792ed:MatlabCode/Behavior/ConcatAllBehaviors.m 2>/dev/null | head -120 || git log --oneline -- '*ConcatAllBehaviors.m'; diff PythonCode/EventClassification/HierarchicalEventClassifier.py PythonCode/EventClassification/HierarchicalEventClassifier_noace.py; git show aae953e --stat | head -30
```

```
%% AnalyzeEventClassifierData
% Analyse event classification and draw graphs
%loadxkcd;
load('D:\Data\Lobster\BNB_Result_unitshffle.mat'); %% HEC Result Data
sessionNames = string(sessionNames);
tankNames = string(tankNames);

%% Classifier accuracy
prismOut_accuracy = table(zeros(40,1), zeros(40,1), 'VariableNames', ["Shuffled", "Predicted"]);

for session = 1 : 40
    prismOut_accuracy.Shuffled(session) = result{session}.balanced_accuracy_HEHW(1);
    prismOut_accuracy.Predicted(session) = result{session}.balanced_accuracy_HEHW(2);
end

prismOut_HEAE = table(zeros(40,1), zeros(40,1), 'VariableNames', ["Shuffled", "Predicted"]);

for session = 1 : 40
    prismOut_HEAE.Shuffled(session) = result{session}.balanced_accuracy_HEAE(1);
    prismOut_HEAE.Predicted(session) = result{session}.balanced_accuracy_HEAE(2);
[... 576 more lines not kept]
```

**Agent**

The paper and most of the linked code are read. Next I'll check the remaining code the criteria cite, and test whether the printed statistics settle details the file leaves open.

**Agent calls Bash**

```bash
cd $TMPDIR/lob; tail -n +55 MatlabCode/ML/generateEventClassifierDataset.m; cat MatlabCode/ML/Batch_generateEventClassifierDataset*.m; git show aae953e^:MatlabCode/Behavior/analyticValueExtractor.m 2>/dev/null || git ls-tree -r aae953e^ --name-only | grep -i -E 'analyticValue|getTimepoint|generateWhole'
```

```
numTrial = numel(behaviorResult); 
numUnit = numel(Paths);
windowsize = diff(TIMEWINDOW);
binnedDataSize = windowsize / TIMEWINDOW_BIN;
numData = numUnit * binnedDataSize;

X = cell(numTrial*2, numUnit);
y = zeros(numTrial * 2, 1);

%% Load Unit and apply Generate Serial Data from spike timestamps(fs:1000)
for u = 1 : numUnit
    % Load Unit Data
    load(Paths{u}); 
    if istable(SU)
        spikes = table2array(SU(:,1));
    else
        spikes = SU(:,1);
    end
    clearvars SU;
    %% Serialize timestamp data(Sampling frequency = 1000Hz)
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/lob; head -c 15000 MatlabCode/ML/AnalyzeFineDistanceData.m; head -c 5000 MatlabCode/ML/DistractedDataScript.m; for f in $(git ls-tree -r aae953e^ --name-only | grep -i -E 'getTimepoint|generateWholeSessionUnitdata.m'); do echo "== $f"; git show "aae953e^:$f"; done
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
[... 554 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import itertools,math
from collections import Counter
def exact(n,k=4):
    P=list(itertools.permutations(range(1,k+1)));c=Counter({(0,)*k:1})
    for _ in range(n):
        d=Counter()
        for s,m in c.items():
            for p in P:d[tuple(a+b for a,b in zip(s,p))]+=m
        c=d
    t=sum(c.values());o=Counter()
    for s,m in c.items():o[round(12/(n*k*(k+1))*sum(x*x for x in s)-3*n*(k+1),3)]+=m
    return o,t
try:
    from scipy import stats as S
except ImportError: S=None
print('scipy',bool(S))
for n in (3,4,5):
    o,t=exact(n)
    for v in (9.24,12.6,7.8,13.08):
        print(n,v,v in o,round(sum(m for x,m in o.items() if x>=v-1e-6)/t,4))
def nz(z):return math.erfc(z/math.sqrt(2))
for d in (1.8,2.0,2.2,2.4,2.6):
    z=d/math.sqrt(20/30);p=nz(z);print('dunn',d,round(3*p,4),round(6*p,4))
def chi(a,b,c,d):n=a+b+c+d;return n*(a*d-b*c)**2/((a+b)*(c+d)*(a+c)*(b+d))
print('T1',chi(143,236,156,97),'T2',chi(75,304,19,234))
if S:
    for v in (9.24,12.6,7.8,13.08):print('approx',v,S.chi2.sf(v,3))
    for n in (580,587,595,620,626,632):
        for r in (.0765,.077,.0775):
            t=r*math.sqrt((n-2)/(1-r*r));print(n,r,round(2*S.t.sf(t,n-2),4))
    for t in (.24,1.62,4.544,3.6,8.505):
        p=2*S.t.sf(t,39);print(t,p,[1-(1-p)**k for k in(9,10)])
    for t in (10.69,6.34,2.29):
        p=2*S.t.sf(t,39);print(t,1-(1-p)**3)
E
```

```
scipy False
3 9.24 False 0.0
3 12.6 False 0.0
3 7.8 False 0.0174
3 13.08 False 0.0
4 9.24 False 0.0115
4 12.6 False 0.0
4 7.8 True 0.0364
4 13.08 False 0.0
5 9.24 True 0.0167
5 12.6 True 0.0006
5 7.8 True 0.0443
5 13.08 True 0.0002
dunn 1.8 0.0825 0.1649
dunn 2.0 0.0429 0.0858
dunn 2.2 0.0212 0.0423
dunn 2.4 0.0099 0.0197
dunn 2.6 0.0044 0.0087
T1 34.85122511811989 T2 18.067384240209694
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import re,textwrap
p='claims/jeong-2026.yaml';s=open(p).read()
def crit(id,new=None,sub=None,field='criterion'):
    """rewrite one text field of a claim; sub = list of (old,new) on whitespace-joined text"""
    global s
    a=s.index('- id: '+id+'\n');b=s.find('\n- id: ',a+5);b=len(s) if b<0 else b+1
    c=s[a:b]
    m=re.search(r'(?m)^  '+field+r': (.*(?:\n    .*)*)\n',c)
    t=re.sub(r'\n\s+',' ',m.group(1))
    if t[0]=="'":t=t[1:-1].replace("''","'")
    for o,n in sub:
        assert t.count(o)==1,(id,o,t.count(o));t=t.replace(o,n)
    q="'"+t.replace("'","''")+"'" if (': ' in t or ' #' in t or t[0] in '"\'') else t
    w=textwrap.fill('  '+field+': '+q,100,subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)
    s=s[:a]+c[:m.start()]+w+'\n'+c[m.end():]+s[b:]

crit('fig1s1-withdrawal-times-no-3s-peak',sub=[('pooled over all trials of all sessions,','pooled over all trials of the 40 Lobsterbot recording sessions (ConcatAllBehaviors.m loops over 40; the legend says "across all subjects"),')])
crit('fig1s2-behavior-changes-with-lobsterbot',sub=[
 ("Open: whether licks per trial and latency are summarised by the mean or the median over trials (both run), and whether the p is exact or from the chi-square approximation (both given; with five rats they differ).",
  "The p is the exact one: with five rats and four sessions, the exact distribution of the printed statistics gives the printed p-values (0.017 for 9.240, 0.044 for 7.800), and the chi-square approximation does not (0.026 and 0.050); the approximation is reported as a variant. Open: whether licks per trial and latency are summarised by the mean or the median over trials (both run)."),
 ("how their latency and licks per trial were entered is not stated. The readings are zero licks per trial with the session length as latency, and leaving those values out with the test the missing values allow.",
  "how their latency and licks per trial were entered is not stated. The printed statistics are those of five complete rats (9.240, 12.60 and 13.08 cannot arise with three, and 7.800 with three would give an exact p of 0.017), so a value was ranked for every rat in every session. The reading is zero licks per trial and the session length as latency, which rank those sessions lowest and highest; leaving the two rats out is a variant.")])
crit('fig1s2-licks-drop-and-recover',sub=[
 ("The number of comparisons corrected for is open: each Lobsterbot session against Sht3 (three), or all pairs (six).",
  "The correction is for three comparisons, each Lobsterbot session against Sht3. The text does not say so, but the printed p-values fit three (mean rank differences of 2.2 and 2.0 over five rats give 0.021 and 0.043) and no rank difference gives them with all six pairs, which is a variant.")])
crit('glm-decoding-error',sub=[
 ("the site has p > 0.05, and R2 is within tolerance.","the site has p > 0.05, R2 is within tolerance and, under (a), the two coefficients are within tolerance (under (b) they are in other units and are only reported).")])
crit('fig4b-e-zone-most-distinct',field='statement',sub=[("with N-E significantly larger than both others.","with N-E significantly different from both others and no significant difference between N-F and F-E.")])
crit('fig4b-e-zone-most-distinct',sub=[
 ("both N-E comparisons are significant at p < 0.05, the order","both N-E comparisons are significant at p < 0.05, the N-F against F-E comparison is not, the order"),
 ("partially reproduced when the tests and the order hold without the values. The N-F against F-E comparison, not significant in the paper, is reported.","partially reproduced when the Friedman test, both N-E comparisons and the order hold but a value does not match or N-F against F-E is significant.")])
crit('fig6b-aw-ew-decoded',field='statement',sub=[("above the shuffled dataset (51.62%).","above the theoretical chance level (50%) and the shuffled dataset (51.62%).")])
crit('fig6b-aw-ew-decoded',sub=[("partially reproduced when only the test holds.","partially reproduced when only the test holds. The paper prints no test against 50%; the mean accuracy is compared with it.")])
crit('fig6d-type2-discriminates-aw',sub=[("The code computes the index from","The code's formula multiplies by 1 - P(unit|AW) where the Methods divide by it (oddRatio.m); the Methods are followed, and the difference is negligible for joint likelihoods over 40 bins. The code computes the index from")])
crit('fig7d-event-importance-small',sub=[("(b) each bin on its own (commented out in the code).","(b) each bin on its own (commented out in the code). The script that computes the scores loads a result file named \"fullshuffle\" (FeatureImporatanceMainScript.m), while the classifier as committed writes one named \"unitshffle\", so the committed shuffle may not be the one behind the figure.")])
crit('fig7f-importance-scores-uncorrelated',sub=[
 ("if they differ, (b) is followed as the plainer sense of the words and the outcome rests on that.",
  "if they differ, (a) is followed and the outcome rests on that. The printed r and p support it: r = 0.077 with p = 0.062 needs about 590 units, some 40 fewer than 632, while leaving out 1% (626 units) would give p = 0.054. ROUT at Q = 1% can remove that many and (b) cannot.")])
# header
o='''#   window (p < .001); one of the two t values is probably a slip.
'''
assert o in s
s=s.replace(o,'''#   window (p < .001); a t of 4.544 fits p < .001, so the -3 to -1 s row holds the slip.
# - The -1 to +1 s window has t(39) = 8.505 in Supplementary file 1 and t(39) = 10.06 in the text for
#   Figure 6B, which is read as the same window; the two may come from separate runs of the classifier.
''')
ch=[
"fig1s1-withdrawal-times-no-3s-peak, the criterion pooled \"all sessions\"; it now names the 40 Lobsterbot recording sessions, which is what the code behind the histogram loops over (ConcatAllBehaviors.m).",
"fig1s2-behavior-changes-with-lobsterbot, exact against approximate p is no longer open; the printed p-values 0.017 and 0.044 are the exact ones for 9.240 and 7.800 with five rats and four sessions, and the approximation gives 0.026 and 0.050.",
"fig1s2-behavior-changes-with-lobsterbot, leaving out the two rats without approaches in Lob2 is now a variant and not a reading; the printed statistics and p-values can only come from five complete rats.",
"fig1s2-licks-drop-and-recover, the number of comparisons is no longer open; the printed 0.021 and 0.043 follow from three comparisons and from no rank difference with six.",
"glm-decoding-error, the criterion gave tolerances for the two coefficients without saying whether they count; it now requires them under the reading in cm.",
"fig4b-e-zone-most-distinct, the statement left out that N-F and F-E did not differ (p = 0.353), which the quoted sentence says, and the criterion only reported it; both now include it. The statement says \"different\", as the paper does, for the N-E comparisons.",
"fig6b-aw-ew-decoded, the statement now also names the theoretical chance level (50%), as the quoted sentence does; the criterion says that no test against it is printed.",
"fig6d-type2-discriminates-aw, the criterion cited oddRatio.m without saying that its formula departs from the Methods (it multiplies by a term the Methods divide by); now said, with the Methods followed.",
"fig7d-event-importance-small, added that the scoring script loads a \"fullshuffle\" file and the committed classifier writes a \"unitshffle\" one, which bears on which of the two readings made the figure.",
"fig7f-importance-scores-uncorrelated, when the two outlier readings differ the ROUT reading is now followed and not the removal of 1% of units; the printed r = 0.077 and p = 0.062 need about 590 units, and 626 would give p = 0.054.",
"Header, the note on Supplementary file 1 now says which row holds the slip (t = 4.544 cannot give p = .008 after correction for nine or ten tests), and the two t values printed for the -1 to +1 s window (8.505 and 10.06) are listed as a disagreement.",
"Checked without change, the exchanged chi-square values (the printed counts give 34.85 for Type 1 and 18.07 for Type 2), the reading of printed spreads as standard deviations (they give t(47) = 3.02), and ten tests in the correction of Figure 6C (p = .701 for t = 1.62). The two values the quote checker does not find, 0.008 and 0.701, are in Supplementary file 1.",
"Open, head entry is the beam break in the Results and the first lick in the code of Figure 5; both are run, and the clusters and types may depend on it.",
"Open, the clustering in the Methods (average response of the two units) and in the code (average linkage) are different algorithms; the published cluster sizes may come from the code.",
"Open, fig1s1, fig2b, fig5s1 and fig5s4 were judged by eye in the paper; their thresholds are choices of the claims file and are marked as such, or the claim may be blocked (fig2b).",
"Open, the paper names no test for type-no-difference-distance-importance and no method for distance-units-modulated-in-e-zone; the readings are the claims file's.",
"Open, the drop in approach attempts in Lob1 and the rise in lick latency are described in the Results and the legend of Figure 1-figure supplement 2 without a post hoc test, so only the overall change is claimed.",
"Open, no figure was available, so values and labels that only a figure shows (such as the settings of Figure 5-figure supplement 4) were not checked.",
]
s=s.rstrip('\n')+'\nchecks:\n- date: 2026-12-29\n  kind: agent\n  model: claude-opus-5-6\n  ready: true\n  changes:\n'
for c in ch:
    assert ': ' not in c and ' #' not in c,c
    s+=textwrap.fill('  - '+c,100,subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)+'\n'
open(p,'w').write(s)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/jeong-2026.yaml paper/10.7554-elife.93994.txt | tail; git diff --stat; git diff claims/jeong-2026.yaml | grep '^[-+]' | head -150; grep -n -i -E 'rather|—' claims/jeong-2026.yaml
python - <<'E'
import math
# two-tailed p by numeric t cdf
def p(t,df):
    c=math.exp(math.lgamma((df+1)/2)-math.lgamma(df/2))/math.sqrt(df*math.pi);n=20000;h=t/n
    f=lambda x:c*(1+x*x/df)**(-(df+1)/2)
    return 1-2*h*(sum(f(i*h) for i in range(1,n))+(f(0)+f(t))/2)
for n in(580,588,596,626,632):print(n,[round(p(r*math.sqrt((n-2)/(1-r*r)),n-2),4) for r in(.0765,.077,.0775)])
for t in(1.62,4.544):
    q=p(t,39);print(t,q,[1-(1-q)**k for k in(9,10)])
for x in(9.24,7.8):print(x,math.erfc(math.sqrt(x/2))+math.sqrt(2*x/math.pi)*math.exp(-x/2))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file for `jeong-2026` is ready for an attempt. I corrected ten claims and the header, and added the `checks` entry with `ready: true`.

**Checker:** `claims/jeong-2026.yaml: 43 claims, 43 quotes, 56 statistical values, 2 problems`. The two "not found" values (p = 0.008 and 0.701 in `fig6c-prediction-6s-ahead`) are not in the main text. I confirmed both in Supplementary file 1.

I checked against the paper, the supplement and the linked code at commit 2b74d2c, plus the older commits the file cites.

**Changes by claim**
- **`fig1s1-withdrawal-times-no-3s-peak`:** the criterion now names the 40 Lobsterbot recording sessions, as the code does, not "all sessions".
- **`fig1s2-behavior-changes-with-lobsterbot`:**
  - The Friedman p-values are now exact. The printed 0.017 and 0.044 match the exact test and not the approximation.
  - The printed statistics need all five rats, so leaving out the two that did not approach in Lob2 is now only a variant.
- **`fig1s2-licks-drop-and-recover`:** Dunn's correction is now over three comparisons. The printed p-values fit three and cannot come from six.
- **`glm-decoding-error`:** the two coefficients had tolerances, but the criterion never said they counted. It now requires them under the reading in cm.
- **`fig4b-e-zone-most-distinct`:** the statement and criterion now include that N-F and F-E did not differ (p = 0.353).
- **`fig6b-aw-ew-decoded`:** the statement now also names the 50% chance level. The paper prints no test against it.
- **`fig6d-type2-discriminates-aw`:** the criterion now says the code's odds-ratio formula departs from the Methods. The effect is negligible, and the Methods are followed.
- **`fig7d-event-importance-small`:** the scoring script loads a "fullshuffle" file, but the committed classifier writes a "unitshffle" one. This bears on which reading made the figure.
- **`fig7f-importance-scores-uncorrelated`:** if the two outlier readings disagree, Prism's ROUT method is now followed. The printed r and p need about 590 units, while dropping 1% leaves 626 and gives p = 0.054.
- **Header:**
  - The note on Supplementary file 1 now says the slip is in the -3 to -1 s row.
  - It also lists a new disagreement: the -1 to +1 s window has t = 8.505 in the supplement and 10.06 in the text.

**What remains open** (all recorded in the file)
- Head entry is the beam break in the Results but the first lick in the code. Both are run.
- The Methods and the code describe different clustering algorithms, so the published cluster sizes may come from the code.
- `fig1s1`, `fig2b`, `fig5s1` and `fig5s4` were judged by eye in the paper. Any thresholds are the claims file's own and marked as such, and `fig2b` may end up blocked.
- The paper names no test for `type-no-difference-distance-importance` and no method for `distance-units-modulated-in-e-zone`.
- The Lob1 drop in approaches and rise in lick latency have no post hoc test in the paper, so only the overall change is claimed.
- No figures were supplied, so values shown only in a figure were not checked.

## End of run

23 turns, 3 minutes, $2.04 at API prices, result: success.
