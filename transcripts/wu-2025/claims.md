# wu-2025 · claims · run 52197134240

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; ls -la paper; ls claims | wc -l; ls claims | grep wu; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^## /{p=0} /^##+ .*[Rr]eader/{p=1} p' docs/protocol.md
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
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 paper/10.1073-pnas.2410768122.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29001 paper/10.1073-pnas.2410768122.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +57001 paper/10.1073-pnas.2410768122.txt; which pdftotext; cat papers/datasets/wu-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; python - <<'E'
for m in ('pypdf','fitz','pdfplumber','PyPDF2','pdfminer'):
    try: __import__(m); print(m,'ok')
    except Exception as e: print(m,e)
E
head -c 1000 *.txt | tail -c 300; which mutool pdftoppm gs
```

```
Exit code 1
pypdf No module named 'pypdf'
fitz No module named 'fitz'
pdfplumber No module named 'pdfplumber'
PyPDF2 No module named 'PyPDF2'
pdfminer No module named 'pdfminer'
 with some stimuli, this perceptual reversal does not occur, revealing a broken time reversal symmetry. This research identifies conditions for breaking time reversal symmetry in animal motion percepts as well as in analytical and computational models for motion estimation. The results show how this
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2410768122.supp-pnas.2410768122.sapp.pdf",
 "pages": "1-15"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -m venv $TMPDIR/pdfenv && $TMPDIR/pdfenv/bin/pip install -q pymupdf 2>&1 | tail -3; mkdir -p $TMPDIR/supp; cat > $TMPDIR/ex.py <<'E'
import fitz,sys
d=fitz.open(sys.argv[1]); out=sys.argv[2]
t=''
for i,p in enumerate(d):
    t+=f'\n=== page {i+1}\n'+p.get_text()
    p.get_pixmap(dpi=130).save(f'{out}/p{i+1:02d}.png')
