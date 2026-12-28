# abramson-2023 · claims · run 52124084754

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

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
ls -la paper; wc paper/*.txt; cat tools/claims_check.py; grep -rl "ngf1vhhxp" --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.83930.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/dryad-ngf1vhhxp.yaml papers/datasets/abramson-2023.yaml; grep -n -B3 -A25 "elife.83930\|ngf1vhhxp" papers/manifest.yaml papers/triage.yaml | cut -c1-600; cat schemas/claims.schema.json
```

```
# Whether each paper Dryad:ngf1vhhxp names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dryad
  id: ngf1vhhxp
date: '2026-12-27'
papers:
- doi: 10.7554/elife.83930
  relation: primary_article
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names Dryad:ngf1vhhxp and no other dataset.
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.7554/elife.83930
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q https://github.com/derdikman/Abramson_code r 2>&1 | tail -3; cd r && git log -3 --format='%H %ad %s' && git ls-files | head -100 && wc -l $(git ls-files | grep '\.m$')
```

```
943dead3e093eea9c105ae83cebdd94b9011268c Wed Aug 16 17:04:01 2023 +0300 Add files via upload
a70d30fe86da125afe6530bc3950cba50f3f8fe3 Sat Oct 22 13:50:37 2022 +0300 Add files via upload
be2119501934cf0b559fcb1ecab3fcea52b82ae7 Sat Oct 22 13:44:11 2022 +0300 Update README.md
AllDataAnalysis.R
AllFinalResultsOnset+5sec_200mSec_bins.csv
AnalyzeAllData.m
AnalyzePopulation.m
AnalyzeTransitions.m
AnalyzedData_Onset+5sec_100msBins.mat
AnalyzedData_Onset16sec.mat
AnalyzedData_Peak+5sec_100msBins.mat
AnalyzedData_Peak16sec.mat
BarFigures.R
CheckPhasePrecessionPop.m
CompareFiringRatesDistributionsOfTimeVsDistanceCells.m
CompareMaxFiringRatesVsVelocityPerCellType.m
CompareMaxFiringRatesVsVelocityPerTrialType.m
GetResultsAndChiSquare.m
LICENSE
NeuronFiringTimeVsDistance.m
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r && cat README.md ReadMe.txt RunAllSessionsTimeVsDistance.m AnalyzeAllData.m GetResultsAndChiSquare.m ROC.m ShuffleHistogram.m CompareFiringRatesDistributionsOfTimeVsDistanceCells.m
```

```
# Abramson_code

Code to supplement the submission of Time or distance: predictive coding of Hippocampal cells, by Shai Abramson et al., 2022
KrausData :  .mat files containing the data from each of the trials

AnalyzeAllData.m : matlab function running analysis of all session and creates 'AnalyzedData.mat'
RunAllSessionsTimeVsDistance.m : matlab script running the analysis of all trials (called from AnalyzedAllData.m)
NeuronFiringTimeVsDistance.m : matlab script analyzing a given trial (called from TunAllSessionsTimeVsDistance.m)

GetResultAndChiSquare.m :  Calculate the Chi-Square results for each animal and for all animals
AnalyzePopulation.m : Based on the analysis file given, calculate the number of cells in every category
CompareFiringRatesDistributionsOFTimeVsDistance.m : Compares the firing rates distributions of the Time vs Distance cells
CompareMaxFiringRatesVsVelocityPerCellType.m : The script plots the averaged max firing rate of each run vs the velocity for time and distance cells.
CompareMaxFiringRatesVsVelocityPerTrialType.m : The script plots the averaged max firing rate of each run vs the velocity in Fixed-Time and Fixed-Distance experiments.
ROC.m : Plot the Receiver Operating Characteristic and Youden index 
ShuffleHistogram :  Present the population analysis vs shuffle in voilin graphs
 
Results mat files : 
AllFinalResultsOnset+5sec_100mSec_bins.mat : Analysis results with 100mSec bins, Onset analysis
AnalyzedData_Onset16sec.mat : Analysis results with 100mSec bins, Onset analysis, truncated to 16sec
[... 597 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r && sed -n 1,620p NeuronFiringTimeVsDistance.m
```

```
% Analyze a session data (filename) Neuron (Neuron#, 0=all)
% Generate figures and data summary (R)
% Author : Shai Abramson Jan/2021
%
%
%
%
% R legend :
% ---------
% Total runs
% Valid runs
% Valid Runs Left Turns
% Valid Runs Right Turns
% Fit Time
% Fit Distance
% RMS
% Mean Time
% Max Onset Time
% Mean Distance
% Max Onsset Distance
[... 599 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r && sed -n 620,1161p NeuronFiringTimeVsDistance.m; cat BarFigures.R Summary.R AllDataAnalysis.R | cut -c1-300 | head -250
```

```
<persisted-output>
Output too large (37.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1f4671b1-65f3-4380-9682-084056184c1f/tool-results/bmj3xe0ds.txt

Preview (first 2KB):
            Time = OnSetTime(Rx); % Onset time
            Distance = V.*Time; % Onset distance
            ConstTime = mean(Time)*[0:MxTime]; % Distance in case of constant time
            ConstTime1 = mean(Time).*ones(1,(MxTime+1)); % Constant time
            ConstDist = mean(Distance).*ones(1,(MxTime+1)); % Constant distance
            minSpeed = min(tm.Speed);
            maxSpeed = max(tm.Speed);
            if SessionType==1 % Fixed Distance
                minTimeValue = min(tm.stop-tm.start); % min time
                minTime = minTimeValue.*ones(size(minSpeed:maxSpeed)); % min time vector
                minDist = minTimeValue.*[minSpeed:maxSpeed]; % distance of the min time
            else % Fixed Time
                minDistValue = min((tm.stop(SpeedOrder)-tm.start(SpeedOrder)).*tm.Speed(SpeedOrder)); % min distance
                minDist = minDistValue.*ones(size(minSpeed:maxSpeed)); % min Dist vector
                minTime = minDistValue./[minSpeed:maxSpeed]; % min distance
            end
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r && sed -n 650,790p NeuronFiringTimeVsDistance.m; grep -n "R = \[\|R(n\|R=\|Ratio of\|CellT_RV(n)\|CellS_V(n)\|Avg" NeuronFiringTimeVsDistance.m; sed -n 1060,1161p NeuronFiringTimeVsDistance.m
```

```
[fitTimeRVel,S] = polyfit(1./V(O),Time(O),1); % Linear regression between the OnSet time and 1/velocity
            [RegTimeRVel,] = polyval(fitTimeRVel,1./V,1); % Estimation of time based on 1/velocity
            [RegTimeRVel1,] = polyval(fitTimeRVel,1./[0:MxTime],1); % Estimation of time based on 1/velocity, entire range
            [RegTimeRVel2,] = polyval(fitTimeRVel,1./tm.Speed(SpeedOrder),1); % Estimation of time based on 1/velocity, entire range
            
            [r2 rmse] = rsquare(Time,RegTimeRVel,false);
            [h,p] = ttest(RegTimeRVel,Time);
            [cR,cP]=corrcoef(Time,1./V);
            cS = size(cR);
            if cS(1)==2
                cR=cR(2,1);
            end
            mdlRV_T = fitlm(Time,1./V);
            mdlT_RV = fitlm(1./V,Time);
            eval(strcat(filename(1:4),filename(6:end),'{',int2str(n),'}.TVR=mdlT_RV;'));
            
            m = mdlT_RV.Coefficients.Estimate(2); % regression coefficient
            m0 = mdlT_RV.Coefficients.Estimate(1); % regression constant
            
            EsT_RV = sum((m./V-Time+m0).^2);
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r && cat AnalyzePopulation.m; cut -c1-200 BarFigures.R | head -120
```

```
% Based on the analysis file given, calculate the number of cells in every category

function  [ByPValue,ByFit,ByCellType,TrialType]= AnalyzePopulation(file,Shuffle, Trials)
load(file);
if nargin<2
    Shuffle=0;
end
if nargin<3
    Trials=[1:18];
end

ShowBar = 0; % 0= do not show, 1=show the bar graph
minFiringRate=0.5; % *hz) Minimum firing rate to consider
maxFiringRate=15; % (hz) Maximum firing rate to consider
MinTime = 1; % Do not analyze cells with peak at time less than MinTime from treadmill start (Sec)
MinValidRunsPercentage = 0.1; % minimum required runs for analysis
FitThreshold=[0.5 100]; % Thresholds for the Fit metrics
CellTypeThreshold=0.0; % Thresholds for the CellType metrics
PvalueThreshold=0.05; % Thresholds for the PValue metrics

[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && for v in 1 2 3; do curl -sfL -m 60 -o e$v.xml https://raw.githubusercontent.com/elifesciences/elife-article-xml/master/articles/elife-83930-v$v.xml && echo v$v $(wc -c <e$v.xml); done
curl -sL -m 60 -o pmc.xml "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10712950" ; ls -la *.xml
f=$(ls -S *.xml | head -1); python3 -I - $f <<'E'
import re,sys
t=open(sys.argv[1]).read()
for m in re.finditer(r'<disp-formula.*?</disp-formula>',t,re.S): print(re.sub(r'\s+',' ',m.group(0))[:3500],'\n')
i=t.find('match units'); print(t[i-200:i+1500])
print(re.findall(r'<supplementary-material.*?</supplementary-material>',t,re.S))
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -I - e2.xml <<'E'
import re,sys
t=open(sys.argv[1]).read()
i=t.find('<sub-article')
s=re.sub(r'<mml:math.*?</mml:math>',' [eq] ',t[i:],flags=re.S)
s=re.sub(r'</p>','\n',s); s=re.sub(r'<[^>]+>','',s)
print(len(s)); print(s[:30000])
E
```

```
21832
10.7554/eLife.83930.sa0Editor's evaluationColginLaura LReviewing Editorhttps://ror.org/00hj54h04University of Texas at AustinUnited StatesThe manuscript is a new analysis of previously published data from experiments in which rats ran on a treadmill in either fixed-time or fixed-distance trials. The valuable results provide convincing evidence to demonstrate that time and distance cells are more common in fixed-time and fixed-distance trials, respectively. These findings suggest that the hippocampus flexibly shifts between representing variables depending on their relevance.
10.7554/eLife.83930.sa1Decision letterColginLaura LReviewing Editorhttps://ror.org/00hj54h04University of Texas at AustinUnited StatesOur editorial process produces two outputs: i) public reviews designed to be posted alongside the preprint for the benefit of readers; ii) feedback on the manuscript for the authors, including requests for revisions, shown below. We also include an acceptance summary that explains what the editors found interesting or important about the work.
Decision letter after peer review:
Thank you for submitting your article &quot;Time or distance: predictive coding of Hippocampal cells&quot; for consideration by eLife. Your article has been reviewed by 3 peer reviewers, and the evaluation has been overseen by a Reviewing Editor and Laura Colgin as the Senior Editor. The reviewers have opted to remain anonymous.
The reviewers have discussed their reviews with one another, and the Reviewing Editor has drafted this to help you prepare a revised submission.
Essential revisions:
1) Reviewers agreed that the authors have not been precise and clear enough about what they are referring to as a predictive code and the source of its importance. That is, authors need to provide a properly-referenced definition of what is meant by predictive coding (including to what degree it is or is not distinct from flexibility of representation). Also, authors should provide a summary of wh
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/abramson-2023.yaml <<'E'
# Claims for Abramson, Kraus, White, Hasselmo, Morris & Derdikman (2023), eLife 12:e83930,
# "Flexible coding of time or distance in hippocampal cells". Data in DRYAD:ngf1vhhxp.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md. The dataset's files were not opened.
#
# Text read: the version of record, full text from PubMed Central (PMC10712950, JATS flattened),
# with its Methods and the legends of the figures and figure supplements. The equations and the
# published author response were read in eLife's own XML of version 2. The only supplementary file
# eLife lists is an MDAR checklist; the "supplementary Methods" the Results mention are the
# "Additional metrics" part of the Methods. No PDF or figure image was available, so numbers
# printed only inside figures (the counts by the FIT and p-value metrics, the per-animal counts,
# the TDI values) are not given here.
#
# Code read: https://github.com/derdikman/Abramson_code at commit
# 943dead3e093eea9c105ae83cebdd94b9011268c. It holds the MATLAB analysis of one session
# (NeuronFiringTimeVsDistance.m), the run over all sessions, the classification
# (AnalyzePopulation.m), the chi-square tests, the ROC, the shuffle and the firing-rate scripts,
# R scripts for the bar figures, and results files (.mat, .csv). The results files were not opened.
#
# Data the paper used: recordings of hippocampal (CA1) cells by Kraus et al. (2013), re-analysed.
# Six rats ran on a treadmill in the central stem of a figure-8 maze. 18 sessions of 31 to 57 runs,
# each run at a speed drawn from 35 to 49 cm/s, each session of fixed time or of fixed distance.
# 930 cells. Variables: spike times, treadmill start and stop times, treadmill speed.
# Sessions, as RunAllSessionsTimeVsDistance.m lists them (counts per animal agree with the legend
# of Figure 3, figure supplement 2):
#   fixed distance (525 to 900 cm in the code's comment): bk26-0323, bk26-0326, bk26-0401,
#     bk33-0723, bk35-0827, bk41-0317, bk41-0406, bk49-0217, bk49-0222
#   fixed time (16 s in the code's comment): bk35-0831, bk35-0902, bk41-0325, bk41-0331,
#     bk45-0803, bk45-0812, bk45-0826, bk49-0210, bk49-0214
#
# Where the paper contradicts itself, and how it is read here (details in the criteria):
#   - Equation 3 multiplies the distance deviation by the velocity "in order to match units"; only
#     division matches units, and the code divides.
#   - Equation 4 and the p-value metric attach the time and distance labels the wrong way round
#     against the paper's own account of Equations 1 and 2; the code has them the right way round.
#   - The legend of Figure 3, figure supplement 3 counts 304 time and 374 distance cells (678);
#     the Results' counts add up to 305 and 374 (679).
#   - The Results print "p>>0.001" for the main chi-square; the legend of Figure 3 has p<<0.001,
#     which is what a chi-square of 75.1 gives. Recorded as p < 0.001.
schema_version: 2
paper: doi:10.7554/elife.83930
claims:
- id: fig1bc-session-types
  statement: The recordings come from two types of session, in which the treadmill ran either for
    a fixed time or for a fixed distance, with 31 to 57 runs per session at speeds of 35 to 49 cm/s.
    Three of the six rats ran one type only and three ran both.
  source: Results, paragraph 1; Figure 1b and 1c; animals and session counts in the legend of
    Figure 3, figure supplement 2
  quote: In each session, consisting of 31-57 runs, the treadmill was operated either for a fixed
    time or for a fixed distance, where in each run the velocity was set to a randomly chosen speed
    in the range of 35-49 cm/s ... Three of the six rats were trained and recorded exclusively in
    fixed-distance or fixed-time sessions, while the remaining three rats were trained and recorded
    in sessions of both types.
  criterion: >-
    The session type is computed with the code's rule (NeuronFiringTimeVsDistance.m), a
    fixed-distance session when the longest and shortest runs differ by more than 1 s, otherwise a
    fixed-time session. Run distance is run duration times treadmill speed (same script).
    Reproduced when the 18 sessions divide into 9 fixed-distance and 9 fixed-time sessions,
    distributed over the animals as the legend and RunAllSessionsTimeVsDistance.m give them (BK26 3
    and BK33 1 distance only, BK45 3 time only, BK35 3, BK41 4 and BK49 4 of both types), and every
    session's number of runs and every run's speed lie inside the paper's ranges widened by 10% of
    each bound (27.9 to 62.7 runs, 31.5 to 53.9 cm/s). Partially reproduced when the session types
    hold and a range does not. The paper gives no numeric definition of a fixed distance; the spread
    of run distances in each fixed-distance session is reported and does not decide.
- id: cells-analysed
  statement: Of 930 recorded cells, 679 met the paper's inclusion rule (at least 10 runs with
    firing peaks above 0.5 Hz, peak firing during the treadmill run), 444 of them in fixed-distance
    and 235 in fixed-time sessions.
  source: Results, paragraph 4 (counts and inclusion rule); Materials and methods, paragraph 2
  quote: Of 930 cells recorded we analyzed 679 cells with at least 10 runs showing firing peaks
    greater than 0.5 Hz. Only cells with peak firing rates occurring during the treadmill run were
    included in the analysis. ... Of the 444 neurons recorded in fixed-distance sessions ... in the
    fixed-time sessions 76 of 235 neurons
  expected:
  - quantity: cells recorded, all 18 sessions
    value: 930
    tolerance: 93
    unit: cells
  - quantity: cells analysed
    value: 679
    tolerance: 67.9
    unit: cells
  - quantity: cells analysed, fixed-distance sessions
    value: 444
    tolerance: 44.4
    unit: cells
  - quantity: cells analysed, fixed-time sessions
    value: 235
    tolerance: 23.5
    unit: cells
  criterion: >-
    This selection and these onsets are used by the claims below (the "text procedure"). From the
    Methods and Results: spikes of each run are counted in 100 ms bins from treadmill start to 5 s
    after treadmill stop; a run's peak is its highest bin; a cell is kept when at least 10 runs have
    a peak above 0.5 Hz, its average peak firing is at least 0.5 Hz, and its peak falls during the
    treadmill run. The onset is found by walking back from the peak through the firing until a
    silence of at least 1 s; the bin after that silence is the onset. From the code
    (NeuronFiringTimeVsDistance.m, OnsetType 2), where the Methods are silent: of tied highest bins
    the first is the peak; the onset is the time of the first spike of that burst; when no silence
    of 1 s precedes the peak, it is the run's first spike; a run whose peak is in the first bin is
    not used; onset distance is onset time times the run's treadmill speed. Runs without a spike
    have no peak and are not used.
    Open details, with the readings the paper allows. (1) Average peak firing: (a) the mean over
    runs of each run's peak rate, the Methods' wording; (b) the highest value of the smoothed
    tuning curves of the three velocity groups, as in the code. (2) Peak during the treadmill run:
    (a) the peak of the cell's rate averaged over runs falls no later than the end of the session's
    shortest run; (b) the code's rule, on the tuning curves of the three velocity groups (by
    distance in fixed-distance sessions, by time in fixed-time sessions), rejecting the cell when
    its only or its second peak is more than 1 s (or 40 cm) beyond the shortest run; (c) run by
    run, dropping runs whose peak comes after treadmill stop and keeping cells with 10 runs left.
    (3) Filters found only in AnalyzePopulation.m, a mean onset later than 1 s and a maximum rate
    below 15 Hz: (a) applied, as the code settles what the text omits; (b) not applied, as the paper
    does not mention them. Reproduced when all four counts are within tolerance under one reading;
    partially reproduced when the recorded total is and the analysed counts are not.
    Variant to show (the "code procedure"): the scripts as written. They differ from the text in
    using 0.2 s bins (the text says 100 ms, and so do the names of the results files); in giving a
    run without spikes an artificial spike at 0.1 s, so that it counts as valid with onset 0.1 s;
    and in taking the maximum rate in AnalyzePopulation.m from columns 28 to 30, which as
    AnalyzeAllData.m writes them hold two residual statistics and the low-speed peak rate only
    (columns 30 to 32 hold the three peak rates, as the firing-rate script has it).
- id: fig2-time-and-distance-cells
  statement: Some hippocampal cells respond at a constant time after treadmill start (time cells)
    and others at a constant distance travelled on the treadmill (distance cells).
  source: Results, paragraph 4; Figure 2 and Figure 2, figure supplement 1
  quote: we observed both distance cells, showing a response at constant distances the animal
    traveled on the treadmill, and time cells, showing a response at constant times from the
    treadmill start
  depends_on:
  - cells-analysed
  criterion: >-
    The paper shows this with example cells it does not identify by session or number, and sets no
    count. It is judged with the paper's strictest metric, the p-value metric as read in
    figs1-pvalue-metric, reading (a). Reproduced when at least two time cells and at least two
    distance cells are found, the number of each that Figure 2a to 2h shows; not reproduced when
    either kind is absent; partially reproduced otherwise. One cell of each kind is plotted as in
    Figure 2, onset distance against speed and onset time against 1/speed with their linear fits.
- id: fig3a-fixed-distance-majority
  statement: In fixed-distance sessions distance cells are the majority, 67% (298 of 444 cells,
    against 146 time cells) by the CellType metric.
  source: Results, paragraph 4; Figure 3a
  quote: In fixed-distance sessions, the neurons exhibited a significant majority (67%) of distance
    cells. ... Of the 444 neurons recorded in fixed-distance sessions, the CellType index classified
    298 cells as distance cells and 146 as time cells
  depends_on:
  - cells-analysed
  expected:
  - quantity: distance cells among cells analysed, fixed-distance sessions
    value: 67
    tolerance: 6.7
    unit: percent
  criterion: >-
    Cells and onsets by the text procedure of cells-analysed. For each cell, over its valid runs,
    CellType = (A - B) / (A + B), where B is the sum over runs of the squared deviation of onset
    time from its mean, and A the sum of squared deviations of onset distance from its mean,
    brought to units of time with the run's speed (Equation 3). Time cell when CellType > 0,
    distance cell when CellType < 0 (Results, paragraph 5). The speed enters A in two ways in the
    sources: (a) each deviation is divided by the speed before squaring, as the code does
    (NeuronFiringTimeVsDistance.m, EsS_VxSpeed; AnalyzePopulation.m, columns 20 and 24); (b) it is
    multiplied by the speed, as Equation 3 prints. Reading (a) decides, since the Methods say the
    factor is there "in order to match units" and only division does that; with distance in cm,
    (b) makes A larger than B by orders of magnitude for almost any cell, so it cannot separate the
    two kinds. (b) is shown as a variant. No outliers are removed (code). The percentage is
    distance cells over all analysed cells of the nine fixed-distance sessions, pooled. Reproduced
    when it is within tolerance; partially reproduced when distance cells are the majority but the
    percentage is outside it. The counts, the count per session (Figure 3a shows mean and SEM over
    18 sessions) and the result of the code procedure are reported.
- id: fig3a-fixed-time-majority
  statement: In fixed-time sessions time cells are the majority, 68% (159 of 235 cells, against 76
    distance cells) by the CellType metric.
  source: Results, paragraph 4; Figure 3a
  quote: By contrast, in fixed-time sessions time encoding cells dominated (68%). ... Conversely, in
    the fixed-time sessions 76 of 235 neurons were classified by this index as distance cells and
    159 of 235 were classified as time cells.
  depends_on:
  - cells-analysed
  expected:
  - quantity: time cells among cells analysed, fixed-time sessions
    value: 68
    tolerance: 6.8
    unit: percent
  criterion: >-
    Cells, onsets and CellType as in fig3a-fixed-distance-majority, over the nine fixed-time
    sessions pooled. Reproduced when the percentage of time cells is within tolerance; partially
    reproduced when time cells are the majority but the percentage is outside it.
- id: fig3a-type-depends-on-session
  statement: Whether a cell is classed as a time or a distance cell depends significantly on
    whether it was recorded in a fixed-time or a fixed-distance session.
  source: Results, paragraph 4; Figure 3a
  quote: The relation between the cell type and the experiment type is significant ( χ 2 (1)=75.1,
    p>>0.001 for the total cell population).
  depends_on:
  - fig3a-fixed-distance-majority
  - fig3a-fixed-time-majority
  statistics:
  - test: Pearson's chi-squared test using two categories
    statistic: χ2(1) = 75.1
    p: 0.001
    p_relation: "<"
    n: 679 cells (444 in fixed-distance and 235 in fixed-time sessions)
  criterion: >-
    Pearson's chi-square on the 2 by 2 table of cell type (CellType metric) by session type, all
    cells pooled, with expected counts from the overall proportions of the two cell types (Methods,
    paragraph on the relation between cell type and session type) and without continuity
    correction, which is what the paper's four counts need to give 75.1. Reproduced when p < 0.001
    and the share of distance cells is higher in fixed-distance sessions; partially reproduced when
    the direction holds with p between 0.001 and 0.05. The chi-square itself is reported beside 75.1
    and not held to a tolerance, as it grows with the number of cells.
- id: figs1-fit-metric
  statement: The dependence of cell type on session type also holds when cells are classified by
    the FIT metric, which uses the slopes of the linear fits.
  source: Results, paragraph 4; Figure 3, figure supplement 1a
  quote: Cells type classified by the FIT metric ( a ) and p-Value metric ( b ), averaged over all
    animals and trials, for fixed distance and fixed time experiments (n=18 experiments, mean ± SEM)
    p<<0.001 by Pearson's chi-squared test using two categories.
  depends_on:
  - cells-analysed
  statistics:
  - about: cell type by the FIT metric, fixed-distance against fixed-time sessions
    test: Pearson's chi-squared test using two categories
    p: 0.001
    p_relation: "<"
    n: 18 experiments
  criterion: >-
    Cells and onsets by the text procedure of cells-analysed. For each cell, m is the slope of
    onset distance on speed and k the slope of onset time on 1/speed (Equations 1 and 2). Time cell
    when m over the mean onset time exceeds 0.5; distance cell when k over the mean onset distance
    exceeds 0.5; otherwise unclassified (Equation 4). Equation 4 as printed gives the first case the
    value -1, which the next sentence calls a distance cell; the assignment used here follows the
    Methods' account of Equations 1 and 2 (for a time cell m approximates the encoded time, for a
    distance cell k the encoded distance) and AnalyzePopulation.m. The printed assignment is shown as
    a variant.
    Open details. (1) Threshold: (a) 0.5 on the ratio, as Equation 4 prints, which decides;
    (b) the code's, 2 x ratio - 1 > 0.5, that is a ratio above 0.75, with an upper limit of 100 on
    the same scale, shown as a variant. (2) Outliers: (a) the slopes are fitted to all valid runs,
    as the Methods describe; (b) runs that are outliers in onset distance by the generalized ESD
    test are removed first, as in the code (isoutlier, 'gesd'), which the paper does not mention.
    (3) A cell that meets both conditions, on which the paper is silent, is counted in both classes,
    as in the code; the number of such cells is given.
    The test is that of fig3a-type-depends-on-session on the classified cells. Reproduced when
    p < 0.001, distance cells outnumber time cells in fixed-distance sessions and time cells
    outnumber distance cells in fixed-time sessions; partially reproduced when p < 0.05 with a
    higher share of distance cells in fixed-distance sessions but one of these fails. The paper
    prints the percentages only in the figure.
- id: figs1-pvalue-metric
  statement: The dependence of cell type on session type also holds when cells are classified by
    the stricter p-value metric, which uses the significance of the linear relations.
  source: Results, paragraph 4; Figure 3, figure supplement 1b
  quote: Cells type classified by the FIT metric ( a ) and p-Value metric ( b ), averaged over all
    animals and trials, for fixed distance and fixed time experiments (n=18 experiments, mean ± SEM)
    p<<0.001 by Pearson's chi-squared test using two categories.
  depends_on:
  - cells-analysed
  statistics:
  - about: cell type by the p-value metric, fixed-distance against fixed-time sessions
    test: Pearson's chi-squared test using two categories
    p: 0.001
    p_relation: "<"
    n: 18 experiments
  criterion: >-
    Cells and onsets by the text procedure of cells-analysed. For each cell, two linear regressions
    over its valid runs, onset distance on speed and onset time on 1/speed, each with the F-test of
    no linear relation at p < 0.05 (Methods). The sources assign the classes in opposite ways.
    (a) AnalyzePopulation.m: time cell when distance depends on speed (p < 0.05) and time does not
    depend on 1/speed (p >= 0.05), distance cell in the reverse case, cells with both or neither
    unclassified. (b) The Methods as printed: distance cell when the distance-speed relation is
    significant, time cell when the time-1/speed relation is. Reading (a) decides, since the Methods
    themselves say that an ideal distance cell has a small velocity-dependent term in distance and
    an ideal time cell a small one in time; (b) contradicts this, and is shown as a variant. The
    code rounds p to two decimals before comparing it with 0.05; unrounded values are used, and the
    rounded ones shown as a variant. The test and the outcomes are those of figs1-fit-metric.
- id: figs1-peak-based
  statement: The same dependence of cell type on session type is found, by all three metrics, when
    the time of peak firing is used in place of the response onset.
  source: Results, paragraph 4; Materials and methods, paragraph 2; Figure 3, figure supplement 1c
    to 1f
  quote: Basing our analysis on the peak values instead yielded comparable results and levels of
    statistical significance
  depends_on:
  - fig3a-type-depends-on-session
  - figs1-fit-metric
  - figs1-pvalue-metric
  criterion: >-
    The three classifications and chi-square tests of the claims this one depends on, with each
    run's onset replaced by the time of its peak bin (Methods; OnsetType 3 in
    NeuronFiringTimeVsDistance.m, which takes the peak bin's index times the bin width). The
    same cells are used. Reproduced when, for all three metrics, p < 0.001 with distance cells the
    majority of classified cells in fixed-distance sessions and time cells in fixed-time sessions;
    partially reproduced when that holds for one or two of them. The counts per class from onset
    and from peak are set side by side, as in panel c.
- id: bin-size-robust
  statement: The results are similar when the firing is binned at other resolutions between 50 ms
    and 500 ms.
  source: Materials and methods, paragraph 2
  quote: We divided the treadmill moving times into 100ms time bins (other bin resolutions between 50
    ms and 500 ms were tested and provided similar results).
  depends_on:
  - fig3a-type-depends-on-session
  criterion: >-
    The paper does not say which resolutions were tested nor what counts as similar. The analysis of
    fig3a-type-depends-on-session is repeated with bins of 50 ms and 500 ms, the ends of the stated
    range, and 200 ms, the value set in NeuronFiringTimeVsDistance.m. Similar is read as the paper's
    result holding. Reproduced when at each of the three widths the chi-square has p < 0.001,
    distance cells are the majority in fixed-distance sessions and time cells in fixed-time
    sessions; partially reproduced when that holds at one or two of them.
- id: figs2-per-animal-dependence
  statement: In five of the six animals, taken one at a time, cell type depends significantly on
    session type (BK35, BK49, BK45, BK33 and BK26).
  source: Results, paragraph 4; Figure 3, figure supplement 2
  quote: All distributions show a significant dependency on the session type (χ 2 (1)>12, p<<0.001
    for BK35,BK49,BK45,BK33 and χ 2 (1)=5.7, p<0.02 for BK26 by Pearson's chi-squared test using two
    categories.), except for animal BK41 (χ2(1)=2.38, p=0.12).
  depends_on:
  - cells-analysed
  - fig3a-fixed-distance-majority
  - fig3a-fixed-time-majority
  statistics:
  - about: BK35, BK49, BK45 and BK33, each
    test: Pearson's chi-squared test using two categories
    statistic: χ2(1) > 12
    p: 0.001
    p_relation: "<"
  - about: BK26
    test: Pearson's chi-squared test using two categories
    statistic: χ2(1) = 5.7
    p: 0.02
    p_relation: "<"
  criterion: >-
    Cell types by the CellType metric as in fig3a-fixed-distance-majority, since the Results give
    these values straight after its counts; the FIT and p-value metrics, which the figure also
    shows, are variants. For BK35 and BK49, recorded in both session types, the 2 by 2 chi-square of
    fig3a-type-depends-on-session on that animal's cells. For BK26, BK33 and BK45, recorded in one
    type, a chi-square with 1 degree of freedom of the animal's two counts against the proportions of
    all animals' cells (Methods; the legend gives 55% distance and 45% time cells). The reference is
    the proportion found here; the paper's 55 and 45% is shown as a variant. An animal counts when
    p < 0.05, the paper's level for its other tests, with the excess in the direction of its session
    type. Reproduced when all five count; partially reproduced when three or four do. The chi-square
    values are reported beside the paper's and not held to a tolerance, as they grow with the number
    of cells.
- id: figs2-bk41-no-dependence
  statement: In one animal, BK41, recorded in both session types, cell type does not depend
    significantly on session type.
  source: Results, paragraph 4; Figure 3, figure supplement 2
  quote: except for animal BK41 (χ2(1)=2.38, p=0.12)
  depends_on:
  - cells-analysed
  - fig3a-fixed-distance-majority
  - fig3a-fixed-time-majority
  statistics:
  - test: Pearson's chi-squared test using two categories
    statistic: χ2(1) = 2.38
    p: 0.12
  criterion: >-
    A claim of absence, judged on the paper's test, the 2 by 2 chi-square of
    fig3a-type-depends-on-session on BK41's cells (four sessions), classified by the CellType
    metric. Reproduced when p >= 0.05; not reproduced when p < 0.05. The share of distance cells in
    each session type is given either way. The paper states no threshold for this test; 0.05 is the
    level it uses elsewhere and lies between the p-values it calls significant (below 0.02) and
    this one.
- id: figs3-max-firing-rate-similar
  statement: Time cells and distance cells have similar distributions of maximum firing rate.
  source: Figure 3, figure supplement 3; Materials and methods, last paragraph
  quote: The time cells and distance cells distributions are similar (p=0.975, Kolmogorov-Smirnov
    test for the max firing rate, p=0.675 for the average firing rate).
  depends_on:
  - cells-analysed
  - fig3a-fixed-distance-majority
  - fig3a-fixed-time-majority
  statistics:
  - about: maximum firing rate, time against distance cells
    test: Kolmogorov-Smirnov test
    p: 0.975
    n: 304 time cells and 374 distance cells
  criterion: >-
    A claim of absence, judged on the paper's test. Time and distance cells by the CellType metric,
    all sessions pooled, as in CompareFiringRatesDistributionsOfTimeVsDistanceCells.m. A cell's
    maximum rate is the highest of the peaks of its smoothed time tuning curves in the three
    velocity groups (same script, columns 30 to 32; the smoothing is in
    NeuronFiringTimeVsDistance.m). The paper names only a Kolmogorov-Smirnov test; the script shows
    what it was run on. Each class's rates are put in a histogram of 10 bins of its own, the counts
    are divided by the class's total, and the two-sample test compares the two sets of 10 bar
    heights. The printed p-values are those of such a test (with 10 values a side, the asymptotic
    p is 0.975 for a distance of 0.2 and 0.675 for 0.3), so this is the test that decides.
    Reproduced when p >= 0.05, not reproduced when p < 0.05; the paper states no threshold here, and
    0.05 is the level it uses elsewhere. The test on bar heights compares the shapes of two
    histograms and not the rates, so the two-sample Kolmogorov-Smirnov test on the cells' rates
    themselves must be shown as a variant, with its distance and the median rate of each class.
- id: figs3-average-firing-rate-similar
  statement: Time cells and distance cells have similar distributions of average firing rate.
  source: Figure 3, figure supplement 3; Materials and methods, last paragraph
  quote: The time cells and distance cells distributions are similar (p=0.975, Kolmogorov-Smirnov
    test for the max firing rate, p=0.675 for the average firing rate).
  depends_on:
  - cells-analysed
  - fig3a-fixed-distance-majority
  - fig3a-fixed-time-majority
  statistics:
  - about: average firing rate, time against distance cells
    test: Kolmogorov-Smirnov test
    p: 0.675
    n: 304 time cells and 374 distance cells
  criterion: >-
    As figs3-max-firing-rate-similar, same test, threshold and variant, on each cell's average
    firing rate. The paper does not define the average. The main measure is the mean over runs of
    the run's rate, a run's rate being the mean of its binned rate as in
    NeuronFiringTimeVsDistance.m (Spk.Avg), where the bins go from treadmill start to the run's last
    spike within the analysed period. Variants to show are the rate over the whole analysed period
    of each run, and the script as written, which intends the mean over runs but, through a loop
    index, takes the last run's value only.
- id: fig3b-roc-threshold
  statement: A CellType threshold of 0 best separates the two session types (maximum Youden index),
    classing 67% of cells as distance cells in fixed-distance sessions and 32% in fixed-time
    sessions.
  source: Results, paragraph 5; Figure 3b (the Results cite it as Figure 2d)
  quote: We found that the optimal threshold (maximum Youden index) for classification of a session
    based on the CellType metric, was 0. This threshold classifies 67% of the cells as Distance in
    the Distance sessions and only 32% on the Time sessions.
  depends_on:
  - cells-analysed
  - fig3a-fixed-distance-majority
  - fig3a-fixed-time-majority
  expected:
  - quantity: true positive rate at threshold 0 (distance cells in fixed-distance sessions)
    value: 67
    tolerance: 6.7
    unit: percent
  - quantity: false positive rate at threshold 0 (distance cells in fixed-time sessions)
    value: 32
    tolerance: 3.2
    unit: percent
  criterion: >-
    CellType as in fig3a-fixed-distance-majority. As in ROC.m, the threshold runs from 1 to -1 in
    steps of 0.01, a cell is a distance cell when CellType is below it, the true and false positive
    rates are the shares of distance cells in fixed-distance and fixed-time sessions, and the Youden
    index is their difference. A 10% tolerance has no meaning for a threshold of 0, so the optimum is
    taken to be at 0 when the maximum falls at -0.01, 0 or 0.01, the three points ROC.m marks as the
    optimum's neighbourhood. Reproduced when it does and both rates are within tolerance. Partially
    reproduced when the maximum falls elsewhere but the index at 0 is at least 90% of it (the
    registry's 10% tolerance), or when the maximum is at 0 and a rate is outside tolerance.
- id: fig3c-shuffle
  statement: With all runs truncated to 16 s, the balance between distance and time cells in each
    session type differs significantly from that found when session types are shuffled, by all three
    metrics.
  source: Figure 3c; Results, paragraph 6
  quote: The type of experiment, either fixed-time or fixed-distance, was randomized 1000 times for
    each of the sessions. All experiments were truncated to 16 s in order to prevent biases. ... The
    arrows are indicating the actual results which are significant compared to the shuffle
    distribution.
  depends_on:
  - cells-analysed
  - fig3a-fixed-distance-majority
  - fig3a-fixed-time-majority
  - figs1-fit-metric
  - figs1-pvalue-metric
  criterion: >-
    The analysis is repeated from the spikes on the first 16 s of each run, without the 5 s after
    treadmill stop (settings given for the shuffle in NeuronFiringTimeVsDistance.m), including the
    selection of cells. For each metric (CellType, FIT, p-value, as read in their own claims) and
    each session type, TDI = (distance cells - time cells) / (distance cells + time cells), as the
    legend defines it, each type with its own cells in the denominator. (AnalyzePopulation.m divides
    the CellType value of fixed-time sessions by the fixed-distance total; the legend's definition is
    used.) The session types are shuffled 1000 times and the TDI computed each time.
    Open details. (1) What is shuffled: (a) the types of the 18 sessions, 9 of each kept, all cells
    of a session moving together, as the legend's "for each of the sessions" says; (b) the type
    label of each analysed cell, the number of cells per type kept, as AnalyzePopulation.m does.
    (2) The level of significance, which the paper does not give: 0.05, the level it uses elsewhere,
    (a) two-sided or (b) one-sided in the expected direction (higher TDI in fixed-distance, lower in
    fixed-time sessions). The p-value is the share of shuffles at least as extreme as the actual
    TDI. Every combination is run. For a combination, the claim is reproduced when all six actual
    values (three metrics, two session types) are significant in the expected direction, partially
    reproduced when both CellType values are but not all six, and not reproduced otherwise.
E
python tools/claims_check.py claims/abramson-2023.yaml paper/10.7554-elife.83930.txt
grep -niE "—|–|\brather\b" claims/abramson-2023.yaml; git status --short; awk 'length>102' claims/abramson-2023.yaml
python3 - <<'E'
from math import exp,sqrt
for D in(.2,.3):
  l=(sqrt(5)+.12+.11/sqrt(5))*D;print(D,2*sum((-1)**(j-1)*exp(-2*j*j*l*l) for j in range(1,101)))
a,b,c,d=298,146,76,159;n=a+b+c+d
print(n*(a*d-b*c)**2/((a+b)*(c+d)*(a+c)*(b+d)))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/abramson-2023.yaml` with 16 claims, and the quote checker reports 0 problems. The dataset and the results files in the code repository were not opened.

**Text read**
- I read the version of record (PMC10712950), with its Methods and all legends. The equations and the published author response came from eLife's own XML.
- eLife's only supplementary file is a checklist. The "supplementary Methods" the Results mention are, as far as I can tell, the "Additional metrics" part of the Methods.
- The linked code was read at `derdikman/Abramson_code`, commit 943dead.

**Counts**
- **Quotes:** 16 of 16 claims.
- **Statistics:** 7 claims, with 8 entries.
- **Expected values:** 4 claims.
- **Criteria:** 16 of 16 claims.

I recomputed χ² = 75.1 from the paper's own four counts, and it matches.

**Details left open, with the readings named in the criteria**
- **Cell selection:**
  - average peak rate, taken per run or from the tuning curve;
  - what counts as a peak during the treadmill run (three readings);
  - whether two filters found only in the code apply.
- **FIT metric:** whether outlier runs are removed before fitting.
- **Shuffle:** whether sessions or cells are shuffled, and whether significance is one- or two-sided. The paper gives no level, so 0.05 is used.
- **Bin sizes:** the paper does not say which were tested or what "similar" means. I set 50, 200 and 500 ms.
- **Average firing rate:** not defined in the paper. The main measure is the mean over runs, with two variants.
- **ROC optimum:** the paper gives no uncertainty for a threshold of 0. I used ±0.01, the points the code marks.

**Contradictions in the paper, and how I resolved them**
- **CellType:** Equation 3 multiplies by velocity, but only division matches units, and the code divides. Division decides.
- **FIT and p-value labels:** the printed time and distance labels are swapped relative to the paper's own reasoning. The code's assignment decides.
- **FIT threshold:** the paper prints 0.5, while the code's rule amounts to 0.75. The paper's value decides.
- **Firing-rate test:** the printed p-values match a Kolmogorov-Smirnov test on 10 histogram bar heights, as in the code. That test decides, and a test on the cells' own rates must be shown as a variant.
- **Code against text:** the code uses 0.2 s bins (the text says 100 ms), gives silent runs an onset of 0.1 s, and reads the wrong columns for maximum rate. The text's procedure is the main one, with the code as written shown as a variant.

**Missing from the text**
- There was no PDF or figure image, so numbers printed only in figures are not in the file. These are the FIT and p-value counts, the per-animal counts and the shuffle index values. The affected claims are judged on direction and significance.
- The example cells in Figure 2 are not identified by session or number.

## End of run

15 turns, 4 minutes, $1.72 at API prices, result: success.
