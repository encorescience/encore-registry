# findley-2021 · claims · run 48178779724

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -60; ls paper/ claims/ tools/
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

**Agent calls Bash**

```bash
wc -l paper/*.txt; head -c 3000 paper/*.txt; ls papers/datasets/ | grep findley; cat papers/datasets/findley-2021.yaml 2>/dev/null; grep -n "schema\|required\|kind" tools/claims_check.py | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.58523.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

I'm reading the paper text. It's the Europe PMC version of record (PMC8169121) and includes figure legends; next I'll read the Methods.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.58523.txt",
 "offset": 170,
 "limit": 170
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.58523.txt",
 "offset": 340,
 "limit": 310
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The text is complete: main text, figure legends and supplement legends, and Methods. Next I'll get the linked code (Smear-Lab/Olfactory_Search) and the DANDI 000217 description.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/Smear-Lab/Olfactory_Search.git 2>&1 | tail -2; cd Olfactory_Search && git log -1 --format='%H %cd' && find . -type f -not -path './.git/*' | head -100; curl -s https://api.dandiarchive.org/api/dandisets/000217/ | python -c "import json,sys;d=json.load(sys.stdin);print(d['draft_version'])"; curl -s https://api.dandiarchive.org/api/dandisets/000217/versions/draft/info/ | python -c "import json,sys;d=json.load(sys.stdin);m=d['metadata'];print(m['name']);print(m.get('description'));print(m.get('assetsSummary'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/Olfactory_Search && git cat-file -t fcb2c2aa1a4438f22d622f29b01a0c64e8e4df85; git log --oneline | head; git diff --stat fcb2c2aa1a4438f22d622f29b01a0c64e8e4df85 HEAD | tail -5; cat README.md "analysis/data visualization/README.md"; wc -l analysis/*/*.py ARHMM-code/*.py
```

```
commit
a53d1c7 Rename Surgical thermistor implantation to Surgical thermistor implantation.md
56b8965 Rename Instructions & Parts to Instructions & Parts.md
5f886aa Create Surgical thermistor implantation
dca6cd4 Update Instructions & Parts
92ea57c Update Instructions & Parts
c9e02ad Create Instructions & Parts
39f1273 Revert and sync ARHMM
d58b02d Revert "Add files via upload"
5f5e934 Add files via upload
d476766 Update README.md
 thermistor_protocols/README.md                     |    1 +
 .../Surgical thermistor implantation.md            |    6 +
 thermistor_protocols/ThermistorSniffBoard.PNG      |  Bin 0 -> 81622 bytes
 thermistor_protocols/thermistorsniffboard(1).pcb   |  Bin 0 -> 3277 bytes
 14 files changed, 5008 insertions(+)
This repository is organized into three different sections. The behavioral assay folder contains all code needed to run and maintain the behavioral assay used to collect our olfactory search data. The analysis folder contains all code used to analyze data for the figures in our eLife behavior paper. Finally, the ARHMM-code folder contains custom code used to run the autoregressive Hidden Markov Model on tracking data to identify common motifs of behavior in our search task. 

Data can be accessed here: doi:10.5061/dryad.r7sqv9sc0

[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/Olfactory_Search/analysis/data visualization" && git diff --stat fcb2c2aa1a4438f22d622f29b01a0c64e8e4df85 HEAD -- . ; cat Fig2C-F-performance_stats.py
```

```
'''
Figure 2C-F -- Performance, trial duration, & path tortuosity between conditions 

This code calculates and plots basic trial/session statistics for a chosen experiment across mice and plots it.
This should be used primarily for plotting performance between conditions in different experiments 

Written by: Teresa Findley, [removed: an e-mail address]
Last Updated: 04.27.2021
'''

#Library imports
from __future__ import division
import numpy as np
import os,sys,math
import matplotlib as mpl
import matplotlib.pyplot as plt
import scipy.signal
import scipy.stats as spystats

### --- USER INPUT --- ###
[... 344 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/Olfactory_Search/analysis/data visualization" && sed -n 1,80p "Fig2B&Fig2S1-learning_stats.py" | grep -v "^color_list"; grep -n "binom\|ranksums\|stats\.\|threshold\|limit\|first\|session_list\|mean\b" "Fig2B&Fig2S1-learning_stats.py" | head -60
```

```
'''
Figure 2B & Fig 2S1 -- Performance, trial duration, & path tortuosity across learning 

This code calculates and plots basic trial/session statistics for a chosen experimental condition across mice and plots it.
This should be used primarily for plotting learning across sessions in training steps of assay.  

Written by: Teresa Findley, [removed: an e-mail address]
Last Updated: 04.27.2021
'''

#Library imports
from __future__ import division
import numpy as np
import os,sys,math
import matplotlib as mpl
import matplotlib.pyplot as plt
import scipy.signal
import scipy.stats as spystats
# 

[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/Olfactory_Search/analysis/data visualization" && sed -n 160,185p "Fig2B&Fig2S1-learning_stats.py"; echo ----; grep -v "^color_list" Fig2S2A-novel_odorant.py | sed -n 1,216p | grep -n "stats\|ranksum\|threshold\|limit\|session\b\|last\|first\|mean\|print" | head -50
```

```
continue
            
            #Pre-processing tracking data 
            if len(nx) < 1: #check x coordinates file for data 
                if error_report == True:
                    print mouse_id, current_condition, session, 'No data in nx file -- skipping session'
                continue
            #Smooth tracking data 
            nx = rolling_average(nx,tracking_smoothing_window); ny = rolling_average(ny,tracking_smoothing_window)
            
            #PERFORMANCE
            if measurement == 'mean_performance':
                measurement_values.append(np.sum(answer[concsetting != 3])/len(answer[concsetting != 3])*100) #include all data except odor omission trials
                if current_condition == 'trainer1' or current_condition == 'trainer2': #for initial trainers (where there is no in/correct answer)
                    measurement_values.append(len(trial_summ)) #count number of trials and record as performance
             
            if measurement != 'mean_performance':
                #Run through each trial of a session
                for current_trial in range (0,len(trial_summ)):
                    
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/Olfactory_Search" && grep -rn "ranksums\|binom\|wilcox\|mannwhit\|ks_2samp" --include=*.py . ; sed -n 60,165p "analysis/data visualization/Fig2S2B-thresholding_first_session.py" | grep -v "^color"; sed -n 1,60p "analysis/data visualization/Fig1E-sniff_signal_comparison.py"
```

```
./analysis/data visualization/Fig2S2B-thresholding_first_session.py:158:wilcox = np.zeros((1,200)); wilcox.fill(np.nan) #compare difference between 90:30 and 30:10 performance across all mice 
./analysis/data visualization/Fig2S2B-thresholding_first_session.py:160:    wilcox[0,x] = spystats.wilcoxon(ninety[:,x], thirty[:,x])[1]
./analysis/data visualization/Fig2S2B-thresholding_first_session.py:162:print wilcox
else: print ("Saving Folder Exists")

#Initiate Figure
mpl.rcParams['savefig.pad_inches'] = 0
fig = plt.figure(); ax = fig.add_subplot(111)

counter = 0; #initiate variables 

#Find subjects in data directory 
subject_list = os.listdir(datadir) #walk through data directory for list of subjects

ninety = np.zeros((0,200)); ninety.fill(np.nan) #set up numpy arrays to store data in 
thirty = np.zeros((0,200)); thirty.fill(np.nan)

for concentration in conc_list: #loop through 90:30, 30:10, and 0:0
    
    data_array = np.zeros((0,200)); data_array.fill(np.nan) #initiate data array for current concentration condition 
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/Olfactory_Search" && cat "behavioral_assay/FMOS Protocol -Data Key.txt"; sed -n 85,160p "analysis/data visualization/Fig2B&Fig2S1-learning_stats.py"; sed -n 225,260p "analysis/data visualization/Fig2B&Fig2S1-learning_stats.py"
```

```
DATA KEY FOR FMOS BEHAVIORAL ASSAY 

This key represents how data is saved through the programs available on this github project. At the end of our project, this dataset was reformatted for publishing on DRYAD (doi:10.5061/dryad.r7sqv9sc0). Therefore, our analysis code will not read the below format properly as the directories/data tables are slightly different. You may reformat according to the published dataset or contact us directly for information and our code that standardizes the dataset and makes it readable for our data analysis/visualization programs.  

DATAPATH
Data is separated by subject. Inside each subject folder are sub-folders for training or experimental condition (i.e. 100-0, 80-20, 60-40, interleaved, trainer1, trainer2, etc.). Inside each condition folder is every session run in that condition. Each session folder contains the files below. One example datapath to these files could be: 

Dropbox/data/Mouse_2054/80-20/2/

This would mean subject #2054 in the 80-20 condition in his 2nd session of running. 

FILE TYPES
tracking coordinates (continuous sampling at 80 Hz)
comx.dat = center of mass x-coordinate 
comy.dat = center of mass y-coordinate  
headx.dat = head x-coordinate 
heady.dat = head y-coordinate 
nosex.dat = nose x-coordinate 
nosey.dat = nose y-coordinate 
timestamp.dat = timestamp of video frame 
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/Olfactory_Search/ARHMM-code" && cat ReadMe.md; grep -n "def \|K = \|Ks\|n_iter\|burn\|alpha\|xval\|train\|test\|frac\|mice\|mouse\|exclude\|load\|h5\|seed" olfactory_search.py run_xval-over-K.py | head -80
```