open(out+'/supp.txt','w').write(t); print(len(d),len(t))
E
$TMPDIR/pdfenv/bin/python -I $TMPDIR/ex.py paper/*.pdf $TMPDIR/supp && head -c 30000 $TMPDIR/supp/supp.txt; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement PDF had no text version, so I extracted it with a PDF library installed in a temporary directory. It has 26 pages, and I'm reading it now.

**Agent calls Bash**

```bash
head -c 25000 $TMPDIR/supp/supp.txt
```

```
=== page 1
 
1 
Supporting Information Appendix 
 
 
Supplemental Figure S1. Stationary contrast stimuli that elicit motion percepts in humans. 
A. Peripheral drift illusion. When this stimulus is observed in the periphery of the visual 
field (i.e., not looking directly at it), it appears to rotate slowly clockwise. Adapted from 
(1). 
B. Snake illusion. When humans observe this stationary pattern, the wheels appear to rotate 
in different directions. This percept is enhanced when the eyes move. Adapted from (2). 
 
 

=== page 2
 
2 
 
Supplemental Figure S2. Additional stimuli that cause time reversal symmetry breaking in flies. 
[... 990 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +25001 $TMPDIR/supp/supp.txt | head -c 26000; grep -n -i 'github\|code\|zenodo' $TMPDIR/supp/supp.txt paper/*.txt | cut -c1-300
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement names a code repository. It also holds the behavioural data, so I'll clone it without file contents and open only the code.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q --filter=blob:none --no-checkout https://github.com/ClarkLabCode/TimeReversalSymmetry trs 2>&1 | tail -3; cd trs && git log --format='%H %ad %s' | head; git ls-tree -r --name-only HEAD | head -150; git ls-tree -r --name-only HEAD | wc -l
```

```
7ebd6d636450402f3fb243738fcbc12748122eb1 Tue Feb 25 17:11:12 2025 -0500 update
8b63cd9efd1f645a418b603b5b9878937adc3cc6 Fri Jan 24 21:16:22 2025 -0800 rename figure folders
7625b576ee2b102ec91bb4b055e1eae1b89a6f63 Fri Jan 24 21:09:58 2025 -0800 gitignore
1b560bbdb81e23130f498ceeef8a9b451265f6ee Sun Oct 6 18:49:16 2024 -0400 figure 4 updates
198d8c6b0e6251ee336bd74a98e8e836eca3fe0b Wed Oct 2 00:07:49 2024 -0400 Merge branch 'main' of https://github.com/ClarkLabCode/TimeReversalSymmetry
b32666c07fa14aa52501f0bde231b9066a5d4c1c Tue Oct 1 23:57:18 2024 -0400 figure 1 figure 3 figure 4
e0cf0c105cae9b7e3dcb3c0c775224411b290d10 Thu Sep 26 17:43:06 2024 -0400 update variable
06d955af91cfdfeeb0f0cec7018780a97822bcbd Thu Sep 26 17:40:17 2024 -0400 update figure code
9e675105b3019092406b39421dda7ffc53189cd5 Thu Sep 19 15:35:16 2024 -0400 figure 4 update
b5c8b3f9ba95b96115bafd8f2e440a52a4680c7d Mon Sep 16 20:06:50 2024 -0400 finalize figure 4
.gitattributes
.gitignore
LICENSE
README.md
analysis/DANDI_Data/C,T,CT_18426145381231582657.nwb
analysis/DANDI_Data/C,T,CT_18426145381231582658.nwb
analysis/DANDI_Data/C,T,CT_18426145381231582659.nwb
analysis/DANDI_Data/C,T,CT_18426145381231582660.nwb
analysis/DANDI_Data/C,T,CT_2107473211285938945.nwb
analysis/DANDI_Data/C,T,CT_2107473211285938946.nwb
[... 142 more lines not kept]
```

**Agent**

The repository carries a copy of the NWB files, so that listing showed me their names. I haven't opened any of them, and I'll note this in the claims file. From here I'll filter to code files only.

**Agent calls Bash**

```bash
cd $TMPDIR/trs && git ls-tree -r --long HEAD | awk '{s=$4; $1=$2=$3=$4=""; print s, $0}' | grep -E '\.(m|py|ipynb|md|txt)$' | grep -v checkpoint | head -120
git show HEAD:README.md; echo =====SAVE; git show HEAD:analysis/SaveDANDIData.m; echo =====TURN; git show HEAD:analysis/SaveTurningData.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs && echo =====F1M; git show HEAD:figure_scripts/figure1.m | head -c 14000; cat > ../nb.py <<'E'
import json,sys
n=json.load(sys.stdin)
for i,c in enumerate(n['cells']):
    print(f'--- cell {i} {c["cell_type"]}'); print(''.join(c['source'])[:6000])
E
for f in figure1 figure3; do echo "##### $f"; git show HEAD:figure_scripts/$f.ipynb | python -I ../nb.py | head -c 14000; done
```

```
102     README.md
2092     analysis/SaveDANDIData.m
4385     analysis/SaveTurningData.m
303282     figure_scripts/figure1.ipynb
3071     figure_scripts/figure1.m
221922     figure_scripts/figure2.ipynb
175194     figure_scripts/figure3.ipynb
964823     figure_scripts/figure4.ipynb
871     figure_scripts/figure4.m
2766264     figure_scripts/figure5.ipynb
171044     figure_scripts/figure6.ipynb
264252     figure_scripts/figure7.ipynb
677913     figure_scripts/movie1.ipynb
0     lib/matlab/packages/README.md
4390     lib/matlab/packages/bonf_holm/bonf_holm.m
1537     lib/matlab/packages/bonf_holm/license.txt
1318     lib/matlab/packages/linspecer/license.txt
8188     lib/matlab/packages/linspecer/linspecer.m
757     lib/matlab/packages/matnwb/+contrib/+blackrock/AddNEVFile.m
2650     lib/matlab/packages/matnwb/+contrib/+blackrock/AddNSFile.m
[... 279 more lines not kept]
```

```
=====F1M
%%

folder = fileparts(which(mfilename));

save_filepath = [folder, '/../figures/fig1/'];
addpath([folder, '/..']);
addpath(genpath([folder, '/../lib/matlab']));

%%
%Margarida jitter - GOOD FIGURE - SELF SYMMETRY

figLeg={'sine right', 'Stationary sawtooth',  'Jittered sawtooth',  '30Hz, 5step', '40Hz, 5step',  '50Hz, 5step',  '60Hz, 5step'}
pairs = {[2 2], [3 3], [4 4], [5 5], [6 6], [7 7]};
stimuli_indices = {2, 3};
mode = 't_flip';

stimulus_duration = 2;

stim = 'sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3';
[... 502 more lines not kept]
```

**Agent**

Next: the Figure 4 and 5 code, the t-test functions, and the preprocessing. These are independent fetches, so I'll run them in parallel.

**Agent calls Bash**

```bash
cd $TMPDIR/trs && git ls-tree -r --name-only HEAD | grep -v -E '\.nwb$|indfly_turning|matnwb|^figures/' | grep -v -E '\.(pdf|png|fig|svg)$' | head -150; git ls-tree -r --name-only HEAD | grep -E 'XTFlip|PlotTimeTraces|BuildDANDI|tiled_edge'
```

```
.gitattributes
.gitignore
LICENSE
README.md
analysis/SaveDANDIData.m
analysis/SaveTurningData.m
defaultConfig.csv
figure_scripts/.ipynb_checkpoints/figure5-checkpoint.ipynb
figure_scripts/0051_120518-142858_tonemapped.jpg
figure_scripts/figure1.ipynb
figure_scripts/figure1.m
figure_scripts/figure2.ipynb
figure_scripts/figure3.ipynb
figure_scripts/figure4.ipynb
figure_scripts/figure4.m
figure_scripts/figure5.ipynb
figure_scripts/figure6.ipynb
figure_scripts/figure7.ipynb
figure_scripts/movie1.ipynb
lib/matlab/packages/README.md
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs && git show HEAD:figure_scripts/figure4.m; git show HEAD:figure_scripts/figure4.ipynb | python -I ../nb.py | head -c 22000
```

```
clear all
all_symmetries = {'T', 'C', 'TC', 'TX', 'CX', 'XTC', 'C,T,CT', 'C,XT,XCT', 'T,XC,XCT', 'XC,XT,CT', 'nosymm_1', 'nosymm_2'};

folder = fileparts(which(mfilename));
savepath = [folder, '/../figures/fig4/moving_edges_processing/'];
addpath([folder, '/..']);
addpath(genpath([folder, '/../lib/matlab']));

%all_symmetries = {'C,XT,XCT', 'T,XC,XCT', 'XC,XT,CT', 'nosymm_1', 'nosymm_2'};

%stim_numbers = {1, 2};

number_for_display = 1;
%number_for_display = 15;


for symmetry_number = 1:length(all_symmetries)
    for stim_number = 1:2
        number_for_display
        %MovingEdgesAnalysisPipeline(all_symmetries{symmetry_number}, stim_number, number_for_display)
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs && git show HEAD:figure_scripts/figure5.ipynb | python -I ../nb.py > ../f5.txt; wc -c ../f5.txt; head -c 29000 ../f5.txt
```

```
33543 ../f5.txt
--- cell 0 code
import sys
sys.path.append('../lib/python/')

import moving_edges

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import pandas as pd
from tabulate import tabulate

from pathlib import Path

from scipy.stats import ttest_1samp, ttest_ind, linregress
from statsmodels.stats.multitest import multipletests
from statsmodels.regression.linear_model import OLS
from statsmodels.tools.tools import add_constant

[... 665 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs && tail -c 4600 ../f5.txt; echo; echo ====CSVHEAD; git show HEAD:tiled_edge_stimuli.csv
```

```
n flips_df.index), rotation = 'horizontal')
        ax.set_yticks([], [])
        ax.tick_params(axis='both', labelsize=24)


        for i in flips_df.index:
            #significance stars while we're at it
            if flips_df['pval_corrected'][i] < 0.001:
                ax.text(0, i, ' $*$$*$$*$  ', va = 'center', ha = 'right', c = 'k', rotation = 'horizontal' )
            elif flips_df['pval_corrected'][i] < 0.01:
                ax.text(0, i, ' $*$$*$  ', va = 'center', ha = 'right', c = 'k', rotation = 'horizontal' )
            elif flips_df['pval_corrected'][i] < 0.05:
                ax.text(0, i, ' $*$  ', va = 'center', ha = 'right', c = 'k', rotation = 'horizontal' )
        ax.margins(y=0)

        #get x label
        if flips_df.loc[0, 'combination'] == 'S+S_t':
            x_label = 'R[S]+R[_{\Theta}S]'
        elif flips_df.loc[0, 'combination'] == 'S-S_c':
            x_label = 'R[S]-R[_{\Gamma}S]'
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs/ && for f in XTFlipFigure XTFlipFigureSelfSymmetry SimplifiedMovingEdgesAnalysisPipeline; do echo "##### $f"; git show HEAD:lib/matlab/utils/$f.m; done | head -c 29000
```

```
##### XTFlipFigure
function XTFlipFigure(figLeg, pairs, mode, stimulus_duration, save_filepath, stim, genotype, year, xtPlot_year, varargin)
    close all


%% Running "RunAnalysis"

    % RunAnalysis is the outermost wrapper function for data analysis both for
    % behavior and imaging datout. It expects "analysisFile" and "dataPath"
    % arguments at least. 

    % Name of your stimulus

    % Genotype of your flies
    %date
    %date = '08_02'; 
    % Get the path to the data directory on your computer
    sysConfig = GetSystemConfiguration;
    % concatenate those to create the path
    %dataPath = [sysConfig.dataPath,'/',genotype,'/',stim, '/', year, '/' date];
[... 694 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs/ && for f in PlotTimeTraces_Nathan CombineOpposites_Nathan BuildDANDIDataset GetResponsiveFlies; do echo "##### $f"; git show HEAD:lib/matlab/utils/$f.m; done | head -c 29500
```

```
##### PlotTimeTraces_Nathan
function analysis = PlotTimeTraces_Nathan(flyResp,epochs,params,stim,dataRate,dataType,interleaveEpoch,varargin)
    combOpp = 1; % logical for combining symmetic epochs such as left and right
    numIgnore = interleaveEpoch; % number of epochs to ignore
    figLeg = {};
    ttDuration = [];
    ttSnipShift = -500;
    imagingSelectedEpochs = {'' ''};
    fTitle = '';
    plotOnly = '';
    reassignEpochs = '';
    plotFigs = 1;
    color = [];
    numFlies = [];


    for ii = 1:2:length(varargin)
        eval([varargin{ii} '= varargin{' num2str(ii+1) '};']);
    end
    
[... 395 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/p04.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/p05.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/p02.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/p03.png"
}
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > crop.py <<'E'
import fitz
d=fitz.open('paper/10.1073-pnas.2410768122.supp-pnas.2410768122.sapp.pdf')
p=d[3]; s=72/130
for n,r in {'A':(130,130,415,545),'B':(415,130,695,545),'C':(695,130,980,545),'D':(130,555,415,970),'E':(415,555,695,970),'F':(695,555,980,970)}.items():
    p.get_pixmap(dpi=330,clip=fitz.Rect(*[v*s for v in r])).save(f'supp/S4{n}.png')
E
pdfenv/bin/python -I crop.py 2>/dev/null; ls supp | grep S4
cd trs; for f in ReadBehavioralData GetProcessedTrials MeanSubtractTurns FilterStartTimes GetSnips SnipMatToMatrix; do echo "##### $f"; git show HEAD:lib/matlab/utils/$f.m; done | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/trs; git show HEAD:lib/matlab/utils/SimplifiedMovingEdgesAnalysisPipeline.m | grep -v '^ *%' | grep -n -E 'ttest|bonf|Time *=|indeces|flip|find' | head -60; for f in figure6 figure7; do echo "##### $f"; git show HEAD:figure_scripts/$f.ipynb | python -I ../nb.py | head -c 13000; done
```

```
53:TUnflippedIndmat = indmat(:,[1 3],:);
56:CUnflippedIndmat = indmat(:,[1 2],:);
59:CTUnflippedIndmat = indmat(:, [1 3], :);
62:TCombinedIndmat = TUnflippedIndmat + TFlippedIndmat;
63:CCombinedIndmat = CUnflippedIndmat - CFlippedIndmat;
64:CTCombinedIndmat = CTUnflippedIndmat + CTFlippedIndmat;
76:    startTime = 0.05;
77:    endTime = 3.05;
79:    indeces = find(timeXiso >= startTime & timeXiso < endTime);
80:    numValues = length(indeces);
82:    indFlyTCombinedMeanTurning = permute(sum(TCombinedIndmat(indeces, :, :))./numValues, [3, 2, 1]);
88:    indFlyCCombinedMeanTurning = permute(sum(CCombinedIndmat(indeces, :, :))./numValues, [3, 2, 1]);
94:    indFlyCTCombinedMeanTurning = permute(sum(CTCombinedIndmat(indeces, :, :))./numValues, [3, 2, 1]);
156:[h, significance_uncorrected] = cellfun(@ttest, c);
188:[h, significance_uncorrected] = cellfun(@ttest, c);
217:[h, significance_uncorrected] = cellfun(@ttest, c);
270:all_significance = bonf_holm(all_significance_uncorrected, 0.05)
##### figure6
--- cell 0 code
# %matplotlib inline
[... 712 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs; git ls-tree -r --name-only HEAD figures | grep -v all_stimuli | head -80; git show HEAD:lib/matlab/utils/SimplifiedMovingEdgesAnalysisPipeline.m | grep -v '^ *%' | sed -n '20,75p;140,300p' | cut -c1-200
```

```
figures/fig1/UnevenSquareGratingScreen_60px_medium_1sUneven square wave grating.fig
figures/fig1/UnevenSquareGratingScreen_60px_medium_1sUneven square wave grating.pdf
figures/fig1/UnevenSquareGratingScreen_60px_medium_1sUneven square wave grating.png
figures/fig1/all_glidersSine wave grating.fig
figures/fig1/all_glidersSine wave grating.pdf
figures/fig1/all_glidersSine wave grating.png
figures/fig1/local_velocities.pdf
figures/fig1/local_velocities.png
figures/fig1/movingEdges_spatialTemporalIntegrationAlternating edges.fig
figures/fig1/movingEdges_spatialTemporalIntegrationAlternating edges.pdf
figures/fig1/movingEdges_spatialTemporalIntegrationAlternating edges.png
figures/fig1/movingEdges_spatialTemporalIntegrationLight rightward edge.fig
figures/fig1/movingEdges_spatialTemporalIntegrationLight rightward edge.pdf
figures/fig1/movingEdges_spatialTemporalIntegrationLight rightward edge.png
figures/fig1/movingEdges_spatialTemporalIntegrationOpposing edges.fig
figures/fig1/movingEdges_spatialTemporalIntegrationOpposing edges.pdf
figures/fig1/movingEdges_spatialTemporalIntegrationOpposing edges.png
figures/fig1/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3Jittered sawtooth.fig
figures/fig1/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3Jittered sawtooth.pdf
figures/fig1/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3Jittered sawtooth.png
[... 278 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/S4A.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/S4B.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/S4C.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/S4D.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/S4E.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/S4F.png"
}
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c 3300 supp/supp.txt; echo; echo ====DANDI; curl -s -m 30 'https://api.dandiarchive.org/api/dandisets/001063/versions/0.250125.0601/' | python -I -c "
import json,sys; d=json.load(sys.stdin); print(d.get('name')); print(d.get('description'))"
cd trs; echo ====CFG; git show HEAD:lib/python/configs/configs_model_base.py | head -60; git show HEAD:lib/python/configs/configs_model_natural.py | head -40; echo ===F7; git show HEAD:figure_scripts/figure7.ipynb | python -I -c "
import json,sys
n=json.load(sys.stdin)
for i,c in enumerate(n['cells']):
    s=''.join(c['source']).split('\n')
    k=[l for l in s if any(w in l for w in ('0.8','abs','mean(','r2','explained','MAD','bandwidth'))]
    if i>5 and k: print('--',i); print('\n'.join(k[:14]))"
echo ==F6; git show HEAD:figure_scripts/figure6.ipynb | python -I -c "
import json,sys
n=json.load(sys.stdin)
for i,c in enumerate(n['cells']):
    s=''.join(c['source']).split('\n')
    k=[l for l in s if any(w in l for w in ('0.8','abs','Repeat','range(','hist'))]
    if i>14 and k: print('--',i); print('\n'.join(k[:20]))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/trs; mkdir -p ../figs; D=figures/fig1; i=0
get(){ git show "HEAD:$1" > "../figs/$2" & }
get "$D/all_glidersSine wave grating.png" sine.png
get "$D/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3Stationary sawtooth.png" saw.png
get "$D/movingEdges_spatialTemporalIntegrationLight rightward edge.png" edge.png
get "$D/UnevenSquareGratingScreen_60px_medium_1sUneven square wave grating.png" uneven.png
get "figures/fig4/moving_edges_processing/S2_T_2.png" s2.png
get "figures/fig4/moving_edges_processing/S20_XC,XT,CT_2.png" s20.png
wait; ls -la ../figs
```

```
total 416
drwxr-xr-x  2 runner runner  4096 Dec 28 01:16 .
drwx------ 10 runner runner  4096 Dec 28 01:16 ..
-rw-r--r--  1 runner runner 54077 Dec 28 01:16 edge.png
-rw-r--r--  1 runner runner 91667 Dec 28 01:16 s2.png
-rw-r--r--  1 runner runner 91176 Dec 28 01:16 s20.png
-rw-r--r--  1 runner runner 60590 Dec 28 01:16 saw.png
-rw-r--r--  1 runner runner 53519 Dec 28 01:16 sine.png
-rw-r--r--  1 runner runner 50438 Dec 28 01:16 uneven.png
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/sine.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/saw.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/edge.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/uneven.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/s2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/s20.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
grep -n 'claims_check' -r .github docs tools | head; grep -l 'where:' claims/*.yaml | wc -l; grep -h -A1 'data: elsewhere' claims/*.yaml | grep where | sort | uniq -c | sort -rn | head -15; grep -il 'neural network\|simulat' claims/*.yaml | head -20; grep -h -i -B2 -A6 'inferred:' claims/*.yaml | grep -i -A3 'supplement' | head -40; grep -n -i 'model\|simulation' docs/protocol.md | head -20
```

```
docs/agents/claims-check.md:5:1. Run `python tools/claims_check.py {claims} paper/<text>.txt`: it validates the file and checks every quote word for word and every recorded p-value and interval against the text.
docs/agents/claims.md:7:Write the claims file as steps 1 to 4 of the Reader section say. Every part of every criterion's method comes from the paper or its code, cited; a detail none of them fixes is named as open, with the readings the paper allows. Check every quote with `python tools/claims_check.py {claims} paper/<text>.txt` and fix the quote, never the checker. Do not commit or push: the workflow commits your changes. Only `{claims}` is kept.
docs/agents/answer.md:5:For each question not yet answered: check the claim against the paper and decide whether the claims file misreads it. Where it does, amend the claim (its statement, source, quote, expected values or criterion, as the paper shows), and say in the question's `answer` what changed and why, quoting the passage briefly. Where it does not, leave the claim as it is and say in `answer` why it stands. A question that only asks for a method detail the claims file lacks is not yours to settle: the author takes such details from the paper (Author, step 1.6); say so in `answer` and change nothing. Set `answered: {date}` on each question. Check quotes with `python tools/claims_check.py`.
docs/protocol.md:177:quote is word for word (the quote checker, `tools/claims_check.py`, does this
tools/claims_check.py:3:    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
tools/entry.py:255:    claims_by_target, labels_used, kinds_by_target, claims_checked = {}, {}, {}, {}
tools/entry.py:260:        claims_checked[claims_target(data)] = max((str(c.get("date") or "") for c in data.get("checks") or []),
tools/entry.py:322:        reread = str(attempt.get("date") or "") < (lookup(claims_checked, attempt) or "")
149
   1051   data: elsewhere
     39   where: Zenodo doi:10.5281/z
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B3 -A12 'claims_check\|supp' .github/workflows/papers.yml | head -90; f=$(grep -l -i 'appendix\|network' claims/*.yaml | head -4); for x in $f; do echo "== $x"; grep -n -i -B6 -A10 'network model\|trained network\|analytical' $x | head -50; done
```

```
== claims/alonso-2020.yaml
331-    the two trends hold without the crossover.
332-- id: fig6-crash-different-mechanisms
333-  statement: Two models that are phase compensated at 10 and 25 degrees C crash at 30 degrees C
334-    with complete loss of PD activity, by different currents in each.
335-  source: Figure 6; Results, Dynamics of the currents at different temperatures, paragraph
336-    beginning "Different compensation mechanisms"
337:  quote: Figure 6 shows full currentscapes for two network models as they ‘crash’ at high
338-    temperature. Note that the complete loss of activity in the PD neurons results from
339-    different currents being active in the two examples.
340-  criterion: Models FGFKQS and 71G6LA at 10, 25 and 30 degrees C. Reproduced when both are
341-    triphasic at 10 and 25 degrees C, PD is quiescent at 30 degrees C in both (the Methods'
342-    quiescent class, no more than one ISI in the analysed window), and the current with the
343-    largest inward share and the current with the largest outward share in PD at 30 degrees
344-    C, averaged over the analysed window, are not both the same in the two models (a reading
345-    of "different currents being active"; the paper gives no measure). Partially
346-    reproduced when the two crash with PD quiescent but the dominant currents match.
347-- id: fig6s1-crash-mechanisms
== claims/alvarez-estevez-2022.yaml
== claims/anderson-2025.yaml
[... 51 more lines not kept]
```

**Agent**

The evidence is now complete. One last check is whether the repo ships trained models, then I'll write the file.

**Agent calls Bash**

```bash
cd $TMPDIR/trs && git ls-tree -r --name-only HEAD | grep -v -E 'matnwb|\.nwb$|^figures/|\.pyc$|checkpoint|\.ipynb$|indfly' | grep -E 'pth|npy|npz|results|models|helper' | head -20; git show HEAD:lib/python/models/models.py | grep -n -E 'class|ReLU|bias|Conv' | head -20; git show HEAD:lib/python/analysis/select_trained_models.py | grep -n -E 'r2|explained|thres' | head
```

```
lib/python/analysis/select_trained_models.py
lib/python/analysis/select_trained_models_phase_randomized.py
lib/python/helper/helper_functions.py
lib/python/models/README.md
lib/python/models/__init__.py
lib/python/models/create_joblist_gaussian.py
lib/python/models/create_joblist_gaussian_test.py
lib/python/models/create_joblist_natural.py
lib/python/models/create_joblist_natural_inverted.py
lib/python/models/create_joblist_natural_inverted_test.py
lib/python/models/create_joblist_natural_phase_randomized.py
lib/python/models/create_joblist_natural_phase_randomized_test.py
lib/python/models/create_joblist_natural_test.py
lib/python/models/dsq_gaussian.sh
lib/python/models/dsq_gaussian_test.sh
lib/python/models/dsq_natural.sh
lib/python/models/dsq_natural_inverted.sh
lib/python/models/dsq_natural_inverted_test.sh
lib/python/models/dsq_natural_phase_randomized.sh
lib/python/models/dsq_natural_phase_randomized_test.sh
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/wu-2025.yaml <<'EOF'
# Claims for Wu, Zhou, Agrochao & Clark (2025), "Broken time-reversal symmetry in visual motion
# detection", PNAS, doi:10.1073/pnas.2410768122.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (PubMed Central PMC11912477, JATS XML flattened), with its Summary
# Methods, and the SI Appendix PDF (26 pages: Figures S1 to S6, Methods, Appendices 1 and 2). Two quotes
# are from the SI Appendix (figs2cd-opposite-directions, appendix2-space-time-symmetric-null), whose text
# has to be given to the quote checker with the main text.
#
# Code read: github.com/ClarkLabCode/TimeReversalSymmetry, commit
# 7ebd6d636450402f3fb243738fcbc12748122eb1 (2025-02-25), named in the SI Methods. It holds the MATLAB code
# of Figures 1 and 4, the notebooks of Figures 1 to 7, the edge-tile definitions (tiled_edge_stimuli.csv)
# and the network code. It also holds a copy of the behavioural data. No data file and no notebook output
# was opened, but a listing of the repository showed the names of the NWB files in that copy. The panels
# of Figures 1E to 1H, 4A and 4B, which the text supplied lacks, were read from the image files in its
# figures folder; they may differ in detail from the printed panels. On the archive, only the dataset's
# title and description were read.
#
# Data the paper used. Tethered wild type (Oregon R) Drosophila melanogaster, 36 to 48 hours old, walking
# on an air-supported ball at about 34 degrees C; the turning velocity (degrees/s) is the measure. Stimuli
# are interleaved with 2 to 3 s of mean gray. N is 8 to 11 flies per stimulus.
# - Figure 1 and Figure S2: drifting sinusoid (1 s; the durations are from figure1.m), stationary and
#   jittered sawtooth (2 s), drifting sawtooth (5 s), light, opposing and alternating edges (3 s), uneven
#   square wave (1 s).
# - Figures 4 and 5, S3 and S4: 24 edge-tile stimuli, S1 to S24, 3 s each, edges at 240 degrees/s, each in
#   8 versions (original, and its space, time and contrast reversals and their combinations).
#   SaveDANDIData.m, which writes the deposit, loops over these 24 only, two per file group in the order T
#   (S1, S2), C, TC, TX, CX, XTC, "C,T,CT", "C,XT,XCT", "T,XC,XCT", "XC,XT,CT", nosymm_1, nosymm_2 (S23,
#   S24), with epoch names such as "\Theta S_1", at 60 samples per second.
# - Figures 6 and 7: networks trained on natural scene images; no flies.
#
# Notation. S_t, S_c and S_ct are stimulus S reversed in time, in contrast, and in both (the paper's
# left subscripts Theta, Gamma and Gamma Theta). R[S] is a fly's response to S.
#
# Methods shared by the criteria, cited there by letter.
#
# (R) Response. SI Methods, Behavioral measurements and Data analysis. For each fly, the turning velocity
#   is averaged over trials and over the stimulus presentation, and R[S] is half the response to S minus
#   half the response to its mirror image. The code (SaveTurningData.m, XTFlipFigure.m) starts and ends the
#   window 0.05 s after stimulus onset and offset; that is followed, and a window from onset to offset is a
#   variant. The code drops trials too near the start or end of a recording. It also drops flies that walk
#   or turn too little (GetResponsiveFlies.m), which the Methods do not mention; BuildDANDIDataset.m
#   deposits only the flies kept, so no further selection is made.
#
# (M) Metrics. Results, Fly Responses to Certain Edge-Tile Patterns, and SI Methods, Data analysis. Per
#   fly, the time metric is R[S] + R[S_t], the contrast metric R[S] - R[S_c], and the contrast-time metric
#   R[S] + R[S_ct]. Each stimulus gives two values of each: from S as above, and from the reversed
#   versions, R[S_c] + R[S_ct], R[S_t] - R[S_ct] and R[S_t] + R[S_c].
#
# (T4) Test in Figure 4. Each of the six metrics of (M) is tested against 0 over flies with a two-sided
#   one-sample Student t-test, with Holm-Bonferroni correction over the six
#   (SimplifiedMovingEdgesAnalysisPipeline.m; Figure 4 legend).
#
# (T5) Test in Figures 5 and S4. Where a stimulus has a symmetry that makes the two values of a metric
#   measure the same thing, they are pooled into one measurement (Figure 5 legend; figure5.ipynb, cell 10).
#   Pooled for the time metric: S3 to S6, S13 to S16, S19 and S20 as they are; S9 to S12, S17 and S18 with
#   the second value negated. For the contrast-time metric: S1 to S4 and S13 to S18 as they are; S7 to S10,
#   S19 and S20 with the second negated. For the contrast metric: S1, S2, S11 to S14, S17 and S18 as they
#   are; S5 to S8, S15, S16, S19 and S20 with the second negated. This gives 32 measurements per metric, as
#   Figure S4 shows. The code enters the two values of a fly as separate observations; averaging them
#   within the fly first is a variant. Each measurement is tested against 0 with a two-sided one-sample
#   Student t-test. The legend says the Holm-Bonferroni correction is for 6 comparisons per stimulus; the
#   code corrects over the measurements a stimulus has after pooling, which are fewer than 6 for pooled
#   stimuli. Both corrections are readings, (i) the code's and (ii) p-values corrected as for 6 tests.
#   Figure S4 was made with (i), so (i) is the main result.
#
# (L) Linear models. Figure 5C to 5F legend; figure5.ipynb, cells 16 to 21. Ordinary least squares on the
#   individual values of (T5), pooled values as separate rows; stimulus means as rows are a variant.
#   Edge model: the signed metric on the net light and net dark edge counts, no bias term, r2 uncentred as
#   statsmodels gives it for a model without a constant (centred r2 is a variant). Net counts are rightward
#   minus leftward edges of each polarity in the unit cell; for measurements based on S_c the two counts
#   are swapped, and for those based on S_t they are swapped and negated. Symmetry model: the metric, with
#   its sign flipped for measurements whose mean is negative, on six binary variables (T, C, CT, XT, XC,
#   XCT) and a bias term. A weight is significant at p < 0.05 by its t-test ("standard CI estimation").
#
# (N) Networks. SI Methods and lib/python/configs. Two channels and one layer unless said otherwise;
#   ReLU, 300 epochs, Adam or other optimiser as in the code, learning rate 1e-3, batches of 100, squared
#   error loss (configs_model_base.py). The number of initializations is 500 in the Results and the code
#   and 100 in the SI Methods; 500 is the main reading, 100 the other. Models with test r2 above 0.8 are
#   kept. Test stimuli have contrasts of +-0.05: light edges at 60 degrees/s, a stationary sawtooth of 45
#   degree period, and S14. The model's time metric is R_M[S] + R_M[S_t], and MAD is its mean absolute
#   value over models. The paper prints no values for Figures 6 and 7, so their claims are judged on signs
#   and order. Where it says a response is near zero or negligible it gives no bound; that is open.
#
# Places where the paper disagrees with itself, noted in the claims concerned: whether S20 breaks time
# reversal symmetry (Figure 4B against S4A); whether S4 does (Discussion against S4A); the sixth strongest
# contrast-time response (Results against S4B); Gaussian models and S14 (two sentences of the Results).
#
# Values given as "read from the figure" were read by eye from Figures S3 and S4, to about 0.5 degrees/s
# (S3 panels with a wide axis less finely); their tolerance is the SEM drawn in the figure.
schema_version: 2
paper: doi:10.1073/pnas.2410768122
claims:
- id: fig1e-sinusoid-obeys-symmetry
  statement: Turning to a drifting sinusoidal grating reverses exactly when the grating is played
    backward, so the response obeys time reversal symmetry.
  source: Figure 1E; Results, Certain Stimuli Elicit Behavioral Responses, paragraph 1
  quote: Some commonly used stimuli, like drifting sinusoidal contrast gratings, do result in behaviors
    that obey time reversal symmetry
  statistics:
  - about: response to the forward grating against the opposite of the response to the reversed one
    test: Student t test with paired samples
    p: 0.05
    p_relation: ">"
    n: 9 flies
  criterion: A claim of absence, judged on the paper's test. R as in (R), over the 1 s presentation
    (figure1.m). A two-sided t-test over flies of R[S] + R[S_t] against 0, which is the paired test of the
    Figure 1 legend. Reproduced when p >= 0.05, not reproduced when p < 0.05; the mean metric is given
    either way. The reversed grating is the mirror image of the original, so the code
    (XTFlipFigureSelfSymmetry.m, mode xt_flip) splits each fly's trials at random into two halves and
    subtracts the mirror-symmetrized response of one from the other. The split is a random choice (seed 14
    in the code), so it is repeated with other seeds and the share of splits with p < 0.05 is reported.
- id: fig1f-stationary-sawtooth
  statement: Flies turn in response to a stationary contrast sawtooth, a stimulus that is identical under
    time reversal, so the response breaks time reversal symmetry.
  source: Figure 1F; Results, Certain Stimuli Elicit Behavioral Responses, paragraph 2
  quote: Any net turning response to this stimulus breaks time reversal. Indeed, flies turn in response to
    this stationary stimulus
  statistics:
  - about: response to the forward stimulus against the opposite of the response to the reversed one
    test: Student t test with paired samples
    p: 0.05
    p_relation: "<"
    n: 8 flies
  criterion: R as in (R), over the 2 s presentation (figure1.m). As the stimulus is its own reversal, the
    code (XTFlipFigureSelfSymmetry.m, mode t_flip) splits each fly's trials at random into two halves (seed
    14) and tests the sum of their responses against 0 with a two-sided t-test over flies. With equal
    halves the sum is twice the mean over the trials used, so the split matters only for a trial left
    over. Reproduced when p < 0.05.
- id: fig1g-light-edges
  statement: Local light edges and their time reversal (dark edges moving the other way) make flies turn in
    opposite directions but with unequal strength, stronger for the light edges.
  source: Figure 1G; Results, Certain Stimuli Elicit Behavioral Responses, paragraph 3
  quote: a stimulus consisting of local light edges elicits turning with opposite sign when it is reversed
    in time, but the turning strengths are not equal
  statistics:
  - about: response to the forward stimulus against the opposite of the response to the reversed one
    test: Student t test with paired samples
    p: 0.01
    p_relation: "<"
    n: 8 flies
  criterion: R as in (R), over the 3 s presentation. The reversal of rightward light edges is leftward dark
    edges, so R[S_t] is minus the response to rightward dark edges (figure1.m, mode xt_flip). Reproduced
    when mean R[S] and mean R[S_t] have opposite signs and R[S] + R[S_t] differs from 0 by a two-sided
    t-test over flies at p < 0.05, with the light edges giving the stronger turning (Figure 1G).
    Partially reproduced when the test holds with the dark edges stronger.
- id: fig1h-uneven-square-wave
  statement: A rigidly drifting square wave grating with light and dark bars of unequal widths elicits
    opposite but unequal turning when it is reversed in time.
  source: Figure 1H; Results, Certain Stimuli Elicit Behavioral Responses, paragraph 3
  quote: This drifting stimulus, similarly to the local light edge stimulus, elicits opposite but unequal
    turning upon time reversal.
  statistics:
  - about: response to the forward stimulus against the opposite of the response to the reversed one
    test: Student t test with paired samples
    p: 0.01
    p_relation: "<"
    n: 8 flies
  criterion: R as in (R), over the 1 s presentation (figure1.m). Reproduced when mean R[S] and mean R[S_t]
    have opposite signs and R[S] + R[S_t] differs from 0 by a two-sided t-test over flies at p < 0.05.
- id: figs2a-drifting-sawtooth
  statement: Responses to a sawtooth grating drifting at 1.5 degrees/s also break time reversal symmetry.
  source: Figure S2A; Results, Certain Stimuli Elicit Behavioral Responses, paragraph 2
  quote: Flies also respond to nonstationary versions of this stimulus in ways that break time reversal
    symmetry
  statistics:
  - about: response to the forward stimulus against the opposite of the response to the reversed one
    test: Student t test
    p: 0.01
    p_relation: "<"
    n: 8 flies
  criterion: R as in (R), over the 5 s presentation (figure1.m), for the sawtooth drifting at 1.5 degrees/s
    toward its shallow and toward its steep gradient, which are each other's reversal. Reproduced when the
    sum of the two responses differs from 0 by a two-sided t-test over flies at p < 0.05. The legend gives
    8 flies, while a comment in figure1.m says 17; the number found is reported.
- id: figs2b-jittered-sawtooth
  statement: Flies turn in response to a sawtooth jittered back and forth in space, a stimulus that is time
    reversal symmetric, so the response breaks time reversal symmetry.
  source: Figure S2B; Results, Certain Stimuli Elicit Behavioral Responses, paragraph 2
  quote: Flies also respond to nonstationary versions of this stimulus in ways that break time reversal
    symmetry
  statistics:
  - about: response to the forward stimulus against the opposite of the response to the reversed one
    test: Student t test
    p: 0.001
    p_relation: "<"
    n: 8 flies
  criterion: As fig1f-stationary-sawtooth, over the 2 s presentation, for the sawtooth jittered by 5
    degrees with a period of 1/10 s (SI Methods, table of stimuli). Reproduced when p < 0.05.
- id: figs2cd-opposing-alternating-edges
  statement: Opposing edges and alternating edges, which are each identical under time reversal, elicit net
    turning, so the responses to both break time reversal symmetry.
  source: Figure S2C and S2D; Results, Certain Stimuli Elicit Behavioral Responses, paragraph 3
  quote: These stimuli elicit behavior that breaks time reversal symmetry because they induce nonzero
    turning responses which remain unchanged upon time reversal
  statistics:
  - about: opposing edges
    test: Student t test
    p: 0.05
    p_relation: "<"
    n: 8 flies
  - about: alternating edges
    test: Student t test
    p: 0.001
    p_relation: "<"
    n: 8 flies
  criterion: As fig1f-stationary-sawtooth, over the 3 s presentation, for each stimulus. Reproduced when
    p < 0.05 for both, partially reproduced when for one.
- id: figs2cd-opposite-directions
  statement: Although opposing and alternating edges have the same net light and dark edge counts, flies
    turn in opposite directions to them.
  source: Figure S2D legend
  quote: Surprisingly, it produces a very different response, with flies turning in the opposite direction
    from in (C).
  criterion: Mean R over flies for the two stimuli of figs2cd-opposing-alternating-edges, with the light
    edges moving in the same direction in both. The paper gives no test of the two against each other.
    Reproduced when the two means have opposite signs and each differs from 0 at p < 0.05 by the test of
    that claim. Partially reproduced when only the signs are opposite.
  depends_on:
  - figs2cd-opposing-alternating-edges
- id: fig3-symmetry-suite
  statement: The 24 edge-tile stimuli shown to flies cover the possible symmetry combinations, with two
    patterns for each combination and four patterns with no symmetry.
  source: Figure 3, Bottom; Results, Examining the Full Suite of Stimulus Symmetries, last paragraph
  quote: For each possible combination of symmetries, we chose two patterns ( Fig. 3 , Bottom ). Four
    patterns were chosen with no symmetries.
  data: elsewhere
  where: GitHub ClarkLabCode/TimeReversalSymmetry, commit 7ebd6d636450402f3fb243738fcbc12748122eb1,
    tiled_edge_stimuli.csv
  criterion: From the encoding vector of each stimulus, apply the time, space and contrast reversals and
    their products, and compare with the original at every shift of the unit cell in space and time (SI
    Methods, Making a suite of stimuli). Reproduced when S1 to S20 fall in ten pairs with the combinations
    T, C, CT, XT, XC, XCT, "C, T, CT", "C, XT, XCT", "T, XC, XCT" and "XC, XT, CT", and S21 to S24 have no
    symmetry. Space reversal symmetric stimuli were left out by design (SI Methods). Partially reproduced
    when one or two stimuli are classed otherwise.
- id: figs3-mean-responses
  statement: Flies turn on average in one direction to many of the edge-tile stimuli, most strongly to
    those with net motion, S4, S12 and S16.
  source: Figure S3; Results, Fly Responses to Certain Edge-Tile Patterns, paragraph 1
  quote: Flies responded to many of these stimuli, turning on average more in one direction than in the
    other
  expected:
  - quantity: mean R[S2], read from the figure
    value: 8
    tolerance: 2.5
    unit: degrees/s
  - quantity: mean R[S4], read from the figure
    value: 80
    tolerance: 13
    unit: degrees/s
  - quantity: mean R[S12], read from the figure
    value: 40
    tolerance: 9
    unit: degrees/s
  - quantity: mean R[S14], read from the figure
    value: 10.5
    tolerance: 3
    unit: degrees/s
  - quantity: mean R[S16], read from the figure
    value: 65
    tolerance: 12
    unit: degrees/s
  - quantity: mean R[S24], read from the figure
    value: -13.5
    tolerance: 3
    unit: degrees/s
  criterion: R as in (R), averaged over flies. The paper gives no test and no count for "many". Reproduced
    when the six means are within tolerance and S4, S12 and S16 have the three largest absolute means of
    the 24. Partially reproduced when at least four of the six are within tolerance.
- id: fig4a-s2-time
  statement: Responses to S2, a stimulus that is itself time reversal symmetric, break time reversal
    symmetry.
  source: Figure 4A; Results, Fly Responses to Certain Edge-Tile Patterns, paragraph 1
  quote: We began by examining responses to two example stimuli, S 2 and S 20 , which elicited responses
    that broke time reversal symmetry
  statistics:
  - about: R[S2] + R[S2_t], in the Figure 4A panel of the repository
    test: Student t test
    p: 0.05
    p_relation: "<"
    corrected: Holm-Bonferroni, 6 comparisons
    n: 8 to 10 flies
  - about: the same quantity in Figure S4A
    test: Student t-test
    p: 0.01
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies
  expected:
    quantity: mean R[S2] + R[S2_t], read from Figure S4A
    value: 13.3
    tolerance: 3.3
    unit: degrees/s
  criterion: Metrics as in (M), test as in (T4). Reproduced when R[S2] + R[S2_t] differs from 0 at a
    corrected p < 0.05 and its mean is within tolerance. The second time metric, R[S2_c] + R[S2_ct], is not
    significant in the paper's panel; it is reported.
- id: fig4b-s20-time
  statement: Responses to S20 break time reversal symmetry.
  source: Figure 4B; Results, Fly Responses to Certain Edge-Tile Patterns, paragraph 1; Figure S4A
  quote: We began by examining responses to two example stimuli, S 2 and S 20 , which elicited responses
    that broke time reversal symmetry
  statistics:
  - about: time metric of S20, both values pooled, Figure S4A
    test: Student t-test
    p: 0.05
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies
  expected:
    quantity: mean pooled time metric of S20, read from Figure S4A
    value: -4.8
    tolerance: 2.1
    unit: degrees/s
  criterion: The paper supports two readings of the test. (a) Figure 4, each of the two time metrics tested
    as in (T4). (b) Figure S4A, the two pooled as in (T5). In the Figure 4B panel of the repository neither
    metric of reading (a) is significant, while under (b) the pooled one is at p < 0.05. Reproduced when a
    time metric differs from 0 at a corrected p < 0.05 under either reading and the pooled mean is within
    tolerance. Both results are shown.
- id: fig4-s2-s20-contrast-and-contrast-time
  statement: Responses to S2 break contrast reversal symmetry but not contrast-time reversal symmetry,
    while responses to S20 break both.
  source: Figure 4A and 4B, parts iii; Figure S4B and S4C
  inferred: Read from the significance marks of the panels; no sentence of the paper states which of these
    metrics are significant for S2 and S20.
  statistics:
  - about: contrast metric of S2, Figure S4C
    test: Student t-test
    p: 0.001
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies
  - about: contrast metric of S20, Figure S4C
    test: Student t-test
    p: 0.001
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies
  - about: contrast-time metric of S20, Figure S4B
    test: Student t-test
    p: 0.001
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies
  - about: contrast-time metric of S2, Figure S4B
    test: Student t-test
    p: 0.05
    p_relation: ">"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies
  criterion: Metrics as in (M), pooled and tested as in (T5). Reproduced when the contrast metric of S2 and
    both the contrast and contrast-time metrics of S20 have a corrected p < 0.05 and the contrast-time
    metric of S2 does not. Partially reproduced when three of the four hold. The unpooled test (T4) is
    shown as a variant.
- id: fig5a-many-break-time
  statement: Many edge-tile stimuli elicit turning that breaks time reversal symmetry, 9 of the 32
    measurements in Figure S4A.
  source: Figure 5A and its title; Figure S4A
  quote: Many stimuli elicit behavior that breaks time reversal symmetry, but stimulus symmetries only
    modestly predict degree of time reversal symmetry breaking.
  statistics:
  - about: S9 and S14
    test: Student t test
    p: 0.001
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies per measurement
  - about: S24, S2 and S5
    test: Student t test
    p: 0.01
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies per measurement
  - about: S24_c, S7_c, S20 and S6
    test: Student t test
    p: 0.05
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies per measurement
  expected:
  - quantity: measurements with a significant time metric, of 32, counted in Figure S4A
    value: 9
    tolerance: 1
  - quantity: mean time metric of S24, read from Figure S4A
    value: -15.5
    tolerance: 3
    unit: degrees/s
  - quantity: mean time metric of S14, read from Figure S4A
    value: 15
    tolerance: 2.5
    unit: degrees/s
  - quantity: mean time metric of S9, read from Figure S4A
    value: -10.4
    tolerance: 1.9
    unit: degrees/s
  criterion: Time metric as in (M), pooled and tested as in (T5) at a corrected p < 0.05. Reproduced when
    the four values are within tolerance; the tolerance of the count is 10% rounded to a whole
    measurement. Partially reproduced when more than one but fewer than 8 measurements are significant.
    The list of significant measurements is compared with the paper's.
- id: fig5b-many-break-contrast-time
  statement: Many edge-tile stimuli elicit turning that breaks contrast-time reversal symmetry, 8 of the 32
    measurements in Figure S4B.
  source: Figure 5B; Discussion, Response Time Reversal Symmetry Breaking Is Not Just Light-Dark
    Asymmetrical Processing; Figure S4B
  quote: a large number of stimuli did not yield symmetrical responses under simultaneous contrast and time
    reversal
  statistics:
  - about: S14, S20, S19 and S5
    test: Student t test
    p: 0.001
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies per measurement
  - about: S6_c
    test: Student t test
    p: 0.01
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies per measurement
  - about: S8, S6 and S7
    test: Student t test
    p: 0.05
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies per measurement
  expected:
    quantity: measurements with a significant contrast-time metric, of 32, counted in Figure S4B
    value: 8
    tolerance: 1
  criterion: Contrast-time metric as in (M), pooled and tested as in (T5) at a corrected p < 0.05.
    Reproduced when the count is within tolerance (10% rounded to a whole measurement). Partially
    reproduced when more than one but fewer than 7 measurements are significant.
- id: figs4c-many-break-contrast
  statement: Many edge-tile stimuli elicit turning that breaks contrast reversal symmetry, 9 of the 32
    measurements in Figure S4C, including several with no net light or dark edges.
  source: Figure S4C; Results, Summarizing Responses to Stimuli with Different Symmetries, paragraph 2
  quote: many stimuli that broke contrast reversal symmetry in responses also had no net light or dark edges
  statistics:
  - about: S20, S9, S19, S6, S2 and S5
    test: Student t-test
    p: 0.001
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies per measurement
  - about: S24
    test: Student t-test
    p: 0.01
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies per measurement
  - about: S8 and S7
    test: Student t-test
    p: 0.05
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies per measurement
  expected:
  - quantity: measurements with a significant contrast metric, of 32, counted in Figure S4C
    value: 9
    tolerance: 1
  - quantity: of these, measurements with net zero light and net zero dark edges (S5, S6, S7, S19, S20)
    value: 5
    tolerance: 1
  criterion: Contrast metric as in (M), pooled and tested as in (T5) at a corrected p < 0.05; net edge
    counts as in (L). Reproduced when both counts are within tolerance (one measurement, as a count is
    whole). Partially reproduced when only the first is.
- id: fig5a-s14-net-zero-edges
  statement: S14 has no net light or dark edges, yet responses to it strongly break time reversal symmetry.
  source: Figure 5A; Results, Summarizing Responses to Stimuli with Different Symmetries, paragraph 2
  quote: Notably, the stimulus S 14 had net 0 light and dark edges but fly responses showed strong symmetry
    breaking with stimulus time reversal.
  statistics:
  - test: Student t test
    p: 0.001
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies
  criterion: Net edge counts of S14 from its encoding, as in (L), and its time metric as in (M) and (T5).
    "Strong" is read from Figure 5A, which lists S14 among the 5 stimuli with the greatest symmetry
    breaking. Reproduced when both net counts are 0, the corrected p < 0.05, and the absolute mean is among
    the five largest of the 32 measurements. Partially reproduced when only the rank fails.
- id: fig5a-contrast-symmetric-stimuli-break-time
  statement: S14 and S4 are both contrast reversal symmetric, and responses to both strongly break time
    reversal symmetry, so the effect is not a mere difference between light and dark processing.
  source: Discussion, Response Time Reversal Symmetry Breaking Is Not Just Light-Dark Asymmetrical
    Processing; Figure 5
  quote: the stimuli S 14 and S 4 are each contrast reversal symmetric but both result in responses that
    strongly break time reversal symmetry
  criterion: Time metric as in (M), pooled and tested as in (T5) for S14 and S4. Reproduced when both have a
    corrected p < 0.05, partially reproduced when one has. The paper is not consistent here, as Figure S4A
    marks S14 at p < 0.001 but has no significance mark for S4 (mean about 6.8 degrees/s, SEM about 2.7). The
    uncorrected p of S4 is shown as a variant, and the notes compare the result with both the sentence
    and the figure.
- id: fig5b-strongest-contrast-time-net-zero
  statement: The six strongest responses that break contrast-time symmetry are all to stimuli with no net
    light or dark edges.
  source: Results, Summarizing Responses to Stimuli with Different Symmetries, paragraph 2; Figures 5B
    and S4B
  quote: The six strongest responses breaking contrast-time symmetry all also had net zero light and dark
    edges
  criterion: Contrast-time metric as in (M), pooled as in (T5), the 32 measurements ranked by absolute mean
    as in Figure S4B; net edge counts as in (L). Reproduced when the first six all have net counts of 0 and
    0. Partially reproduced when the first five have. Figure S4B itself shows only five, as the sixth is S8
    with net counts of +2 and +2, followed by S6 with 0 and 0; the sentence and the figure differ.
- id: fig5c-edge-model-time
  statement: Net light and dark edge counts explain 24% of the variance of the time reversal metric, with a
    significant positive weight on the net dark edges.
  source: Figure 5C; Figure S4A; Results, Summarizing Responses to Stimuli with Different Symmetries,
    paragraph 2
  quote: The linear models accounted for 24 and 0.1% of the variance in the time reversal symmetry and
    contrast-time reversal symmetry metrics. Significant positive weighting was placed on the net dark
    edges in the case of time reversal symmetry
  statistics:
  - about: weight on net dark edges
    test: linear regression, standard CI estimation
    p: 0.001
    p_relation: "<"
  expected:
    quantity: r2 of the edge model for the time metric
    value: 0.236
    tolerance: 0.024
  criterion: Edge model of (L) on the time metric. Reproduced when r2 is within tolerance and the weight on
    net dark edges is positive with p < 0.05 while that on net light edges is not significant (Figure S4A).
    Partially reproduced when only the weights or only r2 agree.
- id: fig5e-edge-model-contrast-time
  statement: Net light and dark edge counts explain almost none (0.1%) of the variance of the contrast-time
    metric, and neither has a significant weight.
  source: Figure 5E; Figure S4B; Results, Summarizing Responses to Stimuli with Different Symmetries,
    paragraph 2
  quote: No significant weighting was placed on net light or dark edges in the case of contrast-time reversal
    symmetry
  criterion: Edge model of (L) on the contrast-time metric. A claim of absence, judged on the paper's test.
    Reproduced when neither weight has p < 0.05, not reproduced when either has. The r2 is reported against
    the printed 0.001; it is given to one digit, so a value that rounds to 0.001 agrees.
- id: fig5d-symmetry-model-time
  statement: The symmetries of the stimulus explain 25% of the variance in the strength of time reversal
    symmetry breaking, with the most significant weight a negative one on space-contrast-time symmetry.
  source: Figure 5D; Figure S4D; Results, Summarizing Responses to Stimuli with Different Symmetries,
    paragraph 3
  quote: These models predicted 25 and 50% of the variance in the time reversal and contrast-time reversal
    behavioral symmetry breaking. The most significant weight was a negative weighting on
    time-space-contrast symmetry for the response time reversal symmetry breaking
  statistics:
  - about: weight on space-contrast-time symmetry
    test: linear regression, standard CI estimation
    p: 0.01
    p_relation: "<"
  expected:
    quantity: r2 of the symmetry model for the time metric
    value: 0.252
    tolerance: 0.025
  criterion: Symmetry model of (L) on the time metric. Reproduced when r2 is within tolerance and, of the six
    symmetry weights (the bias term apart), that on space-contrast-time symmetry has the smallest p, with
    p < 0.05 and a negative sign. Partially reproduced when only the weight or only r2 agrees.
- id: fig5f-symmetry-model-contrast-time
  statement: The symmetries of the stimulus explain 50% of the variance in the strength of contrast-time
    symmetry breaking, with the most significant weight a positive one on contrast-time symmetry.
  source: Figure 5F; Figure S4E; Results, Summarizing Responses to Stimuli with Different Symmetries,
    paragraph 3
  quote: These models predicted 25 and 50% of the variance in the time reversal and contrast-time reversal
    behavioral symmetry breaking. ... and a positive weighting on contrast-time symmetry for the response
    contrast-time reversal symmetry breaking
  statistics:
  - about: weight on contrast-time symmetry
    test: linear regression, standard CI estimation
    p: 0.001
    p_relation: "<"
  expected:
    quantity: r2 of the symmetry model for the contrast-time metric
    value: 0.497
    tolerance: 0.05
  criterion: Symmetry model of (L) on the contrast-time metric. Reproduced when r2 is within tolerance and,
    of the six symmetry weights (the bias term apart), that on contrast-time symmetry has the smallest p,
    with p < 0.05 and a positive sign. Partially reproduced when only the weight or only r2 agrees.
- id: fig5f-net-turning-to-contrast-time-symmetric
  statement: Flies show net turning to stimuli that are unchanged when both time and contrast are reversed.
  source: Results, Summarizing Responses to Stimuli with Different Symmetries, paragraph 3; Figure S4B
  quote: This second case shows that flies exhibited net turning to stimuli that were identical when
    transformed by reversing both time and contrast.
  statistics:
  - about: S5, S14, S19 and S20
    test: Student t-test
    p: 0.001
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies per measurement
  - about: S6_c
    test: Student t-test
    p: 0.01
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies per measurement
  - about: S6
    test: Student t-test
    p: 0.05
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 8 to 11 flies per measurement
  criterion: The contrast-time symmetric stimuli are S5, S6, S13, S14, S19 and S20 (Figure 3). For them the
    contrast-time metric of (M) is the sum of responses to two copies of one stimulus, so a value other than
    0 is net turning. Tested as in (T5). The paper does not say how many must respond. Reproduced when at
    least one measurement is significant for each of the five stimuli marked in Figure S4B (S5, S6, S14, S19
    and S20), partially reproduced when for one to four of them.
- id: figs4cf-contrast-models
  statement: For the contrast reversal metric, net edge counts explain 8% of the variance, with a significant
    negative weight on net light edges, and stimulus symmetries explain 46%, with significant negative
    weights on contrast and space-contrast-time symmetry.
  source: Figure S4C and S4F
  inferred: Read from the r2 values and significance marks printed in Figure S4C and S4F; no sentence of the
    paper states them.
  statistics:
  - about: edge model, weight on net light edges
    test: linear regression, standard CI estimation
    p: 0.001
    p_relation: "<"
  - about: symmetry model, weights on contrast and on space-contrast-time symmetry
    test: linear regression, standard CI estimation
    p: 0.01
    p_relation: "<"
  expected:
  - quantity: r2 of the edge model for the contrast metric
    value: 0.082
    tolerance: 0.008
  - quantity: r2 of the symmetry model for the contrast metric
    value: 0.457
    tolerance: 0.046
  criterion: Both models of (L) on the contrast metric. Reproduced when both r2 are within tolerance and the
    three weights are negative with p < 0.05. Partially reproduced when this holds for one of the two models.
- id: appendix2-space-time-symmetric-null
  statement: For the six space-time symmetric edge-tile stimuli (S7, S8, S15, S16, S19 and S20), the time
    reversal metric cannot be told from 0 once multiple stimuli are corrected for, as the analytical
    result requires.
  source: SI Appendix, Appendix 2, Conditions on the stimulus for the potential to break time reversal
    symmetry (SI page 22)
  quote: When we correct for multiple stimuli, we find that the time reversal metric for this suite of
    stimuli is indistinguishable from 0 (p>0.05), as expected from this derivation.
  statistics:
  - test: Student t-test
    p: 0.05
    p_relation: ">"
    corrected: Holm-Bonferroni within each stimulus, then across the stimuli
    n: 8 to 11 flies per measurement
  criterion: A claim of absence, judged on the paper's test. The SI text does not name the correction across
    stimuli; the code does (figure5.ipynb, cells 30 and 31). The time metric p-values of the eight
    measurements (S7, S7_c, S8, S8_c, S15, S16, S19 and S20), already corrected within stimulus by reading
    (i) of (T5), are corrected again together by Holm-Bonferroni. Reproduced when all eight are >= 0.05, not
    reproduced when any is below. The means are given either way, and one Holm-Bonferroni correction of the
    uncorrected p-values over the eight is shown as a variant.
- id: fig6-model-performance
  statement: Small two-channel networks trained on moving natural scenes typically predict about 90% of the
    variance of scene velocity in held-out data.
  source: Figure S5B; Results, Optimized Neural Networks Predict Stimulus Velocity, paragraph 2
  quote: typical trained models predicted ~90% of the variance in scene velocity of a hold-out test dataset
  data: elsewhere
  where: Panoramic natural scene images of Meyer, Schwegmann, Lindemann and Egelhaaf (2014, paper reference
    31), with the training code at GitHub ClarkLabCode/TimeReversalSymmetry, commit
    7ebd6d636450402f3fb243738fcbc12748122eb1
  expected:
    quantity: test r2 of a typical trained model
    value: 0.9
    tolerance: 0.09
  criterion: Networks as in (N), trained on natural scenes. "Typical" is not defined. The readings are (a)
    the median test r2 over all initializations and (b) the median over models with r2 above 0.8.
    Reproduced when either is within tolerance.
- id: fig6g-models-edges
  statement: Networks trained on natural scenes respond more strongly to light edges than to time-reversed
    light edges (dark edges), so their responses break time reversal symmetry.
  source: Figure 6G; Results, Optimized Model Responses Break Time Reversal Symmetry, paragraph 2
  quote: The trained models responded more strongly to light edges than to time-reversed light edges (dark
    edges), indicating that they had broken time reversal symmetry in their responses
  data: elsewhere
  where: Panoramic natural scene images of Meyer, Schwegmann, Lindemann and Egelhaaf (2014, paper reference
    31), with the training code at GitHub ClarkLabCode/TimeReversalSymmetry, commit
    7ebd6d636450402f3fb243738fcbc12748122eb1
  criterion: Networks as in (N), trained on natural scenes. The paper gives no test. Reproduced when the
    median over models of R_M[S] + R_M[S_t] for the light edges has the sign of R_M[S] and more than half of
    the models share it.
- id: fig6hi-models-sawtooth-s14
  statement: The same networks give nonzero responses to the stationary sawtooth and to S14, so their
    responses to these time symmetric stimuli break time reversal symmetry.
  source: Figure 6H and 6I; Results, Optimized Model Responses Break Time Reversal Symmetry, paragraph 3
  quote: When our trained models were presented with sawtooth stimuli or S 14 , they had nonzero responses
    and time reversal symmetry metrics
  data: elsewhere
  where: Panoramic natural scene images of Meyer, Schwegmann, Lindemann and Egelhaaf (2014, paper reference
    31), with the training code at GitHub ClarkLabCode/TimeReversalSymmetry, commit
    7ebd6d636450402f3fb243738fcbc12748122eb1
  criterion: Networks as in (N), trained on natural scenes. The paper gives no bound for nonzero. It
    compares with networks trained on Gaussian scenes (Figure 7), which is used here. Reproduced when, for
    both stimuli, the MAD of the natural scene networks exceeds that of the Gaussian ones and more than half
    of the natural scene networks have a metric of the same sign. Partially reproduced when for one stimulus.
- id: fig6-models-same-direction-as-flies
  statement: For all three stimuli, networks trained on natural scenes break time reversal symmetry in the
    same direction as flies, but this agreement depends on the contrast of the stimuli.
  source: Results, Optimized Model Responses Break Time Reversal Symmetry, last paragraph; Figure S5C to
    S5E
  quote: these trained models broke time reversal symmetry in the same direction as the fly data ... this
    agreement should not be viewed as significant, since it depends on the stimulus parameters used, such as
    contrast levels
  data: elsewhere
  where: Panoramic natural scene images of Meyer, Schwegmann, Lindemann and Egelhaaf (2014, paper reference
    31), with the training code at GitHub ClarkLabCode/TimeReversalSymmetry, commit
    7ebd6d636450402f3fb243738fcbc12748122eb1; and the fly responses of this paper
  depends_on:
  - fig1f-stationary-sawtooth
  - fig1g-light-edges
  - fig5a-s14-net-zero-edges
  - fig6g-models-edges
  - fig6hi-models-sawtooth-s14
  criterion: Networks as in (N). The sign of the median metric over models at contrast 0.05 is compared with
    the sign of the mean fly metric for the light edges, the sawtooth and S14, with the stimuli in the same
    orientation. It is then computed at the other contrasts of the SI Methods (edges 0.02, 0.1, 0.2 and 0.4;
    sawtooth 0.1, 0.16, 0.18 and 0.2; S14 0.1, 0.2, 0.3 and 0.4). Reproduced when all three signs agree at
    0.05 and the sign changes with contrast for at least one stimulus. Partially reproduced when only one of
    these parts holds.
- id: fig7bc-contrast-reversed-training
  statement: For light edges and the stationary sawtooth, networks trained on contrast reversed natural scenes
    break time reversal symmetry in the opposite direction to networks trained on the original scenes.
  source: Figure 7B and 7C; Results, Time Reversal Symmetry Breaking Depends on the Contrast Distribution in
    the Training Data, paragraph 2
  quote: the models trained on the contrast reversed natural scene data broke time reversal symmetry, but in
    the opposite direction of the models trained on the original natural scene data
  data: elsewhere
  where: Panoramic natural scene images of Meyer, Schwegmann, Lindemann and Egelhaaf (2014, paper reference
    31), with the training code at GitHub ClarkLabCode/TimeReversalSymmetry, commit
    7ebd6d636450402f3fb243738fcbc12748122eb1
  criterion: Networks as in (N), trained on natural scenes and on the same scenes multiplied by -1. Reproduced
    when the median metric over models has opposite signs in the two for both stimuli, partially reproduced
    when for one.
- id: fig7ef-symmetric-training-preserves
  statement: For light edges and the stationary sawtooth, networks trained on phase randomized or Gaussian
    scenes keep time reversal symmetry, with negligible symmetry breaking next to networks trained on
    natural scenes.
  source: Figure 7B, 7C, 7E and 7F; Results, Time Reversal Symmetry Breaking Depends on the Contrast
    Distribution in the Training Data, paragraphs 2 and 3
  quote: This confirmed the strong symmetry breaking by models trained on natural scene statistics, and the
    negligible symmetry breaking by models trained on the phase randomized and Gaussian scenes, except in
    the case of S 14 .
  data: elsewhere
  where: Panoramic natural scene images of Meyer, Schwegmann, Lindemann and Egelhaaf (2014, paper reference
    31), with the training code at GitHub ClarkLabCode/TimeReversalSymmetry, commit
    7ebd6d636450402f3fb243738fcbc12748122eb1
  criterion: Networks as in (N), trained on the four sets of scenes. The paper reports no test and no bound
    for negligible, only the MAD (Figure 7E and 7F). Reproduced when, for both stimuli, the MAD of the phase
    randomized and of the Gaussian networks is below that of both the natural and the contrast reversed
    networks. The ratios are reported. Partially reproduced when for one stimulus.
- id: fig7dg-s14-training
  statement: For S14, networks trained on natural and on contrast reversed scenes break time reversal symmetry
    in a similar way, and networks trained on phase randomized or Gaussian scenes do so less strongly.
  source: Figure 7D and 7G; Results, Time Reversal Symmetry Breaking Depends on the Contrast Distribution in
    the Training Data, paragraph 2
  quote: In the case of S 14 , which is itself contrast reversal symmetric, the contrast reversed, and natural
    scene trained models gave similar responses, which broke time reversal symmetry ... the models trained on
    phase randomized and Gaussian scenes also had responses that broke time reversal symmetry, though less
    strongly than the other two datasets
  data: elsewhere
  where: Panoramic natural scene images of Meyer, Schwegmann, Lindemann and Egelhaaf (2014, paper reference
    31), with the training code at GitHub ClarkLabCode/TimeReversalSymmetry, commit
    7ebd6d636450402f3fb243738fcbc12748122eb1
  criterion: Networks as in (N), trained on the four sets of scenes, tested on S14. Reproduced when the median
    metric has the same sign for natural and contrast reversed scenes and the MAD of both exceeds that of the
    phase randomized and the Gaussian networks. Partially reproduced when one of the two parts holds.
    Whether the Gaussian networks break the symmetry at all is open, as a later sentence says that Gaussian
    scenes never gave models that did; their MAD and the share of models of each sign are reported.
- id: fig7ij-depth-restores-symmetry
  statement: With more layers, networks trained on natural and contrast reversed scenes tend to become more
    time reversal symmetric for light edges and the sawtooth, while those trained on phase randomized and
    Gaussian scenes stay symmetric.
  source: Figure 7I and 7J; Figure S6; Results, Time Reversal Symmetry Breaking Depends on the Contrast
    Distribution in the Training Data, paragraph 4
  quote: as we increased the number of layers, the models trained on the natural scenes and reversed contrast
    scenes tended to become more time reversal symmetric for the edges and sawtooth stimuli, while models
    trained on phase randomized and Gaussian scenes remained time reversal symmetric
  data: elsewhere
  where: Panoramic natural scene images of Meyer, Schwegmann, Lindemann and Egelhaaf (2014, paper reference
    31), with the training code at GitHub ClarkLabCode/TimeReversalSymmetry, commit
    7ebd6d636450402f3fb243738fcbc12748122eb1
  criterion: Networks as in (N) with 2 and 4 channels and 1 to 4 layers. The paper gives no measure of the
    trend. Reproduced when the MAD with 4 layers is below that with 1 layer in at least 6 of the 8 cases (2
    stimuli, natural and contrast reversed scenes, 2 and 4 channels), and at 1 layer the phase randomized and
    Gaussian networks have the lower MAD in each case. Partially reproduced when the depth part holds in 4 or
    5 cases. The bound of 6 is set here, for "tended to".
- id: fig7k-depth-s14
  statement: For S14, networks trained on natural, contrast reversed and phase randomized scenes keep
    breaking time reversal symmetry as depth increases, while those trained on Gaussian scenes do not.
  source: Figure 7K; Results, Time Reversal Symmetry Breaking Depends on the Contrast Distribution in the
    Training Data, paragraph 4
  quote: For S 14 , all models but the one trained on Gaussian scenes continued to break time reversal
    symmetry even as their depth increased
  data: elsewhere
  where: Panoramic natural scene images of Meyer, Schwegmann, Lindemann and Egelhaaf (2014, paper reference
    31), with the training code at GitHub ClarkLabCode/TimeReversalSymmetry, commit
    7ebd6d636450402f3fb243738fcbc12748122eb1
  criterion: Networks as in (N) with 2 and 4 channels and 1 to 4 layers, tested on S14. The paper gives no
    bound for breaking, so the Gaussian networks of the same architecture serve as the comparison.
    Reproduced when, at 4 layers and for both channel numbers, the MAD of each of the other three sets
    exceeds that of the Gaussian set. Partially reproduced when for one or two of the three sets.
- id: appendix1-classical-models-obey
  statement: Classical motion models (the Hassenstein-Reichardt correlator, the motion energy model, the
    optimized gradient model and the Lucas-Kanade method) invert their mean response when any stimulus is
    reversed in time.
  source: SI Appendix, Appendix 1; opening section, paragraph 2
  quote: When a stimulus is played in reverse to these models, their output is exactly inverted from when that
    stimulus is played forward in time.
  data: elsewhere
  where: No recorded data; a derivation in SI Appendix, Appendix 1
  criterion: The derivation needs no data. It is checked by computing the space-time averaged response of the
    four models, as Appendix 1 defines them, to periodic stimuli and their time reversals, with the 24
    edge-tile stimuli of the paper as input. Reproduced when the sum of the two responses is 0 to numerical
    precision for every stimulus and model. The filters and any discretization are open, as the result does
    not depend on them; a time derivative has to be taken symmetrically in time.
- id: appendix2-pairwise-estimators-obey
  statement: A spatially mirror symmetric motion estimator that uses only pairwise correlations must be time
    reversal symmetric, while one that uses higher order correlations may break time reversal symmetry.
  source: SI Appendix, Appendix 2; Results, Time Reversal Symmetry Breaking Depends on the Contrast
    Distribution in the Training Data, last paragraph
  quote: We found that spatially mirror symmetric estimators that rely on only pairwise correlations must be
    time reversal symmetric, while those relying on higher-order correlations may break time reversal
    symmetry.
  data: elsewhere
  where: No recorded data; a derivation in SI Appendix, Appendix 2
  criterion: The derivation needs no data. It is checked with the example second-order kernel of Appendix 2,
    for which the mean response to a stimulus and to its time reversal must sum to 0 to numerical precision
    for all 24 edge-tile stimuli, and with a mirror antisymmetric third-order kernel, for which the sum must
    differ from 0 for at least one stimulus. Appendix 2 gives no third-order example, so its form is open;
    one working example is enough, as the claim is that such estimators may break the symmetry.
EOF
cp $TMPDIR/supp/supp.txt $TMPDIR/supp.txt
python tools/claims_check.py claims/wu-2025.yaml paper/10.1073-pnas.2410768122.txt; echo ---with SI; python tools/claims_check.py claims/wu-2025.yaml paper/10.1073-pnas.2410768122.txt $TMPDIR/supp.txt; grep -n -i 'rather\|—' claims/wu-2025.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/trs; git grep -n -i 'optim\.' HEAD -- 'lib/python/*.py' | head -5; cd 
python - <<'E'
p='claims/wu-2025.yaml'; s=open(p).read()
a="""#   ReLU, 300 epochs, Adam or other optimiser as in the code, learning rate 1e-3, batches of 100, squared
#   error loss (configs_model_base.py)."""
b="""#   ReLU, 300 epochs, learning rate 1e-3, batches of 100, squared error loss (configs_model_base.py), and
#   the optimiser of the training code (lib/python/models). The code computes the test r2 as explained
#   variance (select_trained_models.py), the SI Methods call it the coefficient of determination."""
assert a in s; s=s.replace(a,b)
a="""(ii) p-values corrected as for 6 tests."""
b="""(ii) Holm-Bonferroni
#   with the number of tests set to 6 for every stimulus."""
assert a in s; s=s.replace(a,b)
open(p,'w').write(s)
E
sed -n '60,110p' claims/wu-2025.yaml; python tools/claims_check.py claims/wu-2025.yaml paper/10.1073-pnas.2410768122.txt $TMPDIR/supp.txt; ls -la scripts | head -4; python -c "
import yaml;c=yaml.safe_load(open('claims/wu-2025.yaml'))['claims']
for k in ('quote','inferred','statistics','criterion','expected'): print(k,sum(k in x for x in c))
print('elsewhere',sum(x.get('data')=='elsewhere' for x in c))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/wu-2025.yaml'; s=open(p).read()
i=s.index("#   ReLU, 300 epochs"); j=s.index("#   and 100 in the SI Methods; 500")
s=s[:i]+"""#   ReLU, Adam (train_validate.py), 300 epochs, learning rate 1e-3, batches of 100, squared error loss
#   (configs_model_base.py). The code computes the test r2 as explained variance (select_trained_models.py);
#   the SI Methods call it the coefficient of determination. Initializations are 500 in the Results and code
"""+s[j:]
s=s.replace("""(ii) Holm-Bonferroni
#   with the number of tests set to 6 for every stimulus.
#   Figure S4 was made with (i), so (i) is the main result.""","""(ii) Holm-Bonferroni
#   with the number of tests set to 6 for every stimulus. The code that makes Figure S4 uses (i), so (i) is
#   the main result.""")
open(p,'w').write(s)
E
sed -n 62,90p claims/wu-2025.yaml; python tools/claims_check.py claims/wu-2025.yaml paper/10.1073-pnas.2410768122.txt $TMPDIR/supp.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/wu-2025.yaml` with 37 claims. It passes the checker with 0 problems when the SI Appendix text is supplied alongside the main text.

**Two quotes fail against the main text alone.** `figs2cd-opposite-directions` and `appendix2-space-time-symmetric-null` quote the SI Appendix, and `paper/` holds that only as a PDF. The second reader will need its extracted text.

## Text and code read
- **Paper:** the version of record (PMC11912477) and the full 26-page SI Appendix. I extracted the SI text with a PDF library in a temporary directory.
- **Code:** ClarkLabCode/TimeReversalSymmetry, commit `7ebd6d6`.
- **Data exposure:** that repository includes a copy of the NWB files, and listing it showed me their names. I opened no data files or notebook outputs. The Figure 1 and 4 panel images I read do show individual-fly points.

## Counts

| | Claims |
|---|---|
| Total | 37 |
| With quotes | 35 (the other 2 are marked `inferred`) |
| With statistics | 20 |
| With criteria | 37 |
| With expected values | 11 |
| Marked `data: elsewhere` | 12 (9 network, 2 analytical, 1 on stimulus definitions) |

By the code that writes it, the deposit covers only the 24 edge-tile stimuli. The Figure 1 and S2 claims may therefore not be testable on it.

## Details left open, with readings named
- **Holm-Bonferroni correction:** the legend says 6 comparisons per stimulus; the code uses fewer after pooling. Both are readings.
- **S20 time metric:** either tested separately (Figure 4B, not significant) or pooled (Figure S4A, p < 0.05).
- **"Typical" network fit:** the median r² over all models, or only over those above 0.8.
- **Number of network initializations:** 500 (Results and code) or 100 (SI Methods).
- **No threshold or test given:** "many" stimuli, "negligible" or "nonzero" network responses, and the depth trend. I used figure counts, signs or rank order. The cut-off of 6 of 8 cases for the depth trend is mine and is labelled so.

The code settled the 50 ms window offset, the handling of pooled values and the regression details; alternatives are listed as variants.

## Where the paper contradicts itself
- The Discussion says S4 strongly breaks time symmetry, but Figure S4A shows no significance mark for it.
- The Results say the six strongest contrast-time responses have no net edges, but the sixth in Figure S4B is S8, with +2 and +2.
- Two sentences disagree on whether Gaussian-trained networks break symmetry for S14.

## Missing from the supplied paper
- **Main figures:** these were not supplied. I read the Figure 1E–H and 4A–B significance marks from the repository's images, which may differ from print.
- **Edge-tile means:** the paper gives these only graphically, so I read them by eye from Figures S3 and S4, with the drawn SEM as tolerance.
- **Figures 6 and 7:** the text gives no numbers for symmetry breaking in the networks.

## End of run

49 turns, 12 minutes, $3.26 at API prices, result: success.
