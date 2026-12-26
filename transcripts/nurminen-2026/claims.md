# nurminen-2026 · claims · run 51880726608

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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
grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md | head -c 28000; ls -la paper tools claims | head -80; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json | head -c 28000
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
 "file_path": "paper/10.7554-elife.86334.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -R paper; ls papers | head; ls papers/datasets/nurminen* ; cat papers/datasets/nurminen* ; grep -rl nurminen --include=* . 2>/dev/null | grep -v '^./.git/' | head; head -60 claims/bellet-2021.yaml
```

```
paper:
10.7554-elife.86334.txt
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
papers/datasets/nurminen-2026.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.7554/elife.86334
title: Size tuning of neural response variability in laminar circuits of macaque primary visual cortex
datasets:
- archive: dryad
  id: hqbzkh1x4
  relation: primary
[... 62 more lines not kept]
```

**Agent**

The text is complete, with Methods and Appendix 1. Next is the code.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/nurminenlab/variability-sizetuning-analysis code && cd code && git log -3 --format='%H %ad %s' && git ls-files | head -150 && wc -l $(git ls-files | grep -E '\.(py|m|R|md)$') | sort -n | tail -90; cat README* | head -80
```

```
056d7f846c09ed83bdd0173a294c8205aa68ef72 Fri Feb 20 08:30:10 2026 -0600 Added license
574e586844c1b2cc05c7b603ceb72484e303246b Wed Dec 31 02:48:32 2025 -0600 At acceptance
3c6ce55c701db18cb18c27d752b180329e7d808e Fri Oct 24 13:06:22 2025 -0500 R2 almost done
MU-analysis/1-PaperFigures/Figure1_examples_G.py
MU-analysis/1-PaperFigures/Figure1_examples_IG.py
MU-analysis/1-PaperFigures/Figure1_examples_SG.py
MU-analysis/1-PaperFigures/Figure2-Suppl-1-RFnormed.py
MU-analysis/1-PaperFigures/Figure2-Suppl-1.py
MU-analysis/1-PaperFigures/Figure2-Suppl2-SMLvsRF-G.py
MU-analysis/1-PaperFigures/Figure2-Suppl2-SMLvsRF-IG.py
MU-analysis/1-PaperFigures/Figure2-Suppl2-SMLvsRF-SG.py
MU-analysis/1-PaperFigures/Figure2-Suppl2-bars-nearsurronds-G.py
MU-analysis/1-PaperFigures/Figure2-Suppl2-bars-nearsurronds-IG.py
MU-analysis/1-PaperFigures/Figure2-Suppl2-bars-nearsurronds-SG.py
MU-analysis/1-PaperFigures/Figure2A.py
MU-analysis/1-PaperFigures/Figure2A_RFnormalized_size.py
MU-analysis/1-PaperFigures/Figure2B.py
MU-analysis/1-PaperFigures/Figure2B_geomean.py
MU-analysis/1-PaperFigures/Figure2CDEF.py
MU-analysis/1-PaperFigures/Figure2F.py
[... 285 more lines not kept]
```

**Agent**

