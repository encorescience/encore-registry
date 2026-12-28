# aimon-2019 · claims · run 48168961102

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Read**

```json
{
 "file_path": "paper/fly-1.data-description.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the paper text.

**Agent calls Bash**

```bash
wc -l paper/10.1371-journal.pbio.2006732.txt; head -20 paper/10.1371-journal.pbio.2006732.txt; grep -n "^#\|Supporting\|^S[0-9] \|github" paper/10.1371-journal.pbio.2006732.txt | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.2006732.txt",
 "offset": 19,
 "limit": 215
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.2006732.txt",
 "offset": 319,
 "limit": 370
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 688,1178p paper/10.1371-journal.pbio.2006732.txt | grep -v "^$" | head -60; ls paper/*.pdf 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/sophie63/FlyLFM 2>&1 | tail -2; cd FlyLFM && git log -1 --format="%H %cd" && ls -R | head -150
```

```
bd25fcf49cab49a668227d2619ca4c85d23e4301 Wed Apr 26 16:18:29 2023 +0200
.:
LICENSE
MatlabFiles
Notebooks
README.md
pipeline
stanford_lfanalyze_v0.4

./MatlabFiles:
Behavior
Calibration
CompareConditions
Connectivity
MatlabICA
Preprocess
Propagation
Registration
Utils

[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/FlyLFM && ls -R Notebooks pipeline | head -120; cat README.md | head -60
```

```
Notebooks:
ComponentsDatabase_WalkProject.ipynb
Components_database.h5
SortCompByRegion.ipynb
Utils
WithAnat.ipynb
WithAnatTH.ipynb
WithAnatTrh185.ipynb
WithAnatTrh193-Copy1.ipynb
WithAnatTrh193.ipynb

Notebooks/Utils:
100106_for_turning_components.ipynb
100135-lobes-crosscorr.ipynb
100597-lobes-CC-Reg.ipynb
862_863Large_FlyLFMpaper.ipynb
972Large_FlyLFMpaperOdorLight.ipynb
A_Sort_ICs_Matlab_FlipFlop.ipynb
A_ZstackColoredComponents.ipynb
AverageInBrainRegions.ipynb
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/FlyLFM/MatlabFiles && for f in CompareConditions/AverageWalk.m CompareConditions/GetCoeffsR2.m CompareConditions/ConvolveRbin.m CompareConditions/AverageDifferencesMaps.m CompareConditions/AverageDifferencesLeftRightMaps.m CompareConditions/MapRegression.m; do echo "=== $f"; cat $f | head -120; done
```

```
=== CompareConditions/AverageWalk.m
%choose the reconstructed 4D nifti file where all values are positive
%(result of the addmin program)
[FileName,PathName] = uigetfile('*.nii','Select the Nifti 4D dataset','[removed: a home directory path]/Desktop/');
file=strcat(PathName,FileName)
D=MRIread(file);
Data=D.vol;
S=size(Data);

%Average walk and not walk
%Walk=Leftk+Rightk+Straightk;
Walk=Xk(4:7249,3);
Rest=Xk(4:7249,6);
Groom=Xk(4:7249,5);
%plot and choose a threshold
plot(Walk)

%% Average data during walk and during rest
Dwalk=zeros(S(1),S(2),S(3),1);
Drest=zeros(S(1),S(2),S(3),1);
[... 362 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/FlyLFM && python3 - <<'EOF'
import json,glob
for f in ["Notebooks/Utils/100106_for_turning_components.ipynb","Notebooks/Utils/862_863Large_FlyLFMpaper.ipynb","Notebooks/Utils/972Large_FlyLFMpaperOdorLight.ipynb","Notebooks/Utils/MiscFigures2.ipynb","Notebooks/Utils/Misc_figures.ipynb"]:
    nb=json.load(open(f))
    print("=================",f)
    for c in nb["cells"]:
        if c["cell_type"]=="code" or c["cell_type"]=="markdown":
            s="".join(c["source"])
            if s.strip(): print("---",c["cell_type"]); print(s[:1500])
EOF
```

```
<persisted-output>
Output too large (72.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8e21b905-50ef-40e3-a9e7-913953e02957/tool-results/bg6003cw5.txt

Preview (first 2KB):
================= Notebooks/Utils/100106_for_turning_components.ipynb
--- code
import matplotlib
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from scipy import io
import scipy.io as sio
%matplotlib inline 
import pylab
import csv
from Tkinter import Tk
from tkFileDialog import askopenfilename
from tkFileDialog import askdirectory
import nibabel as nb
from scipy import io
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/FlyLFM && python3 - <<'EOF'
import json
f="Notebooks/Utils/100106_for_turning_components.ipynb"
nb=json.load(open(f))
for c in nb["cells"][20:]:
    s="".join(c["source"])
    if s.strip(): print("---",c["cell_type"]); print(s[:1200])
EOF
```

```
--- code
if S[2]>5:
    Nstack=5
    Int100=[(i+1)*100/Nstack for i in range(Nstack)]
    Percs=np.percentile(range(S[2]),Int100)
    Indices=np.split(range(S[2]),Percs)
    D1=np.zeros([S[0],S[1],Nstack])
    Dmean=np.squeeze(data[:,:,range(Nstack),2])
    for i in range(Nstack):
        Vmean=np.mean(Dtemp[:,:,Indices[i]],2)
        Dmean[:,:,i]=Vmean
else:
    Nstack=S[2]
    D1=np.zeros([S[0],S[1],S[2]])
    Dmean=data[:,:,range(S[2])]  
    Dmean=np.squeeze(Dtemp[:,:,:])
--- code
for j in range(S[3]):

    a=''
[... 265 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/FlyLFM && python3 - <<'EOF'
import json
f="Notebooks/Utils/100106_for_turning_components.ipynb"
nb=json.load(open(f))
for i,c in enumerate(nb["cells"]):
    s="".join(c["source"])
    if "Xk" in s or "kernel" in s.lower() or "Kernel" in s: print("--- cell",i); print(s[:800])
EOF
grep -rl "R2\|Rsquared\|corrcoef" MatlabFiles --include=*.m | head -30
```

```
--- cell 14
filename="/media/test5/FreeBehaviorPanNeuronalGCaMP6/100106/100106Final/100106Xk.mat"
--- cell 15
Ua=sio.loadmat(filename)
Xk=Ua['Xk']
--- cell 25
Sxk=Xk.shape
--- cell 28
X[:,0]=(Xk[:,0]-np.mean(Xk[:,0]))/np.std(Xk[:,0])
X[:,1]=(Xk[:,1]-np.mean(Xk[:,1]))/np.std(Xk[:,1])
#X[:,2]=(Xk[:,3]-np.mean(Xk[:,3]))/np.std(Xk[:,3])
#X[:,3]=(Xk[:,4]-np.mean(Xk[:,4]))/np.std(Xk[:,4])
#X[:,4]=(Xk[:,6]-np.mean(Xk[:,6]))/np.std(Xk[:,6])
#X[:,5]=(Xk[:,7]-np.mean(Xk[:,7]))/np.std(Xk[:,7])
MatlabFiles/CompareConditions/GetCoeffsR2.m
MatlabFiles/CompareConditions/MapRegression.m
MatlabFiles/Registration/volume2template.m
MatlabFiles/Registration/Landmark_registration.m
MatlabFiles/Utils/Threshandsubtract.m
MatlabFiles/MatlabICA/ColoredSumaryMapfunc.m
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/FlyLFM && python3 - <<'EOF'
import json,glob,re
for f in glob.glob("Notebooks/**/*.ipynb",recursive=True):
    nb=json.load(open(f))
    for i,c in enumerate(nb["cells"]):
        s="".join(c["source"])
        if re.search(r"corrcoef|pearsonr|linregress|score\(|Rsq|R2|Walk|walk",s) and c["cell_type"]=="code":
            print("=====",f,i); print(s[:600])
