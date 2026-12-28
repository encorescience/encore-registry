# o-connor-2022 · claims · run 51691670944

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; ls -la paper claims tools schemas; wc paper/*.txt; grep -rn 000244 --include=* . -l | head
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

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
 "offset": 43,
 "limit": 156
}
```

```
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*; head -c 1500 paper/*.txt; grep -rl 000244 . --exclude-dir=.git | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls papers; ls claims | grep -i connor; ls papers/datasets | grep -i connor; cat papers/datasets/o-connor-2022.yaml; grep -rl 000244 . --exclude-dir=.git | head; fold -s -w 1000 paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
fold -s -w 1000 paper/*.txt | tail -c +28000 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
fold -s -w 1000 paper/*.txt | tail -c +57000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/000244.yaml; grep -n -A25 "000244" papers/manifest.yaml; grep -n -A12 "000244" targets/dandisets.json targets/description_papers.yaml | cut -c1-1500
```

```
# Whether each paper DANDI:000244 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dandi
  id: '000244'
date: '2026-12-25'
papers:
- doi: 10.1016/j.neuroimage.2022.119735
  relation: IsDescribedBy
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names DANDI:000244 and no other dataset.
736:  '000244':
737-  - doi: 10.1016/j.neuroimage.2022.119735
738-    status: stored
[... 50 more lines not kept]
```

**Agent**

The text file has the full main text and Methods, but no supplement and no figures. I'm checking how earlier runs handled that before deciding whether this is the protocol's stop condition.

**Agent calls Bash**

```bash
grep -il "supplement[^.]*\(not available\|not supplied\|was not\|not in the\|missing\|not read\|could not\)" claims/*.yaml | wc -l; grep -ihE -B1 -A3 "supplement.*(not available|not supplied|missing|not read|not under paper|is not in)" claims/*.yaml | grep '^#' | head -80; grep -rn -i "supplement" docs/*.md .github/workflows/papers.yml | grep -v '^docs/pilot-notes' | cut -c1-400 | head -40; ls paper -A; git log --oneline | head -3
```

```
101
# paper/: main text, Methods, the legends of Figures 1 to 8, of S1 to S29 Figs and of S1 to S7
# Movies. The supplementary figures and movies were not supplied; their legends were read. S1 Data
# (paper/10.1371-journal.pbio.2006732.supp-pbio.2006732.s037.xlsx, the numbers behind S2, S7, S8,
# S14B and S14C, S22 and S23 Figs, per fly) was supplied and read at the check. No PDF was
# supplied. The reference list is empty in the extracted text, so reference 26 (the two-photon data
# the main text states; the full tables of mixed-model results (Table S3, Berg and Gouwens; Table S4,
# Scala) and the supplementary panels were not read, so features of Figure 4G that the text does not
# name have no claim.
#
# Code read. github.com/keon-arbabi/patch-seq-microglia at commit bb5c0e2 (2023-04-11). It holds R
# XML at Europe PMC and Figures 3 to 9 with their supplements from the images eLife publishes. The
# only supplementary file is the transparent reporting form, which was not read. The paper links no
# analysis code ("custom-written scripts in MATLAB"), so no code was read.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# medians it prints (6.0 to 11.5 Hz, 7.8 to 10.0 Hz) were recomputed from the rows to confirm
# the reading. The supplement PDF page could not be rendered in this run. Movie S1 was not read.
# The data descriptor for the deposit (Boran et al. 2020, Sci Data 7, 30,
# doi:10.1038/s41597-020-0364-3, paper/10.1038-s41597-020-0364-3.txt) was read for the
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q https://github.com/YaleMRRC/calPrep && cd calPrep && git log -3 --format='%H %ad %s' && git ls-files | head -100 && git branch -a && wc -l $(git ls-files | grep -E '\.(py|md)$')
```

```
a28fb39bb438ab930f37c000c09befa37d90bc0d Wed Aug 24 11:34:01 2022 -0400 fixed runpreproc bug for singularity option
f802d498186850549e51b7aaa67f656ec5d45876 Wed Aug 24 11:31:15 2022 -0400 updated runpreproc script
5862320556c4e383ac97728e716f0029c2593361 Wed Jun 22 17:45:51 2022 -0400 adding in example preproc config file
README.md
examplePreprocConfig.yml
figs/correct.png
figs/droppedTrigs.png
figs/droppedTrigsFix.png
figs/incorrect.png
figs/preproc.png
genTrigsNii.py
installationFiles/biswebSing.recipe
installationFiles/environment.txt
installationFiles/environment.yml
installationFiles/environmentNoBuild.yml
installationFiles/tmp_delete.txt
runPreproc.py
* master
  remotes/origin/HEAD -> origin/master
  remotes/origin/master
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,140p claims/alasfour-2024.yaml | cut -c1-400; grep -il "wide-field\|widefield\|mesoscale" claims/*.yaml | head
```

```
# Claims for Alasfour & Gilja (2024), Front. Hum. Neurosci. 18:1388267, "Consistent
# spectro-spatial features of human ECoG successfully decode naturalistic behavioral states",
# on dandiset 000055 (AJILE12).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-10, protocol pilot-14 as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC11169785), in
# paper/10.3389-fnhum.2024.1388267.txt: abstract, Introduction, Methods, Results, figure legends
# (Figures 1 to 7), Table 1, Discussion and Data availability statement. The paper has no
# supplement (PMC lists none, and the text cites none). No PDF was supplied, so the figures
# could not be read; every claim rests on the text and the legends. Values shown only in the
# figures (per-feature accuracies, confidence intervals, the finite chance level, the
# per-participant matrices and curves) are not known here.
#
# Code read. None. The paper links no analysis code and names no software or toolbox.
#
# Data the paper used. Five of the twelve AJILE12 participants (Peterson et al., 2022), 2 male
# and 3 female, numbered 1, 2, 4, 5 and 8 in Table 1, chosen as those with at least 1 h of the
# behaviours of interest, in epilepsy monitoring with ECoG placed for clinical needs.
# Post-surgical days 3 to 7 only. ECoG at 1 kHz, preprocessed as in AJILE12 (median removed,
[... 130 more lines not kept]
```

**Agent**

calPrep only drives the preprocessing. I'll read it, then the BioImage Suite module that does the work, and check whether the graph theory code was ever linked.

**Agent calls Bash**

```bash
cd $TMPDIR/code/calPrep; cat runPreproc.py examplePreprocConfig.yml README.md; grep -n "def \|argparse\|add_argument" genTrigsNii.py | head -80; grep -niE "graph|network|connectom|parcel|atlas|seed|global.signal|gsr" -r . --include=*.py --include=*.md --include=*.yml | head -20
```

```
<persisted-output>
Output too large (33.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fb309687-225a-47a8-ba4f-375648c2f93a/tool-results/b1ez9fm5d.txt

Preview (first 2KB):
import os
import numpy as np
import pandas as pd
import nibabel as nb
import scipy as sp
import os
import pdb
import glob
import argparse


def runBiswebCa2(ipDict,hpc=0,sing=1):

    '''
    Run the bisweb script via the command line here
    Provide all arguments for the script in the input
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; git clone -q --depth 1 --filter=blob:none --sparse https://github.com/bioimagesuiteweb/bisweb && cd bisweb && git sparse-checkout set biswebpython >/dev/null 2>&1; git log -1 --format='%H %ad'; grep -rliE "optical|calcium|photobleach|regressOut|bleach" biswebpython | head -20; for o in YaleMRRC; do curl -s "https://api.github.com/orgs/$o/repos?per_page=100" | python3 -Ic "import json,sys; [print(r['full_name'],'|',r['description'],'|',r['pushed_at']) for r in json.load(sys.stdin)]"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 1,400p bisweb/biswebpython/modules/calciumPreprocess.py; ls bisweb/biswebpython/scripts; cat calPrep/examplePreprocConfig.yml
```

```
# LICENSE
# 
# _This file is Copyright 2018 by the Image Processing and Analysis Group (BioImage Suite Team). Dept. of Radiology & Biomedical Imaging, Yale School of Medicine._
# 
# BioImage Suite Web is licensed under the Apache License, Version 2.0 (the "License");
# 
# - you may not use this software except in compliance with the License.
# - You may obtain a copy of the License at [http://www.apache.org/licenses/LICENSE-2.0](http://www.apache.org/licenses/LICENSE-2.0)
# 
# __Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.__
# 
# ENDLICENSE

import sys
import numpy as np
import biswebpython.core.bis_basemodule as bis_basemodule
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 60,251p calPrep/runPreproc.py; cat bisweb/biswebpython/scripts/calcium_pipeline.py | head -150; cat bisweb/biswebpython/modules/dualImageRegression.py | head -120; grep -v '^$' calPrep/README.md | cut -c1-600 | head -190
```

```
<persisted-output>
Output too large (38.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fb309687-225a-47a8-ba4f-375648c2f93a/tool-results/baa9zkhi9.txt

Preview (first 2KB):
if __name__ == '__main__':

   

    # Input arguments    
    parser=argparse.ArgumentParser(description='Run script to iterate over organized calcium data and run preprocessing')
    parser.add_argument('outputDir',type=str,help="Path to output directory")
    parser.add_argument('humanMadeMasks',type=str,help='Path to where we keep the manually made masks')
    parser.add_argument('configFile',type=str,help='Path to preprocessing configuration file (yml)')
    parser.add_argument('singPath',type=str,help='Path to bisweb calcium preproc singularity file')
    parser.add_argument('--singSwitch',type=int,help='1 if singPath is singularity image, 0 if it is python path',default=1)
    parser.add_argument('--pythonPath',type=str,help='if running via python script instead of singularity image please give path to appropriate python installation',default='python3')
    parser.add_argument('--tag',type=str,help='substring to run only subset of data',default='ses') 
    parser.add_argument('--hpc',type=str,help='If true will print commands to text file called joblist.txt',default=0) 

    args=parser.parse_args()
[... 34 more lines not kept]
```

**Agent**

The script that actually ran is `calciumPreprocess2.py`, inside the container. The recipe should say which branch it came from.

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat calPrep/installationFiles/biswebSing.recipe; cat bisweb/biswebpython/utilities/calcium_analysis.py; git -C bisweb ls-remote --heads origin | grep -iE "cal|dave|optical|sing" ; find bisweb -name "*alciumPreprocess2*"; curl -s "https://api.github.com/search/repositories?q=calciumPreprocess2" | head -c 600
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -niE "dandi|frames|10 ?hz|session|motion|exclud|photobleach|regress|exp|order|QC|displacement" calPrep/README.md | cut -c1-400 | head -80
```

```
67:Essentially the code expects data in the following pseudo format, for Tif Files: 
69:{datasetName}/ses-{sessionLabel}/{subID}/ca2/{datasetName}_{subID}_ses-{sessionLabel}_{date}_{runNumber}_{taskLabel}_part-{partNumber}.tif
73:{datasetName}/ses-{sessionLabel}/{subID}/ca2/{datasetName}_{subID}_ses-{sessionLabel}_{dateAndTime}.mat
86:python genTrigsNii.py organizedData/ preprocDir/ qcFigs/ triggerFix.csv
99:preprocDir/SLC/ses-2/animal06/ca2/SLC_animal06_ses-2_2019-01-17_EPI1_REST/part-00/OpticalOrder.csv
103:preprocDir/SLC/ses-2/animal06/ca2/SLC_animal06_ses-2_2019-01-17_EPI1_REST/part-01/OpticalOrder.csv
107:preprocDir/SLC/ses-2/animal06/ca2/SLC_animal06_ses-2_2019-01-17_EPI1_REST/part-02/OpticalOrder.csv
112:As well as this, there will be quality control figures present in the quality control (qcFigs) directory. You should look at each of these to ensure that the automatic split worked appropriately. Below are two examples, one correct, one incorrect, of "successfully" split data. For the incorrect example, you should use the semi automated functions detailed later.
138:  - The second method (autoFix) is useful in the case that there is a skipped frame at some point (in which case the order of the wavelengths will swap at some point). It is based on the mean intensity of each frame, and assumes that there are two distributions of data (cyan and uv) with significantly different means. In this case it will assign all frames in the distribution with the higher m
139:- The code will generate plots of both methods applied to the data and deposit them in the quality control directory, in this case called qcFigs/triggerFix/ (autogenerated). 
160:- Four files can be produced in the qcFigs/triggerFix directory. The will have the same name as the tif file, along with a suffix. They are:
167:- The autoFix method works off of the distribution of the data, but can be thrown off if the cyan and uv distributions are far in terms of mean magnitude and artifactual frame is relati
[... 23 more lines not kept]
```

**Agent**

The recipe checks out the `calcium` branch of bisweb, so that's the version to read.

**Agent calls Bash**

```bash
cd $TMPDIR/code/bisweb; git fetch -q --depth 1 --filter=blob:none origin calcium && git log -1 --format='%H %ad %s' FETCH_HEAD; git ls-tree -r --name-only FETCH_HEAD biswebpython | grep -i calcium; for f in $(git ls-tree -r --name-only FETCH_HEAD biswebpython | grep -iE 'calciumPreprocess2|calcium_analysis'); do echo "=== $f"; git show FETCH_HEAD:$f > $TMPDIR/code/$(basename $f); wc -l $TMPDIR/code/$(basename $f); done; grep -n "def " $TMPDIR/code/calcium*.py; sed -n '/def directInvoke/,$p' $TMPDIR/code/calciumPreprocess2.py | head -420
```

```
b7b5c5a769fcd7e47212ee6e575a8dcbdf1de0cc Tue Aug 23 21:47:36 2022 -0400 added in switch to turn off photobleaching and to toggle applying cyan moco params to uv
biswebpython/modules/calciumPreprocess.py
biswebpython/modules/calciumPreprocess2.py
biswebpython/scripts/calcium_pipeline.py
biswebpython/utilities/calcium_analysis.py
biswebpython/utilities/calcium_image.py
=== biswebpython/modules/calciumPreprocess2.py
1230 /tmp/claude-1001/code/calciumPreprocess2.py
=== biswebpython/utilities/calcium_analysis.py
240 /tmp/claude-1001/code/calcium_analysis.py
/tmp/claude-1001/code/calciumPreprocess2.py:52:    def __init__(self):
/tmp/claude-1001/code/calciumPreprocess2.py:56:    def createDescription(self):
/tmp/claude-1001/code/calciumPreprocess2.py:166:    def computeMotionCorrection(self,image,paramSpec, regFrame='middle'):
/tmp/claude-1001/code/calciumPreprocess2.py:259:    def applyMotionCorrection(self,image,transform,ref=None,downsample = 2):
/tmp/claude-1001/code/calciumPreprocess2.py:297:    def smoothImage(self, ipImg, width=16):
/tmp/claude-1001/code/calciumPreprocess2.py:311:    def writeNiiImg(self,opArr, opname, opDims, opAffine, reshape4D = False):
/tmp/claude-1001/code/calciumPreprocess2.py:335:    def loadNiiImgDiffOrient(self,ipName):
/tmp/claude-1001/code/calciumPreprocess2.py:356:    def processDictEntry(self, ipDict, opFold = None, dimsOp = None, aff = None, reshape4D = True, fsuffix = '.nii.gz', loadData = False):
/tmp/claude-1001/code/calciumPreprocess2.py:407:    def makeQcPlotImg(self,img1,img2,opname,stitle):
/tmp/claude-1001/code/calciumPreprocess2.py:446:    def makeQcPlotMotion(self,blueTransform,uvTransform,opname,stitle):
[... 426 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 42,240p calcium_analysis.py; sed -n 297,310p calciumPreprocess2.py; sed -n 1040,1230p calciumPreprocess2.py; grep -n "wvlt\|Regression(\|topHat\|dFF(\|bandpass\|expReg" calciumPreprocess2.py; sed -n 175,190p calPrep/README.md
```

```
def expRegression(blueMovie,uvMovie,mask):

    # Import bis_objects and drift correction script
    #from biswebpython.modules.driftCorrectImage import driftCorrectImage
    #import biswebpython.core.bis_objects as bis_objects
    

    # Make sure we have a time dimension in the input data
    blueShape = blueMovie.shape
    uvShape = uvMovie.shape
    maskShape = mask.shape

    

    if (len(blueShape) == 3) and (len(uvShape) == 3):
        print('Both input images are 3D, assuming third dimension is time and reshaping')
        blueMovie=np.reshape(blueMovie,[blueShape[0]*blueShape[1],blueShape[2]])
        uvMovie=np.reshape(uvMovie,[uvShape[0]*uvShape[1],uvShape[2]])
    elif (len(blueShape) == 4) and (len(uvShape) == 4):
        print('Both input images are 4D, assuming fourth dimension is time and reshaping')
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
for u in "https://api.github.com/search/repositories?q=mesoscale+calcium+graph+theory" "https://api.github.com/search/repositories?q=calPrep"; do curl -s "$u" | python3 -Ic "import json,sys; d=json.load(sys.stdin); print(d.get('total_count')); [print(r['full_name'],r['description']) for r in d.get('items',[])[:10]]"; done; cat .github/workflows/papers.yml | grep -n -i "supp\|figure" | head -20; curl -s https://api.dandiarchive.org/api/dandisets/000244/versions/0.260909.1523/info/ | python3 -Ic "import json,sys; d=json.load(sys.stdin); m=d['metadata']; print(m['name'],'\n',m['description'],'\n',m.get('assetsSummary',{}).get('numberOfSubjects'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 -c "
from scipy import stats
import numpy as np
t=26.73
for p in (1.35e-60,1.31e-58):
    lo,hi=5,2000
    for _ in range(100):
        m=(lo+hi)/2
        if 2*stats.t.sf(t,m)>p: lo=m
        else: hi=m
    print(p,m)
print(1.31e-58/1.35e-60)
" || pip list 2>/dev/null | grep -i scipy
python3 - <<'E'
import re
t=open('paper/10.1016-j.neuroimage.2022.119735.txt').read()
for k in ['T = 2','Bonferroni','60 regions','median of the mean','per hemisphere','Supplementary Fig','Supplementary Table','Supplemental']:
    for m in re.finditer(re.escape(k),t): print(k,'|',t[max(0,m.start()-60):m.end()+80].replace('\n',' '))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
from math import *
def p2(t,v):
    # two-sided tail by integration, substitution x=t+u
    c=exp(lgamma((v+1)/2)-lgamma(v/2))/sqrt(v*pi)
    f=lambda x:c*exp(-(v+1)/2*log1p(x*x/v))
    n=20000;h=40/n   # tail 0..40 beyond t
    s=f(t)+f(t+40)
    for i in range(1,n): s+=(4 if i%2 else 2)*f(t+i*h)
    return 2*s*h/3
print('check t=2,v=10 (expect .0734)',p2(2,10))
for p in(1.35e-60,1.31e-58):
    lo,hi=20,3000
    for _ in range(40):
        m=(lo+hi)/2
        if p2(26.73,m)>p: lo=m
        else: hi=m
    print(p,m)
print(1.31e-58/1.35e-60)
E
```

```
check t=2,v=10 (expect .0734) 0.07338803476935694
1.35e-60 158.4537680446192
1.31e-58 148.45399641622862
97.03703703703704
```

**Agent calls Bash**

```bash
cat > claims/o-connor-2022.yaml <<'EOF'
# Claims for O'Connor et al. (2022), NeuroImage 264:119735, "Functional network properties
# derived from wide-field calcium imaging differ with wakefulness and across cell type", on
# dandiset 000244.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read. The version of record from Europe PMC (PMC9808917, JATS XML flattened), in
# paper/10.1016-j.neuroimage.2022.119735.txt: Introduction, Results, Discussion, Methods,
# legends of Figures 1 to 7 and Tables 1 to 4.
# Not read. The supplement (Supplementary Figures 1 to 11 with their legends, and Supplementary
# Table 1, which "The results of all statistical tests are shown in") was not supplied, nor was a
# PDF, so no figure was seen. The main findings rest on Figures 3 to 7, whose directions, test and
# threshold are in the Results, Methods and legends. The p-values and test statistics behind
# Figure 6 are only in its stars and in Supplementary Table 1, so the claims on Figure 6 carry no
# statistics. Claims on Supplementary Figures 1 to 4 and 6 to 8 rest on the Results or Methods
# sentence that states the finding, and each says so.
#
# Code read. The paper links its preprocessing pipeline only.
# - github.com/YaleMRRC/calPrep at a28fb39 (2022-08-24): channel splitting (genTrigsNii.py), a
#   driver (runPreproc.py), a parameter file (examplePreprocConfig.yml), a container recipe.
# - github.com/bioimagesuiteweb/bisweb, branch calcium, which the recipe checks out, at b7b5c5a
#   (2022-08-23): biswebpython/modules/calciumPreprocess2.py and
#   biswebpython/utilities/calcium_analysis.py, the preprocessing itself.
# Neither holds code for the atlas, global signal regression, connectomes, seed maps, graph
# measures, tests or power spectra.
#
# Data the paper used. 23 mice, awake or anesthetized, 14 to 16 weeks old, mixed sex, sex of each
# animal not available. SLC, excitatory neurons (Slc17a7-cre/Camk2a-tTA/TITL-GCaMP6f or Ai93),
# 8 mice, imaged awake and, on a different day, under 0.5% isoflurane. PV, 4 mice, SOM, 5 mice,
# and VIP, 6 mice (each cre/Ai162), imaged awake. At least 60 minutes of spontaneous data per
# animal and condition, in runs of 10 minutes; four runs left out for motion. The run counts per
# group are not given and the four runs are not named. Dual-wavelength imaging, cyan
# (GCaMP-sensitive) and violet (GCaMP-insensitive) frames interleaved at 20 Hz, so 10 Hz each.
# The awake SLC data serve both comparisons. The archive describes the dandiset as dual-wavelength
# imaging of mouse isocortex, awake and anesthetized with excitatory indicators, and awake with
# PV, SOM and VIP indicators; it is meant to hold all of these.
#
# Outside data. Regions and networks come from a 2D version of the Allen CCFv3 atlas that the
# authors made by projecting it through their own MRI space (Methods 5.6). The paper gives no
# location for that 2D atlas. The CCFv3 annotation is at atlas.brain-map.org. Every claim uses the
# atlas for its seeds or regions, so every claim is data with_inputs.
#
# Method fixed by the paper. Criteria refer to these by number.
# M1 Preprocessing (Methods 5.4, Phase 2, steps 1 to 7). On both wavelengths, a 16-pixel median
#    filter used only to estimate rigid motion (normalized mutual information, reference the
#    middle frame of the first file); a 4-pixel median filter; the motion parameters applied;
#    downsampling by 2 in each spatial dimension; the files of a run joined; photobleach
#    correction; pixelwise regression of the violet from the cyan series. From the code
#    (calcium_analysis.py): the photobleach fit is an exponential fitted to the mean series of the
#    mask, and each pixel is divided by the fit scaled to a minimum of 1 (expRegression); the
#    violet coefficient is a least-squares slope with no intercept, fitted on the corrected series
#    with the mean of the removed trend added back, and applied to the corrected violet series
#    (twoWavelengthRegression).
# M2 Global signal regression, then registration to the common space by a manual affine
#    transform per dataset (Results, Data analysis; Methods 5.4, Phase 4).
# M3 Bands. Butterworth band-pass, infra-slow 0.008-0.2 Hz and delta 0.4-4.0 Hz (Results,
#    Functional connectivity).
# M4 Connectomes. Pearson's correlation of the mean series of each pair of Allen regions,
#    Fisher z-transformed (Results, Functional connectivity; Methods, Analysis methods). Network
#    values are the average of the region pairs within or between networks, in both hemispheres and
#    between them, averaged across runs (Figure 3 legend). Nine networks, anterior cingulate,
#    prelimbic, temporal association, motor, somatosensory, visual, posterior parietal,
#    retrosplenial and auditory, give 9 within and 36 between values per group and band.
# M5 Seed maps. Pearson's correlation of each pixel with the seed. Seeds are the centroids of the
#    left primary visual cortex, the left somatosensory cortex barrel field, and the combined left
#    retrosplenial areas, dorsal, ventral and lateral agranular (Methods, Analysis methods). Each
#    group's map is the average of all its spontaneous runs, and a difference map is the
#    difference of two group maps, awake minus anesthetized for wakefulness (Results, Seed-based
#    connectivity differences with wakefulness).
# M6 Graphs. Connectomes binarized on absolute connectivity strength at the 60th percentile
#    (Figure 6), and at the 40th and 50th (Supplementary Figures 6 and 7). Global efficiency,
#    transitivity, modularity and characteristic path length (CPL) by the formulas in Methods,
#    Analysis methods, computed with NetworkX (Methods, Python packages).
# M7 Test. Welch's t-test between groups with Bonferroni correction, significant at p <= 0.05
#    (Figure 6 legend).
# M8 Random control. Artificial connectomes with edges drawn from a truncated normal
#    distribution, binarized and measured as the data are (Methods, Generation of control).
# M9 Spectra. FFT of each region's series after a wide band-pass, 0.008-5 Hz (Methods, Analysis
#    methods), averaged over all spontaneous runs of a group, bins normalized by the group's low
#    frequency content (Figure 7 legend).
#
# Details neither the paper nor its code fixes, with the readings the text allows. In each, (a)
# is the reading the text best supports. The main analysis takes (a) throughout, and each other
# reading is run with the rest held at (a). An outcome that changes with one of them rests on an
# assumption.
# O1 The 2D atlas. Readings: (a) the authors' own 2D atlas, if it can be found; (b) a dorsal
#    projection of the CCFv3 annotation, grouped into the nine networks. The projection method of
#    (b) is a choice the paper does not make.
# O2 Regions used. "60 regions per hemisphere belonging to 9 networks. Four regions were excluded
#    ... giving 56 total". Readings: (a) 56 per hemisphere, 112 nodes, as the Figure 3 legend
#    averages pairs in both hemispheres and between them; (b) 56 nodes, each region averaged over
#    the hemispheres. The four regions are not named; "very small representation" is read as the
#    four with the fewest pixels.
# O3 Normalized fluorescence. Table 2 lists dF/F as applied and the Figure 1 legend normalizes to
#    the pixel's mean, but the steps of Phase 2 leave it out and calciumPreprocess2.py does not
#    call it. It scales pixels, so it changes region averages. Readings: (a) not applied, as the
#    Methods and code have it; (b) each pixel divided by its mean before the violet regression, as
#    dFF in calcium_analysis.py does.
# O4 Band-pass filter. The paper gives no order or phase. calcium_analysis.py holds bandpassFilt,
#    a Butterworth of order 10 run forward only (sosfilt), which the pipeline never calls and
#    whose band is 0.08-0.2 Hz. Readings: (a) that filter with the paper's bands; (b) a low-order
#    zero-phase Butterworth (order 2, a standard choice).
# O5 Global signal. Not defined. The standard choice is the mean over the pixels in the brain mask,
#    removed from each pixel by least squares before filtering. Filtering first is a variant.
# O6 Unit of observation for Figure 6. Not stated. Readings: (a) one graph per 10-minute run, as
#    connectomes, maps and spectra are all averaged across runs or scans; (b) one graph per mouse
#    and condition, from the mean of its connectomes. With (a), runs of one mouse are not
#    independent; the test is run as the paper describes it.
# O7 Bonferroni family. Not stated. Readings: (a) the comparisons drawn in one panel (one measure
#    and one row of Figure 6, both bands, including those with the random results); (b) the
#    comparisons of one measure within one band; (c) every comparison in Figure 6.
# O8 Percentile. "based on the distribution of connectivity values" can be (a) the percentile of
#    each connectome's own values, which gives all graphs the same density; or (b) one threshold
#    from the values of all connectomes in the band pooled, which lets density differ. Edges are
#    the off-diagonal pairs at or above the threshold, as graphs grow denser at lower percentiles.
# O9 "Absolute connectivity strength". Readings: (a) the magnitude of the correlation, so strong
#    anticorrelations are edges; (b) the signed value.
# O10 Communities for modularity. The formula takes a partition the paper does not describe.
#    Readings: (a) the partition that greedy modularity maximization finds in NetworkX, the package
#    the paper names; (b) Louvain; (c) the nine Allen networks. The resolution is not given; 1 is
#    the standard choice.
# O11 CPL. The text calls it "the median of the mean of all pairwise path lengths", the formula is
#    the mean over ordered pairs. Readings: (a) the formula; (b) the median over nodes of each
#    node's mean path length. For a graph that is not connected, readings: (i) the largest
#    connected component; (ii) all pairs joined by a path; (iii) the graph is left out.
# O12 Seed series. Readings: (a) the pixel at the centroid; (b) the mean series of the seed's
#    region ("the seed based on the 2D Allen anatomical atlas").
# O13 Places in a map. The paper describes maps by eye and gives no measure. Values are averaged
#    over atlas regions. "Around the seed" is the seed's region and "contralateral" its homologue.
#    "Anterior" can be (a) the motor, anterior cingulate and prelimbic networks, or (b) all cortex
#    anterior to the midpoint of the atlas along the anterior-posterior axis. "Posterior" can be
#    (a) the visual, retrosplenial and posterior parietal networks, or (b) all cortex behind that
#    midpoint. Seed and homologue are left out of both.
# O14 Averaging of maps. Runs averaged as (a) correlations, as the maps are of Pearson's
#    correlation, or (b) Fisher z values.
# O15 Spectrum normalization. "Bins are normalized based on the low frequency content by group".
#    Readings: (a) divided by the group's mean power in the lowest bin at or above 0.008 Hz;
#    (b) divided by its mean power over the infra-slow band. Under (b) the mean over that band is 1
#    in every group, so (b) cannot decide a comparison of that mean. Power is the squared FFT
#    magnitude (standard choice).
# O16 The four runs left out for motion. No threshold or list is given. Readings: (a) every
#    spontaneous run the dandiset holds; (b) without the four runs with the largest framewise
#    displacement.
schema_version: 2
paper: doi:10.1016/j.neuroimage.2022.119735
claims:
- id: fig3-within-above-between
  statement: Connectivity within the Allen networks is higher than connectivity between them,
    across groups and frequency bands (Welch t-test, T = 26.73).
  source: Results, Functional connectivity; Figure 3B to 3F and legend
  quote: Across all groups, and between frequency bands, the network connectomes show a high degree of
    similarity as well as high within, relative to between, network connectivity (Welch t-test, T =
    2.673e+01, Bonferroni corrected p = 1.31e-58)
  statistics:
  - about: within against between network connectivity, Results
    test: Welch t-test
    statistic: T = 2.673e+01
    p: 1.31e-58
    corrected: Bonferroni
  - about: the same test, as printed in the Figure 3 legend with no correction named
    test: Welch t-test
    statistic: T = 2.673e+01
    p: 1.35e-60
  data: with_inputs
  expected:
  - quantity: Welch T, within against between network connectivity
    value: 26.73
    tolerance: 2.673
  criterion: Connectomes and network values as M1 to M4. The observations are not stated. Readings
    are (a) the 90 within and 360 between values of the five groups and two bands pooled; (b) the
    network values of every run, group and band pooled; (c) one test per group and band. Reading (a)
    fits the printed result, as T = 26.73 with p = 1.35e-60 implies about 158 degrees of freedom,
    which (a) can give and a test over all runs is unlikely to. Reproduced when T is within
    tolerance and within exceeds between at p < 0.05 under one reading. Partially reproduced when
    within exceeds between at p < 0.05 and T is outside the tolerance under every reading. Not
    reproduced otherwise. The two printed p-values differ by a factor of 97, which the paper does
    not explain; p is reported and not matched.
- id: fig3-connectomes-similar
  statement: Network connectomes are highly similar across the five groups and between the
    infra-slow and delta bands.
  source: Results, Functional connectivity; Figure 3B to 3F and legend
  quote: Connectomes show a high degree of similarity across groups and between frequency bands
  data: with_inputs
  criterion: The paper gives no measure or threshold for similarity. Judged on the 45 network values
    (M4) of each group and band, by Pearson's correlation (Spearman's as a second reading) between
    groups within a band (20 pairs) and between bands within a group (5 pairs). Reproduced when all
    25 correlations are positive at p < 0.05, partially reproduced when 13 to 24 are, not reproduced
    below 13. The threshold is a choice the paper does not make; the smallest and median correlation
    are reported.
- id: fig3-somatosensory-visual-lower-within
  statement: The somatosensory and visual networks have moderately lower within-network
    connectivity than the other networks, across groups and bands.
  source: Results, Functional connectivity; Figure 3B to 3F
  quote: Across groups and frequency bands, the somatosensory and visual networks show moderately
    reduced within network synchrony relative to other networks
  data: with_inputs
  criterion: The paper reports no test. For each of the 10 group and band combinations, the
    within-network values (M4) of the somatosensory and of the visual network are each compared with
    the mean of the other seven networks. Reproduced when both are lower in all 10 combinations,
    partially reproduced when both are lower in 6 to 9, not reproduced otherwise. The size of the
    reduction is reported.
- id: suppfig1-within-higher-infraslow
  statement: Within-network connectivity is in general higher in the infra-slow band, for the
    different brain states and cell types.
  source: Results, Functional connectivity, last sentences, citing Supplementary Figure 1
  quote: In general, within network connectivity was higher in the infraslow frequency band for
    different brain states and cell types
  data: with_inputs
  criterion: Supplementary Figure 1 and its legend were not supplied and no test is named. Readings
    are (a) within-network values (M4) are higher in the infra-slow than in the delta band in each
    group; (b) the difference matrices between groups (awake minus anesthetized, and between cell
    types) have larger within-network differences in the infra-slow band. Under (a), reproduced when
    the mean over the nine networks is higher in the infra-slow band in all five groups, partially
    when in three or four. Under (b), reproduced when the mean absolute within-network difference is
    larger in the infra-slow band for all seven group comparisons (one of wakefulness, six of cell
    type), partially when for four to six. Reading (a) is the one the sentence best supports.
- id: fig4-range-greater-infraslow
  statement: Seed maps show a greater range of correlations and anticorrelations in the infra-slow
    band than in the delta band, in both wakefulness states and in all cell types.
  source: Results, Seed-based connectivity differences with wakefulness, paragraph 2, Figure 4; and
    Results, Seed-based connectivity differences between neural populations, paragraph 2, Figure 5
  quote: The data exhibit a greater range of (anti)correlations in the infra-slow frequency band when
    compared to the delta band ... A greater range of (anti)correlation values are observed in the
    infra-slow compared to the delta band
  data: with_inputs
  criterion: Group maps as M5, for three seeds and five groups (15 maps per band). Range is read as
    (a) the maximum minus the minimum over cortical pixels, or (b) the 95th minus the 5th
    percentile, which the seed's own peak does not set. Reproduced when the infra-slow range is
    larger for all 15, partially reproduced when for 8 to 14, not reproduced otherwise.
- id: fig4-seed-maps-bilateral
  statement: In awake and anesthetized SLC mice, seed maps have high correlations around the seed
    and in the contralateral region, and are bilaterally symmetric, as are the maps of their
    difference.
  source: Results, Seed-based connectivity differences with wakefulness, paragraph 2; Figure 4
  quote: seed-based maps for awake and anesthetized states (columns 1 & 2) show high correlation values
    around the seed and in contralateral regions as well as a high degree of bilateral symmetry. When
    wakefulness states are compared (column 3), the difference maps also show bilateral symmetry
  data: with_inputs
  criterion: Judged by eye in the paper, with no measure. For each of the 12 state maps (three seeds,
    two bands, two states; M5), two conditions are checked. First, the mean correlation in the seed's
    region and in its homologue each exceed the mean over all other regions. Second, region means in
    the left and right hemispheres correlate positively across region pairs, the seed's own pair left
    out (Pearson, p < 0.05). The second condition is also checked on the six difference maps.
    Reproduced when all hold, partially reproduced when more than half of the 18 maps meet theirs,
    not reproduced otherwise. The measure of symmetry is a choice the paper does not make.
- id: fig4-retrosplenial-anesthesia
  statement: For the retrosplenial seed, in both bands, anesthesia increases synchrony around the
    seed and with the contralateral region, and increases anticorrelation with anterior regions.
  source: Results, Seed-based connectivity differences with wakefulness, paragraph 3; Figure 4,
    retrosplenial seed
  quote: Overall, we observe an increase in local and contralateral synchrony, and an increase in
    long-range asynchrony with anesthesia. This pattern is replicated in the delta band
  data: with_inputs
  criterion: Awake minus anesthetized difference maps of the SLC mice (M5), places as O13. In each
    band, three signs are checked. The difference is negative in the seed's region, negative in its
    homologue, and positive in the anterior regions, where the anesthetized map is itself negative.
    Reproduced when all three hold in both bands, partially reproduced when all three hold in one
    band only, not reproduced otherwise. The paper reports no test for the maps; the differences and
    their spread over mice are reported.
- id: fig4-somatosensory-anesthesia-infraslow
  statement: For the somatosensory seed in the infra-slow band, anesthesia increases synchrony around
    the seed and with the contralateral region, and increases asynchrony with anterior regions.
  source: Results, Seed-based connectivity differences with wakefulness, paragraph 4; Figure 4,
    somatosensory seed, upper half
  quote: an increase in local synchrony, and synchrony with the contralateral seed-region, as well as an
    increase in asynchrony with anterior regions with induced loss of wakefulness
  data: with_inputs
  criterion: As fig4-retrosplenial-anesthesia, for the somatosensory seed and the infra-slow band
    only (M5, O13). Awake minus anesthetized is negative in the seed's region, negative in its
    homologue and positive in the anterior regions. Reproduced when all three hold, partially
    reproduced when two do, not reproduced otherwise.
- id: fig4-somatosensory-anesthesia-delta
  statement: For the somatosensory seed in the delta band, anesthesia increases synchrony more
    widely, including with anterior regions, and increases asynchrony with visual areas.
  source: Results, Seed-based connectivity differences with wakefulness, paragraph 4; Figure 4,
    somatosensory seed, lower half
  quote: Here, we observe more widespread increases in synchrony, including with anterior regions, and an
    increase in asynchrony with visual areas with induced loss of wakefulness
  data: with_inputs
  criterion: Awake minus anesthetized difference maps in the delta band (M5, O13). Four conditions
    are checked. The difference is negative in the anterior regions; it is positive in the visual
    network; it is negative in the seed's region; and the share of cortical pixels with a negative
    difference is larger in the delta than in the infra-slow band ("more widespread"). Reproduced
    when all four hold, partially reproduced when the first two hold, not reproduced otherwise.
- id: fig4-visual-anesthesia
  statement: For the visual seed, anesthesia increases local and contralateral synchrony and
    long-range asynchrony in the delta band, as for the retrosplenial seed, while the infra-slow
    difference map shows a more complex pattern that the delta band does not repeat.
  source: Results, Seed-based connectivity differences with wakefulness, paragraph 5; Figure 4,
    visual seed
  quote: This pattern is not recapitulated in the corresponding difference map for the delta band.
    Instead, we see the same increase in local, and contralateral, synchrony and an increase in
    long-range asynchrony with induced loss of wakefulness that we observed for the retrosplenial seed
  data: with_inputs
  criterion: Awake minus anesthetized difference maps (M5, O13). In the delta band, the difference is
    negative in the visual seed's region and in its homologue, and positive in the anterior regions.
    "Not recapitulated" is judged by the correlation across regions of the infra-slow with the delta
    difference map, which is expected to be lower for the visual than for the retrosplenial seed, the
    seed whose pattern the paper says is replicated. Reproduced when the three delta signs and the
    correlation ordering hold, partially reproduced when only the three signs hold, not reproduced
    otherwise. "More complex" has no measure in the paper and is not judged.
- id: suppfig2-covariance
  statement: With covariance in place of correlation, the awake minus anesthetized maps are
    qualitatively similar, except that in the infra-slow band the somatosensory seed region itself
    changes direction, with larger covariance awake than anesthetized.
  source: Results, Seed-based connectivity differences with wakefulness, paragraph 6, citing
    Supplementary Figure 2
  quote: the difference maps are qualitatively similar, with one exception, the somatosensory region
    difference maps in the infraslow band. Here, the map exterior to the seed region remained
    qualitatively similar, but the seed region itself inverted the direction of connectivity
  data: with_inputs
  criterion: Supplementary Figure 2 was not supplied. The maps of M5 are recomputed with covariance.
    Awake and anesthetized covariance depend on the scale of the signal, so O3 matters here and both
    of its readings are shown. Two conditions are checked. In the infra-slow somatosensory map, the
    awake minus anesthetized difference in the seed's region is negative for correlation and positive
    for covariance. In all six maps, region values of the two kinds of difference map correlate
    positively (Pearson, p < 0.05), the seed's region left out. Reproduced when both hold, partially
    reproduced when only one does, not reproduced otherwise.
- id: fig5-interneurons-differ-alike-infraslow
  statement: For the retrosplenial seed in the infra-slow band, PV, SOM and VIP interneurons differ
    from excitatory neurons in a similar way, with more synchrony in posterior regions, more
    asynchrony in anterior regions, and little difference around the seed.
  source: Results, Seed-based connectivity differences between neural populations, paragraph 3;
    Figure 5, orange background, upper right
  quote: In the infra-slow band, inhibitory interneurons (PV, SOM, and VIP) differ similarly from
    excitatory neurons (SLC) ... The difference maps show relatively little cell-type specific
    (a)synchrony around the seed. More synchrony is exhibited in inhibitory interneurons, relative to
    excitatory neurons, in posterior regions, with more asynchrony in anterior regions
  data: with_inputs
  criterion: Awake group maps and their differences from SLC (M5, O13), taken as interneuron minus
    SLC. For each of PV, SOM and VIP, the difference is positive in the posterior regions and negative
    in the anterior regions, and its absolute mean in the seed's region is smaller than in either.
    Reproduced when all three hold for all three cell types, partially reproduced when the posterior
    and anterior signs hold for at least two, not reproduced otherwise. The correlations between the
    three difference maps are reported as well; they share the SLC map, which by itself makes them
    alike.
- id: fig5-interneurons-delta
  statement: For the retrosplenial seed in the delta band, SOM interneurons repeat the infra-slow
    pattern of difference from excitatory neurons, while PV and VIP interneurons do not and show
    slightly less synchrony around the seed and slightly less asynchrony in remote regions.
  source: Results, Seed-based connectivity differences between neural populations, paragraph 3;
    Figure 5, orange background, lower left
  quote: This pattern is replicated in the delta band for SOM inhibitory interneurons, but not for PV or
    VIP inhibitory interneurons. In the delta band, these latter two inhibitory interneuron subtypes
    show slightly less synchrony around the seed and slightly less asynchrony in more remote regions
    relative to excitatory neurons
  data: with_inputs
  criterion: Delta maps, interneuron minus SLC (M5, O13). For SOM, the difference is positive in the
    posterior and negative in the anterior regions. For PV and for VIP, it is negative in the seed's
    region and positive in remote regions, read as (a) the regions where the SLC map is negative, or
    (b) the anterior regions. Reproduced when all three cell types meet their conditions, partially
    reproduced when SOM and one other do, or PV and VIP do without SOM, not reproduced otherwise.
- id: fig5-som-distinct-from-pv-vip
  statement: For the retrosplenial seed, PV and VIP maps are more like one another than either is to
    the SOM map, in both bands; SOM shows more asynchrony in lateral anterior regions and more
    synchrony in posterior regions.
  source: Results, Seed-based connectivity differences between neural populations, paragraph 3;
    Figure 5, yellow background
  quote: Between inhibitory interneurons (yellow background), PV and VIP are more like one another than
    either are to SOM. This is true for both the infra-slow and delta band. SOM deviates from each in a
    similar manner, with more asynchrony in the lateral anterior regions and more synchrony in the
    posterior regions
  data: with_inputs
  criterion: The paper gives no measure of likeness. Readings are (a) the root mean square difference
    of two maps over cortical pixels, or (b) their spatial correlation. In each band, PV with VIP must
    be closer than PV with SOM and VIP with SOM. The direction is checked on SOM minus PV and SOM
    minus VIP, negative in the lateral anterior regions, read as the motor network (a) or the lateral
    half of the anterior cortex (b), and positive in the posterior regions (O13). Reproduced when the
    ordering and the directions hold in both bands, partially reproduced when the ordering holds in
    both bands without all directions, not reproduced otherwise.
- id: suppfig3-4-som-distinct
  statement: For the somatosensory and visual seeds too, SOM maps differ from PV and VIP maps.
  source: Results, Seed-based connectivity differences between neural populations, paragraph 4, citing
    Supplementary Figures 3 and 4
  quote: While inhibitory interneurons differentiate from excitatory neurons in more heterogenous ways,
    SOM still emerges as different from PV and VIP
  data: with_inputs
  criterion: Supplementary Figures 3 and 4 were not supplied. The ordering of
    fig5-som-distinct-from-pv-vip, with the same two readings of likeness, for two seeds and two bands
    (M5). Reproduced when PV and VIP are closer to each other than either is to SOM in all four cases,
    partially reproduced when in two or three, not reproduced otherwise.
- id: fig6-differ-from-random
  statement: All four graph measures, in all groups, differ substantially from those of random
    connectomes.
  source: Results, Using graph theory measures to help interpret complex differences in connectome
    data, paragraph 3; Figure 6
  quote: All graph theory measures for all groups are substantially different from random results
    generated using synthetic connectomes from a randomized truncated normal distribution
  data: with_inputs
  criterion: Graphs at the 60th percentile (M6), compared with the random control (M8) by M7, for
    five groups, two bands and four measures (40 comparisons). The mean, spread and bounds of the
    truncated normal are not given. With independent edges and each matrix's own percentile (O8 a)
    they cannot change the graphs, which are then random graphs of fixed density. The number of
    random connectomes is not given either; the readings are (a) as many as the largest group has
    observations, and (b) 1000. Reproduced when all 40 comparisons are significant, partially
    reproduced when more than half are, not reproduced otherwise.
- id: fig6-wakefulness-infraslow-no-change
  statement: In the infra-slow band, none of the four graph measures differs between awake and
    anesthetized SLC mice.
  source: Results, Using graph theory measures to help interpret complex differences in connectome
    data, paragraph 3; Figure 6, top row, infra-slow
  quote: With induced loss of wakefulness, graph theory measures do not change in the infra-slow band but
    do differ in the delta band
  data: with_inputs
  criterion: A claim of absence, judged on the paper's test (M7), Welch's t-test with Bonferroni
    correction at p <= 0.05, between awake and anesthetized SLC graphs at the 60th percentile (M6) in
    the infra-slow band. Reproduced when no measure differs, not reproduced when any does. The
    differences and their confidence intervals are reported either way. The unit of observation (O6)
    and the correction (O7) set the power of this test, so their readings are shown side by side.
- id: fig6-wakefulness-delta
  statement: In the delta band, awake mice show higher global efficiency, lower transitivity, lower
    modularity and a shorter characteristic path length than anesthetized mice.
  source: Results, Using graph theory measures to help interpret complex differences in connectome
    data, paragraph 3; Figure 6, top row, delta
  quote: Awake, relative to anesthetized mice, show higher global efficiency, lower interconnectedness
    (transitivity), less modularity, and a shorter CPL
  data: with_inputs
  criterion: Welch's t-test with Bonferroni correction (M7) between awake and anesthetized SLC graphs
    at the 60th percentile (M6) in the delta band. Reproduced when all four measures differ at
    p <= 0.05 in the stated directions, partially reproduced when two or three do and no measure
    differs significantly the other way, not reproduced otherwise.
- id: fig6-som-distinct
  statement: In both bands, SOM interneurons have lower global efficiency, higher transitivity and a
    longer characteristic path length than excitatory neurons and than PV and VIP interneurons.
  source: Results, Using graph theory measures to help interpret complex differences in connectome
    data, paragraph 3; Figure 6, bottom row
  quote: except for modularity, SOM inhibitory interneurons emerge as consistently different from
    excitatory (SLC) neurons (as well as PV and VIP inhibitory interneurons) with lower global
    efficiency, higher interconnectedness, and a greater CPL. These observations hold for both frequency
    bands
  data: with_inputs
  criterion: Awake graphs at the 60th percentile (M6), Welch's t-test with Bonferroni correction (M7).
    Three measures, two bands and three partners give 18 comparisons. The same paragraph calls the
    lower transitivity of PV and VIP than SOM a trend, so significance is not asked of every
    comparison with PV and VIP. Reproduced when all 18 differences have the stated direction and the
    six against SLC are significant at p <= 0.05. Partially reproduced when the six against SLC all
    have the stated direction and at least three are significant. Not reproduced otherwise. Which
    comparisons with PV and VIP are significant is reported.
- id: fig6-pv-vip-lower-modularity
  statement: PV and VIP interneurons have lower modularity than excitatory neurons and SOM
    interneurons, in both bands.
  source: Results, Using graph theory measures to help interpret complex differences in connectome
    data, paragraph 3; Figure 6, bottom row, modularity
  quote: Overall, PV and VIP inhibitory interneurons are similar to each other with lower modularity,
    than SLC or SOM, in both frequency bands
  data: with_inputs
  criterion: Awake graphs at the 60th percentile (M6), Welch's t-test with Bonferroni correction (M7),
    PV and VIP each against SLC and SOM in two bands (8 comparisons). Reproduced when all eight are
    lower at p <= 0.05, partially reproduced when all eight are lower and not all are significant,
    not reproduced otherwise. The result depends on the partition, so every reading of O10 is shown.
- id: fig6-pv-vip-similar
  statement: PV and VIP interneurons have similar graph measures.
  source: Results, Using graph theory measures to help interpret complex differences in connectome
    data, paragraph 3; Figure 6, bottom row
  quote: Overall, PV and VIP inhibitory interneurons are similar to each other
  data: with_inputs
  criterion: A claim of absence, judged on the paper's test (M7), PV against VIP for four measures in
    two bands, on awake graphs at the 60th percentile (M6). Reproduced when none of the eight
    comparisons is significant at p <= 0.05, not reproduced when any is. The differences are reported
    either way, next to those between SOM and each of the two.
- id: fig6-pv-vip-transitivity-trend
  statement: PV and VIP interneurons tend to have lower transitivity than SOM interneurons in both
    bands, and than excitatory neurons in the delta band.
  source: Results, Using graph theory measures to help interpret complex differences in connectome
    data, paragraph 3; Figure 6, bottom row, transitivity
  quote: a trend towards lower transitivity, than SOM, in both bands, and SLC in the delta band
  data: with_inputs
  criterion: Awake graphs at the 60th percentile (M6). The paper calls this a trend, so direction is
    judged and significance (M7) is reported. PV and VIP against SOM in two bands, and against SLC in
    the delta band, give six comparisons of group means. Reproduced when all six are lower, partially
    reproduced when four or five are, not reproduced otherwise.
- id: fig6-pv-vip-band-dependent
  statement: PV and VIP interneurons differ from SOM interneurons and excitatory neurons in some
    comparisons of path length and global efficiency, and which ones depends on the frequency band.
  source: Results, Using graph theory measures to help interpret complex differences in connectome
    data, paragraph 3; Figure 6, bottom row, global efficiency and CPL
  quote: PV and VIP also show some CPL and global efficiency differences from SOM and SLC that are
    frequency band dependent
  data: with_inputs
  criterion: The text does not say which comparisons differ; that is in Figure 6 and Supplementary
    Table 1, neither of which was supplied. Awake graphs at the 60th percentile (M6), M7, PV and VIP
    against SOM and SLC for the two measures (8 comparisons per band). Reproduced when at least one
    is significant at p <= 0.05 and the set of significant comparisons differs between the bands, not
    reproduced otherwise.
- id: suppfig6-7-threshold-trends
  statement: The trends in the graph measures are maintained when connectomes are binarized at the
    40th and 50th percentiles.
  source: Results, Using graph theory measures to help interpret complex differences in connectome
    data, paragraph 2, citing Supplementary Figures 6 and 7
  quote: Within the 40 th -60 th percentile range, trends are maintained
  data: with_inputs
  depends_on:
  - fig6-wakefulness-delta
  - fig6-som-distinct
  - fig6-pv-vip-lower-modularity
  criterion: Supplementary Figures 6 and 7 were not supplied. The directions named in
    fig6-wakefulness-delta (4), fig6-som-distinct (18) and fig6-pv-vip-lower-modularity (8) are taken
    from the graphs at the 60th percentile, as found in the data, and compared with those at the 40th
    and 50th (M6). Trends are read as the sign of the difference in group means. Reproduced when every
    difference that is significant (M7) at the 60th percentile keeps its sign at both lower
    thresholds, partially reproduced when more than half do, not reproduced otherwise.
- id: suppfig8-disjoint-above-60
  statement: Graphs binarized above the 60th percentile become disjoint, while those at the 40th to
    60th percentiles do not.
  source: Results, Using graph theory measures to help interpret complex differences in connectome
    data, paragraph 2, and Methods, Analysis methods, citing Supplementary Figure 8
  quote: above the 60 th percentile graphs became disjoint or split into subgraphs
  data: with_inputs
  criterion: Supplementary Figure 8 was not supplied, and the paper does not say how many graphs must
    split. The number of connected components is counted for each connectome (M4, M6) at percentiles
    from 40 to 90 in steps of 10 (a standard choice). Readings are (a) the group mean connectomes, or
    (b) each run's connectome, judged on the median graph. Reproduced when graphs have one component
    at the 40th, 50th and 60th percentiles and more than one at some higher percentile. Partially
    reproduced when graphs split above the 60th percentile and already at the 60th. Not reproduced
    otherwise. The lower bound ("too densely connected") has no measure in the paper and is not
    judged.
- id: fig7a-wakefulness-infraslow
  statement: In the infra-slow band, anesthetized mice show less power than awake mice.
  source: Results, The frequency content compared between wakefulness states and across neural cell
    subpopulations; Figure 7A
  quote: In the infra-slow band, anesthetized, relative to awake, mice show less power
  data: with_inputs
  criterion: Normalized spectra (M9, O15) of awake and anesthetized SLC runs, mean over regions and
    runs. The paper reports no test and calls the differences below 0.2 Hz minimal. Reproduced when
    the mean normalized power over 0.008-0.2 Hz is lower in the anesthetized state, not reproduced
    otherwise. Only reading (a) of O15 can decide this. The size of the difference is reported against
    the standard deviation across scans, which is the band the figure draws.
- id: fig7a-wakefulness-delta-biphasic
  statement: Across the delta band the difference in power flips, with more power in the anesthetized
    state, and then reverts.
  source: Results, The frequency content compared between wakefulness states and across neural cell
    subpopulations; Figure 7A
  quote: In the delta band this relationship flips, and then reverts
  data: with_inputs
  criterion: Mean normalized spectra as fig7a-wakefulness-infraslow, anesthetized minus awake across
    0.4-4.0 Hz. The frequencies of the flip and the return are not given. Spectra are smoothed over
    0.1 Hz before signs are read (a standard choice). Reproduced when the difference is positive over
    a continuous lower part of the band and negative over a continuous part above it, partially
    reproduced when it is positive in part of the band and does not return to negative, not
    reproduced otherwise. The crossing frequencies are reported.
- id: fig7b-cell-types
  statement: Across cell types, frequency content is very similar in the infra-slow band; in the delta
    band it is similar and low in SOM and VIP interneurons relative to PV interneurons and excitatory
    neurons.
  source: Results, The frequency content compared between wakefulness states and across neural cell
    subpopulations; Figure 7B
  quote: For different neural subpopulations the frequency content is very similar in the infra-slow
    band. In the delta band, the frequency content of SOM and VIP inhibitory interneurons is similar and
    low relative to PV inhibitory interneurons and SLC excitatory neurons (with VIP showing less
    frequency content than SLC)
  data: with_inputs
  criterion: Mean normalized spectra (M9, O15) of the four awake groups. The paper reports no test. Two
    conditions are checked. In the delta band, the mean normalized power of SOM and of VIP are each
    below those of PV and of SLC, and SOM and VIP differ from each other by less than either differs
    from PV or SLC. In the infra-slow band, the group means lie within one standard deviation across
    scans of each other, the band the figure draws. Reproduced when both hold, partially reproduced
    when the delta ordering holds and one other part fails, not reproduced otherwise. Reading (b) of
    O15 sets the infra-slow means equal, so that condition is judged under (a). The Discussion says
    that all three interneuron groups differ from excitatory cells in the delta band; the Results
    sentence is followed, and PV against SLC is reported.
EOF
python tools/claims_check.py claims/o-connor-2022.yaml paper/10.1016-j.neuroimage.2022.119735.txt
grep -nE "—|–|\brather\b" claims/o-connor-2022.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/o-connor-2022.yaml'))['claims']
print(len(d),*[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. Two small fixes: I hadn't checked the journal volume against the supplied text, and the wording of O3(b) could be misread.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/o-connor-2022.yaml'
s=open(p).read()
for a,b in [("NeuroImage 264:119735","NeuroImage, article 119735"),
("""(b) each pixel divided by its mean before the violet regression, as
#    dFF in calcium_analysis.py does.""","""(b) the regressed series divided by the pixel's mean
#    taken before the violet regression, as dFF in calcium_analysis.py does.""")]:
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
E
python tools/claims_check.py claims/o-connor-2022.yaml paper/10.1016-j.neuroimage.2022.119735.txt; awk 'length>104' claims/o-connor-2022.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/o-connor-2022.yaml`, and the quote checker reports 0 problems. The paper's supplement was not supplied. I went ahead without it, and you may want to overrule that.

**Text read**
- I read the version of record (Europe PMC, PMC9808917): main text, Methods, the legends of Figures 1 to 7, and the tables.
- No PDF was supplied, so I saw no figures.
- **Why I did not stop:** the directions, test and threshold for Figures 3 to 7 are all in the main text. Earlier claims files in the registry proceeded the same way.
- **Case for stopping:** the paper puts all its test results in Supplementary Table 1. If you count that as "a supplement the results rest on", hold this file until it is supplied.

**Code read**
- `YaleMRRC/calPrep` at `a28fb39`, and the `calcium` branch of `bisweb` at `b7b5c5a`, which its container recipe uses.
- Both hold preprocessing only. Neither linked repository has code for the atlas, connectomes, graph measures, statistics or spectra.

**Claims:** 28 in total.

| Part | Claims |
|---|---|
| Quote | 28 |
| Criterion | 28 |
| Statistics | 1 (Figure 3) |
| Expected value | 1 (Figure 3, T = 26.73) |

All 28 are marked `with_inputs`, because each needs the Allen atlas.

**Details the paper leaves open** (O1 to O16 in the file's opening comment, where (a) is the best-supported reading)
- **Atlas and regions:** the authors' 2D atlas or a projection of the Allen atlas; 56 regions per hemisphere or 56 in total.
- **Signal:** whether dF/F is applied, the filter order and phase, and how the global signal is defined (a standard choice is used).
- **Figure 6 tests:** runs or mice as the unit, and which comparisons the Bonferroni correction covers.
- **Graphs:**
  - percentile per connectome or pooled
  - absolute or signed correlation
  - the community method for modularity
  - the path-length definition, and how split graphs are handled
- **Seed maps:** centroid pixel or region mean, what "anterior" and "posterior" cover, and how maps are averaged.
- **Spectra and runs:** the normalization of the spectra, and which four runs were left out for motion.
- **Within single criteria:** the observations in the Figure 3 test, measures of map and connectome similarity, and the cutoffs for partial reproduction. Where a cutoff or measure is my choice, most criteria say so, but the partial cutoffs are generally not labelled.

**Missing for specific claims**
- **Supplementary Table 1 and Figure 6:** the p-values for the graph measures. `fig6-pv-vip-band-dependent` also cannot name which comparisons differ.
- **Supplementary Figures 1 to 4 and 6 to 8:** six claims rest only on the main-text sentences that cite them.
- **The 2D atlas and the run counts per group:** the paper gives neither.

**Inconsistencies in the paper, noted in the file**
- The Figure 3 test is printed with two p-values, 1.31e-58 in the Results and 1.35e-60 in the legend.
- The Results and Discussion disagree on whether PV cells differ from excitatory cells in delta-band power. I followed the Results.

## End of run

27 turns, 4 minutes, $1.90 at API prices, result: success.