```
Code for running ARHMM on tracking data from Bonsai (center of mass tracking) and Deeplabcut (head and nose tracking). 
olfactory_search.py:3:import h5py, json
olfactory_search.py:37:                    help='arhmm alpha')
olfactory_search.py:54:parser.add_argument('--mouseID',type=str,default='all',
olfactory_search.py:55:                    help='mouse to fit model to')
olfactory_search.py:77:    # Later fraction of Gibbs samples to use for MAP
olfactory_search.py:84:    mouseID = args.mouseID
olfactory_search.py:87:    alpha = args.A
olfactory_search.py:108:            foldername = 'Nmax{:2.0f}_{}_K{:.0E}G{:.0f}_Fit{:02d}'.format(Nmax,mouseID,kappa,gamma,fitnum)
olfactory_search.py:109:            results_fname = '{}_results_K{:.0E}G{:.0f}_{}.h5'.format(model_type,kappa,gamma,timestr)
olfactory_search.py:111:            foldername = 'Nmax{:02d}_{}_Fit{:02d}'.format(Nmax,mouseID,fitnum)
olfactory_search.py:112:            results_fname = '{}_results_N{}_{}.h5'.format(model_type,Nmax,timestr)
olfactory_search.py:114:            foldername = 'Nmax{:02d}_{}_Fit{:02d}'.format(Nmax,mouseID,fitnum)
olfactory_search.py:115:            results_fname = '{}_results_N{}_{}.h5'.format(model_type,Nmax,timestr)
olfactory_search.py:120:                foldername = 'Nmax{:2.0f}_{}_K{:.0E}G{:.0f}_Fit{:02d}'.format(Nmax,mouseID,kappa,gamma,fitnum)
olfactory_search.py:121:                results_fname = '{}_results_K{:.0E}G{:.0f}_{}.h5'.format(model_type,kappa,gamma,timestr)
olfactory_search.py:123:                foldername = 'Nmax{:02d}_{}_Fit{:02d}'.format(Nmax,mouseID,fitnum)
olfactory_search.py:124:                results_fname = '{}_results_N{}_{}.h5'.format(model_type,Nmax,timestr)
olfactory_search.py:126:                foldername = 'Nmax{:02d}_{}_Fit{:02d}'.format(Nmax,mouseID,fitnum)
olfactory_search.py:127:                results_fname = '{}_results_N{}_{}.h5'.format(model_type,Nmax,timestr)
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/Olfactory_Search/ARHMM-code" && sed -n 20,100p olfactory_search.py; sed -n 140,320p olfactory_search.py; grep -n "def read_trial_data" -A60 plotting*.py olfactory_search*.py | head -90
```

```
#State-Space Modeling
import ssm
from pyhsmm.util.text import progprint_xrange
from pybasicbayes.distributions import Gaussian, AutoRegression
from autoregressive.models import ARWeakLimitStickyHDPHMM, ARHMM

#User Modules
from utilities import *
from plotting import *

##===================== Parse command line arguments=========================##
parser = argparse.ArgumentParser(description='ARHMM Mouse')

parser.add_argument('--Nmax', type=int, default=10,
                    help='max number of inferred states')

parser.add_argument('--A', type=float, default=1.0,
                    help='arhmm alpha')

parser.add_argument('--K', type=float, default=10000,
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/Olfactory_Search" && git diff --stat fcb2c2aa1a4438f22d622f29b01a0c64e8e4df85 HEAD; ls ARHMM-code; grep -n "MAP_threshold\|threshold" ARHMM-code/olfactory_search.py | head
```

```
ARHMM-code/LICENSE                                 |  674 ++++++++
 ARHMM-code/environment_ssm.yml                     |  213 +++
 ARHMM-code/io_dict_to_hdf5.py                      |   81 +
 ARHMM-code/olfactory_search.py                     |  409 +++++
 ARHMM-code/olfactory_search_xval.py                |  516 ++++++
 ARHMM-code/plotting.py                             | 1045 +++++++++++++
 ARHMM-code/plotting_YAA.py                         | 1635 ++++++++++++++++++++
 ARHMM-code/run_xval-over-K.py                      |  377 +++++
 LICENSE.txt                                        |   21 +
 thermistor_protocols/Instructions & Parts.md       |   30 +
 thermistor_protocols/README.md                     |    1 +
 .../Surgical thermistor implantation.md            |    6 +
 thermistor_protocols/ThermistorSniffBoard.PNG      |  Bin 0 -> 81622 bytes
 thermistor_protocols/thermistorsniffboard(1).pcb   |  Bin 0 -> 3277 bytes
 14 files changed, 5008 insertions(+)
LICENSE
ReadMe.md
environment_ssm.yml
io_dict_to_hdf5.py
olfactory_search.py
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d,indent=1))" | head -250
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
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d['\$defs'],indent=1))"; head -30 claims/tingley-2021.yaml
```

```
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
   },
   "unit": {
[... 112 more lines not kept]
```

**Agent**

Drafting the claims file now. One check first: which sessions the novel-odorant script compares.

**Agent calls Bash**

```bash
cd "$TMPDIR/Olfactory_Search/analysis/data visualization" && sed -n 56,180p Fig2S2A-novel_odorant.py | grep -v "^color"
```

