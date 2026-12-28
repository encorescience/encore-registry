# gomez-2023 · claims · run 51841564120

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt; head -20 paper/*.txt | cut -c1-600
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
grep -n '^#' docs/protocol.md; awk '/^## .*[Rr]eader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md | head -c 28000; ls -la paper; wc paper/*.txt; ls claims | grep -i gomez; cat schemas/claims.schema.json | head -c 14000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.82103.txt",
 "limit": 260,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.82103.txt",
 "offset": 261,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers papers/datasets | head -30; cat papers/datasets/gomez-2023* 2>/dev/null; grep -rl "gomez-2023\|18931zd1w" . --include=* 2>/dev/null | head; ls claims | head -20; grep -L '^dataset:' claims/*.yaml | head -3
```

```
papers:
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml

papers/datasets:
adams-2017.yaml
aimon-2019.yaml
aksenov-2026.yaml
alasfour-2024.yaml
allen-2026.yaml
alonso-2020.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
[... 49 more lines not kept]
```

**Agent**

The text includes the Methods and the figure supplement legends. Next I'll read the linked code, and the dataset's description only.

**Agent calls Bash**

```bash
cd "$TMPDIR" && git clone -q https://github.com/lexjgomez/Gomez_et_al_2023 code_gomez && cd code_gomez && git log --format='%H %ad %s' | head; find . -path ./.git -prune -o -type f -printf '%s %p\n'
```

```
53d289b76363d841590cb78182402175c997887d Mon Jan 23 09:40:29 2023 -0500 Update FiringRate_Movement_NoMovement.m
58bb298ebc449fc4106bc4ecf16073b05567eea2 Mon Jan 23 09:40:10 2023 -0500 Update Firing_Rate_by_State
89092b261352e2ed14a918533492e184f1803519 Mon Jan 23 09:40:00 2023 -0500 Update PorportionResponsive
609fdc90ba64d4722aa46ef8c5eae1ba18cfcdbc Mon Jan 23 09:38:48 2023 -0500 Update FiringRate_Movement_NoMovement.m
91ec28f5793d82dcab3ab7d38e75865fdf0134a5 Mon Jan 23 09:38:02 2023 -0500 Update Firing_Rate_by_State
ee3cf977321ee7200537f06d6375c90622368f00 Mon Jan 23 09:35:52 2023 -0500 Update FiringRate_Movement_NoMovement.m
5a40f3b3b98a22ac5fdfed7d6ccc1d39499dc9da Thu Jan 19 13:06:19 2023 -0500 Add files via upload
62c8970a7df0fda661522d56000dd660a0083b20 Thu Jan 19 13:05:33 2023 -0500 Create Keep_Responsive
383e5b2785edc0560824f71030e9971969bcec9e Thu Jan 19 12:59:43 2023 -0500 Create Spindles_by_State
d7812943adac2a264fbb712d5d24e7a74ddf77e2 Thu Jan 19 12:56:10 2023 -0500 Update README.md
503 ./README.md
2093 ./Firing_Rate_by_State
7805 ./FiringRate_Movement_NoMovement.m
2328 ./Dependencies/FiringRates
2386 ./Dependencies/Keep_Responsive
1513 ./Dependencies/Keep_ResponsiveArea
1832 ./Dependencies/lxcorrel.m
7181 ./PorportionResponsive
4900 ./Spindles_by_State
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/dryad.json'))
def walk(o):
    if isinstance(o,dict):
        if any('18931zd1w' in str(v) for v in o.values() if not isinstance(v,(dict,list))):
            for k,v in o.items():
                if k in('title','description','abstract','name','id','doi'): print(k,':',str(v)[:3000])
            print('keys',list(o))
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
walk(d)
E
head -30 claims/adams-2017.yaml
```

```
id : 18931zd1w
name : Activity in developing prefrontal cortex is shaped by sleep and sensory experience
doi : 10.5061/dryad.18931zd1w
keys ['id', 'name', 'url', 'doi', 'published_version', 'version_number', 'published', 'license', 'asset_count', 'size_gb', 'data_standards', 'files', 'readme', 'code', 'species', 'approaches', 'keywords', 'papers', 'catalystneuro']
# Claims for Adams (2017), PLoS ONE 12(11), e0188226, on PhysioNet tappy (Tappy Keystroke Data).
# Written by an agent (model claude-opus-5-5, Claude Code, runner GitHub Actions), 2026-12-03,
# protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record as served by Europe PMC (PMC5708704, open access JATS,
# flattened to paper/10.1371-journal.pone.0188226.txt), with Introduction, Materials and
# methods, Results and discussion, Conclusion, Tables 1 to 9 and the figure legends. The paper
# has no supplement. No PDF was available. The two display equations (Eq 1, the n-tuple
# sequence, and Eq 2, the weighted combination of probabilities) were lost in extraction; the
# sentences around Eq 2 say it is a weighted mean of the Hold and Latency probabilities with
# Wt = 1.2 on Latency, and its exact form is named as open below. Figs 1 to 9 are images; Fig 3
# (the keyboard area captured) is described in the text only.
#
# Code: the paper links no code. Features were extracted by a custom VB.NET application with the
# Math.NET Numerics library, and the classification used Python and scikit-learn with default
# parameters (Materials and methods, Data analysis and Data reliability and cross-validation);
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code_gomez" && for f in README.md Firing_Rate_by_State FiringRate_Movement_NoMovement.m Dependencies/* PorportionResponsive Spindles_by_State; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (30.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/134d01a0-7337-4108-8de3-5d61d341efc6/tool-results/b2e1ntptk.txt

Preview (first 2KB):
=== README.md
# Gomez_et_al_2023
Repository for code used in Gomez et al. 2023: "Activity in developing prefrontal cortex is shaped by sleep and sensory input"

This repository contains the main scripts for determining firing rate by state (and by periods of movement/no movment), the proportion of responsive neurons within an area, and spindle bursts by state. These codes are meant to be run on the database constructed for "Gomez et al. 2023", which is hosted on Dryad (https://doi.org/10.5061/dryad.18931zd1w). 
=== Firing_Rate_by_State
%% Firing Rate By State 
% Requries the main database for either M1-M2 recordings or M1-mPFC recordings, which will be listed in the variable space as "Database" once imported

%separate database by age
count8 = 1; count12 = 1;
for k = 1:length(Database)
    age = Database(k).age;
    if age < 10
        p8DB(count8) = Database(k);
        count8 = count8 +1; 
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 43,75p docs/protocol.md; ls -t claims/*.yaml | head -3; grep -ln "elife\|spindle" claims/*.yaml | head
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
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code_gomez" && sed -n 25,200p Firing_Rate_by_State; echo =====FR; cat Dependencies/FiringRates; echo ====MVT; cat FiringRate_Movement_NoMovement.m
```

```
Neurons1 = cCase.Neurons1;
    Neurons2 = cCase.Neurons2; 
    ranges = cCase.ranges;
    getRanges = [3]; 
    [fRateN1] = FiringRates(Neurons1, ranges, getRanges); 
    [fRateN2] = FiringRates(Neurons2, ranges, getRanges);

    N1neu = zeros(length(fRateN1),3);
    avgN1 = zeros(length(fRateN1),2);
    for t = 1:length(fRateN1)
        N1neu(t,1) = fRateN1(t).ActiveSleep/(fRateN1(t).ActiveSleep); %normalize by AS firing rate 
        N1neu(t,2) = fRateN1(t).ActiveWake/(fRateN1(t).ActiveSleep);
        N1neu(t,3) = fRateN1(t).BeQuiet/(fRateN1(t).ActiveSleep);
        avgN1(t,1) = fRateN1(t).avgRate;
        avgN1(t,2) = fRateN1(t).ActiveSleep;
    end 

    N2neu = zeros(length(fRateN2),3);
    avgN2 = zeros(length(fRateN2),2);
    for tt = 1:length(fRateN2)
[... 316 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code_gomez" && cat Dependencies/Keep*; echo; echo ====XC; cat Dependencies/lxcorrel.m; echo ====PR; cat PorportionResponsive
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code_gomez" && cat Spindles_by_State
```

```
%% lxKeepResponsive
%   This script allows you to go through all of yor neurons and keep only
%   the ones that are "responsive" to your chosen event/stimulus. You can
%   determine responsivity by either 1) X the standard deviation (STD)
%   from the baseline, or 2) by X the mean firig rate of that neuron
%   across the whole time (not on a trial basis). This second method is
%   better to use if you are comparing events that happen during different
%   states (as active sleep usually has a higher firing rate). 
%   
%   Inputs:
%       Neurons     a structure containing all neurons and firing times
%       events      event times in a 1xN double
%       params
%
% Last updated: 3/29/22, LJG
% Last annotated: 7/13/2022, LJG

function [RNeurons, Neurons] = Keep_Responsive (Neurons, events, params)

binsize = params.bins; 
[... 375 more lines not kept]
```

```
%% SPINDLES BY STATE
% requires the database "SpindleStats" from Dryad

DBlength = 2;
for bT = 1:DBlength
    
    if bT == 1
        DB = 'RFA';
    else
        DB = 'PFC';
    end 
    
    thisDB = SpindleStats.(DB).Case;
    %extract SB by State
    for k = 1:length(thisDB)
        curCase = thisDB(k);
        cRanges = curCase.ranges; 
        onsetR1 = curCase.Raw1.StartTime;
        onsetR2 = curCase.Raw2.StartTime;

[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
try:
    from scipy import stats as s
except ImportError:
    raise SystemExit('no scipy')
p=lambda t,d:2*s.t.sf(t,d)
print('ISI 3.36',p(3.36,5),p(3.36,10),'D',3.36*(2/6)**.5, 3.36/6**.5)
print('mvt ur',87.14/6.75,'sal',10.84/5.84,'D one-sample',11.9/6**.5)
print('F 5.35',s.f.sf(5.35,1,7),s.f.sf(5.35,1,8),'6.11',s.f.sf(6.11,1,7))
print('fr',p(3.83,10),p(5.01,10),3.83*(1/3)**.5,5.01*(1/3)**.5)
print('2.28',p(2.28,7),'2.53',p(2.53,8),'5.91',p(5.91,7),'4.06',p(4.06,7),'2.16',p(2.16,7),'1.64',p(1.64,5),p(1.64,10))
print('5.79',p(5.79,7),5.79/8**.5,'4.27',p(4.27,7),4.27/8**.5,'3.51',p(3.51,7),p(3.51,8),3.51/8**.5)
print('3.13',p(3.13,7),p(3.13,8),'4.38',p(4.38,7),'3.17',p(3.17,7),'3.805',p(3.805,7))
E
grep -h -B3 -A3 "SEM" claims/*.yaml | grep -i toler | head
```

```
no scipy
    fall within tolerance under one reading.
    tolerance: 11
  criterion: Tolerance is the paper's SEM. For each pair (a V-shaped and a claw-like component of
#   234.087 against 229.5). Tolerances below are 10% of each mean: the ± values are the spread over
    tolerance: 22
  criterion: Tolerances are the SEMs of Supplementary Table 5, the uncertainty of each weekly mean.
    CO2SYS output. Reproduced when all six are within tolerance.
  - {quantity: epoch 4 ramp slope, value: 12.25, tolerance: 0.88}
    shown. The SEM is the regression's standard error. The tolerance is the paper's SEM. The
  - {quantity: time of epoch 2' peak (OL_L), value: 1.84, tolerance: 0.01, unit: s}
```

**Agent calls Bash**

```bash
python3 - <<'E'
from math import *
def p(t,d):
    c=gamma((d+1)/2)/(sqrt(d*pi)*gamma(d/2)); n=200000;h=t/n
    f=lambda x:c*(1+x*x/d)**(-(d+1)/2)
    return 1-2*h*(sum(f(i*h) for i in range(1,n))+(f(0)+f(t))/2)
P=lambda t,*d:print(t,[(k,round(p(t,k),5)) for k in d])
P(3.36,5,10);P(sqrt(5.35),7,8);P(sqrt(6.11),7);P(3.83,10);P(5.01,10)
for t in(2.28,2.53,5.91,4.06,2.16,5.79,4.27,3.51,3.13,4.38,3.17,3.805,4.44):P(t,7,8)
P(1.64,5,10);P(3.18,10);P(11.9,5)
print('D', 3.36/sqrt(3),3.36/sqrt(6),3.18/sqrt(3),3.83/sqrt(3),5.01/sqrt(3),11.9/sqrt(6),5.79/sqrt(8),4.27/sqrt(8),3.51/sqrt(8))
print(87.14/6.75,10.84/5.84)
E
```

```
3.36 [(5, 0.02011), (10, 0.00724)]
2.3130067012440754 [(7, 0.05395), (8, 0.04946)]
2.471841418861655 [(7, 0.04272)]
3.83 [(10, 0.00332)]
5.01 [(10, 0.00053)]
2.28 [(7, 0.05664), (8, 0.05207)]
2.53 [(7, 0.03923), (8, 0.03526)]
5.91 [(7, 0.00059), (8, 0.00036)]
4.06 [(7, 0.00481), (8, 0.00363)]
2.16 [(7, 0.06761), (8, 0.06279)]
5.79 [(7, 0.00067), (8, 0.00041)]
4.27 [(7, 0.0037), (8, 0.00272)]
3.51 [(7, 0.00986), (8, 0.00796)]
3.13 [(7, 0.01661), (8, 0.01402)]
4.38 [(7, 0.00323), (8, 0.00235)]
3.17 [(7, 0.01571), (8, 0.01319)]
3.805 [(7, 0.00667), (8, 0.0052)]
4.44 [(7, 0.00301), (8, 0.00217)]
1.64 [(5, 0.16193), (10, 0.13204)]
3.18 [(10, 0.00982)]
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/gomez-2023.yaml <<'E'
# Claims for Gomez, Dooley & Blumberg (2023), eLife 12, e82103, on Dryad 18931zd1w.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record, as PubMed Central JATS XML flattened to
# paper/10.7554-elife.82103.txt (PMC9901933), with Results, Methods, all figure legends and the
# legends of the figure supplements (Figure 2-S1, 3-S1, 6-S1 and 7-S1). The text names no other
# supplement. No PDF or figure image was available, so which bars carry asterisks could not be
# read; where the text does not say, the criterion says so.
#
# Code read: https://github.com/lexjgomez/Gomez_et_al_2023 at commit
# 53d289b76363d841590cb78182402175c997887d, the revision the paper archives. It holds
# Firing_Rate_by_State, FiringRate_Movement_NoMovement.m, PorportionResponsive, Spindles_by_State
# and Dependencies (FiringRates, Keep_Responsive, Keep_ResponsiveArea, lxcorrel.m). The function
# Movement_Periods, which finds movement periods, is called but is not in the repository. There is
# no code for spindle-burst detection, activation rate, the spindle-burst reshuffles or any of the
# urethane experiment. No data file was opened by the reader.
#
# Data the paper used.
# - Experiment 1. Unanesthetized head-fixed Sprague-Dawley rats cycling between sleep and wake,
#   10 pups at P8 to P9 ("P8") and 14 at P12 to P13 ("P12"; the code splits at age < 10). Two
#   sequential dual recordings, M1 with M2 and then M1 with mPFC, each 40 min followed by 50
#   manual stimulations of the right forelimb. P8 has 8 M1-M2 and 8 M1-mPFC recordings, P12 has 9
#   and 8. Variables are spike times of single units and multiunits (both used, as "units"), LFP
#   and spindle bursts (P8 only), periods of active sleep (AS), wake and behavioral quiescence,
#   whole-body movement from video (100 frames/s), nuchal and biceps EMG, and the times of right
#   forelimb twitches, wake movements and stimulations.
# - Experiment 2. P8 rats recorded in M1 and mPFC for 30 min before and 30 min after subcutaneous
#   urethane (1.0 mg/g; 7 pups, 1 excluded for loss of neural activity) or saline (6 pups), each
#   period followed by 50 stimulations. Sleep and wake were not scored.
#
# Conventions of the criteria, from Methods, Statistical analyses, unless a claim says otherwise.
# - The sample is the pup (one value per area per recording). Comparisons of states, movement
#   conditions or areas within a recording are paired t tests (the degrees of freedom are recordings
#   minus one); urethane against saline is an unpaired t test. The paper does not say whether tests
#   are two-sided. The printed p-values are those of two-sided tests, so two-sided is used.
# - Percentages and probabilities are arcsine transformed before testing. The exact form is not
#   given; the arcsine of the square root is the standard choice and is used.
# - Bonferroni thresholds are those the figure legends print (0.025 for two tests, 0.0125 for
#   four, 0.017 for three).
# - Each M1-M2 and M1-mPFC set is analysed apart, so M1 has two results at each age.
# - The paper prints bounds such as "ps ≤ 0.003"; these are recorded with p_relation "<", the
#   nearest the schema has. Tolerances on means printed with ± are the paper's SEM.
schema_version: 2
paper: doi:10.7554/elife.82103
claims:
- id: units-recorded
  statement: The recordings yielded, at P8, 107 M1 and 118 M2 units in eight M1-M2 recordings and
    117 M1 and 103 mPFC units in eight M1-mPFC recordings, and at P12, 217 M1 and 204 M2 units in
    nine M1-M2 recordings and 222 M1 and 179 mPFC units in eight M1-mPFC recordings.
  source: Results, paragraph 1
  quote: At P8, we collected eight M1–M2 recordings (107 M1 units, 118 M2 units) and eight M1–mPFC
    recordings (117 M1 units; 103 mPFC units); at P12 we collected nine M1–M2 recordings (217 M1
    units; 204 M2 units) and eight M1–mPFC recordings (222 M1 units; 179 mPFC units).
  expected:
  - {quantity: P8 M1-M2 recordings, value: 8, tolerance: 0}
  - {quantity: P8 M1 units in M1-M2 recordings, value: 107, tolerance: 0}
  - {quantity: P8 M2 units, value: 118, tolerance: 0}
  - {quantity: P8 M1-mPFC recordings, value: 8, tolerance: 0}
  - {quantity: P8 M1 units in M1-mPFC recordings, value: 117, tolerance: 0}
  - {quantity: P8 mPFC units, value: 103, tolerance: 0}
  - {quantity: P12 M1-M2 recordings, value: 9, tolerance: 0}
  - {quantity: P12 M1 units in M1-M2 recordings, value: 217, tolerance: 0}
  - {quantity: P12 M2 units, value: 204, tolerance: 0}
  - {quantity: P12 M1-mPFC recordings, value: 8, tolerance: 0}
  - {quantity: P12 M1 units in M1-mPFC recordings, value: 222, tolerance: 0}
  - {quantity: P12 mPFC units, value: 179, tolerance: 0}
  criterion: Units are single units and multiunits together (Methods, Processing of
    neurophysiological data). P8 is age below 10 days, as in the paper's code. The tolerance is
    zero because these are counts. Reproduced when all twelve counts match; partially reproduced
    when the recording counts match and only some unit counts do.
- id: state-time-p8
  statement: At P8 pups spent more time in active sleep than awake (57.7 against 30.9%).
  source: Results, paragraph 1
  quote: "pups spent more time in AS than wake at P8 (AS: 57.7 ± 2.5%; wake: 30.9 ± 1.9%)"
  expected:
  - {quantity: P8 time in active sleep, value: 57.7, tolerance: 2.5, unit: "%"}
  - {quantity: P8 time awake, value: 30.9, tolerance: 1.9, unit: "%"}
  criterion: The time in each state is the summed duration of its scored periods. The paper does not
    give the denominator or the sample. The readings are, for the denominator, (a) the 40 min
    recording before the stimulations (Methods, Experimental design) or (b) the summed duration of
    all scored periods, AS, wake and behavioral quiescence (Methods, Analysis of behavioral
    state); and for the sample, (i) recordings, with M1-M2 and M1-mPFC pooled, or (ii) pups, with
    the two recordings of a pup combined. Reproduced when both means are within tolerance and AS
    exceeds wake under any one combination. No test is reported.
- id: state-time-p12
  statement: At P12 pups spent slightly more time in active sleep than awake (44.0 against 39.3%).
  source: Results, paragraph 1
  quote: "and P12 (AS: 44.0 ± 3.6%; wake: 39.3 ± 3.5%)"
  expected:
  - {quantity: P12 time in active sleep, value: 44.0, tolerance: 3.6, unit: "%"}
  - {quantity: P12 time awake, value: 39.3, tolerance: 3.5, unit: "%"}
  criterion: As for state-time-p8, with the same readings of the denominator and the sample.
    Reproduced when both means are within tolerance and AS exceeds wake under any one combination.
    No test is reported.
- id: continuity-p8-p12
  statement: Cortical activity changes from discontinuous at P8 to continuous at P12 in M1, M2 and
    mPFC.
  source: Results, paragraph 1; Figure 1C and 1D
  quote: the transition from discontinuous cortical activity at P8 to continuous activity at P12 was
    evident in all three areas
  criterion: The paper shows this only with representative 20 s segments (Figure 1C and 1D) and gives
    no measure of continuity, no threshold and no test, in the text or the code. The method is
    open, and the text allows no particular quantitative reading. Its only stated evidence is
    inspection of the spike rasters and LFP at the two ages.
- id: fig2b-state-p8
  statement: At P8 the mean firing rate in M1, M2 and mPFC is higher during active sleep than wake.
  source: Results, Neural activity in M2 and mPFC is modulated by behavioral state; Figure 2B
  quote: In each area, the mean firing rate was significantly higher during AS than wake
  statistics:
  - about: AS against wake, the least significant of the four tests (M1 twice, M2, mPFC)
    test: paired t test
    statistic: t(7)s ≥ 4.38, Cohen's D ≥ 1.55
    p: 0.003
    p_relation: "<"
    n: 8 pups per recording set
  criterion: Per unit, the spikes inside all periods of a state divided by the state's summed duration;
    the mean over units per area and pup (Methods, Analysis of behavioral state; the code's
    FiringRates). A paired t test of AS against wake for each of M1 and M2 (M1-M2 recordings) and
    M1 and mPFC (M1-mPFC recordings), at p ≤ 0.025 (Figure 2 legend). Reproduced when all four
    are significant with AS higher; partially reproduced when M2 or mPFC, but not all four, is.
    Variant, the code's Firing_Rate_by_State, which divides each unit's rates by its AS rate
    before averaging.
- id: fig2d-state-p12
  statement: At P12 the mean firing rate in M1, M2 and mPFC is higher during active sleep than wake.
  source: Results, Neural activity in M2 and mPFC is modulated by behavioral state; Figure 2D
  quote: once again, the mean firing rate in each area was significantly higher during AS than wake
  statistics:
  - about: AS against wake, the least significant of the four tests (M1 twice, M2, mPFC)
    test: paired t test
    statistic: t(7-8)s ≥ 3.17, Cohen's D ≥ 1.12
    p: 0.016
    p_relation: "<"
    n: 9 pups (M1-M2) and 8 pups (M1-mPFC)
  criterion: Method, threshold (p ≤ 0.025) and rule as for fig2b-state-p8, on the P12 recordings, with
    the same variant. All pups are kept, including the M2 pair above 8 spikes/s that the Figure 2
    legend says is left off the plot.
- id: fig3c-spindle-state
  statement: At P8 the rate of spindle bursts is higher during active sleep than wake in M1, M2 and
    mPFC.
  source: Results, Neural activity in M2 and mPFC is modulated by behavioral state; Figure 3C
  quote: at P8, the rate of spindle bursts was higher during AS than wake for all three areas
  statistics:
  - about: AS against wake, the least significant of the four tests (M1 twice, M2, mPFC)
    test: paired t test
    statistic: t(7)s ≥ 3.805, Cohen's D ≥ 1.35
    p: 0.007
    p_relation: "<"
    n: 8 pups per recording set
  criterion: Per area and pup, the number of spindle-burst onsets inside the periods of a state over the
    state's summed duration, per minute (Methods, Analysis of behavioral state; the code's
    Spindles_by_State, which starts from detected onsets). A paired t test of AS against wake in
    each of the four area sets, at p ≤ 0.025 (Figure 3 legend). Reproduced when all four are
    significant with AS higher; partially reproduced when some are. The paper's own detected
    onsets are used where available. If bursts must be detected from the LFP, the method is that
    of Methods, Processing of neurophysiological data (10 to 20 Hz band, Hilbert amplitude above
    the median plus two SDs of the baseline amplitude for at least 100 ms). The baseline period
    for Experiment 1 is not stated. The readings are (a) the whole recording, or (b) the 40 min
    before the stimulations.
- id: fig3s1-spindle-units
  statement: Spindle bursts at P8 are accompanied by increases in unit activity in M1, M2 and mPFC.
  source: Results, Neural activity in M2 and mPFC is modulated by behavioral state; Figure 3, figure
    supplement 1
  quote: were associated with increases in unit activity
  criterion: The perievent histogram of unit firing rate around spindle-burst onset, averaged over units
    and pups per area (Figure 3, figure supplement 1 legend). The legend gives no window, bin or
    test. The window and bins of the paper's other perievent histograms are used as a standard
    choice (0.5 s either side, 10 ms bins; Methods, Analysis of sensory activity). What the
    increase is measured against is open. The readings are (a) the mean rate from 0 to 500 ms
    after onset against -500 to 0 ms before it, or (b) the peak after onset against the baseline
    window used for sensory events (-500 to -200 ms). Reproduced when the mean over pups rises in
    all four area sets; partially reproduced when it rises in some.
  depends_on:
  - fig3c-spindle-state
- id: fig4b-movement-state-p8
  statement: At P8 firing rates in M1, M2 and mPFC are higher during movement than no movement and
    during active sleep than wake, as main effects of repeated-measures ANOVAs.
  source: Results, Neural activity in M2 and mPFC increases during periods of self-generated movement,
    paragraph 1; Figure 4B
  quote: At both ages, the mean firing rate in each area increased significantly during periods of
    movement ... repeated-measures analyses of variance (ANOVAs) revealed significant main effects of
    behavioral state
  statistics:
  - about: main effect of behavioral state, the least significant ANOVA of both ages
    test: repeated-measures ANOVA
    statistic: F(1,7-8)s ≥ 16.90, partial eta squared ≥ 0.71
    p: 0.005
    p_relation: "<"
    n: 8 or 9 pups per recording set
  - about: main effect of movement, the least significant ANOVA of both ages
    test: repeated-measures ANOVA
    statistic: F(1,7-8)s ≥ 6.83, partial eta squared ≥ 0.49
    p: 0.035
    p_relation: "<"
    n: 8 or 9 pups per recording set
  criterion: Movement periods come from the whole-body movement trace, starting when it exceeds 3 times
    baseline for at least 250 ms and ending when it falls below (Methods, Analysis of behavioral
    state). Per unit, the rate in AS and wake with and without movement; the mean over units per
    area and pup; a 2 x 2 repeated-measures ANOVA (state, movement) per area set, at 0.05.
    Movement and no-movement periods count for a state only when they lie wholly inside one of its
    periods, as in FiringRate_Movement_NoMovement.m; the Methods are silent on this. Reproduced
    when both main effects are significant, with movement and AS higher, in all four P8 ANOVAs;
    partially reproduced when they are in some. The baseline of the movement trace is open, as
    the function that sets it (Movement_Periods) is not in the repository. The readings are (a)
    the baseline Experiment 2 defines, the mean over five 1 s windows without movement (Methods,
    Analysis of changes in movement quantity), with a threshold of 3 times it, and (b) the same
    baseline with a threshold of 4 times it ("3× greater than baseline" read as an increase).
    How the five windows were picked is not given beyond being free of movement; their choice is
    an assumption to be stated.
- id: fig4c-movement-state-p12
  statement: At P12 firing rates in M1, M2 and mPFC are higher during movement than no movement and
    during active sleep than wake, as main effects of repeated-measures ANOVAs.
  source: Results, Neural activity in M2 and mPFC increases during periods of self-generated movement,
    paragraph 1; Figure 4C
  quote: At both ages, the mean firing rate in each area increased significantly during periods of
    movement ... repeated-measures analyses of variance (ANOVAs) revealed significant main effects of
    behavioral state
  statistics:
  - about: main effect of behavioral state, the least significant ANOVA of both ages
    test: repeated-measures ANOVA
    statistic: F(1,7-8)s ≥ 16.90, partial eta squared ≥ 0.71
    p: 0.005
    p_relation: "<"
    n: 8 or 9 pups per recording set
  - about: main effect of movement, the least significant ANOVA of both ages
    test: repeated-measures ANOVA
    statistic: F(1,7-8)s ≥ 6.83, partial eta squared ≥ 0.49
    p: 0.035
    p_relation: "<"
    n: 8 or 9 pups per recording set
  criterion: Method, readings and rule as for fig4b-movement-state-p8, on the four P12 ANOVAs.
- id: fig4-no-interaction
  statement: State and movement do not interact in seven of the eight ANOVAs across ages and areas.
  source: Results, Neural activity in M2 and mPFC increases during periods of self-generated movement,
    paragraph 1; Figure 4B and 4C
  quote: None of the state × movement interactions was significant ... except for one of the M1 tests at
    P8
  criterion: A claim of absence, judged on the state by movement interaction of the ANOVAs of
    fig4b-movement-state-p8 and fig4c-movement-state-p12, at 0.05 (Methods, Statistical
    analyses). Reproduced when the interaction is not significant in both M2 and both mPFC ANOVAs,
    both P12 M1 ANOVAs and at least one P8 M1 ANOVA; not reproduced otherwise, with each F given.
    The paper reports F(1,7-8)s ≤ 5.35 for these. That bound has p = 0.054 with 7 error degrees
    of freedom but p = 0.049 with 8, so if it belongs to a P12 M1-M2 ANOVA it is at the
    threshold; the paper does not say which ANOVA it is.
  depends_on:
  - fig4b-movement-state-p8
  - fig4c-movement-state-p12
- id: fig4b-m1-interaction-p8
  statement: At P8 one of the two M1 ANOVAs shows a state by movement interaction.
  source: Results, Neural activity in M2 and mPFC increases during periods of self-generated movement,
    paragraph 1; Figure 4B
  quote: except for one of the M1 tests at P8
  statistics:
  - about: state by movement interaction, one M1 ANOVA at P8
    test: repeated-measures ANOVA
    statistic: F(1,7) = 6.11, partial eta squared = 0.47
    p: 0.043
    n: 8 pups
  expected:
  - {quantity: interaction F in one P8 M1 ANOVA, value: 6.11, tolerance: 0.611}
  criterion: The ANOVAs of fig4b-movement-state-p8. The paper does not say whether the test is on M1
    of the M1-M2 or of the M1-mPFC recordings, so both are readings. Reproduced when exactly one
    of the two has an interaction at p < 0.05 with F within tolerance; partially reproduced when
    exactly one is significant with F outside it.
  depends_on:
  - fig4b-movement-state-p8
- id: fig4-planned-comparisons
  statement: Of 32 planned comparisons, 31 are significant, between movement and no movement within
    each state and between active sleep and wake within each movement condition.
  source: Results, Neural activity in M2 and mPFC increases during periods of self-generated movement,
    paragraph 2; Figure 4B and 4C
  quote: Of the 32 planned comparisons, 31 were significant
  statistics:
  - about: the least significant of the 31 significant comparisons
    test: paired t test
    statistic: t(7-8)s ≥ 3.51, Cohen's D ≥ 1.24
    p: 0.01
    p_relation: "<"
    n: 8 or 9 pups per recording set
  expected:
  - {quantity: significant planned comparisons of 32, value: 31, tolerance: 3.1}
  criterion: The pup means of fig4b-movement-state-p8 and fig4c-movement-state-p12. For each of the
    eight area sets, four paired t tests (movement against no movement in AS and in wake; AS
    against wake with and without movement) at p ≤ 0.0125 (Figure 4 legend). Counted when
    significant with movement, or AS, higher. The paper does not name the comparison that failed.
  depends_on:
  - fig4b-movement-state-p8
  - fig4c-movement-state-p12
- id: fig4-rate-order
  statement: Firing rates are generally highest during movement in active sleep, intermediate during
    active sleep without movement and wake with movement, and lowest during wake without movement.
  source: Results, Neural activity in M2 and mPFC increases during periods of self-generated movement,
    paragraph 2; Figure 4B and 4C
  quote: The general pattern was for firing rates to be highest during AS-related periods of movement
    (i.e., twitching), intermediate during periods of AS-related periods of no movement and
    wake-related periods of movement, and lowest during wake-related periods of no movement.
  criterion: The means over pups of the four conditions in each of the eight area sets (Methods, Analysis
    of behavioral state). An area set follows the pattern when AS with movement has the highest
    mean and wake without movement the lowest. "General pattern" is not given a count. The
    readings are (a) all eight sets, or (b) most of them (at least five). No test is reported
    for the order itself.
  depends_on:
  - fig4b-movement-state-p8
  - fig4c-movement-state-p12
- id: fig5b-responsive-m2-p8
  statement: At P8 a mean of 60.9% of M2 units respond to twitches, 46.5% to wake movements and 36.7%
    to stimulations.
  source: Results, Neurons in M2 and mPFC respond to sensory input, paragraph 1; Figure 5B
  quote: Mean M2 responsiveness was 60.9 ± 10.2% for twitches, 46.5 ± 11.9% for wake movements, and 36.7
    ± 9.1% for stimulations
  expected:
  - {quantity: P8 M2 units responsive to twitches, value: 60.9, tolerance: 10.2, unit: "%"}
  - {quantity: P8 M2 units responsive to wake movements, value: 46.5, tolerance: 11.9, unit: "%"}
  - {quantity: P8 M2 units responsive to stimulations, value: 36.7, tolerance: 9.1, unit: "%"}
  criterion: Per unit and event type, the perievent histogram in spikes/s (1 s window, 0.5 s before the
    event, 10 ms bins). A unit is responsive when its mean rate from 0 to 200 ms exceeds the mean
    of -500 to -200 ms by more than 2 SDs of that baseline (Methods, Analysis of sensory
    activity). The SD is over the 30 baseline bins of the unit's histogram, as in the code's
    Keep_Responsive. The percentage of units per pup, then the mean over the 8 pups. Reproduced
    when all three are within tolerance. Variant, the code's response window, which as indexed
    takes 21 bins from -10 to 200 ms.
- id: fig5b-responsive-mpfc-p8
  statement: At P8 a mean of 37.8% of mPFC units respond to twitches, 20.6% to wake movements and 9.4%
    to stimulations.
  source: Results, Neurons in M2 and mPFC respond to sensory input, paragraph 1; Figure 5B
  quote: for mPFC, these values were 37.8 ± 8.0%, 20.6 ± 7.5%, and 9.4 ± 5.5%, respectively
  expected:
  - {quantity: P8 mPFC units responsive to twitches, value: 37.8, tolerance: 8.0, unit: "%"}
  - {quantity: P8 mPFC units responsive to wake movements, value: 20.6, tolerance: 7.5, unit: "%"}
  - {quantity: P8 mPFC units responsive to stimulations, value: 9.4, tolerance: 5.5, unit: "%"}
  criterion: Method, variant and rule as for fig5b-responsive-m2-p8, on the mPFC units of the 8 M1-mPFC
    recordings at P8.
- id: fig5b-m1-most-responsive-p8
  statement: At P8 M1 generally has the highest percentage of responsive units, followed by M2 and then
    mPFC.
  source: Results, Neurons in M2 and mPFC respond to sensory input, paragraph 1; Figure 5B
  quote: At P8, M1 generally exhibited the highest percentage of responsive units, followed by M2 and
    then mPFC
  statistics:
  - about: M1 against the paired area, the least significant of the tests the text cites
    test: paired t test
    statistic: t(7)s ≥ 4.44, Cohen's D ≥ 1.57
    p: 0.003
    p_relation: "<"
    n: 8 pups per recording set
  criterion: Responsive units as in fig5b-responsive-m2-p8. For each event type, a paired t test on the
    arcsine-transformed percentages of M1 against M2 (M1-M2 recordings) and M1 against mPFC
    (M1-mPFC recordings), at p ≤ 0.017 (Figure 5 legend), six tests in all. The mean of M2 must
    also exceed that of mPFC for each event type; the paper reports no test between those two.
    The text does not say whether all six tests were significant. The readings are (a) all six
    are, with M1 higher, or (b) "generally" allows exceptions, so M1 has the higher mean in most
    of the six and the tests that are significant all favour M1, with at least one in each
    recording set.
  depends_on:
  - fig5b-responsive-m2-p8
  - fig5b-responsive-mpfc-p8
- id: fig5c-responsive-declines-p12
  statement: By P12 the percentage of responsive units has fallen to low levels in M1, M2 and mPFC.
  source: Results, Neurons in M2 and mPFC respond to sensory input, paragraph 1; Figure 5C
  quote: At P12, responsiveness declined to low levels in all three areas
  criterion: Responsive units as in fig5b-responsive-m2-p8, at both ages. No P12 percentage and no test
    between ages is reported, and "low" is not defined. Judged on the decline. The readings are
    (a) the mean over pups is lower at P12 than at P8 for every area set and event type (twelve
    comparisons), or (b) it is lower for every area set when averaged over the three event types.
    The P12 percentages are reported.
  depends_on:
  - fig5b-responsive-m2-p8
  - fig5b-responsive-mpfc-p8
- id: fig5c-m1-most-responsive-p12
  statement: At P12 M1 still has a higher percentage of responsive units than M2 or mPFC.
  source: Results, Neurons in M2 and mPFC respond to sensory input, paragraph 1; Figure 5C
  quote: M1 was still more responsive than M2 or mPFC
  statistics:
  - about: M1 against the paired area, the least significant of the tests the text cites
    test: paired t test
    statistic: t(7-8)s ≥ 3.13, Cohen's D ≥ 1.11
    p: 0.017
    p_relation: "<"
    n: 9 pups (M1-M2) and 8 pups (M1-mPFC)
  criterion: The six paired t tests of fig5b-m1-most-responsive-p8, on the P12 recordings, at p ≤ 0.017
    (Figure 5 legend). The text does not say whether all six were significant. The readings are
    (a) all six are, with M1 higher, or (b) the tests that are significant all favour M1, with at
    least one in each recording set, and M1 has the higher mean in most of the six.
- id: fig5-response-after-event
  statement: Responsive units in M1, M2 and mPFC have similar perievent profiles, with peaks that follow
    the movement or stimulation.
  source: Results, Neurons in M2 and mPFC respond to sensory input, paragraph 2; Figure 5B and 5C
  quote: when units were responsive they exhibited response profiles (i.e., perievent time histograms,
    PETHs) that were strikingly similar to each other. These profiles indicate sensory responding
    because the peaks in activity occurred after the movement or stimulation
  criterion: Responsive units only, each perievent histogram normalised to its maximum, averaged per
    area, age and event type (Methods, Analysis of sensory activity; 10 ms bins). Judged on the
    part the paper gives a sign for, that the peak of the mean profile falls after the event
    (time above 0). Reproduced when it does for every area set, age and event type that has
    responsive units; partially reproduced when it does for most. The paper gives no measure of
    similarity between profiles. That part is open, with no reading in the text beyond visual
    comparison, so the profiles and peak times are shown and not scored.
  depends_on:
  - fig5b-responsive-m2-p8
  - fig5b-responsive-mpfc-p8
- id: fig6b-activation-similar-p8
  statement: At P8 the activation rates of M2 to all three sensory events, and of mPFC to twitches and
    wake movements, are similar to those of M1.
  source: Results, Neurons in M2 and mPFC respond to sensory input, paragraph 3; Figure 6B
  quote: At P8, M2 and mPFC showed mean activation rates that were similar to those in M1
  criterion: A claim of absence. For each event and responsive unit, the spikes from 0 to 300 ms are
    compared with 1.5 times the spikes from -500 to -200 ms; the unit has a response when they
    exceed it. The area is activated by the event when more than 30% of units respond, and the
    activation rate is the percentage of events that activate it, set to zero for an area with no
    responsive units (Methods, Analysis of sensory activity, paragraph 3). M1 is compared with the
    paired area by a paired t test on the arcsine-transformed rates, at p ≤ 0.017 (Figure 6
    legend). Reproduced when none of the five tests is significant; not reproduced when any is.
    The paper reports t(7)s ≤ 2.28 and no p-value. The denominator of the 30% is given two ways.
    The Results and the Figure 6A legend say responsive units; the Methods say "recorded units"
    after restricting the analysis to responsive units. Judged on responsive units, which all
    three passages support; all recorded units is shown as a variant.
  depends_on:
  - fig5b-responsive-m2-p8
  - fig5b-responsive-mpfc-p8
- id: fig6b-mpfc-stim-lower-p8
  statement: At P8 mPFC has a lower activation rate than M1 for stimulations.
  source: Results, Neurons in M2 and mPFC respond to sensory input, paragraph 3; Figure 6B
  quote: mPFC had a significantly lower mean activation rate than M1 for stimulations
  statistics:
  - test: paired t test
    statistic: t(7) = 5.91, Cohen's D = 2.09
    p: 0.001
    p_relation: "<"
    n: 8 pups
  criterion: Activation rate and test as in fig6b-activation-similar-p8. Reproduced when mPFC is lower
    than M1 for stimulations at p ≤ 0.017 (Figure 6 legend). The denominator of the 30% has the
    readings (a) responsive units and (b) all recorded units, as described there.
  depends_on:
  - fig5b-responsive-mpfc-p8
- id: fig6c-activation-similar-p12
  statement: At P12 the activation rates of M2 to all three sensory events, and of mPFC to twitches, are
    similar to those of M1.
  source: Results, Neurons in M2 and mPFC respond to sensory input, paragraph 3; Figure 6C
  quote: At P12, mean activation rates in M2 and M1 were also similar ... for mPFC, the mean activation
    rate for twitches was similar to that for M1
  criterion: A claim of absence. Activation rate, paired t test, threshold (p ≤ 0.017) and variant as in
    fig6b-activation-similar-p8, on the P12 recordings. Reproduced when none of the four tests is
    significant; not reproduced when any is. The paper reports t(8)s ≤ 2.53 for M2 and
    t(7) = 1.73 for mPFC, and no p-values.
- id: fig6c-mpfc-lower-p12
  statement: At P12 mPFC has lower activation rates than M1 for wake movements and stimulations.
  source: Results, Neurons in M2 and mPFC respond to sensory input, paragraph 3; Figure 6C
  quote: mean activation rates were significantly lower in mPFC for wake movements and stimulations
  statistics:
  - about: mPFC against M1, the less significant of the two tests
    test: paired t test
    statistic: t(7)s ≥ 4.06, Cohen's D ≥ 1.43
    p: 0.005
    p_relation: "<"
    n: 8 pups
  criterion: Activation rate and test as in fig6b-activation-similar-p8, on the P12 M1-mPFC recordings,
    at p ≤ 0.017 (Figure 6 legend), with the readings (a) responsive units and (b) all recorded
    units for the 30%. Reproduced when mPFC is significantly lower for both event types;
    partially reproduced when it is for one.
- id: fig6s1-spindles-follow-events-m1-m2
  statement: At P8 spindle bursts in M1 and M2 are preceded by twitches, wake movements and stimulations
    more often than chance.
  source: Results, Neurons in M2 and mPFC respond to sensory input, paragraph 4; Figure 6, figure
    supplement 1B
  quote: In M1 and M2, spindle bursts were significantly more likely to occur following twitches, wake
    movements, and stimulations when compared to shuffled data
  statistics:
  - about: observed against chance probability, the least significant of the tests
    test: paired t test
    statistic: t(7)s ≥ 5.79, Cohen's D ≥ 0.93
    p: 0.001
    p_relation: "<"
    n: 8 pups per recording set
  criterion: Per area and pup, the fraction of spindle bursts with a sensory event in the 500 ms before
    their onset, among the bursts of the matching period (AS for twitches, wake for wake
    movements, the stimulation period for stimulations). Chance is the mean of 100 random
    reshuffles of sensory-event and spindle-burst onset times within that period (Methods,
    Analysis of sensory activity, paragraph 4). Observed against chance by a paired t test on
    arcsine-transformed probabilities, at p ≤ 0.017 (legend). Reproduced when all tests for M2
    and for both M1 sets are significant with observed higher; partially reproduced when some
    are. How times are reshuffled is open. The readings are (a) both sets of onsets redrawn
    uniformly within the state's periods, or (b) the intervals between onsets permuted within
    them. The bounds of the stimulation period are not given; first to last stimulation is
    used as an assumption. The random seed is a standard choice.
  depends_on:
  - fig3c-spindle-state
- id: fig6s1-spindles-follow-events-mpfc
  statement: At P8 spindle bursts in mPFC follow wake movements and stimulations more often than chance.
  source: Results, Neurons in M2 and mPFC respond to sensory input, paragraph 4; Figure 6, figure
    supplement 1B
  quote: spindle bursts in mPFC reliably followed wake movements and stimulations
  statistics:
  - about: observed against chance probability, the less significant of the two tests
    test: paired t test
    statistic: t(7)s ≥ 4.27, Cohen's D ≥ 1.00
    p: 0.004
    p_relation: "<"
    n: 8 pups
  criterion: Method, readings and threshold (p ≤ 0.017) as in fig6s1-spindles-follow-events-m1-m2, for
    mPFC. Reproduced when both tests are significant with observed higher; partially reproduced
    when one is.
  depends_on:
  - fig3c-spindle-state
- id: fig6s1-mpfc-twitch-chance
  statement: At P8 spindle bursts in mPFC do not follow twitches more often than chance.
  source: Results, Neurons in M2 and mPFC respond to sensory input, paragraph 4; Figure 6, figure
    supplement 1B
  quote: though not twitches
  criterion: A claim of absence, on the test of fig6s1-spindles-follow-events-m1-m2 for mPFC and
    twitches, at p ≤ 0.017 (legend). Reproduced when it is not significant; not reproduced when it
    is. The paper reports t(7) = 2.16 and no p-value. The way of reshuffling is open, as named
    there; both ways are run.
  depends_on:
  - fig3c-spindle-state
- id: fig6s1-spindles-equal-across-areas
  statement: At P8 the probability that a sensory event precedes a spindle burst is the same in M1 as in
    M2 for wake movements and stimulations, and as in mPFC for twitches and wake movements.
  source: Results, Neurons in M2 and mPFC respond to sensory input, paragraph 4; Figure 6, figure
    supplement 1B
  quote: In most cases, sensory events were equally likely to trigger spindle bursts across areas, with
    the exception of twitches for M2 and stimulations for mPFC
  criterion: A claim of absence. The observed probabilities of fig6s1-spindles-follow-events-m1-m2, M1
    against the paired area, by a paired t test on arcsine-transformed values at p ≤ 0.017
    (legend). Reproduced when none of the four tests is significant; not reproduced when any is.
    The text gives no statistic for these four.
  depends_on:
  - fig3c-spindle-state
- id: fig6s1-spindle-area-differences
  statement: At P8 the probability that a sensory event precedes a spindle burst differs between M1 and
    M2 for twitches and between M1 and mPFC for stimulations.
  source: Results, Neurons in M2 and mPFC respond to sensory input, paragraph 4; Figure 6, figure
    supplement 1B
  quote: with the exception of twitches for M2 and stimulations for mPFC
  statistics:
  - about: M1 against the paired area, the less significant of the two tests
    test: paired t test
    statistic: t(7)s ≥ 3.51, Cohen's D ≥ 1.24
    p: 0.01
    p_relation: "<"
    n: 8 pups per recording set
  criterion: The test of fig6s1-spindles-equal-across-areas, at p ≤ 0.017 (legend). Reproduced when both
    differences are significant; partially reproduced when one is. The text does not state their
    direction, so it is reported and not judged.
  depends_on:
  - fig3c-spindle-state
- id: no-shared-input
  statement: Individual sensory events do not reliably trigger contemporaneous unit activity in M1 and
    M2, or in M1 and mPFC, above chance.
  source: Results, Neurons in M2 and mPFC respond to sensory input, paragraph 5 (data not shown)
  quote: Individual sensory events did not reliably trigger contemporaneous unit activity in M1 and M2,
    or M1 and mPFC above chance (data not shown).
  criterion: A claim of absence with no test, threshold or statistic given. The paper says only that the
    analysis follows Gómez et al., 2021, which is not among the texts read, and the linked code
    does not hold it. The definition of contemporaneous activity, the chance level and the test
    are all open, and this paper's text allows no particular reading of them.
- id: urethane-abolishes-states
  statement: At P8 urethane, but not saline, produces muscle atonia and suppresses limb movements, so
    that sleep and wake can no longer be identified.
  source: Results, Urethane anesthesia suppresses behavior and neural activity in M1 and mPFC,
    paragraph 2; Figure 7A
  quote: urethane (but not saline) injection produced muscle atonia (with occasional spasmodic increases
    in muscle tone) and suppressed limb movements, thus precluding identification of sleep–wake
    states
  criterion: A description from video and EMG, with no measure or test. The paper did not score states
    in this experiment (Methods, Experiment 2, Processing of neurophysiological and video data).
    The method for muscle tone and state is open, with no quantitative reading in the text. The
    fall in movement is judged in urethane-movement-decrease.
- id: urethane-movement-decrease
  statement: Limb movement falls by 87.14% after urethane.
  source: Results, Urethane anesthesia suppresses behavior and neural activity in M1 and mPFC,
    paragraph 2
  quote: Compared with saline, urethane injection produced significant percentage decreases in limb
    movements
  statistics:
  - about: change in movement after urethane
    test: t test
    statistic: t(5) = 11.90, Cohen's D = 4.86
    p: 0.001
    p_relation: "<"
    n: 6 pups
  expected:
  - {quantity: change in movement after urethane, value: -87.14, tolerance: 6.75, unit: "%"}
  criterion: Per pup, the whole-body movement trace (pixel changes per frame) less its baseline, the
    mean over five 1 s windows without movement, summed and divided by the period's duration, for
    the pre- and post-injection periods; the percentage change between them; the mean over the 6
    urethane pups (Methods, Analysis of changes in movement quantity). The choice of the five
    windows is open beyond being free of movement, and is an assumption to be stated. Reproduced
    when the mean is within tolerance and the change is significant at 0.05. The test is open.
    With 5 degrees of freedom it is within the group. The readings are (a) a one-sample t test of
    the percentage changes against zero, and (b) a paired t test of movement before against after.
    The printed mean and SEM give t = 12.9 for (a), not the printed 11.90, so (a) on
    untransformed values does not match exactly. "Compared with saline" suggests a test between
    groups, but the printed degrees of freedom do not fit one; it is shown as a variant.
- id: saline-movement-unchanged
  statement: Limb movement does not change significantly after saline (+10.84%).
  source: Results, Urethane anesthesia suppresses behavior and neural activity in M1 and mPFC,
    paragraph 2
  quote: "saline: +10.84 ± 5.84%"
  expected:
  - {quantity: change in movement after saline, value: 10.84, tolerance: 5.84, unit: "%"}
  criterion: A claim of absence, on the measure and test of urethane-movement-decrease for the 6 saline
    pups, at 0.05. Reproduced when the test is not significant and the mean is within tolerance;
    partially reproduced when it is not significant and the mean is outside; not reproduced when
    it is significant. The paper reports t(5) = 1.00 and no p-value. The printed mean and SEM
    give t = 1.86 for a one-sample test, which favours a paired test of movement before against
    after; both are run.
- id: fig7c-urethane-firing-rate
  statement: Urethane reduces firing rates in M1 and mPFC by over 85%, significantly compared with
    saline.
  source: Results, Urethane anesthesia suppresses behavior and neural activity in M1 and mPFC,
    paragraph 3; Figure 7C
  quote: causing reductions in firing rate of over 85% ... Mean reductions in firing rate were
    significant for both M1
  statistics:
  - about: M1, urethane against saline
    test: unpaired t test
    statistic: t(10) = 3.83, Cohen's D = 2.21
    p: 0.003
    n: 6 urethane and 6 saline pups
  - about: mPFC, urethane against saline
    test: unpaired t test
    statistic: t(10) = 5.01, Cohen's D = 2.94
    p: 0.001
    p_relation: "<"
    n: 6 urethane and 6 saline pups
  criterion: Per unit, the mean rate in the pre- and post-injection periods; the mean over units per area
    and pup (Methods, Analysis of changes in firing rate). The fall in the urethane group is read
    as (a) the mean over pups of each pup's percentage decrease, or (b) the percentage decrease of
    the group's mean rate. The groups are compared by an unpaired t test (10 degrees of freedom)
    at p ≤ 0.025 (two areas, as in the legends of Figure 7D and figure supplement 1). The value
    tested is not stated. The readings are (i) post minus pre in spikes/s, (ii) the percentage
    change, and (iii) the post-injection rate. Reproduced when in both areas the fall exceeds
    76.5% (the bound of 85% widened by 10%) and the test is significant with urethane lower;
    partially reproduced when that holds in one area.
- id: fig7s1-urethane-spindles
  statement: Urethane reduces the rate of spindle bursts in M1 and mPFC compared with saline.
  source: Results, Urethane anesthesia suppresses behavior and neural activity in M1 and mPFC,
    paragraph 3; Figure 7, figure supplement 1B
  quote: Urethane also dramatically and significantly reduced the mean rate of spindle bursts in the two
    areas
  statistics:
  - about: urethane against saline, the less significant of M1 and mPFC
    test: unpaired t test
    statistic: t(10)s ≥ 3.18, Cohen's D ≥ 1.83
    p: 0.01
    p_relation: "<"
    n: 6 urethane and 6 saline pups
  criterion: Spindle bursts as in fig3c-spindle-state, with the baseline amplitude taken from the
    pre-injection period; their rate in the pre- and post-injection periods (Methods, Analysis of
    changes in spindle-burst activity). An unpaired t test of urethane against saline in each area
    at p ≤ 0.025 (legend). The value tested is not stated. The readings are (i) post minus pre,
    (ii) the percentage change, and (iii) the post-injection rate. Reproduced when both areas are
    significant with urethane lower; partially reproduced when one is.
- id: fig7d-isi-post
  statement: After injection, interspike intervals at the bottom fifth percentile differ between
    urethane and saline pups in both M1 and mPFC, with more long intervals under urethane.
  source: Results, Urethane anesthesia suppresses behavior and neural activity in M1 and mPFC,
    paragraph 4; Figure 7D
  quote: the post-injection distributions for the urethane group deviates substantially from the saline
    group, especially for longer ISIs ... For the bottom fifth percentile of ISIs, we found a
    significant difference between urethane and saline groups during the post-injection period in both
    M1 and mPFC
  statistics:
  - about: urethane against saline after injection, the less significant of M1 and mPFC
    test: unpaired t test
    statistic: t(5)s ≥ 3.36, Cohen's D ≥ 1.94
    p: 0.007
    p_relation: "<"
    n: 6 urethane and 6 saline pups
  criterion: Per pup and area, the ISI at the bottom fifth percentile in the post-injection period
    (Methods, Analysis of ISIs), compared between groups by an unpaired t test at p ≤ 0.025
    (Figure 7D legend). The percentile can be read as (a) the ISI at which the survivor plot falls
    to 5%, the longest intervals, which the dashed line across the survivor plots and the text on
    longer ISIs support, or (b) the 5th percentile of the ISIs, the shortest. How units are
    combined within a pup is open. The readings are (i) the ISIs of all units pooled, as in the
    legend's "pooled interspike intervals", or (ii) the mean over units of each unit's percentile.
    Reproduced when both areas differ, with longer ISIs under urethane; partially reproduced when
    one does. The paper prints t(5), but its p and Cohen's D fit an unpaired test of 6 against 6
    pups (10 degrees of freedom; t = 3.36 gives p = 0.007 with 10 and 0.020 with 5), so 10 is
    used.
- id: fig7d-isi-pre
  statement: Before injection, interspike intervals at the bottom fifth percentile do not differ between
    the urethane and saline groups in M1 or mPFC.
  source: Results, Urethane anesthesia suppresses behavior and neural activity in M1 and mPFC,
    paragraph 4; Figure 7D
  quote: whereas the pre-injection ISI distributions for urethane and saline are indistinguishable ...
    but not during the pre-injection period
  criterion: A claim of absence, on the measure and test of fig7d-isi-post in the pre-injection period,
    at p ≤ 0.025 (Figure 7D legend). Reproduced when neither area differs; not reproduced when
    either does. The paper reports t(5)s ≤ 1.64 and no p-value. The readings of the percentile and
    of the pooling of units are those named there, all of which are run.
- id: fig7-burst-suppression
  statement: Urethane turns the discontinuous activity of P8 cortex into a burst-suppression pattern, with
    population bursts separated by relative silence lasting 10 s or longer.
  source: Results, Urethane anesthesia suppresses behavior and neural activity in M1 and mPFC,
    paragraph 4; Figure 7A and 7D
  quote: urethane injection produced a burst-suppression pattern ... comprising population bursts
    separated by periods of relative silence lasting 10 s or longer, is illustrated by survivor plots
    of interspike intervals (ISIs)
  criterion: The paper gives no definition of a population burst or of relative silence. Its stated
    evidence is the survivor plot of ISIs, so that is what is judged. Per area, the pooled ISIs of
    all units (Figure 7D legend) and the fraction lasting 10 s or longer. Reproduced when in both
    areas that fraction after urethane exceeds both the fraction before it and the fraction after
    saline; partially reproduced when it does in one area. No test is reported for this. Whether
    10 s refers to the ISIs of single units or to gaps in the activity of all units together is
    open. The readings are (a) unit ISIs, as in Figure 7D, and (b) gaps in the merged spike train
    of an area, as "population bursts" suggests.
E
python3 tools/claims_check.py claims/gomez-2023.yaml paper/10.7554-elife.82103.txt
grep -nP '—|\brather\b' claims/gomez-2023.yaml; git status --short
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/gomez-2023.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','statistics','criterion','expected')],[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/spent slightly more time/spent more time/' claims/gomez-2023.yaml && python3 tools/claims_check.py claims/gomez-2023.yaml paper/10.7554-elife.82103.txt; ls -la scripts; git status --short claims; rm -rf "$TMPDIR/code_gomez"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/gomez-2023.yaml` with 38 claims, and the checker finds no problems. Nothing is committed. I did not open any dataset file.

**Text read**
- I read the eLife version of record (PMC9901933, JATS XML as text): Results, Methods, all figure legends and the legends of the four figure supplements.
- I read the linked code, `lexjgomez/Gomez_et_al_2023` at commit `53d289b7`. It covers firing rate by state and by movement, responsive units, and spindle bursts by state.

**Counts**

| Claims | With quotes | With statistics | With criteria | With expected values |
|---|---|---|---|---|
| 38 | 38 | 18 (21 p-values) | 38 | 9 |

**Details the paper leaves open, with the readings named**
- **Time in state:** the denominator is the 40 min recording or all scored time. The sample is recordings or pups.
- **Movement baseline:** the threshold is 3 or 4 times the still-window baseline from Experiment 2. How the five still windows were chosen is an assumption.
- **Spindle detection (only if re-detected from the LFP):** the baseline is the whole recording or the 40 min before stimulation.
- **Unit activity at spindle bursts:** the increase is a mean before against after onset, or a peak against the baseline window.
- **M1 interaction at P8:** it is in the M1-M2 or the M1-mPFC recordings.
- **Rate order and M1 most responsive:** the pattern holds in all cases or in most.
- **P12 decline in responsive units:** it holds for every event type or on average.
- **Activation rate:** the 30% is of responsive units (Results and legend) or of recorded units (Methods wording). For the "similar" claims, responsive units decide and recorded units are a variant.
- **Spindle reshuffles:** onsets are redrawn at random or intervals are permuted. The bounds of the stimulation period are an assumption.
- **Urethane movement test:** one-sample on percentage change, or paired before against after.
- **Urethane firing and spindle rates:** the value tested is the difference, the percentage change or the post-injection rate. The 85% fall is the mean of pups or the fall of the group mean.
- **ISI "bottom fifth percentile":** the longest 5% (best supported) or the shortest 5%. Units are pooled or averaged.
- **Burst suppression:** the 10 s silences are ISIs of single units or gaps in the merged spike train.

**Inconsistencies in the paper, noted in the criteria**
- The ISI test is printed as t(5), but its p and Cohen's D fit 10 degrees of freedom, so the criterion uses 10.
- The movement t values (11.90 and 1.00) do not follow from the printed means and SEMs, which give 12.9 and 1.86.
- The bound for non-significant interactions, F ≤ 5.35, has p = 0.049 if it belongs to a test with 8 error degrees of freedom.

**Missing from the paper**
- **No usable method for three claims:** continuity from P8 to P12, no shared input to the areas (data not shown, method cited to Gómez et al., 2021), and the loss of sleep and wake states under urethane. PETH similarity has no measure either, so only peak timing is judged there.
- **No figure images or PDF:** I could not see which comparisons carry asterisks in Figure 5B and 5C.
- **Code gaps:** `Movement_Periods` is called but not in the repository. There is also no code for spindle detection, activation rate, reshuffles or the urethane experiment.

## End of run

18 turns, 4 minutes, $1.54 at API prices, result: success.
