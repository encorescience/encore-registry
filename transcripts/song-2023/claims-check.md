# song-2023 · claims-check · run 53172438308

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*.txt; python tools/claims_check.py claims/song-2023.yaml paper/*.txt; cat claims/song-2023.yaml
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f175ea93-7974-44af-95bf-ff9b3c94ddd8/tool-results/bx4ct63jv.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls paper; wc claims/song-2023.yaml paper/*.txt; python tools/claims_check.py claims/song-2023.yaml paper/*.txt; head -c 28000 claims/song-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +28001 claims/song-2023.yaml | head -c 29000
```

```
90, p = 0.0063, one-sided, ROI: the area in the OP,
    displaying significant decoding results from the preparation data, as shown in Figure 9 )
  statistics:
  - test: GLM with a constant and the absolute performance difference, t-test of the constant, one-sided
    statistic: t = 2.7390
    p: 0.0063
    n: 22 participants
  expected:
  - quantity: t of the constant regressor, occipital pole ROI
    value: 2.7390
    tolerance: 0.27
  depends_on:
  - fig9-preparation-rotation-vs-mirror-op
  criterion: >-
    Per participant, one accuracy-minus-chance value in the ROI from the erasing decoding of
    rotation-vs-mirror-no-whole-brain-result, then the two-regressor model of the same claim (Results,
    paragraph 4), covariate not centred. No code for this step is published. Open are (1) the ROI
    threshold, as Figure 9 shows two, readings (a) OP voxels with pFWE < 0.05, (b) OP voxels with FDR
    < 0.05; (2) the ROI value, readings (a) the mean over the ROI of the normalized and 8 mm smoothed
    map used in the group analyses, (b) the mean of the normalized map before smoothing. Reproduced
[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 paper/*.txt
```

**Agent calls Bash**

```bash
tail -c +29001 paper/*.txt | head -c 30000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "Reader\|claims file\|criterion" docs/protocol.md | head -60; awk '/^#+ .*Reader/{f=1} f' docs/protocol.md | head -c 26000
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f175ea93-7974-44af-95bf-ff9b3c94ddd8/tool-results/bsym1s86z.txt

Preview (first 2KB):
13:- The **reader** reads the paper and writes the claims file: every finding,
15:  it against the paper. Readers never see the dataset's data.
17:  understand the claims, but the claims file binds it: it cannot change a
18:  claim's statement, expected values or criterion. A method detail the file
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
30:write the claims file. The other runs are made with the
43:## Reader
69:### 3. Write the claims file
111:   - `criterion`: how the claim will be judged, for any claim that is not
115:     form the denominator, which subset is meant), list in the criterion the
121:     criterion's method (the selection, the measure, the test, windows,
124:     links, and the criterion says which. Search all of them before
130:     is chosen), the criterion names the readings the paper's text allows,
138:     criterion names the test and threshold the paper used. The claim is
144:   - If a criterion turns out unable to decide (two candidates tied), break
175:A second reader, in a separate run, checks the claims file against the paper:
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 43,196p docs/protocol.md; sed -n 1,80p tools/claims_check.py; grep -rn -A14 "^checks:" claims | head -40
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
[... 254 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57500 paper/*.txt | grep -v "^- \|^\[" | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/YJ-0000/Multi-context_Representation_during_VisuomotorAdaptation code && cd code && git rev-parse HEAD && find . -type f -not -path './.git/*' | grep -v '\.mat$' | head -100
```

```
81be0e3ae13344b284fac5c7fc0de5e78a1069d5
./.gitignore
./InitializeForAnalysis.m
./Code_fMRI_analysis/Step1_Behavior_analysis.m
./Code_fMRI_analysis/Step3_mvpa03_MoveDirection02_Alltasks_normalize.m
./Code_fMRI_analysis/Step3_mvpa07_Commonality06_rotVSmirror03_Regression_conf_abs.m
./Code_fMRI_analysis/Step3_mvpa06_PreparePeriod01_90s_MVPA.m
./Code_fMRI_analysis/Step2_fmri01_CopyFiles.m
./Code_fMRI_analysis/Step3_mvpa04_TaskContext_CV01_90s_MVPA.m
./Code_fMRI_analysis/Step3_mvpa06_PreparePeriod06_rotVSmirror_2ndLevel.m
./Code_fMRI_analysis/Step3_mvpa06_PreparePeriod03_90s_2ndLevel.m
./Code_fMRI_analysis/Step3_mvpa06_PreparePeriod04_rotVSmirror_MVPA.m
./Code_fMRI_analysis/Step3_mvpa05_TaskContext_CV01_rotVSmirror_MVPA.m
./Code_fMRI_analysis/Step3_mvpa04_TaskContext_CV02_90s_normalize.m
./Code_fMRI_analysis/Step3_mvpa07_Commonality01_90s_MVPA_context.m
./Code_fMRI_analysis/Step3_mvpa02_VisualLevel01_AllTask_MVPA.m
./Code_fMRI_analysis/Step3_mvpa08_FourDirection3_Regression.m
./Code_fMRI_analysis/Step2_fmri06_2ndLevelAnalysis_Regression.m
./Code_fMRI_analysis/Step3_mvpa03_MoveDirection01_Alltasks_MVPA.m
./Code_fMRI_analysis/Step3_mvpa04_TaskContext_CV03_90s_2ndLevel.m
[... 58 more lines not kept]
```

**Agent**

The repository also holds participants' `.mat` result files, which I will not open. Next I read the code and the rest of the Discussion.

**Agent calls Bash**

```bash
tail -c +86500 paper/*.txt | grep -v "^- \|^\[" | head -c 18000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code_fMRI_analysis; cat Step1_Behavior_analysis.m | head -c 28000
```

```
%% initialize
clear; clc;

pathCurrent = pwd;
cd ../temp
load('tempFileForAnalysis.mat');

cd(pathBIDS);
cd derivatives
pathDeriv = pwd;

cd(pathDeriv);
cd('rawdata');
pathRaw = pwd;

cd(pathDeriv);
mkdir('behavior');cd('behavior');
pathBehav = pwd;

outlier_idx = 16;
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code_fMRI_analysis; cat Step2_fmri04*.m | head -c 15000; echo =====; grep -v '^\s*$' Step2_fmri05*.m | head -c 6000; echo ====; cat Step2_fmri06*.m | head -c 8000
```

```
%% initialize
clear; clc;

currentPath = pwd;
cd ../temp
load('tempFileForAnalysis.mat');

cd(pathBIDS);
cd derivatives
pathDeriv = pwd;

cd(pathDeriv);
cd('spm-preproc'); % For saving preprocessed file from SPM
pathPrepFile = pwd;
prepSubjFolders = dir('sub*');

cd(pathDeriv);
cd('behavior');
pathBehav = pwd;
load('beh_results.mat');
[... 368 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code_fMRI_analysis; cat Step3_mvpa01*.m | head -c 14000; echo =====; cat Step3_mvpa02_VisualLevel01*.m | head -c 14000
```

```
%% initialize
clear; clc;

currentPath = pwd;
cd ../temp
load('tempFileForAnalysis.mat');

cd(pathBIDS);
cd derivatives
pathDeriv = pwd;

cd(pathDeriv);
cd('spm-preproc'); % For saving preprocessed file from SPM
pathPrepFile = pwd;
prepSubjFolders = dir('sub*');

cd(pathDeriv);
cd('behavior');
pathBehav = pwd;
load('beh_results.mat');
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code_fMRI_analysis; cat Step3_mvpa08_FourDirection1*.m | head -c 9000; echo =====; cat Step3_mvpa08_FourDirection3*.m | head -c 9000; echo ====; cat Step3_mvpa07_Commonality06*.m | head -c 9000
```

```
%% initialize
clear; clc;

currentPath = pwd;
cd ../temp
load('tempFileForAnalysis.mat');

cd(pathBIDS);
cd derivatives
pathDeriv = pwd;

cd(pathDeriv);
cd('spm-preproc'); % For saving preprocessed file from SPM
pathPrepFile = pwd;
prepSubjFolders = dir('sub*');

cd(pathDeriv);
cd('behavior');
pathBehav = pwd;
load('beh_results.mat');
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code_fMRI_analysis; cat Step3_mvpa05_TaskContext_CV01*.m | head -c 11000; echo =====; cat Step3_mvpa05_TaskContext_CV03*.m | head -c 7000; echo; echo =====; cat Step3_mvpa06_PreparePeriod04*.m | head -c 7000
```

```
%% initialize
clear; clc;

currentPath = pwd;
cd ../temp
load('tempFileForAnalysis.mat');

cd(pathBIDS);
cd derivatives
pathDeriv = pwd;

cd(pathDeriv);
cd('spm-preproc'); % For saving preprocessed file from SPM
pathPrepFile = pwd;
prepSubjFolders = dir('sub*');

cd(pathDeriv);
cd('behavior');
pathBehav = pwd;
load('beh_results.mat');
[... 436 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code_fMRI_analysis; cat Step2_fmri02*.m | head -c 9000; echo ====; cat Step2_fmri03*.m | head -c 9000; echo =====; cat Step3_mvpa05_TaskContext_CV02*.m | head -c 5000; grep -v '^\s*$' Step3_mvpa06_PreparePeriod06*.m | head -c 4000
```

```
%% initialize
clear; clc;

currentPath = pwd;
cd ../temp
load('tempFileForAnalysis.mat');

cd(pathBIDS);
cd derivatives
pathDeriv = pwd;

cd(pathDeriv);
cd('spm-preproc'); % For saving preprocessed file from SPM
pathPrepFile = pwd;
subjFolders = dir('sub*');
subjFolderNames = {subjFolders.name};
clear subjFolders

%% preprocess
disp('defaults');
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code_fMRI_analysis; f(){ grep -nE "temp_.*(train|test)[a-z_]*\(|labelvalues =|chunk =|design\.(train|test|set|label) =|labelnames = |for n(rep|reg)|mcov|weights|resFileList\(|mean\(perf|mkdir" "$1" | grep -v "^[0-9]*:%"; }; for x in Step3_mvpa03_MoveDirection01* Step3_mvpa04*CV01* Step3_mvpa04*CV03* Step3_mvpa07_Commonality01* Step3_mvpa07_Commonality03* Step3_mvpa06*01* Step3_mvpa06*03* Step3_mvpa02*03* Step3_mvpa03*03*; do echo "== $x"; f $x; done; echo; echo == Commonality04; f Step3_mvpa07_Commonality04* | head -80
```

```
== Step3_mvpa03_MoveDirection01_Alltasks_MVPA.m
29:mkdir('MVPA_MoveDirection_Alltasks'); cd('MVPA_MoveDirection_Alltasks');
44:    mkdir(results1st_subj(nsub).name); cd(results1st_subj(nsub).name);
93:    labelnames = labelnames_all;
98:    labelvalues = [2,1,3,4,1,2,4,3,4,3,1,2];
139:    % linear svm weights (see Haufe et al, 2015, Neuroimage)
151:    cfg.files.chunk = kron((1:3)',ones(20,1));
158:    temp_train_mat(1:10,1) = 1;
159:    temp_test_mat(51:60,1) = 1;
160:    temp_train_mat(21:30,2) = 1;
161:    temp_test_mat(51:60,2) = 1;
162:    temp_train_mat(51:60,3) = 1;
163:    temp_test_mat(1:10,3) = 1;
164:    temp_train_mat(51:60,4) = 1;
165:    temp_test_mat(21:30,4) = 1;
166:    temp_train_mat(11:20,5) = 1;
167:    temp_test_mat(41:50,5) = 1;
168:    temp_train_mat(31:40,6) = 1;
169:    temp_test_mat(41:50,6) = 1;
170:    temp_train_mat(41:50,7) = 1;
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -rniE "atlas|tfce|fdr|roi|aal" --include=*.m --include=*.md . | grep -viE "cfg|% " | head; grep -nE "SetMouse|xCenter|yCenter|RectCenter|screenXpixels|thePoints|dotSize|[^a-z]16[^0-9]|Resolution|OpenWindow|500|375" Code_ExperimentMVPA/MVPA_MotorRep_ver1.m | head -50; cat README.md | head -40
python3 -I -c "
from scipy import stats
for t in(2.7390,3.9781):
  for d in(19,20,21): print(t,d,stats.t.sf(t,d))"
cd - >/dev/null; python3 - <<'E'
import json,glob
d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d['properties'].get('checks'),indent=1));print(json.dumps(d.get('$defs',{}).get('check','')))
E
```

```
21:Screen('Resolution', whichScreen, 800,600); % for resoultion
24:[theWindow,theRect] = PsychImaging('OpenWindow', whichScreen, 0);
87:dotSize = 12;                   % 포인터 사이즈
88:width = 16;                     % 기본 네모 사이즈
239:thePointsAll = cell(numSessions, length(taskOrder{1}));
303:            SetMouse(spoint(1),spoint(2),whichScreen);
307:            Screen('DrawDots', theWindow, [theX theY], dotSize, [255 0 0],[0,0],1);
316:            thePoints=[theX theY];
353:                    Screen('DrawDots', theWindow, newCoord', dotSize, [255 0 0],[0,0],1);
355:                    thePoints = [thePoints ; newCoord(1) newCoord(2)]; %#ok<AGROW>
375:        thePointsAll{nses,ntrial} = thePoints;
430:    eval(['save ',resultFileName, ' startTimeScanning timeStartRun timeEndRun timeReadyPresent timeTrialStart durationTrial checkstateTrial taskOrder sessionIdx* sessionTypes thePointsAll theTimesAll theChecksAll rotLineDegrees pointsDirection']);
# 2023_MotorRep_duringAdaptationTraceback (most recent call last):
  File "<string>", line 2, in <module>
    from scipy import stats
ModuleNotFoundError: No module named 'scipy'
{
 "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
 "type": "array",
 "items": {
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import math,sys
def sf(t,d,n=200000,U=200):
    c=math.gamma((d+1)/2)/math.sqrt(d*math.pi)/math.gamma(d/2);h=(U-t)/n
    f=lambda x:c*(1+x*x/d)**(-(d+1)/2)
    return h*(f(t)/2+f(U)/2+sum(f(t+i*h) for i in range(1,n)))
for t in(2.7390,3.9781): print(t,[round(sf(t,d),5) for d in(19,20,21)])
p='claims/song-2023.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""#      cursor starts. Main result: any""","""#      cursor starts, (400, 300) on day 2 and (500, 375) on day 1, although the Methods give 800 x 600
#      pixels for both days; the day 1 values matter only to fig4b. Main result: any""")
r("""#      Freedman-Lane, (b) Draper-Stoneman (permute the tested regressor only). The random seed is open
#      and is a standard choice.
""","""#      Freedman-Lane, (b) Draper-Stoneman (permute the tested regressor only). Where the constant is
#      tested (one-sample tests, and the constant beside a covariate) reordering participants cannot
#      change it, so the permutations are sign flips, of the maps in a one-sample test and, with a
#      covariate, of the residuals of the model without the constant (the Freedman-Lane form, the only
#      reading there). The random seed is open and is a standard choice.
""")
r("""pole, temporal pole); (b) AAL. Presence""","""pole, temporal pole); (b) AAL, only for regions it has: it has no occipital pole, lateral occipital
#      cortex or frontal pole, so (a) serves for those under both readings. Presence""")
r("""no side. Region definitions under (a): OP""","""no side. The paper does not define its region names by atlas labels; the definitions that follow
#      are this file's, under (a): OP""")
r("""gyrus; IFG inferior frontal gyrus; MTG middle temporal gyrus; temporal area superior, middle or
#      inferior temporal gyrus (the labels of Figure 7); TP""","""gyrus; IFG inferior frontal gyrus; MTG middle temporal gyrus; temporal area superior, middle or
#      inferior temporal gyrus (Figure 7 labels the superior and inferior, Figure 10 the middle); TP""")
r("""gyrus, as Figure 5 pools the motor areas, (2) lateral area 6 of the Juelich atlas.
""","""gyrus, as Figure 5 pools the motor areas, (2) lateral area 6 of the Juelich atlas. Figures 7 and
#      10 label it PMv, ventral premotor area; where in PM the significant voxels lie is reported.
""")
r("""    S1, M1, PM, SMA, PPA, ACC, OP), judged by the counting rule of the header. The share of its
    significant voxels that are also significant during erasing is reported.
""","""    S1, M1, PM, SMA, PPA, ACC, OP), judged by the counting rule of the header. "Largely coincided" has
    no measure in the paper. Readings (a) the share of the significant preparation voxels that are also
    significant during erasing (+90 context, the one Figure 5A shows), (b) the share of the listed
    regions found in preparation that are also found during erasing. It holds when the share is above
    one half (cut-off set here). Reproduced when all regions are found and it holds, partially
    reproduced when at least half are found and it holds, or all are found and it does not, not
    reproduced otherwise.
""")
i=s.index("- id: fig5b-preparation-activation"); j=s.index("  criterion:",i)
s=s[:j]+"  depends_on:\n  - fig5a-erasing-activation\n"+s[j:]
r("""    holds for OP and at least one of the three, or for all three and not OP.
""","""    holds for OP and at least one of the three, or for all three and not OP. The Discussion (The
    indication of interplay, paragraph 5) goes further and says BG, cerebellum and DLPFC were not
    activated in preparation; whether each is found (R) there is reported and not judged.
""")
r("""    one-sided (Methods, decoding analysis 3; Step3_mvpa05_TaskContext_CV03). Reproduced""","""    one-sided (Methods, decoding analysis 3; Step3_mvpa05_TaskContext_CV03), with the sign flips of T.
    Reproduced""")
r("""    covariate are reported. The covariate readings of T apply.
- id: fig9-preparation-rotation-vs-mirror-op""","""    covariate are reported.
- id: fig9-preparation-rotation-vs-mirror-op""")
r("""    paragraph 4), covariate not centred. No code""","""    paragraph 4), covariate not centred. The p is the parametric one with 20 degrees of freedom, which
    gives the paper's p from its t. No code""")
r("""    fig6-visual-direction-occipital
  statement""" if 0 else """    Results, Decoding results for visual, movement, and task-context representations, paragraph 1;
    Figure 6
""","""    Results, Decoding results for visual, movement, and task-context representations, paragraph 1;
    Figure 6; Discussion, The indication of interplay, paragraph 2 (names OP and LOC)
""")
r("""    also significant in Figure 6 or 7; (b) regions,""","""    also significant in Figure 6 or 7, with the FDR < 0.05 voxels that Figure 9 also shows added as a
    variant; (b) regions,""")
r("""- id: four-direction-decoding-not-correlated-rotation
""","""- id: rotation-decoding-regions-mostly-correlated
  statement: >-
    Most of the areas that distinguished the two rotation contexts also showed a negative correlation
    between mean rotation performance and the accuracy of decoding the two contexts.
  source: >-
    Discussion, Differentiating rotation from mirror structure and distinguishing rotations angles,
    paragraph 3; Figures 8 and 10A
  quote: >-
    most of these areas also display negative correlations between the mean performance of rotation
    contexts and the decoding accuracy of the two rotation contexts
  depends_on:
  - fig8-rotation-contexts-decoded
  - fig10a-rotation-performance-negative-correlation
  criterion: >-
    The paper compares the two figures and reports no measure. Both maps at pFWE < 0.05. Readings (a)
    regions, the share of the eleven regions of fig8-rotation-contexts-decoded found (R) in the decoding
    map that are also found in the negative-correlation map; (b) voxels, the share of the significant
    decoding voxels that are also significant in the negative-correlation map. Best supported is (a), as
    the sentence counts areas. Reproduced when the share is above one half, the plain meaning of "most",
    not reproduced otherwise. If the decoding map has no significant voxel, the claim is not reproduced.
- id: four-direction-decoding-not-correlated-rotation
""")
s=s.rstrip("\n")+"""
checks:
- date: 2027-01-01
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header O. Added the screen centres the code uses, (400, 300) on day 2 and (500, 375) on day 1, because the second does not fit the 800 x 600 pixels the Methods give for both days.
  - Header T, and rotation-vs-mirror-no-whole-brain-result, criterion. The two covariate readings were applied to a test of the constant, which reordering participants cannot change. Sign flips are now named for every test of a constant, and the two readings are kept for the regressions on performance.
  - Header R. AAL has no occipital pole, lateral occipital cortex or frontal pole, so that reading could not be run for them. The Harvard-Oxford labels now serve for those regions under both readings.
  - Header R. Said that the mapping of region names to atlas labels is this file's, since the paper defines none.
  - Header R. Figure 7 labels only the superior and inferior temporal gyri, not the middle one as the file implied. Corrected. Added that Figures 7 and 10 label the premotor area PMv.
  - fig5b-preparation-activation, criterion and depends_on. The statement says activation largely coincided with erasing, but the criterion did not judge it. Added two readings and a cut-off marked as set here, and the dependence on fig5a-erasing-activation.
  - fig5b-preparation-versus-erasing, criterion. Added the stronger wording of the Discussion (no activation of BG, cerebellum and DLPFC in preparation), reported and not judged.
  - fig6-visual-direction-occipital, source. Added the Discussion paragraph, as the quoted sentence says only "occipital area" and the statement names OP and LOC.
  - roi-op-rotation-vs-mirror-erasing, criterion. Added the 20 degrees of freedom (22 participants, two regressors), which give the printed p from the printed t here and in the cerebellum claim.
  - context-regions-overlap-visual-movement, criterion. Added the FDR voxels of Figure 9 as a variant, because the paper's sentence refers to the whole figure.
  - rotation-decoding-regions-mostly-correlated. New claim. The Discussion states this finding and the file had only its exception, the posterior parietal area.
  - Not settled. The TFCE program and parameters, the FDR method, the atlas, the rule for calling a region found and the ROI extraction are in neither the paper nor its code. They stay open, with readings or standard choices named.
  - Not settled. The cut-offs marked "set here" for lists of regions, overlap and trajectories are not the paper's, which gives none.
  - Not settled. The figures were not available, only their legends, so region labels could not be checked against the maps.
  - Not settled, fig10b-mirror-performance-negative-correlation. The Discussion also names the cerebellum among the areas of this correlation, and the Results list does not. The claim follows the Results.
"""
open(p,'w').write(s)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/song-2023.yaml paper/*.txt; git status --short | head; git diff --stat; grep -niE "rather|—" claims/song-2023.yaml; awk 'length>112 && !/^  - /' claims/song-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

Two slips of mine to fix: the Discussion passage is in paragraph 6, not 5, and Figure 8 also labels MTG. I will also rewrap the long comment lines.

**Agent calls Bash**

```bash
python3 - <<'E'
import re,textwrap
p='claims/song-2023.yaml'; s=open(p).read()
for a,b in [("indication of interplay, paragraph 5)","indication of interplay, paragraph 6)"),("superior and inferior, Figure 10 the middle)","superior and inferior, Figures 8 and 10 the middle)")]:
    assert s.count(a)==1; s=s.replace(a,b)
L=s.split("\n")
def wrap(start):
    i=next(k for k,l in enumerate(L) if l.startswith(start)); j=i+1
    while L[j].startswith("#      ") : j+=1
    t=" ".join(l[1:].strip() for l in L[i:j])
    L[i:j]=textwrap.wrap(t,100,initial_indent="#   ",subsequent_indent="#      ",break_on_hyphens=False,break_long_words=False)
wrap("#   O. "); wrap("#   R. ")
open(p,'w').write("\n".join(L))
E
python tools/claims_check.py claims/song-2023.yaml paper/*.txt; git diff claims/song-2023.yaml | head -150
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/song-2023.yaml: 30 claims, 30 quotes, 21 statistical values, 0 problems`. There were 29 claims before the check.

**Ready:** yes. I recorded `ready: true` in the `checks` entry.

I checked every claim against the paper text and the criteria against the authors' code at the cited commit. I did not open the participants' `.mat` files in that repository. No quote, p-value or expected value needed changing.

**Changes, by claim**
- **Header O (outlier trials):** added the screen centres the code uses. The day 1 centre does not fit the 800 x 600 pixels in the Methods.
- **Header T and `rotation-vs-mirror-no-whole-brain-result`:** the permutation readings were applied to a test of the constant, which reordering participants cannot change. Sign flips are now named for those tests.
- **Header R (regions):**
  - The AAL reading could not be run for occipital pole, lateral occipital cortex or frontal pole, so Harvard-Oxford now serves for those.
  - The region-to-atlas mapping is now marked as this file's own.
  - The temporal labels are now credited to the right figures, and the PMv label is noted.
- **`fig5b-preparation-activation`:** the criterion did not judge "largely coincided". It now does, with two readings and a cut-off marked as set here, and it depends on `fig5a-erasing-activation`.
- **`fig5b-preparation-versus-erasing`:** the Discussion's stronger wording is added, reported but not judged.
- **`fig6-visual-direction-occipital`:** the source now includes the Discussion paragraph that names both occipital regions.
- **`roi-op-rotation-vs-mirror-erasing`:** added 20 degrees of freedom. I confirmed this gives the printed p from the printed t, here and for the cerebellum.
- **`context-regions-overlap-visual-movement`:** the FDR voxels of Figure 9 are added as a variant.
- **`rotation-decoding-regions-mostly-correlated` (new):** the Discussion says most areas that distinguish the two rotations also show the negative correlation. The file had only the exception.

**Still open**
- Neither the paper nor the code gives the TFCE program and parameters, the FDR method, the atlas, the rule for calling a region "found", or the ROI extraction. The file names readings or standard choices for each.
- The cut-offs marked "set here" are the file's, because the paper gives none.
- The figure images were not available, so region labels were checked only against the legends.
- For Figure 10B, the Discussion also names the cerebellum, but the Results list does not. The claim follows the Results.

## End of run

23 turns, 2 minutes, $1.58 at API prices, result: success.