The repository also holds precomputed results; those derive from the data, so I'll read scripts only.

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis; cat 3-Preprocessing/select_fano_data_MUA.py 3-Preprocessing/extract-paramsTable-fano-nolaser-MUonly.py; cat 1-PaperFigures/Figure2B_geomean.py
```

```
<persisted-output>
Output too large (34.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef825071-29c9-4964-891a-01888790a18d/tool-results/bgcn8nd4l.txt

Preview (first 2KB):
import numpy as np
import matplotlib.pyplot as plt
import tables as tb
import itertools as it
import scipy.stats as sts
from matplotlib.backends.backend_pdf import PdfPages
import sys
sys.path.append('C:[removed: a home directory path]/Desktop/code/DataPreprocess/')
import datapreprocesslib as dpl
os.sys.path.append('C:[removed: a home directory path]/Desktop/code/Analysis/')
import data_analysislib as dalib
import itertools
#from sklearn import linear_model as lm
#from sklearn import preprocessing as prepro
from matplotlib.gridspec import GridSpec
import pandas as pd
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis; cat 1-PaperFigures/Figure2CDEF.py 1-PaperFigures/Figure2GHI.py 1-PaperFigures/Figure2F.py 1-PaperFigures/Figure2Gii.py; ls 3-Preprocessing ../SU-analysis/* | grep -v npy
```

```
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from statsmodels.formula.api import ols
import statsmodels.api as sm
import scipy.stats as sts

save_figures = False

F_dir   = 'C:[removed: a home directory path]/Desktop/CorrelatedVariability/results/MU-preprocessed/'
fig_dir   = 'C:[removed: a home directory path]/Desktop/CorrelatedVariability/results/MU-figures/'
params_df = pd.read_csv(F_dir + 'extracted_params-nearsurrounds-Jul2023.csv')

def bootstrap_median_test(sample, num_bootstrap=10000, alpha=0.05):
    """
    Perform a bootstrap test to check if the median of the sample differs from zero.

    Parameters:
    sample (array-like): The data sample.
[... 673 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis; cat 3-Preprocessing/generate_quencher_DF.py 1-PaperFigures/Figure3C.py 1-PaperFigures/Figure3D.py 1-PaperFigures/Figure3E.py; cat 1-PaperFigures/Figure2G.py
```

```
<persisted-output>
Output too large (29.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef825071-29c9-4964-891a-01888790a18d/tool-results/b2ylb6xlf.txt

Preview (first 2KB):
import sys
import numpy as np
import matplotlib.pyplot as plt
import pickle as pkl
import pandas as pd
import seaborn as sns
sys.path.append('C:[removed: a home directory path]/Desktop/code/DataAnalysis')
import data_analysislib as dalib
#import pdb
import statsmodels.api as sm
from statsmodels.formula.api import ols
from scipy.optimize import basinhopping, curve_fit

S_dir   = 'C:[removed: a home directory path]/Desktop/CorrelatedVariability/results/paper_v9/MK-MU/'
F_dir   = 'C:[removed: a home directory path]/Desktop/CorrelatedVariability/results/'
MUdatfile = 'selectedData_MUA_lenient_400ms_macaque_July-2020.pkl'
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis; cat 1-PaperFigures/Figure5BCDEFGH.py 3-Preprocessing/do_FA.m 3-Preprocessing/extract-params-FA-nolaser_MUonly.py
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef825071-29c9-4964-891a-01888790a18d/tool-results/bduut7pm4.txt

Preview (first 2KB):
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from statsmodels.formula.api import ols
import statsmodels.api as sm
import scipy.stats as sts

save_figures = False

F_dir   = 'C:[removed: a home directory path]/Desktop/CorrelatedVariability/results/paper_v9/MK-MU/'
fig_dir   = 'C:[removed: a home directory path]/Desktop/CorrelatedVariability/results/MU-figures/'
params = pd.read_csv(F_dir + 'FA-params-May-2024.csv')

params = params[['layer',
                 'animal',
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis; cat 3-Preprocessing/prepare_amplification_analysis_division.py | head -330; cat 1-PaperFigures/Figure3B.py | head -345
```

```
import sys
import numpy as np
import matplotlib.pyplot as plt
import pickle as pkl
import pandas as pd
import seaborn as sns
sys.path.append('C:[removed: a home directory path]/Desktop/code/Analysis/')
import data_analysislib as dalib
import statsmodels.api as sm
from statsmodels.formula.api import ols

import pdb

S_dir   = 'C:[removed: a home directory path]/Desktop/CorrelatedVariability/results/paper_v9/MK-MU/'
F_dir   = 'C:[removed: a home directory path]/Desktop/CorrelatedVariability/results/'
save_dir = 'C:[removed: a home directory path]/Desktop/AnalysisScripts/VariabilitySizeTuning/variability-sizetuning-analysis/MU-analysis/2-PrecomputedAnalysis/'

MUdatfile = 'selectedData_MUA_lenient_400ms_macaque_July-2020.pkl'

# analysis done between these timepoints
[... 656 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis; cat 1-PaperFigures/Figure2-Suppl2-bars-nearsurronds-SG.py; diff 1-PaperFigures/Figure2-Suppl2-bars-nearsurronds-SG.py 1-PaperFigures/Figure2-Suppl2-bars-nearsurronds-G.py;  diff 1-PaperFigures/Figure2-Suppl2-bars-nearsurronds-G.py 1-PaperFigures/Figure2-Suppl2-bars-nearsurronds-IG.py; cat 1-PaperFigures/Figure5-figure-supplement-1-SG.py; find .. -name 'data_analysislib*' -o -name 'sizetuning*' -o -name '*lib*.py'
```

```
<persisted-output>
Output too large (39.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef825071-29c9-4964-891a-01888790a18d/tool-results/bwa26dylo.txt

Preview (first 2KB):
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import pickle as pkl
import sys
sys.path.append('C:[removed: a home directory path]/Desktop/code/Analysis/')
import data_analysislib as dalib
import statsmodels.api as sm
from statsmodels.formula.api import ols
from scipy.optimize import basinhopping, curve_fit
import scipy.io as scio
import scipy.stats as sts

# Computes the analysis for Supplementary Figure 1A
# This is the analysis that compares 0.2 to 0.4 deg diameter stimuli
# TODO compare RF to 2RF
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis/3-Preprocessing; tail -n +60 select_fano_data_MUA.py
```

```
spkR_NoL = data_table.col('spkR_NoL')
    RF_NoL   = data_table.col('RF_NoL')
    diam     = data_table.col('diams')[0,:]
    depth    = data_table.col('depth')[:,0]
    baseline = data_table.col('baseLine')
    layer    = data_table.col('layer')
    animal   = data_table.col('animal')
    penetr   = data_table.col('penetration')
    
    # find units responding >= spike threshold, at 100% contrast
    spkC_NoL_mn100 = np.mean(spkC_NoL[:,:,contrast==that_contrast],axis=2)

    b100 = np.mean(baseline[:,:,contrast==that_contrast],axis=2)
    b100 = np.mean(np.asmatrix(b100),axis=1)
    b100 = np.repeat(b100,spkC_NoL_mn100.shape[1],axis=1)
        
    spkC_NoL_mn100 = spkC_NoL_mn100 - b100

    inds_tmp = np.max(spkC_NoL_mn100,axis=1) >= spkC_thr
    inds = np.zeros(inds_tmp.shape[0],dtype=np.bool)
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis/3-Preprocessing; head -300 extract-paramsTable-fano-nolaser-MUonly.py
```

```
import pickle as pkl
import sys

import matplotlib.pyplot as plt
import numpy as np
import scipy as sc
import scipy.stats as sts
import statsmodels.api as sm
from matplotlib.backends.backend_pdf import PdfPages
from datetime import datetime

# please download this library from www.github.com/nurminenlab/Analysis
sys.path.append('C:[removed: a home directory path]/Desktop/code/Analysis/')

#import pdb

import data_analysislib as dalib
import pandas as pd
import scipy as sc
from matplotlib import gridspec
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis; tail -n +300 3-Preprocessing/extract-paramsTable-fano-nolaser-MUonly.py; cat 1-PaperFigures/Figure2B_geomean.py | head -150
```

```
bnds = np.array([[0.0001,1,0.0001,0.0001,0.0001,0,0,0,0,0],[1,30,30,30,100,100,100,100,None,None]]).T
                    res = basinhopping(cost_fano,np.ones(10),minimizer_kwargs={'method': 'L-BFGS-B', 'args':args,'bounds':bnds},seed=1234,niter=1000)

                    Fhat = dalib.doubleROG(diams_tight,*res.x)                   
                    
                    Fhat_temp = Fhat[np.argmax(Rhat):]
                    diams_tight_temp = diams_tight[np.argmax(Rhat):]                    #     
                    sur_MAX_diam = diams_tight_temp[np.argmax(Fhat_temp)]

                    RFdiam  = diams_tight[np.argmax(Rhat)]
                    near200_i = np.argmin(np.abs(RFdiam*2 - diams_tight))
                    near225_i = np.argmin(np.abs(RFdiam*2.25 - diams_tight))
                    near250_i = np.argmin(np.abs(RFdiam*2.5 - diams_tight))
                    near275_i = np.argmin(np.abs(RFdiam*2.75 - diams_tight))
                    near300_i = np.argmin(np.abs(RFdiam*3 - diams_tight))
                    
                    far400_i = np.argmin(np.abs(RFdiam*4 - diams_tight))
                    far500_i = np.argmin(np.abs(RFdiam*5 - diams_tight))
                    far600_i = np.argmin(np.abs(RFdiam*6 - diams_tight))
                    far700_i = np.argmin(np.abs(RFdiam*7 - diams_tight))
[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis; sed -n 55,215p 3-Preprocessing/generate_quencher_DF.py; cat 1-PaperFigures/Figure3C.py
```

```
# param table
quencher_DF = pd.DataFrame(columns=['FF_sup',
                                    'FF_sup_2RF',
                                    'FF_sup_SUR',
                                    'SI',
                                    'layer',
                                    'FF_sup_magn',
                                    'unit'])

# loop SG units
indx  = 0
qindx = 0
cont  = 100.0
count_window = 100
nboots = 3000
for unit in list(SG_mn_data.keys()):
    # loop diams
    mn_mtrx = SG_mn_data[unit]
    vr_mtrx = SG_vr_data[unit]

[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis; cat 1-PaperFigures/Figure3D.py 1-PaperFigures/Figure3E.py  1-PaperFigures/Figure2G.py
```

```
# import packages
import matplotlib.pyplot as plt
import pandas as pd
import statsmodels.api as sm
from statsmodels.formula.api import ols
import seaborn as sns
import scipy.stats as sts
import numpy as np

F_dir = 'C:[removed: a home directory path]/Desktop/AnalysisScripts/VariabilitySizeTuning/variability-sizetuning-analysis/MU-analysis/2-PrecomputedAnalysis/'

amplification_DF = pd.read_csv(F_dir + 'amplification_DF_division.csv')

plt.figure()
SZZ = 2
amplification_DF['maxquench'] = amplification_DF['maxquench']*-1

ax = plt.subplot(2,2,1)
sns.swarmplot(x='layer',y='maxquench',data=amplification_DF,color='blue',ax=ax,size=SZZ)
ax.set_ylim(0.1, 10)
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis; sed -n 45,434p 1-PaperFigures/Figure5BCDEFGH.py
```

```
params[var_dict[4]] = params['fit_FA_SUR_800'] / params['fit_FA_RF']
params[var_dict[5]] = params['fit_FA_LAR'] / params['fit_FA_RF']

FF_SML = pd.DataFrame(data={'fano':params[var_dict[0]].values,'size':['0.1/0.2 deg']*len(params.index),'layer':params['layer'].values})
FF_RF = pd.DataFrame(data={'fano':params[var_dict[1]].values,'size':['RF']*len(params.index),'layer':params['layer'].values})
FF_near_SUR_200 = pd.DataFrame(data={'fano':params[var_dict[2]].values,'size':['2RF']*len(params.index),'layer':params['layer'].values})
FF_far_SUR_400 = pd.DataFrame(data={'fano':params[var_dict[3]].values,'size':['4RF']*len(params.index),'layer':params['layer'].values})
FF_far_SUR_800 = pd.DataFrame(data={'fano':params[var_dict[4]].values,'size':['8RF']*len(params.index),'layer':params['layer'].values})
FF_LAR = pd.DataFrame(data={'fano':params[var_dict[5]].values,'size':['26 deg']*len(params.index),'layer':params['layer'].values})

FF_size = FF_size.append(FF_SML)
FF_size = FF_size.append(FF_RF)
FF_size = FF_size.append(FF_near_SUR_200)
FF_size = FF_size.append(FF_far_SUR_400)
FF_size = FF_size.append(FF_far_SUR_800)
FF_size = FF_size.append(FF_LAR)

funk_switch = 0
functions_list = [np.mean,np.median]
#functions_list = [sts.mstats.gmean,np.median]
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis; cat 3-Preprocessing/do_FA.m; sed -n 1,309p 3-Preprocessing/extract-params-FA-nolaser_MUonly.py
```

```
% loads 1ms binned spike-counts for neural preselected populations
% and performs gpfa on them and saves results
addpath(genpath('C:\Users\lonurmin\Desktop\code\gpfa_v0203'));
addpath(genpath('C:\Users\lonurmin\Desktop\code\npy-matlab'));

F_dir = 'C:\Users\lonurmin\Desktop\CorrelatedVariability\results\paper_v9\MK-MU\GPFA-long-rasters\';
penetrations = {'MK366P1','MK366P3','MK366P8','MK374P1','MK374P2'};



rindx = 0;
C_final  = []
rr_final = []

netvariance_all_SG = [];
netvariance_all_G  = [];
netvariance_all_IG = [];

mean_response_all_SG = [];
mean_response_all_G  = [];
[... 499 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis; sed -n 36,453p 1-PaperFigures/Figure2-Suppl2-bars-nearsurronds-SG.py
```

```
with open(S_dir + 'mean_PSTHs_SG-MK-MU.pkl','rb') as f:
    diams_data = pkl.load(f)


diams = np.array(list(diams_data.keys())).round(1)
del(diams_data)

def cost_response(params,xdata,ydata):
    Rhat = dalib.ROG(xdata,*params)
    err  = np.sum(np.power(Rhat - ydata,2))
    return err

def fit_mean_response(meanR,diam):
    if meanR.shape[0] != len(diam):
        diam = diam[1:]

    args = (diam,meanR)
    bnds = np.array([[0.0001,0.0001,0,0,0],[30,30,100,100,None]]).T
    res  = basinhopping(cost_response,np.ones(5),minimizer_kwargs={'method': 'L-BFGS-B', 'args':args,'bounds':bnds},seed=1234)
    popt = res.x
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis; diff 1-PaperFigures/Figure2-Suppl2-bars-nearsurronds-SG.py 1-PaperFigures/Figure2-Suppl2-bars-nearsurronds-G.py;  diff 1-PaperFigures/Figure2-Suppl2-bars-nearsurronds-G.py 1-PaperFigures/Figure2-Suppl2-bars-nearsurronds-IG.py; sed -n 25,359p 1-PaperFigures/Figure5-figure-supplement-1-SG.py; cat 3-Preprocessing/organize4gpfa.py
```

```
30c30
< with open(S_dir + 'mean_PSTHs_SG-MK-MU-Dec-2021.pkl','rb') as f:
---
> with open(S_dir + 'mean_PSTHs_G-MK-MU-Dec-2021.pkl','rb') as f:
33c33
< with open(S_dir + 'vari_PSTHs_SG-MK-MU-Dec-2021.pkl','rb') as f:
---
> with open(S_dir + 'vari_PSTHs_G-MK-MU-Dec-2021.pkl','rb') as f:
175c175
< axes[this_row,this_col].set_ylim([0,135])
---
> axes[this_row,this_col].set_ylim([35,170])
184c184
< axes[this_row,this_col].set_ylim([0,135])
---
> axes[this_row,this_col].set_ylim([35,170])
190c190
< axes[this_row,this_col].set_ylim([0,5])
---
> axes[this_row,this_col].set_ylim([0,3])
[... 549 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 100,225p MU-analysis/1-PaperFigures/Figure2-Suppl2-SMLvsRF-SG.py; cat SU-analysis/1-PaperFigures/Figure2-figure-supplement-3B.py SU-analysis/1-PaperFigures/Figure2Gii.py; cat MU-analysis/1-PaperFigures/Figure4ABC-size-tuning.py MU-analysis/1-PaperFigures/Figure4ABC_covariances.m
```

```
if mn_matrix.shape[0] != 19:
        # mean responses 
        mn_SML[i,:] = mn_matrix[0,first_tp:last_tp]
        mn_RF[i,:]  = mn_matrix[1,first_tp:last_tp]
        
        # variances
        vr_SML[i,:] = vr_matrix[0,first_tp:last_tp]
        vr_RF[i,:]  = vr_matrix[1,first_tp:last_tp]

    else:
        mn_SML[i,:] = mn_matrix[1,first_tp:last_tp]
        mn_RF[i,:]  = mn_matrix[2,first_tp:last_tp]        

        vr_SML[i,:] = vr_matrix[1,first_tp:last_tp]
        vr_RF[i,:]  = vr_matrix[2,first_tp:last_tp]


count_bins = np.arange(0,30,1)

fano_SML, fano_RF, mean_SML, mean_RF, fano_boot_SML, fano_boot_RF,bmeans_SML, bmeans_RF, N_SML, N_RF = dalib.PSTH_meanmatch_twopopulations(mn_SML, 
[... 695 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && for r in Analysis Preprocessing; do git clone -q --filter=blob:limit=2m https://github.com/nurminenlab/$r $r; (cd $r; git log -1 --format="$r %H %ad"; git ls-files | grep -v npy | head -60); done; curl -s https://api.github.com/users/nurminenlab/repos?per_page=100 | grep '"full_name"'
cd Analysis && for f in ROG doubleROG meanvar_PSTH PSTH_meanmatch_twopopulations mean_match_FA bootstrapped_p_for_sampled outlier select_data mean_match; do echo "=== $f"; F=$(grep -ln "def $f(" $(git ls-files | grep 'data_analysislib.py$') ); awk -v f="def $f(" 'index($0,f)==1{p=1;print;next} p&&/^def /{p=0} p' $F; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -rn "binWidth\|neuralTraj(\|kernSD\|xDim" --include=*.m . | head -30; sed -n 25,130p MU-analysis/1-PaperFigures/Figure2A_RFnormalized_size.py; diff SU-analysis/3-Preprocessing/extract-paramsTable-fano-nolaser-SU-fitSI-selection.py MU-analysis/3-Preprocessing/extract-paramsTable-fano-nolaser-MUonly.py | head -120; cat SU-analysis/1-PaperFigures/Figure2G.py | head -60; sed -n 1,80p SU-analysis/1-PaperFigures/Figure2-figure-supplement-3A-examples.py
```

```
./MU-analysis/4-DisorganizedOldFiles/do_FA.m:62:            results = neuralTraj(rindx,D);
./MU-analysis/4-DisorganizedOldFiles/save_FA_covariances.m:41:            results = neuralTraj(rindx,D);
./MU-analysis/4-DisorganizedOldFiles/do_FA_real.m:91:            results = neuralTraj(rindx,D);
./MU-analysis/4-DisorganizedOldFiles/do_FA_real.m:98:            bsl_results = neuralTraj(rindx,D_bsl);
./MU-analysis/1-PaperFigures/Figure4ABC_covariances.m:41:            results = neuralTraj(rindx,D);
./MU-analysis/3-Preprocessing/do_FA.m:97:            results = neuralTraj(rindx,D,1);
./MU-analysis/3-Preprocessing/do_FA.m:105:            bsl_results = neuralTraj(rindx,D_bsl);
./MU-analysis/3-Preprocessing/do_FA_extract_eigenvalues.m:100:            results = neuralTraj(rindx,D,size(D(1).spikes,1));
./MU-analysis/3-Preprocessing/do_FA_extract_eigenvalues.m:108:            bsl_results = neuralTraj(rindx,D_bsl,size(D(1).spikes,1));
./MU-analysis/3-Preprocessing/do_FA_crossvalidate_FAdimension.m:91:    %             bsl_results = neuralTraj(rindx,D_bsl);
./MU-analysis/3-Preprocessing/plot_amplification_example_rasters.m:101:    %             bsl_results = neuralTraj(rindx,D_bsl);
./SU-analysis/1-PaperFigures/Figure4ABC_covariances.m:41:            results = neuralTraj(rindx,D);
./SU-analysis/3-Preprocessing/do_FA.m:91:            results = neuralTraj(rindx,D);
./SU-analysis/3-Preprocessing/do_FA.m:98:            bsl_results = neuralTraj(rindx,D_bsl);
first_tp  = 450
last_tp   = first_tp + anal_duration
bsl_begin = 120
bsl_end   = bsl_begin + anal_duration

count_window = 100
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "Reader\|p_relation\|geometric" -r docs/*.md | head; sed -n 1,20p claims/athalye-2023.yaml; python -c "import yaml,jsonschema;print('ok')"; curl -s "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.hqbzkh1x4" | python -c "import sys,json,re;d=json.load(sys.stdin);print(d.get('title'));print(re.sub('<[^>]+>',' ',d.get('abstract') or ''));print(re.sub('<[^>]+>',' ',d.get('methods') or '')[:3000])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; git clone -q --filter=blob:limit=1m https://github.com/nurminenlab/utils utils; for r in Preprocessing utils code; do (cd $r; echo "== $r"; git log --all --name-only --format= | sort -u | grep -i -E "analysislib|ROG|mean.?match|neuralTraj"; grep -rlE "def (ROG|doubleROG|meanvar_PSTH|mean_match|PSTH_meanmatch)" . --include=*.py); done
cd Preprocessing; cat ExtractSpikeCountsRasters_nolaser.m | head -170; cat MUA2Pytable_macaque.py | head -190; grep -n "layer\|penet" ../code/README.md | head; ls ../code ../code/MU-analysis; cat ../code/penetrationinfo_macaque.csv 2>/dev/null | head -3
```

```
== Preprocessing
== utils
== code
FA-meanmatched.py
MU-analysis/4-DisorganizedOldFiles/FA-meanmatched.py
MU-analysis/4-DisorganizedOldFiles/PaperFigures/Figure2_meanmatchedFF-G-newstyle.py
MU-analysis/4-DisorganizedOldFiles/PaperFigures/Figure2_meanmatchedFF-G.py
MU-analysis/4-DisorganizedOldFiles/PaperFigures/Figure2_meanmatchedFF-IG-newstyle.py
MU-analysis/4-DisorganizedOldFiles/PaperFigures/Figure2_meanmatchedFF-IG.py
MU-analysis/4-DisorganizedOldFiles/PaperFigures/Figure2_meanmatchedFF-SG-newstyle.py
MU-analysis/4-DisorganizedOldFiles/PaperFigures/Figure2_meanmatchedFF-SG.py
MU-analysis/4-DisorganizedOldFiles/test_meanmatch.py
MU-analysis/DisorganizedDevelopmentFiles/FA-meanmatched.py
MU-analysis/DisorganizedDevelopmentFiles/PaperFigures/Figure2_meanmatchedFF-G-newstyle.py
MU-analysis/DisorganizedDevelopmentFiles/PaperFigures/Figure2_meanmatchedFF-G.py
MU-analysis/DisorganizedDevelopmentFiles/PaperFigures/Figure2_meanmatchedFF-IG-newstyle.py
MU-analysis/DisorganizedDevelopmentFiles/PaperFigures/Figure2_meanmatchedFF-IG.py
MU-analysis/DisorganizedDevelopmentFiles/PaperFigures/Figure2_meanmatchedFF-SG-newstyle.py
MU-analysis/DisorganizedDevelopmentFiles/PaperFigures/Figure2_meanmatchedFF-SG.py
MU-analysis/DisorganizedDevelopmentFiles/test_meanmatch.py
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis; sed -n 130,608p 1-PaperFigures/Figure2A_RFnormalized_size.py | grep -v "ax\.\|plt\." | head -230; sed -n 40,120p 3-Preprocessing/do_FA_crossvalidate_FAdimension.m; sed -n 340,400p 3-Preprocessing/prepare_amplification_analysis_division.py; tail -20 3-Preprocessing/prepare_amplification_analysis_division.py
```

```
indx += 1
        q_indx += 1
    
# loop G units
q_indx = 0
for unit in list(G_mn_data.keys()):
    # loop diams
    mn_mtrx = G_mn_data[unit]
    vr_mtrx = G_vr_data[unit]

    for stim in range(mn_mtrx.shape[0]):
        fano = np.mean(vr_mtrx[stim,first_tp:last_tp][0:-1:count_window] / ( eps + mn_mtrx[stim,first_tp:last_tp][0:-1:count_window]))
        FR   = np.mean(mn_mtrx[stim,first_tp:last_tp],axis=0)    
        bsl_FF = np.mean(vr_mtrx[stim,bsl_begin:bsl_end][0:-1:count_window] / (eps  + mn_mtrx[stim,bsl_begin:bsl_end][0:-1:count_window]))
        bsl_FR = np.mean(mn_mtrx[stim,bsl_begin:bsl_end],axis=0)
                
        if mn_mtrx.shape[0] == 18:
            diam = diams[stim+1]
        else:
            diam = diams[stim]
[... 359 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis; for f in SG G IG; do echo "== $f"; grep -n "unit \|unit=\|first_tp\|anal_dur\|bsl_\|MUdatfile =\|nboots\|count_window *=" 1-PaperFigures/Figure1_examples_$f.py | head -30; done; grep -n "FF_sup_magn" 3-Preprocessing/generate_quencher_DF.py; grep -n "first_tp *=\|anal_duration *=\|bsl_begin *=" -r 1-PaperFigures 3-Preprocessing | sort -u; sed -n 1,80p 1-PaperFigures/Figure3A.py; cat 1-PaperFigures/Figure4ABC-rasters.py | head -60; cat ../penetrationinfo_macaque.csv; cat README.md | head -20
```

```
== SG
20:MUdatfile = 'selectedData_MUA_lenient_400ms_macaque_July-2020.pkl'
50:anal_duration = 400
51:first_tp  = 450
52:last_tp   = first_tp + anal_duration
53:bsl_begin = 120
54:bsl_end   = bsl_begin + anal_duration
56:fano_PSTH_first_tp = 300
62:count_window = 100
63:nboots = 3000
65:unit = 71
73:FR_boot   = np.nan * np.ones((nboots,mn_mtrx.shape[0]))
74:fano_boot = np.nan * np.ones((nboots,mn_mtrx.shape[0]))
75:fano_PSTH_RF = np.nan * np.ones((nboots,data[unit][cont]['spkR_NoL'][:,0,:].shape[1] - fano_PSTH_first_tp))
86:    fano[stim] = np.mean(vr_mtrx[stim,first_tp:last_tp][0:-1:count_window] / (eps + mn_mtrx[stim,first_tp:last_tp][0:-1:count_window]))
87:    FR[stim]   = np.mean(mn_mtrx[stim,first_tp:last_tp],axis=0)/(count_window/1000)
99:                                                                                            nboots=nboots)
102:    fano_boot[:,stim] = np.mean(np.divide(vari_PSTH_booted[:,fano_PSTH_first_tp:last_tp], 
103:                                (eps + mean_PSTH_booted[:,fano_PSTH_first_tp:last_tp])),axis=1)
104:    FR_boot[:,stim] = np.mean(mean_PSTH_booted[:,first_tp:last_tp],axis=1)/(count_window/1000)
[... 329 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/MU-analysis; head -90 1-PaperFigures/Figure3-figure-supplement-2-new.py; head -60 1-PaperFigures/Figure3-figure-supplement-1.py; cat 3-Preprocessing/plot_cross_validated_RMSE_leave_neuron_out.m; sed -n 1,130p 1-PaperFigures/Figure2A.py; sed -n 20,120p 1-PaperFigures/Figure5A.py; sed -n 60,130p ../SU-analysis/1-PaperFigures/Figure2G.py
```

```
import sys
import numpy as np
import pickle as pkl
import matplotlib.pyplot as plt
sys.path.append('C:[removed: a home directory path]/Desktop/code/Analysis/')
import data_analysislib as dalib
import statsmodels.api as sm
from statsmodels.formula.api import ols
from matplotlib.backends.backend_pdf import PdfPages

S_dir = 'C:[removed: a home directory path]/Desktop/CorrelatedVariability/results/MU-figures/more-amplifiers/'
F_dir = 'C:[removed: a home directory path]/Desktop/AnalysisScripts/VariabilitySizeTuning/variability-sizetuning-analysis/MU-analysis/2-PrecomputedAnalysis/GPFA-long-rasters/'
penetration  = 'MK374P2'

nboots = 3000
bsl_begin = 250
eps = 0.0000001

# load the data
with open(F_dir + 'layers_'+penetration+'.npy','rb') as f:
[... 426 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p gp && cd gp; for u in https://users.ece.cmu.edu/~byronyu/software/gpfa_v0203.tgz https://users.ece.cmu.edu/~byronyu/software/gpfa.tgz; do curl -sL -m 60 -o x.tgz -w "%{http_code} %{size_download} $u\n" $u; done; file x.tgz; tar tzf x.tgz 2>/dev/null | head -50; curl -s "https://api.github.com/search/repositories?q=gpfa+matlab" | grep full_name | head -20; curl -s "https://api.github.com/search/repositories?q=nurminenlab+OR+gpfa_v0203" | grep full_name | head; sed -n 215,300p ../code/MU-analysis/4-DisorganizedOldFiles/PaperFigures/Figure2_meanmatchedFF-SG.py | head -5; sed -n 1,175p ../code/MU-analysis/4-DisorganizedOldFiles/test_meanmatch.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; timeout 40 git clone -q --depth 1 --filter=blob:limit=300k https://github.com/karthikcl2590/NeuralTraj nt; cd nt; git log -1 --format=%H; F=$(git ls-files | grep -E 'neuralTraj.m$|getSeq.m$|twoStageEngine.m$'); echo "$F"; grep -nE "binWidth|useSqrt|kernSD|xDim|sqrt|method" $F | head -70
```

```
37513cdc2f323d123d5d8f9555d285b97a445e44
core_twostage/twoStageEngine.m
neuralTraj.m
util/getSeq.m
core_twostage/twoStageEngine.m:5:% Extract neural trajectories using a two-stage method.
core_twostage/twoStageEngine.m:21:% xDim          - state dimensionality (default: 3)
core_twostage/twoStageEngine.m:22:% binWidth      - spike bin width in msec (default: 20)
core_twostage/twoStageEngine.m:23:% kernSDList    - vector of Gaussian smoothing kernel widths to run
core_twostage/twoStageEngine.m:29:  xDim          = 3;
core_twostage/twoStageEngine.m:30:  binWidth      = 20; % in msec
core_twostage/twoStageEngine.m:31:  kernSDList    = 20:5:80; % in msec
core_twostage/twoStageEngine.m:34:  for k = 1:length(kernSDList)
core_twostage/twoStageEngine.m:35:    fprintf('Performing ''smooth and %s'' with kernSD=%d...\n',... 
core_twostage/twoStageEngine.m:36:    upper(typ), kernSDList(k));
core_twostage/twoStageEngine.m:41:    kern(k).kernSD   = kernSDList(k);
core_twostage/twoStageEngine.m:46:      kern(k).seqTrain(n).y = smoother(seqTrain(n).y, kernSDList(k), binWidth);    
core_twostage/twoStageEngine.m:52:      kern(k).seqTest(n).y = smoother(seqTest(n).y, kernSDList(k), binWidth);
core_twostage/twoStageEngine.m:64:      [estParams, LL] = fastfa(Y, xDim, 'typ', typ, extraOpts{:});
core_twostage/twoStageEngine.m:76:      pcScores(:,1:xDim)', 'xpost');  
core_twostage/twoStageEngine.m:78:      kern(k).estParams.L = pcDirs(:, 1:xDim);
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 1,75p MU-analysis/1-PaperFigures/Figure5A-RFnormed.py | grep -n "geo_mean\|norm"; grep -n "geo_mean *=" -r MU-analysis/1-PaperFigures; grep -n "FF_sup'\]\|query\|ttest" MU-analysis/1-PaperFigures/Figure2F.py; cat MU-analysis/1-PaperFigures/Figure5CD-scatterplots.py | head -5; sed -n 1,60p MU-analysis/3-Preprocessing/extract-unit-penetration.py
```

```
19:geo_mean = False
MU-analysis/1-PaperFigures/Figure2A_RFnormalized_size.py:18:geo_mean = True
MU-analysis/1-PaperFigures/Figure5A-RFnormed.py:19:geo_mean = False
19:quencher_DF.groupby(['layer','FF_sup']).size().groupby(level=0).apply(lambda x: 100 * x / x.sum()).unstack().plot(kind='bar', stacked=True, ax=ax,color=['red','grey','blue'])
26:print(quencher_DF.groupby(['FF_sup']).size() / len(quencher_DF))
29:print(quencher_DF.groupby(['FF_sup']).size())
32:print(quencher_DF.groupby(['layer','FF_sup']).size().groupby(level=0).apply(lambda x: 100 * x / x.sum()))
49:FAC = quencher_DF.query('FF_sup == "facilitator"')
50:SUP = quencher_DF.query('FF_sup == "suppresser"')
52:print(sts.ttest_ind(FAC['FF_sup_magn'],SUP['FF_sup_magn'].abs()))
import matplotlib.pyplot as plt
import pandas as pd
import scipy.stats as sts
import seaborn as sns
import statsmodels.api as sm
# extract and save penetration for each unit

import pandas as pd
import numpy as np

[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/nurminen-2026.yaml <<'EOF'
# Claims for Nurminen, Bijanzadeh & Angelucci (2026), "Size tuning of neural response variability in
# laminar circuits of macaque primary visual cortex", eLife, doi:10.7554/elife.86334.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: the version of record (PMC12931924, JATS XML flattened, paper/10.7554-elife.86334.txt),
# with Materials and methods, all figure and figure-supplement legends, and Appendix 1
# (Supplementary methods and Supplementary results). No PDF was supplied, so no figure was looked
# at. Only the title and description of the Dryad dataset were read.
#
# Code read: https://github.com/nurminenlab/variability-sizetuning-analysis at commit
# 056d7f846c09ed83bdd0173a294c8205aa68ef72 (2026-02-20). MU-analysis and SU-analysis each hold
# figure scripts (1-PaperFigures) and preprocessing (3-Preprocessing). Script names below are from
# MU-analysis unless SU is written. Its README sends the reader to
# https://github.com/nurminenlab/Preprocessing (read at commit
# c9f57d9fbecdcda7135a6e6c322081d50ad7294b) for the trial rasters. The scripts call a helper library,
# data_analysislib (github.com/nurminenlab/Analysis), which could not be reached: it is not among the
# lab's public repositories. It holds the ratio-of-Gaussians functions, the sliding-window
# variance, the mean matching and the outlier rule, so those are known only from the paper's words
# and from how they are called. The repository also holds precomputed results (2-PrecomputedAnalysis);
# they are derived from the data and were not opened. One script (SU Figure2Gii.py) carries a pasted
# output in a comment, which was seen; it is named at the claim it touches.
#
# Data the paper used.
# - Two sufentanil-anesthetized, paralyzed adult Macaca fascicularis (1 male, 1 female), named MK366
#   and MK374 in the code. 24-channel V-Probes, 100 um spacing, perpendicular to V1 at 4 to 8 degrees
#   eccentricity. Five penetrations, three in one animal and two in the other. In the code they are
#   MK366 P1, P3 and P8 and MK374 P1 and P2; the penetration list has P11 for MK366 where the
#   analysis has P1, because the table's penetration column keeps two characters.
# - Size tuning. Drifting gratings, 100% contrast, 500 ms on and 750 ms off, 21 to 51 trials per
#   diameter. The code lists 19 diameters: 0.1, 0.2, 0.4, 0.5, 0.6, 0.8, 1, 1.2, 1.5, 1.8, 2, 2.4, 3,
#   3.5, 5, 10, 15, 20 and 26 degrees. MK366 P3 has no 0.1 degree grating.
# - Multi-units (MUs): threshold crossings at 4 times the background noise. 82 MUs, 31 supragranular
#   (SG), 15 granular (G, layer 4C) and 36 infragranular (IG). Single units (SUs): 60, Kilosort and
#   Phy, 35 SG, 24 IG and 1 G.
# - Variables: spike times per unit aligned to stimulus onset, diameter, trial, penetration, animal,
#   layer. Layers come from current source density of the LFP; the README says the data folders
#   include the authors' layer borders.
#
# Shared method, cited by number in the criteria.
# - M1, MU selection (Methods, MU selection). The best diameter evokes at least 3 spikes above
#   spontaneous activity, counted 50 to 350 ms after onset, and spike counts depend on diameter by a
#   one-way ANOVA at p < 0.05. The Methods do not say when spontaneous activity was counted; the code
#   counts it 100 to 500 ms after stimulus offset. Variant from the code: counts 50 to 450 ms after
#   onset. The expected sample is 82 MUs (31 SG, 15 G, 36 IG); the count obtained is reported.
# - M2, Fano-factor (Methods, Fano-factor). Spike-count variance over trials divided by the mean
#   count plus 0.0000001, 50 to 450 ms after onset. The Methods do not say the count window. The
#   Figure 1 legend and the code use 100 ms windows, and the code averages the ratio over the four
#   windows that do not overlap, so that is followed. Variants: one count over the whole 400 ms, and
#   the average over 50 to 350 ms, which the Figure 1 legend gives. The variance is the
#   population variance (code, numpy default).
# - M3, baseline (Methods, Fano-factor). The same measure from -400 to 0 ms, averaged over all
#   diameters (code). Variant: the code's window, which by its indices runs from -280 to 120 ms and so
#   takes in the start of the stimulus.
# - M4, fits and sizes (Methods, Function fitting). Mean firing rate against diameter is fitted per
#   unit with a ratio of Gaussians (Cavanaugh et al. 2002), parameters not negative, least squares.
#   Fano-factor against diameter is fitted with the sum of two ratio-of-Gaussians functions with
#   independent parameters, by basin hopping (code: seed 1234, 1000 iterations, L-BFGS-B, bounds
#   (0.0001, 1), (1, 30), (0.0001, 30), (0.0001, 30), (0.0001, 100), (0, 100) three times, and two
#   without an upper bound). Curves are read at 1000 log-spaced diameters from the smallest tested to
#   26 degrees (code). RF diameter is the peak of the firing-rate curve; 2, 4 and 8 times RF are the
#   nearest points of that grid. OPEN: the code fits five parameters per function, one more than two
#   widths and two gains, and its library is not public. Readings: (a) the fifth is an additive
#   offset; (b) no offset, four parameters. The code left out one MU it could not fit (its unit 72),
#   which may be why Figure 2C has 14 G units; a unit whose fit fails is left out and reported.
# - M5, per-neuron surround diameter (Methods, Function fitting, paragraph 2). "The smallest stimulus
#   diameter, larger than the RF size, at which the slope of the fitted size-tuning function was at
#   least 10% higher than the minimum slope". OPEN, two readings: (a) the slope has risen by 10% of
#   the minimum slope's size, to 0.9 times it; (b) the code's, the slope has recovered to 0.1 times
#   the minimum. In both the search starts at the diameter of the steepest fall (code).
# - M6, bootstrap test of a median change (Methods, Fano-factor, paragraph 2). The per-unit changes
#   are shifted to a median of zero and resampled 9999 times with replacement; p is the
#   proportion of resampled medians beyond the observed median, in its direction (one-sided, as the
#   code and the Results give it).
# - M7, percent change. 100 * (FF(size) - FF(RF)) / FF(RF) from the fitted curves, and for Figure 2C
#   100 * (FF(RF) / FF(baseline) - 1) (code Figure2CDEF.py). The MU with a 564% change at 26 degrees is
#   left out of Figure 2F, as the Results say; the code drops changes above 300% there and for the
#   panels it computes after it (2D and 2E), which is a variant.
# - M8, significant change from baseline in one unit (Methods, Fano-factor, paragraph 3). At each
#   diameter the difference between Fano-factor and baseline is resampled 3000 times over trials and
#   shifted to a mean of zero; a difference above its 95th percentile is a significant increase, one
#   below the 5th a significant decrease. Here the tested diameters are used, not the fits (code
#   prepare_amplification_analysis_division.py). Variants from the code: only the stimulus Fano-factor is
#   resampled, and the analysis window is 300 ms.
# - M9, significant change from RF to surround in one unit. The Results say "as determined by
#   bootstrapping; see Methods", and the Methods describe only M8, so the code is followed
#   (generate_quencher_DF.py). Fano-factor at the tested diameter with the highest rate against that at
#   26 degrees; both are resampled 3000 times over trials, their difference is centred, and
#   the observed difference is significant outside the 5th to 95th percentiles.
# - M10, Factor Analysis (Results, Layer-dependent size tuning of network variability, paragraph 3;
#   Methods, Factor Analysis). One factor, fitted per penetration, layer and diameter with the
#   toolbox of Yu et al. 2009; shared variance of a unit is the diagonal of L * L'. OPEN, the counts
#   that enter: the Methods say "A 300-ms window was used" and speak of trial-to-trial counts; the code
#   takes 50 to 450 ms and divides the fitted mean by 0.08 to get a rate, so bins of 80 ms. Whether
#   counts were square-root transformed is not said; it is the toolbox's default (read in a public
#   copy, github.com/karthikcl2590/NeuralTraj, commit 37513cd), and the authors' modified call is not
#   public. Readings: (a) one count per trial, 50 to 350 ms; (b) 80 ms bins from 50 to 450 ms, all bins
#   and trials pooled, with the toolbox's Gaussian smoothing of 20 ms; each (i) without and (ii)
#   with the square root. Baseline shared variance uses the same reading on the time before onset
#   (the last 300 ms, or -400 to 0 ms), averaged over diameters (code). Units are those of M1; the code
#   also asks for a suppression index above 0.05, a variant. Fits and sizes are as M4 and M5, with
#   two summed ratio-of-Gaussians functions for shared variance.
# - M11, mean matching (Appendix 1, Mean-matched Fano-factor analysis). For two diameters, at each
#   time step, units are binned by mean count (code: 100 ms window, bins of 1 spike) and units are
#   removed at random from the fuller condition until each bin holds as many in both; Fano-factors of the
#   remaining units are averaged; 9999 repeats (code: 1000), each averaged over 50 to 450 ms. Diameters are
#   the tested ones nearest to RF, 2 and 4 times RF (code). The p-value is a bootstrap test of the
#   difference in means with both samples drawn from one distribution; the code pools the repeated
#   means and draws, 1000 times, two samples of n, n being the average number of matched units.
# - M12, medians with a printed 99% interval. The tolerance is that interval, which is not symmetric, so
#   it is given in the criterion and not as a number. The interval is a bootstrap of the median (code: scipy
#   bootstrap, its default method).
#
# How outcomes are read, unless a criterion says otherwise. A tolerance is the standard error or
# standard deviation the paper prints with the value, else 10%. Reproduced: every direction and test
# named in the criterion comes out as the paper has it, and the expected values are within tolerance.
# Partially reproduced: the directions and tests hold but an expected value misses, or they hold in
# some of the layers or comparisons named and not all. Not reproduced: none does. Where M4, M5
# or M10 leaves readings open, each is run, and the protocol's rule for open details applies: the
# outcome is the one they all give, or else that of the best supported reading, marked as resting on an
# assumption. A claim of absence is judged on the paper's test alone.
schema_version: 2
paper: doi:10.7554/elife.86334
claims:
- id: fig1-example-units
  statement: In three example MUs Fano-factor falls as the grating grows to fill the RF. Beyond the RF it
    rises in the SG unit, stays the same in the G unit, and in the IG unit falls further at about twice
    the RF and returns to about its RF value for larger gratings.
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    1; Figure 1A to 1C
  quote: >-
    For all three example units, the Fano-factor decreased as the stimulus diameter was increased to
    fill the RF of the recorded neurons. However, for the SG layer MU ( Figure 1A ), increasing the
    stimulus diameter beyond the RF boundaries increased Fano-factor ... In contrast, increasing the
    stimulus diameter beyond the RF boundaries did not affect Fano-factor for the G layer MU
  criterion: >-
    The paper gives no test and names the units only by layer; the code calls them units 71 (SG), 51 (G)
    and 75 (IG) of its own list (Figure1_examples_SG.py, _G.py, _IG.py), and the IG unit's RF is 0.5
    degrees (Results). The claim can be tested only if those units can be identified in the dataset.
    Fano-factor per M2 but averaged over 50 to 350 ms (Figure 1 legend), against tested diameter, with
    errors from 3000 bootstrap resamples of trials (code; the legend shows their standard deviation).
    Reproduced when in all three units Fano-factor is lower at the RF than at the smallest diameter,
    and at 26 degrees against the RF it is higher in the SG unit by more than the bootstrapped
    standard deviations, and within them in the G and IG units, with the IG unit lower at twice the RF
    than at the RF. Reading the comparison against the printed error bars is this file's rendering of the
    legend, as the paper describes the units in words only.
- id: fig2a-fano-falls-to-rf
  statement: In SG, G and IG layers, enlarging the grating up to the RF diameter progressively decreases
    the population's normalized Fano-factor and increases its firing rate.
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    2; Figure 2A
  quote: >-
    In SG ( n = 31 MUs), G ( n = 15 MUs), and IG ( n = 36 MUs) layers, increasing the stimulus size up to
    the RF diameter progressively decreased Fano-factor and increased firing rate.
  criterion: >-
    M1, M2 and M4. Per MU, diameter, Fano-factor and rate are divided by their values at the RF diameter
    (Figure 2A legend), the tested diameters are assigned to the nearest normalized size, and units are
    averaged per layer, by geometric mean for Fano-factor and arithmetic mean for rate (code
    Figure2A_RFnormalized_size.py, sizes 0.25, 0.5, 0.75 and 1 up to the RF; the code takes as RF the tested
    diameter nearest to the fitted peak). The paper reports no test here. Reproduced when in every layer
    the averaged Fano-factor falls and the averaged rate rises at each step from 0.25 to 1. Partially
    reproduced when both hold from the smallest size to the RF in every layer but some step between
    does not follow, or when they hold in one or two layers.
- id: fig2a-surround-suppression
  statement: Firing rate decreases in all layers as the grating grows beyond the RF, and this surround
    suppression is strongest in SG layers.
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    3; Figure 2A
  quote: >-
    as the stimulus size was increased beyond that of the RF diameter, firing rate decreased across all
    layers, and this suppression was strongest in the SG layers
  criterion: >-
    M1 and M4. The strength of suppression is the suppression index of the Methods, (R at RF - R at 26
    degrees) / R at RF, from the fitted rate curves. The paper gives no per-layer number or test for
    this sentence, and does not say how a layer is summarized. Readings: (a) the mean index over the MUs
    of a layer; (b) the averaged normalized rate at the largest size of Figure 2A. Reproduced when the
    averaged normalized rate at the largest size is below 1 in every layer and suppression is
    largest in SG. Partially reproduced when the rate falls in every layer but SG is not the largest.
- id: fig2b-sg-fano-rises-beyond-rf
  statement: In SG layers Fano-factor is lowest for a grating matched to the RF and is significantly
    higher at 2, 4 and 8 times the RF diameter and at 26 degrees, where it is highest.
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    5; Figure 2B
  quote: >-
    in SG layers, Fano-factor at 4xRF diameter, 8xRF diameter, and 26° diameter was significantly higher
    than Fano-factor at a stimulus size matching the RF diameter (one sample t -test, p < 0.05). Moreover,
    the Fano-factor for a stimulus twice the RF diameter was significantly higher than the value measured
    at the RF diameter (one sample t -test, p = 0.015).
  statistics:
  - about: SG Fano-factor at 4xRF, 8xRF and 26 degrees against RF
    test: one sample t-test
    p: 0.05
    p_relation: "<"
    n: 31 SG MUs
  - about: SG Fano-factor at 2xRF against RF
    test: one sample t-test
    p: 0.015
    n: 31 SG MUs
  criterion: >-
    M1, M2 and M4. Per MU the fitted Fano-factor at each size divided by that at the RF, tested against 1
    with a two-sided one-sample t-test on the ratios (code Figure2B_geomean.py), without correction.
    Reproduced when all four sizes have p < 0.05 with a mean ratio above 1, and among the six sizes
    of Figure 2B the geometric mean over MUs (Results) is lowest at the RF and, of the sizes above
    the RF, highest at 26 degrees. Partially reproduced when one to three of the four tests hold. A variant
    tests the log ratios, as the paper does for single units.
- id: fig2b-ig-minimum-at-2rf
  statement: In IG layers Fano-factor is lowest at twice the RF diameter, where it is significantly below
    its value at the RF, and at 4 and 8 times the RF and at 26 degrees it does not differ from the RF
    value.
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    6; Figure 2B
  quote: >-
    In IG layers, the Fano-factor reached its minimum at a stimulus twice the RF diameter, that is
    extending into the near surround. Fano-factor at 2xRF diameter was significantly lower than Fano-factor
    for a stimulus matching the RF diameter (one sample t -test, p = 0.019) and Fano-factors at 4xRF
    diameter, 8xRF diameter, and 26° diameter were not significantly different from Fano-factor for a
    stimulus the size of the RF (one sample t -test, p > 0.45).
  statistics:
  - about: IG Fano-factor at 2xRF against RF
    test: one sample t-test
    p: 0.019
    n: 36 IG MUs
  - about: IG Fano-factor at 4xRF, 8xRF and 26 degrees against RF
    test: one sample t-test
    p: 0.45
    p_relation: ">"
    n: 36 IG MUs
  criterion: >-
    Same measure and test as fig2b-sg-fano-rises-beyond-rf, on IG MUs. Reproduced when the geometric mean is
    lowest at 2xRF of the six sizes, the ratio at 2xRF is below 1 at p < 0.05, and the three larger
    sizes have p of 0.05 or more. Partially reproduced when the decrease at 2xRF is significant but one of
    the other parts fails. Not reproduced when the decrease at 2xRF is not significant.
- id: fig2b-g-no-surround-effect
  statement: In G layers Fano-factor falls as a small grating grows to the RF size and does not change
    significantly for larger gratings.
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    7; Figure 2B
  quote: >-
    In G layers, the Fano-factor decreased as a small stimulus was increased to fill the RF size and did not
    change significantly for larger stimuli (one-sample t -test, p > 0.19). Fano-factor for a stimulus
    twice the RF size was also not significantly different from Fano-factor for a 26° diameter stimulus (p =
    0.16, t -test).
  statistics:
  - about: G Fano-factor at sizes above the RF against RF
    test: one-sample t-test
    p: 0.19
    p_relation: ">"
    n: 15 G MUs
  - about: G Fano-factor at 2xRF against 26 degrees
    test: t-test
    p: 0.16
    n: 15 G MUs
  criterion: >-
    Same measure and test as fig2b-sg-fano-rises-beyond-rf, on G MUs. A claim of absence, judged on the
    paper's tests. Reproduced when 2, 4 and 8 times RF and 26 degrees each have p of 0.05 or more against 1,
    and an independent two-sample t-test of the ratios at 2xRF against those at 26 degrees (the code's
    choice; the text says t-test) has p of 0.05 or more. Not reproduced when any is significant. The mean
    ratios are given either way, as is the ratio at the smallest size (0.1 or 0.2 degrees), which
    the paper says is above 1 without a test.
- id: fig2c-rf-stimulus-quenches
  statement: A grating matched to the RF reduces Fano-factor below the pre-stimulus baseline in all
    layers (median change SG -34.4%, G -24.3%, IG -13.7%).
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    8; Figure 2C
  quote: >-
    In all layers, presentation of visual stimuli in the RF significantly reduced Fano-factor relative to
    baseline (bootstrap test p < 0.03; median ± bootstrapped s.e. SG: –34.4 ± 7.55%, n = 31; G: –24.3 ±
    7.84%, n = 14; IG: –13.7 ± 5.99%, n = 36).
  statistics:
  - about: median percent change from baseline, each layer
    test: bootstrap test
    p: 0.03
    p_relation: "<"
    n: 31 SG, 14 G and 36 IG MUs
  expected:
  - quantity: SG median change in Fano-factor, RF-sized grating against baseline
    value: -34.4
    tolerance: 7.55
    unit: "%"
  - quantity: G median change in Fano-factor, RF-sized grating against baseline
    value: -24.3
    tolerance: 7.84
    unit: "%"
  - quantity: IG median change in Fano-factor, RF-sized grating against baseline
    value: -13.7
    tolerance: 5.99
    unit: "%"
  criterion: >-
    M1 to M4, M6 and M7. Reproduced when the median change is below zero at p < 0.05 by M6 in every layer
    and the three medians are within tolerance. Partially reproduced when the tests hold in every layer and a
    median misses, or when one or two layers hold.
- id: fig2c-sg-quenched-more-than-ig
  statement: The reduction of Fano-factor by an RF-sized grating is larger in SG than in IG layers, and
    does not differ between the other pairs of layers.
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    8; Figure 2C
  quote: >-
    The median percent change in Fano-factor was significantly different in SG layers compared to IG layers
    (bootstrap test against the null hypothesis that the medians are equal: p = 0.024), but was not
    significantly different between the other layers (bootstrap test p > 0.25).
  statistics:
  - about: SG against IG
    test: bootstrap test of equal medians
    p: 0.024
    n: 31 SG and 36 IG MUs
  - about: SG against G, and G against IG
    test: bootstrap test of equal medians
    p: 0.25
    p_relation: ">"
    n: 31 SG, 14 G and 36 IG MUs
  depends_on:
  - fig2c-rf-stimulus-quenches
  criterion: >-
    The per-MU changes of fig2c-rf-stimulus-quenches. From the code (Figure2CDEF.py), each layer's changes are
    shifted to a median of zero, medians of 9999 resamples are taken, and p is the proportion of absolute
    differences between two layers' resampled medians above the observed absolute difference. For G
    against IG the code uses the SG and IG resamples by mistake; the G and IG ones are used here, and the
    code's version is a variant. Reproduced when SG against IG has p < 0.05 with SG the more negative
    and the other two pairs have p of 0.05 or more. Partially reproduced when SG against IG holds and
    another pair is also significant.
- id: fig2d-near-surround-lowers-ig
  statement: A grating of twice the RF diameter lowers Fano-factor relative to an RF-sized one in IG
    layers, and does not change it significantly in SG and G layers.
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    8; Figure 2D
  quote: >-
    Whereas in SG and G layers, near-surround stimulation did not significantly change Fano-factor, relative
    to its value for a stimulus matching the RF diameter, in IG layers, the percent change in Fano-factor
    caused by a stimulus in the near surround was significantly different from zero (bootstrap test p =
    0.010).
  statistics:
  - about: IG median change, 2xRF against RF
    test: bootstrap test
    p: 0.01
    n: 36 IG MUs
  criterion: >-
    M1, M2, M4, M6 and M7 at 2xRF. Reproduced when the IG median change is below zero at p < 0.05, more than
    half of the IG MUs have a change below zero (Results, same paragraph), and the SG and G
    medians have p of 0.05 or more. Partially reproduced when IG holds and SG or G is also significant.
    Not reproduced when IG is not significant. The paper prints no median here. Note that for SG the t-test of
    Figure 2B at the same size is significant (p = 0.015, fig2b-sg-fano-rises-beyond-rf) and this
    bootstrap test of the median is not; the two are kept apart.
- id: fig2e-per-neuron-surround
  statement: A grating matched to each unit's own surround diameter changes the median Fano-factor from its
    RF value in IG layers only.
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    8; Figure 2E
  quote: >-
    Only in the IG layers did the median Fano-factor change evoked by stimulating the per-neuron surround
    compared to the Fano-factor evoked by RF stimulation differ significantly from zero (bootstrap test, p =
    0.01; SG and G layers: bootstrap test, p > 0.17).
  statistics:
  - about: IG median change, per-neuron surround against RF
    test: bootstrap test
    p: 0.01
    n: 36 IG MUs
  - about: SG and G median change, per-neuron surround against RF
    test: bootstrap test
    p: 0.17
    p_relation: ">"
    n: 31 SG and 15 G MUs
  criterion: >-
    M1, M2, M4 to M7 at the per-neuron surround diameter, under both readings of M5. Reproduced when the IG
    median has p < 0.05 and the SG and G medians have p of 0.05 or more. Partially reproduced when IG
    holds and SG or G is also significant. The sentence gives no direction for IG; the paragraph's summary and
    the shared discussion say a decrease, so the sign of the median is reported.
- id: fig2f-far-surround-raises-sg
  statement: A 26 degree grating raises Fano-factor relative to an RF-sized one in SG layers (median 17.4%).
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    8; Figure 2F
  quote: >-
    in SG layers, there was a significant increase in Fano-factor as the stimulus involved the ‘far
    surround’ (SG: 17.4 ± 11.3%, bootstrap test median >0: p = 0.04)
  statistics:
  - about: SG median change, 26 degrees against RF
    test: bootstrap test, median > 0
    p: 0.04
    n: SG MUs, one MU with a 564% change removed from the analysis
  expected:
    quantity: SG median change in Fano-factor, 26 degree grating against RF-sized grating
    value: 17.4
    tolerance: 11.3
    unit: "%"
  criterion: >-
    M1, M2, M4, M6 and M7 at 26 degrees. Reproduced when the SG median is above zero at p < 0.05 and within
    tolerance. Partially reproduced when the test holds and the median misses, or when the median is within
    tolerance and p is 0.05 or more. The layer of the removed MU is not stated; the result with it kept
    is a variant.
- id: fig2f-far-surround-g-ig-unchanged
  statement: A 26 degree grating does not significantly change Fano-factor relative to an RF-sized one in G
    layers (median 7.15%) or IG layers (-7.99%).
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    8; Figure 2F
  quote: >-
    In G and IG layers, there was no statistically significant change in Fano-factor (median ± bootstrapped
    s.e. G: 7.15 ± 15.6%, bootstrap test median >0: p = 0.44; IG: –7.99 ± 3.73%, bootstrap test median <0: p =
    0.055).
  statistics:
  - about: G median change, 26 degrees against RF
    test: bootstrap test, median > 0
    p: 0.44
  - about: IG median change, 26 degrees against RF
    test: bootstrap test, median < 0
    p: 0.055
  expected:
  - quantity: G median change in Fano-factor, 26 degree grating against RF-sized grating
    value: 7.15
    tolerance: 15.6
    unit: "%"
  - quantity: IG median change in Fano-factor, 26 degree grating against RF-sized grating
    value: -7.99
    tolerance: 3.73
    unit: "%"
  criterion: >-
    Same measure as fig2f-far-surround-raises-sg. A claim of absence, judged on the paper's one-sided tests
    (G above zero, IG below zero). Reproduced when both have p of 0.05 or more and both medians are within
    tolerance; partially reproduced when both tests agree and a median misses, or one layer agrees;
    not reproduced when both are significant. IG is close to the threshold in the paper (p = 0.055), so the
    p-value is reported with the spread over 10 seeds of the bootstrap and of the fit.
- id: fig2def-units-vary-in-every-layer
  statement: In every layer individual MUs show increases, decreases or no change of Fano-factor with
    surround stimulation, and SG layers hold a larger proportion of MUs whose Fano-factor increases with
    far-surround stimulation than the other layers.
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    9; Figure 2D to 2F
  quote: >-
    in all layers, individual MUs showed a variety of changes, including increases, decreases, or no change
    in Fano-factor, regardless of whether the near surround, the per-neuron surround, or the entire far
    surround (26° diameter stimulus) was stimulated ... the SG layers contained a larger proportion of MUs
    with far-surround-induced increases in Fano-factor than the other layers, but such units were present in
    all layers
  criterion: >-
    M1, M2 and M9, which sorts each MU into increase, decrease or no change; for the near and per-neuron
    surround the code uses the tested diameter nearest to 2xRF and to the M5 diameter. The paper gives no
    counts per layer. Reproduced when at 26 degrees every layer has MUs with an increase, with a decrease and
    with neither, and the proportion with an increase is highest in SG. Partially reproduced when SG has the
    highest proportion and a class is empty in some layer, or the reverse. The proportions for the other two
    sizes are reported, and so is the version that reads increase and decrease as the sign of the percent
    change in Figure 2F.
- id: fig2g-size-at-lowest-fano
  statement: The median diameter at which Fano-factor is lowest is 1.14 times the RF diameter in SG, 1.80 in
    G and 1.90 in IG layers.
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    10; Figure 2G
  quote: >-
    Median stimulus diameter at max Fano-factor quenching normalized to the RF diameter was 1.14 (lower and
    upper bound of the 99% bootstrapped confidence interval of the median: 0.90, 2.42) in SG layers, 1.80
    (0.91 19.41) in G layers, and 1.90 (1.32 6.21) in IG layers.
  statistics:
  - about: SG median normalized diameter at the lowest Fano-factor
    ci:
      level: 0.99
      low: 0.90
      high: 2.42
  - about: G median normalized diameter at the lowest Fano-factor
    ci:
      level: 0.99
      low: 0.91
      high: 19.41
  - about: IG median normalized diameter at the lowest Fano-factor
    ci:
      level: 0.99
      low: 1.32
      high: 6.21
  expected:
  - quantity: SG median diameter at lowest Fano-factor, in RF diameters
    value: 1.14
  - quantity: G median diameter at lowest Fano-factor, in RF diameters
    value: 1.80
  - quantity: IG median diameter at lowest Fano-factor, in RF diameters
    value: 1.90
  criterion: >-
    M1, M2, M4 and M12. Per MU, the diameter at the minimum of the fitted Fano-factor curve over the whole
    range, divided by the RF diameter. The text does not say which RF diameter; readings are (a) the fitted
    peak of the Methods and (b) the code's (Figure2G.py), the tested diameter with the most spikes.
    Reproduced when, under one reading, the three medians lie inside 0.90 to 2.42 (SG), 0.91 to 19.41 (G) and
    1.32 to 6.21 (IG) and the SG median is the smallest. Partially reproduced when two medians do.
- id: fig2h-size-at-highest-fano
  statement: Among gratings of RF size and larger, the median diameter at which Fano-factor is highest is
    about five times the RF diameter in SG (5.02) and G (4.84) layers and close to the RF diameter in IG
    layers (1.46).
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    11; Figure 2H
  quote: >-
    For SG and G layers, max Fano-factor value occurred when the stimulus diameter was approximately five
    times the RF diameter [median stimulus diameter normalized to the RF diameter and lower and upper bounds
    of bootstrapped 99% confidence interval, SG: 5.02 (2.93, 32.1); G: 4.84 (1.0, 67.2)]. In contrast, in IG
    layers, max Fano-factor value occurred at a stimulus diameter similar to the RF diameter [1.46 (1.0,
    4.13)].
  statistics:
  - about: SG median normalized diameter at the highest Fano-factor
    ci:
      level: 0.99
      low: 2.93
      high: 32.1
  - about: G median normalized diameter at the highest Fano-factor
    ci:
      level: 0.99
      low: 1.0
      high: 67.2
  - about: IG median normalized diameter at the highest Fano-factor
    ci:
      level: 0.99
      low: 1.0
      high: 4.13
  expected:
  - quantity: SG median diameter at highest Fano-factor from the RF up, in RF diameters
    value: 5.02
  - quantity: G median diameter at highest Fano-factor from the RF up, in RF diameters
    value: 4.84
  - quantity: IG median diameter at highest Fano-factor from the RF up, in RF diameters
    value: 1.46
  criterion: >-
    M1, M2, M4 and M12. Per MU, the smallest diameter, from the fitted RF diameter up to 26 degrees, at the
    maximum of the fitted Fano-factor curve, divided by the fitted RF diameter, so that 1 is the least value
    possible (Figure 2H legend; code Figure2Gii.py). Reproduced when the medians lie inside 2.93 to 32.1
    (SG), 1.0 to 67.2 (G) and 1.0 to 4.13 (IG) and the IG median is the smallest. Partially reproduced when
    the SG and IG medians do and G does not, or IG is not the smallest.
- id: figs2-1-increase-in-all-penetrations
  statement: Increases of Fano-factor for gratings larger than the RF, most prominent in SG layers, are
    seen in units of all penetrations.
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    11; Figure 2-figure supplement 1C
  quote: >-
    These data demonstrate that an increase in Fano-factor for stimuli larger than the RF, particularly
    prominent in the SG layers, is seen in cells across all penetrations.
  depends_on:
  - fig2h-size-at-highest-fano
  criterion: >-
    The per-MU diameters of fig2h-size-at-highest-fano, by penetration. A value above 1 means the curve is
    higher somewhere beyond the RF than at the RF. Reproduced when each of the five penetrations has at
    least one MU above 1 and the proportion of MUs above 1 is highest in SG. Partially reproduced when only
    the first part holds. The paper gives no counts or test.
- id: fig2i-near-surround-no-correlation
  statement: The percent change of Fano-factor caused by a grating of twice the RF diameter does not
    correlate with the strength of surround suppression in any layer.
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    12; Figure 2I
  quote: >-
    For near-surround stimulation, the correlation between percent Fano-factor change and suppression index
    was not significantly different from zero in any of the layers (SG: r = 0.25; G: r = 0.15; IG: r = 0.02; p
    > 0.16; Figure 2I ).
  statistics:
  - about: percent change at 2xRF against suppression index, each layer
    test: Pearson's correlation
    statistic: r = 0.25 (SG), 0.15 (G), 0.02 (IG)
    p: 0.16
    p_relation: ">"
  criterion: >-
    M1, M2, M4 and M7. Pearson's correlation per layer of the percent change at 2xRF with the suppression
    index. The Methods define the index, for Figure 2I to 2K, with the response at 26 degrees, which is
    followed. Variant from the code (Figure2GHI.py): the index computed with the response at 2xRF. A claim of
    absence, reproduced when all three layers have p of 0.05 or more and not reproduced when any is
    significant. The three r values are reported next to the paper's.
- id: fig2j-per-neuron-surround-correlation
  statement: For a grating matched to the per-neuron surround, the change of Fano-factor correlates with
    surround suppression in SG layers (r = 0.37) and not in G or IG layers.
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    12; Figure 2J
  quote: >-
    When the per-neuron surround was stimulated, the correlation was significant in SG layers ( r = 0.37, p =
    0.04), but not in G or IG layers ( r = 0.08 -G-, r = 0.22 -IG-, p > 0.2; Figure 2J ).
  statistics:
  - about: SG
    test: Pearson's correlation
    statistic: r = 0.37
    p: 0.04
  - about: G and IG
    test: Pearson's correlation
    statistic: r = 0.08 (G), 0.22 (IG)
    p: 0.2
    p_relation: ">"
  expected:
    quantity: SG correlation of percent change at the per-neuron surround with suppression index
    value: 0.37
    tolerance: 0.037
  criterion: >-
    As fig2i-near-surround-no-correlation, at the per-neuron surround diameter under both readings of M5.
    The index is the Methods' (26 degrees); the code's variant uses the response at the per-neuron surround.
    Reproduced when SG has p < 0.05 with r within tolerance and G and IG have p of 0.05 or more. Partially
    reproduced when the significance pattern holds and r misses, or SG holds and another layer is also
    significant.
- id: fig2k-far-surround-correlation
  statement: For a 26 degree grating, the change of Fano-factor correlates positively with surround
    suppression in SG (r = 0.48) and IG (r = 0.50) layers and not in G layers (r = 0.30).
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph
    12; Figure 2K
  quote: >-
    For far-surround stimulation with a 26° diameter stimulus, the correlation was significant in SG and IG (
    r = 0.48 -SG-, r = 0.50 -IG-, p < 0.006), but not G ( r = 0.30, p = 0.30), layers
  statistics:
  - about: SG and IG
    test: Pearson's correlation
    statistic: r = 0.48 (SG), 0.50 (IG)
    p: 0.006
    p_relation: "<"
  - about: G
    test: Pearson's correlation
    statistic: r = 0.30
    p: 0.30
  expected:
  - quantity: SG correlation of percent change at 26 degrees with suppression index
    value: 0.48
    tolerance: 0.048
  - quantity: IG correlation of percent change at 26 degrees with suppression index
    value: 0.50
    tolerance: 0.05
  criterion: >-
    As fig2i-near-surround-no-correlation, at 26 degrees, where Methods and code use the same index. Whether
    the MU with a 564% change (M7) was left out here is not said. Readings: (a) kept, as in the script for
    this panel (Figure2GHI.py), and (b) left out, as in Figure2CDEF.py. Reproduced when, under one
    reading, SG and IG have p < 0.05 with r within tolerance and G has p of 0.05 or more. Partially
    reproduced when the significance pattern holds and an r misses, or only one of SG and IG holds.
- id: suppression-stronger-in-facilitated-units
  statement: Surround suppression is stronger in MUs whose Fano-factor rises with a 26 degree grating
    (74.1%, n = 21) than in those whose Fano-factor does not change (54.7%, n = 49) or falls (51.8%, n = 12).
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph 12
  quote: >-
    for the MUs in which surround stimulation increased Fano-factor relative to RF stimulation ( n = 21), the
    strength of surround suppression was 74.1 ± 2.91%, while it averaged 54.7 ± 3.47% for the MUs in which
    surround stimulation did not affect variability ( n = 49), and 51.8 ± 5.63% for the MUs in which surround
    stimulation reduced variability ( n = 12)
  statistics:
  - about: strength of surround suppression by effect of the surround on Fano-factor
    test: one-way ANOVA
    p: 0.001
    n: 82 MUs
  expected:
  - quantity: mean surround suppression, MUs with increased Fano-factor
    value: 74.1
    tolerance: 2.91
    unit: "%"
  - quantity: mean surround suppression, MUs with unchanged Fano-factor
    value: 54.7
    tolerance: 3.47
    unit: "%"
  - quantity: mean surround suppression, MUs with decreased Fano-factor
    value: 51.8
    tolerance: 5.63
    unit: "%"
  - quantity: number of MUs with increased Fano-factor
    value: 21
    tolerance: 2.1
  - quantity: number of MUs with unchanged Fano-factor
    value: 49
    tolerance: 4.9
  - quantity: number of MUs with decreased Fano-factor
    value: 12
    tolerance: 1.2
  criterion: >-
    M1, M2 and M9, with a one-way ANOVA of the suppression index on the three groups. The index: the Methods
    define one from the fitted curves, for Figure 2I to 2K; for this test the code uses the measured rates,
    (highest rate - rate at 26 degrees) / highest rate. The text does not say which. Readings: (a) fitted,
    (b) measured. Reproduced when, under one reading, the ANOVA has p < 0.05, the group with an increase has
    the highest mean, and the values are within tolerance. Partially reproduced when the ANOVA and the order
    hold and a value or count misses.
- id: fano-increases-larger-than-decreases
  statement: Significant surround-induced increases of Fano-factor are larger in magnitude than significant
    decreases in all layers (SG 103 against -36.5%, G 68.1 against -40.1%, IG 91.6 against -36.5%).
  source: Results, Layer-dependent modulation of neural response variability by stimulus size, paragraph 13
  quote: >-
    In all layers, statistically significant increases in variability (as determined by bootstrapping; see
    Methods) induced by surround stimulation had larger magnitude than decreases in variability (increase vs.
    decrease SG: 103 ± 18.9% vs. −36.5 ± 6.10%; G: 68.1 ± 14.4% vs. −40.1 ± 20%; IG: 91.6 ± 31.0% vs. −36.5 ±
    6.09% independent samples t -test pooled over layers and computed over the absolute value of the
    Fano-factor change induced by RF surround, p = 0.002)
  statistics:
  - about: absolute size of increases against decreases, pooled over layers
    test: independent samples t-test
    p: 0.002
  expected:
  - quantity: SG mean significant increase
    value: 103
    tolerance: 18.9
    unit: "%"
  - quantity: SG mean significant decrease
    value: -36.5
    tolerance: 6.10
    unit: "%"
  - quantity: G mean significant increase
    value: 68.1
    tolerance: 14.4
    unit: "%"
  - quantity: G mean significant decrease
    value: -40.1
    tolerance: 20
    unit: "%"
  - quantity: IG mean significant increase
    value: 91.6
    tolerance: 31.0
    unit: "%"
  - quantity: IG mean significant decrease
    value: -36.5
    tolerance: 6.09
    unit: "%"
  depends_on:
  - suppression-stronger-in-facilitated-units
  criterion: >-
    M1, M2 and M9. The change of each significant MU is 100 * (FF(surround) - FF(RF)) / FF(RF) at the tested
    diameters. "RF surround" is read as the 26 degree grating, as in the sentence before it and in the
    grouping of the code. As written, the code's variable for the magnitude (FF_sup_magn in
    generate_quencher_DF.py) is set for 26 degrees and then overwritten by the tests at 2xRF and at the
    per-neuron surround, so the printed means may come from the per-neuron surround test. Readings: (a) changes
    at 26 degrees; (b) the code's variable as written. Reproduced when, under one reading, the mean absolute
    increase exceeds the mean absolute decrease in every layer, the pooled t-test has p < 0.05, and the means
    are within tolerance. Partially reproduced when the order and the test hold and a mean misses.
- id: figs2-2-mean-matched-small-against-rf
  statement: With firing rates matched, Fano-factor is lower for an RF-sized grating than for a 0.1 to 0.2
    degree one in all layers (SG 1.83 against 2.41, G 1.39 against 1.58, IG 1.75 against 1.90).
  source: Appendix 1, Supplementary results, Mean-matched Fano-factor analysis, paragraph 1; Figure
    2-figure supplement 2A to 2C
  quote: >-
    In all layers, the mean-matched Fano-factor analysis showed a statistically significant decrease in
    Fano-factor for a stimulus diameter matched to the RF size, evoking a higher mean spike count, relative to
    a 0.1–0.2° diameter stimulus (mean ±bootstrapped 99% CI of the mean-matched Fano-factor PSTH at 0.1–0.2°
    vs. RF stimulus diameter: SG, 2.41 ± 0.06 vs. 1.83 ± 0.05, p < 0.0001; G, 1.58 ± 0.05 vs. 1.39 ± 0.06, p
    < 0.0001; IG, 1.90 ± 0.04 vs. 1.75 ± 0.04, p < 0.0001
  statistics:
  - about: smallest grating against RF-sized grating, each of SG, G and IG
    test: bootstrap test
    p: 0.0001
    p_relation: "<"
  expected:
  - quantity: SG mean-matched Fano-factor, 0.1 to 0.2 degree grating
    value: 2.41
    tolerance: 0.06
  - quantity: SG mean-matched Fano-factor, RF-sized grating
    value: 1.83
    tolerance: 0.05
  - quantity: G mean-matched Fano-factor, 0.1 to 0.2 degree grating
    value: 1.58
    tolerance: 0.05
  - quantity: G mean-matched Fano-factor, RF-sized grating
    value: 1.39
    tolerance: 0.06
  - quantity: IG mean-matched Fano-factor, 0.1 to 0.2 degree grating
    value: 1.90
    tolerance: 0.04
  - quantity: IG mean-matched Fano-factor, RF-sized grating
    value: 1.75
    tolerance: 0.04
  criterion: >-
    M1, M2, M4 and M11. The Appendix compares "0.1-0.2°" with the RF diameter. The code (Figure2-Suppl2-
    SMLvsRF-*.py) instead takes 0.2 against 0.4 degrees for every MU. Which diameter below 0.2 was used for
    MUs that have both is not said. Readings: (a) each MU's smallest diameter against its RF diameter; (b)
    0.2 degrees against its RF diameter. The code's 0.2 against 0.4 is a variant. Reproduced when, under one
    reading, Fano-factor is lower at the RF at p < 0.05 in every layer and the means are within
    tolerance. Partially reproduced when the tests hold and a mean misses, or one or two layers hold.
- id: figs2-2-mean-matched-sg-increase
  statement: With firing rates matched, SG Fano-factor is higher at 2 and 4 times the RF diameter and at 26
    degrees than at the RF diameter.
  source: Appendix 1, Supplementary results, Mean-matched Fano-factor analysis, paragraph 2; Figure
    2-figure supplement 2A
  quote: >-
    For the SG layers, the mean-matched Fano-factor showed a significant increase, relative to a stimulus
    matched to the RF diameter, for all stimuli extending into the RF surround ( Figure 2—figure supplement 2A
    ; mean ± bootstrapped 99% CI of mean-matched Fano-factor at RF vs. 2xRF: 1.87 ± (0.05, 0.06) vs. 1.95 ±
    (0.06, 0.06); RF vs. 4xRF: 1.94 ± (0.07, 0.07) vs. 2.36 ± (0.07, 0.06); RF vs. 26° stimulus 1.65 ± (0.06,
    0.09); p < 0.0001
  statistics:
  - about: SG, RF against 2xRF, 4xRF and 26 degrees
    test: bootstrap test for the difference in mean
    p: 0.0001
    p_relation: "<"
  expected:
  - quantity: SG mean-matched Fano-factor at RF, matched to 2xRF
    value: 1.87
    tolerance: 0.06
  - quantity: SG mean-matched Fano-factor at 2xRF
    value: 1.95
    tolerance: 0.06
  - quantity: SG mean-matched Fano-factor at RF, matched to 4xRF
    value: 1.94
    tolerance: 0.07
  - quantity: SG mean-matched Fano-factor at 4xRF
    value: 2.36
    tolerance: 0.07
  criterion: >-
    M1, M2, M4 and M11. The tolerance is the wider side of the printed 99% interval. For 26 degrees the
    paper prints one value, 1.65 (0.06, 0.09), where two are needed, and does not say whether it belongs to
    the RF or to 26 degrees, so it is not an expected value; both means are reported next to it. Reproduced
    when Fano-factor is higher than at the RF at p < 0.05 for all three sizes and the four means are within
    tolerance. Partially reproduced when the tests hold and a mean misses, or one or two sizes hold.
- id: figs2-2-mean-matched-g-ig-decrease
  statement: With firing rates matched, Fano-factor in G and IG layers is lower for gratings extending into
    the surround than at the RF diameter, at 2 times the RF and at 26 degrees in both layers and at 4 times
    the RF in IG only.
  source: Appendix 1, Supplementary results, Mean-matched Fano-factor analysis, paragraph 3; Figure
    2-figure supplement 2B and 2C
  quote: >-
    The converse was true for G and IG layers, where the Fano-factor showed a significant decrease, relative
    to a stimulus matched to the RF diameter, for stimuli extending into the RF surround ( Figure 2—figure
    supplement 2B, C ; G: RF vs. 2xRF 1.06 ± (0.04, 0.05) vs. 1.01 ± (0.03, 0.03), p = 0.003, RF vs. 4xRF 1.17
    ± (0.05, 0.08) vs. 1.17 ± (0.03, 0.04), p = 0.261, and RF vs. 26° diameter 1.35 ± (0.09, 0.11) vs. 1.16 ±
    (0.05, 0.05), p = 0.008; IG: RF vs. 2xRF 1.47 ± (0.03, 0.04) vs. 1.27 ± (0.03, 0.03), p < 0.0001, RF vs.
    4xRF 1.50 ± (0.03, 0.03) vs. 1.23 ± (0.02, 0.03), p < 0.0001, and RF vs. 26° stimulus diameter 1.55 ±
    (0.03, 0.04) vs. 1.19 ± (0.03, 0.03), p < 0.0001)
  statistics:
  - about: G, RF against 2xRF
    test: bootstrap test for the difference in mean
    p: 0.003
  - about: G, RF against 4xRF
    test: bootstrap test for the difference in mean
    p: 0.261
  - about: G, RF against 26 degrees
    test: bootstrap test for the difference in mean
    p: 0.008
  - about: IG, RF against 2xRF, 4xRF and 26 degrees
    test: bootstrap test for the difference in mean
    p: 0.0001
    p_relation: "<"
  expected:
  - quantity: G mean-matched Fano-factor at RF, matched to 2xRF
    value: 1.06
    tolerance: 0.05
  - quantity: G mean-matched Fano-factor at 2xRF
    value: 1.01
    tolerance: 0.03
  - quantity: G mean-matched Fano-factor at RF, matched to 4xRF
    value: 1.17
    tolerance: 0.08
  - quantity: G mean-matched Fano-factor at 4xRF
    value: 1.17
    tolerance: 0.04
  - quantity: G mean-matched Fano-factor at RF, matched to 26 degrees
    value: 1.35
    tolerance: 0.11
  - quantity: G mean-matched Fano-factor at 26 degrees
    value: 1.16
    tolerance: 0.05
  - quantity: IG mean-matched Fano-factor at RF, matched to 2xRF
    value: 1.47
    tolerance: 0.04
  - quantity: IG mean-matched Fano-factor at 2xRF
    value: 1.27
    tolerance: 0.03
  - quantity: IG mean-matched Fano-factor at RF, matched to 4xRF
    value: 1.50
    tolerance: 0.03
  - quantity: IG mean-matched Fano-factor at 4xRF
    value: 1.23
    tolerance: 0.03
  - quantity: IG mean-matched Fano-factor at RF, matched to 26 degrees
    value: 1.55
    tolerance: 0.04
  - quantity: IG mean-matched Fano-factor at 26 degrees
    value: 1.19
    tolerance: 0.03
  criterion: >-
    M1, M2, M4 and M11, tolerance as in figs2-2-mean-matched-sg-increase. For IG the code takes 3 times the
    RF where the text says 4 (Figure2-Suppl2-bars-nearsurronds-IG.py); 4 is followed and 3 is a variant.
    Reproduced when the five comparisons the paper finds significant show a lower Fano-factor than at the RF
    at p < 0.05, G at 4xRF has p of 0.05 or more, and the means are within tolerance. Partially reproduced
    when the tests agree and a mean misses, or when two to five of the six comparisons agree.
- id: su-fano-falls-to-rf-in-most-units
  statement: In most single units (75% in SG, 59% in IG) Fano-factor falls as the grating grows to fill the
    RF.
  source: Appendix 1, Supplementary results, Single-unit analysis, paragraph 2; Figure 2-figure
    supplement 3A
  quote: >-
    Similar to the MUs, for the majority (75% for SG and 59% for IG) of SUs, Fano-factor decreased as the
    stimulus diameter was increased to fill the RF
  expected:
  - quantity: SG SUs whose Fano-factor decreases up to the RF
    value: 75
    tolerance: 7.5
    unit: "%"
  - quantity: IG SUs whose Fano-factor decreases up to the RF
    value: 59
    tolerance: 5.9
    unit: "%"
  criterion: >-
    SUs with a signal-to-noise ratio above 2.5 (Appendix 1, Single-unit analysis), tuned for size as M1; the
    code asks for 2 spikes above baseline, not 3, and a fitted suppression index of at least 0.05. The
    Appendix removes by eye 7 SG and 8 IG SUs with a noisy, flat tuning curve, leaving 28 SG and 17 IG; 24
    minus 8 is 16, and the code removes 7 IG by number (SU Figure2-figure-supplement-3B.py). No rule for the
    removal is given. Readings of the sample: (a) all tuned SG and IG SUs; (b) the 28 and 17 kept by the code, if
    its unit numbers can be matched to the dataset. How a decrease was decided is not stated either. Readings:
    (a) the fitted Fano-factor (M2, M4) is lower at the RF than at the smallest diameter; (b) the same with
    the measured values. Reproduced when, under one combination, both percentages are within tolerance.
    Partially reproduced when both are above 50% and one or both miss.
- id: su-near-surround-lowers-fano
  statement: In single units a grating of twice the RF diameter lowers Fano-factor slightly relative to an
    RF-sized one, in SG (0.93) and IG (0.91) layers.
  source: Appendix 1, Supplementary results, Single-unit analysis, paragraph 3; Figure 2-figure
    supplement 3B
  quote: >-
    In both SG and IG layers, the Fano-factor slightly decreased as the stimulus diameter was increased to 2x
    RF diameter (mean normalized Fano-factor ± bootstrap s.e., t -test on log-transformed data, RF vs. 2RF SG:
    1.0 ± 0 vs. 0.93 ± 0.03, p = 0.03, IG: 1.0 ± 0 vs. 0.91 ± 0.06, p = 0.009)
  statistics:
  - about: SG, 2xRF against RF
    test: t-test on log-transformed data
    p: 0.03
    n: 28 SG SUs
  - about: IG, 2xRF against RF
    test: t-test on log-transformed data
    p: 0.009
    n: 17 IG SUs
  expected:
  - quantity: SG mean normalized Fano-factor at 2xRF, single units
    value: 0.93
    tolerance: 0.03
  - quantity: IG mean normalized Fano-factor at 2xRF, single units
    value: 0.91
    tolerance: 0.06
  criterion: >-
    Sample as su-fano-falls-to-rf-in-most-units, under both readings; M2 and M4. One-sample t-test of the log
    of the normalized Fano-factor against 0, one-sided for a decrease, and the mean as a geometric mean (both
    from the code, SU Figure2-figure-supplement-3B.py; the text does not give the side). Reproduced when both
    layers have p < 0.05 and means within tolerance. Partially reproduced when both tests hold and a mean
    misses, or one layer holds. The two-sided p is reported.
- id: su-far-surround
  statement: For gratings larger than twice the RF, single-unit Fano-factor stays at its near-surround
    value in IG layers and rises again at 26 degrees in SG layers, where the increase is not significant.
  source: Appendix 1, Supplementary results, Single-unit analysis, paragraph 3, and Results,
    Layer-dependent modulation of neural response variability by stimulus size, paragraph 15; Figure 2-figure
    supplement 3B
  quote: >-
    For larger stimuli, involving the far surround, in the IG layers, the Fano-factor plateaued to its value
    for near-surround stimuli, whereas in the SG layers, it increased back to larger values at the largest
    stimulus diameter (26°).
  depends_on:
  - su-near-surround-lowers-fano
  criterion: >-
    Same sample and measure as su-near-surround-lowers-fano, at 2, 4 and 8 times RF and 26 degrees. The Results
    say that in this panel the SG increase for large stimuli "did not reach statistical significance, due to
    the small SU sample size". Reproduced when the SG geometric mean at 26 degrees is above that at 2xRF, the
    one-sample t-test of the log ratio at 26 degrees against 0 is not significant for an increase in SG (p
    of 0.05 or more), and in IG the geometric means at 4xRF, 8xRF and 26 degrees are within the bootstrapped
    standard error of the 2xRF mean. "Plateaued" has no test in the paper; comparing it with the panel's own
    error bars is this file's rendering. Partially reproduced when one layer holds.
- id: su-size-at-lowest-fano
  statement: In single units the median diameter at the lowest Fano-factor is larger than the RF, 2.5 times
    the RF diameter in SG and 3.0 in IG layers, with large variation between units.
  source: Appendix 1, Supplementary results, Single-unit analysis, paragraph 4; Figure 2-figure
    supplement 3C
  quote: >-
    The median (±bootstrapped s.e) stimulus diameter at lowest Fano-factor value normalized to the RF
    diameter was 2.5 ± 1.7 in SG, and 3.0 ± 2.1 in IG layers.
  expected:
  - quantity: SG median diameter at lowest Fano-factor, in RF diameters, single units
    value: 2.5
    tolerance: 1.7
  - quantity: IG median diameter at lowest Fano-factor, in RF diameters, single units
    value: 3.0
    tolerance: 2.1
  criterion: >-
    Sample as su-fano-falls-to-rf-in-most-units, under both readings. Per SU, the diameter at the minimum of
    the fitted Fano-factor curve divided by the fitted RF diameter (code SU Figure2G.py). Reproduced when both
    medians are within tolerance and above 1. Partially reproduced when one is.
- id: su-size-at-highest-fano
  statement: In single units, among gratings of RF size and larger, the median diameter at the highest
    Fano-factor lies significantly beyond the RF in SG layers (3.2 times the RF) and not in IG layers, and more
    SG than IG units have their highest Fano-factor beyond the RF.
  source: Appendix 1, Supplementary results, Single-unit analysis, paragraph 4, and Results,
    Layer-dependent modulation of neural response variability by stimulus size, paragraph 15; Figure 2-figure
    supplement 3D
  quote: >-
    In SG layers, the median (±bootstrapped s.e.) normalized stimulus diameter at the highest Fano-factor was
    3.2 (1, 6.6; 68% bootstrapped confidence interval, p = 0.04), while in IG layers, it was 1.8, 2.6, 5.3; p =
    0.22.
  statistics:
  - about: SG median above 1
    p: 0.04
    ci:
      level: 0.68
      low: 1
      high: 6.6
  - about: IG median above 1
    p: 0.22
  expected:
    quantity: SG median diameter at highest Fano-factor from the RF up, in RF diameters, single units
    value: 3.2
  criterion: >-
    Sample as su-fano-falls-to-rf-in-most-units, under both readings; measure as fig2h-size-at-highest-fano.
    The test is not named in the text. The code (SU Figure2Gii.py) resamples the units 10000 times and takes p
    as the proportion of medians at or below 1. Reproduced when the SG median lies in the printed interval (1
    to 6.6) with p < 0.05, IG has p of 0.05 or more, and the proportion of SUs with a value above 1 is higher
    in SG. Partially reproduced when the proportion is higher in SG and a test differs. The IG numbers are
    printed as "1.8, 2.6, 5.3", which cannot be read as a median with an interval in that order, so they are
    not expected values; the IG median and interval are reported next to them. A comment in the code holds a
    test of the two proportions (0.71 against 0.59, p = 0.37), which the paper does not mention; that test
    is reported and does not decide.
- id: fig3a-example-amplifiers
  statement: Three example MUs respond to small gratings (0.1 to 0.6 degrees) with firing rates and
    Fano-factors above their pre-stimulus baseline.
  source: Results, Amplification of cortical response variability by small stimuli, paragraph 2; Figure 3A
  quote: >-
    Figure 3A shows the response of three example MUs to small gratings (0.1–0.6° diameter) centered on the
    RF. In all three MUs, this small stimulus-evoked firing rates and Fano-factors values higher than those
    measured during the pre-stimulus baseline.
  criterion: >-
    The paper does not name the units. The code (Figure3A.py) lists units 29 and 103 at diameter index 1 and
    unit 100 at index 4, in its own numbering; the Figure 3-figure supplement 1 legend places the left
    example in penetration MK374-P2 at 0.6 degrees. The claim can be tested only if the units can be
    identified. M2, M3 and M8 at the given diameter. Reproduced when all three have a rate above baseline and
    a significant increase of Fano-factor; partially reproduced when one or two do.
- id: fig3b-small-stimulus-amplifies
  statement: At the population level a 0.1 degree grating raises Fano-factor above the pre-stimulus baseline
    in G and IG layers and not significantly in SG layers, while a larger grating lowers it in all layers.
  source: Results, Amplification of cortical response variability by small stimuli, paragraph 3; Figure 3B
  quote: >-
    Presentation of the small stimulus significantly increased Fano-factor relative to pre-stimulus baseline
    in G and IG (p < 0.05, one-sample t -test, n = 15 and 36, respectively), but not SG (p = 0.14, n = 31),
    layers. Consistent with previous studies ( Churchland et al., 2010 ), in all layers, the larger stimulus
    instead decreased Fano-factor relative to baseline.
  statistics:
  - about: G and IG, small grating against baseline
    test: one-sample t-test
    p: 0.05
    p_relation: "<"
    n: 15 G and 36 IG MUs
  - about: SG, small grating against baseline
    test: one-sample t-test
    p: 0.14
    n: 31 SG MUs
  criterion: >-
    M1 and M2 with the Fano-factor time course in 100 ms sliding windows, divided by the MU's own baseline and
    averaged over 50 to 450 ms; one-sample t-test against 1. The baseline here is that of the Methods (-400 to
    0 ms); variant from the code (Figure3B.py), -150 to 0 ms. The side of the test is not stated; the code's
    is one-sided for an increase. Readings: (a) one-sided, (b) two-sided. MUs without a 0.1 degree grating take
    0.2 (code, and all SG, G and IG MUs are in the paper's n). The code takes 0.2 degrees for every IG MU, which
    is a variant. The larger grating is the RF diameter in the text and 0.8 degrees in the legend and code;
    both are shown. Reproduced when, under one reading, G and IG have p < 0.05 above 1, SG has p of 0.05
    or more, and the mean normalized Fano-factor for the larger grating is below 1 in every layer. Partially
    reproduced when G or IG alone is significant and the rest holds, or SG is significant as well.
- id: fig3-proportion-of-amplifiers
  statement: All MUs show a significant stimulus-evoked decrease of Fano-factor, and 67% (55 of 82) also show
    a significant increase for small gratings, in similar proportions across layers (SG 61%, G 67%, IG 72%).
  source: Results, Amplification of cortical response variability by small stimuli, paragraph 4
  quote: >-
    While all MUs in our sample showed statistically significant stimulus-evoked decreases in Fano-factor, 67%
    of these units (55/82) also showed statistically significant increases in Fano-factor for presentation of
    small stimuli. The proportion of MUs showing both increases and decreases in stimulus-evoked Fano-factors
    was fairly constant across layers ( SG , 61%; G , 67%; IG , 72%).
  expected:
  - quantity: MUs with a significant decrease
    value: 100
    tolerance: 10
    unit: "%"
  - quantity: MUs with both a significant increase and a significant decrease
    value: 67
    tolerance: 6.7
    unit: "%"
  - quantity: SG MUs with both
    value: 61
    tolerance: 6.1
    unit: "%"
  - quantity: G MUs with both
    value: 67
    tolerance: 6.7
    unit: "%"
  - quantity: IG MUs with both
    value: 72
    tolerance: 7.2
    unit: "%"
  criterion: >-
    M1, M2, M3 and M8. The text says small stimuli; the code counts an increase at any tested diameter.
    Readings: (a) any diameter, (b) diameters below the RF. Reproduced when, under one reading, the five
    percentages are within tolerance. Partially reproduced when the overall 67% and the share with a decrease
    are within tolerance and a layer misses.
- id: fig3c-amplifying-size-below-rf
  statement: Among MUs with variability amplification, the largest increase of Fano-factor occurs for
    gratings smaller than the RF (median 0.33 of the RF diameter in SG, 0.67 in G, 0.63 in IG).
  source: Results, Amplification of cortical response variability by small stimuli, paragraph 5; Figure 3C
  quote: >-
    the largest stimulus-evoked increase in Fano-factor for the cells that showed variability amplification
    relative to baseline was observed for stimulus diameters smaller than the RF of the recorded MU ( Figure 3C
    ; median stimulus diameter normalized to the RF diameter at the largest increase in Fano-factor relative to
    baseline ± s.d. of the bootstrapped distribution: SG , 0.33 ± 1.20; G , 0.67 ± 0.52; IG , 0.63 ± 0.26)
  expected:
  - quantity: SG median diameter of largest increase, in RF diameters
    value: 0.33
    tolerance: 1.20
  - quantity: G median diameter of largest increase, in RF diameters
    value: 0.67
    tolerance: 0.52
  - quantity: IG median diameter of largest increase, in RF diameters
    value: 0.63
    tolerance: 0.26
  depends_on:
  - fig3-proportion-of-amplifiers
  criterion: >-
    Per amplifying MU, the tested diameter with the largest significant increase (M8) divided by the RF
    diameter. Two details are open. The RF diameter: (a) the fitted peak of the Methods, (b) the code's, the
    tested diameter with the highest rate. Outliers: the text ties the removal of points at least 2.5 absolute
    median deviations from the median to the magnitudes of Figure 3D, and the code (Figure3C.py) removes
    outliers here; (a) kept, (b) removed. Reproduced when, under one combination, all three medians are below 1
    and within tolerance. Partially reproduced when they are below 1 in one or two layers. The printed
    deviation for SG is larger than its median, so being below 1 is the stricter part.
- id: fig3d-increases-smaller-than-decreases
  statement: The largest stimulus-evoked increase of Fano-factor is smaller than the largest decrease,
    significantly in SG (0.89 against 1.85) and IG (0.67 against 0.93) layers and not in G layers (0.93 against
    1.14).
  source: Results, Amplification of cortical response variability by small stimuli, paragraph 5; Figure 3D
  quote: >-
    The difference between the magnitude of maximum variability quenching and magnitude of maximum
    variability amplification was statistically significant in SG and IG layers ( Figure 3D ; mean ± s.e.m.
    quenching vs. amplification: SG , 1.85 ± 0.37 vs. 0.89 ± 0.14, t -test, p = 0.01; IG , 0.93 ± 0.12 vs. 0.67
    ± 0.06, p = 0.03), but not in G layers ( G , 1.14 ± 0.21 vs. 0.93 ± 0.19, p = 0.23)
  statistics:
  - about: SG, quenching against amplification
    test: t-test
    p: 0.01
  - about: IG, quenching against amplification
    test: t-test
    p: 0.03
  - about: G, quenching against amplification
    test: t-test
    p: 0.23
  expected:
  - quantity: SG mean maximum quenching
    value: 1.85
    tolerance: 0.37
  - quantity: SG mean maximum amplification
    value: 0.89
    tolerance: 0.14
  - quantity: G mean maximum quenching
    value: 1.14
    tolerance: 0.21
  - quantity: G mean maximum amplification
    value: 0.93
    tolerance: 0.19
  - quantity: IG mean maximum quenching
    value: 0.93
    tolerance: 0.12
  - quantity: IG mean maximum amplification
    value: 0.67
    tolerance: 0.06
  depends_on:
  - fig3-proportion-of-amplifiers
  criterion: >-
    Per MU, the largest significant increase and the largest significant decrease of Fano-factor from baseline
    in absolute units (M8; Figure 3D legend), after removing points at least 2.5 absolute median deviations
    from the median, per layer and per measure. The legend says medians and the text means; the text's means
    are the expected values. Open: the form of the t-test, which neither the text nor the code gives.
    Readings: (a) independent samples, all MUs with a significant decrease against all with a significant
    increase; (b) paired, MUs that have both; each two-sided and one-sided for larger quenching. Reproduced when,
    under one reading, SG and IG have p < 0.05 with quenching larger, G has p of 0.05 or more, and the means
    are within tolerance. Partially reproduced when the significance pattern holds and a mean misses, or only
    one of SG and IG holds.
- id: fig3e-amplifiers-have-lower-baseline-fano
  statement: Amplifier MUs have a lower baseline Fano-factor than quencher MUs overall (1.90 against 3.44),
    in SG (2.30 against 4.70) and in IG layers (1.65 against 2.82), and not in G layers (1.77 against 1.65).
  source: Results, Amplification of cortical response variability by small stimuli, paragraph 6; Figure 3E
  quote: >-
    the MUs showing variability amplification for small stimuli (here termed ‘amplifiers’) had a significantly
    lower baseline Fano-factor than the MUs in which a stimulus always reduced variability (termed ‘quenchers’)
    (mean baseline Fano-factor ± s.e.m.: 3.44 ± 0.33 for quenchers vs. 1.90 ± 0.13 for amplifiers, t -test, p =
    0.000001). However, this varied by layer ( Figure 3E ); in SG and IG layers, baseline Fano-factor was
    significantly higher for the quenchers than for the amplifiers ... Instead, in the G layer, baseline
    Fano-factor did not differ significantly between these two groups
  statistics:
  - about: all layers, quenchers against amplifiers
    test: t-test
    p: 0.000001
  - about: SG
    test: t-test
    p: 0.00023
    n: 12 quenchers and 19 amplifiers
  - about: IG
    test: t-test
    p: 0.0013
    n: 10 quenchers and 26 amplifiers
  - about: G
    test: t-test
    p: 0.68
    n: 5 quenchers and 10 amplifiers
  expected:
  - quantity: mean baseline Fano-factor, quenchers, all layers
    value: 3.44
    tolerance: 0.33
  - quantity: mean baseline Fano-factor, amplifiers, all layers
    value: 1.90
    tolerance: 0.13
  - quantity: mean baseline Fano-factor, SG quenchers
    value: 4.70
    tolerance: 0.39
  - quantity: mean baseline Fano-factor, SG amplifiers
    value: 2.30
    tolerance: 0.29
  - quantity: mean baseline Fano-factor, IG quenchers
    value: 2.82
    tolerance: 0.40
  - quantity: mean baseline Fano-factor, IG amplifiers
    value: 1.65
    tolerance: 0.14
  - quantity: mean baseline Fano-factor, G quenchers
    value: 1.65
    tolerance: 0.14
  - quantity: mean baseline Fano-factor, G amplifiers
    value: 1.77
    tolerance: 0.19
  depends_on:
  - fig3-proportion-of-amplifiers
  criterion: >-
    Amplifiers are MUs with a significant increase and a significant decrease, quenchers those with
    significant decreases only (M8; code prepare_amplification_analysis_division.py). Baseline Fano-factor per
    M3. Independent two-sided t-test of quenchers against amplifiers, over all MUs and per layer (code
    Figure3E.py for the layers). Reproduced when all MUs, SG and IG have p < 0.05 with amplifiers lower, G has
    p of 0.05 or more, and the means are within tolerance. Partially reproduced when the significance
    pattern holds and a mean misses, or when the overall difference holds and a layer differs.
- id: amplifiers-have-lower-baseline-rate
  statement: Amplifier MUs have a lower baseline firing rate than quencher MUs (4.1 against 6.0 Hz).
  source: Results, Amplification of cortical response variability by small stimuli, paragraph 6
  quote: >-
    baseline firing rate was significantly lower in the amplifiers compared to the quenchers (mean ± s.e.m.
    baseline firing rate: 4.1 ± 0.4 vs. 6.0 ± 0.7 Hz, t -test, p = 2 –12 )
  expected:
  - quantity: mean baseline firing rate, amplifiers
    value: 4.1
    tolerance: 0.4
    unit: Hz
  - quantity: mean baseline firing rate, quenchers
    value: 6.0
    tolerance: 0.7
    unit: Hz
  depends_on:
  - fig3-proportion-of-amplifiers
  criterion: >-
    Groups as fig3e-amplifiers-have-lower-baseline-fano; mean rate in the baseline window of M3, averaged over
    diameters. Independent two-sided t-test over all MUs. The p-value is printed as "2 –12", which may be 2 to the
    power -12 or 2 x 10 to the power -12, so it is not recorded under statistics. The unit of observation
    is not given; from the printed errors, a test over MUs would give a far larger p than 2 x 10 to the
    power -12. Reproduced when p < 0.05 with amplifiers lower and both means are within tolerance. Partially
    reproduced when the test holds and a mean misses, or the means hold and p is 0.05 or more.
- id: figs3-1-not-eye-movements
  statement: In an example penetration (MK374-P2) small gratings amplify variability in 12 MUs, and no trials
    show a drop of firing across all contacts, as eye movements would cause.
  source: Results, Amplification of cortical response variability by small stimuli, paragraph 6; Figure
    3-figure supplement 1
  quote: >-
    This figure shows an example penetration in which amplification of variability for small stimuli was seen in
    12 MUs, and this amplification could not be explained by eye movements. ... eye movements would be expected
    to cause a decrease in firing rate in some trials across the entire cortical depth, that is across all
    contacts in a penetration; this was not observed in the penetration shown in Figure 3—figure supplement 1
  expected:
    quantity: MUs with amplification in penetration MK374-P2
    value: 12
    tolerance: 1.2
  criterion: >-
    M8 on the MUs of MK374 P2. Readings of the count: (a) MUs with a significant increase at 0.6 degrees, the
    diameter of the supplement; (b) at any diameter below the RF. The second part rests on looking at rasters;
    the paper gives no measure or test. It is shown as the paper does, one raster per trial of all MUs in
    depth order for the 0.6 degree grating, with the number of trials in which every MU fires fewer spikes in
    the stimulus period than its own mean over trials. The code for the time courses (Figure3-figure-supplement-2-new.py)
    leaves out one trial with the comment that it is bad, "eye movement etc", which the paper does not mention; the
    result is shown with and without it. Reproduced when the count is within tolerance under one reading and
    no trial shows firing lost across the whole depth. Partially reproduced when only one part holds. The
    count of low trials is this file's rendering of the visual check.
- id: fa-one-dimension-suffices
  statement: One latent dimension is enough to model the shared variability within a layer. Going from one to
    two dimensions does not significantly lower the cross-validated prediction error in SG layers, the error
    is flat in G layers, and it rises with dimensionality in IG layers.
  source: Methods, Factor Analysis, paragraph 2; Results, Layer-dependent size tuning of network
    variability, paragraph 3
  quote: >-
    In SG layers, at most stimulus diameters, the RMSE decreased as the latent space dimensionality increased
    from 1 to 2. However, the decrease was not statistically significant ( t -test, p > 0.05). In G layers, the
    RMSE vs. latent space dimensionality curves were essentially flat. In IG layers at all stimulus diameters,
    RMSE monotonically increased as the latent space dimensionality was increased.
  statistics:
  - about: SG, prediction error with 1 against 2 dimensions
    test: t-test
    p: 0.05
    p_relation: ">"
  criterion: >-
    M10, with fivefold cross-validation per penetration, layer and diameter and leave-neuron-out prediction
    (Methods; Yu et al. 2009), root-mean-square error averaged over folds. From the code
    (do_FA_crossvalidate_FAdimension.m, plot_cross_validated_RMSE_leave_neuron_out.m), up to 4 (SG), 3 (G) and
    7 (IG) dimensions, averaged over the five penetrations, and an independent two-sample t-test of 1 against 2
    dimensions at each diameter over penetrations. Folds are assigned at random with a fixed seed (a standard
    choice; not stated). Reproduced when no diameter has a significant decrease from 1 to 2 dimensions in SG
    or G, and in IG the averaged error rises at every step at all diameters. Partially reproduced when the
    first part holds and the IG curves do not rise throughout. "Essentially flat" has no measure in the paper; the G
    curves are shown and judged by the t-test the code runs for G.
- id: fig4-example-shared-variance-small-against-half-degree
  statement: In an example penetration the shared variance is higher for a 0.1 degree than for a 0.5 degree
    grating in all layers (SG 1.53 against 0.48, G 1.07 against 0.16, IG 0.74 against 0.30).
  source: Results, Layer-dependent size tuning of network variability, paragraph 4; Figure 4A to 4C
  quote: >-
    In all layers, shared variance was highest when the smallest of the three stimuli was presented and dropped
    to near zero in response to the 0.5° stimulus (0.1° vs. 0.5° mean ± s.e.m.: SG, 1.53 ± 0.18 vs. 0.48 ± 0.08,
    n = 4; G, 1.07 ± 0.18 vs. 0.16 ± 0.02, n = 3; IG, 0.74 ± 0.21 vs. 0.30 ± 0.06, n = 7)
  expected:
  - quantity: SG mean shared variance, 0.1 degrees, example penetration
    value: 1.53
    tolerance: 0.18
  - quantity: SG mean shared variance, 0.5 degrees, example penetration
    value: 0.48
    tolerance: 0.08
  - quantity: G mean shared variance, 0.1 degrees, example penetration
    value: 1.07
    tolerance: 0.18
  - quantity: G mean shared variance, 0.5 degrees, example penetration
    value: 0.16
    tolerance: 0.02
  - quantity: IG mean shared variance, 0.1 degrees, example penetration
    value: 0.74
    tolerance: 0.21
  - quantity: IG mean shared variance, 0.5 degrees, example penetration
    value: 0.30
    tolerance: 0.06
  criterion: >-
    M1 and M10. The penetration is not named in the paper; the code uses MK374 P1 (Figure4ABC_covariances.m,
    Figure4ABC-rasters.py), and it should hold 4 SG, 3 G and 7 IG MUs. Mean over the MUs of a layer at the
    tested diameters. These values also show which reading of M10 the paper used, and that reading is then
    preferred for the other shared-variance claims. Reproduced when, under one reading of M10, the mean is
    higher at 0.1 than at 0.5 and 26 degrees in every layer and the six values are within tolerance.
    Partially reproduced when the order holds in every layer and a value misses.
- id: fig4-example-far-surround
  statement: In the example penetration the shared variance for a 26 degree grating, compared with a 0.5
    degree one, is higher in SG (0.74 against 0.48), the same in G (0.14 against 0.16) and lower in IG layers
    (0.14 against 0.30).
  source: Results, Layer-dependent size tuning of network variability, paragraph 4; Figure 4A to 4C
  quote: >-
    Compared to shared variance in response to the 0.5° stimulus, shared variance in response to the 26°
    stimulus increased in SG layers (0.5° vs. 26° mean ± s.e.m.: 0.48 ± 0.08 vs. 0.74 ± 0.20, n =4), did not
    change in G layers (0.16 ± 0.02 vs. 0.14 ± 0.05, n = 3), and decreased in IG layers (0.30 ± 0.06 vs. 0.14 ±
    0.04, n = 7).
  expected:
  - quantity: SG mean shared variance, 26 degrees, example penetration
    value: 0.74
    tolerance: 0.20
  - quantity: G mean shared variance, 26 degrees, example penetration
    value: 0.14
    tolerance: 0.05
  - quantity: IG mean shared variance, 26 degrees, example penetration
    value: 0.14
    tolerance: 0.04
  depends_on:
  - fig4-example-shared-variance-small-against-half-degree
  criterion: >-
    As fig4-example-shared-variance-small-against-half-degree. The paper gives no test. Reproduced when, under
    one reading of M10, the mean at 26 degrees is above that at 0.5 in SG and below it in IG, and the
    three values are within tolerance, which for G is the paper's "did not change". Partially reproduced when
    the SG and IG directions hold and a value misses.
- id: fig5ab-shared-variance-falls-to-rf
  statement: In all layers, enlarging the grating from 0.1 degrees to the RF diameter progressively
    increases firing rate and decreases shared variance.
  source: Results, Layer-dependent size tuning of network variability, paragraph 5; Figure 5A and 5B
  quote: >-
    In all layers, increasing the stimulus diameter from 0.1° to a size equal to the aggregate RF diameter of
    the recorded MUs progressively increased firing rate but decreased shared variance
  criterion: >-
    M1 and M10. Averages over the MUs of a layer against diameter normalized to the RF diameter (Figure 5A,
    bottom), binned as in fig2a-fano-falls-to-rf (code Figure5A-RFnormed.py, arithmetic mean). The text speaks of
    the aggregate RF diameter, the legend of the RF diameter of the MUs; the legend's is used and the code
    agrees. No test is reported. Reproduced when in every layer the rate rises and the shared variance falls at
    each step from 0.25 to 1 times the RF. Partially reproduced when both hold from the smallest size to the
    RF in every layer but a step between does not follow, or in one or two layers.
- id: fig5c-rf-stimulus-lowers-shared-variance
  statement: A grating matched to the RF lowers shared variance below baseline in all layers, by similar
    amounts (median change SG -47.5%, G -29.6%, IG -31.9%).
  source: Results, Layer-dependent size tuning of network variability, paragraph 5; Figure 5C
  quote: >-
    the percent change in shared variance was similar across layers and there were no obvious differences across
    the two animals used in this study ( Figure 5C ; median percent change in shared variance ± s.d. of the
    bootstrap distribution, SG: –47.5 ± 11.2%, G: –29.6 ± 18.9%, IG –31.9 ± 17.7). The median percent change in
    shared variance was significantly below zero in all layers (one-tailed bootstrap test, p < 0.02).
  statistics:
  - about: median percent change from baseline, each layer
    test: one-tailed bootstrap test
    p: 0.02
    p_relation: "<"
  expected:
  - quantity: SG median change in shared variance, RF-sized grating against baseline
    value: -47.5
    tolerance: 11.2
    unit: "%"
  - quantity: G median change in shared variance, RF-sized grating against baseline
    value: -29.6
    tolerance: 18.9
    unit: "%"
  - quantity: IG median change in shared variance, RF-sized grating against baseline
    value: -31.9
    tolerance: 17.7
    unit: "%"
  criterion: >-
    M1, M10, M6 and the percent change of M7 applied to shared variance (code Figure5BCDEFGH.py). Reproduced
    when the median is below zero at p < 0.05 in every layer and within tolerance. Partially reproduced when the
    tests hold and a median misses, or one or two layers hold. "Similar across layers" has no test in the text;
    the code runs a one-way ANOVA of the change on layer, which is reported, and so are the medians per animal.
    The code draws its plots without changes above 300%, a variant.
- id: fig5d-near-surround-lowers-ig-shared-variance
  statement: A grating of twice the RF diameter lowers shared variance relative to an RF-sized one in IG
    layers (median -28.8%) and not in SG (-4.60%) or G layers (-8.31%).
  source: Results, Layer-dependent size tuning of network variability, paragraph 5; Figure 5D
  quote: >-
    Near-surround stimulation (2xRF diameter) significantly reduced shared variance compared to its value for a
    stimulus matched to the RF, only in IG layers, but not in G and SG layers ( Figure 5D ; median percent change
    in shared variance ± s.d. of the bootstrapped distribution, SG: –4.60 ± 9.58%, G: –8.31 ± 11.11%, p ≥ 0.21,
    IG: –28.8 ± 7.01%, p < 0.015).
  statistics:
  - about: SG and G, 2xRF against RF
    test: bootstrap test
    p: 0.21
    p_relation: ">"
  - about: IG, 2xRF against RF
    test: bootstrap test
    p: 0.015
    p_relation: "<"
  expected:
  - quantity: SG median change in shared variance, 2xRF against RF
    value: -4.60
    tolerance: 9.58
    unit: "%"
  - quantity: G median change in shared variance, 2xRF against RF
    value: -8.31
    tolerance: 11.11
    unit: "%"
  - quantity: IG median change in shared variance, 2xRF against RF
    value: -28.8
    tolerance: 7.01
    unit: "%"
  criterion: >-
    M1, M10, M6 and M7 on shared variance at 2xRF. The paper prints p as 0.21 or more for SG and G; the schema
    has no sign for that, and it is recorded as a lower bound. Reproduced when IG is below zero at p < 0.05, SG
    and G have p of 0.05 or more, and the medians are within tolerance. Partially reproduced when the
    significance pattern holds and a median misses, or IG holds and another layer is also significant.
- id: fig5e-per-neuron-surround-no-effect
  statement: A grating matched to the per-neuron surround does not change shared variance significantly in any
    layer (median SG 4.55%, G 10.1%, IG -37.4%).
  source: Results, Layer-dependent size tuning of network variability, paragraph 5; Figure 5E
  quote: >-
    Stimulating the per-neuron surround did not affect the shared variance in any layer ( Figure 5E ; median
    percent change in shared variance ± s.d. of the bootstrap distribution, SG: 4.55 ± 20.6%, G: 10.1 ± 20.2%,
    –37.4 ± 15.5%, p ≥ 0.12).
  statistics:
  - about: each layer, per-neuron surround against RF
    test: bootstrap test
    p: 0.12
    p_relation: ">"
  expected:
  - quantity: SG median change in shared variance, per-neuron surround against RF
    value: 4.55
    tolerance: 20.6
    unit: "%"
  - quantity: G median change in shared variance, per-neuron surround against RF
    value: 10.1
    tolerance: 20.2
    unit: "%"
  - quantity: IG median change in shared variance, per-neuron surround against RF
    value: -37.4
    tolerance: 15.5
    unit: "%"
  criterion: >-
    M1, M10, M5 (both readings), M6 and M7 on shared variance. The third value is printed without its layer
    and is read as IG, the only one left. p is printed as 0.12 or more and recorded as a lower bound. A claim
    of absence, judged on the bootstrap test, one-sided in the direction of each median as in the code (above
    zero for SG and G, below for IG). Reproduced when all three layers have p of 0.05 or more and the medians
    are within tolerance; partially reproduced when the tests agree and a median misses; not reproduced when a
    layer is significant.
- id: fig5f-far-surround-lowers-ig-shared-variance
  statement: A 26 degree grating lowers shared variance relative to an RF-sized one in IG layers (median
    -33.7%).
  source: Results, Layer-dependent size tuning of network variability, paragraph 5; Figure 5F
  quote: >-
    in IG layers, the 26° diameter stimulus significantly decreased shared variance compared to its value for a
    stimulus matched to the RF (median percent change in shared variance ± s.d. of the bootstrapped distribution
    –33.7 ± 10.99%, one-tailed bootstrap test p < 0.001; Figure 5F )
  statistics:
  - about: IG, 26 degrees against RF
    test: one-tailed bootstrap test
    p: 0.001
    p_relation: "<"
  expected:
    quantity: IG median change in shared variance, 26 degrees against RF
    value: -33.7
    tolerance: 10.99
    unit: "%"
  criterion: >-
    M1, M10, M6 and M7 on shared variance at 26 degrees. Reproduced when the IG median is below zero at p <
    0.05 and within tolerance. Partially reproduced when the test holds and the median misses.
- id: fig5f-far-surround-sg-g-unchanged
  statement: A 26 degree grating does not significantly change shared variance relative to an RF-sized one in
    SG (median 6.35%) or G layers (7.62%).
  source: Results, Layer-dependent size tuning of network variability, paragraph 5; Figure 5F
  quote: >-
    In SG and G layers, the percent change in shared variance was not significantly different from zero ( Figure
    5F ; median percent change in shared variance ± s.d. of the bootstrapped distribution, SG: 6.35 ± 16.97, G:
    7.62 ± 36.43, one-tailed bootstrap test p > 0.18)
  statistics:
  - about: SG and G, 26 degrees against RF
    test: one-tailed bootstrap test
    p: 0.18
    p_relation: ">"
  expected:
  - quantity: SG median change in shared variance, 26 degrees against RF
    value: 6.35
    tolerance: 16.97
    unit: "%"
  - quantity: G median change in shared variance, 26 degrees against RF
    value: 7.62
    tolerance: 36.43
    unit: "%"
  criterion: >-
    Same measure as fig5f-far-surround-lowers-ig-shared-variance. A claim of absence, judged on the paper's
    one-tailed test for an increase (code). Reproduced when both layers have p of 0.05 or more and medians
    within tolerance; partially reproduced when the tests agree and a median misses, or one layer agrees. The
    abstract and Discussion say that far-surround stimulation increased shared variability in SG layers; the
    paper's support for that is the mean-matched analysis (figs5-1-mean-matched-far-surround-raises-sg-g) and
    the example of Figure 4, and this test does not show it.
- id: fig5g-size-at-lowest-shared-variance
  statement: The median diameter at which shared variance is lowest is 1.86 times the RF diameter in SG, 2.22
    in G and 6.59 in IG layers.
  source: Results, Layer-dependent size tuning of network variability, paragraph 6; Figure 5G
  quote: >-
    The median stimulus diameter at the lowest shared variance (i.e. at maximum shared variance quenching)
    normalized to the RF diameter was 1.86 (1.30, 14.7, 99% CI) in SG layers, 2.22 (1.40, 14.9) in G layers, and
    6.59 (2.06, 19.9) in IG layers ( Figure 5G ).
  statistics:
  - about: SG median normalized diameter at the lowest shared variance
    ci:
      level: 0.99
      low: 1.30
      high: 14.7
  - about: G median normalized diameter at the lowest shared variance
    ci:
      level: 0.99
      low: 1.40
      high: 14.9
  - about: IG median normalized diameter at the lowest shared variance
    ci:
      level: 0.99
      low: 2.06
      high: 19.9
  expected:
  - quantity: SG median diameter at lowest shared variance, in RF diameters
    value: 1.86
  - quantity: G median diameter at lowest shared variance, in RF diameters
    value: 2.22
  - quantity: IG median diameter at lowest shared variance, in RF diameters
    value: 6.59
  criterion: >-
    M1, M10 and M12. Per MU, the diameter at the minimum of the fitted shared-variance curve divided by the
    fitted RF diameter (code Figure5BCDEFGH.py). Reproduced when the medians lie inside 1.30 to 14.7 (SG), 1.40
    to 14.9 (G) and 2.06 to 19.9 (IG) and the IG median is the largest. Partially reproduced when two medians do,
    or all three do and IG is not the largest.
- id: fig5h-size-at-highest-shared-variance
  statement: Among gratings of RF size and larger, the median diameter at which shared variance is highest is
    5.8 times the RF diameter in SG, 9.4 in G and 1.49 in IG layers.
  source: Results, Layer-dependent size tuning of network variability, paragraph 7; Figure 5H
  quote: >-
    The median surround stimulus diameter evoking the highest shared variance, normalized to the RF diameter,
    was 5.8 (1.0, 24.4) in SG, 9.4 (2.27, 45.0) in G, and 1.49 (1.0, 6.60) in IG ( Figure 5H ).
  statistics:
  - about: SG median normalized diameter at the highest shared variance
    ci:
      level: 0.99
      low: 1.0
      high: 24.4
  - about: G median normalized diameter at the highest shared variance
    ci:
      level: 0.99
      low: 2.27
      high: 45.0
  - about: IG median normalized diameter at the highest shared variance
    ci:
      level: 0.99
      low: 1.0
      high: 6.60
  expected:
  - quantity: SG median diameter at highest shared variance from the RF up, in RF diameters
    value: 5.8
  - quantity: G median diameter at highest shared variance from the RF up, in RF diameters
    value: 9.4
  - quantity: IG median diameter at highest shared variance from the RF up, in RF diameters
    value: 1.49
  criterion: >-
    M1, M10 and M12; measure as fig2h-size-at-highest-fano on the fitted shared-variance curve. The sentence
    does not give the level of its intervals; the sentence before it and the code give 99%. Reproduced when the
    medians lie inside 1.0 to 24.4 (SG), 2.27 to 45.0 (G) and 1.0 to 6.60 (IG) and the IG median is the smallest.
    Partially reproduced when two medians do, or all three do and IG is not the smallest.
- id: figs5-1-mean-matched-small-against-rf
  statement: With firing rates matched, shared variance is lower for an RF-sized than for a 0.1 degree grating
    in all layers (SG 0.25 against 0.73, G 0.15 against 0.79, IG 0.25 against 0.53).
  source: Appendix 1, Supplementary results, Mean-matched factor analysis; Figure 5-figure supplement 1
  quote: >-
    In all layers, the shared component of variability decreased when the stimulus diameter was increased from
    0.1° to a size matching the RF diameter (0.1° vs. RF mean ± s.e.m., SG: 0.73 ± 0.22 vs. 0.25 ± 0.09, G: 0.79 ±
    0.17 vs. 0.15 ± 0.03, IG: 0.53 ± 0.17 vs. 0.25 ± 0.05, p < 0.03).
  statistics:
  - about: 0.1 degrees against RF, each layer
    p: 0.03
    p_relation: "<"
  expected:
  - quantity: SG mean-matched shared variance, 0.1 degrees
    value: 0.73
    tolerance: 0.22
  - quantity: SG mean-matched shared variance, RF-sized grating
    value: 0.25
    tolerance: 0.09
  - quantity: G mean-matched shared variance, 0.1 degrees
    value: 0.79
    tolerance: 0.17
  - quantity: G mean-matched shared variance, RF-sized grating
    value: 0.15
    tolerance: 0.03
  - quantity: IG mean-matched shared variance, 0.1 degrees
    value: 0.53
    tolerance: 0.17
  - quantity: IG mean-matched shared variance, RF-sized grating
    value: 0.25
    tolerance: 0.05
  criterion: >-
    M1 and M10 at the tested diameters nearest to the RF. MUs are matched on firing rate as in M11 (Appendix 1,
    Mean-matched Factor Analysis), once per comparison as there is no time course, in bins of 5 spikes per
    second (code Figure5-figure-supplement-1-*.py), and shared variance is averaged over the matched MUs. MUs
    without a 0.1 degree grating take 0.2 (code). The test is not named; the code compares the matched samples
    with the pooled bootstrap of M11. Since the units removed are drawn at random, the result is reported over
    1000 matchings, the median p deciding (a standard choice). Reproduced when shared variance is lower at the RF
    at p < 0.05 in every layer and the means are within tolerance. Partially reproduced when the tests hold and a
    mean misses, or one or two layers hold.
- id: figs5-1-mean-matched-near-surround-no-effect
  statement: With firing rates matched, a grating of twice the RF diameter has no significant effect on shared
    variance in any layer.
  source: Appendix 1, Supplementary results, Mean-matched factor analysis; Figure 5-figure supplement 1
  quote: >-
    Near-surround stimulation (2xRF) had no significant effect on shared variance in any layer (p > 0.06).
  statistics:
  - about: RF against 2xRF, each layer
    p: 0.06
    p_relation: ">"
  criterion: >-
    Same measure and test as figs5-1-mean-matched-small-against-rf, RF against 2xRF. A claim of absence.
    Reproduced when all three layers have p of 0.05 or more, not reproduced when a layer is significant. The
    means are reported.
- id: figs5-1-mean-matched-far-surround-raises-sg-g
  statement: With firing rates matched, shared variance is higher for a 26 degree than for an RF-sized grating
    in SG (0.61 against 0.13) and G layers (0.19 against 0.09), and not significantly higher at 4 times the RF.
  source: Appendix 1, Supplementary results, Mean-matched factor analysis; Figure 5-figure supplement 1A
    and 1B
  quote: >-
    In both layers, the shared variance was significantly higher when the stimulus diameter was 26° (but not
    when it was 4xRF) compared to when it matched the RF diameter (RF vs. 4xRF mean ± s.e.m, SG: 0.20 ± 0.05 vs.
    0.37 ± 0.16, p = 0.09; G: 0.11 ± 0.02 vs. 0.17 ± 0.03, p = 0.10; RF vs. 26° mean ± s.e.m. SG: 0.13 ± 0.04 vs.
    0.61 ± 0.21, G: 0.09 ± 0.02 vs. 0.19 ± 0.04, p < 0.03)
  statistics:
  - about: SG, RF against 4xRF
    p: 0.09
  - about: G, RF against 4xRF
    p: 0.10
  - about: SG and G, RF against 26 degrees
    p: 0.03
    p_relation: "<"
  expected:
  - quantity: SG mean-matched shared variance at RF, matched to 26 degrees
    value: 0.13
    tolerance: 0.04
  - quantity: SG mean-matched shared variance at 26 degrees
    value: 0.61
    tolerance: 0.21
  - quantity: G mean-matched shared variance at RF, matched to 26 degrees
    value: 0.09
    tolerance: 0.02
  - quantity: G mean-matched shared variance at 26 degrees
    value: 0.19
    tolerance: 0.04
  - quantity: SG mean-matched shared variance at RF, matched to 4xRF
    value: 0.20
    tolerance: 0.05
  - quantity: SG mean-matched shared variance at 4xRF
    value: 0.37
    tolerance: 0.16
  - quantity: G mean-matched shared variance at RF, matched to 4xRF
    value: 0.11
    tolerance: 0.02
  - quantity: G mean-matched shared variance at 4xRF
    value: 0.17
    tolerance: 0.03
  criterion: >-
    Same measure and test as figs5-1-mean-matched-small-against-rf. Reproduced when shared variance is higher at
    26 degrees at p < 0.05 in both layers, p is 0.05 or more at 4xRF in both, and the means are within tolerance.
    Partially reproduced when the increase at 26 degrees holds in both layers and another part fails, or it holds
    in one layer. Not reproduced when it holds in neither.
- id: figs5-1-mean-matched-far-surround-ig-no-effect
  statement: With firing rates matched, gratings of 4 times the RF diameter and of 26 degrees do not
    significantly change shared variance in IG layers.
  source: Appendix 1, Supplementary results, Mean-matched factor analysis; Figure 5-figure supplement 1C
  quote: >-
    In contrast, far-surround stimulation did not affect the shared variance in IG layers (RF vs. 4xRF mean ±
    s.e.m.: 0.22 ± 0.04 vs. 0.16 ± 0.02, p = 0.09; RF vs. 26° mean ± s.e.m. 0.23 ± 0.05 vs. 0.16 ± 0.03, p = 0.15).
  statistics:
  - about: IG, RF against 4xRF
    p: 0.09
  - about: IG, RF against 26 degrees
    p: 0.15
  expected:
  - quantity: IG mean-matched shared variance at RF, matched to 4xRF
    value: 0.22
    tolerance: 0.04
  - quantity: IG mean-matched shared variance at 4xRF
    value: 0.16
    tolerance: 0.02
  - quantity: IG mean-matched shared variance at RF, matched to 26 degrees
    value: 0.23
    tolerance: 0.05
  - quantity: IG mean-matched shared variance at 26 degrees
    value: 0.16
    tolerance: 0.03
  criterion: >-
    Same measure and test as figs5-1-mean-matched-small-against-rf. A claim of absence. Reproduced when both
    comparisons have p of 0.05 or more and the means are within tolerance; partially reproduced when the tests
    agree and a mean misses; not reproduced when either is significant.
EOF
python tools/claims_check.py claims/nurminen-2026.yaml paper/10.7554-elife.86334.txt
grep -niE "—|\brather\b" claims/nurminen-2026.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/nurminen-2026.yaml'));c=d['claims'];ids=[x['id'] for x in c]
print(len(c),len(set(ids)),*[sum(k in x for x in c) for k in('quote','statistics','expected','criterion')])
print([ (x['id'],y) for x in c for y in x.get('depends_on',[]) if y not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/nurminen-2026.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("Partially reproduced when they are below 1 in one or two layers.","Partially reproduced when all three are below 1\n    and one misses its tolerance, or when one or two are below 1.")
r("(the last 300 ms, or -400 to 0 ms), averaged over diameters (code).","(the last 300 ms, or -400 to 0 ms), averaged over diameters (code). Variant: the code's window,\n#   -350 to 50 ms by its indices (organize4gpfa.py).")
open(p,'w').write(s)
E
python tools/claims_check.py claims/nurminen-2026.yaml paper/10.7554-elife.86334.txt; ls -la scripts .idea; git status --short claims; awk 'length>125' claims/nurminen-2026.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/nurminen-2026.yaml` with 52 claims. The checker reports 0 problems, with every quote and statistical value found in the text. Nothing is committed.

**Text read:** the eLife version of record (PMC12931924), with Methods, all legends, and Appendix 1 (supplementary methods and results). No PDF was supplied, so I looked at no figures. On Dryad I read only the title and description.

**Code read:** `nurminenlab/variability-sizetuning-analysis` at `056d7f8` and `nurminenlab/Preprocessing` at `c9f57d9`. I did not open the precomputed results in the first repository. One script has a pasted single-unit test output in a comment, which I saw; the file discloses it at the claim it affects.

**Counts**

| | Claims |
|---|---|
| Total | 52 |
| With a quote | 52 |
| With statistics | 36 |
| With expected values | 34 |
| With a criterion | 52 |

**Details left open, with the readings named**
- **Rate and Fano-factor fits:** the code fits five parameters per ratio-of-Gaussians function. They are read with or without an additive offset.
- **Per-neuron surround:** the slope has risen by 10% of its minimum, or has recovered to 0.1 times the minimum (the code's version).
- **Factor Analysis counts:** one 300 ms count per trial, or 80 ms bins over 400 ms (from the code). Each is run with and without a square root.
- **RF diameter for normalized sizes (Figures 2G, 3C):** the fitted peak, or the tested diameter with the highest response.
- **Suppression by response class:** the index is taken from fitted or measured rates.
- **Size of significant increases and decreases:** changes at 26°, or the code's variable, which later tests overwrite.
- **Unit with a 564% change (Figure 2K):** kept or removed.
- **Small-stimulus tests:**
  - Figure 3B: one-sided or two-sided test.
  - Amplifier counts: any diameter, or only those below the RF.
  - Figure 3C: outliers kept or removed.
  - Figure 3D: paired or independent t-test, one-sided or two-sided.
- **Mean matching, smallest stimulus:** each unit's smallest diameter, or 0.2°.
- **Single-unit sample:** all tuned units, or the code's hand-picked set.

Where the Methods and code disagree, the Methods are followed and the code is a named variant. The main case is the baseline window: the code's runs to 120 ms after stimulus onset.

**Missing or unreadable in the paper**
- The helper library `data_analysislib` is not public. It holds the fit functions, mean matching and outlier rule.
- The amplifier baseline-rate p-value is garbled ("2 –12"), so it is not recorded.
- The IG single-unit median and interval ("1.8, 2.6, 5.3") cannot be read as printed.
- The SG mean-matched comparison at 26° prints one value where two are needed.
- The single-unit exclusions do not add up: 24 minus 8 is given as 17.
- The example units and the Figure 4 penetration are identified only in the code.
- The abstract and Discussion say large stimuli raise shared variability in SG layers. The main test in Figure 5F is not significant, and only the mean-matched analysis and the Figure 4 example support it.

## End of run

36 turns, 9 minutes, $4.02 at API prices, result: success.
