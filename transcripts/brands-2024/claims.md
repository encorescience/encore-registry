# brands-2024 · claims · run 52590687172

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Grep**

```json
{
 "pattern": "^#+ ",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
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
[... 1 more lines not kept]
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
ls -la paper claims tools; wc paper/*.txt; head -c 3000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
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
ls -la paper; wc paper/*.txt; ls claims/brands* ; grep -ln "ds004194" -r claims entries registry 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1012161.txt",
 "limit": 215,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1012161.txt",
 "offset": 216,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Full text, Methods and supplement are present. Next, the code and the supplement tables.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone --depth 1 https://github.com/ABra1993/tAdaptation_ECoG.git 2>&1 | tail -3; cd tAdaptation_ECoG && git log -1 --format='%H %ci'; git ls-files | head -150; wc -l *.py; cat README.md
```

**Agent calls Bash**

```bash
cd paper; for i in 12 13 14 15 18; do echo "== $i"; pdftotext -layout *s0$i.pdf - | head -80; done; for i in 01 02 03 04 05 06 07 08 09 10 11 16; do echo "== $i"; pdftotext -layout *s0$i.pdf - | head -12; done; python3 -I -c "
import zipfile,re,sys,glob
z=zipfile.ZipFile(glob.glob('*s017.docx')[0]);print(re.sub(r'<[^>]+>',' ',z.read('word/document.xml').decode())[:3000])"
```

```
Cloning into 'tAdaptation_ECoG'...
09cd778fac545d406cba39ba408f0f00fbe39975 2024-07-16 15:53:47 +0200
.gitignore
README.md
READMEDATA.md
analysis_baselineCorrection.py
analysis_selectElectrodes.py
analysis_selectEpochs.py
data_m_to_txt.m
environment.yml
mkFigure/Fig2_caudal_0-5.png
mkFigure/Fig2_caudal_0-75.png
mkFigure/Fig2_caudal_1-0.png
mkFigure/Fig2_lat_0-5.png
mkFigure/Fig2_lat_0-75.png
mkFigure/Fig2_lat_1-0.png
mkFigure/Fig2_ven_0-5.png
mkFigure/Fig2_ven_0-75.png
mkFigure/Fig2_ven_1-0.png
mkFigure/Fig3.png
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,200p tools/claims_check.py; ls docs papers | head -40; ls papers/datasets/brands* && cat papers/datasets/brands*
```

```
== 12
/bin/bash: line 1: pdftotext: command not found
== 13
/bin/bash: line 1: pdftotext: command not found
== 14
/bin/bash: line 1: pdftotext: command not found
== 15
/bin/bash: line 1: pdftotext: command not found
== 18
/bin/bash: line 1: pdftotext: command not found
== 01
/bin/bash: line 1: pdftotext: command not found
== 02
/bin/bash: line 1: pdftotext: command not found
== 03
/bin/bash: line 1: pdftotext: command not found
== 04
/bin/bash: line 1: pdftotext: command not found
== 05
/bin/bash: line 1: pdftotext: command not found
[... 16 more lines not kept]
```

```
Exit code 2
sed: can't read tools/claims_check.py: No such file or directory
ls: cannot access 'docs': No such file or directory
ls: cannot access 'papers': No such file or directory
ls: cannot access 'papers/datasets/brands*': No such file or directory
```

**Agent calls Bash**

```bash
cd  sed -n 1,200p tools/claims_check.py; cat papers/datasets/brands*; python3 -c "import fitz" ; python3 -c "import pypdf"; python3 -c "import pdfplumber"; cat $TMPDIR/code/tAdaptation_ECoG/READMEDATA.md | head -80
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

[... 159 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tAdaptation_ECoG; cat analysis_selectEpochs.py analysis_baselineCorrection.py analysis_selectElectrodes.py; cat variables/time*pulse.txt variables/time_window.txt variables/cond_temp.txt; head -3 variables/t.txt; wc -l variables/t.txt
```

```
# import required packages
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


"""
Author: A. Brands

Description: excludes epochs based on maximal response

"""

# define root directory
file = open('setDir.txt')
dir = file.readline()

# threshold for epoch selection (n x standard deviation)
n_std = 2

[... 481 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tAdaptation_ECoG; cat utils.py
```

```
import numpy as np
from scipy.signal import savgol_filter
import scipy.stats as st
import math
import numpy as np
import pandas as pd


def import_info(subject, dir):
    """ Returns experimental info of the subject.

    params
    -----------------------
    subject : string
        indicates subject
    dir : string
        indicates root directory

    returns
    -----------------------
[... 735 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tAdaptation_ECoG; sed -n 1,520p mkFigure4.py
```

```
# required packages
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statistics
from sklearn.utils import resample
from scipy.ndimage import gaussian_filter1d
import seaborn as sns
import math

# import functions and scripts
from utils import generate_stimulus_timecourse, import_info, import_epochs, select_events, select_events_durationTrials, d_prime_perImgCat
from modelling_utils_paramInit import paramInit
# from models.Models_csDN import Models_csDN
# from models.Models_DN import Models_DN
from modelling_utils_fitObjective import objective, model

"""

Author: A. Brands
[... 501 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tAdaptation_ECoG; sed -n 520,768p mkFigure4.py
```

```
# add legend and xticks
ax['broadband'].legend(bbox_to_anchor=(0,1.02,1,0.2), loc="lower left", borderaxespad=0, ncol=4, frameon=False, fontsize=fontsize_legend)

# adjust axes
ax['broadband'].spines['top'].set_visible(False)
ax['broadband'].spines['right'].set_visible(False)
ax['broadband'].tick_params(axis='x', labelsize=fontsize_label,  labelrotation=45)
ax['broadband'].tick_params(axis='both', which='major',          labelsize=fontsize_tick)
ax['broadband'].set_yticks([0, 0.5, 1])
ax['broadband'].axhline(0, color='grey', lw=0.5, alpha=0.5)
ax['broadband'].set_xticks(xtick_idx)
ax['broadband'].set_xticklabels([])
# ax['broadband'].set_ylabel('Neural data', fontsize=fontsize_label)

ax['broadband_model'].spines['top'].set_visible(False)
ax['broadband_model'].spines['right'].set_visible(False)
ax['broadband_model'].tick_params(axis='both', which='major', labelsize=fontsize_tick)
# ax['broadband_model'].tick_params(axis='x', labelsize=fontsize_label, labelrotation=45)
ax['broadband_model'].set_xlabel('Time (ms)', fontsize=fontsize_label)
ax['broadband_model'].set_yticks([0, 0.5, 1])
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tAdaptation_ECoG; sed -n 20,60p mkFigure5_6.py; echo ------; sed -n 130,560p mkFigure5_6.py
```

```
Author: A. Brands

"""

############################################################################################## ADAPT CODE HERES
##############################################################################################################
##############################################################################################################
##############################################################################################################

# define root directory
file = open('setDir.txt')
dir = file.readline().strip('\n')
print(dir)

# specifiy the trial types
img_type = 'all'
img_type = 'preferred'
img_type = 'nonpreferred'

##############################################################################################################
[... 454 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tAdaptation_ECoG; grep -n -i "sign\|alpha_level\|0.05\|0.025\|bonf" mkFigure5_6.py mkFigure7.py mkFigure8.py mkFigure3.py mkSuppFigure1.py | head -120; sed -n 830,992p mkFigure5_6.py
```

```
mkFigure5_6.py:44:# assign condition
mkFigure5_6.py:96:electrodes_visuallyResponsive = pd.read_csv(dir+'data_subjects/electrodes_visuallyResponsive_manuallyAssigned.txt', header=0, index_col=0, delimiter=' ')
mkFigure5_6.py:859:            print('V1-3 vs. VOTC: ', p, ' SIGNIFICANT')
mkFigure5_6.py:870:            print('V1-3 vs. LOTC: ', p, ' SIGNIFICANT')
mkFigure5_6.py:881:            print('VOTC vs. LOTC: ', p, ' SIGNIFICANT')
mkFigure5_6.py:895:            print('V1-3 vs. VOTC: ', p, ' SIGNIFICANT')
mkFigure5_6.py:906:            print('V1-3 vs. LOTC: ', p, ' SIGNIFICANT')
mkFigure5_6.py:917:            print('VOTC vs. LOTC: ', p, ' SIGNIFICANT')
mkFigure5_6.py:933:            print('V1-3 vs. VOTC: ', p, ' SIGNIFICANT')
mkFigure5_6.py:944:            print('V1-3 vs. LOTC: ', p, ' SIGNIFICANT')
mkFigure5_6.py:955:            print('VOTC vs. LOTC: ', p, ' SIGNIFICANT')
mkFigure5_6.py:969:            print('V1-3 vs. VOTC: ', p, ' SIGNIFICANT')
mkFigure5_6.py:980:            print('V1-3 vs. LOTC: ', p, ' SIGNIFICANT')
mkFigure5_6.py:991:            print('VOTC vs. LOTC: ', p, ' SIGNIFICANT')
mkFigure7.py:78:electrodes_visuallyResponsive = pd.read_csv(dir+'data_subjects/electrodes_visuallyResponsive_manuallyAssigned.txt', header=0, index_col=0, delimiter=' ')
mkFigure3.py:47:electrodes_visuallyResponsive = pd.read_csv(dir+'data_subjects/electrodes_visuallyResponsive_manuallyAssigned.txt', header=0, index_col=0, delimiter=' ')
mkSuppFigure1.py:48:electrodes_visuallyResponsive = pd.read_csv(dir+'data_subjects/electrodes_visuallyResponsive_manuallyAssigned.txt', header=0, index_col=0, delimiter=' ')
mkSuppFigure1.py:218:    ax[i].set_ylim(-0.05, 0.7)
mkSuppFigure1.py:236:alpha   = 0.05
mkSuppFigure1.py:248:#     print('TTC17 vs. TTC19: ', p, ' SIGNIFICANT')
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tAdaptation_ECoG; cat modelling_modelFit.py modelling_computeData.py modelling_utils_paramInit.py modelling_utils_fitObjective.py models/Models_DN.py
```

