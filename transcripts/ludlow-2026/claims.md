# ludlow-2026 · claims · run 48150738872

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper claims tools; cat claims/fouke-2025.yaml
```

```
<persisted-output>
Output too large (73.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/405a8902-bb8e-49d2-b694-6d851a6928e8/tool-results/becsl28i3.txt

Preview (first 2KB):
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
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper claims tools
```

```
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
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 435 more lines not kept]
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
cat claims/fouke-2025.yaml; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.112125.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.112125.txt",
 "offset": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; grep -n "open\|readings\|code:" claims/*.yaml | grep -i "^claims/[a-z-]*.yaml:[0-9]*:code" | head; grep -l "^code:" claims/*.yaml | head -3
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/itaicohengroup/Fly-Hull-Reconstruction fhr 2>&1 | tail -2; cd fhr && git log -1 --format='%H %ci' && find . -type f -not -path './.git/*' | head -100 && find . -type f -not -path './.git/*' | wc -l
```

```
a201b11eff90a6f9eacfeb1241e4d769c2489472 2024-08-12 16:42:54 -0400
./util/mySplineSmooth.m
./util/trimDataStruct.m
./util/moveToFalseTrig.m
./util/Ellipse_plot.m
./util/myGetContourLines.m
./util/myFTest.m
./util/catstruct.m
./util/RotatePoint2.m
./util/myPlotVector.m
./util/MinVolEllipse.m
./util/last.m
./util/loadPertDataStruct.m
./util/idx_by_thresh.m
./util/reNumberMovieFiles.m
./util/initExprFolder.m
./util/mergeMovieFolders.m
./util/varySpline.m
./util/imshow3D.m
./util/reNumberExperiment.m
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fhr && find . -type f -not -path './.git/*' | sed -n 100,300p | grep -v "^./util" ; cat README* 2>/dev/null | head -50; grep -ril "roll" --include=*.m . | head -40
```

```
./simulation/optim_attempt/simulatePitch_optim_debug.m
./simulation/plotFakeWingKinTest.m
./cine file handling/findWingsOnly.m
./cine file handling/cine2sparse/_README.txt
./cine file handling/cine2sparse/+CineToSparseFormat/_old/Cine2SparseSam_old.m
./cine file handling/cine2sparse/+CineToSparseFormat/MakeSparseMovieOmri.m
./cine file handling/cine2sparse/+CineToSparseFormat/compressAllMoviesInFolder.m
./cine file handling/cine2sparse/+CineToSparseFormat/classes/sparseMovieClass.m
./cine file handling/cine2sparse/+CineToSparseFormat/SparseVersionUpdater.m
./cine file handling/cine2sparse/+CineToSparseFormat/remove_background.m
./cine file handling/cine2sparse/+CineToSparseFormat/bin4overlap.m
./cine file handling/cine2sparse/+CineToSparseFormat/sparse_movie_loader.m
./cine file handling/cine2sparse/+CineToSparseFormat/arangeExpInfolders.m
./cine file handling/cine2sparse/+CineToSparseFormat/Cine2SparseLS.mlx
./cine file handling/cine2sparse/+CineToSparseFormat/arange_sparseWithRightTime.m
./cine file handling/cine2sparse/+CineToSparseFormat/make_sparse_movie.m
./cine file handling/cine2sparse/+CineToSparseFormat/ImfromSp.m
./cine file handling/cine2sparse/+CineToSparseFormat/Cine2SparseSam.m
./cine file handling/cine2sparse/+CineToSparseFormat/find_bg.m
./cine file handling/cine2sparse/+CineToSparseFormat/Cine2Sparse.m
[... 233 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fhr && cat util/myKruskalWallis.m util/myPairwiseRankSum.m; cat aerodynamics/defineQuasiSteadyParams.m | head -80
```

```
cd('G:\Janelia Flies\kir2.1 flies round 2\Analysis\Pitch Controller Analysis')
load controllerAnalysisStruct_LM

%find indices for relevant things to plot
MB204B_w1118_Ind = find([controllerAnalysisStruct(:).flyType] == 2 & ...
    ([controllerAnalysisStruct(:).ExprNum] == 2 | ...
    [controllerAnalysisStruct(:).ExprNum] == 7)) ;

MB204B_kir_Ind = find([controllerAnalysisStruct(:).flyType] == 1 & ...
    ([controllerAnalysisStruct(:).ExprNum] == 1 | ...
    [controllerAnalysisStruct(:).ExprNum] == 8)) ;

EmptyVector_Ind = find([controllerAnalysisStruct(:).flyType] == 2 & ...
    ([controllerAnalysisStruct(:).ExprNum] == 6 | ...
    [controllerAnalysisStruct(:).ExprNum] == 14 | [controllerAnalysisStruct(:).ExprNum] == 15 )) ;

w1118_Ind = find([controllerAnalysisStruct(:).flyType] == 2 & ...
    [controllerAnalysisStruct(:).ExprNum] == 5) ;

flyLine = cell(length(controllerAnalysisStruct),1) ; 
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fhr && grep -rn -i "bonferroni\|multcompare\|kruskal" --include=*.m . | grep -v "^./util/my" | head -20; grep -rln -i "roll" "controller fitting" ; sed -n 1,60p "controller fitting/setControllerFitParams.m"
```

```
controller fitting/calcSteadyPhiFront.m
controller fitting/plotControllerFit.m
controller fitting/fitController_dt.m
controller fitting/fitControllerGains.m
controller fitting/getControllerKinData.m
controller fitting/makeControllerAnalysisLog.m
controller fitting/setControllerFitParams.m
controller fitting/plotPitchControllerSummary.m
% -------------------------------------------------------------------------
% function to load default parameters for controller fitting
% -------------------------------------------------------------------------
function fit_params = setControllerFitParams(pulseTiming)
% -----------------------------
%% magnetic pulse duration
% note that this can be modified as an input, in case folks change this
if ~exist('pulseTiming','var') || isempty(pulseTiming)
    pulseTiming = [0.0, 0.007] ; % in seconds
end
% -----------------------------
%% delta t spacing
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fhr && sed -n 60,140p "controller fitting/setControllerFitParams.m"; grep -rn -i "phiAmp\|strokeAmp\|stroke_amp\|phi_amp" --include=*.m . | head -15
```

```
% rollFitRangeMS = [pulseStartMS - 10, pulseStartMS + 35] ; % +40
% yawFitRangeMS = [pulseStartMS - 10, pulseStartMS + 50]  ;

% NB: for some experiments with longer perturbations, will need wider fit
% windows


if pulseStartMS > 0
    pitchFitRangeMS = [pulseStartMS - 10, 50] ; % +45
    rollFitRangeMS = [pulseStartMS - 10, 50] ; % +45
    yawFitRangeMS = [pulseStartMS - 10, 50]  ;
else
    pitchFitRangeMS = [pulseStartMS - 10, pulseStartMS + 50] ; % +45
    rollFitRangeMS = [pulseStartMS - 10, pulseStartMS + 50] ; % +45
    yawFitRangeMS = [pulseStartMS - 10, pulseStartMS + 55]  ;
end

%{

if pulseDurMS < 10
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fhr && grep -n -i "amp\|roll\|rho" "controller fitting/getControllerKinData.m" | head -40; grep -n -i "Kp\|K_p\|lsqnonlin\|levenberg\|rho" "controller fitting/fitController_dt.m" | head -30
```

```
2:% function to fetch relevant data for PI controller fitting of general DOF
6:    backFlipTimes, steady_t] = getControllerKinData(data, pertType, ...
25:angle_constant_struct.Roll = RHO ; 
160:    case 'Roll'
162:        %% ROLL
169:        % calculate stroke amp using smoothed angles (right wing)
175:        phiR_amp = abs(diff(rmat(:,2))) ;
176:        phir_amp_t = rmat(1:end-1,1) + diff(rmat(:,1))/2 ;
179:        % calculate stroke amp using smoothed angles (left wing)
185:        phiL_amp = abs(diff(lmat(:,2))) ;
186:        phil_amp_t = lmat(1:end-1,1) + diff(lmat(:,1))/2 ;
190:        [phir_amp_t, phil_amp_t, R_idx, L_idx] = ...
191:            alignFlipTimes(phir_amp_t, phil_amp_t) ;
192:        phiR_amp = phiR_amp(R_idx) ;
193:        phiL_amp = phiL_amp(L_idx) ;
195:        % average times and get amp difference
196:        wingAngleValsR = phiR_amp ; 
197:        wingAngleValsL = phiL_amp ; 
198:        wingAngleVals = phiR_amp - phiL_amp ;
199:        wingAngleTimes = (phil_amp_t + phir_amp_t)./2 ;
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
head -40 claims/carrier-2026.yaml; grep -n "open\|reading" claims/carrier-2026.yaml | head -10; python3 -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d['properties'],indent=0)[:1500]);print(list(d.get('\$defs',d.get('definitions',{})).keys()))"
```

```
# Claims for Carrier, Romano, Scaria, Palmer, O'Leary, Marder & Powell (2026), "The combined
# effects of temperature and salinity on the stomatogastric nervous system of two species of
# decapod crustacea", J Neurophysiol 135: 797-814, doi:10.1152/jn.00294.2025, tested on
# Zenodo:17624449 (Part I, folder zenodo-17624449) and Zenodo:17794764 (Part II, folder
# zenodo-17794764).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-25,
# protocol as stated in docs/protocol.md (version pilot-19, Reader).
#
# Text read. The version of record (J Neurophysiol PDF, CC-BY 4.0), full text in
# paper/10.1152-jn.00294.2025.txt: main text, Methods, figure legends 1 to 9, Table 1, Data
# availability. The paper has no supplement and cites none. The PDF could not be rendered in this
# run, so the bar heights of Figures 1E, 4E and 9 (percentages) were not read; only the numbers
# the text states are used.
#
# Code read. None. The paper links no code repository; Data availability says "All data and
# custom analysis scripts" are in the two Zenodo records. The archives' file lists show no
# separate script files, so any scripts sit inside the data archives, which a reader does not
# open. Burst detection, frequency and phase were computed with "custom Spike2 (CED) or MATLAB
# (MathWorks) scripts" (Methods, Data Analysis and Statistics); regressions and two-sample tests
# in GraphPad Prism; mixed-effects models of frequency in R (lme4, lmerTest); in vivo spectrograms
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('schemas/claims.schema.json'))
c=d['properties']['claims']['items']['properties']
for k,v in c.items(): print(k, '|', str(v.get('enum',''))[:200], '|', v.get('description','')[:150])
print(d['\$defs']['statistic']['properties'].keys()); print(d['\$defs']['expected'].get('properties',{}).keys()); print(d.get('required'))"; cat papers/datasets/ludlow-2026.yaml
```

```
id |  | Stable within the file, e.g. fig2b.
statement |  | The finding in one or two sentences, in words. Not a copy of the figure.
source |  | Where the paper shows it, precise enough to find without searching: a figure panel, e.g. 'Figure 2B', or a section and paragraph, e.g. 'Results, Place
kind | ['finding', 'link'] | A finding the paper reports (`finding`, the default), or a check the registry adds that the dataset is the data the paper's outside material describes
quote |  | The sentence of the paper that states the finding, word for word, from the place `source` names, so a reader can check the statement against the paper
inferred |  | For a finding with no quote: why the statement is the author's reading and not a sentence of the paper, e.g. 'Numbers from Supplementary Table 1; no s
expected |  | The reported numbers the claim rests on, each with a tolerance: one, or a list.
statistics |  | The statistical support the paper reports for the finding: one entry per test or interval, as the paper gives it. A record of the paper, not a target 
criterion |  | For a claim without a number, how it will be judged. Written before the analysis is run.
depends_on |  | Ids of claims in this file whose result this one uses.
data | ['dataset', 'with_labels', 'with_inputs', 'elsewhere'] | What the claim's test uses: the dataset alone (`dataset`, the default); the dataset with names for its own codes taken from elsewhere (`with_labels`),
where |  | For a claim with data `elsewhere`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.
datasets |  | Only when the paper is tested on more than one dataset: the folder names of those this claim rests on.
dict_keys(['about', 'test', 'statistic', 'p', 'p_relation', 'corrected', 'ci', 'n'])
dict_keys(['quantity', 'value', 'tolerance', 'unit'])
['schema_version', 'paper', 'claims']
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.755
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/001851/ | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['draft_version']['name'])"; curl -s https://api.dandiarchive.org/api/dandisets/001851/versions/draft/info/ | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['metadata'].get('description'))"
```

Result: the fetched text is not kept.

**Agent**

I have the paper and the code I need. The dataset is described only as "Behavioral data presented in the paper". Next I'm confirming the controller model form in the code before writing.

**Agent calls Bash**

```bash
cd $TMPDIR/fhr && sed -n 60,100p "controller fitting/fitController_dt.m"; sed -n 160,235p "controller fitting/fitController_dt.m"; grep -n "function\|K_i\|K_p\|deltaT" simulation/myControllerDelay.m "controller fitting/fitControllerGains.m" | head -30
```

```
% ------------------------------------------------------------------------
%% load fly data
%full data structure
[data, dataPath, pertTypeNum, ExprNum] = ...
    loadPertDataStruct(rootPath, MovNum) ;

% if we can't find data, exit
if isempty(data)
   controller_fit_struct = [] ; 
   h = [] ; 
   return  
end

% get pert type guess from data path
if abs(pertTypeNum) == 1
    pertTypeFromPath = 'Pitch' ;
elseif  abs(pertTypeNum) == 2
    pertTypeFromPath = 'Roll' ;
    % typically need to smooth phiAmpDiff
    smoothFlag = true ;
[... 116 more lines not kept]
```

**Agent**

Next I'm checking the code's lift/drag coefficients and centre-of-pressure torque, because the text lost Table 2.

**Agent calls Bash**

```bash
cd $TMPDIR/fhr && grep -v "^\s*%" aerodynamics/getForceCoeffs.m | head -40; grep -n "0\.7\|span\|r_hinge" aerodynamics/quasiSteadyTorque.m | head; sed -n 80,140p aerodynamics/defineQuasiSteadyParams.m | grep -v "^\s*$"
```

```
function [C_L, C_D] = getForceCoeffs(alpha, params)
if exist('params','var') && ~isempty(params)
    C_L_max = params.C_L_max ;
    C_D_0 = params.C_D_0 ;
    C_D_max = params.C_D_max ;
else
    C_L_max = 1.8 ;
    C_D_0 = 0.4 ;
    C_D_max = 3.4 ;
end

C_L = C_L_max.*sin(2*alpha) ; % lift coeff
C_D = ((C_D_max + C_D_0)/2)*(1 - cos(2*alpha)) ; % drag coeff

end
25:span = params.span ; 
33:spanHat = qs_force_struct.spanHat ; % span direction
35:N_frames = size(spanHat, 1) ; 
40:CoP = (0.7*span).*spanHat ; % 70 percent along span of wing, as per Dickinson
70:   norm_factor = g*body_mass*span ;
[... 53 more lines not kept]
```

**Agent**

Now writing the claims file.

**Agent calls Write**

```json
{
 "file_path": "claims/ludlow-2026.yaml",
 "content": "# Claims for Ludlow, Dhawan, Whitehead, Teoh, Ehrhardt, Cowan, Dickerson & Cohen (2026), \"A\n# multi-muscular, redundant strategy for free-flight roll stability\", eLife, doi:10.7554/elife.112125,\n# tested on DANDI:001851.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# protocol as stated in docs/protocol.md (version pilot-20, Reader).\n#\n# Text read. The eLife reviewed preprint, version 1 (eLife API, HTML flattened), in\n# paper/10.7554-elife.112125.txt: eLife assessment and public reviews, main text, Methods and\n# Materials, the legends of Figures 1 to 6 and of every figure supplement (Figure 1 supplements 1\n# and 2, Figure 2 supplement 1, Figure 3 supplements 1 and 2, Figure 4 supplements 1 to 4), Data\n# availability. There is no separate supplementary text. No PDF was supplied, so no figure could be\n# read. What the extraction lost: the contents of Table 1 (fly stocks) and Table 2 (simulation\n# constants), every equation (the PI controller, the quasi-steady force, lift and drag coefficients\n# and torque), and all values printed only in figures (p-values, medians, the order of groups in\n# Figures 1N-Q, 2J-K and their supplements). The text states no p-value. No claim here needs a\n# number the text lacks except where noted; the quasi-steady claims take their constants from the\n# code (below) because Table 2 was not read.\n#\n# Code read. https://github.com/itaicohengroup/Fly-Hull-Reconstruction, commit a201b11 (12 August\n# 2024), the repository the Data availability statement links. It is the lab's general MATLAB\n# toolkit (hull reconstruction, kinematics, controller fitting, quasi-steady aerodynamics, pitch\n# simulation); it predates this paper and holds no script for its figures. What it settles.\n# - Roll PI controller (controller fitting/getControllerKinData.m, fitControllerGains.m,\n#   fitController_dt.m, setControllerFitParams.m). Per wing, the stroke amplitude is the absolute\n#   difference of the smoothed stroke angle between successive wing flips (one value per half\n#   stroke); the input is phiR_amp minus phiL_amp at times aligned across wings. The model is\n#   dPhi_LR(t) = K_i (rho(t - dT) - rho_init) + K_p rho_dot(t - dT), with rho the body roll angle. dT\n#   is searched on linspace(2 ms, 13 ms, 100); at each dT the gains are fit by nonlinear least\n#   squares (initial guesses K_i 0.7, K_p 0.006 s); the chosen dT is the local minimum of the\n#   residual norm (the one nearest 4.6 ms when there are several, the global minimum when there is\n#   none). The fit window is from 10 ms before the magnetic pulse to t = 50 ms. Uncertainty from the\n#   Jacobian, as the Methods say.\n# - Quasi-steady model (aerodynamics/defineQuasiSteadyParams.m, getForceCoeffs.m,\n#   quasiSteadyTorque.m). Air density 1.2041 kg/m3; wing span 2.125 mm; chord 0.7 mm; mean chord\n#   chord/1.2681; second moment of area r22 = 0.313; CoM to hinge 0.219 mm along the long body axis;\n#   stroke plane at 45 degrees to the body; C_L = 1.8 sin(2 alpha); C_D = (3.4 + 0.4)/2 (1 - cos(2\n#   alpha)); centre of pressure at 70% of span. The Methods say the wing area is the area of an\n#   ellipse; the code computes it as 2.023e-6 + span x 1.748e-3 m2 (Fry et al. 2005) with the\n#   ellipse line commented out. The Methods come first (ellipse, pi x span/2 x chord/2); the code's\n#   area is a variant. Whether these defaults equal Table 2 cannot be checked, as Table 2 was not\n#   read.\n# - Statistics. util/myKruskalWallis.m and util/myPairwiseRankSum.m are scripts from the earlier\n#   Kir2.1 study (Whitehead et al. 2022); they run an omnibus kruskalwallis over genotypes and\n#   pairwise ranksum tests. They show how the lab has applied the test, not how this paper did.\n#\n# The dataset. DANDI:001851, \"A multi-muscular, redundant strategy for free-flight roll stability\n# behavioral data archive\", described as the behavioral data presented in the paper. The paper\n# (Data availability) says all behavioral data collected for this manuscript are deposited there.\n# The b1 and b2 data (Kir2.1 inhibition with roll perturbations, CsChrimson activation) are reused\n# from Whitehead et al. (2022) and were not collected for this paper; the paper gives no archive for\n# them. Whether the dandiset holds them is the author's to find. The connectome analysis (Figure 5)\n# uses the BANC (Brain and Nerve Cord) electron-microscopy dataset, which the paper names without a\n# version, link or materialization.\n#\n# Data the paper used, as it reports them.\n# - Flies. Female Drosophila melanogaster, 3 to 6 days after eclosion. Optogenetic flies reared in\n#   the dark on 0.4 mM retinal food. Lines: SS41039 (i1), SS37246 (i2), SS98650 (b3), SS01062\n#   (genetic control), crossed to UAS-CsChrimson (activation) or UAS-GtACR1 (inhibition). b1 and b2\n#   from Whitehead et al. (2022), Kir2.1 (inhibition) and CsChrimson (activation).\n# - Recording. Three high-speed cameras, 8000 frames/s, 512 x 512 pixels; 10 to 30 flies per\n#   experiment, one genotype each. Hull reconstruction gives 12 degrees of freedom per frame: centre\n#   of mass, body Euler angles (pitch, roll, yaw) and left and right wing Euler angles (stroke,\n#   deviation, wing pitch). Gaps filled by cubic spline; body kinematics low-pass filtered at\n#   100 Hz; wing stroke smoothed by Savitzky-Golay (order 7, 21 frames), deviation and wing pitch\n#   (order 5, 11 frames). Wingbeats segmented at back flips (wing pitch crossing 90 degrees at the\n#   rearmost stroke position), resampled by a sixth-order Fourier fit for averaging.\n# - Free-flight optogenetics (Figure 2 and supplement). 50 ms light pulse from t = 0 (625 nm red\n#   for CsChrimson, 731 uW/mm2; 565 nm green for GtACR1, 316 uW/mm2). Pre-stim period the four\n#   wingbeats before LED onset (not the onset wingbeat); stim period the fourth to seventh\n#   wingbeats after onset. Movies kept when the fly is in view of all cameras from 10 ms before to\n#   45 ms after onset and flying stably at onset. N movies (legends) i1 activation 119, i2\n#   activation 38, b3 inhibition 139, CsChrimson control 195, GtACR1 control 557 (Figure 2G) or 345\n#   (Figure 2 supplement 1), i1 inhibition 100, i2 inhibition 34, b3 activation 68; b1 and b2\n#   activation 75 and 84 (Figure 2J, order assumed from the legend's list).\n# - Roll perturbations with optogenetic silencing (Figure 1). Ferromagnetic pin on the notum; LED\n#   (GtACR1) from t = 0 to 50 ms; magnetic pulse from t = 15 to 22 ms. Movies kept when the\n#   perturbation is principally about roll. Pre-perturbation wingbeat the last before LED onset;\n#   peak corrective wingbeat the one in t = 22 to 50 ms with the minimum upper-wing stroke\n#   amplitude. Upper wing is the wing uppermost just after the perturbation (contralateral to the\n#   roll). Genetic control SS01062 > UAS-GtACR1, N = 17 (Figure 1I). Figure 1N-Q N = 30, 50, 20,\n#   30, 31 and 12 over six groups, Figure 1 supplement 2 N = 50, 20, 30, 31, 9 and 30; the order of\n#   the groups is in the figure only, not read.\n#\n# Details the paper leaves open that recur below.\n# - O1, stroke amplitude per wingbeat. (a) maximum minus minimum stroke angle within the wingbeat\n#   (back flip to back flip); (b) as in the code, the stroke-angle difference between successive\n#   flips, averaged over the two half strokes of the wingbeat.\n# - O2, peak wing pitch and wing pitch amplitude. Peak is the maximum of the wing pitch angle\n#   within the wingbeat (the text ties it to the back-to-front sweep); amplitude is maximum minus\n#   minimum. The text fixes no other definition; this is the plain reading and is named as one.\n# - O3, how the Kruskal-Wallis test with Bonferroni correction is applied (legends of Figures 1,\n#   2 and supplements). (a) each manipulated group against its genetic control by a two-group\n#   Kruskal-Wallis test, Bonferroni over the number of such comparisons in the panel; (b) one\n#   omnibus Kruskal-Wallis test over all groups of the panel, Bonferroni over the panels of the\n#   figure. Which control the b1 and b2 groups are tested against (the SS01062 control of this\n#   paper or the controls of Whitehead et al. 2022) is not stated.\n# - O4, change per movie in Figure 2. Mean over the four stim wingbeats minus mean over the four\n#   pre-stim wingbeats; whether the two wings are averaged per movie (a) or entered as two values\n#   (b) is not stated.\n# - O5, the representative movies of Figures 3 and 4 are chosen by hand and not identified. (a)\n#   every movie of the condition that meets the Methods' criteria 1 and 2 (in view from -20 to\n#   50 ms, no volitional maneuver), judged by the majority; (b) the condition's average wingbeats\n#   (as in Figures 1I-M and 2B-I) used as the example. For Figure 4 the post-stimulus wingbeat is\n#   the one beginning 30 to 40 ms after LED onset (the first such, in both readings).\n# - O6, how a heatmap contrast is read (Figures 3 and 4). The paper reads heatmaps by eye. The\n#   y-contrast of a panel is the torque change as the y variable goes from 0% to 100%, (a) averaged\n#   over the x axis, (b) at x = 0% (the variable alone), (c) at x = 100%; the x-contrast likewise\n#   along x. \"Little\" or \"no\" effect is read as (i) a contrast below one contour interval,\n#   5 x 10^-10 N m (the legends' contour spacing), or (ii) below a quarter of the largest contrast\n#   in the same analysis. The corrective sign of roll and z torque is that of the torque change in\n#   Figure 3 when all six variables go from pre-perturbation to maximally corrective.\nschema_version: 2\npaper: doi:10.7554/elife.112125\nclaims:\n- id: fig1ij-stroke-amplitude-asymmetry\n  statement: Across roll perturbations of genetic control flies, the upper wing's stroke amplitude\n    decreases markedly from the pre-perturbation to the peak corrective wingbeat, and the lower\n    wing's stroke amplitude increases by a smaller but significant amount.\n  source: Results, Detailed wing kinematics during free-flight roll perturbations, paragraph 2;\n    Figure 1I and 1J\n  quote: On average, across all roll perturbations of genetic controls, we found a large, significant\n    decrease in the upper stroke amplitude, as well as a smaller but still significant increase in\n    the lower stroke amplitude\n  statistics:\n  - test: not named in the text; the legend gives bootstrapped confidence intervals\n    n: 17 movies of SS01062 > UAS-GtACR1 genetic controls\n  criterion: Movies of SS01062 > UAS-GtACR1 flies with roll perturbations, pre-perturbation and\n    peak corrective wingbeats and upper and lower wings as the Methods define them (Mechanical\n    perturbation experiments, paragraph 4); stroke amplitude by O1. The test is not named (open).\n    Readings (a) a two-sided Wilcoxon signed-rank test of the per-movie change, p < 0.05; (b) a\n    bootstrapped 95% confidence interval of the mean change (as the legend's shading) that\n    excludes zero. Reproduced when, under a reading, the upper-wing change is negative and\n    significant, the lower-wing change is positive and significant, and the mean upper decrease\n    is larger in magnitude than the mean lower increase. Partially reproduced when only the upper\n    change holds.\n- id: fig1lm-wing-pitch-changes\n  statement: During roll correction in genetic controls the peak wing pitch angle of the upper wing\n    decreases, consistently across perturbations, and the amplitude of the lower wing's pitch angle\n    decreases slightly.\n  source: Results, Detailed wing kinematics during free-flight roll perturbations, paragraph 2;\n    Figure 1K, 1L and 1M\n  quote: Here, we also observed a decrease in the peak wing pitch angle on the upper wing ... This\n    decrease in the peak wing pitch angle is generally conserved across roll perturbations ... We\n    also observed a small overall decrease in the amplitude of the wing pitch angle on the lower wing\n  statistics:\n  - test: none reported; the legend gives bootstrapped confidence intervals\n    n: 17 movies of genetic controls\n  criterion: As fig1ij-stroke-amplitude-asymmetry, with peak and amplitude of wing pitch by O2.\n    \"Generally conserved\" is read as a decrease in the upper-wing peak in more than half of the\n    movies. Reproduced when, under a reading of the test, the upper-wing peak decrease is\n    significant and present in more than half of the movies, and the mean change of lower-wing\n    pitch amplitude is negative. Partially reproduced when only the upper-wing result holds.\n- id: fig1n-upper-stroke-unchanged-by-inhibition\n  statement: Inhibiting any one of the i1, i2, b3, b1 or b2 motor neurons leaves the decrease in\n    upper-wing stroke amplitude during roll correction similar to that of controls.\n  source: Results, Detailed wing kinematics during free-flight roll perturbations, paragraph 3;\n    Figure 1N\n  quote: We found that no matter which motor neuron was inhibited, flies still decreased their upper\n    stroke amplitude by similar amounts in response to roll perturbations when compared with\n    controls\n  statistics:\n  - test: Kruskal-Wallis test\n    corrected: Bonferroni\n    n: 30, 50, 20, 30, 31 and 12 movies over six groups (order in the figure)\n  criterion: A claim of absence, judged on the paper's test, Kruskal-Wallis with Bonferroni\n    correction at alpha 0.05, applied as O3 allows; i1, i2 and b3 by GtACR1 during the LED\n    pulse, b1 and b2 by Kir2.1 (data of Whitehead et al. 2022). Change per movie is the peak\n    corrective minus the pre-perturbation upper-wing stroke amplitude (O1). Reproduced when no\n    group differs significantly from control under reading O3(a) and the omnibus test of O3(b)\n    is not significant; not reproduced when both find a difference; when they disagree the\n    outcome rests on the reading and both are shown. Medians per group are reported. If the b1\n    and b2 data are not in the dandiset, the four groups recorded here are tested and the result\n    is at most partially reproduced.\n- id: fig1o-lower-stroke-unchanged-by-inhibition\n  statement: The distributions of lower-wing stroke amplitude changes during roll correction are\n    similar across all inhibition conditions and controls.\n  source: Results, Detailed wing kinematics during free-flight roll perturbations, paragraph 3;\n    Figure 1O\n  quote: Likewise, the distributions of lower stroke amplitude changes were similar across all\n    conditions\n  statistics:\n  - test: Kruskal-Wallis test\n    corrected: Bonferroni\n    n: 30, 50, 20, 30, 31 and 12 movies over six groups\n  depends_on:\n  - fig1n-upper-stroke-unchanged-by-inhibition\n  criterion: As fig1n-upper-stroke-unchanged-by-inhibition, for the lower wing.\n- id: fig1pq-wing-pitch-unchanged-by-inhibition\n  statement: The change in peak wing pitch angle of both the upper and the lower wing during roll\n    correction is comparable across inhibition conditions and consistent with genetic controls.\n  source: Results, Detailed wing kinematics during free-flight roll perturbations, paragraph 3;\n    Figure 1P and 1Q\n  quote: For wing pitch, we also observed comparable distributions of change in peak wing pitch\n    angle for both wings across conditions, with a wide range of values consistent with our genetic\n    controls\n  statistics:\n  - test: Kruskal-Wallis test\n    corrected: Bonferroni\n    n: 30, 50, 20, 30, 31 and 12 movies over six groups\n  depends_on:\n  - fig1n-upper-stroke-unchanged-by-inhibition\n  criterion: As fig1n-upper-stroke-unchanged-by-inhibition, for the change in peak wing pitch\n    (O2) of the upper wing (1P) and of the lower wing (1Q), each judged separately. Reproduced\n    when neither panel shows a difference; partially reproduced when one does.\n- id: figs1-2-controller-gains-unchanged\n  statement: Fitting the proportional-integral roll controller of Beatus et al. (2015) to each\n    perturbation, none of its parameters (integral gain, proportional gain, time delay) changes\n    significantly across the motor-neuron inhibition conditions.\n  source: Results, Detailed wing kinematics during free-flight roll perturbations, paragraph 4;\n    Figure 1 supplement 2B-D; Methods, Controller model fitting for single-trial data\n  quote: We found that across silencing conditions, there was no significant change in any of the\n    model fit parameters\n  statistics:\n  - test: Kruskal-Wallis test\n    corrected: Bonferroni\n    n: 50, 20, 30, 31, 9 and 30 movies over six groups (order in the figure)\n  criterion: A claim of absence. Fits as the Methods describe and the code fixes (opening comment),\n    for every roll perturbation movie of each group; fits whose best time delay falls on the 2 ms\n    lower bound are excluded (Methods). The equation itself is lost from the text; the code's form\n    is used. The fit window is the code's, 10 ms before the magnetic pulse (t = 5 ms) to t = 50 ms.\n    The test is Kruskal-Wallis with Bonferroni correction at alpha 0.05, applied as O3 allows,\n    separately for K_i, K_p and the time delay. Reproduced when no parameter differs under\n    reading O3(a) and none under O3(b); not reproduced when a parameter differs under both;\n    otherwise the outcome rests on the reading. Group medians are reported. The b1 and b2 groups\n    as in fig1n-upper-stroke-unchanged-by-inhibition.\n- id: fig2abc-i1-activation\n  statement: Optogenetic activation of the i1 motor neuron in free flight pitches flies steeply\n    down, leaves body roll and yaw mostly unchanged, and greatly decreases wing stroke amplitude,\n    with decreases in the peak and amplitude of the wing pitch angle.\n  source: Results, Free-flight optogenetic manipulation of i1, i2, and b3, paragraph 2; Figure 2A-C\n    and 2J-K\n  quote: When activating the i1 motor neuron, we observed flies pitch steeply down, while body roll\n    and yaw angles remained mostly unchanged ... This change seems to be primarily driven by a large\n    decrease in stroke amplitude ... additionally we observed a decrease in the peak and amplitude\n    of the wing pitch angle\n  statistics:\n  - about: change in stroke amplitude and in peak wing pitch, against genetic controls (Figure 2J-K)\n    test: Kruskal-Wallis test\n    corrected: Bonferroni\n    n: 119 SS41039 > UAS-CsChrimson movies and 195 SS01062 > UAS-CsChrimson control movies\n  criterion: Changes in stroke amplitude (O1), peak wing pitch and wing pitch amplitude (O2) per\n    movie as O4 defines them, i1 activation against the CsChrimson control by the Kruskal-Wallis\n    test with Bonferroni correction (O3, either reading, alpha 0.05). Body angles per movie as the\n    change from t = 0 to t = 50 ms (end of the light pulse; the paper plots averages and names no\n    time point, so (a) t = 50 ms and (b) the mean over 25 to 50 ms are both run), tested against\n    control by a two-sided Mann-Whitney test, which the paper does not name for body angles.\n    Reproduced when stroke amplitude and peak wing pitch decrease significantly against control,\n    body pitch falls significantly against control, and the mean roll and yaw changes are each\n    smaller in magnitude than the mean pitch change. Partially reproduced when the stroke amplitude\n    result holds and one other part fails.\n- id: fig2def-i2-activation\n  statement: Activation of the i2 motor neuron gives results very similar to i1, a drop in body\n    pitch with decreased stroke amplitude and decreased peak and amplitude of wing pitch.\n  source: Results, Free-flight optogenetic manipulation of i1, i2, and b3, paragraph 2; Figure 2D-F\n    and 2J-K\n  quote: \"Activating the i2 motor neuron yielded very similar results: a drop in body pitch angle\n    likely caused by decreasing stroke amplitude, as well as a decrease in the peak and amplitude of\n    the wing pitch angle\"\n  statistics:\n  - about: change in stroke amplitude and in peak wing pitch, against genetic controls\n    test: Kruskal-Wallis test\n    corrected: Bonferroni\n    n: 38 SS37246 > UAS-CsChrimson movies and 195 control movies\n  depends_on:\n  - fig2abc-i1-activation\n  criterion: As fig2abc-i1-activation, for i2 activation; the roll and yaw comparison is not part of\n    this claim.\n- id: fig2ghi-b3-inhibition\n  statement: Optogenetic inhibition of the b3 motor neuron has the opposite effect, flies pitch\n    slightly up and increase their stroke amplitude, with a comparatively small effect on wing pitch.\n  source: Results, Free-flight optogenetic manipulation of i1, i2, and b3, paragraphs 2 and 3;\n    Figure 2G-I and 2J-K\n  quote: Inhibiting b3 produced results in the opposite direction; flies pitched slightly up while\n    increasing their stroke amplitudes ... A comparatively small effect on the wing pitch angle was\n    observed from b3 inhibition\n  statistics:\n  - about: change in stroke amplitude and in peak wing pitch, against genetic controls\n    test: Kruskal-Wallis test\n    corrected: Bonferroni\n    n: 139 SS98650 > UAS-GtACR1 movies and 557 SS01062 > UAS-GtACR1 control movies\n  criterion: As fig2abc-i1-activation, b3 inhibition against the GtACR1 control. Reproduced when\n    stroke amplitude increases significantly against control, body pitch rises against control\n    (Mann-Whitney, p < 0.05), and the median change in peak wing pitch is smaller in magnitude than\n    that of i1 activation. Partially reproduced when the stroke amplitude increase holds alone.\n- id: fig2s1-no-effect-other-manipulations\n  statement: Inhibition of i1 or i2 and activation of b3 have no significant effect on the flies'\n    wing or body motions; in particular b3 activation does not significantly shorten the stroke.\n  source: Results, Free-flight optogenetic manipulation of i1, i2, and b3, paragraphs 2 and 4;\n    Figure 2 supplement 1\n  quote: as well as activation of b3, which showed no significant effect on the flies' wing or body\n    motions ... Interestingly, activating b3 in free flight did not significantly shorten the wing\n    stroke amplitude\n  statistics:\n  - test: Kruskal-Wallis test\n    corrected: Bonferroni\n    n: 100 i1 inhibition, 34 i2 inhibition, 68 b3 activation and 345 control movies (Figure 2\n      supplement 1J)\n  criterion: A claim of absence, judged on the Kruskal-Wallis test with Bonferroni correction\n    (alpha 0.05) for change in stroke amplitude and in peak wing pitch (O1, O2, O4), O3 readings\n    as in fig1n-upper-stroke-unchanged-by-inhibition. The control is open, as the supplement's\n    legend lists one control of N = 345 for all three groups while panel G names the CsChrimson\n    control (N = 195) for b3 activation; readings (a) each group against its own effector's\n    control, (b) all three against the GtACR1 control. Body angle changes as in\n    fig2abc-i1-activation, tested against control by Mann-Whitney at 0.05 / 3. Reproduced when no\n    wing measure differs under the readings; not reproduced when one does under all of them;\n    otherwise the outcome rests on the reading. Effect sizes are reported.\n- id: fig2jk-two-functional-groups\n  statement: The muscles fall into functional groups for the wing stroke, i1, i2 and b3 reduce the\n    stroke amplitude or keep it from increasing, while b1 and b2 increase it; i1 and i2 also change\n    wing pitch in the way seen during roll corrections.\n  source: Results, Free-flight optogenetic manipulation of i1, i2, and b3, paragraph 5; Figure 2J\n    and 2K\n  quote: \"Collectively, our free-flight optogenetic experiments show that these muscles appear to be\n    clustered in their function for changing the wing stroke: i1, i2, and b3 all act to reduce the\n    stroke amplitude or prevent it from increasing further, while b1 and b2 act to increase the\n    stroke amplitude\"\n  statistics:\n  - test: Kruskal-Wallis test\n    corrected: Bonferroni\n    n: 195, 119, 38, 139, 75 and 84 movies (control, i1, i2, b3, b1, b2 as listed)\n  depends_on:\n  - fig2abc-i1-activation\n  - fig2def-i2-activation\n  - fig2ghi-b3-inhibition\n  criterion: Reproduced when the three claims it depends on are reproduced and b1 and b2\n    activation each increase stroke amplitude significantly against control (test as in\n    fig2abc-i1-activation). The b1 and b2 activation data are from Whitehead et al. (2022); if the\n    dandiset lacks them, this claim is at most partially reproduced. Of the b3 inhibition,\n    \"prevent it from increasing\" is the paper's reading of an increase and is not tested further.\n- id: fig3de-stroke-amplitude-little-roll-torque\n  statement: In the quasi-steady model of a representative roll correction, increasing the lower\n    stroke amplitude and decreasing the upper stroke amplitude each add little roll torque compared\n    with the changes of the other five kinematic variables.\n  source: Results, Quasi-steady aerodynamic analysis of roll torque generation, paragraph 2; Figure\n    3D and 3E\n  quote: As the lower stroke amplitude increased from pre-perturbation to peak correction levels, we\n    found little impact on the roll torque compared with the changes from the other five kinematic\n    variables. Similarly, decreasing the upper stroke amplitude did not significantly increase the\n    roll torque compared with the changes to the other five kinematic variables\n  criterion: Model and constants as the Methods and the code fix them (opening comment; wing area\n    by the Methods' ellipse, the code's area as a variant); interpolation of 50 profiles per\n    variable on a 50-point non-dimensional wingbeat (interp1, Methods); wingbeat-averaged roll\n    torque on the 50 x 50 grid. Movie and wingbeats by O5, the maximally corrective wingbeat being\n    the one with the greatest decrease in upper stroke amplitude. Reproduced when, under a reading\n    of O5 and O6, the y-contrast of roll torque for each stroke amplitude is smaller in magnitude\n    than the x-contrast of its panel.\n- id: fig3f-upper-wing-pitch-drives-roll-torque\n  statement: Decreasing the upper wing's peak pitch angle contributes more to the corrective roll\n    torque than the stroke amplitude changes do, and is the key contributor to roll torque in the\n    modelled perturbation.\n  source: Results, Quasi-steady aerodynamic analysis of roll torque generation, paragraph 2; Figure\n    3F and Figure 3 supplement 1\n  quote: These calculations lead us to conclude that the key contributor to roll torque in this\n    perturbation was the fly's decrease in peak upper wing pitch angle\n  depends_on:\n  - fig3de-stroke-amplitude-little-roll-torque\n  criterion: As fig3de-stroke-amplitude-little-roll-torque. Reproduced when, under a reading of O5\n    and O6, the roll-torque y-contrast of upper wing pitch is in the corrective direction and\n    larger in magnitude than the y-contrast of every other single variable (lower and upper stroke,\n    Figure 3D-E; lower pitch, upper and lower deviation, Figure 3 supplement 2A-C).\n- id: fig3hj-stroke-amplitude-drives-z-torque\n  statement: About the body z axis, increasing the lower stroke amplitude and decreasing the upper\n    stroke amplitude both increase the corrective z torque, while decreasing the peak wing pitch has\n    little to no effect on it.\n  source: Results, Quasi-steady aerodynamic analysis of roll torque generation, paragraph 3; Figure\n    3H-J\n  quote: This time, we found that increasing lower stroke amplitude ... and decreasing upper stroke\n    amplitude ... both increased the amount of z torque. Conversely, decreasing the peak wing pitch\n    value had little to no effect on z torque generation\n  depends_on:\n  - fig3de-stroke-amplitude-little-roll-torque\n  criterion: As fig3de-stroke-amplitude-little-roll-torque, for wingbeat-averaged z torque.\n    Reproduced when, under a reading of O5 and O6, both stroke amplitude y-contrasts are in the\n    corrective direction and are not \"little\", and the upper wing pitch y-contrast is \"little\".\n- id: fig3s2-other-variables-small-torque\n  statement: Changes in the deviation angles of both wings and in the lower wing pitch produce no\n    significant corrective roll or z torque.\n  source: Results, Detailed wing kinematics during free-flight roll perturbations, paragraph 2, and\n    Quasi-steady aerodynamic analysis of roll torque generation, paragraph 2; Figure 3 supplement 2\n  quote: for changes to the deviation angle, which we found are not aerodynamically significant ...\n    Results for the other three kinematic variables, which were not found to produce significant\n    corrective torques, are shown in\n  depends_on:\n  - fig3de-stroke-amplitude-little-roll-torque\n  criterion: As fig3de-stroke-amplitude-little-roll-torque. Reproduced when, under a reading of O5\n    and O6, the roll and z torque y-contrasts of lower wing pitch, upper deviation and lower\n    deviation are all \"little\".\n- id: fig4cf-i1-unilateral-torques\n  statement: Applied to one wing, the i1-driven decrease in stroke amplitude contributes to roll\n    torque but less than the decrease in peak wing pitch does, and it gives most of the z torque,\n    to which the wing pitch decrease adds very little.\n  source: Results, Quasi-steady aerodynamic analysis of roll torque generation, paragraphs 4 and 5;\n    Figure 4C-F\n  quote: We found that the observed decrease in stroke amplitude can contribute to roll torque, but a\n    larger contribution came from the decrease in peak wing pitch angle ... The observed decrease in\n    stroke amplitude did, however, contribute the majority of z torque ... while very little z\n    torque was generated by the decrease in peak wing pitch angle\n  criterion: Model as in fig3de-stroke-amplitude-little-roll-torque; i1 activation movie and\n    wingbeats by O5; the stimulus kinematics are applied to the right wing only, the left held at\n    pre-stimulus (Results, paragraph 4). Reproduced when, under a reading of O5 and O6, the\n    stroke-amplitude roll y-contrast is corrective and smaller than the wing-pitch roll y-contrast,\n    the stroke-amplitude z y-contrast is more than half the z torque change with all three\n    right-wing variables at 100%, and the wing-pitch z y-contrast is \"little\".\n- id: fig4gj-i2-unilateral-torques\n  statement: For i2 activation the stroke amplitude decrease contributes more roll torque than the\n    wing pitch changes and drives a large increase in z torque, while the wing pitch changes have\n    little to no effect on z torque.\n  source: Results, Quasi-steady aerodynamic analysis of roll torque generation, paragraph 5; Figure\n    4G-J and Figure 4 supplement 1\n  quote: In the case of i2 activation, we found that the stroke amplitude decrease also contributed to\n    the total roll torque ... but in this case the observed changes in wing pitch angle, while able\n    to generate some roll torque, contributed to a lesser magnitude than the stroke amplitude\n    changes ... the stroke amplitude decrease caused by i2 activation can drive a large increase in\n    z torque ... but the corresponding changes in wing pitch angle have little to no effect on the z\n    torque\n  depends_on:\n  - fig4cf-i1-unilateral-torques\n  criterion: As fig4cf-i1-unilateral-torques for i2 activation. Reproduced when, under a reading of\n    O5 and O6, the stroke-amplitude roll y-contrast is corrective and larger than the wing-pitch\n    roll y-contrast, the stroke-amplitude z y-contrast is corrective and not \"little\", and the\n    wing-pitch z y-contrast is \"little\".\n- id: fig4kp-stroke-increase-torques\n  statement: Stroke amplitude increases from b1 activation, b2 activation and b3 inhibition,\n    applied to the lower wing, give torques about 2 to 4 times smaller than the i1 and i2 decreases;\n    b1 increases both roll and z torque, b2 has little effect on either, and b3 inhibition has very\n    little effect on roll torque but slightly increases z torque.\n  source: Results, Quasi-steady aerodynamic analysis of roll torque generation, paragraph 6; Figure\n    4K-P and Figure 4 supplements 2 to 4\n  quote: Consequently, the torques these wing stroke increases were predicted to produce were about 2\n    to 4 times smaller. We found that the stroke amplitude increase caused by b1 activation increased\n    both roll and z torque ... The stroke amplitude increase caused by b2 activation showed little\n    effect on roll or z torques when implemented in isolation from the other wing kinematics ...\n    Finally, the stroke amplitude increase during b3 inhibition appeared to have very little effect\n    on roll torque ... but did slightly increase z torque\n  depends_on:\n  - fig4cf-i1-unilateral-torques\n  expected:\n  - quantity: ratio of the torque from the i1 and i2 stroke decreases to that from the b1, b2 and\n      b3 stroke increases\n    value: 3\n    tolerance: 1.4\n    unit: ratio\n  criterion: Model as in fig4cf-i1-unilateral-torques, the stimulus kinematics applied to the left\n    wing only, the right held at pre-stimulus (Results, paragraph 4). The expected range 2 to 4 is\n    widened by 10% of each bound, 1.8 to 4.4. The ratio is the magnitude of the stroke-amplitude\n    y-contrast (O6) of i1 or i2 over that of b1, b2 or b3; which torque and which pairs is open,\n    readings (a) z torque, (b) roll torque, (c) the larger of the two per condition, each taken as\n    the median over the six pairs. Reproduced when, under a reading of O5 and O6, the median ratio\n    is in range, the b1 roll and z y-contrasts are corrective and not \"little\", both b2\n    y-contrasts are \"little\", and for b3 the roll y-contrast is \"little\" while the z y-contrast is\n    corrective and larger than the roll one. Partially reproduced when the ratio holds and one\n    muscle's pattern fails. The b1 and b2 movies are from Whitehead et al. (2022); if the dandiset\n    lacks them, only b3 is tested and the claim is at most partially reproduced.\n- id: fig5c-two-input-clusters\n  statement: In the BANC connectome, cosine similarity of direct haltere-afferent inputs groups the\n    wing steering motor neurons into two clusters, b1 with b2 and i1 with i2 and b3; on the right\n    side i2 falls outside the i1 and b3 cluster, which the authors attribute to segmentation errors.\n  source: Results, Connectome evidence for redundancy in roll control, paragraph 1; Figure 5B and 5C\n  quote: \"We found that the motor neurons can be grouped into two distinct clusters based on their\n    inputs: one containing b1 and b2, the other containing i1, i2, and b3. Although i2 does not\n    appear to be included in the same cluster as i1 and b3 when looking at the data for the right\n    hand side of the fly\"\n  data: elsewhere\n  where: BANC (Brain and Nerve Cord) connectome; the paper gives no version, link or identifier\n- id: fig5d-midline-pathways-cluster\n  statement: Pathways carrying haltere information across the midline, such as those through the\n    wing contralateral haltere interneurons, show the same clustering as the direct haltere inputs.\n  source: Results, Connectome evidence for redundancy in roll control, paragraphs 1 and 2; Figure 5D\n  quote: Interestingly, such pathways show similar clustering to the direct haltere sensory inputs\n  data: elsewhere\n  where: BANC (Brain and Nerve Cord) connectome; the paper gives no version, link or identifier\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/ludlow-2026.yaml paper/10.7554-elife.112125.txt; grep -n "—\|rather" claims/ludlow-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('schemas/claims.schema.json'));s=d['\$defs']['statistic'];print(json.dumps({k:v for k,v in s.items() if k!='properties'},indent=1)[:1500])"
```

```
{
 "type": "object",
 "additionalProperties": false,
 "anyOf": [
  {
   "required": [
    "p"
   ]
  },
  {
   "required": [
    "ci"
   ]
  }
 ]
}
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import re
p='claims/ludlow-2026.yaml'
t=open(p).read()
lines=t.split('\n'); out=[]; skip=False
for l in lines:
    if l.startswith('  statistics:'):
        skip=True; continue
    if skip and (l.startswith('  - ') or l.startswith('    ')):
        continue
    skip=False; out.append(l)
t='\n'.join(out)
t=t.replace("""# number the text lacks except where noted; the quasi-steady claims take their constants from the
# code (below) because Table 2 was not read.""","""# number the text lacks except where noted; the quasi-steady claims take their constants from the
# code (below) because Table 2 was not read. The legends name the tests (Kruskal-Wallis with
# Bonferroni correction for Figures 1N-Q, 2J-K and their supplements) but the text gives no p-value
# or interval, so no claim carries a statistics entry; the tests are named in the criteria.""")
open(p,'w').write(t)
EOF
python tools/claims_check.py claims/ludlow-2026.yaml paper/10.7554-elife.112125.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -nE "^\s+[^#].*\S: " claims/ludlow-2026.yaml | grep -vE "^[0-9]+:\s*(- )?[a-z_]+: " | head; git status --short
```

```
274:    clustered in their function for changing the wing stroke: i1, i2, and b3 all act to reduce the
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? claims/ludlow-2026.yaml
?? scripts
```

**Agent**

I wrote `claims/ludlow-2026.yaml`, and the quote checker passes it: 20 claims, 20 quotes, 0 problems. Nothing is committed.

**Text read.** The paper is the eLife reviewed preprint, version 1, flattened from HTML. It includes the Methods and the legends of every figure and figure supplement; the paper has no separate supplement. No PDF was supplied, so I read no figure. The extraction lost:
- the contents of Table 1 (fly stocks) and Table 2 (simulation constants);
- every equation;
- everything shown only in figures: p-values, group medians, and the order of groups in Figures 1N-Q and 2J-K.

**Code read.** The paper links `itaicohengroup/Fly-Hull-Reconstruction`; I read commit a201b11 (August 2024). It is the lab's general toolkit, older than this paper, with no scripts for its figures. It does settle three things:
- **Roll controller fit:** the model form, the time-delay grid of 2 to 13 ms, the fit window, and stroke amplitude measured from one wing flip to the next.
- **Quasi-steady constants and force coefficients:** these stand in for the missing Table 2.
- **Wing area:** the Methods say an ellipse, the code uses a formula from Fry et al. (2005). I followed the Methods and named the code's formula as a variant.

**Claims.** 20 in all:
- **Quotes:** all 20 have one; none needed an `inferred` note.
- **Statistics:** none. The schema requires a p-value or an interval in each entry, and the text gives neither. The tests the legends name (Kruskal-Wallis with Bonferroni correction) appear in the criteria instead.
- **Criteria:** 19 claims have one.
- **Expected values:** one, the "about 2 to 4 times smaller" torque ratio, kept as the range 1.8 to 4.4 (10% widening of each bound).
- **Data:** the 2 connectome claims are `data: elsewhere`.

**Details the paper leaves open, with the readings named:**
- **Stroke amplitude per wingbeat:** (a) maximum minus minimum stroke angle; (b) the code's flip-to-flip difference, averaged over the two half strokes.
- **Peak wing pitch and wing pitch amplitude:** the maximum, and maximum minus minimum, within a wingbeat. This is the plain reading, labelled as a reading.
- **How the Kruskal-Wallis test with Bonferroni is applied:** (a) each group against its control, corrected over the comparisons; (b) one test over all groups, corrected over panels. Which control the b1 and b2 groups are tested against is also open.
- **Per-movie change in Figure 2:** whether the two wings are averaged or entered separately.
- **Body-angle measure in Figure 2:** the change at t = 50 ms, or the mean over 25 to 50 ms. The paper names no test for body angles; I used Mann-Whitney and said so.
- **Test for the control flies' changes (Figure 1I-J):** a signed-rank test, or a bootstrapped confidence interval excluding zero.
- **Representative movies for Figures 3 and 4:** they were picked by hand and are not identified. Readings: (a) every movie meeting the selection criteria, judged by majority; (b) the condition's average wingbeats.
- **Reading the torque heatmaps:** the contrast is averaged over the other axis, taken at 0%, or taken at 100%. "Little effect" means below one contour step (5×10⁻¹⁰ N·m) or below a quarter of the largest contrast.
- **Which ratio the "2 to 4 times smaller" torque refers to:** z torque, roll torque, or the larger of the two.
- **Control for Figure 2 supplement 1:** the legend gives one control (N = 345) for all three groups, but panel G names the CsChrimson control (N = 195). The paper also gives two GtACR1 control counts, 557 (Figure 2G) and 345.

**Missing from the paper that a claim needed:**
- **Table 2:** the quasi-steady claims use the code's constants, which cannot be checked against it.
- **The PI controller equation:** taken from the code.
- **Group order in Figures 1N-Q and its supplement:** only in the figures, which I could not read.
- **b1 and b2 data:** these come from Whitehead et al. (2022), and the paper gives no archive for them. The claims that use them drop to at most partially reproduced if the dandiset lacks them.
- **BANC connectome:** named with no version, link or identifier.

## End of run

24 turns, 4 minutes, $1.81 at API prices, result: success.