```
#Initiate Figure
mpl.rcParams['savefig.pad_inches'] = 0
fig = plt.figure(); ax = fig.add_subplot(111)

#create lists & arrays for storing data throughout analysis 
mouse_list = np.zeros((0,len(concentration_list))); x_vals = np.arange(space_between_conditions,(len(concentration_list)+1)*space_between_conditions,space_between_conditions)
session_type = 'none'
p_list = []; v_list = []
pxlist = []; vxlist = []

#Loop through individual subjects
counter = 0; marker_type = -1
#Find subjects in data directory 
subject_list = os.listdir(datadir) #walk through data directory for list of subjects 

trial_time_limit = 10

for mouse_id in subject_list:
    add_line = np.zeros((1,len(concentration_list))); add_line.fill(np.nan)
    marker_type = marker_type + 1
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py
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

**Agent**

I have what I need from the paper and code. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/findley-2021.yaml",
 "content": "# Claims for Findley, Wyrick, Cramer, Brown, Holcomb, Attey, Yeh, Monasevitch, Nouboussi, Cullen,\n# Songco, King, Ahmadian & Smear (2021), eLife 10, e58523, doi:10.7554/elife.58523, on dandiset 000217.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# protocol pilot-20 as stated in docs/protocol.md (Reader).\n#\n# Text read: the version of record, as served by Europe PMC (PMC8169121, open access JATS), under\n# paper/. It holds the main text, the Materials and methods, the legends of Figures 1 to 10 and of\n# every figure supplement (Figure 1 supplements 1 and 2, Figure 2 supplements 1 and 2, Figure 3\n# supplement 1, Figure 5 supplements 1 and 2, Figure 6 supplements 1 to 5, Figure 8 supplements 1\n# and 2, Figure 9 supplement 1, Figure 10 supplement 1) and of the videos. eLife has no separate\n# supplementary text. No PDF was supplied, so the figures were not seen; claims rest on the text and\n# legends. The equations of the AR-HMM section are missing from the flattened text (Equations 1 to\n# 3); their content is described in the prose around them.\n#\n# Code: the paper links https://github.com/Smear-Lab/Olfactory_Search (Data availability; archived\n# at Software Heritage rev fcb2c2aa1a4438f22d622f29b01a0c64e8e4df85). Read at commit\n# a53d1c7af85a24aa0586c1c3a8cd88e1a64963b9, which adds the ARHMM-code folder and thermistor\n# protocols to the archived revision and leaves the analysis scripts unchanged. It holds the task\n# control code (behavioral_assay/, with a data key: condition 0 = 100:0, 1 = 80:20, 2 = 60:40,\n# 3 = 0:0 control; response 1 = correct), Python scripts for Figure 1E and Figure 2 (analysis/data\n# visualization/), and AR-HMM fitting code (ARHMM-code/; its utilities module, which reads the\n# trials, is not in the repository). The Methods say sniffing, DLC tracking, odor maps and motif\n# sequences were analysed in MATLAB; no MATLAB code is in the repository, so Figures 3 to 10 rest\n# on the Methods and legends alone. The Methods also give a second address,\n# https://github.com/SmearLab/Freely-moving-olfactory-search, which was not read; the Data\n# availability address is the one archived. The code's README names the Dryad deposit of the\n# source data, doi:10.5061/dryad.r7sqv9sc0.\n# Where the Figure 2 scripts settle what the Methods leave open, they are followed: nose position\n# smoothed with a 7-frame moving average; tortuosity measured on the nose path from trial start\n# to the first frame past the decision line (nose x <= 421 pixels), over the straight-line\n# distance between those two points, with trials dropped when a frame-to-frame nose jump is 40\n# pixels or more or the straight-line distance is under 100 pixels; performance per session\n# excludes 0:0 trials in the training figures. Where the scripts disagree with the Methods, the\n# Methods are followed and the code is named as a variant in the criterion.\n#\n# Data the paper used. C57BL/6J mice, 2 to 14 months old, 19 males and 7 females (26 mice),\n# water-restricted, with an intranasal thermistor for sniffing (11 mice with usable sniff data in\n# Figures 3 to 5). Freely moving two-choice olfactory search in a 15 x 25 cm arena with an\n# initiation poke, two odor ports and two reward pokes; the outcome is set by the side on which the\n# nose crosses a virtual decision line. Odor ratios (left:right) 100:0, 80:20, 60:40 and 0:0\n# (odor omission, about 10% of trials); 90:30 and 30:10 by air dilution; 1% pinene, and 1%\n# vanillin in 3 mice; naris occlusion, sham stitch and no stitch. Training stages: water sampling,\n# odor association, 100:0, 80:20. Sessions of 40 min. Measured variables: nose, head and body\n# (center of mass) positions tracked at 80 frames/s (real-time Bonsai tracking, then Deeplabcut\n# offline), the thermistor sniff signal, nose-poke events, and per trial the condition, side,\n# response, start and end time. Calibration recordings: thermistor against an intranasal pressure\n# cannula in one mouse (Figure 1E), and video against the analog input (Figure 1 supplement 1).\n# Photoionization detector recordings on a 7 x 5 grid, about 15 two-second trials per point\n# (Figure 1D, Figure 1 supplement 2). The AR-HMM was fit to 13 of 15 mice (17,195 trials);\n# Figures 6, 9 and 10 show 9 mice, and Figures 7E-F and 8 show 4 mice with sniff data.\n# The dandiset's title is \"Sniff-synchronized, gradient-guided olfactory search by freely moving\n# mice -- Behavioral Dataset\", described as the movement tracking, sniff recording and trial\n# statistics used in the paper. Whether it holds the calibration and PID recordings is the\n# author's to find.\n#\n# Method details common to many claims, from the Methods (Data analysis): inhalation and\n# exhalation times are the peaks and troughs of the thermistor signal after a 25 ms moving\n# window; sniffs shorter than the 5th or longer than the 95th percentile of durations are\n# excluded; tracking and motif sequences are shifted forward 25 ms (two frames) before alignment\n# with sniffing. Details the paper leaves open that recur: which extremum of the temperature signal\n# is inhalation onset (the text says peaks and troughs give inhalation and exhalation; the reading\n# that inhalation onset is a peak of the signal, as the order of the words gives, is the main one,\n# and the opposite polarity is a variant); over which pool the 5th and 95th percentiles are taken\n# (per session, per mouse, or all sniffs); how the AR-HMM's held-out trials are chosen; and how\n# the transition matrix is clustered. Each claim that rests on one names the readings.\nschema_version: 2\npaper: doi:10.7554/elife.58523\nclaims:\n- id: fig1e-thermistor-latency\n  statement: Inhalation onsets detected from the intranasal thermistor match those from a pressure\n    cannula in the same mouse, with a mean latency of 1.6 ms and SD of 14.9 ms, after excluding\n    14 of 301 inhalations (4.7%) more than 2 SD from the mean.\n  source: Figure 1E legend\n  quote: 14/301 inhalations (4.7%) were excluded as incorrect sniff detections. These were\n    determined as incorrect because they fell more than 2 standard deviations outside the mean in\n    peak latency (mean = 1.61585 ms, SD = ±14.93223 ms)\n  expected:\n  - quantity: mean latency, pressure inhalation onset minus thermistor inhalation onset\n    value: 1.61585\n    tolerance: 0.88\n    unit: ms\n  - quantity: SD of latency\n    value: 14.93223\n    tolerance: 1.49\n    unit: ms\n  - quantity: inhalations excluded\n    value: 14\n    tolerance: 1.4\n  - quantity: inhalations detected\n    value: 301\n    tolerance: 30.1\n  criterion: From the simultaneous thermistor and pressure recordings (five recordings, as\n    Fig1E-sniff_signal_comparison.py reads them). Inhalation onsets as the Methods give them, and\n    each pressure onset paired with its thermistor onset as in the script. Latencies more than 2\n    SD from the mean are excluded once, as the legend says. The tolerance on the mean is the\n    standard error implied by the reported SD over 287 latencies (14.9/sqrt(287)), since 10% of a\n    value near zero would be below one sample; the others are 10%. Reproduced when all four values\n    are within tolerance; partially reproduced when the mean and SD are and the counts are not.\n- id: fig1s1-video-lag\n  statement: The analog (sniff) input leads the video frames by 23.5 ± 15.7 ms, about two frames\n    at 80 frames/s.\n  source: Figure 1 supplement 1B legend\n  quote: Analog input led video frames by 23.5 ± 15.7 ms (mean ± sd; approximately two frames at 80\n    frames/s)\n  expected:\n  - quantity: mean lag of video behind analog input\n    value: 23.5\n    tolerance: 2.35\n    unit: ms\n  - quantity: SD of lag\n    value: 15.7\n    tolerance: 1.57\n    unit: ms\n  criterion: From the oscilloscope calibration recordings (5, 8, 10 and 15 Hz sinusoids), the lag\n    between each peak of the analog channel and the matching vertical peak of the traced\n    oscilloscope position. Reproduced when both values are within tolerance. If the dandiset does\n    not hold the calibration recordings, the claim cannot be tested.\n- id: fig1d-odor-gradients\n  statement: Varying the concentration ratio produces across-trial averaged odor gradients of\n    different magnitudes in the arena, while turbulent airflow makes the gradient fluctuate in\n    time.\n  source: Results, Olfactory search in noisy gradients of airborne odor, paragraph 2; Figure 1D and\n    Figure 1 supplement 2A-B\n  quote: As designed, varying the concentration ratios produced across-trial-averaged gradients of\n    different magnitudes. Airflow in the arena is turbulent, imposing temporal fluctuations on the\n    odor gradient\n  criterion: From the PID recordings on the 7 x 5 grid (Methods, Mapping the olfactory\n    environment), the mean concentration at each point over the trials of each condition and side.\n    The gradient magnitude is the left minus right difference of the mean concentrations across\n    the lateral axis; the paper does not fix a measure, so (a) the difference between the two\n    lateral halves of the grid and (b) the mean absolute lateral gradient of the map (numerical\n    derivative across the 5 lateral points) are both computed. Reproduced when under one reading\n    the magnitude orders 100:0 > 80:20 > 60:40 and the trial-to-trial coefficient of variation of\n    the concentration within trials is above zero at the sampled points. If the dandiset does not\n    hold the PID recordings, the claim cannot be tested.\n- id: fig1s2-discriminability-maps\n  statement: Absolute odor concentration is most discriminable between left and right trials\n    downwind of the odor ports, while the concentration gradient angle is most discriminable\n    around the lateral midline of the arena.\n  source: Figure 1 supplement 2C-D legend\n  quote: Essentially, these regions downwind of the odor ports have the largest differences in\n    absolute concentration between left and right trials ... Essentially, this region around the\n    lateral midline of the arena has the largest differences in concentration gradient between\n    left and right trials\n  criterion: As the Methods (Mapping the olfactory environment) give it. Each 2 s PID trial cut\n    into 25 ms chunks, the chunk means pooled over gradient conditions into left-trial and\n    right-trial distributions per grid point; for gradients, pseudosamples assembled across grid\n    points and the gradient angle per point computed as MATLAB imgradient does (Sobel); area under\n    the ROC curve per point, scaled to -1 to 1 and made absolute. How pseudosamples are assembled\n    (which chunk of which trial at each point) is open; chunks are paired by index within randomly\n    drawn trials, a standard choice. Reproduced when the point of highest absolute-concentration\n    auROC lies in the grid row nearest the odor ports on the lateral side of either port, and the\n    point of highest gradient auROC lies in the middle lateral column or its neighbours. If the\n    dandiset does not hold the PID recordings, the claim cannot be tested.\n- id: fig2b-first-session-above-chance\n  statement: In the first 100:0 search session, almost all mice perform above chance (24 of 25 by\n    binomial test at p < 0.05), at 75 ± 9.2% correct.\n  source: Results, Olfactory search in noisy gradients of airborne odor, paragraph 3; Figure 2B\n  quote: Almost all mice performed above chance in the first session ( Figure 2B ; binomial test,\n    p<0.05 for 24 out of 25 mice, 75 ± 9.2% correct, mean ± sd)\n  statistics:\n  - test: binomial test, per mouse\n    p: 0.05\n    p_relation: \"<\"\n    n: 24 of 25 mice\n  expected:\n  - quantity: mice above chance in first 100:0 session\n    value: 24\n    tolerance: 2.4\n  - quantity: mean percent correct in first 100:0 session\n    value: 75\n    tolerance: 7.5\n    unit: percent\n  - quantity: SD across mice of percent correct\n    value: 9.2\n    tolerance: 0.92\n    unit: percent\n  criterion: Each mouse's first 100:0 session; percent correct over its non-omission trials, as\n    Fig2B&Fig2S1-learning_stats.py computes it (0:0 trials excluded, sessions under 10 trials\n    skipped). The binomial test is of correct trials against 0.5; one-sided (greater) is the main\n    reading, as the test asks for above-chance performance, and two-sided is a variant. The\n    tolerance on the mean is 10%, as the reported 9.2 is the spread across mice and not an\n    uncertainty of the mean. The legend gives n = 26 for Figure 2B and the text 25 for the test;\n    both denominators are shown. Reproduced when all three values are within tolerance under one\n    reading.\n- id: fig2b-exceed-80-within-four\n  statement: Within four 100:0 sessions, most mice (19 of 26) exceed 80% correct.\n  source: Results, Olfactory search in noisy gradients of airborne odor, paragraph 3; Figure 2B\n  quote: Within four sessions, most animals exceeded 80% performance (19 out of 26)\n  expected:\n    quantity: mice exceeding 80% correct within four 100:0 sessions\n    value: 19\n    tolerance: 1.9\n  criterion: Per mouse, percent correct per 100:0 session as in fig2b-first-session-above-chance.\n    \"Exceeded 80% within four sessions\" is read as (a) any of the first four sessions above 80%,\n    or (b) the fourth session above 80%. Reproduced when the count is within tolerance under one\n    reading.\n- id: fig2s1-80-20-learning\n  statement: In the first 80:20 session mean performance across mice is about 60%, and most mice\n    (17 of 24) improve to above 70% over the next seven sessions; the others were excluded from\n    later experiments.\n  source: Results, Olfactory search in noisy gradients of airborne odor, paragraph 3; Figure 2\n    supplement 1D\n  quote: Following 100:0, mice were introduced to the 80:20 condition with mean performance across\n    mice in the first session reaching ~60% ( Figure 2—figure supplement 1 ). Most subjects\n    improved to exceed 70% performance over the next seven sessions (17 out of 24)\n  expected:\n  - quantity: mean percent correct across mice, first 80:20 session\n    value: 60\n    tolerance: 6\n    unit: percent\n  - quantity: mice exceeding 70% within the next seven 80:20 sessions\n    value: 17\n    tolerance: 1.7\n  criterion: Percent correct per 80:20 session over non-omission trials, as in\n    Fig2B&Fig2S1-learning_stats.py. \"Over the next seven sessions\" is read as (a) any of sessions\n    2 to 8 above 70%, or (b) any of sessions 1 to 8. Reproduced when both values are within\n    tolerance under one reading.\n- id: fig2s2a-vanillin-generalizes\n  statement: Mice trained on pinene perform no differently in their first vanillin session (Wilcoxon\n    rank-sum p = 0.827, n = 3), so the search generalizes across odors and does not rely on the\n    trigeminal system.\n  source: Results, Olfactory search in noisy gradients of airborne odor, paragraph 4; Figure 2\n    supplement 2A\n  quote: We found no differences in performance between vanillin and pinene sessions for these\n    mice ( Figure 2—figure supplement 2A ; Wilcoxon rank-sum test, p=0.827, n = 3)\n  statistics:\n  - test: Wilcoxon rank-sum test\n    p: 0.827\n    n: 3 mice\n  criterion: A claim of absence, judged on the paper's test, a Wilcoxon rank-sum test at p < 0.05.\n    The legend compares the last pinene 80:20 session with the first vanillin 80:20 session. The\n    Methods (Figure 2) say a two-group comparison uses all trials pooled, so the main reading\n    compares pooled trial outcomes (correct = 1) of the two sessions across the 3 mice; the test\n    on the 3 per-mouse percent-correct values is a variant, as is the code's comparison\n    (Fig2S2A-novel_odorant.py) of each mouse's mean 80:20 performance over all pinene against all\n    vanillin sessions in the interleaved folder. Reproduced when the main reading finds no\n    difference at p < 0.05; not reproduced when it does. The difference in percent correct is\n    reported either way.\n- id: fig2c-omission-chance\n  statement: On odor omission (0:0) probe trials mice perform at chance (binomial test p = 0.9989,\n    n = 19).\n  source: Results, Mice can use gradient cues in turbulent flow, paragraph 1; Figure 2C\n  quote: On these probe trials, mice performed at chance (binomial test, p=0.9989)\n  statistics:\n  - test: binomial test\n    p: 0.9989\n    n: 19 mice, 80:20 sessions with probe trials\n  criterion: A claim of absence, judged on the paper's test, a binomial test of correct 0:0\n    trials against 0.5 at p < 0.05. Sessions and trials selected as the Methods (Figure 2) give\n    them, from the 80:20 sessions with interleaved probe trials (code folder 80-20, conditions 1\n    and 3). The paper does not say whether trials are pooled across mice or whether the test is\n    one- or two-sided; the main reading pools all 0:0 trials and tests one-sided for above-chance\n    performance, which is the reading under which a p near 1 can arise; per-mouse tests are a\n    variant. Reproduced when the main reading finds no above-chance performance at p < 0.05; not\n    reproduced when it does. Percent correct on 0:0 trials is reported.\n- id: fig2c-omission-slower-tortuous\n  statement: On odor omission trials, trials last longer and nose trajectories are more tortuous\n    than on 80:20 trials (Wilcoxon rank-sum p < 0.05).\n  source: Results, Mice can use gradient cues in turbulent flow, paragraph 1; Figure 2C\n  quote: with longer trial durations (Wilcoxon rank-sum test, p<0.05) and more tortuous trajectories\n    (Wilcoxon rank-sum test, p<0.05) than on non-probe trials\n  statistics:\n  - about: trial duration, 0:0 against 80:20\n    test: Wilcoxon rank-sum test\n    p: 0.05\n    p_relation: \"<\"\n    n: 19 mice\n  - about: path tortuosity, 0:0 against 80:20\n    test: Wilcoxon rank-sum test\n    p: 0.05\n    p_relation: \"<\"\n    n: 19 mice\n  criterion: Sessions excluded when under 80 trials or under 60% correct on 80:20, and trials\n    longer than 10 s excluded (Methods, Figure 2). Trial duration from initiation poke to reward\n    poke; tortuosity as in Fig2C-F-performance_stats.py (see the opening comment). As a two-group\n    comparison, all trials pooled (Methods, Figure 2), two-sided rank-sum test. The code also skips\n    sessions with 0:0 performance of 60% or more (olfactometer contamination); that exclusion is a\n    variant. Reproduced when both measures are higher on 0:0 trials with p < 0.05; partially\n    reproduced when one is.\n- id: fig2d-performance-drops-with-ratio\n  statement: Performance drops as the concentration ratio becomes shallower (100:0, 80:20, 60:40),\n    with every pair different by pairwise Wilcoxon rank-sum test (p < 0.05, n = 15).\n  source: Results, Mice can use gradient cues in turbulent flow, paragraph 1; Figure 2D\n  quote: Performance drops with the concentration ratio ( ΔC ), consistent with our reasoning that\n    mice would use odor gradient cues in this task ( Figure 2D ; pairwise Wilcoxon rank-sum tests,\n    p<0.05, n = 15)\n  statistics:\n  - test: pairwise Wilcoxon rank-sum tests\n    p: 0.05\n    p_relation: \"<\"\n    n: 15 mice\n  criterion: Interleaved sessions (code folder interleaved), sessions excluded under 80 trials or\n    under 60% correct on 80:20 (Methods); the code instead excludes on 100:0 performance of 60% or\n    less and on 0:0 performance of 60% or more, shown as a variant. Per session percent correct for\n    each ratio, averaged over sessions per mouse. As a comparison of three groups, rank-sum tests\n    on the per-mouse averages (Methods, Figure 2), two-sided, uncorrected as the paper reports\n    them. Reproduced when the mean across mice orders 100:0 > 80:20 > 60:40 and all three pairs\n    differ at p < 0.05; partially reproduced when the order holds and one or two pairs differ.\n- id: fig2d-duration-tortuosity-80-60\n  statement: Changing the ratio from 80:20 to 60:40 does not affect trial duration or path\n    tortuosity.\n  source: Results, Mice can use gradient cues in turbulent flow, paragraph 1; Figure 2D\n  quote: Varying the concentration ratio from 80:20 to 60:40 did not affect trial duration or path\n    tortuosity, defined as actual path length divided by direct path length ( Figure 2D ; pairwise\n    Wilcoxon rank-sum tests, p>0.05)\n  statistics:\n  - test: pairwise Wilcoxon rank-sum tests\n    p: 0.05\n    p_relation: \">\"\n    n: 15 mice\n  criterion: A claim of absence, judged on the paper's test. Per-mouse averages over all trials of\n    all sessions (as Fig2C-F-performance_stats.py averages them) for 80:20 and 60:40, two-sided\n    rank-sum test at p < 0.05, sessions and trials selected as in fig2d-performance-drops-with-ratio.\n    Reproduced when neither measure differs; not reproduced when either does. Effect sizes are\n    reported.\n  depends_on:\n  - fig2d-performance-drops-with-ratio\n- id: fig2d-100-0-longer\n  statement: Trial duration and path tortuosity are slightly but significantly greater in the 100:0\n    condition.\n  source: Results, Mice can use gradient cues in turbulent flow, paragraph 1; Figure 2D\n  quote: However, trial duration and path tortuosity were slightly, but statistically\n    significantly, longer in the 100:0 condition (pairwise Wilcoxon rank-sum tests, p<0.05)\n  statistics:\n  - test: pairwise Wilcoxon rank-sum tests\n    p: 0.05\n    p_relation: \"<\"\n    n: 15 mice\n  criterion: As in fig2d-duration-tortuosity-80-60. \"Longer in the 100:0 condition\" is read as\n    100:0 greater than both 80:20 and 60:40. Reproduced when, for both measures, 100:0 is greater\n    than each other ratio with p < 0.05; partially reproduced when that holds for one measure or\n    against one ratio.\n  depends_on:\n  - fig2d-performance-drops-with-ratio\n- id: fig2e-constant-gradient-equal\n  statement: With constant concentration difference and varied absolute concentration (90:30 and\n    30:10), mice perform equally well in the first session (p = 0.465, n = 5), also within its\n    first 20 trials (p = 0.296), so odor gradients and not intensity judgments guide the search.\n  source: Results, Mice can use gradient cues in turbulent flow, paragraph 2; Figure 2E and Figure 2\n    supplement 2B\n  quote: In both conditions, mice performed equally well in the first session of training ( Figure\n    2E ; Wilcoxon rank-sum test, p=0.465, n = 5). This equal performance is true within the first\n    20 trials of the session ( Figure 2—figure supplement 2 ; Wilcoxon rank-sum test, p=0.296)\n  statistics:\n  - about: whole first session\n    test: Wilcoxon rank-sum test\n    p: 0.465\n    n: 5 mice\n  - about: first 20 trials\n    test: Wilcoxon rank-sum test\n    p: 0.296\n    n: 5 mice\n  criterion: A claim of absence, judged on the paper's test, a rank-sum test at p < 0.05. First\n    session of the thresholding folder per mouse; sessions under 80 trials or under 60% correct on\n    90:30 excluded and trials over 10 s excluded (Methods, Figure 2). As a two-group comparison\n    the Methods pool all trials, so the main reading compares pooled trial outcomes of 90:30 and\n    30:10; the test on per-mouse percent correct (n = 5) is a variant. \"Within the first 20 trials\"\n    is read as the first 20 trials of each condition, as the code counts them per condition; the\n    first 20 trials of the session is a variant. The code (Fig2S2B-thresholding_first_session.py)\n    tests running percent correct, smoothed over 20 trials, with a paired Wilcoxon signed-rank\n    test at each trial index; that is shown as a variant. Reproduced when neither test finds a\n    difference; not reproduced when either does.\n- id: fig2f-naris-occlusion\n  statement: Naris occlusion does not significantly affect performance or path tortuosity; trial\n    duration is slightly longer with the stitch than with no stitch, but not than with a sham\n    stitch, so stereo olfaction is not necessary for the task.\n  source: Results, Mice can use gradient cues in turbulent flow, paragraphs 3 and 4; Figure 2F\n  quote: We found that naris occlusion did not significantly impact performance or path tortuosity\n    (pairwise Wilcoxon rank-sum tests, p>0.05). When compared with the no-stitch condition, the\n    naris stitch condition resulted in a slight, but statistically significant, increase in trial\n    duration (pairwise Wilcoxon rank-sum test, p<0.05)\n  statistics:\n  - about: performance and tortuosity, among stitch, sham and no stitch\n    test: pairwise Wilcoxon rank-sum tests\n    p: 0.05\n    p_relation: \">\"\n    n: 13 mice\n  - about: trial duration, stitch against no stitch\n    test: pairwise Wilcoxon rank-sum test\n    p: 0.05\n    p_relation: \"<\"\n    n: 13 mice\n  - about: trial duration, stitch against sham\n    test: pairwise Wilcoxon rank-sum test\n    p: 0.05\n    p_relation: \">\"\n    n: 13 mice\n  criterion: Occlusion sessions (code folder nostril-occlusion), condition per session from the\n    notes (left or right occlusion pooled as stitch), pinene sessions only, 0:0 trials excluded,\n    sessions and trials selected as the Methods (Figure 2) give them. Per-mouse averages of\n    percent correct, trial duration and tortuosity per condition; pairwise two-sided rank-sum tests\n    across mice, using the mice with data in each pair. Reproduced when performance and\n    tortuosity show no pair different at p < 0.05, duration differs between stitch and no stitch\n    with stitch longer, and stitch and sham do not differ; partially reproduced when the absence\n    holds and the duration pattern does not. Effect sizes are reported.\n- id: fig3bc-shorter-sniffs-in-trials\n  statement: Inhalation and sniff durations are shorter during trials than during inter-trial\n    intervals, in every mouse (Kolmogorov-Smirnov p << 0.01, n = 11).\n  source: Results, Sniff rate and occupancy are consistent across trials and gradient conditions,\n    paragraph 1; Figure 3B-C\n  quote: In this active behavioral state, inhalation and sniff durations were shorter during trials\n    than during ITIs (p << 0.01 for all mice; Kolmogorov–Smirnov test; Figure 3B, C )\n  statistics:\n  - test: Kolmogorov-Smirnov test, per mouse\n    p: 0.01\n    p_relation: \"<\"\n    n: 11 mice\n  criterion: Inhalation and exhalation times as the Methods give them (Data analysis). Inhalation\n    duration from inhalation onset to the next exhalation onset; sniff duration from one inhalation\n    onset to the next. Within-trial sniffs from trial initiation to trial end (Figure 3A legend);\n    ITI sniffs from trial end to the next initiation. Per mouse, two-sample KS test of within-trial\n    against ITI durations, all sessions pooled. Reproduced when, for both measures, every mouse has\n    p < 0.01 with the within-trial median shorter; partially reproduced when that holds for at\n    least 9 of the 11 mice for both measures. The percentile pool and polarity readings of the\n    opening comment are each run.\n- id: fig3a-sniff-time-course\n  statement: Sniffing follows a consistent pattern across trials, an inhalation just before\n    initiation, a long exhalation or pause, a rapid burst of sniffs, then slower sniffing on the\n    approach to the target, and the sniff rate is highest near the initiation port.\n  source: Results, Sniff rate and occupancy are consistent across trials and gradient conditions,\n    paragraph 1; Figure 3A and 3G\n  quote: Next, the mice performed a rapid burst of sniffs, then sniffed more slowly as they\n    approached the target ( Figure 3A ) ... the sniff rate was highest near the initiation port and\n    slower on the approach to target ( Figure 3G )\n  criterion: Mean instantaneous sniff rate (inverse of sniff duration) aligned to trial initiation,\n    per mouse, as in the Figure 3A legend; sniff-rate maps as the Methods (Figure 3) give them, a\n    50 x 30 grid of 0.5 cm bins of nose position, sniff count divided by occupancy. The bin width\n    of the time course is not given; 25 ms is used, a standard choice. Reproduced when, in the\n    grand mean, the rate peaks within the first second after initiation above its value at\n    initiation and falls afterward, and the mean sniff rate in the third of the arena nearest the\n    initiation port exceeds that in the third nearest the decision line in at least 8 of 11 mice.\n- id: fig3f-occupancy-balanced\n  statement: Individual mice show position biases, but these are not systematic across mice, so\n    the across-mouse mean occupancy is evenly distributed across the two sides of the arena.\n  source: Results, Sniff rate and occupancy are consistent across trials and gradient conditions,\n    paragraph 1; Figure 3F and Figure 3 supplement 1\n  quote: Although individual mice showed position biases ( Figure 3—figure supplement 1 ), these\n    biases were not systematic across mice, so that the across-mouse mean occupancy distribution\n    was evenly distributed across the two sides of the arena ( Figure 3F ; n = 19)\n  criterion: Occupancy as the Methods (Figure 3) give it, nose position in a 50 x 30 grid of 0.5 cm\n    bins, fraction of frames per bin, per mouse. The paper names no test or window; within trials\n    is used, as the figure shows search behavior, and all frames is a variant. Per mouse, the\n    side bias is the fraction of occupancy on the left half minus that on the right. Reproduced\n    when the mean bias across the 19 mice does not differ from zero by a two-sided Wilcoxon\n    signed-rank test at p < 0.05 and at least one mouse has an absolute bias above 0.1.\n- id: fig3-sampling-omission-changes\n  statement: Active sampling measures do not differ across gradient or naris occlusion conditions,\n    but change on odor omission trials, with more fast sniffing and head turns.\n  source: Results, Sniff rate and occupancy are consistent across trials and gradient conditions,\n    paragraph 1\n  quote: These measures of active sampling were not statistically distinguishable across gradient\n    or naris occlusion conditions, but changed significantly on odor omission probe trials, with\n    more fast sniffing and head turns overall\n  criterion: The paper names neither the measures nor the test. The measures read here are the\n    mean within-trial sniff rate and the number of head turns per trial (sign changes of yaw\n    velocity, Figure 4B); the test is the one the Methods give for Figure 2, pairwise rank-sum\n    tests on per-mouse averages for three or more conditions and pooled trials for two. The\n    readings for \"fast sniffing\" are (a) mean sniff rate and (b) fraction of sniffs above 8 Hz.\n    The absence part is judged on that test at p < 0.05. Reproduced when no gradient or occlusion\n    pair differs and 0:0 trials have higher sniff rate and more head turns than 80:20 trials at p\n    < 0.05 under one reading; partially reproduced when the absence holds and one omission change\n    does.\n  depends_on:\n  - fig3bc-shorter-sniffs-in-trials\n- id: fig5a-kinematics-locked-to-sniff\n  statement: During search, nose speed, head yaw velocity and Z-velocity are locked to the sniff\n    cycle; nose speed peaks at inhalation onset, yaw velocity peaks centrifugally at inhalation,\n    Z-velocity peaks upward at inhalation onset, and these modulations are absent from\n    trial-shuffled data (permutation test, p < 0.001).\n  source: Results, Mice synchronize three-dimensional kinematic rhythms with sniffing during\n    olfactory search, paragraphs 1 and 2; Figure 5A and Figure 5 supplement 1\n  quote: On average, nose speed accelerates during exhalation, peaks at inhalation onset, and\n    decelerates during inhalation ... These modulations were absent from trial-shuffled data (\n    Figure 5—figure supplement 1 ; permutation test, p<0.001)\n  statistics:\n  - test: permutation test against 1000 trial shuffles\n    p: 0.001\n    p_relation: \"<\"\n    n: 11 mice\n  criterion: Kinematics from the Deeplabcut points as the Figure 4B legend defines them (nose speed,\n    snout displacement per frame; yaw velocity, frame-to-frame change in the angle between the\n    snout-head and head-body segments, centrifugal positive; Z-velocity, change in snout-head\n    distance), shifted 25 ms. A 400 ms window centred on each inhalation onset (Methods, Figures 4\n    and 5); within-trial sniffs before the decision line; trials with any nose speed above 100\n    pixels per frame dropped. Sniff-aligned mean per mouse, then grand mean over 11 mice. The\n    shuffle pairs the sniff times of one trial with the kinematics of another trial of the same\n    mouse, 1000 times; the statistic compared is open, and the readings are (a) the modulation\n    depth of the grand mean (max minus min) and (b) the value at inhalation onset. Reproduced when\n    the real grand mean exceeds all 1000 shuffles for all three parameters under one reading, and\n    the peaks of nose speed, centrifugal yaw velocity and upward Z-velocity fall within 50 ms of\n    inhalation onset. Partially reproduced when the shuffle test holds and a peak lies outside 50\n    ms.\n  depends_on:\n  - fig3bc-shorter-sniffs-in-trials\n- id: fig5-iti-synchrony-reduced\n  statement: Sniff synchrony of all three kinematic parameters is reduced during the inter-trial\n    interval; nose speed modulation is slightly different from shuffled data, while yaw and\n    Z-velocity modulations are indistinguishable from shuffled data, even when only high-speed ITI\n    movement is analysed.\n  source: Results, Mice synchronize three-dimensional kinematic rhythms with sniffing during\n    olfactory search, paragraph 2; Figure 5A-C, Figure 5 supplements 1 and 2\n  quote: For nose speed, yaw velocity, and Z-velocity, sniff synchrony is significantly reduced\n    during the ITI when the mouse is returning from the reward port to initiate the next trial,\n    even when the mouse is sniffing rapidly. Modulations in nose speed were slightly different\n    than trial-shuffled data, showing that sniff-synchronized movement is not totally absent\n    during the ITI, whereas modulations in yaw velocity and Z-velocity were indistinguishable from\n    trial-shuffled data\n  criterion: As in fig5a-kinematics-locked-to-sniff, for ITI sniffs from reward-port entry to the\n    first initiation-port entry (Methods, Figures 4 and 5), and again for sniffs at nose speeds\n    above 15 cm/s (Figure 5 supplement 2). The paper gives no test for \"reduced\"; the modulation\n    depth of each mouse's sniff-aligned mean is compared between trial and ITI sniffs by a\n    one-sided Wilcoxon signed-rank test across the 11 mice. Reproduced when all three parameters\n    have smaller ITI depth at p < 0.05, the ITI nose-speed grand mean exceeds the 95th percentile\n    of its shuffles, and the ITI yaw and Z grand means do not; partially reproduced when the\n    reduction holds and the shuffle pattern does not.\n  depends_on:\n  - fig5a-kinematics-locked-to-sniff\n- id: fig5bc-cross-correlation-coherence\n  statement: Cross-correlation and spectral coherence show synchrony between nose movement and\n    sniffing during trials, with kinematic rhythms locked to sniffing with tens of milliseconds\n    precision.\n  source: Results, Mice synchronize three-dimensional kinematic rhythms with sniffing during\n    olfactory search, paragraph 2; Figure 5B-C\n  quote: Cross-correlation and spectral coherence analysis further demonstrates the synchrony\n    between nose movement and sniffing ( Figure 5B, C )\n  criterion: As the Methods (Sniff synchronization) give it, each sniff's thermistor signal\n    cross-correlated (normalized) with each kinematic signal from -200 to +200 ms around inhalation\n    onset, and coherence computed over the same window, for trial and ITI sniffs. The coherence\n    estimator is not given; magnitude-squared coherence on the 400 ms window (32 samples) is used,\n    a standard choice. Reproduced when, for all three parameters, the grand-mean peak absolute\n    cross-correlation and the peak coherence between 4 and 15 Hz are higher for trial than ITI\n    sniffs, and the cross-correlation peak lag is within 50 ms of zero for trial sniffs.\n  depends_on:\n  - fig5a-kinematics-locked-to-sniff\n- id: fig5s2-premature-initiation\n  statement: After premature attempts to initiate a trial during the ITI, mice execute\n    sniff-synchronized movement without odor, and sniff synchrony changes markedly between\n    crossing the decision line and entering the reward port.\n  source: Results, Mice synchronize three-dimensional kinematic rhythms with sniffing during\n    olfactory search, paragraph 3; Figure 5 supplement 2 (top)\n  quote: After such premature attempts at trial initiation, the mice execute sniff-synchronized\n    movement, despite the absence of the experimenter-applied odor stimulus\n  criterion: Sniff-aligned kinematics as in fig5a-kinematics-locked-to-sniff, for ITI sniffs from\n    the first premature initiation-poke entry to the next successful initiation, and for trial\n    sniffs from the decision line to reward-port entry (Figure 5 supplement 2 legend). Reproduced\n    when, for nose speed and yaw velocity, the premature-initiation modulation depth exceeds that\n    of the ITI sniffs of fig5-iti-synchrony-reduced in at least 8 of 11 mice, and the post-decision\n    depth differs from the pre-decision depth by a two-sided Wilcoxon signed-rank test at p < 0.05.\n  depends_on:\n  - fig5-iti-synchrony-reduced\n- id: fig6f-loglik-rises-to-100\n  statement: AR-HMMs fit to the three-point trajectories with 6 to 100 motifs have held-out\n    log-likelihood that keeps rising up to 100 motifs, without a peak or plateau.\n  source: Results, State space modeling finds recurring motifs that are sequenced diversely across\n    mice, paragraph 1; Figure 6F; Methods, Model selection\n  quote: We fit different AR-HMMs each constrained to find a particular number of motifs (between 6\n    and 100) and found that the cross-validated log-likelihood of these fits continued to rise up\n    to 100 motifs\n  criterion: The AR-HMM as the Methods give it (Auto-regressive hidden Markov model, Model fits),\n    on the six coordinates of nose, head and body at 80 Hz from 13 of 15 mice in the variable\n    concentration, naris occlusion and constant concentration difference experiments; uniform\n    initial state, Dirichlet rows with concentration 4, matrix normal inverse Wishart AR priors\n    (identity scale, 8 degrees of freedom, identity prior mean for A, zero for b), Gibbs sampling\n    with pyhsmm for 300 iterations keeping the last 100. Trials longer than the 95th percentile of\n    trial lengths are dropped, as ARHMM-code/olfactory_search.py does. Which two mice are excluded\n    for low performance, the held-out split and the coordinate preprocessing are open; the split\n    is read as (a) 20% of trials held out at random and (b) five-fold cross-validation, and\n    coordinates are used in pixels as tracked. The code's run_xval-over-K.py fits with EM in the\n    ssm package, which the Methods say was not used; it is a variant. Reproduced when, under one\n    reading, held-out log-likelihood increases with S over a grid including 6, 10, 16, 20, 50 and\n    100 states, with the largest at 100.\n- id: fig6-map-confidence\n  statement: The MAP motif assignments of the 16-state model have posterior probability above 0.8\n    in 66.2% of time steps across the 17,195 modeled trials.\n  source: Methods, MAP sequences\n  quote: The inferred MAP motifs tended to have high posterior probability, which exceeded 0.8 in\n    66.2% of all time steps across the 17,195 trials in the modeled dataset\n  expected:\n  - quantity: fraction of time steps with MAP posterior above 0.8\n    value: 66.2\n    tolerance: 6.62\n    unit: percent\n  - quantity: trials in the modeled dataset\n    value: 17195\n    tolerance: 1719.5\n  criterion: The S = 16 model of fig6f-loglik-rises-to-100 fit to all selected trials; posterior\n    state probabilities per time step from the frequencies over the retained Gibbs samples, MAP\n    the most frequent state. Reproduced when both values are within tolerance.\n  depends_on:\n  - fig6f-loglik-rises-to-100\n- id: fig6d-mouse-identity-decoded\n  statement: A linear classifier decodes mouse identity from single-trial motif sequences above\n    chance for eight of nine mice (p < 0.01).\n  source: Results, State space modeling finds recurring motifs that are sequenced diversely across\n    mice, paragraph 2; Figure 6D\n  quote: A classifier trained to decode mouse identity from the motif sequences on a trial-by-trial\n    basis was able to perform above chance for eight out of nine mice ( Figure 6D ; p<0.01)\n  statistics:\n  - test: label permutation test\n    p: 0.01\n    p_relation: \"<\"\n    n: 9 mice, 80:20 trials\n  expected:\n    quantity: mice decoded above chance\n    value: 8\n    tolerance: 0.8\n  criterion: As the Methods (Decoding analysis) give it, linear discriminant analysis on each\n    trial's empirical transition probability matrix from the S = 16 MAP sequence, 80:20 trials\n    only, stratified five-fold cross-validation on the combination of choice, condition and mouse;\n    100 label shuffles of the training set per fold, z-score of per-class accuracy per fold,\n    averaged across folds, and p from the averaged z under a normal distribution. Which 9 mice\n    are shown is open; the 9 mice of the variable concentration experiment used in the AR-HMM\n    (Methods) are the main reading. Reproduced when 7 to 9 mice are decoded above chance at p <\n    0.01 (8 within tolerance, rounded to whole mice).\n  depends_on:\n  - fig6f-loglik-rises-to-100\n- id: fig6e-condition-decoding\n  statement: Motif sequences distinguish odor omission trials from other trials, but do not\n    distinguish the odor concentration ratios.\n  source: Results, State space modeling finds recurring motifs that are sequenced diversely across\n    mice, paragraph 2; Figure 6E\n  quote: Across the different concentration ratios ( Figure 2D ), movement sequences were not\n    statistically distinguishable ( Figure 6E ). The only condition that gave distinguishable motif\n    patterns were the odor omission trials (0:0)\n  criterion: As in fig6d-mouse-identity-decoded, decoding condition (100:0, 80:20, 60:40, 0:0) on\n    trials pooled across the 9 mice of the variable concentration experiment, with the per-class\n    shuffle test at p < 0.01, the threshold of the Figure 6D legend. The absence part is judged on\n    that test. Reproduced when 0:0 is decoded above chance and none of the three ratios is; not\n    reproduced when any ratio is decoded above chance or 0:0 is not.\n  depends_on:\n  - fig6f-loglik-rises-to-100\n- id: fig6s2-robust-to-state-number\n  statement: Models with 6, 10 or 20 states give results equivalent to the 16-state model.\n  source: Results, State space modeling finds recurring motifs that are sequenced diversely across\n    mice, paragraph 1; Figure 6 supplements 2 to 4; Methods, Model selection\n  quote: models with S = 6, 10, or 20 gave equivalent results ( Figure 6—figure supplements 2 – 4 )\n  criterion: Each model fit as in fig6f-loglik-rises-to-100. \"Equivalent\" is read through the\n    findings these supplements repeat (panels A to E as in Figure 6, with transition matrices and\n    sniff synchronization), namely clustering into two groups of motifs with the early and late\n    onsets of fig7b-investigation-early-approach-late. Reproduced when, for S = 6, 10 and 20, the\n    transition-matrix clustering gives two groups whose median normalized onset times differ in\n    the same direction as at S = 16 by a two-sided Mann-Whitney test at p < 0.05 over motif\n    instances; partially reproduced when that holds for two of the three.\n  depends_on:\n  - fig7b-investigation-early-approach-late\n- id: fig7a-two-motif-clusters\n  statement: Clustering the motif transition matrix separates the motifs into two groups,\n    putatively investigation and approach.\n  source: Results, Movement motifs reveal two-state organization of olfactory search, paragraph 2;\n    Figure 7A\n  quote: To reveal higher-order structure in the temporal organization of these motifs, we applied\n    a clustering algorithm that minimizes the Euclidean distance between rows of the Markov\n    transition matrix ... This clustering separated motifs into two groups\n  criterion: The 11 motifs of the S = 16 model that each take at least 5% of frames (Results,\n    paragraph 1 of the previous section). The clustering algorithm is open beyond \"minimizing the\n    Euclidean distance between rows\" (Methods, Figure 7); the readings are (a) hierarchical\n    clustering of rows with Euclidean distance and Ward linkage cut at two clusters, (b) k-means\n    with k = 2 on the rows, each on the log transition probabilities shown in the figure and on\n    the probabilities. The group whose motifs start earlier in trials is labelled investigation.\n    Reproduced when, under one reading, the two-cluster split has a silhouette score above 0.25\n    and each group holds at least two motifs; the split under every reading is reported.\n  depends_on:\n  - fig6f-loglik-rises-to-100\n- id: fig7b-investigation-early-approach-late\n  statement: Investigation motifs tend to occur early in the trial and approach motifs later, so\n    trials begin with investigation and end with approach.\n  source: Results, Movement motifs reveal two-state organization of olfactory search, paragraph 2;\n    Figure 7B-D\n  quote: First, investigation and approach motifs cluster their onset times in the trial, with\n    investigation motifs tending to occur early in the trial, while approach motifs tend to begin\n    later ( Figure 7B )\n  criterion: Onset times of each motif normalized by trial duration (Figure 7B legend), per mouse\n    over the 9 mice. Reproduced when the median normalized onset of investigation motifs is earlier\n    than that of approach motifs in at least 8 of 9 mice, and the first frame of trials is in an\n    investigation motif and the last in an approach motif in more than half of trials.\n  depends_on:\n  - fig7a-two-motif-clusters\n- id: fig7cd-approach-switches-back\n  statement: Entering the approach state is not a final commitment; switches from approach back to\n    investigation are common.\n  source: Results, Movement motifs reveal two-state organization of olfactory search, paragraph 2;\n    Figure 7C-D\n  quote: Importantly, entering the approach state is not a final, ballistic commitment to a given\n    water port – switches from approach back to investigation were common\n  criterion: The paper gives no number for \"common\". Per trial, whether the state sequence\n    contains an approach-to-investigation switch lasting at least one motif instance. Read as (a)\n    at least 25% of trials, or (b) a switch on most trials of each mouse's sessions. Reproduced\n    when the fraction pooled over the 9 mice is 25% or more (reading a), with reading (b)\n    reported.\n  depends_on:\n  - fig7a-two-motif-clusters\n- id: fig7e-states-speed-sniff\n  statement: During investigation motifs mice move more slowly and sniff faster; approach motifs go\n    with faster movement and slower sniffing.\n  source: Results, Movement motifs reveal two-state organization of olfactory search, paragraph 2;\n    Figure 7E\n  quote: During investigation motifs, the mice moved more slowly and sniffed more rapidly, whereas\n    the approach states were associated with faster movement and slower sniffing ( Figure 7E )\n  criterion: Per motif and mouse, mean nose speed and mean instantaneous sniff rate over its frames,\n    normalized within mouse (Figure 7E legend; z-scoring is used, a standard choice), for the 4\n    mice with sniff data. Reproduced when, in each of the 4 mice, the mean over investigation\n    motifs of normalized nose speed is lower and of normalized sniff rate is higher than over\n    approach motifs; partially reproduced when that holds in 3 mice.\n  depends_on:\n  - fig7a-two-motif-clusters\n  - fig3bc-shorter-sniffs-in-trials\n- id: fig7f-investigation-more-synchronized\n  statement: Nose speed and yaw velocity are more synchronized with sniffing during investigation\n    than approach, beyond what across-trial tendencies explain (1000 shuffles, p < 0.001), while\n    Z-velocity modulation does not differ (p = 0.31).\n  source: Results, Movement motifs reveal two-state organization of olfactory search, paragraph 2;\n    Figure 7F and Figure 8 supplement 1\n  quote: This analysis showed that nose speed and yaw velocity modulation exceeded what would be\n    expected from across-trial tendencies (1000 shuffles, p<0.001), while the Z-velocity\n    modulation did not (p=0.31)\n  statistics:\n  - about: sniff-triggered averages, investigation against approach\n    test: Kolmogorov-Smirnov test\n    p: 0.01\n    p_relation: \"<\"\n    n: 4 mice\n  - about: nose speed and yaw velocity, KS statistic against trial shuffles\n    test: permutation test, 1000 shuffles\n    p: 0.001\n    p_relation: \"<\"\n    n: 4 mice\n  - about: Z-velocity, KS statistic against trial shuffles\n    test: permutation test, 1000 shuffles\n    p: 0.31\n    n: 4 mice\n  criterion: Sniffs labelled by the state at the inhalation time (Methods, Figure 7); sniff-aligned\n    kinematics as in fig5a-kinematics-locked-to-sniff, grand mean over the 4 mice per state. The\n    statistic is the KS statistic between the investigation and approach sniff-triggered averages\n    (Figure 8 supplement 1 legend); the null is 1000 trial shuffles. What is shuffled is open; the\n    readings are (a) state labels shuffled across trials within mouse, and (b) sniff times paired\n    with another trial's kinematics. The modulation index (max - min)/(max + min) of the grand mean\n    (Figure 7F legend) is reported per state. Reproduced when, under one reading, nose speed and\n    yaw velocity have p < 0.001 with higher index for investigation, and Z-velocity has p >= 0.05,\n    the paper's test for that absence; partially reproduced when one of nose speed or yaw holds.\n  depends_on:\n  - fig7a-two-motif-clusters\n  - fig5a-kinematics-locked-to-sniff\n- id: fig8e-motif-onsets-locked-to-sniff\n  statement: All investigation motifs have onsets significantly modulated by the sniff cycle in\n    both time and phase coordinates (p < 0.001); one approach motif is significantly modulated in\n    time (p = 0.003) and two in phase (p = 0.015 and p < 0.001).\n  source: Results, Investigation motif onsets are precisely locked to sniffing, paragraph 3; Figure\n    8E and Figure 8 supplement 2\n  quote: All investigation motifs were significantly modulated for both time and phase coordinates\n    ( Figure 8E ; filled symbols, permutation test, p<0.001), with some having higher MI in time,\n    and others in phase. One approach motif was significantly modulated in time coordinates (\n    Figure 8E ; right-half filled symbol, p=0.003), while two approach motifs were significantly\n    modulated in phase coordinates ( Figure 8E ; left-half filled symbols, p=0.015 and p<0.001)\n  statistics:\n  - about: investigation motifs, time and phase\n    test: permutation test, 1000 trial shuffles\n    p: 0.001\n    p_relation: \"<\"\n    n: 4 mice\n  - about: one approach motif, time\n    test: permutation test\n    p: 0.003\n    n: 4 mice\n  - about: approach motifs, phase\n    test: permutation test\n    p: 0.015\n    n: 4 mice\n  - about: approach motifs, phase, second motif\n    test: permutation test\n    p: 0.001\n    p_relation: \"<\"\n    n: 4 mice\n  criterion: As the Methods (Figure 8) and the Figure 8 legend give it. Time, a peristimulus\n    histogram of inhalation times around each motif onset; phase, a histogram of motif onsets in\n    sniff phase (onset latency from the preceding inhalation over that sniff's duration), bins of\n    12.5 ms in time; per mouse, then the mean over the 4 mice; modulation index (max - min)/(max +\n    min) of the mean histogram, against 1000 trial-shuffled means. The window of the time\n    histogram is open; plus and minus 200 ms, the window of the kinematic analyses, is used, and\n    plus and minus 500 ms is a variant. The number of phase bins is open; 20 is used, a standard\n    choice. Reproduced when every investigation motif has p < 0.01 in both coordinates and at most\n    a third of approach motifs do in either; partially reproduced when most investigation motifs\n    do. The legend's half-filled convention (left half for time) is the reverse of the Results'\n    wording; the counts are judged without it.\n  depends_on:\n  - fig7a-two-motif-clusters\n  - fig3bc-shorter-sniffs-in-trials\n- id: fig8d-phase-consistent-across-mice\n  statement: The sniff-phase alignment of motif onsets is consistent across mice, with some motifs\n    tending to occur early in the sniff cycle during inhalation and others later.\n  source: Results, Investigation motif onsets are precisely locked to sniffing, paragraph 2; Figure\n    8D\n  quote: Importantly, these timing relationships are consistent across mice, with some motifs\n    tending to occur early in the sniff cycle during inhalation and others occurring later in the\n    sniff cycle ( Figure 8D )\n  criterion: Per mouse and motif, the mean sniff phase of onsets (circular mean) as in\n    fig8e-motif-onsets-locked-to-sniff. Reproduced when the per-motif mean phases correlate\n    between every pair of the 4 mice (circular correlation above zero) and the investigation motifs\n    span mean phases both before and after the mean end of inhalation.\n  depends_on:\n  - fig8e-motif-onsets-locked-to-sniff\n- id: fig9a-investigate-near-port\n  statement: Mice investigate mainly near the initiation port and approach mainly near the decision\n    line, with the two occupancy maps overlapping between them, and most change in the\n    investigation-approach index occurs between 5 and 10 cm from the initiation port.\n  source: Results, Investigation and approach occupancy maps suggest a serial-sniff comparison\n    strategy, paragraph 2; Figure 9A and 9D\n  quote: As expected from the temporal structure of investigation and approach ( Figure 7C, D ), the\n    mice primarily investigate near the initiation port ( Figure 9A ; n = 9 mice) and primarily\n    approach close to the decision line ... Along the longitudinal axis, most of the change in this\n    index occurred between inflection points at 5 and 10 cm\n  criterion: Occupancy as the Methods (Figures 9 and 10) give it, nose position in a 25 x 15 grid of\n    1 cm bins, separate for investigation and approach frames, normalized by total occupancy per\n    bin; I.A.I. = (I - A)/(I + A) from the projections onto the longitudinal axis, per mouse. The\n    Gaussian smoothing width is not given; 1 bin SD is used, and no smoothing is a variant.\n    Reproduced when the mean I.A.I. across 9 mice is positive in the bin nearest the initiation\n    port and negative in the bin before the decision line, and the bins between 5 and 10 cm hold\n    at least half of its total change from the initiation port to the decision line.\n  depends_on:\n  - fig7a-two-motif-clusters\n- id: fig9-switch-on-chosen-side\n  statement: With trials oriented so the chosen side is up, the overlap of investigation and\n    approach is displaced toward the chosen side in every mouse, with mainly investigation on the\n    unchosen side and approach on the chosen side.\n  source: Results, Investigation and approach occupancy maps suggest a serial-sniff comparison\n    strategy, paragraphs 2 and 3; Figure 9B, 9F and Figure 9 supplement 1B\n  quote: However, if trials are oriented such that the chosen side is always up in the occupancy\n    maps, the overlap region is displaced toward the chosen side of the arena in all individual\n    mice ( Figure 9—figure supplement 1B )\n  criterion: Maps as in fig9a-investigate-near-port with right-choice trials flipped laterally. The\n    overlap region is the set of bins where both investigation and approach occupancy exceed half\n    their maximum, a standard choice the paper does not fix; its occupancy-weighted lateral centre\n    per mouse. Reproduced when the centre lies on the chosen side of the midline in all 9 mice and\n    the mean lateral I.A.I. in the transition zone is higher on the unchosen than the chosen half;\n    partially reproduced when it holds in 7 or 8 mice.\n  depends_on:\n  - fig9a-investigate-near-port\n- id: fig10c-correct-more-investigation-transition-zone\n  statement: Correct trials have higher investigation-approach index in the latter part of the\n    transition zone, and incorrect trials higher index near the decision line (permutation test, p\n    < 0.001, n = 9).\n  source: Results, Investigation and approach occupancy maps suggest a serial-sniff comparison\n    strategy, paragraph 5; Figure 10C\n  quote: Correct trials featured significantly higher I.A.I. (greater investigation) in the latter\n    part of the transition zone, while past the decision zone the I.A.I. was higher for incorrect\n    trials ( Figure 10C ; permutation test, p<0.001, n = 9 mice)\n  statistics:\n  - test: permutation test, 1000 label shuffles within mice\n    p: 0.001\n    p_relation: \"<\"\n    n: 9 mice\n  criterion: Longitudinal I.A.I. in 2.5 cm bins (Figure 10C legend) for correct and incorrect trials\n    per mouse; the grand mean of per-mouse differences, against 1000 shuffles of correct and\n    incorrect labels within each mouse (Methods, Figures 9 and 10). How significance is assigned to\n    bins is open; the readings are (a) per bin, the real difference outside the 0.5 to 99.5\n    percentile of its shuffles, and (b) per bin, outside the range of the 1000 shuffles. \"Past the\n    decision zone\" is read as the bins beyond 10 cm. Reproduced when, under one reading, a bin in\n    7.5 to 10 cm is significant with correct higher and a bin beyond 10 cm is significant with\n    incorrect higher.\n  depends_on:\n  - fig9a-investigate-near-port\n- id: fig10g-investigate-across-midline\n  statement: Within the transition zone, correct trials have more investigation at and on the\n    unchosen side of the midline, and incorrect trials more investigation laterally, downwind of\n    the odor port (permutation test, p < 0.001).\n  source: Results, Investigation and approach occupancy maps suggest a serial-sniff comparison\n    strategy, paragraph 6; Figure 10G\n  quote: Correct trials featured significantly increased investigation at and on the unchosen side\n    of the midline relative to incorrect trials ( Figure 10G ; permutation test, p<0.001, n = 9\n    mice) ... Further, investigation more laterally, downwind of the odor port, was increased on\n    incorrect trials\n  statistics:\n  - test: permutation test, 1000 label shuffles within mice\n    p: 0.001\n    p_relation: \"<\"\n    n: 9 mice\n  criterion: Lateral investigation occupancy within 5 to 10 cm of the initiation port, chosen side\n    oriented up, per mouse for correct and incorrect trials; differences and shuffles as in\n    fig10c-correct-more-investigation-transition-zone with its two readings of significance.\n    Whether \"investigation occupancy\" is normalized by total occupancy per bin (Methods) or is the\n    raw fraction of frames is open; both are run. Reproduced when, under one reading, a bin at the\n    midline or on the unchosen half is significant with correct higher and a lateral bin on the\n    chosen side (outer third) is significant with incorrect higher; partially reproduced when the\n    first holds only.\n  depends_on:\n  - fig9a-investigate-near-port\n- id: fig10hi-approach-and-index-lateral\n  statement: Approach occupancy is higher at and around the midline on incorrect trials and higher\n    near the chosen water port, and the investigation-approach index is elevated at the midline and\n    into the unchosen side on correct trials and on the chosen side on incorrect trials\n    (permutation test, p < 0.001).\n  source: Results, Investigation and approach occupancy maps suggest a serial-sniff comparison\n    strategy, paragraph 6; Figure 10H-I\n  quote: Approach occupancy showed a different pattern, with significantly higher approach at and\n    around the midline on incorrect trials, and a significant increase in approach occupancy closer\n    to the chosen water port ( Figure 10H ; permutation test, p<0.001). Consistent with these\n    observations, on correct trials I.A.I. showed significant elevation at the midline and into the\n    unchosen side of the arena, while increased I.A.I. of the chosen side was associated with\n    incorrect trials ( Figure 10I ; permutation test, p<0.001)\n  statistics:\n  - about: approach occupancy, correct against incorrect\n    test: permutation test, 1000 label shuffles within mice\n    p: 0.001\n    p_relation: \"<\"\n    n: 9 mice\n  - about: I.A.I., correct against incorrect\n    test: permutation test, 1000 label shuffles within mice\n    p: 0.001\n    p_relation: \"<\"\n    n: 9 mice\n  criterion: As in fig10g-investigate-across-midline, for approach occupancy and lateral I.A.I.\n    The sentence does not say on which trials approach is higher near the chosen port; it is read\n    as correct trials, the contrast to the incorrect-trial excess at the midline. Reproduced when,\n    under one reading of significance, approach is higher on incorrect trials in a bin at the\n    midline, higher on correct trials in a chosen-side outer bin, I.A.I. higher on correct trials\n    at the midline or unchosen half, and higher on incorrect trials in a chosen-side bin; partially\n    reproduced when two or three of these four hold.\n  depends_on:\n  - fig9a-investigate-near-port\n- id: fig10s1-stay-and-switch\n  statement: Both stay trials and switch trials show significantly more investigation at and on the\n    unchosen side of the midline on correct trials, so the advantage of sampling across the midline\n    is not an artifact of the task's turn asymmetry.\n  source: Results, Investigation and approach occupancy maps suggest a serial-sniff comparison\n    strategy, paragraph 8; Figure 10 supplement 1\n  quote: Although not identical, both stay and switch trials showed significantly increased\n    investigation at and on the unchosen side of the midline for correct trials ( Figure 10—figure\n    supplement 1 )\n  criterion: Trials split into stay (choice on the side of the first turn out of the initiation\n    port) and switch (the other side), as the legend defines them. The first turn is not defined\n    further; it is read as the side of the midline the nose is on when it first leaves (a) 2 cm\n    or (b) 5 cm from the initiation port. The analysis of fig10g-investigate-across-midline is run\n    on each group. Reproduced when, under one reading, both groups have a significant bin at the\n    midline or on the unchosen half with correct higher; partially reproduced when one does.\n  depends_on:\n  - fig10g-investigate-across-midline\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/findley-2021.yaml paper/10.7554-elife.58523.txt; grep -n " — \|rather" claims/findley-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import yaml;d=yaml.safe_load(open('claims/findley-2021.yaml'))['claims']
for k in ['quote','statistics','expected','criterion','depends_on']: print(k,sum(k in c for c in d))"
```