```
<persisted-output>
Output too large (38.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/57cbac1a-7a66-400a-8089-55d036d654e3/tool-results/bbywfbnep.txt

Preview (first 2KB):
# required packages
import numpy as np
import time
import matplotlib.pyplot as plt
import multiprocessing
import pandas as pd
import sys
import random
import scipy.optimize as optimize

from modelling_utils_paramInit import paramInit
from utils import generate_stimulus_timecourse, r_squared
from modelling_utils_fitObjective import objective, model

"""
Author: A. Brands
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tAdaptation_ECoG; sed -n 30,480p mkFigure8.py
```

```
file = open('setDir.txt')
dir = file.readline().strip('\n')
print(dir)

# import info responsive electrodes showing category-selectivity
threshold_d_prime = 0.5
threshold_d_prime = 0.75
threshold_d_prime = 1.0

##############################################################################################################
##############################################################################################################
##############################################################################################################
##############################################################################################################

# import timepoints of on- and offset of stimulus for one and twopulse trials
t                         = np.loadtxt(dir+'variables/t.txt', dtype=float)
timepoints_onepulse       = np.loadtxt(dir+'variables/timepoints_onepulse.txt', dtype=int)
timepoints_twopulse       = np.loadtxt(dir+'variables/timepoints_twopulse.txt', dtype=int)
time_window               = np.loadtxt(dir+'variables/time_window.txt', dtype=int)
tempCond                  = np.loadtxt(dir+'variables/cond_temp.txt', dtype=float)
[... 432 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tAdaptation_ECoG; sed -n 30,186p mkFigure3.py; echo =======7; sed -n 60,330p mkFigure7.py
```

```
##############################################################################################################

# visual areas (labels)
VA = ['V1-V3', 'VOTC', 'LOTC']

# determine confidence interval for plotting
CI                  = 68
CI_low              = 50 - (0.5*CI)
CI_high             = 50 + (0.5*CI)
B_repetitions       = 1000

# import image classes
stim_cat = np.loadtxt(dir+'variables/cond_stim.txt', dtype=str)

sf_labels = ['sf_bodies', 'sf_buildings', 'sf_faces', 'sf_objects', 'sf_scenes', 'sf_scrambled']

# electrode coordinates
electrodes_visuallyResponsive = pd.read_csv(dir+'data_subjects/electrodes_visuallyResponsive_manuallyAssigned.txt', header=0, index_col=0, delimiter=' ')
n_electrodes = len(electrodes_visuallyResponsive)

[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tAdaptation_ECoG; sed -n 55,291p modelling_modelFit.py; cat modelling_computeData.py
```

```
r2_per_fold = ['r2_1', 'r2_2', 'r2_3', 'r2_4', 'r2_5', 'r2_6', 'r2_7', 'r2_8', 'r2_9', 'r2_10', 'r2_11', 'r2_12']
r2_per_test = ['r2_1', 'r2_2', 'r2_3', 'r2_4', 'r2_5', 'r2_6']

# model hyperparameters
max_nfev        = 500
sample_rate     = 512
nFolds          = 12

# set model parameters
model_type = 'DN'
# model_type = 'TTC17'
# model_type = 'TTC19'
if model_type not in ['DN', 'TTC17', 'TTC19']:
    sys.exit('\n Model does not exist, choose one of the following ["DN", "TTC17", "TTC19"] \n')

# scaling
# scaling = 'none'
# scaling = 'S'
scaling = 'P'

[... 328 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tAdaptation_ECoG; cat modelling_utils_paramInit.py; sed -n 1,255p modelling_utils_fitObjective.py
```

```
def paramInit(model_type, scaling):
    """ Initiate parameters as well as defines the initial values and lower/upper bounds.

    params
    -----------------------
    model : string
        model that will be used for fitting (e.g. CbDN, Zhou, Groen or Brands)

    returns
    -----------------------
    params_names: string
        array containing the names of the free model parameters
    x0 : float
        array containing the initial values of the model parameters
    lb: float
        array containing the lower bound values of the model parameters
    ub : float
        array containing the upper bound values of the model parameters

    """
[... 414 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tAdaptation_ECoG; cat models/Models_DN.py; sed -n 660,778p mkFigure8.py; sed -n 225,333p mkSuppFigure1.py; sed -n 90,215p mkSuppFigure1.py
```

```
import numpy as np
import math

class Models_DN:
    """ Simulation of several temporal models to predict a neuronal response given a stimulus
    time series as input.

    This class contains the following modeling components:
    lin : convolves input with an Impulse Response Function (IRF)
    rectf : full-wave rectification
    exp : exponentiation

    Options for divise normalization (i.e. computation for the value of the denominator):
    norm : normalization of the input with a semi-saturation constant
    delay: delayed normalization of the input with a semi-saturation constant

    params
    -----------------------
    stim : array dim(T)
        stimulus time course
[... 669 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s012.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/tAdaptation_ECoG/mkFigure; file Fig3.png Fig4_*.png Fig5_6_*.png Fig7.png Fig8_*.png Fig9*.png SuppFig*.png; which mutool pdftoppm gs convert qpdf; python3 -c "import numpy,PIL; print('ok')"; pip list 2>/dev/null | head -40
```

```
Fig3.png:                PNG image data, 700 x 500, 8-bit/color RGBA, non-interlaced
Fig4_all.png:            PNG image data, 5400 x 3000, 8-bit/color RGBA, non-interlaced
Fig4_nonpreferred.png:   PNG image data, 5400 x 3000, 8-bit/color RGBA, non-interlaced
Fig4_preferred.png:      PNG image data, 5400 x 3000, 8-bit/color RGBA, non-interlaced
Fig5_6_all.png:          PNG image data, 4474 x 5912, 8-bit/color RGBA, non-interlaced
Fig5_6_nonpreferred.png: PNG image data, 4474 x 5912, 8-bit/color RGBA, non-interlaced
Fig5_6_preferred.png:    PNG image data, 4474 x 5912, 8-bit/color RGBA, non-interlaced
Fig7.png:                PNG image data, 4533 x 2657, 8-bit/color RGBA, non-interlaced
Fig8_0-5.png:            PNG image data, 4474 x 4452, 8-bit/color RGBA, non-interlaced
Fig8_0-5_P.png:          PNG image data, 4474 x 4452, 8-bit/color RGBA, non-interlaced
Fig8_0-75.png:           PNG image data, 4474 x 4452, 8-bit/color RGBA, non-interlaced
Fig8_0-75_P.png:         PNG image data, 4474 x 4452, 8-bit/color RGBA, non-interlaced
Fig8_1-0.png:            PNG image data, 4474 x 4452, 8-bit/color RGBA, non-interlaced
Fig8_1-0_P.png:          PNG image data, 4474 x 4452, 8-bit/color RGBA, non-interlaced
Fig9.png:                PNG image data, 4770 x 867, 8-bit/color RGBA, non-interlaced
Fig9_P.png:              PNG image data, 4770 x 867, 8-bit/color RGBA, non-interlaced
SuppFig1.png:            PNG image data, 1200 x 600, 8-bit/color RGBA, non-interlaced
SuppFig2.png:            PNG image data, 6600 x 900, 8-bit/color RGBA, non-interlaced
SuppFig3.png:            PNG image data, 6600 x 900, 8-bit/color RGBA, non-interlaced
SuppFig4.png:            PNG image data, 1600 x 500, 8-bit/color RGBA, non-interlaced
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/figs; cd $TMPDIR/figs; for i in 3 4 5 6 7 8 9; do curl -sSL -m 60 -o g$i.png "https://journals.plos.org/ploscompbiol/article/figure/image?size=large&id=10.1371/journal.pcbi.1012161.g00$i"; done; file *; pwd
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s014.pdf"
}
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s015.pdf"
}
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s001.pdf"
}
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s002.pdf"
}
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s004.pdf"
}
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s005.pdf"
}
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s007.pdf"
}
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s008.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the main figures.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g3.png"
}
```

Result: no output.

## Prompt

[Image: original 4000x2361, displayed at 2000x1181. Multiply coordinates by 2.00 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g4.png"
}
```

Result: no output.

**Message**

[Image: original 4000x2380, displayed at 2000x1190. Multiply coordinates by 2.00 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g6.png"
}
```

Result: no output.

**Message**

[Image: original 4000x2840, displayed at 2000x1420. Multiply coordinates by 2.00 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g7.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g8.png"
}
```

Result: no output.

**Message**

[Image: original 4000x2377, displayed at 2000x1189. Multiply coordinates by 2.00 to map to original image.]

Result: no output.

**Message**

[Image: original 4000x3768, displayed at 1988x1873. Multiply coordinates by 2.01 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g9.png"
}
```

Result: no output.

**Message**