EOF
```

```
Exit code 1
===== Notebooks/WithAnatTrh193.ipynb 3
Ua=sio.loadmat('Z:/GrunwaldKadow_group/Sophie/WalkProject/Trh/193series/Data193ss1cregdFF2000pointskfc124Smith0_4_60ICTSmean.mat')
DTmean=Ua['TSmean']
DTmean.shape
===== Notebooks/WithAnatTrh193.ipynb 4
Ua=sio.loadmat('Z:/GrunwaldKadow_group/Sophie/WalkProject/Trh/193series/Data193ss1cregdFF2000pointskfc124Smith0_4_60TS.mat')
===== Notebooks/WithAnatTrh193.ipynb 6
img1 = nb.load('Z:/GrunwaldKadow_group/Sophie/WalkProject/Trh/193series/Data193ss1cregdFF2000pointskfc124Smith0_4_60IC.nii')
data = img1.get_data()
===== Notebooks/WithAnatTrh193.ipynb 7
Ua=sio.loadmat('Z:/GrunwaldKadow_group/Sophie/WalkProject/Trh/193series/GoodICs193.mat')
===== Notebooks/WithAnatTrh193.ipynb 16
Ua=sio.loadmat('Z:/GrunwaldKadow_group/Sophie/WalkProject/Trh/193series/193FlailWalkk.mat')
===== Notebooks/WithAnatTrh193.ipynb 22
img1 = nb.load('Z:/GrunwaldKadow_group/Sophie/WalkProject/Trh/193series/193TransformedFlippedseparate.nii')
Masks = img1.get_data()
Sm=Masks.shape
Masks=np.array(Masks)
===== Notebooks/WithAnatTrh193.ipynb 47
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "archive: crcns" claims/*.yaml | head -3; grep -A3 "^dataset:" $(grep -l "archive: crcns" claims/*.yaml | head -1); grep -n "code\|repository\|commit" claims/*.yaml | grep -i "commit" | head -5; sed -n 1,60p tools/claims_check.py
```

```
claims/bruno-2017.yaml
claims/deweese-2004.yaml
claims/eyherabide-2008.yaml
dataset:
  archive: crcns
  id: apl-1
  doi: 10.6080/K0SN074B
claims/aksenov-2026.yaml:14:# Code read: github.com/eddoubov/AssessingChanceinNeuroVascularInteractions, commit
claims/aksenov-2026.yaml:594:  - Open. Code claims were spot checked at commit cb6269c (lags 0 to 10, 240-sample windows, Lasso alpha 0.1, CMA threshold a/M divided again by M, 100 SI surrogates, PI threshold 0.3); the rest of the header's code notes were not re-read.
claims/alvarez-estevez-2022.yaml:22:# not in the extracted text, so no repository or commit was read. Every method below comes from
claims/andrews-2024.yaml:20:# Code read: https://github.com/braingeneers/AndrewsGengVoitiukEtAl_SourceCode at commit
claims/andrews-2024.yaml:175:  where: GitHub braingeneers/AndrewsGengVoitiukEtAl_SourceCode at commit 6865bf68cc3c8ea36a9b4f853b9248288fa1e52b,
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,40p claims/bruno-2017.yaml; python3 -c "import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:5000])"
```

```
# Claims for Bruno, Frost & Humphries (2017), eLife 6:e27342, "A spiral attractor network drives
# rhythmic locomotion", doi:10.7554/elife.27342, on CRCNS data set apl-1 (doi:10.6080/K0SN074B).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-08,
# protocol as stated in docs/protocol.md (Reader), version pilot-13.
#
# Text read: the version of record (PMC5546814, open access), as JATS XML flattened to text under
# paper/: main text, Materials and methods, and the legends of Figures 1 to 8 and of all twelve
# figure supplements. The paper has no other supplementary file. No PDF of the paper was supplied,
# and none was needed: no claim rests on a number shown only in a figure. The extraction garbles
# some formulas: the Gaussian width reads "σ = {median ISI in population}/12" (a square root may be
# lost) and the rotation period reads "ω = 2πbΔt"; the code settles the second (see below).
# The data set's description (paper/apl-1.data-description.txt) was read only to know what it
# holds; no claim comes from it.
#
# Code read: https://github.com/mdhumphries/AplysiaAttractorAnalysis, commit e5f28e98 (2018-07-11),
# MATLAB, linked from the paper's Data and code availability. Analysis/DataSet_Properties.m builds
# the spike-density functions and the PCA; Analysis/Classify_attractors/ holds the recurrence
# analysis (Analyse_by_Recurrence_Points.m, LocalLinearDynamics.m, recurrence_point_results_Viz.m),
# manifold comparisons (Are_sequential_attractors_the_same.m and _CommonAxes.m,
# Initial_Conditions.m), perturbations (Are_jumps_perturbations_or_transitions2.m), period change
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'))
p=s['properties']['claims']['items']['properties']
for k in p:
  if k not in ('id','statement','source','kind','quote','inferred','expected','statistics','criterion','depends_on','data'): print(k, json.dumps(p[k])[:400])
print(json.dumps(s['\$defs'],indent=0)[:3500])
print([k for k in s['properties']])"
```

```
where {"description": "For a claim with data `elsewhere`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.", "type": "string", "minLength": 1}
datasets {"description": "Only when the paper is tested on more than one dataset: the folder names of those this claim rests on.", "type": "array", "items": {"type": "string"}, "minItems": 1}
{
"expected": {
"type": "object",
"additionalProperties": false,
"required": [
"quantity",
"value"
],
"properties": {
"quantity": {
"type": "string"
},
"value": {
"type": "number"
},
"tolerance": {
"type": "number",
"minimum": 0
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "Mann\|Whole-brain calcium imaging" paper/10.1371-journal.pbio.2006732.txt | head; cd $TMPDIR/FlyLFM && grep -rn "100\b\|smooth" MatlabFiles/Preprocess/*.m | grep -i "highpass\|100ms\|10Hz" | head; ls MatlabFiles/Utils | head -50
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/FlyLFM/MatlabFiles && cat Utils/plotSpectrum.m Utils/PlotSpectraRegions.m Utils/MedFreq.m | head -100; head -60 MatlabFiles/MatlabICA/ChooseNumberComponents.m 2>/dev/null; head -80 MatlabICA/ChooseNumberComponents.m
```

```
params.Fs=50;
params.pad=2;

[mspectrum,f]=mtspectrumc(diff(TSo(:,633)),params);
figure
plot_vector(mspectrum,f,'l')

movingwin=[5 1];
[S,t,f]=mtspecgramc(diff(TSo(:,633)),movingwin,params);
figure
plot_matrix(S,t,f)

s=diff(TSo(:,633));

Fs = 50;                                   % Sampling Frequency
Fn = Fs/2;                                              % Nyquist Frequency
L = length(TSo(:,633));
FTs = fft(s)/L;
Fv = linspace(0, 1, fix(L/2)+1)*Fn;                     % Frequency Vector
Iv = 1:length(Fv);  
[... 84 more lines not kept]
```

**Agent**

Paper text is complete (version of record, all Methods and supplementary legends); code read at FlyLFM commit bd25fcf. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/aimon-2019.yaml",
 "content": "# Claims for Aimon, Katsuki, Jia, Grosenick, Broxton, Deisseroth, Sejnowski & Greenspan (2019),\n# PLoS Biology 17(2):e2006732, \"Fast near-whole-brain imaging in adult Drosophila during responses\n# to stimuli and behavior\", doi:10.1371/journal.pbio.2006732, on CRCNS data set fly-1\n# (doi:10.6080/K01J97ZN).\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# protocol as stated in docs/protocol.md (Reader), version pilot-20.\n#\n# Text read: the version of record (PMC6395010, open access), as JATS XML flattened to text under\n# paper/: main text, Methods, the legends of Figures 1 to 8, of S1 to S29 Figs and of S1 to S7\n# Movies. The supplementary figures, movies and S1 Data (the xlsx holding the numbers behind S2,\n# S7, S8, S14B and S14C, S22 and S23 Figs) were not supplied; their legends were read. No PDF was\n# supplied. The reference list is empty in the extracted text, so reference 26 (the two-photon data\n# of Mann and colleagues) cannot be identified from it. The paper reports no statistical test; its\n# numbers are means with SD or SEM, counts and medians, so no claim carries `statistics`.\n# The data set's description (paper/fly-1.data-description.txt) was read only to know what it holds.\n#\n# Data the paper used, as it reports them: head-fixed adult flies on an air-supported ball, imaged\n# with a light field microscope (20x NA 1.0 or 40x NA 0.8), reconstructed as volumes of 40 layers\n# 6 um apart at 3 or 6 um lateral sampling, up to 100 Hz for GCaMP6 and 200 Hz for ArcLight.\n# Behavior filmed at 100 Hz; walking, grooming and resting hand annotated; ball optic flow gives\n# turning left and right. Groups: pan-neuronal GCaMP6 (nsyb-Gal4, or Cha-Gal4 with GMR57C10-Gal4)\n# with puffs of odor (ethanol or apple cider vinegar) and flashes of UV (365 nm) light, N = 5 to 7;\n# pan-neuronal GCaMP6f during spontaneous behavior, N = 6 (5 for walk maps, 4 for groom maps); one\n# norpA fly; one Cha-Gal4 fly; TH-Gal4 flies (dopamine); TH-Gal4 with DDC-Gal4 flies; pan-neuronal\n# ArcLight (nsyb-Gal4, or Cha-Gal4 with GMR57C10-Gal4) with odor and light, N = 6 or 7; TH and DDC\n# ArcLight flies; pan-neuronal GFP controls; one fly with 470 nm flashes. The data set's folders\n# (AOL, GOL, GSB, TDGSB) hold reconstructed and preprocessed volumes, stimulus time series\n# (FlashOdor.mat), behavior time series convolved with a GCaMP6 kernel, template alignments and\n# PCA/ICA components; whether the norpA, Cha-Gal4 behavior, GFP and bead recordings are among them\n# is for the author to find.\n#\n# Code read: https://github.com/sophie63/FlyLFM, commit bd25fcf49cab49a668227d2619ca4c85d23e4301\n# (2023-04-26), linked from the Methods and Code availability. It holds MATLAB preprocessing\n# (MatlabFiles/Preprocess), the PCA/ICA (MatlabFiles/MatlabICA, A_ICAalaMelodic*.m), condition\n# maps (MatlabFiles/CompareConditions/AverageDifferencesMaps.m, AverageWalk.m), behavior scripts\n# (MatlabFiles/Behavior) and Jupyter notebooks that sort and plot components\n# (Notebooks/Utils/100106_for_turning_components.ipynb, 972Large_FlyLFMpaperOdorLight.ipynb and\n# others). The repository was also used for a later paper (eLife 2023), so not every file is this\n# paper's. Choices the code settles where the Methods are silent, used below:\n# - Condition maps (AverageDifferencesMaps.m): a time point is walk when the walk column of the\n#   behavior file exceeds a threshold (200 in the script), groom when the groom column exceeds 200\n#   and walk does not, rest otherwise; maps are per-voxel means per condition, subtracted. Turning\n#   left and right weights are the positive and negative parts of left minus right ball turning.\n# - Turning components (100106_for_turning_components.ipynb): each component time series is\n#   regressed (ordinary least squares) on the z-scored left and right turning regressors; the\n#   components whose coefficient exceeds 0.85 of the largest are taken; univariate R2 is printed.\n# - Lag between components: np.correlate(a, b, 'full'), the lag of its maximum times the sample\n#   interval (0.01 s in that notebook).\n# - Activity-related components (972Large_FlyLFMpaperOdorLight.ipynb): a component is kept when it\n#   has a main region, falls in fewer than five regions, has fewer than 200 connected objects in its\n#   z-mean map thresholded at 0.2 of its maximum, and was not rejected by hand (GoodICAnat).\n# The code does not hold the computation of the global Delta F/F correlation with walking, of the\n# photobleaching percentages, of the S25 Fig spectra or of the S14 Fig onset correlations; those\n# details are named as open in the criteria.\nschema_version: 2\npaper: doi:10.1371/journal.pbio.2006732\nclaims:\n- id: s2-psf-resolution\n  statement: The point spread function, measured with 2 um beads, widens with distance from the\n    focal plane, from 3.5 to 12 um laterally and 6 to 35 um axially with the 20x NA 1.0 objective,\n    and from 2 to 7 um laterally and 4 to 22 um axially with the 40x NA 0.8 objective.\n  source: Results, Imaging the near-whole brain of behaving adult Drosophila, paragraph 3; S2 Fig\n  quote: found that it widens with distance from the focal plane, varying from 3.5 to 12 μm laterally\n    and from 6 to 35 μm axially for 20x 1.0 NA objective and varying from 2 to 7 μm laterally and\n    from 4 to 22 μm axially for 40x 0.8 NA objective\n  data: elsewhere\n  where: The bead measurements are in the paper's S1 Data (PLOS Biology supplementary file); the\n    paper deposits no bead recordings in CRCNS fly-1.\n  expected:\n  - quantity: lateral FWHM range, 20x objective\n    value: 3.5\n    tolerance: 0.35\n    unit: um (lower bound; upper bound 12, tolerance 1.2)\n  - quantity: axial FWHM range, 20x objective\n    value: 6\n    tolerance: 0.6\n    unit: um (lower bound; upper bound 35, tolerance 3.5)\n  - quantity: lateral FWHM range, 40x objective\n    value: 2\n    tolerance: 0.2\n    unit: um (lower bound; upper bound 7, tolerance 0.7)\n  - quantity: axial FWHM range, 40x objective\n    value: 4\n    tolerance: 0.4\n    unit: um (lower bound; upper bound 22, tolerance 2.2)\n  criterion: Full width at half maximum of reconstructed beads, laterally and axially, against\n    distance from the focal plane (Methods, Imaging setup, paragraph 2; MatlabFiles/Calibration).\n    Reproduced when the smallest and largest widths for each objective and axis fall within the\n    reported ranges widened by 10% of each bound, and the width grows with distance.\n- id: methods-photobleaching\n  statement: Photobleaching decreased the fluorescence after 30 s by 13% (SD 9%, N = 12) for GCaMP6\n    and by 20% (SD 13%, N = 6) for ArcLight.\n  source: Methods, Imaging setup, paragraph 1\n  quote: Photobleaching led to a decrease in intensity after 30 seconds of 13% ( N = 12, SD = 9%)\n    for GCaMP6 and 20% ( N = 6, SD = 13%) for ArcLight\n  expected:\n  - quantity: mean decrease of intensity after 30 s, GCaMP6\n    value: 13\n    tolerance: 9\n    unit: percent\n  - quantity: mean decrease of intensity after 30 s, ArcLight\n    value: 20\n    tolerance: 13\n    unit: percent\n  criterion: Tolerances are the paper's SDs. Per fly, the mean fluorescence over the reconstructed\n    volume (before the detrending of the Methods, Analysis, paragraph 2), and the decrease as\n    1 minus the intensity 30 s later over the intensity at the start, averaged over flies. The\n    paper does not say where the 30 s start or how the intensity is taken at each end. Readings\n    (a) from the first frame; (b) from 5 s, after the discarded first seconds (Methods, Analysis,\n    paragraph 2); each with the intensity as one frame or as a 1 s mean. Which flies form N = 12\n    and N = 6 is not said; the readings are all GCaMP6 recordings in the data set and the 20x\n    ones only, and all ArcLight recordings. Reproduced when both means fall within tolerance under\n    one reading.\n- id: fig2c-stimulus-regions\n  statement: Puffs of odor and flashes of UV light evoke strong increases in specific brain parts;\n    light most strongly in the optic lobes, optic glomeruli and posterior slope, odor in the\n    antennal lobe and most dorsal neuropils (lateral horn, superior neuropils, mushroom body).\n  source: Results, Global activity during response to stimuli and behavior, paragraph 1; Figure 2C;\n    S5C, S6, S7 and S9 Figs\n  quote: the strongest responses to light involved the optic lobes, optical glomeruli, and\n    posterior slope, and the responses to odor involved the antennal lobe and most of the dorsal\n    neuropils including the lateral horn, superior neuropils, and the mushroom body\n  criterion: As the Methods (Analysis, paragraph 6) and S7 Fig legend define it, per fly and\n    stimulus the voxel mean of the preprocessed data in the 1 s after each stimulus onset minus the\n    1 s before, averaged in the large regions of the template (AL, CX, GNG, INP, LH, LX, MB, OL,\n    PENP, SNP, VMNP, VLNP; S7 Fig) using the data set's template alignment, then the median over\n    pan-neuronal GCaMP6 flies (N = 5 in S7 Fig). Reproduced when OL has the largest median increase\n    for light, and for odor the largest median increase is in AL, LH, SNP or MB with all four above\n    OL. The small-region version (S9 Fig C; optic glomeruli and posterior slope for light) is\n    reported as well. Whether the difference uses Delta F/F or the preprocessed values is not said;\n    both are shown.\n- id: s9-calcium-voltage-similar\n  statement: The global map of the response to stimuli is similar for calcium (GCaMP6) and voltage\n    (ArcLight) activity.\n  source: Results, Global activity during response to stimuli and behavior, paragraph 1; S5C and\n    S9 Figs\n  quote: The global map of the response to stimuli was similar for calcium (GCaMP6) and voltage\n    (ArcLight) activity\n  depends_on:\n  - fig2c-stimulus-regions\n  criterion: The paper shows the maps side by side and gives no measure of similarity, so the\n    measure is open. With the region responses of fig2c-stimulus-regions computed for the ArcLight\n    flies as well (sign flipped, Methods, Analysis, paragraph 2; N = 6 in S9 Fig C), the readings\n    are (a) the Spearman correlation across large regions of the GCaMP6 and ArcLight median\n    responses, positive at p < 0.05 for each stimulus; (b) the same region holding the largest\n    median response in both probes for each stimulus. Reproduced when both stimuli satisfy one\n    reading.\n- id: fig2a-walk-global-increase\n  statement: During spontaneous behavior the brain is more active on a global scale when the fly\n    walks than when it rests or grooms.\n  source: Results, Global activity during response to stimuli and behavior, paragraph 2; Figure 2A;\n    S5A and S8 Figs\n  quote: Most strikingly, the brain was more active on a global scale when the fly walked than when\n    it rested or groomed\n  criterion: Per pan-neuronal GCaMP6 behaving fly, the walk minus rest and groom minus rest maps\n    of AverageDifferencesMaps.m (walk, groom and rest time points from the hand-annotated behavior\n    columns, as in that script), averaged in the twelve large regions (S8 Fig, N = 5 for walk and\n    N = 4 for groom). Reproduced when the median over flies of walk minus rest is positive in at\n    least 10 of the 12 large regions and exceeds the median groom minus rest in at least 10 of\n    them. The paper does not fix the count meant by \"global scale\"; the stricter reading, all 12\n    regions, is shown too, and the walk threshold of the script is a value chosen per file\n    (\"plot and choose a threshold\"), so any value separating the annotated levels is used.\n- id: walk-global-r2\n  statement: Global activity (average Delta F/F) is correlated with walking, R2 = 0.37 +/- 0.19\n    (mean +/- SD, N = 6 pan-neuronal flies).\n  source: Results, Global activity during response to stimuli and behavior, paragraph 2\n  quote: global activity (average ΔF/F) was correlated with walking (R 2 = 0.37 +/− 0.19, average +/−\n    STD, N = 6)\n  expected:\n  - quantity: mean R2 of global Delta F/F with walking, pan-neuronal GCaMP6\n    value: 0.37\n    tolerance: 0.19\n  criterion: Tolerance is the paper's SD. Per fly, the mean Delta F/F over brain voxels at each\n    time point, and R2 of an ordinary least-squares fit to the walking time series (the R2 the\n    code computes elsewhere with fitlm and LinearRegression.score). The walking regressor is not\n    fixed by the paper or code. Readings (a) the hand-annotated walk column of the behavior file,\n    already convolved with the GCaMP6 kernel; (b) the ball forward speed column; (c) the sum of\n    the three ball columns, as the notebooks build Walk. Flies are the six pan-neuronal GCaMP6\n    behaving flies; if the data set holds more, all subsets of six are not tried, all of them are\n    used and the count reported. Reproduced when the mean falls within tolerance under one reading.\n- id: norpa-walk-increase\n  statement: A visually impaired norpA mutant fly also shows a global increase of activity during\n    walking compared with rest, so the increase is linked to walking and not to optic flow.\n  source: Results, Global activity during response to stimuli and behavior, paragraph 2; S5A Fig;\n    S4 Movie\n  quote: we repeated the experiment with a visually impaired norpA mutant fly and again found a\n    global increase during walking in comparison with rest\n  depends_on:\n  - fig2a-walk-global-increase\n  criterion: The walk minus rest measure of fig2a-walk-global-increase, on the norpA fly.\n    Reproduced when it is positive in at least 10 of the 12 large regions.\n- id: groom-local-activation\n  statement: During grooming activation is only local, in the region of the saddle, wedge and\n    antennal mechanosensory and motor center, in four of five flies.\n  source: Results, Global activity during response to stimuli and behavior, paragraph 2; Figure 2A\n    (arrows); S8 and S9 Figs\n  quote: In contrast, we found only local activation in the region of the saddle, wedge, and\n    antennal mechanosensory and motor center (in four out of five flies) during grooming\n  expected:\n  - quantity: flies with local grooming activation in SAD, WED or AMMC\n    value: 4\n    tolerance: 0\n    unit: flies of 5\n  criterion: Per fly with grooming, the groom minus rest map of AverageDifferencesMaps.m averaged\n    in the small regions of the template (S9 Fig A). A fly counts when SAD, WED or AMMC is among\n    the three small regions with the largest groom minus rest increase and that increase exceeds\n    the median over small regions by more than it does in the walk minus rest map. The paper\n    names no measure of \"local\", so this is fixed here; the reading with the single largest\n    region in SAD, WED or AMMC is shown too. S8 Fig has N = 4 groom flies and the text five; the\n    count is reported over the flies with grooming in the data set, and the claim holds when all\n    but at most one show it.\n- id: cha-walk-r2\n  statement: With GCaMP6f in cholinergic neurons (Cha-Gal4) global activity also increases with\n    walking, R2 = 0.49 for the correlation of average Delta F/F with walk.\n  source: Results, Global activity during response to stimuli and behavior, paragraph 2; S5A Fig;\n    S5 Movie\n  quote: We also found a global increase when GCaMP6f was expressed in cholinergic neurons ... (R 2 =\n    0.49 for the correlation of average ΔF/F with walk)\n  depends_on:\n  - walk-global-r2\n  expected:\n  - quantity: R2 of global Delta F/F with walking, Cha-Gal4 fly\n    value: 0.49\n    tolerance: 0.049\n  criterion: As walk-global-r2, on the Cha-Gal4 behaving fly, under the same readings.\n- id: th-walk-locked\n  statement: In dopamine neurons (TH-Gal4) activity shows a strong large-scale increase tightly\n    locked with walking, with little activity during rest or grooming apart from the mushroom body\n    area; most dopaminergic components are strongly correlated with walking.\n  source: Results, Global activity during response to stimuli and behavior, paragraph 2; Figure 2A;\n    Figure 6A; S5A and S19 Figs\n  quote: When GCaMP6f was expressed in dopamine neurons only ... we observed a strong large-scale\n    increase of activity tightly locked with walking. We also found surprisingly little activity\n    during resting or grooming, apart from the mushroom body area\n  depends_on:\n  - walk-global-r2\n  - fig2a-walk-global-increase\n  criterion: On the TH-Gal4 behaving flies, (1) the walk minus rest measure of\n    fig2a-walk-global-increase positive in at least 10 of 12 large regions; (2) R2 of global\n    Delta F/F with walking (walk-global-r2, same readings) above the pan-neuronal mean; (3) for the\n    data set's activity-related components, R2 with the walking regressor above 0.1 for more than\n    half of them (Figure 6A legend, \"most components are strongly correlated\"; the 0.1 is the\n    correlation threshold the paper uses in S14 Fig B, taken here as a standard choice). The paper\n    gives no number, so (2) and (3) are fixed here. Reproduced when (1) and (3) hold; (2) is\n    reported. The mushroom body exception is reported as the MB groom minus rest and rest-period\n    mean against the other regions.\n- id: thddc-background-activity\n  statement: With GCaMP6f in both dopamine and serotonin neurons (TH-Gal4 and DDC-Gal4) the\n    increase with walking is also seen, with more background activity unrelated to behavior.\n  source: Results, Global activity during response to stimuli and behavior, paragraph 2; S5A Fig;\n    S7 Movie\n  quote: This increase was observed in flies expressing GCaMP6f in both dopamine and serotonin\n    neurons ( TH-Gal4 and DDC-Gal4 ), but in that case, we also observed more background activity\n    unrelated to behavior\n  depends_on:\n  - th-walk-locked\n  criterion: On the TH and DDC GCaMP6 flies, walk minus rest positive in at least 10 of 12 large\n    regions, and R2 of global Delta F/F with walking (walk-global-r2 readings) lower than in the\n    TH-Gal4 flies, the unexplained variance standing for background activity unrelated to\n    behavior. The paper gives no measure; this one is fixed here.\n- id: fig2b-turning-antisymmetric\n  statement: Comparing turning left with turning right gives antisymmetric patterns in the ventral\n    areas (posterior slope, gnathal ganglia) and the lateral superior protocerebrum in all flies,\n    with strong variability between flies.\n  source: Results, Global activity during response to stimuli and behavior, paragraph 3; Figure 2B;\n    S5B Fig\n  quote: Although there was a strong variability from fly to fly that will need to be characterized\n    in future studies, we observed antisymmetric patterns in the ventral areas and in the lateral\n    superior protocerebrum (as indicated by the arrows) in all flies\n  criterion: Per behaving pan-neuronal fly (N = 6 in S9 Fig B), the turning left minus turning\n    right map of AverageDifferencesMaps.m, averaged in the small regions of each hemisphere. The\n    pattern counts as antisymmetric in a region pair when the left-hemisphere and\n    right-hemisphere values have opposite signs. The paper names no measure, so this one is fixed\n    here. Reproduced when in every fly at least one of PS, GNG (if imaged) and SLP has opposite\n    signs in the two hemispheres. The code takes left minus right as columns 1 and 2 of the\n    behavior file, while the data description puts forward speed in column 1, right in 2 and left\n    in 3; the data description's columns are used, and the code's as a variant.\n- id: fig4-components-match-anatomy\n  statement: Most PCA/ICA functional maps match anatomical structures, with subneuropil regions\n    recognizable (protocerebral bridge glomeruli, ellipsoid body rings, fan-shaped body layers),\n    and some maps match neuron types (alpha/beta, alpha'/beta' and gamma Kenyon cells, antennal\n    lobe projection neurons, transmedullar neurons).\n  source: Results, Source-extraction algorithm reveals functional maps at the subneuropil level,\n    paragraphs 2 and 3; Figure 4\n  quote: Even though PCA and ICA are mathematical algorithms that make minimal assumptions about the\n    brain, most functional maps matched well with anatomical structures\n  criterion: On the components the data set holds for the pan-neuronal GCaMP6 flies (or extracted\n    as in the Methods, Analysis, paragraph 9, with ICAalaMelodic), maps thresholded at z = 3 and\n    sorted by main region with the template alignment (Methods). Reproduced when, in the fly of\n    Figure 4, components are found whose thresholded maps lie within single protocerebral bridge\n    glomeruli, ellipsoid body rings and fan-shaped body layers, and others span alpha and beta\n    lobes, alpha' and beta' lobes, the gamma lobe, and one AL glomerulus with calyx and LH. The\n    judgement is visual, as in the paper; \"most\" is checked as more than half of activity-related\n    components having their main region holding the largest share of their thresholded map.\n- id: s14-stimulus-components\n  statement: Components responding to the onset or offset of light are mostly in the optic lobe,\n    and components responding to puffs of odor are mostly in the antennal lobe, lateral horn and\n    mushroom body.\n  source: Results, Extracted sources' time series retrieve known physiology, paragraph 1; S14,\n    S15 and S16 Figs\n  quote: Most of the components responding to the onset and/or offset of light were in the optic\n    lobe [ 20 ] ( S14 and S15 Figs). In contrast, components responding to puffs of odors were\n    mostly in the antennal lobe, the lateral horn, and the mushroom body\n  criterion: As S14 Fig B legend gives it, per pan-neuronal GCaMP6 fly with stimuli (N = 5),\n    components correlated with the onset of UV light or of odor with correlation coefficient\n    above 0.1, counted per large region by main region and normalized by the region with the most,\n    then the median over flies. The onset regressor is the stimulus onset convolved with a GCaMP6\n    kernel (S14 Fig C legend). Whether onsets are single samples or the stimulus on-periods is not\n    said; both are shown. Reproduced when OL has the largest median for light and AL, LH and MB\n    are among the three largest for odor; partially reproduced when OL holds for light and two of\n    AL, LH and MB for odor.\n- id: s14c-pn-components\n  statement: Components likely from antennal lobe projection neurons (spanning an AL glomerulus,\n    the calyx and the lateral horn) are spontaneously active without odor, and some become more\n    active when odor is presented.\n  source: Results, Extracted sources' time series retrieve known physiology, paragraph 1; S14C and\n    S16A Figs\n  quote: Components likely representing the activity of antennal projection neurons were\n    spontaneously active in the absence of odor, but some of them became more active when the odor\n    was presented\n  depends_on:\n  - s14-stimulus-components\n  criterion: Components whose thresholded maps lie in all three of AL, MB calyx and LH (S14 Fig C\n    legend), correlated with odor onset convolved with the GCaMP6 kernel. Reproduced when such\n    components exist, at least one has correlation above 0.1 (the threshold of S14 Fig B), and\n    their variance outside odor periods is at least half their variance overall (fixed here as\n    the measure of spontaneous activity, which the paper does not define).\n- id: s17-walking-components\n  statement: Components in the lateral protocerebrum, posterior slope, AMMC, saddle and\n    protocerebral bridge are strongly active when the fly walks.\n  source: Results, Extracted sources' time series retrieve known physiology, paragraph 2; S17 Fig\n  quote: regions in the lateral protocerebrum, the posterior slope, the antennal mechanosensory and\n    motor center (AMMC), the saddle, and the protocerebral bridge were strongly active when the fly\n    walked\n  criterion: In the behaving pan-neuronal GCaMP6 flies, univariate least-squares R2 of each\n    activity-related component on the walking regressor (as the notebooks fit behavior, with\n    sklearn LinearRegression); the components with the largest R2 (top 10%, a standard choice the\n    paper leaves open) sorted by main small region. Reproduced when components in at least four\n    of the five named areas (VLP or SLP for lateral protocerebrum, PS, AMMC, SAD, PB) are among\n    them.\n- id: fig5-turning-components-r\n  statement: Some walking-related components are strongly correlated with turning left or right,\n    with Pearson R = 0.63 +/- 0.16 (N = 12 cyan or yellow components) and 0.59 +/- 0.20 (N = 8\n    blue or red, inverted V-shaped components).\n  source: Results, Extracted sources' time series retrieve known physiology, paragraph 2; Figure 5\n  quote: Some of these walking-related components were strongly correlated with turning left or\n    right (see Fig 5 ; Pearson's R = 0.63 ± 0.16, mean ± SD, N = 12 cyan or yellow components, and\n    Pearson's R = 0.59 ± 0.20, mean ± SD, N = 8 blue or red components)\n  expected:\n  - quantity: mean Pearson R with turning, cyan or yellow (claw-like) components\n    value: 0.63\n    tolerance: 0.16\n  - quantity: mean Pearson R with turning, blue or red (inverted V) components\n    value: 0.59\n    tolerance: 0.2\n  criterion: Tolerances are the paper's SDs. Turning regressors are the ball optic flow left and\n    right convolved with a GCaMP6 kernel (Methods, Analysis, paragraph 11). As in\n    100106_for_turning_components.ipynb, each component is regressed on the z-scored left and\n    right regressors and those with a coefficient above 0.85 of the largest for a side are taken;\n    R is the Pearson correlation with the regressor of its side. Which taken components are cyan\n    or yellow (fine claw-like dorsal neurites) and blue or red (inverted V) is judged from their\n    maps, as in the Figure 5 legend. Pan-neuronal GCaMP6 behaving flies. Readings for how many\n    components per fly and side: (a) the 0.85 rule; (b) the top one of each shape per side per\n    fly (Figure 5 shows \"components among the six most correlated\"). Reproduced when both means\n    fall within tolerance under one reading.\n- id: fig5-v-precedes-lag\n  statement: The V-shaped components always precede the other component correlated with turning\n    toward the same direction, with a cross-correlation peak at 68 ms for GCaMP6f (SEM 11 ms,\n    N = 6 pairs).\n  source: Results, Extracted sources' time series retrieve known physiology, paragraph 2; S18 Fig B\n  quote: the V-shaped components always preceded the other component correlated with turning toward\n    the same direction—the peak of the cross-correlation function was at 68 ms for GCaMP6F (SEM =\n    11 ms, N = 6 pairs of components)\n  depends_on:\n  - fig5-turning-components-r\n  expected:\n  - quantity: mean lag of cross-correlation peak, V-shaped before claw-like component\n    value: 68\n    tolerance: 11\n    unit: ms\n  criterion: Tolerance is the paper's SEM. For each pair (a V-shaped and a claw-like component of\n    the same side in one fly, from fig5-turning-components-r), the cross-correlation\n    np.correlate(a, b, 'full') of the two component time series and the lag of its maximum times\n    the sample interval of the recording, as in 100106_for_turning_components.ipynb. Reproduced\n    when the mean lag is within tolerance and every pair has the V-shaped component leading.\n- id: s18-cha-turning-lag\n  statement: Similar turning components are found with a Cha-Gal4 driver, with an average\n    cross-correlation peak time of 80 ms, suggesting the neurons are cholinergic.\n  source: Results, Extracted sources' time series retrieve known physiology, paragraph 2; S18 Fig\n  quote: we found similar components when using a Cha-Gal4 driver instead of a pan-neuronal driver\n    (average cross-correlation peak time was 80 ms), which suggests that those neurons are\n    cholinergic\n  depends_on:\n  - fig5-v-precedes-lag\n  expected:\n  - quantity: mean lag of cross-correlation peak, Cha-Gal4 fly\n    value: 80\n    tolerance: 8\n    unit: ms\n  criterion: As fig5-turning-components-r and fig5-v-precedes-lag on the Cha-Gal4 behaving fly.\n    Reproduced when inverted V and claw-like components correlated with each turning side are\n    found and the mean lag is within tolerance.\n- id: fig6b-ppl1-match\n  statement: Some dopaminergic (TH-Gal4) component maps have unequivocal anatomical counterparts;\n    the first three match processes of PPL1 neurons innervating mushroom body vertical lobe\n    compartments.\n  source: Results, Restricted drivers' functional maps match single neuron's anatomy, paragraph 1;\n    Figure 6B\n  quote: the first three maps matched well with the anatomy of processes from dopaminergic PPL1\n    neurons innervating mushroom body vertical lobe compartments\n  criterion: On the TH-Gal4 fly of Figure 6 (S6 Movie data), components whose thresholded maps lie\n    in single compartments of the MB vertical lobe (alpha or alpha' lobe) are found, judged\n    visually against the template alignment as in the paper. Reproduced when at least three such\n    components exist.\n- id: s22-component-counts\n  statement: An average of 174 (SD 68, N = 12) activity-related components is extracted from GCaMP6\n    recordings and 54 (SD 14, N = 6) from ArcLight recordings, fewer per brain region for ArcLight.\n  source: Results, Components from pan-neuronal voltage recordings, paragraph 1; S22 Fig\n  quote: we extracted an average 174 (STD = 68, N = 12) activity-related components (i.e., not\n    noise or movement artifacts as detailed in the Methods section) from GCaMP6 recordings and 54\n    (STD = 14, N = 6) from ArcLight recordings\n  expected:\n  - quantity: mean activity-related components per GCaMP6 recording\n    value: 174\n    tolerance: 68\n  - quantity: mean activity-related components per ArcLight recording\n    value: 54\n    tolerance: 14\n  criterion: Tolerances are the paper's SDs. Counted on the components the data set holds, or\n    extracted as in the Methods (Analysis, paragraph 9; twice the components at the 45 degree\n    shoulder of the log singular value spectrum, FastICA), keeping those with fewer than five\n    regions and fewer than 200 objects as in 972Large_FlyLFMpaperOdorLight.ipynb. The hand\n    rejection cannot be repeated; readings (a) the data set's components as deposited, if they\n    are the kept ones; (b) the automatic filter alone. Which recordings form N = 12 is not said\n    (GOL and GSB folders hold more pan-neuronal GCaMP6 flies); readings are all pan-neuronal\n    GCaMP6 flies and those with stimuli only. Reproduced when both means fall within tolerance\n    under one reading and the ArcLight mean is lower.\n- id: s23-arclight-components-similar\n  statement: ArcLight components resemble those of GCaMP6; optic lobe components respond to light\n    onset or offset with habituation, posterior slope components peak at light onsets, and\n    antennal lobe, lateral horn and mushroom body components respond to odor.\n  source: Results, Components from pan-neuronal voltage recordings, paragraph 1; Figure 7; S23 Fig\n  quote: in the optic lobe, some components responded to the onset and/or offset of light, with\n    various degrees of habituation. In the posterior slope, we found peaks at the onsets of light\n    ... Finally, we found components in the antennal lobe, lateral horn, and mushroom body\n    responding to odor\n  depends_on:\n  - s14-stimulus-components\n  criterion: The measure of s14-stimulus-components on the pan-neuronal ArcLight flies (N = 6,\n    S23 Fig), sign flipped. Reproduced when OL has the largest median for light, a PS component\n    correlated with light onset exists in at least one fly, and at least one of AL, LH and MB\n    has components correlated with odor onset in the median fly.\n- id: fig8-nodulus-pb-switches\n  statement: ArcLight recordings show slow spontaneous switches between up and down activity\n    states in components in one nodulus and the contralateral protocerebral bridge, in all flies\n    examined, not seen in GFP controls.\n  source: Results, Components from pan-neuronal voltage recordings, paragraph 2; Figure 8 and its\n    legend; S24 Fig\n  quote: One clear difference between voltage and calcium was the presence in the ArcLight data of\n    slow, spontaneous switches between the up and down levels of activity for components in a\n    nodulus and contralateral part of the protocerebral bridge\n  criterion: Per pan-neuronal ArcLight fly (four in Figure 8), components whose thresholded maps\n    cover one nodulus and the contralateral PB. A switch is judged as in S24 Fig, by the left\n    minus right difference of the two sides' time series showing asynchronous steps; the paper\n    gives no step detector, so a step is taken as a change of the 5 s running median larger than\n    2 SD of the time series (fixed here). Reproduced when every ArcLight fly with an imaged\n    central complex has such a component pair with at least one step, and the same masks applied\n    to GFP controls, if the data set holds them, show none.\n- id: s25-spontaneous-spectra\n  statement: In a GMR57C10-Gal4 and Cha-Gal4 ArcLight fly, antennal lobe and lateral horn components\n    show slow oscillations (peak of the averaged power spectrum 1.6 Hz; 80% of cumulative power by\n    3.6 Hz), while protocerebral bridge and ellipsoid body components have faster ongoing activity\n    (80% only by 8.6 Hz).\n  source: Results, Components from pan-neuronal voltage recordings, paragraph 2; S25 Fig legend\n  quote: Note the slow oscillations in the antennal lobe and lateral horn (peak frequency of the\n    average power spectrum smoothed over 50 points is 1.6 Hz). The cumulative power spectrum\n    reaches 80% at 3.6 Hz for those components but only at 8.6 Hz for components with faster\n    ongoing activity\n  expected:\n  - quantity: peak frequency, AL and LH components\n    value: 1.6\n    tolerance: 0.16\n    unit: Hz\n  - quantity: frequency at 80% cumulative power, AL and LH components\n    value: 3.6\n    tolerance: 0.36\n    unit: Hz\n  - quantity: frequency at 80% cumulative power, PB and EB components\n    value: 8.6\n    tolerance: 0.86\n    unit: Hz\n  criterion: On the GMR57C10-Gal4 and Cha-Gal4 ArcLight fly, components with main region AL or LH,\n    and those in PB or EB, chosen by map. Power spectrum of each component time series, averaged\n    over the components of a group and smoothed over 50 points (S25 Fig legend). The estimator is\n    not given; readings (a) squared FFT magnitude; (b) the multitaper spectrum the code uses\n    elsewhere (mtspectrumc, plotSpectrum.m), with or without differencing the series first as\n    there. Which fly of the several of that genotype is meant is open; each is tried. Reproduced\n    when all three values fall within tolerance under one reading.\n- id: s28-fast-activity\n  statement: After subtracting the data smoothed over 100 ms (keeping activity above 10 Hz), all\n    GCaMP6f data sets (N = 7) keep some activity-related components, and four of seven ArcLight\n    flies have at least one.\n  source: Results, Comparison of light field imaging to other techniques, paragraph 2; S28 Fig\n  quote: All GCaMP6f data sets ( N = 7) maintained some activity-related components (e.g., S28 Fig )\n    that could be different in different flies. When we did the same analysis with ArcLight data,\n    four out of seven flies had at least one activity-related component\n  expected:\n  - quantity: GCaMP6f data sets with fast activity-related components\n    value: 7\n    tolerance: 0\n    unit: of 7\n  - quantity: ArcLight flies with at least one fast activity-related component\n    value: 4\n    tolerance: 0\n    unit: of 7\n  criterion: Preprocessed data minus a 100 ms box average (Results, same paragraph), then the\n    PCA/ICA of the Methods (Analysis, paragraph 9) and the automatic artifact filter of\n    s22-component-counts; activity-related is otherwise a hand judgement (Methods), so components\n    passing the automatic filter whose map lies in neuropil are counted. Reproduced when all\n    GCaMP6f sets and between three and five ArcLight flies (count tolerance of one, as the hand\n    step cannot be repeated) have at least one.\n- id: s27-two-photon-comparison\n  statement: The PCA/ICA pipeline applied to two-photon data of Mann and colleagues (1 Hz) gives\n    23 activity-related components, eight interpretable as cell bodies, the others with spatial\n    distributions like the light field components.\n  source: Results, Comparison of light field imaging to other techniques, paragraph 1; S27 Fig\n  quote: Out of a total of 23 activity-related components (compared to an average of 174 for our\n    light field recordings, as described above), eight could be interpreted as cell bodies\n  data: elsewhere\n  where: Two-photon data of reference 26 (Mann and colleagues); the extracted text gives no\n    archive or identifier, and the reference list is missing from it.\n  expected:\n  - quantity: activity-related components, two-photon data\n    value: 23\n    tolerance: 2.3\n  - quantity: components interpreted as cell bodies\n    value: 8\n    tolerance: 0.8\n- id: methods-th-ddc-arclight-spikes\n  statement: Single-trial ArcLight time series have enough signal to noise to detect graded\n    potentials and spike-like signals, particularly clear with a TH-Gal4 and DDC-Gal4 driver.\n  source: Results, Components from pan-neuronal voltage recordings, paragraph 3; Figure 7; S26 Fig\n  quote: Spike-like signals were particularly clear in a more restricted driver for dopamine and\n    serotonin neurons (i.e., TH-Gal4 and Dopa-decarboxylase or DDC-Gal4 ), as shown in S26 Fig\n  criterion: The paper shows example traces only. On the TH and DDC ArcLight flies, reproduced\n    when components show transients rising within 0.1 s (the ArcLight rise time the Discussion,\n    Temporal resolution, reports) to more than 3 SD of their baseline, at least ten times per\n    recording. The thresholds are fixed here as the paper gives none.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'EOF'
import re
p='claims/aimon-2019.yaml'
s=open(p).read()
old=s[s.index("  expected:\n  - quantity: lateral FWHM range, 20x objective"):s.index("  criterion: Full width")]
new="  expected:\n"
for q,lo,hi in [("lateral FWHM, 20x objective",3.5,12),("axial FWHM, 20x objective",6,35),("lateral FWHM, 40x objective",2,7),("axial FWHM, 40x objective",4,22)]:
    for b,v in (("smallest",lo),("largest",hi)):
        new+=f"  - quantity: {b} {q}\n    value: {v}\n    tolerance: {round(v*0.1,2)}\n    unit: um\n"
s=s.replace(old,new)
s=s.replace("toward the same direction—the peak","toward the same direction ... the peak")
open(p,'w').write(s)
EOF
grep -n "—\|rather" claims/aimon-2019.yaml; python tools/claims_check.py claims/aimon-2019.yaml paper/10.1371-journal.pbio.2006732.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd claims && sed -i 's/components per fly and side: (a)/components per fly and side, (a)/; s/    the same direction—the peak/    the same direction ... the peak/' aimon-2019.yaml && grep -nE ": .*: |—|rather" aimon-2019.yaml | grep -v "^[0-9]*:#" ; cd .. && python tools/claims_check.py claims/aimon-2019.yaml paper/10.1371-journal.pbio.2006732.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 55,100p claims/aimon-2019.yaml
```

```
schema_version: 2
paper: doi:10.1371/journal.pbio.2006732
claims:
- id: s2-psf-resolution
  statement: The point spread function, measured with 2 um beads, widens with distance from the
    focal plane, from 3.5 to 12 um laterally and 6 to 35 um axially with the 20x NA 1.0 objective,
    and from 2 to 7 um laterally and 4 to 22 um axially with the 40x NA 0.8 objective.
  source: Results, Imaging the near-whole brain of behaving adult Drosophila, paragraph 3; S2 Fig
  quote: found that it widens with distance from the focal plane, varying from 3.5 to 12 μm laterally
    and from 6 to 35 μm axially for 20x 1.0 NA objective and varying from 2 to 7 μm laterally and
    from 4 to 22 μm axially for 40x 0.8 NA objective
  data: elsewhere
  where: The bead measurements are in the paper's S1 Data (PLOS Biology supplementary file); the
    paper deposits no bead recordings in CRCNS fly-1.
  expected:
  - quantity: smallest lateral FWHM, 20x objective
    value: 3.5
    tolerance: 0.35
    unit: um
  - quantity: largest lateral FWHM, 20x objective
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/id: methods-th-ddc-arclight-spikes/id: s26-thddc-arclight-spikes/' claims/aimon-2019.yaml && python tools/claims_check.py claims/aimon-2019.yaml paper/10.1371-journal.pbio.2006732.txt && git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/aimon-2019.yaml`. The quote checker passes it: 27 claims, 27 quotes, 0 problems. Nothing is committed.

**Text read:** the version of record (PMC6395010), as flattened JATS XML. That covers the main text, Methods, the Fig 1 to 8 legends and the legends of S1 to S29 Figs and S1 to S7 Movies. The supplementary figure images, the movies and S1 Data (the xlsx of underlying numbers) were not supplied. Since no claim depends on a value found only in those files, I went ahead. No PDF was supplied.

**Code read:** github.com/sophie63/FlyLFM at commit bd25fcf. It settles several details the Methods leave out:
- **Behaviour classes:** walk, groom and rest are defined by thresholds on the behaviour columns (`AverageDifferencesMaps.m`).
- **Turning components:** each component is regressed on z-scored left and right regressors, and those with a coefficient above 0.85 of the largest are kept (`100106_for_turning_components.ipynb`).
- **Lag:** the peak of `np.correlate` between two component time series.
- **Component filter:** fewer than 5 regions, fewer than 200 objects, plus a hand pass (`972Large_FlyLFMpaperOdorLight.ipynb`).

**Claims:** 27, all with quotes.
- **Statistics:** none. The paper reports no statistical test, only means with SD or SEM, counts and medians.
- **Expected values:** 13 claims have them (PSF ranges, photobleaching, R² for walking in 6 pan-neuronal flies and in the Cha-Gal4 fly, turning R, the 68 ms and 80 ms lags, component counts, S25 spectra, S28 counts, two-photon counts, 4 of 5 grooming flies). Where the paper gives an SD or SEM I used it as the tolerance; otherwise 10%.
- **Criteria:** 25 claims have one. The two-photon claim is settled by its numbers alone, and the PSF claim also has a criterion.
- **Data elsewhere:** two claims. The PSF beads are in S1 Data. The two-photon data are from reference 26, Mann and colleagues.

**Details the paper leaves open, and the readings named:**
- **Walking regressor for the global ΔF/F R² (0.37, and 0.49 for Cha-Gal4):** the hand-annotated walk column, the ball forward speed, or the sum of the ball columns. Which flies make up N = 6 is also not said.
- **Photobleaching:** the 30 s counted from the first frame or from 5 s (after the discarded seconds), and the intensity as one frame or a 1 s mean. Which recordings make up N = 12 and N = 6 is also not said.
- **Component counts (N = 12 and N = 6):** the deposited components or the automatic filter alone, and all GCaMP6 flies or only those with stimuli.
- **Turning components:** the 0.85 rule, or the top component of each shape per side.
- **Stimulus onset regressor:** a single onset sample or the whole on-period, and ΔF/F or the preprocessed values.
- **S25 spectra:** squared FFT or a multitaper estimate, with or without differencing the series, and which fly of that genotype is meant.
- **Behaviour columns:** the code takes columns 1 and 2 as left and right, but the data description puts forward speed in column 1, right in 2 and left in 3. The criterion uses the data description, with the code's version as a variant.
- **Qualitative claims:** the paper gives no measure for "global scale", "local", "antisymmetric", "similar", "spontaneously active", "switches" or "spike-like". For these I fixed counts or thresholds in the criteria and labelled each as my choice, not the paper's. This covers 10 of 12 regions, the top 3 small regions, sign opposition between hemispheres, the Spearman correlation or same-top-region test, the 0.1 correlation threshold (borrowed from S14B), and the step and transient detectors.

**Missing from the paper:**
- **References:** the reference list is empty in the extracted text, so reference 26 and where its data live cannot be identified.
- **Supplementary files:** S1 Data and the supplementary figure images were not supplied.
- **Code:** it does not contain the global R² computation, the photobleaching percentages, the S14 onset correlations or the S25 spectra. Those details are recorded as open in the criteria.
- **A count conflict:** the grooming result says 4 of 5 flies in the text, but S8 Fig has N = 4.

## End of run

27 turns, 5 minutes, $2.08 at API prices, result: success.