```
quote 41
statistics 17
expected 7
criterion 41
depends_on 24
```

**Agent**

I wrote `claims/findley-2021.yaml`. The quote checker passes: 41 claims, 41 quotes, 27 statistical values, 0 problems. Nothing is committed.

**Text read**
- The version of record from Europe PMC (PMC8169121, JATS). It has the main text, Materials and methods, and the legends of all figures, figure supplements and videos. eLife has no separate supplementary text.
- No PDF was supplied, so I never saw the figures. The AR-HMM equations are missing from the flattened text, but the prose around them describes the model.
- Nothing a claim needed was missing from the paper text.

**Code read**
- I read https://github.com/Smear-Lab/Olfactory_Search at commit a53d1c7. The paper archives revision fcb2c2a. The later commit only adds the AR-HMM code and thermistor protocols; the analysis scripts are the same.
- It holds the task control code with a data key, Python scripts for Figure 1E and Figure 2, and the AR-HMM fitting code.
- The Methods say the sniff, tracking, motif and occupancy analyses were done in MATLAB. None of that code is in the repository, so criteria for Figures 3 to 10 rest on the Methods and legends only.
- The Methods give a second address (SmearLab/Freely-moving-olfactory-search), which I did not read.

**Claims**
- 41 claims, all with quotes and criteria. 17 have statistics and 7 have expected values. 24 depend on other claims, mostly the AR-HMM fit and the two-cluster split.
- Where the code and the Methods disagree, the criteria follow the Methods and run the code's choice as a variant:
  - **Session exclusion:** the code excludes sessions on 100:0 performance and on high 0:0 performance (contamination). The Methods use 80:20 performance.
  - **Novel odor (vanillin):** the code compares all pinene sessions with all vanillin sessions. The legend compares the last pinene session with the first vanillin session.
  - **First 20 trials, 90:30 against 30:10:** the code uses a paired signed-rank test on running performance. The text says rank-sum.
  - **AR-HMM:** the cross-validation script fits with EM in the ssm package. The Methods say Gibbs sampling, not EM. The code's default of 400 samples keeping half differs from the Methods' 300 iterations keeping 100.