[Image: original 4000x987, displayed at 2000x494. Multiply coordinates by 2.00 to map to original image.]

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; for f in alasfour-2024 anderson-2025; do sed -n 1,140p claims/$f.yaml; done
```

```
<persisted-output>
Output too large (32.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/57cbac1a-7a66-400a-8089-55d036d654e3/tool-results/bj3ph4ds9.txt

Preview (first 2KB):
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
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/claims.schema.json'))
p=s['properties']['claims']['items']['properties']
print(json.dumps(p,indent=0)[:9000]); print(list(s['properties'])); print(s.get('$defs'))
E
sed -n 1,130p claims/anderson-2025.yaml
```

```
{
"id": {
"description": "Stable within the file, e.g. fig2b.",
"type": "string",
"pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"
},
"statement": {
"description": "The finding in one or two sentences, in words. Not a copy of the figure.",
"type": "string",
"minLength": 1
},
"source": {
"description": "Where the paper shows it, precise enough to find without searching: a figure panel, e.g. 'Figure 2B', or a section and paragraph, e.g. 'Results, Place fields, paragraph 3'.",
"type": "string"
},
"kind": {
"description": "A finding the paper reports (`finding`, the default), or a check the registry adds that the dataset is the data the paper's outside material describes (`link`: the paper's tables, source data, code or deposits). Links are not findings of the paper and are counted apart from them.",
"enum": [
"finding",
"link"
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tAdaptation_ECoG/mkFigure; cat > $TMPDIR/svg.py <<'E'
import re,sys
from xml.etree import ElementTree as ET
N='{http://www.w3.org/2000/svg}';X='{http://www.w3.org/1999/xlink}href'
for f in sys.argv[1:]:
    print('=====',f)
    r=ET.parse(f).getroot()
    raw=open(f).read()
    for ax in r.iter(N+'g'):
        if not re.match(r'axes_\d+$',ax.get('id','')): continue
        ticks=[]
        for g in ax.iter(N+'g'):
            if re.match(r'ytick_\d+$',g.get('id','')):
                u=[e for e in g.iter(N+'use')]
                y=next((float(e.get('y')) for e in u if e.get('y')),None)
                i=raw.find('id="%s"'%g.get('id')); m=re.search(r'<!-- (.*?) -->',raw[i:i+3000])
                ticks.append((y,m.group(1) if m else None))
        t=[(a,float(b.replace('−','-').replace('$','').replace('\\mathdefault{','').replace('}',''))) for a,b in ticks if a and b]
        if len(t)<2: print(ax.get('id'),'noticks',ticks[:3]); continue
        (y0,v0),(y1,v1)=t[0],t[-1]
        val=lambda y: v0+(y-y0)*(v1-v0)/(y1-y0)
        pts=[]
        for g in ax.iter(N+'g'):
            if g.get('id','').startswith('PathCollection'):
                for e in g.iter(N+'use'): pts.append((round(float(e.get('x')),1),round(val(float(e.get('y'))),4)))
        if pts: print(ax.get('id'),pts)
E
python3 -I $TMPDIR/svg.py Fig4_all.svg Fig5_6_all.svg Fig5_6_preferred.svg Fig5_6_nonpreferred.svg Fig7.svg Fig8_0-5.svg Fig8_0-5_P.svg Fig8_0-75.svg Fig8_1-0.svg
```

```
===== Fig4_all.svg
axes_3 [(214.4, 0.1055), (319.2, 0.1309), (424.0, 0.168)]
axes_4 [(602.9, 0.0684), (622.7, 0.0898), (642.6, 0.127), (702.3, 0.0703), (722.1, 0.0918), (742.0, 0.1426), (801.6, 0.0801), (821.5, 0.0918), (841.4, 0.1777), (901.0, 0.1055), (920.9, 0.127), (940.8, 0.2227), (1000.4, 0.0898), (1020.3, 0.2422), (1040.2, 0.3398), (1099.8, 0.0996), (1119.7, 0.3242), (1139.6, 0.3242)]
===== Fig5_6_all.svg
axes_6 noticks [(536.420134, None), (481.674374, None), (426.928613, None)]
axes_7 noticks [(536.420134, None), (481.674374, None), (426.928613, None)]
axes_8 noticks [(536.420134, None), (481.674374, None), (426.928613, None)]
axes_9 [(82.7, 39.7631), (83.4, 39.4473), (84.2, 33.3553), (94.3, 47.199), (95.8, 36.0165), (97.2, 33.7193), (117.6, 66.3979), (120.5, 51.4607), (123.4, 46.6072), (164.0, 63.3283), (169.9, 46.9274), (175.7, 46.6861), (257.0, 74.2603), (268.6, 65.3206), (280.2, 58.5663), (442.9, 88.1711), (466.1, 71.0778), (489.4, 72.5319), (100.4, 108.9858), (255.2, 108.9858), (405.3, 108.9858)]
axes_10 [(639.8, 47.33), (640.5, 47.8125), (641.2, 45.7254), (651.4, 50.1178), (652.8, 49.6817), (654.3, 47.3925), (674.6, 54.6546), (677.5, 52.0261), (680.4, 49.4481), (721.1, 63.9834), (726.9, 57.7159), (732.7, 54.5104), (814.1, 78.2898), (825.7, 68.2193), (837.3, 63.6603), (1000.0, 93.4963), (1023.2, 82.0469), (1046.4, 76.9559), (657.4, 108.9858), (812.3, 108.9858), (962.4, 108.9858)]
axes_11 [(124.4, 63.1866), (248.3, 51.7084), (372.3, 48.5777)]
axes_12 [(732.1, 94.4341), (856.0, 75.3242), (980.0, 75.0031)]
===== Fig5_6_preferred.svg
axes_6 noticks [(536.420134, None), (481.674374, None), (426.928613, None)]
axes_7 noticks [(536.420134, None), (481.674374, None), (426.928613, None)]
axes_8 noticks [(536.420134, None), (481.674374, None), (426.928613, None)]
axes_9 [(82.7, 26.7268), (83.4, 27.477), (84.2, 32.5663), (94.3, 51.4642), (95.8, 35.526), (97.2, 20.4191), (117.6, 71.9527), (120.5, 43.387), (123.4, 48.732), (164.0, 66.3297), (169.9, 40.3606), (175.7
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tAdaptation_ECoG; sed -n 90,287p mkFigure9.py | head -170; sed -n 330,420p mkFigure7.py; cat models/Models_TTC19.py | sed -n 60,330p; cat variables/cond_stim.txt
```

```
ax['broadband_cat_sel_npref_repeat']        = fig.add_subplot(gs[0:4, 11:15])

ax_broadband = [ax['broadband_cat_sel_repeat']]
ax_broadband_cat_sel_repeat = [ax['broadband_cat_sel_pref_repeat'], ax['broadband_cat_sel_npref_repeat']]

# seperate axes
sns.despine(offset=10)

# fontsizes
fontsize_tick                       = 20
fontsize_legend                     = 20
fontsize_label                      = 20
fontsize_title                      = 22

for i in range(len(ax_broadband)):
    ax_broadband[i].tick_params(axis='both', which='major', labelsize=fontsize_tick)
    ax_broadband[i].spines['top'].set_visible(False)
    ax_broadband[i].spines['right'].set_visible(False)
    ax_broadband[i].axhline(0, color='grey', lw=0.5, alpha=0.5)
    # ax_broadband[i].set_ylabel('Change in power\n(x-fold)')
[... 514 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; git clone -q --depth 1 https://github.com/WinawerLab/ECoG_utils.git; cd ECoG_utils; git log -1 --format='%H %ci'; git ls-files | grep -i "broadband\|rereference\|epoch\|MatchElec" ; for f in $(git ls-files | grep -i "bidsEcogBroadband.m\|extractBroadband.m\|bidsEcogRereference.m\|ecog_makeEpochs"); do echo "#### $f"; cat $f; done; echo; cat ../tAdaptation_ECoG/data_m_to_txt.m
```

```
1dd4ea481ff56f1f77db75aa886017ea30eaf940 2025-10-16 14:24:47 -0400
functions/BIDS/bidsEcogBroadband.m
functions/BIDS/bidsEcogMatchElectrodesToAtlas.m
functions/BIDS/bidsEcogRereference.m
functions/preprocessing/ecog_averageEpochs.m
functions/preprocessing/ecog_basedetrendEpochs.m
functions/preprocessing/ecog_extractBroadband.m
functions/preprocessing/ecog_makeEpochs.m
functions/preprocessing/ecog_normalizeEpochs.m
functions/preprocessing/ecog_selectEpochs.m
functions/preprocessing/ecog_selectEpochsStat.m
#### functions/BIDS/bidsEcogBroadband.m
function bidsEcogBroadband(projectDir, subject, sessions, tasks, runnums, ...
    bands, method, inputFolder, outputFolder, description, savePlot)
% Computes a time-varying broadband measure on for bids-formatted ECoG
% data, and writes out the broadband time course data of equal length to
% the input data to an output folder in the bids derivatives folder.
%
% bidsEcogBroadband(projectDir, subject, [sessions], [tasks], [runnums], ...
%    [bands], [method], [inputFolder], [outputFolder], [description], [savePlot])
[... 679 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sSL -m 60 -o x.xml "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11166327/fullTextXML"; python3 -I - <<'E'
import re
s=open('x.xml').read()
i=s.find('disp-formula id'); print(s[i:i+2500])
j=s.lower().find('data availability'); print(re.sub(r'<[^>]+>',' ',s[j-200:j+1200]))
i=s.find('z-score'); i=s.find('metrics computed onto the duration'); print(re.sub(r'<[^>]+>',' ',s[i:i+1500]))
E
curl -sS -m 60 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds004194\"){id latestSnapshot{tag description{Name DatasetDOI} readme}}}"}' | python3 -c "
import json,sys; d=json.load(sys.stdin)['data']['dataset']['latestSnapshot']; print(d['tag'],d['description']); print(d['readme'][:5000])"
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s013.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/tAdaptation_ECoG; grep -n "^models\|^scaling\|models_labels" mkSuppFigure1.py; sed -n 1,60p models/Models_TTC17.py | head -5; grep -n "def \|irf\|\*\*2" models/Models_TTC17.py | head -40; tail -25 mkFigure9.py
```

```
64:models              = ['DN', 'TTC19', 'TTC17']
65:models_labels       = ['DN', 'A+S model (Stigliani2019)', 'L+Q (Stigliani2017)']
66:scaling             = ['none', 'S']
67:scaling_lbl         = ['omitted', 'included']
190:            label=models_labels[0])
192:            label=models_labels[1])
194:            label = models_labels[2])
import numpy as np
import math

class Models_TTC17:
    """ Simulation of several temporal models to predict a neuronal response given a stimulus
41:    def __init__(self, stim, sample_rate, shift, scale, weight, sf_bodies=None, sf_buildings=None, sf_faces=None, sf_objects=None, sf_scenes=None, sf_scrambled=None):
69:        self.irf_transient  = self.IRF(tau, k, n1, n2, gain, trans)
74:        self.irf_sustained = self.IRF(tau, k, n1, n2, gain, trans)
76:    def scaling_stimulus(self, input, trial, cond, cat, root):
136:    def response_shift(self, input):
158:    def sustained(self, input):
159:        """ Convolves input with the Impulse Resone Function (irf)
174:        rsp_sustained = np.convolve(input, self.irf_sustained, 'full')
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/brands-2024.yaml <<'E'
# Claims for Brands et al. (2024), "Temporal dynamics of short-term neural adaptation across human
# visual cortex", PLOS Computational Biology, doi:10.1371/journal.pcbi.1012161, tested on
# OPENNEURO:ds004194.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record, paper/10.1371-journal.pcbi.1012161.txt (PubMed Central
# PMC11166327, JATS flattened), with main text, Methods and all supplement legends. Of the supplement
# PDFs, S1, S2, S4, S5, S7 and S8 Figs and S1 to S4 Tables were opened; S3, S6, S9, S10 and S11 Figs
# were read from their legends only, and the last two supplement files hold review correspondence and are not used.
# Figures 3, 4, 6, 7, 8 and 9 were opened at the publisher. Equation 1 and the Data
# Availability statement were read in the JATS XML (Europe PMC). The text prints no value of any
# summary metric and no exact p-value. Values quoted below "from the figure" were read by eye and are
# context for the reader, not targets, except where a claim lists them under expected.
#
# Seen of the dataset: its title and its archive description (README, first part), which says that sub-p11 to
# sub-p14 saw the color images and that processed data and model fits of this paper are among its
# derivatives. No file listing, file or data was opened.
#
# Data the paper used. Intracranial EEG of four epilepsy patients, sub-p11 to sub-p14 (S1 Table: ages
# 19, 42, 22, 32; F, M, F, F; 6, 4, 4, 2 runs; 864, 576, 576, 288 trials; 252, 76, 116, 94 electrodes in
# S3 Table), with grid, strip and depth electrodes, and a high-density grid in p11. 512 Hz. Color
# images of six categories (bodies, buildings, faces, objects, scenes, scrambled). Per run 72 duration
# trials (one image for 17, 33, 67, 134, 267 or 533 ms) and 72 repetition trials (the same image twice,
# 134 ms each, ISI 17, 33, 67, 134, 267 or 533 ms). In the code these are the runs named
# "sixcatloctemporal", trial names ONEPULSE-1 to 6 and TWOPULSE-1 to 6. Three patients (p12 to p14)
# also saw pairs of different images ("sixcatlocisidiff", "sixcatlocdiffisi"), which the paper does
# not analyze.
#
# Code read. github.com/ABra1993/tAdaptation_ECoG at commit 09cd778fac545d406cba39ba408f0f00fbe39975
# (cited as "code"): analysis_*.py, utils.py, modelling_*.py, models/, mkFigure3 to 9, mkSuppFigure1.
# The script named for S1B and S1C Fig, mkSuppFigure4.py, is not in it. github.com/WinawerLab/ECoG_utils
# at commit 1dd4ea481ff56f1f77db75aa886017ea30eaf940 (cited as "ECoG_utils"): bidsEcogRereference.m,
# bidsEcogBroadband.m, ecog_extractBroadband.m, ecog_makeEpochs.m.
#
# SHARED METHODS, cited in the criteria by letter. Where Methods and code disagree the Methods are the
# main result and the code is a variant.
#
# (B) Broadband. Methods, Data preprocessing. Bad electrodes left out (visual inspection or clinician),
#   common average reference per electrode group, Butterworth band-pass in 10 Hz bands within 50 to
#   200 Hz without the bands at 60, 120 and 180 Hz, power of the analytic signal, geometric mean over
#   bands. The Methods say "square of the squared magnitude"; ecog_extractBroadband.m takes the squared
#   magnitude, and that is followed. bidsEcogRereference.m regresses the average out of each channel.
#   Which bands remain is open. Readings: (a) every band that touches 60, 120 or 180 Hz is dropped,
#   leaving 70-110, 130-170 and 190-200 Hz, the list in Example 2 of bidsEcogBroadband.m; (b) the same
#   from 80 Hz up, as the figure legends say 80-200 Hz. Broadband already computed by the authors, if
#   the dataset has it, is this step's own output and may be used in its place.
#
# (E) Epochs. The code's epochs run from -0.2 to 1.4 s around the first onset (819 samples, onset at
#   sample index 102, second onsets at 178, 186, 204, 238, 306, 442). Per electrode, trials whose maximum exceeds
#   the mean of all trial maxima by more than 2 SD are dropped (Methods; "mean plus" from the code).
#   Per run, percent signal change against the mean of the prestimulus baseline over all epochs,
#   subtract and divide. Baseline is 100 to 0 ms before onset (Methods); the code uses 200 to 0 ms (variant).
#
# (V) Visually responsive electrodes. Methods, Data selection, on duration trials. Included when the mean
#   response has an onset and the z-score (mean over SD) exceeds 0.2. Onset is the first of the 150 samples
#   after stimulus onset at which the z-scored mean response passes the threshold for at least 60
#   samples. Two details conflict or are unclear.
#   Threshold, 0.85 SD in the Methods; the code uses the normal quantile of 0.85 (1.036 SD) after a
#   Savitzky-Golay filter (101 samples, order 3), a variant.
#   z-score, "computed across time samples" in the Methods. Readings: (a) mean over SD across the time
#   samples of the mean response; (b) the code's, at each sample mean over SD across trials, averaged
#   from onset to the end of the longest stimulus (samples 102 to 374).
#   Groups, by either atlas (Benson, Wang maximum probability), tested in this order: V1-V3 (V1, V2, V3);
#   VOTC (hV4, VO1, VO2); LOTC (all other atlas areas but SPL1 and FEF; the code lists only V3a, V3b,
#   LO1, LO2, TO1, TO2). Six responsive electrodes with no atlas label were assigned by hand (S3 Table:
#   2 in p12, 3 in p13, 1 in p14). The paper does not name them. Readings: (a) the authors' own electrode
#   list, if the dataset holds it; (b) atlas-labelled electrodes only (73). Figure file names in the
#   code (mkFigure/V1-V3) name the 17 V1-V3 electrodes: p13 LO01-03; p14 DLIL01-06, DLSL03-06, LO01-03, LT01.
#   The Figure 2C legend gives V1-V3 15 and VOTC 17. Every other legend, the Data summary and the sums
#   of S3 Table give 17 and 15, which are used.
#
# (C) Category-selective electrodes. Equation 1, d' = (mean cat - mean other) / (sqrt(SD cat^2 + SD
#   other^2) / 2), on duration trials, for the five categories other than scrambled; included when an
#   onset (V) is present in the response averaged over all categories and the largest d' passes 0.5,
#   0.75 or 1. The Methods take means and SDs "over time". Readings: (a) over the time samples of the
#   category's mean response; (b) the code's, over the time-averaged responses of single trials. Whether
#   "other" includes scrambled is open. Readings: (i) no, "excluding scrambled"; (ii) yes, as the code.
#   The code also tests the onset on the least preferred category, asks for a z-score above 0.2 there
#   and for an atlas label (variant).
#
# (P) Preferred and non-preferred. For all electrodes (S2, S4, S5 Figs) the preferred category is the one
#   eliciting the maximum response, non-preferred all others together (Results). For category-selective
#   electrodes it is the category with the largest d'. The code uses the largest d' in both cases,
#   never lets scrambled be preferred, and counts scrambled among the non-preferred; the last two are followed, as the
#   text is silent.
#
# (S) Summary metrics. Methods, Summary metrics, on mean time courses, unsmoothed (code).
#   Time-to-peak: onset to maximum, 533 ms stimulus; the code searches while the stimulus is on.
#   FWHM: from the rise to half of the maximum to the decay to half of it. The code takes half way between
#   minimum and maximum of the 300 samples after onset (variant) and searches the peak in those samples.
#   Recovery: the first response is the average of the 134 ms duration trials and the repetition trials
#   of each ISI from trial onset to the second onset; it is subtracted from each ISI's response, and
#   recovery is the AUC of the remainder over the AUC of the first response. The AUC window is only in
#   the code, 300 samples (586 ms) from each onset. How the averages are weighted is open. Readings: (a)
#   the plain mean of the conditions available at each sample; (b) the code's running average, in which
#   each ISI in turn is averaged with the result so far. The code also takes the
#   different-image pairs of p12 to p14 into the first response, which the Methods exclude (variant).
#   Average recovery: mean over the six ISIs. Long-term recovery: c of y = c + a log(x), x the ISI in
#   seconds, natural log, least squares.
#
# (T) Bootstrap and test. Methods. Per area, 1000 resamples of its electrodes with replacement, the
#   mean time course, then the metric; median and 68% interval over resamples. Two-tailed sign test:
#   p is the smaller of the fractions of resample differences below and above zero; significant below
#   0.025, or below 0.008 for the three area pairs. The seed is open and cannot be recovered.
#
# (M) DN model. Equations 2 to 7 with six category scaling factors on the stimulus. h1 is a gamma
#   function normalized to sum 1 and h2 an exponential normalized to sum 1 (code). Fit per electrode to
#   its 72 mean time courses by scipy.optimize.least_squares, with start values and bounds of
#   modelling_utils_paramInit.py (shift 30 [0, 70] samples; scale 1 [0.01, 200]; tau1 0.01 [0.001, 1] s;
#   n 1.5 [0.1, 5]; sigma 0.15 [0, 1]; tau2 0.07 [0.01, 2] s; scaling factors 1 [0.01, 200]), at most 500
#   evaluations. What the residual is, is not in the Methods. Readings: (a) the vector of errors at all
#   samples, the usual least squares; (b) the code's, the summed squared error passed as one number,
#   with the shift truncated to whole samples. The fit to all 72 conditions gives parameters and
#   predictions; area predictions average the predictions for the six categories (code). The code last
#   committed scales the predicted response instead of the stimulus for category-selective electrodes
#   (mkFigure8.py, mkFigure9.py, setting "P"); the text scales the stimulus, which is followed.
#
# (R) Cross-validated R2. Methods, Model evaluation. 12 folds of 6 conditions, one per category, drawn at
#   random; R2 = 1 - SSres/SStot per held-out time course, averaged over all (code). Per area, 1000 bootstraps
#   of the median over electrodes, then their median and 68% interval (Figure 3 legend and code).
#
# When readings differ. The outcome is the one they all give; if they differ, docs/protocol.md applies.
# Many criteria ask for an order of areas. "Order" means the bootstrap medians, as in the figures.
schema_version: 2
paper: doi:10.1371/journal.pcbi.1012161
claims:
- id: electrodes-visually-responsive
  statement: Across four patients 79 electrodes have robust visual responses, 17 in V1-V3, 15 in VOTC
    and 47 in LOTC.
  source: Methods, Data summary; S3 Table
  quote: resulted in 79 electrodes with robust visual responses over either V1-V3 (n = 17), VOTC (n = 15)
    or LOTC (n = 47)
  expected:
  - quantity: visually responsive electrodes, total
    value: 79
    tolerance: 7.9
    unit: electrodes
  - quantity: V1-V3 electrodes
    value: 17
    tolerance: 1.7
    unit: electrodes
  - quantity: VOTC electrodes
    value: 15
    tolerance: 1.5
    unit: electrodes
  - quantity: LOTC electrodes
    value: 47
    tolerance: 4.7
    unit: electrodes
  criterion: Selection (V) on broadband (B) and epochs (E), under each of their readings. The counts
    include six electrodes assigned by hand, which no rule in the paper recovers. Without the authors'
    list, the atlas-labelled electrodes are compared with S3 Table, 73 in all (38, 5, 7 and 23 in p11
    to p14, within 10%). Reproduced when the total and the three area counts are within tolerance under
    one reading, or, without the list, when the atlas-labelled total is within 10% of 73. The share of
    electrodes also in the authors' list is reported if the dataset holds that list. Copying the
    list does not test this claim.
- id: electrodes-category-selective
  statement: Of the electrodes, 26, 12 and 6 are category-selective at d' thresholds of 0.5, 0.75 and 1.
  source: Methods, Data summary; S4 Table
  quote: the number of category-selective electrodes depended on the threshold of d ′ (n = 26, n = 12, n =
    6 for a threshold of 0.5, 0.75 and 1 respectively)
  expected:
  - quantity: electrodes with d' above 0.5
    value: 26
    tolerance: 2.6
    unit: electrodes
  - quantity: electrodes with d' above 0.75
    value: 12
    tolerance: 1.2
    unit: electrodes
  - quantity: electrodes with d' above 1
    value: 6
    tolerance: 0.6
    unit: electrodes
  criterion: Selection (C), under each combination of its readings, and the code's rule as a variant.
    Reproduced when all three counts are within tolerance under one combination; partially reproduced
    when one or two are. The counts per category (S4 Table, at 0.5, bodies 3, buildings 1, faces 5,
    objects 15, scenes 2) are reported beside them.
- id: fig3c-category-scaling
  statement: Letting the DN model scale its input by image category improves its cross-validated
    prediction of the responses in V1-V3, VOTC and LOTC.
  source: Figure 3C; Results, paragraph 2; Methods, Model evaluation
  quote: Incorporating category-dependent scaling improves model predictions in all visual areas
  depends_on:
  - electrodes-visually-responsive
  criterion: Cross-validated R2 (R) of the DN model (M) with and without the six scaling factors.
    Reproduced when the bootstrap median R2 is higher with scaling in all three areas, partially when
    in one or two. The paper names no test for this figure; the sign test (T), at 0.05 in
    mkSuppFigure1.py, is reported. From the figure, about 0.35 to 0.46 in V1-V3, 0.10 to 0.25 in VOTC and 0.28
    to 0.38 in LOTC, without and with scaling.
- id: s1a-dn-against-two-channel
  statement: The DN model predicts the responses better than the L+Q two-channel model in V1-V3 and
    LOTC, and better than the A+S two-channel model in V1-V3; in the higher areas the A+S model is nearly
    on par.
  source: S1A Fig; Results, paragraph 3
  quote: In the current data, the DN model outperforms the L+Q model in V1-V3 and LOTC and the A+S model in
    V1-V3 ... While for the higher visual regions the A+S model [ 44 ] performs nearly on par with the DN
    model
  depends_on:
  - electrodes-visually-responsive
  criterion: Cross-validated R2 (R) of the three models, all with category scaling; without scaling is shown too. The L+Q and
    A+S models are as in models/Models_TTC17.py and Models_TTC19.py, with the start values and bounds
    of modelling_utils_paramInit.py. The paper does not state the test. mkSuppFigure1.py uses the
    sign test (T) on bootstrap medians at 0.05 divided by the length of a model's name, 0.01 in
    effect. Readings of the level are (a) 0.01 and (b) 0.008, the Methods' corrected level. Reproduced
    when DN is significantly higher in the three comparisons named; partially when in one or two.
    "Nearly on par" is judged by the same test finding no difference between DN and A+S in VOTC and
    LOTC, and is reported beside the outcome. From the figure, DN, A+S and L+Q are about 0.46, 0.35, 0.23 (V1-V3), 0.25, 0.26, 0.16 (VOTC) and
    0.38, 0.30, 0.14 (LOTC).
- id: fig4a-transient-sustained
  statement: For long stimuli all areas show a transient followed by a lower sustained response, and
    the sustained response is relatively low in V1-V3 and higher in VOTC and LOTC.
  source: Figure 4A; Results, Higher visual areas exhibit slower and prolonged responses to single stimuli,
    paragraph 1
  quote: while for longer durations, a subsequent lower-amplitude sustained response emerges. However,
    electrodes in V1-V3 show faster and shorter transients with relatively low sustained responses, while
    VOTC and LOTC have slower and wider transients with higher sustained responses
  depends_on:
  - electrodes-visually-responsive
  criterion: The paper shows this by eye. Time courses of Figure 4A, that is bootstrapped area means
    (T), each divided by its maximum over the six durations, averaged and smoothed with a
    Gaussian of SD 10 samples (legend and code). The paper defines no sustained level. Readings, both for the 533 ms
    stimulus and relative to the curve's own peak, are (a) the value at stimulus offset and (b) the mean over
    the second half of the stimulus (267 to 533 ms). Reproduced when the level is below the peak in all
    areas and lower in V1-V3 than in VOTC and in LOTC; partially when lower than in one of them. Speed and
    width of the transient are judged in the two next claims.
- id: fig4b-time-to-peak
  statement: Responses rise more slowly in higher visual areas; the time-to-peak is shortest in V1-V3,
    intermediate in VOTC and longest in LOTC.
  source: Figure 4B, circle markers; Results, Higher visual areas exhibit slower and prolonged responses to
    single stimuli, paragraph 2
  quote: responses rise more slowly in higher visual areas as reflected by the time-to-peak, which is
    shortest for V1-V3, intermediate for VOTC and longest for LOTC
  statistics:
  - about: V1-V3 against VOTC, neural data
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 17 V1-V3 and 15 VOTC electrodes
  - about: V1-V3 against LOTC, neural data
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 17 V1-V3 and 47 LOTC electrodes
  depends_on:
  - electrodes-visually-responsive
  criterion: Time-to-peak (S) for the 533 ms stimulus, bootstrap and test (T). Reproduced when the
    medians are in the order V1-V3, VOTC, LOTC and V1-V3 differs significantly from VOTC and from LOTC, the two
    pairs starred in the figure; partially when the order holds and only one pair is significant. From the figure, about 0.106,
    0.131 and 0.168 s; VOTC against LOTC carries no star.
- id: fig4c-fwhm
  statement: The transient is broader in VOTC and LOTC than in V1-V3, as measured by the full-width at half
    maximum.
  source: Figure 4C, circle markers; Results, Higher visual areas exhibit slower and prolonged responses to
    single stimuli, paragraph 2
  quote: compared to V1-V3, responses for VOTC and LOTC show a broadening of the transient as reflected by
    the full-width at half-maximum
  statistics:
  - about: V1-V3 against LOTC, neural data, each of the six durations
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 17 V1-V3 and 47 LOTC electrodes
  - about: V1-V3 against VOTC, neural data, 33, 267 and 533 ms
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 17 V1-V3 and 15 VOTC electrodes
  depends_on:
  - electrodes-visually-responsive
  criterion: FWHM (S) per duration, bootstrap and test (T). Reproduced when the median is larger in LOTC and in
    VOTC than in V1-V3 at all six durations, with LOTC significant at five or more and VOTC at two or more
    (the figure stars all six and three; one less is allowed for the bootstrap's randomness, a margin the
    paper does not give). Partially when only LOTC meets this. The code's half-maximum is a variant.
- id: fig4c-fwhm-grows-with-duration
  statement: The broadening relative to V1-V3 grows with stimulus duration in LOTC and to a lesser degree
    in VOTC.
  source: Figure 4C, circle markers; Results, Higher visual areas exhibit slower and prolonged responses to
    single stimuli, paragraph 2
  quote: This difference becomes more pronounced as the stimulus duration lengthens for LOTC and to a lesser
    degree for VOTC
  depends_on:
  - fig4c-fwhm
  criterion: No test is reported. The difference in median FWHM (S, T) from V1-V3, for LOTC and VOTC, at each
    duration. The paper does not say how growth is measured. Readings are (a) the 533 ms difference minus
    the 17 ms difference and (b) the rank correlation of the difference with duration over the six
    durations. Reproduced when growth is positive for both areas and LOTC's difference, averaged over
    durations, exceeds VOTC's; partially when growth is positive for LOTC only. From the figure, LOTC minus V1-V3 goes from about 0.06 to 0.22 s and VOTC
    minus V1-V3 from about 0.02 to 0.22 s, so at 533 ms the two areas are equal.
- id: fig4-dn-predicts-response-shape
  statement: The DN model predicts the slower rise and wider transients of LOTC compared to V1-V3, with
    intermediate values for VOTC.
  source: Figure 4A bottom, 4B and 4C triangle markers; Results, Higher visual areas exhibit slower and
    prolonged responses to single stimuli, paragraph 3
  quote: It also predicts the differences in response shapes, that is the slower rise ... and the wider
    transients ... in LOTC compared to V1-V3, with intermediate values for VOTC
  statistics:
  - about: DN model time-to-peak, V1-V3 against VOTC and V1-V3 against LOTC
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
  - about: DN model FWHM, V1-V3 against LOTC, each of the six durations
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
  - about: DN model FWHM, V1-V3 against VOTC, 33, 133, 267 and 533 ms
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
  depends_on:
  - electrodes-visually-responsive
  criterion: Metrics (S) of the predictions of the fitted model (M), bootstrap and test (T). Reproduced when
    time-to-peak is ordered V1-V3, VOTC, LOTC, median FWHM is ordered so at five or more of six durations,
    and LOTC differs significantly from V1-V3 in time-to-peak and in FWHM at five or more durations.
    Partially when this holds for one of the two metrics. From the figure, time-to-peak is about 0.09, 0.125 and 0.19 s.
- id: s2-single-stimulus-independent-of-preference
  statement: The area differences in transient-sustained dynamics are the same for preferred and
    non-preferred image categories.
  source: S2 Fig; Results, Higher visual areas exhibit slower and prolonged responses to single stimuli,
    paragraph 4
  quote: the neural and DN model time courses overall exhibit the same area-specific differences regardless of
    whether preferred ( S2(A)–S2(C) Fig ) or non-preferred ( S2(D)–S2(F) Fig ) stimuli were shown
  statistics:
  - about: neural time-to-peak, V1-V3 against LOTC, preferred and non-preferred stimuli
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
  depends_on:
  - electrodes-visually-responsive
  criterion: Time-to-peak and FWHM (S, T) separately for preferred and for non-preferred duration trials
    (P). The paper makes no direct test of preferred against non-preferred here. Reproduced when in the
    neural data, for both kinds of stimulus, time-to-peak and FWHM at 533 ms have higher medians in VOTC
    and LOTC than in V1-V3, and time-to-peak differs significantly between V1-V3 and LOTC. Partially when this holds for one kind. The model's
    values (M) are shown beside them. In S2 Fig time-to-peak of VOTC differs significantly from V1-V3 for non-preferred stimuli only.
- id: fig5a-repetition-suppression
  statement: In all visual areas the response to a repeated image is suppressed, most at the shortest
    intervals, and recovers gradually as the interval grows.
  source: Figure 5A and 6A left; Results, Stronger RS and a slower recovery in higher visual areas for repeated
    stimuli, paragraph 1
  quote: Viewing repeated stimuli results in repetition suppression in all visual areas ( Fig 5A , top panel),
    whereby responses to the second stimulus are most suppressed at shortest ISIs and show a gradual
    recovery as ISI increases
  depends_on:
  - electrodes-visually-responsive
  criterion: Recovery (S, T) per area and ISI. No test is reported. Reproduced when in every area the median
    recovery is below 100% at all six ISIs and the slope a of the fitted log curve is positive with a 68%
    interval above zero; partially when in one or two areas. In Figure 6A the values are not
    strictly rising (133 ms lies below 67 ms), so a rise at each step is not required.
- id: fig5b-second-response-shape
  statement: The estimated response to the second stimulus recovers more in V1-V3 than in VOTC and LOTC,
    partly through a higher peak and partly through a less strong decay after the peak.
  source: Figure 5B; Results, Stronger RS and a slower recovery in higher visual areas for repeated stimuli,
    paragraph 2
  quote: These differences between areas are partly due to differences in the peak magnitude of the response to
    the second stimulus, as well as the faster decay after the peak for higher visual areas
  depends_on:
  - electrodes-visually-responsive
  criterion: Shown by eye in the paper. Bootstrapped second responses at 533 ms ISI (S, T), the interval at which
    recovery is compared across areas in Figure 7B, divided by the peak of the first response. Peak magnitude is the
    maximum in the AUC window. The paper gives no measure of decay. Readings use the time from peak to half
    of the peak, from its FWHM definition, taken as (a) that time in ms and (b) that time divided by the
    same time of the area's first response. Reproduced when the median peak is higher and the decay
    slower in V1-V3 than in VOTC and in LOTC; partially when only the peak holds.
- id: fig6a-recovery-at-longest-isi
  statement: At the longest interval of 533 ms the response has nearly fully recovered in V1-V3, while VOTC
    and LOTC are still suppressed.
  source: Figure 6A left; Results, Stronger RS and a slower recovery in higher visual areas for repeated stimuli,
    paragraph 2
  quote: Responses in V1-V3 are nearly fully recovered at the longest ISI of 533 ms, while VOTC and LOTC are still
    suppressed
  depends_on:
  - electrodes-visually-responsive
  expected:
  - quantity: recovery at 533 ms ISI, V1-V3 (read from Figure 6A)
    value: 88
    tolerance: 8.8
    unit: '%'
  - quantity: recovery at 533 ms ISI, VOTC (read from Figure 6A)
    value: 71
    tolerance: 7.1
    unit: '%'
  - quantity: recovery at 533 ms ISI, LOTC (read from Figure 6A)
    value: 73
    tolerance: 7.3
    unit: '%'
  criterion: Recovery (S, T) at 533 ms. The text gives no number for "nearly", so the values are read from
    the figure. Reproduced when all three are within tolerance and V1-V3 is above both others; partially
    when V1-V3 is above both others but a value is outside its tolerance.
- id: fig6b-average-recovery
  statement: Repetition suppression averaged over intervals is weaker in V1-V3 than in VOTC and LOTC.
  source: Figure 6B, circle markers; Results, Stronger RS and a slower recovery in higher visual areas for
    repeated stimuli, paragraph 2
  quote: Summary metrics of the average recovery across ISIs ( Fig 6B , circle markers) and long-term recovery ( Fig
    6C , circle markers) confirm that there is less RS and faster recovery in V1-V3 compared to VOTC and LOTC
  statistics:
  - about: average recovery, V1-V3 against VOTC, neural data
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 17 V1-V3 and 15 VOTC electrodes
  - about: average recovery, V1-V3 against LOTC, neural data
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 17 V1-V3 and 47 LOTC electrodes
  depends_on:
  - electrodes-visually-responsive
  criterion: Average recovery (S), bootstrap and test (T). Reproduced when it is significantly higher in V1-V3
    than in VOTC and than in LOTC; partially when for one of them. From the figure, about 63, 52 and 49%
    in V1-V3, VOTC and LOTC.
- id: fig6c-long-term-recovery
  statement: Recovery from repetition suppression, extrapolated to an interval of 1 s, is higher in V1-V3 than
    in VOTC and LOTC.
  source: Figure 6C, circle markers; Results, Stronger RS and a slower recovery in higher visual areas for
    repeated stimuli, paragraph 2
  quote: Summary metrics of the average recovery across ISIs ( Fig 6B , circle markers) and long-term recovery ( Fig
    6C , circle markers) confirm that there is less RS and faster recovery in V1-V3 compared to VOTC and LOTC
  statistics:
  - about: long-term recovery, V1-V3 against VOTC, neural data
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 17 V1-V3 and 15 VOTC electrodes
  - about: long-term recovery, V1-V3 against LOTC, neural data
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 17 V1-V3 and 47 LOTC electrodes
  depends_on:
  - electrodes-visually-responsive
  criterion: Long-term recovery (S), bootstrap and test (T). Reproduced when it is significantly higher in V1-V3
    than in VOTC and than in LOTC; partially when for one of them. From the figure, about 94, 76 and 75%.
- id: fig6-dn-predicts-recovery
  statement: The DN model predicts stronger repetition suppression and slower recovery in higher than in lower
    visual areas.
  source: Figure 6A right, 6B and 6C triangle markers; Results, Stronger RS and a slower recovery in higher visual
    areas for repeated stimuli, paragraph 3
  quote: Higher visual areas show stronger RS and a slower recovery rate which is accurately predicted by the DN
    model
  statistics:
  - about: DN model average recovery, V1-V3 against LOTC
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
  - about: DN model long-term recovery, V1-V3 against VOTC and V1-V3 against LOTC
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
  depends_on:
  - electrodes-visually-responsive
  criterion: Metrics (S) of the model's predictions (M), bootstrap and test (T). The Results sentence says "faster
    recovery ... for higher than lower visual areas", against Figure 6C and its legend; the legend is
    followed. Reproduced when the three comparisons starred in the figure are significant with V1-V3 higher;
    partially when one or two are. From the figure, average recovery is about 63, 62, 55% and long-term
    recovery 91, 80, 75% in V1-V3, VOTC and LOTC.
- id: fig6b-dn-underestimates-suppression
  statement: The DN model underestimates the average suppression in VOTC and LOTC.
  source: Figure 6B; Results, Stronger RS and a slower recovery in higher visual areas for repeated stimuli,
    paragraph 3
  quote: although it underestimates the average suppression in VOTC and LOTC, possibly due to a slight
    over-prediction of the recovery for shorter ISIs
  depends_on:
  - electrodes-visually-responsive
  criterion: No test is reported. Average recovery (S, T) of the model (M) minus that of the data. Reproduced when the model's
    median is higher in VOTC and in LOTC; partially when in one. The difference per ISI is shown, for the
    suggested cause. From the figure, 62 against 52% in VOTC and 55 against 49% in LOTC.
- id: s4-s5-area-differences-by-preference
  statement: The differences in repetition suppression between areas are most pronounced for preferred
    stimuli and weaker for non-preferred stimuli, in the data and in the model.
  source: S4 and S5 Figs; Results, Stronger RS and a slower recovery in higher visual areas for repeated stimuli,
    paragraph 4
  quote: In both neural responses and model predictions, the differences in RS between areas are most pronounced for
    preferred stimuli ( S4 Fig ), and comparatively less strong for non-preferred stimuli ( S5 Fig )
  depends_on:
  - electrodes-visually-responsive
  criterion: Average and long-term recovery (S, T) for preferred and for non-preferred repetition trials (P),
    in data and model (M). The paper does not test the two sets against each other. The area difference is
    the median of V1-V3 minus VOTC and of V1-V3 minus LOTC. Reproduced when all four differences
    (two metrics, two areas) are larger for preferred stimuli in the data, and in the model; partially when only in one of them. From
    the figures, neural average recovery is about 61, 43, 42% for preferred and 64, 56, 51% for
    non-preferred stimuli; long-term 92, 63, 59% and 95, 81, 80%.
- id: fig7ab-slower-normalization
  statement: In the fitted DN model the input drive and the normalization pool rise more slowly in VOTC and
    LOTC than in V1-V3, and more normalization lingers when a second stimulus arrives.
  source: Figure 7A and 7B; Results, Differences in adaptation reflect slower normalization in higher visual areas,
    paragraphs 2 and 3
  quote: These dynamics occur at a lower pace in higher visual areas, where both the input drive and normalization
    pool rise more slowly ... the difference in RS between visual areas is a result of slower dynamics of the
    normalization pool in VOTC and LOTC, leading to more lingering normalization at the start of the second
    stimulus presentation
  depends_on:
  - electrodes-visually-responsive
  criterion: Shown by eye in the paper. Input drive and normalization pool of the fitted model (M), averaged over
    categories and electrodes of an area, the pool with sigma^n taken off, each divided by its maximum (mkFigure7.py).
    Lingering normalization is the pool's value at the second onset, 533 ms ISI. For the rise, 533 ms
    stimulus, the paper defines no measure; the time to reach half of the maximum is used, from its FWHM
    definition, with the time to reach 90% shown as a second reading. Reproduced when both rises are
    later and the lingering value higher in VOTC and in LOTC than in V1-V3; partially when the lingering
    value or the pool's rise alone holds for both. From the figure, about 0.17, 0.35 and 0.5 linger.
- id: fig7c-tau1
  statement: The fitted time constant of the impulse response, tau1, is higher in VOTC and LOTC than in V1-V3.
  source: Figure 7C, first panel; Results, Differences in adaptation reflect slower normalization in higher visual
    areas, paragraph 4
  quote: Both τ 1 (time constant of the IRF) and n (exponentiation) are higher in VOTC and LOTC
  depends_on:
  - electrodes-visually-responsive
  criterion: tau1 of the fit to all conditions (M); per area, 1000 bootstraps of the median over electrodes,
    with their median and 68% interval (mkFigure7.py). No test is reported. Reproduced when the median is higher in
    VOTC and in LOTC than in V1-V3; partially when in one. Overlap of the 68% intervals is reported. From
    the figure, about 0.015, 0.049 and 0.054 s.
- id: fig7c-exponent
  statement: The fitted exponent n is higher in VOTC and LOTC than in V1-V3.
  source: Results, Differences in adaptation reflect slower normalization in higher visual areas, paragraph 4;
    Figure 7C, third panel, which shows the opposite
  quote: Both τ 1 (time constant of the IRF) and n (exponentiation) are higher in VOTC and LOTC
  depends_on:
  - electrodes-visually-responsive
  criterion: As for tau1. The paper contradicts itself. The text says n is higher in the higher areas, while
    Figure 7C shows about 1.5 in V1-V3, 0.7 in VOTC and 0.5 in LOTC. The text's sentence is
    the claim. Reproduced when the median n is higher in VOTC and in LOTC than in V1-V3; not reproduced
    when it is lower in both, in which case the notes say that the result agrees with the figure;
    partially when higher in one. The same figure's tau2 (30, 30, 41) lies outside the code's bounds for
    tau2 (0.01 to 2 s) and matches the start value and range of the shift, so its panels may not show the
    parameters they name; tau2, sigma and shift are therefore reported too.
- id: fig8-preferred-long-term-recovery
  statement: In category-selective electrodes repetition suppression is stronger, and long-term recovery lower,
    for preferred than for non-preferred image categories.
  source: Figure 8B to 8D, neural data; Results, Stronger RS for preferred image categories in category-selective
    electrodes, paragraphs 2 and 3
  quote: RS occurs for both preferred and non-preferred stimuli ( Fig 8A , top panel), but more strongly for
    preferred stimuli ... Preferred stimuli show slower long-term recovery of RS
  statistics:
  - about: long-term recovery, preferred against non-preferred, neural data
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    n: 26 category-selective electrodes
  depends_on:
  - electrodes-category-selective
  criterion: Electrodes (C) at d' 0.5, preferred and non-preferred trials (P), long-term recovery (S), with the same resample of
    electrodes used for both kinds (code) and the sign test (T) at 0.025, uncorrected. Reproduced when
    recovery is significantly lower for preferred stimuli; partially when lower without significance. From the figure, about 62 against
    78%. Average recovery is reported too; mkFigure8.py overwrites the resamples it would test it on, so no result of the
    paper is known for it.
- id: fig8c-difference-at-long-isi
  statement: The stronger suppression for preferred categories is most pronounced at the longer intervals.
  source: Figure 8C, left; Results, Stronger RS for preferred image categories in category-selective electrodes,
    paragraph 3
  quote: the stronger RS for preferred image categories which is most pronounced for longer ISIs
  depends_on:
  - electrodes-category-selective
  criterion: No test is reported. Recovery (S, T) of non-preferred minus preferred stimuli at each ISI, electrodes at
    d' 0.5. "Longer" is not defined. Readings are (a) the mean difference at 267 and 533 ms against the mean at the four
    shorter ISIs and (b) the three longer against the three shorter. Reproduced when the difference is
    positive and larger at the longer ISIs. From the figure, about 20 points at 533 ms and 8 at 267 ms, against 1 to
    7 at the shorter ones.
- id: fig8-dn-predicts-preference-effect
  statement: The DN model with category scaling captures the stronger suppression and lower long-term recovery
    for preferred categories.
  source: Figure 8B to 8D, DN model; Results, Stronger RS for preferred image categories in category-selective
    electrodes, paragraphs 2 and 3
  quote: Model simulations show that the DN model also captures these differences, including the overall shape of the
    neural time courses ( Fig 8A , bottom panel) and stronger RS for preferred stimuli
  statistics:
  - about: long-term recovery, preferred against non-preferred, DN model
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    n: 26 category-selective electrodes
  depends_on:
  - electrodes-category-selective
  criterion: As for the neural data, on the predictions of the model (M) fitted to these electrodes;
    non-preferred predictions average the five other categories (code). Reproduced when long-term
    recovery is significantly lower for preferred stimuli; partially when lower without significance. Scaling the prediction instead of the stimulus is
    the code's variant; there one scaling factor cancels in each electrode's ratio. From the figure, about 68 against 80%.
- id: s7-s8-preference-effect-by-threshold
  statement: The difference in recovery between preferred and non-preferred categories persists, and becomes larger, with a
    stricter threshold for category selectivity.
  source: S7D and S8D Figs (cited in the text as S8 and S9 Figs); Results, Stronger RS for preferred image
    categories in category-selective electrodes, paragraph 3
  quote: These differences were robust in both data and model and became even more pronounced when increasing the
    threshold for category-selectivity selection
  statistics:
  - about: long-term recovery, preferred against non-preferred, d' above 0.75, neural data and DN model
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    n: 12 category-selective electrodes
  - about: long-term recovery, preferred against non-preferred, d' above 1, neural data and DN model
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    n: 6 category-selective electrodes
  depends_on:
  - electrodes-category-selective
  - fig8-preferred-long-term-recovery
  criterion: Long-term recovery as in Figure 8D at d' thresholds 0.5, 0.75 and 1, data and model. "More
    pronounced" can be read as (a) a larger median difference at 1 than at 0.5 or (b) a rise at each
    step. Reproduced when the difference is significant at 0.75 and at 1 in data and model, and larger by one reading in both; partially when it
    is significant at both thresholds in the data but not larger, or not so in the model. From the figures the neural difference is about 16,
    15 and 22 points, which meets (a) and not (b).
- id: fig9-lingering-normalization-preferred
  statement: In the fitted model the normalization lingering at the second stimulus far exceeds the
    semi-saturation term for preferred stimuli, and is much smaller relative to it for non-preferred
    stimuli, which explains the stronger suppression for preferred stimuli.
  source: Figure 9; Results, Lingering normalization and stronger input drive result in stronger adaptation and slower
    recovery rate for preferred stimuli, paragraph 1
  quote: For preferred stimuli, the input drive is strong, and therefore the lingering normalization amply surpasses the
    value of the semi-saturation constant, σ n . ... For non-preferred stimuli, the lingering normalization is much
    smaller in comparison to σ n , due to the weaker input drive
  depends_on:
  - electrodes-category-selective
  criterion: Model (M) fitted to electrodes at d' 0.5, 533 ms ISI. The denominator averaged over electrodes with
    the bootstrap (T), as in mkFigure9.py; the ratio of its lingering part (denominator minus sigma^n) to sigma^n at the second
    onset, for preferred and non-preferred stimuli (P). mkFigure9.py uses the least
    preferred category alone for non-preferred stimuli (variant). Reproduced when the ratio is above 1 for preferred
    stimuli and lower for non-preferred, with the 68% interval of the difference above zero; partially
    when only the order holds. From the figure, the ratio is about 2.5 against 0.4.
- id: s1bc-two-channel-response-shape
  statement: The A+S two-channel model predicts an offset response to long stimuli that the neural data lack, and
    response widths in VOTC that are narrower than observed and closer to those of V1-V3.
  source: S1B and S1C Fig; Results, Higher visual areas exhibit slower and prolonged responses to single stimuli,
    paragraph 3
  quote: First, the model predicts offset responses for longer stimulus durations which are not present in the neural data
    ( S1(B) Fig ). Moreover, model predictions show narrower response widths for electrodes in VOTC more similar to those
    observed in V1-V3
  depends_on:
  - electrodes-visually-responsive
  criterion: Shown by eye in the paper; its script for these panels is not in the code. A+S model with category scaling fitted as for S1A,
    area time courses as in Figure 4A. The paper defines no offset measure. An offset response is read as a local maximum after the
    533 ms stimulus ends that exceeds the value at stimulus offset; the same after the 267 ms stimulus is
    the second reading. Width is the FWHM (S, T) at 533 ms, where the
    figure's arrows point. Reproduced when the model shows an offset response in at least one area
    where the data show none, and its VOTC width is below the neural VOTC width and
    nearer to the model's V1-V3 width than the neural VOTC width is to the neural V1-V3 width; partially when one of the two holds.
- id: s1d-two-channel-recovery
  statement: The A+S two-channel model fits repetition suppression poorly; it predicts more recovery than the data
    show, with area differences at short and not at long intervals.
  source: S1D Fig and its legend; Results, Stronger RS and a slower recovery in higher visual areas for repeated stimuli,
    paragraph 3
  quote: The TTC model poorly aligns with the neural data and predicts an overall higher degree of recovery from RS with
    area-dependent differences for short as opposed to long ISIs
  depends_on:
  - electrodes-visually-responsive
  criterion: Recovery (S, T) from the A+S model's predictions, with category scaling. The Results say "an overall higher degree of RS"; the
    legend and the figure show more recovery, and are followed. No test is reported. Reproduced when the
    model's average recovery is above the neural one in all three areas and the range of its area medians is
    larger at 17 ms than at 533 ms; partially when one of the two holds. From the figure, model recovery is near 100% in all areas at
    267 and 533 ms and about 75, 58 and 52% at 17 ms.
E
python tools/claims_check.py claims/brands-2024.yaml paper/10.1371-journal.pcbi.1012161.txt; grep -n "—\|–\|\brather\b" claims/brands-2024.yaml; python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/brands-2024.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')],sum(len(x.get('statistics',[])) for x in c))
ids={x['id'] for x in c}; print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s018.pdf",
 "pages": "1-2"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s016.pdf",
 "pages": "1-2"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g5.png"
}
```

Result: no output.

**Message**

[Image: original 4000x2192, displayed at 2000x1096. Multiply coordinates by 2.00 to map to original image.]

**Agent**

Figure 5B draws the decay as the gap between the first and second responses after the peak, so I'm rewriting that criterion. I'm also checking the unopened review files that the header describes.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/brands-2024.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""The paper gives no measure of decay. Readings use the time from peak to half
    of the peak, from its FWHM definition, taken as (a) that time in ms and (b) that time divided by the
    same time of the area's first response.""","""The paper gives no measure of decay; its
    arrows point at the gap between first and second response after the peak. Readings are (a) the AUC of
    the second response from its peak to the end of the window over the same AUC of the first response and (b) the time
    from peak to half of the peak, from its FWHM definition, divided by the same time of the first
    response. A higher value is a less strong decay.""")
r("Reproduced when the median peak is higher and the decay\n    slower in","Reproduced when the median peak is higher and the decay\n    less strong in")
r("# Figures 3, 4, 6, 7, 8 and 9 were","# Figures 3 to 9 were")
r("""and the last two supplement files hold review correspondence and are not used.""","""and of the three files after S4 Table, s017 is a review letter; s016 and s018 have no legend in the text and were not read.""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/brands-2024.yaml paper/10.1371-journal.pcbi.1012161.txt
python3 -I - <<'E'
import re,zlib,glob
for k in('16','18'):
    b=open(glob.glob('paper/*s0%s.pdf'%k)[0],'rb').read()
    print(k,re.findall(rb'/(?:Title|Producer|Creator) ?\(.*?\)',b)[:4],b.count(b'/Type /Page')+b.count(b'/Type/Page'))
E
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s018.pdf"
}
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s016.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The published review letters settle several details: the S1A comparisons were tested for significance, scaling goes on the stimulus on purpose, and the 15 VOTC electrodes are named. I'm adding those.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/brands-2024.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("and of the three files after S4 Table, s017 is a review letter; s016 and s018 have no legend in the text and were not read.",
"""and
# the three files after S4 Table (s016 to s018) are the published review correspondence. The authors' replies in
# it (cited as "review reply") are used only where they explain a method; no claim comes from them.""")
r("DLIL01-06, DLSL03-06, LO01-03, LT01.\n","""DLIL01-06, DLSL03-06, LO01-03, LT01.
#   Additional Figure 4 of the review reply names the 15 VOTC electrodes: p11 GB117, GB121, GB122, PT01; p12
#   PT02-04; p13 LPT01, DPM01-03; p14 LT02-04, DLSL02. The LOTC electrodes are named in neither.
""")
r("the text scales the stimulus, which is followed.","""the text scales the stimulus, which is followed.
#   The review reply says that scaling the prediction gives equal suppression for both kinds of stimulus.""")
r("The paper does not state the test. mkSuppFigure1.py","The paper does not state the test; the\n    review reply calls these differences significant, with scaling, and DN against A+S in the higher areas\n    not. mkSuppFigure1.py")
r("arrows point at the gap between first and second response after the peak. Readings","arrows, and the shading in Additional Figure 8 of the review reply, mark the gap between first\n    and second response after the peak. Readings")
open(p,'w').write(s)
E
python tools/claims_check.py claims/brands-2024.yaml paper/10.1371-journal.pcbi.1012161.txt; grep -nw "rather" claims/brands-2024.yaml; grep -n "—" claims/brands-2024.yaml; sed -n 1,24p claims/brands-2024.yaml; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/brands-2024.yaml` with 28 claims, and the quote checker reports 0 problems. Nothing was committed.

**Text read**
- I read the version of record (PMC11166327): main text, Methods and all supplement legends.
- I opened Figures 3 to 9 on the publisher's site, S1, S2, S4, S5, S7 and S8 Figs, S1 to S4 Tables, and the published review letters. The other supplementary figures were read from their legends only.
- I read the code in `tAdaptation_ECoG` (commit 09cd778) and `ECoG_utils` (commit 1dd4ea4).
- Of the dataset, I saw only its title and archive description.

**Counts**

| Claims with | Number |
|---|---|
| Quote | 28 |
| Criterion | 28 |
| Statistics (18 entries) | 10 |
| Expected values | 3 |

All claims use the dataset's own recordings.

**Details left open, with the readings named**
- **Broadband bands:** drop every band touching 60, 120 or 180 Hz, or do the same from 80 Hz up.
- **Responsive electrodes:**
  - z-score across time samples, or across trials as in the code.
  - Six electrodes were assigned by hand; use the authors' list, or only the 73 atlas-labelled ones.
- **d′:** variance over time or over trials; scrambled images in or out of "other".
- **First-response estimate:** plain mean or the code's running average.
- **Model fit:** vector of errors, or the code's single summed error.
- **Model comparison test level:** 0.01 or 0.008.
- **Findings with no measure in the paper:** sustained level, decay of the second response, growth with duration, "longer" intervals, rise of normalization, offset response and "more pronounced". Each has a named measure or readings in its criterion. A few cut-offs for full or partial reproduction are also mine.

Where Methods and code disagree (baseline window, onset threshold, half-maximum, trials used), the Methods lead and the code is a variant.

**Contradictions in the paper**
- The text says the exponent n is higher in VOTC and LOTC, but Figure 7C shows it lower. The claim follows the text and the criterion notes the conflict.
- The tau2 values in Figure 7C lie outside the code's bounds for that parameter and look like the shift parameter.
- The Figure 2C legend swaps the V1-V3 and VOTC counts (15 and 17). I used 17 and 15, as S3 Table and the Data summary give.
- The text and legends disagree on the direction of the model's recovery (Figure 6C) and of the A+S model's (S1D Fig). I followed the legends.

**Missing from the paper**
- It prints no summary-metric values and no exact p-values. The recovery values at 533 ms (88, 71 and 73%) are read by eye from Figure 6A and serve as expected values.
- The hand-assigned electrodes are not identified.
- `mkSuppFigure4.py`, the script for S1B and S1C Fig, is not in the repository.

## End of run

64 turns, 5 minutes, $3.93 at API prices, result: success.
