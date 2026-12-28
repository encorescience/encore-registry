# abramson-2023 · claims-check · run 52126547710

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -R paper | head -50; wc paper/*.txt; python tools/claims_check.py claims/abramson-2023.yaml paper/*.txt; ls claims | head -30; grep -n -i "reader" docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/abramson-2023.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Abramson, Kraus, White, Hasselmo, Morris & Derdikman (2023), eLife 12:e83930,
2	# "Flexible coding of time or distance in hippocampal cells". Data in DRYAD:ngf1vhhxp.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-27, protocol as stated in docs/protocol.md. The dataset's files were not opened.
5	#
6	# Text read: the version of record, full text from PubMed Central (PMC10712950, JATS flattened),
7	# with its Methods and the legends of the figures and figure supplements. The equations and the
8	# published author response were read in eLife's own XML of version 2. The only supplementary file
9	# eLife lists is an MDAR checklist; the "supplementary Methods" the Results mention are the
10	# "Additional metrics" part of the Methods. No PDF or figure image was available, so numbers
11	# printed only inside figures (the counts by the FIT and p-value metrics, the per-animal counts,
12	# the TDI values) are not given here.
13	#
14	# Code read: https://github.com/derdikman/Abramson_code at commit
15	# 943dead3e093eea9c105ae83cebdd94b9011268c. It holds the MATLAB analysis of one session
16	# (NeuronFiringTimeVsDistance.m), the run over all sessions, the classification
17	# (AnalyzePopulation.m), the chi-square tests, the ROC, the shuffle and the firing-rate scripts,
18	# R scripts for the bar figures, and results files (.mat, .csv). The results files were not opened.
19	#
20	# Data the paper used: recordings of hippocampal (CA1) cells by Kraus et al. (2013), re-analysed.
[... 451 more lines not kept]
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
 "file_path": "paper/10.7554-elife.83930.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir code && cd code && git clone -q --filter=blob:none --no-checkout https://github.com/derdikman/Abramson_code r && cd r && git checkout -q 943dead3e093eea9c105ae83cebdd94b9011268c -- '*.m' '*.R' '*.md' 2>&1; git ls-tree -r -l HEAD | head -80; wc -l *.m; cd  grep -n -A12 "^checks" claims/*.yaml | head -50; grep -n "checks" -A15 tools/claims_check.py | head -60
```

```
100644 blob d224558466c75cc1143929be5d55b46c1d0b68fd    7146	AllDataAnalysis.R
100644 blob 41eb224b6864d6ff756bf74e65963bc5126a1deb    1688	AllFinalResultsOnset+5sec_200mSec_bins.csv
100644 blob 3549f92e4ae531d8fecf44344ed53846074b32f9    4345	AnalyzeAllData.m
100644 blob 1d8ff6498e40dfa6852c3ddf46f5f78c8c1076d2    8669	AnalyzePopulation.m
100644 blob a2734b236c5b88b37e37ca3d7c712bce1c9d9abb    7348	AnalyzeTransitions.m
100644 blob 0e5fb7d48ea61e3fe5659247c9a16bd342b8db94  108088	AnalyzedData_Onset+5sec_100msBins.mat
100644 blob 333cf0c9650a3fa478957db39c6543d717f870ba   65854	AnalyzedData_Onset16sec.mat
100644 blob 98d383ed5201f40c22ddbf39f41636e7e15fb805  106484	AnalyzedData_Peak+5sec_100msBins.mat
100644 blob 3bdd4b9157ecf003cffa0837357db7e4e3f8cecb   64918	AnalyzedData_Peak16sec.mat
100644 blob d7ea455f2958b441e91afca9f94d947ab5a11295    3457	BarFigures.R
100644 blob 2c3a4e14171ead4e48c6740b88b28eac95aac7be    4933	CheckPhasePrecessionPop.m
100644 blob 8b8d852ce7a18e681f276bd64e2c2de6bf1848d7    1510	CompareFiringRatesDistributionsOfTimeVsDistanceCells.m
100644 blob 12699af5b4e6e5f67ac38315ba00f002cf601824    6658	CompareMaxFiringRatesVsVelocityPerCellType.m
100644 blob db331c835cf651ed02e385c4062a3c9980198943    4660	CompareMaxFiringRatesVsVelocityPerTrialType.m
100644 blob 1a1cec3b26e85c031865b083cd2be79d518c8912    2019	GetResultsAndChiSquare.m
100644 blob 7875c974e34ea7abf9e84991edabbcda8391f8d6    1066	LICENSE
100644 blob dac4448feb8bd91f276149f584fce5e5607693a6   54046	NeuronFiringTimeVsDistance.m
100644 blob 845fd45fe7de830fd86fe5e171c653985ebcfd20     142	README.md
100644 blob a34f35b7e66664517d4eaaafd14e9ed38c10cc32    2648	ROC.m
100644 blob 041883e6fab635c16ffcd75d2a33c52bdae9972a    1709	ReadMe.txt
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; cat ReadMe.txt README.md AnalyzePopulation.m RunAllSessionsTimeVsDistance.m ROC.m CompareFiringRatesDistributionsOfTimeVsDistanceCells.m GetResultsAndChiSquare.m
```

```
Exit code 1
# Abramson_code

Code to supplement the submission of Time or distance: predictive coding of Hippocampal cells, by Shai Abramson et al., 2022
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
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; cat AnalyzeAllData.m ShuffleHistogram.m; sed -n 1,330p NeuronFiringTimeVsDistance.m
```

```
% Run all sessions and create 'AnalyzedData.mat' containing all data

function AnalyzeAllData(Filename)
    
    RunAllSessionsTimeVsDistance
    load('Summary.mat');
    clear R;
    Cnt = 0;
    Mx = size(R,2)+2;
    for i=1:size(R1,1)
        if R1(i,1)~=0
            Cnt=Cnt+1;               
            R(Cnt,1)=1;
            R(Cnt,2)=i;
            for j=3:Mx
                R(Cnt,j)=R1(i,j-2);
            end
        end
    end
    for i=1:size(R2,1)
[... 713 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; sed -n 330,800p NeuronFiringTimeVsDistance.m
```

```
AllFiringTimeHR(FiringRunCnt,:) = [tmFiringRatePerTimeHR;zeros(MaxTimeHR-tmRunSizeTimeHR,1)]; % Collect all firing time vectors
        AllFiringDistanceHR(FiringRunCnt,:) = [tmFiringRatePerDistanceHR;zeros(MaxDistanceHR-tmRunSizeDistanceHR,1)]; % Collect all firing distance vectors
        
        % Color the positions of the firings on the TM and after the TM
        if FigureFormat<3
            figure(1);
            ax = subplot(4,3,3);
        end
        if ShowPath == 1
            ptWithinTimeSlot = (pT>=start) & (pT<=stop); % Draw (in Green) the firing positions while on the treadmill
            xs = interp1(pT(ptWithinTimeSlot),pX(ptWithinTimeSlot),ts,'nearest','extrap');
            ys = interp1(pT(ptWithinTimeSlot),pY(ptWithinTimeSlot),ts,'nearest','extrap');
            scatter(xs,ys,'.','green')
            axis([0 1000 0 1000]);
            
            ptWithinTimeSlot = (pT>=stop) & (pT<=stop+ExtraTime); % Draw (in Yellow) the firing positions from treadmill stop until ExtraTime
            xs = interp1(pT(ptWithinTimeSlot),pX(ptWithinTimeSlot),ts,'nearest','extrap');
            ys = interp1(pT(ptWithinTimeSlot),pY(ptWithinTimeSlot),ts,'nearest','extrap');
            scatter(xs,ys,'.','yellow')
            axis([0 1000 0 1000]);
[... 452 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; sed -n 95,156p AnalyzePopulation.m; echo =====; cat RunAllSessionsTimeVsDistance.m; echo ====; sed -n 1,30p ROC.m; echo ====; git show HEAD:ReadMe.txt; echo; grep -n "Spk\|R = \[\|R(\|save(" NeuronFiringTimeVsDistance.m; sed -n 1090,1161p NeuronFiringTimeVsDistance.m
```

```
ByCellType.Total = [sum(ByCellType.Time),sum(ByCellType.Distance)];
ByCellType.Ratio = [ByCellType.Distance(1)/ByCellType.Time(1),ByCellType.Time(2)/ByCellType.Distance(2)];
ByCellType.MajIndex = [(ByCellType.Distance(1)-ByCellType.Time(1))/(ByCellType.Distance(1)+ByCellType.Time(1)),(ByCellType.Distance(2)-ByCellType.Time(2))/(ByCellType.Distance(1)+ByCellType.Time(1))];

if ShowBar % Show the bar plot
    disp('PValue');
    disp(ByPValue);
    disp('Fit');
    disp(ByFit);
    disp('CellType');
    disp(ByCellType);
    
    figure(1);
    subplot(2,2,1);
    bFixedDistance = bar([ByCellType.Distance(1),ByCellType.Time(1);ByFit.Distance(1),ByFit.Time(1);ByPValue.Distance(1),ByPValue.Time(1)]);
    title('Fixed-Distance Sessions');
    xlabel(['CellType      ','           Fit              ','   P-Value']);
    xtips1 = bFixedDistance(1).XEndPoints;
    ytips1 = bFixedDistance(1).YEndPoints;
    labels1 = string(bFixedDistance(1).YData);
[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
try:
    from scipy.stats import chi2_contingency as c, chi2, kstwobign, ks_2samp
except ImportError as e: print(e); raise SystemExit
import numpy as np
t=[[298,146],[76,159]]
print(c(t,correction=False)[:2],c(t,correction=True)[:2])
print(chi2.sf([5.7,2.38,12,12.01],1), 374/679)
for D in (.2,.3):
    n=5; lam=(np.sqrt(n)+.12+.11/np.sqrt(n))*D
    print(D,2*sum((-1)**(j-1)*np.exp(-2*lam*lam*j*j) for j in range(1,101)))
E
grep -n "ready\|kind\|statistics\|data" schemas/claims.schema.json | head -40; sed -n 420,450p claims/adams-2017.yaml | head -5; git status --short
```

```
No module named 'scipy'
3:  "title": "Claims proposed for one target (a dataset and one of its papers)",
16:    "dataset": {
17:      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
26:          "description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.",
31:          "description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.",
36:          "description": "The dataset's DOI, when it has one: an identifier that holds across archives.",
86:          "kind": {
87:            "description": "A finding the paper reports (`finding`, the default), or a check the registry adds that the dataset is the data the paper's outside material describes (`link`: the paper's tables, source data, code or deposits). Links are not findings of the paper and are counted apart from them.",
118:          "statistics": {
138:          "data": {
139:            "description": "What the claim's test uses: the dataset alone (`dataset`, the default); the dataset with names for its own codes taken from elsewhere (`with_labels`), which counts as the dataset; the dataset with other data from elsewhere (`with_inputs`), which is counted apart; or data the paper deposited in another public archive, which the dataset does not hold (`elsewhere`), counted apart from both. Outside sources that a test uses are listed under `inputs` in the attempt.",
141:              "dataset",
148:            "description": "For a claim with data `elsewhere`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.",
152:          "datasets": {
153:            "description": "Only when the paper is tested on more than one dataset: the folder names of those this claim rests on.",
173:                "kind": {
178:                "kind"
192:                "
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; sed -n 1062,1090p NeuronFiringTimeVsDistance.m; echo ====; sed -n 80,96p AnalyzePopulation.m; echo; sed -n 28,36p ROC.m; echo ===; cat BarFigures.R | head -60
python3 - <<'E'
from math import erfc,sqrt,exp
a,b,c,d=298,146,76,159;n=a+b+c+d
den=(a+b)*(c+d)*(a+c)*(b+d)
print("chi2",n*(a*d-b*c)**2/den,"yates",n*(abs(a*d-b*c)-n/2)**2/den)
for x in(5.7,2.38,12):print(x,erfc(sqrt(x/2)))
print((a+c)/n)
for D in(.2,.3):
  for lam in((sqrt(5)+.12+.11/sqrt(5))*D,sqrt(5)*D):print(D,2*sum((-1)**(j-1)*exp(-2*lam*lam*j*j) for j in range(1,101)))
E
```

```
else if PlaceCell  % Place Cell
                            saveas(fig,strcat('MPlace=',filename,'_N',int2str(n),'#2',FigureType));
                        else
                            saveas(fig,strcat('M',filename,'_N',int2str(n),'#2',FigureType));
                        end
                    end
                end
            end
            
        end
    end % Validity condition
    SumAvg=0;
    cnt=0;
    for j=1:size(Spk,2)
        if ~isempty(Spk(n,i).Avg)
            cnt=cnt+1;
            SumAvg = SumAvg + Spk(n,i).Avg;
        end
    end
    MeanFiringRate(n) = SumAvg/cnt;
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 205,265p schemas/claims.schema.json; curl -sL -m 60 "https://cdn.elifesciences.org/articles/83930/elife-83930-v2.xml" -o $TMPDIR/e.xml; ls -l $TMPDIR/e.xml; grep -c . $TMPDIR/e.xml
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -I - <<'E'
import re,html,os
s=open(os.environ['TMPDIR']+'/e.xml' if os.path.exists(os.environ['TMPDIR']+'/e.xml') else '/tmp/claude-1001/e.xml',encoding='utf8').read()
for m in re.finditer(r'<disp-formula.*?</disp-formula>',s,re.S): print(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',m[0]))[:400]);print()
print(re.findall(r'<supplementary-material.*?</supplementary-material>',s,re.S)[:5])
i=s.find('<sub-article'); t=html.unescape(re.sub('<[^>]+>',' ',s[i:])) if i>0 else ''
print(len(t)); print(re.sub(r'[ \n]+',' ',t))
E
```

```
(1) T i = k ∗ 1 V i + q 

 (2) S i = m * V i + n 

 (3) C e l l T y p e V i , S i , T i = ∑ i V i * S i - S ¯ 2 - ∑ i T i - T ¯ 2 ∑ i V i * S i - S ¯ 2 + ∑ i T i - T ¯ 2 

 (4) F i t ( m , k , T ¯ , S ¯ ) = { − 1 0.5 &lt; m T ¯ 1 0.5 &lt; k S ¯ 0 o t h e r w i s e 

 P V a l u e ( V i , S i , T i ) = { − 1 p ( n o l i n e a r r e l a t i o n b e t w e e n t h e d i s t a n c e a n d v e l o c i t y ) &lt; 0.05 1 p ( n o l i n e a r r e l a t i o n b e t w e e n t h e o n s e t t i m e a n d t h e r e c i p r o c a l v e l o c i t y ) &lt; 0.05 0 o t h e r w i s e 

 C e l l T y p e ( V i , S i , T i ) = Σ i V i ∗ ( S i − S ¯ ) 2 − Σ i ( T i − T ¯ ) 2 Σ i V i ∗ ( S i − S ¯ ) 2 + Σ i ( T i − T ¯ ) 2 

 Fit ( m , k , T ¯ , S ¯ ) = { − 1 0.5 &lt; m T ¯ 1 0.5 &lt; k S ¯ 0 otherwise 

 P _ V a l u e ( V i , S i , T i ) = { − 1 p ( no linear relation between distance and velocity ) &lt; 0.05 1 p ( no linear relation between the onset and reciprocal velocity ) &lt; 0.05 0 o t h e r w i s e 

['<supplementary-material id="mdar"><label>MDAR checklist</label><media xlink:href="elife-83930-mdarchecklist1-v2.docx" mimetype="application" mime-subtype="docx"/></supplementary-material>']
22758
 10.7554/eLife.83930.sa0 Editor's evaluation Colgin Laura L Reviewing Editor https://ror.org/00hj54h04 University of Texas at Austin United States The manuscript is a new analysis of previously published data from experiments in which rats ran on a treadmill in either fixed-time or fixed-distance trials. The valuable results provide convincing evidence to demonstrate that time and distance cells are more common in fixed-time and fixed-distance trials, respectively. These findings suggest that the hippocampus flexibly shifts between representing variables depending on their relevance. 10.7554/eLife.83930.sa1 Decision letter Colgin Laura L Reviewing Editor https://ror.org/00hj54h04 University of Texas at Austin United States Our editorial process produces two outputs: i) public reviews designed
[... 1 more lines not kept]
```

**Agent**

The file is mostly accurate. The gaps I can show are in the open readings and in a few places where the paper or its code says more than the criterion does. I'm editing those now.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
p='claims/abramson-2023.yaml'
s=open(p,encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
r('''#     which is what a chi-square of 75.1 gives. Recorded as p < 0.001.
''','''#     which is what a chi-square of 75.1 gives. Recorded as p < 0.001.
#   - The Results (paragraph 6) call 16 s the shortest treadmill run of all sessions; 525 cm, the
#     shortest fixed distance in the code's comment, takes 10.7 to 15 s at 49 to 35 cm/s. See
#     fig3c-shuffle.
''')
r('''    does not mention them. Reproduced when all four''','''    does not mention them.
    The claims below are run under every combination of these readings, and the outcome of each is
    the one they all give. Where they differ, and for the claims of absence, the combination whose
    counts for the two session types come closest to 444 and 235 (the smallest value of the larger
    of the two relative differences) decides, as an assumption. This rule is the registry's, not the
    paper's; it uses only the paper's counts.
    This claim is reproduced when all four''')
r('''  statement: The dependence of cell type on session type also holds when cells are classified by
    the FIT metric, which uses the slopes of the linear fits.
''','''  statement: The majority of distance cells in fixed-distance sessions and of time cells in
    fixed-time sessions, and the dependence of cell type on session type, are maintained when cells
    are classified by the FIT metric, which uses the slopes of the linear fits.
''')
r('''  statement: The dependence of cell type on session type also holds when cells are classified by
    the stricter p-value metric, which uses the significance of the linear relations.
''','''  statement: The majority of distance cells in fixed-distance sessions and of time cells in
    fixed-time sessions, and the dependence of cell type on session type, are maintained when cells
    are classified by the stricter p-value metric, which uses the significance of the linear
    relations.
''')
r('''    the same scale, shown as a variant. (2)''','''    the same scale, shown as a variant. The published author response bears on this without settling
    it. It gives the threshold as 0.5 on the ratio, but also says that FIT classifies only part of
    the cells; the two ratios of a cell add up to about 1, so (a) leaves few cells unclassified and
    (b) leaves more. The share left unclassified is given for both. (2)''')
r('''    (3) A cell that meets both conditions, on which the paper is silent, is counted in both classes,
    as in the code; the number of such cells is given.
''','''    (3) A cell that meets both conditions is counted in both classes, as in the code. Equation 4
    does not say what happens to it, and the author response says the threshold was chosen so that
    the classes do not overlap. The number of such cells is given.
''')
r('''The
    same cells are used. Reproduced''','''Cells
    are selected by the rules of cells-analysed. The code applies them anew to the peak-based
    results, so under reading (3)(a) there the filter on the mean onset becomes one on the mean peak
    time; under (3)(b) the cells are the same as for the onset. Reproduced''')
r('''    selection of cells. For each metric''','''    selection of cells. The Results call 16 s the shortest run of all sessions; a run that is shorter
    is used up to treadmill stop, as in that script, and the number of such runs is given. For each metric''')
r('''    reproduced when both CellType values are but not all six, and not reproduced otherwise.
''','''    reproduced when both CellType values are but not all six, and not reproduced otherwise. The
    outcome is the one all combinations give. Where they differ on (1), (a) is the reading the
    legend supports and decides, as an assumption; the paper does not settle (2).
''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-27
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header. Added a contradiction the list lacked. The Results (paragraph 6) call 16 s the shortest run of all sessions, while the code's comment gives fixed distances from 525 cm, which take 10.7 to 15 s at the paper's speeds.
  - cells-analysed, criterion. It named readings for three open details but not which of them the later claims use. They are now run under every combination, and where outcomes differ the combination closest to the paper's 444 and 235 cells decides, as an assumption. The rule is marked as the registry's.
  - figs1-fit-metric and figs1-pvalue-metric, statement. The Results say the proportions were maintained, and the criterion already required the two majorities, but the statement gave only the dependence. The majorities were added.
  - figs1-fit-metric, criterion. Added what the published author response says of the threshold (0.5 on the ratio, only part of the cells classified, no overlap between classes). The criterion had called the paper silent on overlap. The deciding reading is unchanged.
  - figs1-peak-based, criterion. "The same cells are used" is in neither the paper nor the code. AnalyzePopulation.m applies its filters anew to the peak-based results, so its filter on the mean onset acts on the mean peak time. The criterion now says so.
  - fig3c-shuffle, criterion. Added how runs shorter than 16 s are treated (NeuronFiringTimeVsDistance.m stops at treadmill stop), and how the combinations of readings give one outcome, which was not said.
  - Not settled, fig2-time-and-distance-cells. The paper sets no count for "some cells". Two of each kind is the number of examples in Figure 2, a low bar among 679 cells tested at p < 0.05, so a reproduced outcome is weak evidence.
  - Not settled, figs1-fit-metric. Whether the published FIT counts used a ratio above 0.5 (Equation 4) or above 0.75 (the code). The counts are printed only in the figure, which was not available.
  - Not settled, fig3c-shuffle. The paper gives neither the level of significance nor whether the comparison is one-sided or two-sided.
  - Not settled, cells-analysed. The paper does not mention the code's filters on mean onset (above 1 s) and maximum rate (below 15 Hz), so whether the 679 cells passed them is open. Both readings are run.
'''
open(p,'w',encoding='utf8').write(s)
E
python3 $TMPDIR/ed.py && python tools/claims_check.py claims/abramson-2023.yaml paper/10.7554-elife.83930.txt; grep -n "—\|\brather\b" claims/abramson-2023.yaml; git diff --stat; awk 'length>101 && NR<490' claims/abramson-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/abramson-2023.yaml: 16 claims, 16 quotes, 8 statistical values, 0 problems` (same result before and after my edits).

I checked every claim against the paper text, eLife's XML (equations and author response) and the MATLAB code at the cited commit. I did not open the dataset or the repository's results files.

I recomputed what the paper's own numbers allow:
- The four cell counts give χ² = 75.11 without continuity correction.
- The p-values for χ² of 5.7 and 2.38 agree with the paper.
- The two Kolmogorov-Smirnov p-values (0.975 and 0.675) are what a test on 10 against 10 bar heights gives, as the file says.

All main findings have a claim, and none comes from outside the paper. No expected value, tolerance, statistic, quote or id changed.

**Changes, by claim**
- **Header:** added a contradiction. The paper calls 16 s the shortest run, but the code's 525 cm sessions would last only 10.7 to 15 s.
- **`cells-analysed`:** later claims did not say which selection reading they use. All combinations are now run. Where outcomes differ, the one closest to the paper's 444 and 235 cells decides, as an assumption. This rule is mine and is marked as the registry's, not the paper's.
- **`figs1-fit-metric`, `figs1-pvalue-metric`:** the statements now include the majorities, since the Results say the proportions were maintained.
- **`figs1-fit-metric`:** added what the author response says about the 0.5 threshold and class overlap.
- **`figs1-peak-based`:** replaced "the same cells are used", which has no source. The code applies its filters again to the peak-based results.
- **`fig3c-shuffle`:** added how runs shorter than 16 s are handled, and how the readings combine into one outcome.

**Still open (recorded under `checks`)**
- **`fig2-time-and-distance-cells`:** the paper sets no count for "some cells". Two of each kind is a low bar, so a reproduced outcome is weak evidence.
- **`figs1-fit-metric`:** the published counts may have used a ratio threshold of 0.5 (Equation 4) or 0.75 (code). They are printed only in the figure, which was not available.
- **`fig3c-shuffle`:** the paper gives neither the significance level nor whether the test is one-sided or two-sided.
- **`cells-analysed`:** the paper does not mention the code's filters on onset (above 1 s) and maximum rate (below 15 Hz), so both readings are run.

**Ready:** yes, `ready: true`. Nothing was committed or pushed.

## End of run

15 turns, 2 minutes, $1.30 at API prices, result: success.