**Details the paper leaves open, with the readings named**
- **Sniff detection:** whether inhalation onset is a peak or a trough of the thermistor signal (main reading: a peak). Also whether the 5th/95th percentile sniff exclusion is per session, per mouse or over all sniffs.
- **Which data each test uses:**
  - For the Figure 2 rank-sum tests with two groups, pooled trials or per-mouse values.
  - For the binomial tests, whether they are one- or two-sided and whether trials are pooled across mice.
  - Whether the first 20 trials are counted per condition or per session.
- **Learning counts:** whether "within four sessions" and "over the next seven sessions" mean any session in the window or the last one.
- **AR-HMM:** the held-out split (20% at random, or five folds). The two excluded mice and the coordinate preprocessing are also unstated.
- **Clustering the transition matrix:** Ward hierarchical clustering or k-means with k = 2, each on log probabilities and on probabilities.
- **Shuffle tests:**
  - For Figures 5 and 7F, what is shuffled and which statistic is compared: modulation depth or the value at inhalation onset; state labels or sniff-to-kinematics pairing.
  - For Figure 10, how bins are called significant: the 0.5 to 99.5 percentile of the shuffles, or their full range.
- **Figure 8:** the window of the time histogram (±200 ms, variant ±500 ms).
- **Figure 10:**
  - Whether occupancy is normalized per bin or taken raw.
  - On which trials approach is higher near the chosen port (read as correct trials).
  - How the "first turn" is defined for stay and switch trials (2 cm or 5 cm from the port).
- **Vague words the paper gives no number for:** "common" switches back to investigation, "fast sniffing", head turns, and the gradient magnitude in the odor maps. Each criterion names the measure fixed here.
- **Standard choices that should not change outcomes:** smoothing widths, phase bins and the coherence estimator.

**Gaps that limit testing**
- Some claims use the thermistor-against-pressure recordings, the video calibration or the odor (PID) maps. The dandiset's description lists only tracking, sniff and trial statistics, so those claims may not be testable. Their criteria say so, and the author is to check.
- The Results give 25 mice for the first-session binomial test, but the Figure 2B legend gives n = 26. Both counts are shown in that claim.

## End of run

26 turns, 5 minutes, $2.50 at API prices, result: success.
