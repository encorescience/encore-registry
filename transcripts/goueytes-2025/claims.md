# goueytes-2025 · claims · run 53314192014

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -40; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py | head -80
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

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
402:### 3. Write the entry
536:### 4. Lock, check and run
556:### 5. Record the attempt
695:### 6. Hand over for verification
733:## Repeat attempts
799:## Local and remote datasets
822:## Verifier
826:### Round 1: without the author's conclusions
851:### Round 2: with the author's conclusions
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
ls -la paper; wc paper/*.txt; wc -l tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 160
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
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
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/claims_check.py; which pdftotext; python -c "import fitz" ; python -c "import pypdf"
```

```
Exit code 1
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
[... 101 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-025-61744-8.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-025-61744-8.supp-41467_2025_61744_MOESM1_ESM.pdf",
 "pages": "1-20"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 "https://api.osf.io/v2/nodes/2kt97/files/osfstorage/?page%5Bsize%5D=100" | head -c 6000; which pdftotext pdftoppm mutool gs; python --version; git status --short | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python -m pip install -q --target "$TMPDIR/pylib" pymupdf 2>&1 | tail -3; mkdir -p "$TMPDIR/s"; cat > "$TMPDIR/x.py" <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import fitz
for i in (1,2):
    d=fitz.open(f"paper/10.1038-s41467-025-61744-8.supp-41467_2025_61744_MOESM{i}_ESM.pdf")
    t="\n".join(f"=== PAGE {n+1}\n"+p.get_text() for n,p in enumerate(d))
    open(f"{sys.argv[2]}/supp{i}.txt","w").write(t); print(i,len(d),len(t))
E
python -I "$TMPDIR/x.py" "$TMPDIR/pylib" "$TMPDIR/s"; echo "$TMPDIR"
```

**Agent calls Bash**

```bash
cd "$TMPDIR"; for u in nodes/2kt97/ nodes/2kt97/files/ nodes/2kt97/children/ nodes/2kt97/linked_nodes/ registrations/2kt97/ nodes/2kt97/registrations/; do echo "## $u"; curl -sS -m 60 "https://api.osf.io/v2/$u" | head -c 3500; echo; done
```

Result: not kept, because it reads the paper's text.

Result: the fetched text is not kept.

**Agent**

The supplement text extracted fine. The OSF project holds only a linked GitLab repository, so I'm reading both next.

**Agent calls Bash**

```bash
cat "$TMPDIR/s/supp1.txt" "$TMPDIR/s/supp2.txt"
```

```
=== PAGE 1
Supplementary information 
 
Supplementary Notes 
Model supplementary results 
The fitted bound was 45.50 (SE = 3.59), the drift rate was 0.019 (SE = 0.002) and the 
non-decision time was 0.16 s (SE = 0.03). The bound for high confidence was 39.27 (SE = 
3.12) and the readout time was 0.30 s (SE = 0.09) after the decision.  
 
Figure S1. Between-participant correlation between observed and simulated data. A. Mean decision times 
(Spearman R = 0.96, p < 0.001 for correct trials, R = 0.90, p < 0.001 for error trials). B. mean response 
accuracies (R = 0.63, p = 0.014). C. Proportion of high confidence ratings (R = 0.96, p < 0.001 for correct trials, R 
= 0.90, p < 0.001 for error trials). D. Mean CoM timing (R = -0.24, p = 0.58)  
 
Model fitting with control data 
We also fitted our computational model to behavioural data from 13 healthy controls (7 
females, mean age = 43.5, sd = 11.7). As observed with individuals with epilepsy, the model 
was successful in predicting performance, decision times and confidence. 
 
 
[... 664 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR"; curl -sS -m 60 "https://api.osf.io/v2/nodes/2kt97/files/gitlab/?page%5Bsize%5D=100" | python3 -c "
import json,sys
d=json.load(sys.stdin)
for x in d.get('data',[]): print(x['attributes']['kind'],x['attributes'].get('materialized_path'),x['attributes'].get('size'),x['attributes'].get('extra'),x['links'].get('download') or x['links'].get('upload'), x['links'])
print(d.get('errors'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR"; curl -sS -m 60 "https://files.osf.io/v1/resources/2kt97/providers/gitlab/?meta=" | head -c 1500; echo; curl -sS -m 60 "https://api.osf.io/v2/nodes/2kt97/logs/?page%5Bsize%5D=100" | python3 -c "
import json,sys
d=json.load(sys.stdin)
for x in d['data']:
  a=x['attributes']; p={k:v for k,v in a['params'].items() if v and k not in('contributors',)}
  print(a['date'][:10],a['action'],json.dumps(p)[:300])"
curl -sS -m 60 "https://api.osf.io/v2/nodes/2kt97/addons/" | head -c 800; echo
curl -sS -m 60 "https://gitlab.com/api/v4/projects?search=ds006253" | head -c 500
```

Result: the fetched text is not kept.

**Agent**

The OSF log names the repository, `nfaivre/meta_rdk_public` on GitLab. Trying it directly.

**Agent calls Bash**

```bash
mkdir -p "$TMPDIR/code"; cd "$TMPDIR/code"
for h in gitlab.com; do curl -sS -m 60 "https://$h/api/v4/projects/nfaivre%2Fmeta_rdk_public" | head -c 1200; echo; done
curl -sS -m 60 "https://gitlab.com/api/v4/projects/nfaivre%2Fmeta_rdk_public/repository/commits?per_page=5" | head -c 1500; echo
curl -sS -m 60 "https://gitlab.com/api/v4/projects/nfaivre%2Fmeta_rdk_public/repository/tree?recursive=true&per_page=100" | python3 -c "
import json,sys
for x in json.load(sys.stdin): print(x['type'],x['path'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; S=4c3c988e42e806398381a059e947b43f9f5c262f
curl -sSL -m 300 "https://gitlab.com/api/v4/projects/nfaivre%2Fmeta_rdk_public/repository/archive.tar.gz?sha=$S" -o a.tgz; mkdir r; tar xzf a.tgz -C r --strip-components=1 --exclude='data_summary*.csv'
cat > "$TMPDIR/nb.py" <<'E'
import json,sys,glob,os
out=sys.argv[2]; os.makedirs(out,exist_ok=True)
for f in sorted(glob.glob(sys.argv[1]+"/Analysis/*.ipynb")):
    d=json.load(open(f)); t=""
    for i,c in enumerate(d["cells"]): t+=f"# --- cell {i} {c['cell_type']}\n"+"".join(c["source"])+"\n"
    n=os.path.join(out,os.path.basename(f)[:-6]+".py"); open(n,"w").write(t); print(os.path.basename(n),len(t))
E
python3 -I "$TMPDIR/nb.py" r nb; cat r/README.md; wc -c r/Analysis/*.py r/Model/*.m r/Model/functions/*.m; ls -R r/Preprocessing
```

Result: the fetched text is not kept.

**Agent**

I extracted the code without notebook outputs or the two data-summary CSVs, which keeps me blind to the data. Reading the analyses now.

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; cat nb/00*.py nb/01a*.py
```

```
<persisted-output>
Output too large (33.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d068d899-62c4-43d5-8e39-203748511942/tool-results/bp0tdnkv9.txt

Preview (first 2KB):
# --- cell 0 code
### Cell magic and other
%run imports.py
%load_ext autoreload
%autoreload 2
import cf
import pickle
mars_atlas = pd.read_csv(cf.mars_atlas_path)
# --- cell 1 markdown
## Extracting all data
# --- cell 2 code
# %%time
global_data = {}
for sub in cf.subs:
    
    #read all info from subject
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; cat r/Analysis/func.py
```

```
<persisted-output>
Output too large (32KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d068d899-62c4-43d5-8e39-203748511942/tool-results/bkqv602nr.txt

Preview (first 2KB):
def mult_along_axis(A, B, axis):
    import numpy as np
    # ensure we're working with Numpy arrays
    A = np.array(A)
    B = np.array(B)

    # shape check
    if axis >= A.ndim:
        raise AxisError(axis, A.ndim)
    if A.shape[axis] != B.size:
        raise ValueError(
            "Length of 'A' along the given axis must be the same as B.size"
            )

    # np.broadcast_to puts the new axis as the last axis, so 
    # we swap the given axis with the last one, to determine the
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; cat nb/02a*.py nb/02b*.py
```

```
# --- cell 0 code
%run imports.py
%load_ext autoreload
%autoreload 2
import cf
from sklearn.linear_model import LinearRegression
from scipy.stats import spearmanr
import pickle
mars_atlas = pd.read_csv(cf.mars_atlas_path)
# --- cell 1 code
### Loading dataset
with open('sub_dataset.pickle', 'rb') as handle:
    data = pickle.load(handle)
# --- cell 2 markdown
### Selecting Responsive electrodes
# --- cell 3 code
data_path = cf.data_path
resp_el_new = {}
total_el = 0
resp_el_count = 0
[... 517 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; cat r/Analysis/imports.py r/Analysis/cf.py; diff nb/02b*.py nb/02c*.py; cat nb/03a*.py
```

```
import mne as mne
import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as sp
import scipy as ss
import pandas as pd
import h5py
#import mat73
import pooch
from mne.datasets import fetch_fsaverage
from statsmodels.stats.multitest import fdrcorrection
from statsmodels.stats.multitest import multipletests

from scipy.optimize import curve_fit
import scipy.stats as sp
import scipy as ss
from matplotlib import colors
#from mlxtend.evaluate import permutation_test
from random import randrange
from random import sample
[... 492 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; diff nb/03a*.py nb/03b*.py; cat nb/03c*.py
```

```
2c2
< ### GLM RT analysis + plot coefficients/record delay of first/last significant effect
---
> ### GLM conf analysis + plot coefficients/record delay of first/last significant effect
41c41
< ### Applying mix GLM to test effect of RTs on Hga and saving corrected p_values by data point
---
> ### Applying mix GLM to test effect of conf on Hga and saving corrected p_values by data point
49,51c49,51
<     
<     dict_stim = {'sub':[], 'Hg':[], 'ts':[], 'RT':[], 'el':[], 'conf':[]}
<     dict_move = {'sub':[], 'Hg':[], 'ts':[], 'RT':[], 'el':[], 'conf':[]}
---
> 
>     dict_stim = {'sub':[], 'Hg':[], 'ts':[], 'el':[], 'conf':[]}
>     dict_move = {'sub':[], 'Hg':[], 'ts':[], 'el':[], 'conf':[]}
53c53
<         if sub in data.keys() and sub in EA_el.keys():
---
>         if sub in data.keys() and sub in EA_el.keys() and sub not in cf.subs_conf:
[... 408 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; sed -n 30,400p nb/00*.py
```

```
global_data[sub]['trialonset'] = trialonset
        global_data[sub]['stimonset'] = stimonset
        global_data[sub]['moveonset'] = move_onset
        global_data[sub]['trialoffset'] = trial_offset
        #Trial characteristics
        global_data[sub]['RT_click'] = RT
        global_data[sub]['RT_mv'] = RT_mv
        global_data[sub]['outcome'] = trial_outcome2
        global_data[sub]['conf'] = confidence
        global_data[sub]['CoM'] = ch_mind
        global_data[sub]['RT_CoM'] = RT_chmind
        global_data[sub]['direction'] = stim_direction
        global_data[sub]['vmax'] = vmax
        global_data[sub]['good_trials'] = good_trial_index
        
        #ephys data
        epoch_stim = select_window_index_var(data_time, data_trial, cf.window_stim[0], cf.window_stim[1], stimonset, sampling_freq, good_trial_index, trialonset, RT_mv)
        epoch_stim_reg = select_window_index(data_time, data_trial, cf.window_stim[0], cf.window_stim[1], stimonset, sampling_freq, good_trial_index, trialonset)
        epoch_move_reg = select_window_index(data_time, data_trial, cf.window_move[0], cf.window_move[1], move_onset, sampling_freq, good_trial_index, trialonset)

[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; cat nb/01a*.py
```

```
# --- cell 0 markdown
### Script containing all analysis regarding behaviour (descriptive + GLMs) as well as code to extract behavioural info for race model 
### + comparison between patients and control for data and model output
# --- cell 1 code
%run imports.py
import cf
from os.path import dirname, join as pjoin
import scipy.io as sio
# --- cell 2 markdown
### Loading all behavioural data into a dataframe
# --- cell 3 markdown
Loading only short trials
# --- cell 4 code
summary = {}
df_list = []
all_RT, all_conf, all_outcome, all_clicks = [],[],[],[]
sub_perf = []
sub_conf = []

for sub in cf.subs:
[... 403 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; sed -n 60,420p r/Analysis/func.py
```

```
trial_list.append(split)
        el_list.append(trial_list)
    return el_list


def read_sub_data_behav(sub, min_RT, max_RT):
    import numpy as np
    import pandas as pd
    import pickle
    import cf
    
    ### Path to bids folder
    data_path = cf.data_path
    der_path = cf.der_path
    subject_ids = pd.read_csv('subject_ids.txt', sep="\t")
    bad_trials = subject_ids[subject_ids['subject'] == sub]['bad trials'].tolist()
    if bad_trials[0] == 'none':
        bad_trials = []   
    else:
        bad_trials = list(map(int, bad_trials[0].split(',')))
[... 342 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; sed -n 420,900p r/Analysis/func.py; cat nb/SI_fig04*.py nb/SI_fig14*.py; cat r/Preprocessing/functions/extract_chmind.m r/Preprocessing/functions/extract_mvonset.m r/Preprocessing/functions/recompute_movonset.m
```

```
<persisted-output>
Output too large (37.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d068d899-62c4-43d5-8e39-203748511942/tool-results/bkzwzwlmv.txt

Preview (first 2KB):
    p_values = np.ones(int((window[0]+window[1])*downsample))
    return_pvalues = np.ones(int((window[0]+window[1])*downsample))
    cor_low = int((cor_window[0]+window[0])*downsample)
    cor_high =  int((cor_window[1]+window[0])*downsample)
    if len(data)!=0:

        for ts in range(0, int((window[0]+window[1])*downsample)):#For every timestamp after downsampling
            formula = 'Hg~'+var
            gamma_res = smf.glm(formula = formula, data = data.loc[data["ts"] == ts], family=sm.families.Gamma(link=sm.families.links.log())).fit()

            p_values[ts] = gamma_res.pvalues[1]
        corrected_logic, corrected_pvalues = fdrcorrection(p_values[cor_low:cor_high],0.05, 'i')
        return_pvalues[cor_low:cor_high] = corrected_pvalues
    return return_pvalues


[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/r/Model"; cat config.m paramset.m step1_fitrt.m step2_fitconf.m step3_modelcomp.m step4_analyse.m
```

```
%========================================================
%   Configuration
%   
%   Goueytes et al, 2025
%   A functional overlap between evidence accumulation, confidence, 
%       and changes of mind in the insula and pre-supplementary motor area
%      
%   Michael Pereira <[removed: an e-mail address]>
%   25/01/2024
%========================================================

opts = struct();

% The directory containing the behavioral files 
opts.data_path = 'model/';

% The list of subjects to fit
opts.sel_pat = {'sub-pat01', 'sub-pat02','sub-pat03','sub-pat04','sub-pat06', ...
    'sub-pat07', 'sub-pat08', 'sub-pat09', 'sub-pat10', 'sub-pat12','sub-pat13', ...
    'sub-pat18', 'sub-pat19', 'sub-pat22', 'sub-pat23'}; % removed 'sub-pat17' coz bad confidence 
[... 844 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; diff nb/03a*.py nb/SI_r1*.py | head -150; diff nb/03a*.py nb/04a*.py | head -60; sed -n 1,140p nb/SI_fig05*.py; cat r/Preprocessing/step2_2*.m r/Preprocessing/step2_3*.m
```

```
<persisted-output>
Output too large (31.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d068d899-62c4-43d5-8e39-203748511942/tool-results/b5yrnbls1.txt

Preview (first 2KB):
2c2
< ### GLM RT analysis + plot coefficients/record delay of first/last significant effect
---
> ### GLM RT/conf interaction analysis
21,23c21,27
< # --- cell 3 markdown
< ### Loading data
< # --- cell 4 code
---
> 
> ### Load P-values from original model
> with open('pval_GLM_conf_stim_CA_EA.pickle', 'rb') as handle:
>         p_vals_stim = pickle.load(handle)
> with open('pval_GLM_conf_move_CA_EA.pickle', 'rb') as handle:
>         p_vals_move = pickle.load(handle)
> # --- cell 3 code
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; cat nb/SI_fig04*.py nb/SI_fig14*.py; cat r/Preprocessing/functions/extract_chmind.m
```

```
# --- cell 0 markdown
### Imports
# --- cell 1 code
%run imports.py
%load_ext autoreload
%autoreload 2
from scipy.stats import bootstrap
from scipy.signal import resample
rng = np.random.default_rng()
import scipy.stats as stats
import random as rand
import pickle
import cf
import random
from scipy.signal import savgol_filter
from scipy.stats import mannwhitneyu
import seaborn as sns

mars_atlas = pd.read_csv(cf.mars_atlas_path)
# --- cell 2 markdown
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; cat r/Preprocessing/functions/extract_mvonset.m r/Preprocessing/functions/recompute_movonset.m; sed -n 50,140p nb/SI_r1*.py; cat r/Preprocessing/step2_3*.m
```

```
function [mv_onset, ch_mind, rt_chmind, pos] = extract_mvonset(P) 
dt = 1/60;
sgwin = 5;

%trans = 0.03/0.016;

[b,g] = sgolay(2,sgwin);

%velthr = 0.25;
velthr = 0.2;
velthrchmind = 0.1;

method = 'sgolay';

    
[nb,nt] = size(P.stimonset);
% set the starting threshold on vertical position at 25% of full
% distance
ythr = P.design.initclick(2)-1/4*(P.design.initclick(2)-P.design.resprectL(4));
% set the middle
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; cat r/Preprocessing/step2_2*.m; grep -n "glmer\|lmer\|formula\|run_\|vel" nb/04a*.py r/Analysis/func.py | head -60; sed -n 60,110p nb/SI_fig05*.py
```

```
%========================================================
%
%   Processing STEP 2_2
%   Read TRC files and filter in frequency bands defined in config
%
%   Read channel tsv file, you need to have done the visual inspection at
%   this point to tag bad channels! Otherwise bad electrodes might be
%   used to create bipolar pairs.
%
%   Michael Pereira <[removed: an e-mail address]>
%   2 Sep 2021

%
%========================================================

clear
% Get config
conf = getconfig();
% Load toolboxes
addpath(conf.dir.fieldtrip);
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; cat nb/SI_r2a*.py | head -150; cat r/Preprocessing/step1_2*.m | head -220; cat r/Model/Figure5A_B.m r/Model/Figure6B.m
```

```
# --- cell 0 code
%run imports.py
%load_ext autoreload
%autoreload 2
import cf
import seaborn as sns; sns.set_theme()
import numpy as np
import scipy.stats as sp
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from scipy.stats import spearmanr
import pickle
import multiprocessing as mp
from scipy.signal import resample

# --- cell 1 code
### Loading dataset
with open('sub_dataset.pickle', 'rb') as handle:
    data = pickle.load(handle)
mars_atlas = pd.read_csv(cf.mars_atlas_path)
[... 532 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; cat r/Model/Figure1C*.m; cat r/Model/functions/evacc.m r/Model/functions/fitrt.m r/Model/functions/fitconf.m; grep -n -i "auc\|auroc\|aroc\|roc" -r nb r --include=*.m --include=*.py | head
```

```
if ~exist('output','var')
    error('You need to run step4_analyse.m first');
end

figure(); hold on;
ext = 0.1; ms = 8; lw = 1.5;
for i=1:length(subject)
    e = ext*rand(2);
    sc = scatter(1+e(1),output.conferr2(i),'o','MarkerFaceColor',opts.color.err); sc.MarkerFaceAlpha = 0.5;
    sc = scatter(2+e(1),output.simconferr2(i),'s','MarkerFaceColor',opts.color.err); sc.MarkerFaceAlpha = 0.5;
    plot([1,2]+e(1),[output.conferr2(i),output.simconferr2(i)],'-','Color',opts.color.err);
    sc = scatter(3+e(2),output.confcor2(i),'o','MarkerFaceColor',opts.color.cor);sc.MarkerFaceAlpha = 0.5;
    sc = scatter(4+e(2),output.simconfcor2(i),'s','MarkerFaceColor',opts.color.cor);sc.MarkerFaceAlpha = 0.5;
    plot([3,4]+e(1),[output.confcor2(i),output.simconfcor2(i)],'-','Color',opts.color.cor);
    
    
end
plot([1,2],mean([output.conferr2;output.simconferr2],2),'-','Color',opts.color.err,'LineWidth',lw);
plot([3,4],mean([output.confcor2;output.simconfcor2],2),'-','Color',opts.color.cor,'LineWidth',lw);

[... 492 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -rn "claims_check" .github docs tools --include=* | grep -v "^docs/protocol" | head -20; grep -rln "goueytes\|ds006253" --include=*.yaml --include=*.md --include=*.json . | head; ls papers/datasets | head; grep -rl "inferred:" claims | head -5; python - <<'E'
import yaml,glob
for f in glob.glob('papers/**/*goueytes*',recursive=True): print(f); print(open(f).read())
E
```

**Agent calls Bash**

```bash
grep -n -B2 -A25 "paper/" .github/workflows/papers.yml | head -150; cat "$TMPDIR/code/r/Analysis/subject_ids.txt" | cut -c1-60; cat "$TMPDIR/code/r/Preprocessing/getconfig.m" | head -80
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
[... 376 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds006253.yaml; python -c "
import json
d=json.load(open('targets/openneuro.json'))
def f(x):
    if isinstance(x,dict):
        if 'ds006253' in json.dumps(x) and not any('ds006253' in json.dumps(v) and isinstance(v,(dict,list)) for v in x.values()): print(json.dumps(x)[:2500])
        else: [f(v) for v in x.values()]
    elif isinstance(x,list): [f(v) for v in x]
f(d)"; head -60 claims/cavanagh-2019-joint.yaml; cat "$TMPDIR/code/r/Model/step5_simulate.m" | head -230; cat "$TMPDIR/code/r/Model/functions/dv2conf.m"; grep -n sgwin "$TMPDIR/code/r/Preprocessing/getconfig.m"; cat "$TMPDIR/code/r/Analysis/research.ipynb" | head -5
```

```
# Whether each paper OpenNeuro:ds006253 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds006253
date: '2027-01-02'
papers:
- doi: 10.1038/s41467-025-61744-8
  relation: given
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others:
    - OSF:2kt97
  verdict: primary
  by: agent
  reason: The paper deposits its behavioural and high-gamma data in this dataset, and the 21 patients, task and technique match; the OSF record it also names holds scripts. The raw neural data are not in the dataset (on request only), and the metadata lists only patients, not the 13 healthy controls.
  evidence:
  - source: Data availability
[... 458 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/nb"; sed -n 68,112p 02c*.py; echo ======; cat SI_r2b*.py | sed -n 15,110p; echo =====; diff 02a*.py SI_fig08a*.py | head -60; diff 02a*.py SI_fig08b*.py | head -60; sed -n 76,137p 04a*.py; sed -n 140,175p SI_r1*.py
```

```
from ipywidgets import IntProgress
from IPython.display import display
# --- cell 6 code
# %%time
x_axis = np.linspace(-cf.window_stim[0], cf.window_stim[1], int((cf.window_stim[0]+cf.window_stim[1])*cf.sampling_freq))
x_axis_move = np.linspace(-cf.window_move[0], cf.window_move[1], int((cf.window_move[0]+cf.window_move[1])*cf.sampling_freq))
conf_el = {}
for i, sub in enumerate(cf.subs):
    if sub in data.keys() and sub not in cf.subs_conf:
        conf_el[sub] = {}
        for ROI in cf.ROIs.keys():
            conf_el[sub][ROI] = []

n_perm = cf.n_permutations
conf_el_perm = []

f = IntProgress(min=0, max=n_perm) # instantiate the bar
display(f) # display the bar

for it in range(0, n_perm):
[... 313 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; sed -n 666,800p r/Analysis/func.py; diff nb/03a*.py nb/SI_fig07*.py | head -90; diff nb/03a*.py nb/SI_fig08c*.py | head -60; grep -n "biconf\|triconf\|contconf" -r nb r/Model | head -20; sed -n 20,62p nb/SI_fig05*.py; cut -d, -f1-3 r/Analysis/mars_atlas_ref.csv | head -5; git status --short claims paper
```

```
Exit code 128
def run_MGLM_EA_coh_plus(p_crit, window, an_window, downsample, data, var, nest): 
    
#     load_ext rpy2.ipython
    from rpy2.robjects.packages import importr
    import rpy2.robjects as ro
    from rpy2.robjects import pandas2ri
    from rpy2.robjects.conversion import localconverter
    stat = importr('stats')
    lme4 = importr('lme4')
    base = importr('base')
#     lmertest = importr('lmerTest')
    import numpy as np
    import pandas as pd
    import scipy.stats as sp
    from statsmodels.stats.multitest import fdrcorrection
    import warnings
    warnings.filterwarnings('ignore')
    
    gf = stat.Gamma(link = 'log')
[... 230 more lines not kept]
```

**Agent**

Everything needed is in hand: the main text, the supplement, and the code at commit 4c3c988e. Writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/goueytes-2025.yaml <<'E'
# Claims for Goueytes et al. (2025), Nature Communications 16, 6998, doi:10.1038/s41467-025-61744-8,
# "Evidence accumulation in the pre-supplementary motor area and insula drives confidence and changes of
# mind". Data in OPENNEURO:ds006253.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md. The dataset's files were not opened. What its archive page says
# was read only as the registry records it (papers/match/openneuro-ds006253.yaml and the entry in
# targets/openneuro.json: name, 21 subjects, folder names).
#
# TEXT READ. The version of record as served by PubMed Central (PMC12311133, JATS flattened), main text with
# Methods, legends and Table 1, and the Supplementary Information PDF (MOESM1, 18 pages, Figures S1 to S14,
# Tables S1 to S4), read as text extracted from the PDF. The second PDF (MOESM2) holds only a "Please wait"
# page. No image of a main figure was at hand, so values shown only inside figures are not given.
# Claims whose source says "Supplementary Information" quote that PDF. To check them, give the quote checker
# the supplement's extracted text as a second file; against the main text alone their quotes are not found.
#
# CODE READ. The paper links OSF 2KT97, whose only content is a linked GitLab repository,
# gitlab.com/nfaivre/meta_rdk_public, read at commit 4c3c988e42e806398381a059e947b43f9f5c262f (2025-07-31).
# It holds the task (Paradigm), MATLAB preprocessing (Preprocessing), Python notebooks (Analysis) and the
# race model (Model). Only the source of the notebooks was read, not their saved outputs. Not opened:
# Model/data_summary_pat.csv and data_summary_ctr.csv (trial tables of patients and controls). Not in the
# code: the AUROC, the single-channel test of accuracy, the analyses of motion direction and of population
# codes, the split of confidence into two bins for the model, and the saved model fits.
#
# DATA THE PAPER USED. 24 patients with drug-resistant focal epilepsy recorded, 21 included (8 female), ids
# 1 to 10, 12 to 14 and 16 to 23 (Table S3). Four are left out of the confidence analyses (the code names
# sub-05, sub-16, sub-20, sub-21). 14 enter the change-of-mind (CoM) analyses, 15 the race model (code:
# 1, 2, 3, 4, 6, 7, 8, 9, 10, 12, 13, 18, 19, 22, 23). 13 healthy controls, behaviour only.
# Task: random-dot motion, left or right, answered by moving the mouse to a target (limit 6 s), then
# confidence from 0 (sure incorrect) to 100 (sure correct). Coherence kept near 71% correct by a staircase.
# Per trial: stimulus onset, movement onset (the decision time, DT), click time, accuracy at the click,
# confidence, CoM and CoM onset, coherence, mouse velocity. sEEG at 512 Hz, bipolar, high-gamma (HGA, 70 to
# 150 Hz), with MNI position and MarsAtlas label per channel. The paper says the behavioural and high-gamma
# data are deposited and the raw signals are available on request.
# Names in the code: 'sensorimotor' is the pSMA, 'IFG' the IFC, 'RT_mv' the DT, 'outcome' accuracy.
#
# SHARED METHODS. Criteria refer to these by letter; the source is in brackets.
#   A Trials [Methods, Behavioural analyses and Trial segmentation; func.py]. DT from 100 to 2500 ms, no CoM,
#     and for HGA correct trials only. The code also drops trials marked as artifacts (subject_ids.txt),
#     trials with less than 2 s of signal after stimulus onset (HGA only), participants with fewer than 50
#     trials left (HGA only), and every trial with confidence of 0.5 or less on a 0 to 1 scale. The paper
#     does not mention this last rule. As the Methods are silent the code is followed, and the result with
#     those trials kept is shown as a variant.
#   B Windows [Methods, Trial segmentation and Generalised mixed-effects linear models]. Stimulus-aligned
#     models from 200 to 1000 ms after stimulus onset; movement-aligned from -400 to 400 ms around DT.
#   C HGA [Methods, sEEG data collection and preprocessing; step2_2, step2_3]. Seven 20 Hz bands, envelope,
#     divided by the mean of the 500 ms before the stimulus, averaged, smoothed with a second-order
#     Savitzky-Golay filter (400 ms in the Methods, about 200 ms in the code). The deposited HGA is used as is.
#   D ROIs [Table S1; cf.py]. MarsAtlas labels. Visual VCcm, VCrm, Cu; parietal SPC, SPCm, IPCd; pSMA PMdl,
#     PMdm; dlPFC Pfrdli, Pfrdls; IFC PFrvl, PMrv; OFC OFCv, OFCvm, OFCvl; insula Insula. Grey matter only
#     (code: a pair is dropped when both contacts are in white matter). Channels checked by hand against the
#     MRI [Methods, Channel selection] are listed in cf.py: AI_el move to the insula, RM_el are dropped.
#   E Responsive channels. Three descriptions disagree. (a) Methods, Channel selection: one-sided t test,
#     mean HGA from 200 ms to median DT above that of the 500 ms before the stimulus. (b) Results,
#     Identification of task-selective sEEG channels: Mann-Whitney U test, baseline -500 to -100 ms. (c) The
#     code (02a): one-sided two-sample t test over trials, baseline -500 to +100 ms. All at p < 0.05,
#     uncorrected. Trials are all those kept in A before CoM and errors are removed (code). (a) is the main
#     reading, as the Methods come first. Later claims use the channels of (a) and show (b) and (c).
#   F EA-candidate channels [Methods, Evidence accumulation-candidate channels; 02a]. Per trial, a line fitted to
#     HGA at 512 Hz from stimulus onset to DT; the slopes correlated with DT over trials; kept when p < 0.05
#     (two-sided in the code) and negative. Spearman in the Methods and the code; the Results say Pearson,
#     shown as a variant.
#   G Permutation test [Methods, same section; 02a, 02b]. 1000 shuffles within participant, the count of
#     selected channels recomputed each time, p = (C + 1) / (1000 + 1), C the shuffles whose count is at
#     least the observed one.
#   H ROI models [Methods, Generalised mixed-effects linear models; 03a, 03b, func.py]. HGA resampled to 64 Hz,
#     absolute value (code); per time point a gamma mixed model with log link (lme4 glmer),
#     Hga ~ X + (1|Participant/channel), or (1|channel) when one participant contributes (code); Wald p;
#     Benjamini-Hochberg over the window of B. EA-candidate channels of the ROI, from participants with more
#     than 10 trials; the code skips an ROI with a single channel. X is DT, or confidence without the four
#     excluded participants. Peak latency is the time in the window where the coefficient is most negative
#     (DT) or most positive (confidence).
#   I Race model [Methods, Evidence accumulation model; Model/*.m]. Two accumulators, noise correlation
#     -sqrt(0.5), non-decision time sd 60 ms, 1 ms steps, lower bound 0, 1000 simulated trials. Free: drift,
#     bound, non-decision time, fitted per participant by Nelder-Mead from 24 starting points on a
#     Kolmogorov-Smirnov likelihood of DT signed by accuracy. Then a confidence threshold, for each of 11 readout
#     times from 0 to 1 s after the decision, on the balance of evidence. Trials as A, errors kept.
#     Open: how confidence is split into two bins. The readings are a median split per participant (as the
#     paper's figures do for HGA) and a split at the middle of each participant's range of ratings.
#
# NOT GIVEN A CLAIM: the simulations of Figures S12 and S13, which use no recorded data.
schema_version: 2
paper: doi:10.1038/s41467-025-61744-8
claims:
- id: behaviour-descriptives
  statement: Patients performed the task with a mean accuracy of 78.76% at click time, a mean confidence
    of 78.81%, a mean decision time of 1.43 s and a mean click time of 2.89 s.
  source: Results, Behavioural results, paragraph 1
  quote: All patients were able to perform the task, with an average response accuracy computed at click
    time of 78.76% (sd = 6.78%), an average confidence judgement of 78.81% (sd = 15.27%), a mean decision
    time of 1.43 s (sd = 1.1 s) and a mean response click time of 2.89 s (sd = 1.36 s)
  expected:
  - quantity: mean response accuracy at click time
    value: 78.76
    tolerance: 7.876
    unit: '%'
  - quantity: mean confidence
    value: 78.81
    tolerance: 7.881
    unit: '%'
  - quantity: mean decision time
    value: 1.43
    tolerance: 0.143
    unit: s
  - quantity: mean click time
    value: 2.89
    tolerance: 0.289
    unit: s
  criterion: The tolerance is 10%, as the sd given is the spread of the data and not the uncertainty of the
    mean. The paper does not say which trials enter or whether means are over trials or participants. The
    code (01a_summary_behaviour) averages accuracy over the 21 participants and the other three over
    pooled trials, CoM trials included, with the times taken before the 2.5 s limit (up to 6 s), and prints
    accuracy and confidence under the limit. Readings are (a) the code's; (b) all four with trials up to
    6 s; (c) all four under the 2.5 s limit; each with means over pooled trials and over participants, and
    with and without the code's confidence rule (method A). Reproduced when all four values are
    within tolerance under one reading, partially reproduced when two or three are.
- id: behaviour-long-decision-times
  statement: 17.02% of trials had a decision time longer than 2.5 s and were excluded.
  source: Results, Behavioural results, paragraph 1
  quote: All trials with decision time >2.5 s (17.02% of total trials) were excluded from further analyses
  expected:
    quantity: share of trials with a decision time above 2.5 s
    value: 17.02
    tolerance: 1.702
    unit: '%'
  criterion: Share of pooled trials of the 21 patients. The denominator has two readings, (a) as the
    code (01a), trials with DT above 0.1 s and up to 6 s left after the other rules of method A; (b) all
    trials with a response. The Methods give the same figure for trials shorter than 100 ms or longer than
    2500 ms, so (c) counts both in the numerator. Reproduced when one is within tolerance.
- id: behaviour-accuracy-decision-time
  statement: Patients decided faster on correct than on incorrect trials (effect of accuracy on decision
    time, beta = -0.2).
  source: Results, Behavioural results, paragraph 1; Methods, Behavioural analyses
  quote: Using generalised linear mixed-effects regressions, we found an effect of response accuracy on
    decision times ( β = −0.2, CI = ±0,18, p < 0.001) ... indicating that patients were quicker and more
    confident in correct vs. incorrect trials
  statistics:
  - test: generalised linear mixed-effects regression
    statistic: β = -0.2, CI = ±0.18
    p: 0.001
    p_relation: "<"
  expected:
    quantity: coefficient of accuracy on decision time
    value: -0.2
    tolerance: 0.18
  criterion: Trials as method A with errors kept, 21 patients. Main reading, from the Methods, a gamma mixed
    model with log link, Decision Time ~ Accuracy + (1|Participant). The code (01a, run_MGLM_behav) fits
    another model, a binomial one with logit link, Accuracy ~ Decision Time + (1|Participant), and the paper
    does not say which gave the printed numbers, so it is the second reading. The tolerance is the printed
    CI half-width. Reproduced when under one reading the coefficient is negative, within tolerance, and has
    p < 0.05; partially reproduced when it is negative with p < 0.05 but outside the tolerance.
- id: behaviour-accuracy-confidence
  statement: Patients were more confident on correct than on incorrect trials (effect of accuracy on
    confidence, beta = 1.84).
  source: Results, Behavioural results, paragraph 1; Methods, Behavioural analyses
  quote: and on confidence ( β = 1.84, CI = ±0.8, p < 0.001), indicating that patients were quicker and
    more confident in correct vs. incorrect trials
  statistics:
  - test: generalised linear mixed-effects regression
    statistic: β = 1.84, CI = ±0.8
    p: 0.001
    p_relation: "<"
  expected:
    quantity: coefficient of accuracy on confidence
    value: 1.84
    tolerance: 0.8
  criterion: Trials as method A with errors kept, without the four patients excluded from confidence
    analyses (Methods, Participants). Main reading, from the Methods, a gamma mixed model with log link,
    Confidence ~ Accuracy + (1|Participant). Second reading, the code's binomial model with logit link,
    Accuracy ~ Confidence + (1|Participant), confidence from 0 to 1. The code passes the table of all
    21 patients to this model, shown as a variant. The tolerance is the printed CI half-width. Reproduced
    when under one reading the coefficient is positive, within tolerance, and has p < 0.05; partially
    reproduced when it is positive with p < 0.05 but outside the tolerance.
- id: behaviour-auroc
  statement: Confidence discriminated correct from incorrect decisions, with an area under the ROC curve of
    0.59.
  source: Results, Behavioural results, paragraph 1
  quote: The relationship between confidence and accuracy at decision time was confirmed by computing the area
    under the receiving operating characteristic curve (AUROC = 0.59, SE = 0.02)
  expected:
    quantity: mean AUROC of confidence for accuracy
    value: 0.59
    tolerance: 0.04
  criterion: AUROC of confidence for accuracy per patient, then mean and SE over patients (an SE is
    given, so the mean is over patients). The tolerance is two of the printed SE. The code has no AUROC.
    Open are the patients, (a) the 17 of the confidence analyses or (b) the 15 of the model; and the trials,
    (i) method A with errors kept or (ii) the same with CoM trials, whose accuracy at decision time is
    the opposite of that at the click. Reproduced when one combination is within tolerance and above 0.5.
- id: behaviour-patients-controls
  statement: Patients and healthy controls did not differ significantly in performance, in decision times on
    correct and error trials, or in the proportions of low, mid and high confidence.
  source: Results, Behavioural results, paragraph 1
  quote: We found no significant difference between patients and controls in terms of performance
    (Mann–Whitney U test, U-stat = 125, p = 0.60), decision times for correct (Mann-Whitney U test, U-stat =
    123, p = 0.66) and error trials (Mann-Whitney U test, U-stat = 115, p = 0.91), and proportion of low, mid
    or high confidence judgements for correct and error trials
  statistics:
  - about: performance
    test: Mann-Whitney U test
    statistic: U = 125
    p: 0.60
  - about: decision times, correct trials
    test: Mann-Whitney U test
    statistic: U = 123
    p: 0.66
  - about: decision times, error trials
    test: Mann-Whitney U test
    statistic: U = 115
    p: 0.91
  - about: proportion of low, mid and high confidence, correct and error trials
    test: Mann-Whitney U test
    statistic: U = 85.5 and 97 (low), 58 and 112 (mid), 155 and 111 (high), correct and error
    p: 0.01
    p_relation: ">"
    corrected: Benjamini-Hochberg
  data: with_inputs
  criterion: A claim of absence, judged on the paper's test, two-sided Mann-Whitney U tests on one value per
    person. Trials as method A with errors kept. Confidence is cut in three per person at the
    0.33 and 0.66 quantiles (code, 01a) and the six comparisons are corrected together
    by Benjamini-Hochberg. Patients are those of the model (method I); controls are 13 in the text
    and 12 in the code's list (Model/config.m). Reproduced when no test has p < 0.05, corrected for
    confidence. The printed bound for confidence is p > 0.01, so a corrected p between 0.01 and 0.05 there
    gives partially reproduced. The controls' trials are in the paper's code repository
    (Model/data_summary_ctr.csv); the dataset is described as patients only.
- id: fig1c-model-fit
  statement: The race model reproduced each patient's decision times, accuracy and confidence, with
    Spearman correlations between observed and simulated values all above 0.6.
  source: Results, Response accuracy, decision times, and confidence explained by accumulated evidence,
    paragraph 1; Figure 1C; Supplementary Information, Figure S1A to S1C
  quote: The model reproduced both decisions (Figs. 1C and S1A, B ) and confidence (Figs. 1C and S1C ) data
    well (all R (Spearman) > 0.6, p < 0.017)
  statistics:
  - about: observed against simulated values over participants, all measures
    test: Spearman correlation
    statistic: all R > 0.6
    p: 0.017
    p_relation: "<"
    n: 15 patients
  criterion: Model as method I, fitted to the 15 patients. Spearman correlations over patients of observed
    and simulated mean DT (correct, error), accuracy, and proportion of high confidence (correct,
    error). Reproduced when all five are above 0.6 with p < 0.05; partially reproduced when three or four
    are. Figure S1 gives 0.96 and 0.90 for DT, 0.63 for accuracy, and 0.96 and 0.90 again for confidence.
    The code that prints the confidence line (Figure1C_decision.m and Figure1C_confidence.m) reuses the DT
    correlations there, so the two confidence values may not be those of confidence; they are reported and not
    used as targets. Simulations are random, and a fixed seed is a standard choice.
- id: model-postdecisional-better
  statement: In 13 of 15 patients a model whose confidence is read out after the decision had a higher
    log-likelihood than one read out at decision time.
  source: Results, Response accuracy, decision times, and confidence explained by accumulated evidence,
    paragraph 1
  quote: in 13/15 of the patients, models considering post-decisional evidence accumulation had higher
    log-likelihoods than models considering evidence accumulation until decision time
  expected:
    quantity: patients better fitted with a post-decisional readout
    value: 13
    tolerance: 1.3
    unit: of 15 patients
  criterion: Model as method I. Per patient, the readout time with the highest log-likelihood among the 11
    (balance of evidence model); counted when it is not 0 s (Model/step3_modelcomp.m). The comparison
    has no penalty for the extra parameter in the Methods or the code.
- id: model-readout-time
  statement: The fitted confidence readout came on average 0.30 s after the decision.
  source: Results, Response accuracy, decision times, and confidence explained by accumulated evidence,
    paragraph 1; Supplementary Information, Model supplementary results
  quote: The average fitted confidence readout time was 0.30 s (SE = 0.09)
  expected:
    quantity: mean fitted confidence readout time
    value: 0.30
    tolerance: 0.09
    unit: s
  criterion: Model as method I, mean over the 15 patients of the readout time of the best model, patients with
    a readout of 0 s included (Model/step3_modelcomp.m). The tolerance is the printed SE.
- id: model-parameters
  statement: The fitted model had a mean bound of 45.50, drift rate of 0.019, non-decision time of 0.16 s and
    high-confidence bound of 39.27.
  source: Supplementary Information, Supplementary Notes, Model supplementary results (page 1)
  quote: The fitted bound was 45.50 (SE = 3.59), the drift rate was 0.019 (SE = 0.002) and the non-decision
    time was 0.16 s (SE = 0.03). The bound for high confidence was 39.27 (SE = 3.12)
  expected:
  - quantity: mean decision bound
    value: 45.5
    tolerance: 3.59
  - quantity: mean drift rate
    value: 0.019
    tolerance: 0.002
    unit: per ms
  - quantity: mean non-decision time
    value: 0.16
    tolerance: 0.03
    unit: s
  - quantity: mean bound for high confidence
    value: 39.27
    tolerance: 3.12
  criterion: Model as method I, means over the 15 patients. Tolerances are the printed SE. Reproduced when all
    four are within tolerance, partially reproduced when two or three are.
- id: model-readout-auroc
  statement: Patients with longer fitted readout times had higher AUROCs, in simulated (R = 0.79) and in
    observed data (R = 0.73).
  source: Results, Response accuracy, decision times, and confidence explained by accumulated evidence,
    paragraph 1
  quote: longer confidence readout times were associated with higher AUROCs in both simulated ( R = 0.79, p
    < 0.001) and observed data ( R = 0.73, p = 0.0021)
  statistics:
  - about: readout time and AUROC, simulated data
    statistic: R = 0.79
    p: 0.001
    p_relation: "<"
  - about: readout time and AUROC, observed data
    statistic: R = 0.73
    p: 0.0021
  depends_on:
  - model-readout-time
  - behaviour-auroc
  expected:
  - quantity: correlation of readout time and AUROC, simulated data
    value: 0.79
    tolerance: 0.079
  - quantity: correlation of readout time and AUROC, observed data
    value: 0.73
    tolerance: 0.073
  criterion: Over the 15 patients of the model. The correlation is not named here and is not in the code; the
    sentences before use Spearman, so (a) Spearman is the main reading and (b) Pearson the second. Open too is
    whether the AUROC uses (i) the continuous ratings or (ii) the two bins the model simulates. Reproduced
    when under one reading both are within tolerance with p < 0.05; partially reproduced when both are
    positive with p < 0.05.
- id: figs2-model-controls
  statement: The same model fitted to healthy controls also predicted their performance, decision times and
    confidence.
  source: Results, Response accuracy, decision times, and confidence explained by accumulated evidence,
    paragraph 1; Supplementary Information, Figure S2
  quote: We also fitted the post-decisional evidence accumulation model to our control group data with
    similar results
  data: elsewhere
  where: GitLab nfaivre/meta_rdk_public, commit 4c3c988e, Model/data_summary_ctr.csv
  criterion: Model as method I on the controls (13 in the text, 12 in Model/config.m). The paper gives no
    test for controls. Judged as fig1c-model-fit, with the same correlations and thresholds, since the paper
    calls the results similar.
- id: responsive-channels
  statement: Of 1138 bipolar channels, 414 lay in the regions of interest and 102 of these responded to the
    stimulus.
  source: Results, Identification of task-selective sEEG channels, paragraph 1; Methods, Channel selection
  quote: We recorded from a total of 1138 channels ... We selected 414 channels that were localised in
    predefined regions of interest (ROIs) ... A total of 102 channels were selected, and all subsequent
    analyses were performed on this subset
  expected:
  - quantity: channels in total
    value: 1138
    tolerance: 113.8
  - quantity: channels in the regions of interest
    value: 414
    tolerance: 41.4
  - quantity: responsive channels in the regions of interest
    value: 102
    tolerance: 10.2
  criterion: Regions as method D, responsive channels as method E, readings (a), (b) and (c). The total has two
    readings, channels with any MarsAtlas label (code) with or without pairs in white matter.
    Reproduced when all three counts are within tolerance under one reading, partially reproduced when the
    count of responsive channels is.
- id: channels-higher-for-correct
  statement: Six of the 102 responsive channels had higher high-gamma activity after correct than after
    incorrect decisions, and none had higher activity for incorrect ones.
  source: Results, Identification of task-selective sEEG channels, paragraph 1; Supplementary Information,
    text after Figure S6 (page 4)
  quote: We found 6 channels out of 102 within our ROIs with higher activity following correct vs. incorrect
    decisions (permutation test, p = 0.030, 1000 permutations), and none with increased high-gamma activity
    for incorrect trials
  statistics:
  - test: permutation test, 1000 permutations
    p: 0.030
    n: 102 responsive channels
  depends_on:
  - responsive-channels
  expected:
    quantity: channels with higher activity for correct trials
    value: 6
    tolerance: 0.6
  criterion: The Supplementary Information says a generalised model was applied to each channel at each time
    point following the decision time; the code for it is not in the repository. Trials as method A with
    errors kept. The model is Hga ~ Accuracy, gamma with log link (the form of method H without random effects),
    at 64 Hz from 0 to 400 ms after DT with Benjamini-Hochberg correction (method B). Open is what makes a
    channel selected, (a) one corrected time point with p < 0.05 or (b) a run of at least five, the rule the
    code uses for effect onsets (03a). Accuracy is shuffled as in method G. Reproduced when under one
    reading the count is within tolerance, the permutation p < 0.05 and no channel is higher for errors;
    partially reproduced when more channels favour correct trials, with permutation p < 0.05.
- id: ea-candidate-channels
  statement: In 41 of the 102 responsive channels the slope of high-gamma activity from stimulus to decision was
    steeper when decisions were faster, more than expected by chance.
  source: Results, Identification of sEEG channels reflecting evidence accumulation, paragraph 1; Methods,
    Evidence accumulation-candidate channels
  quote: we selected channels for which slopes were significantly negatively correlated with decision times
    (Pearson R test, critical p value 0.05), and found that 41 channels out of 102 exhibited this
    correlation ... We obtained significant results (1000 permutations, p = 0.001, see methods)
  statistics:
  - about: number of EA-candidate channels against shuffled decision times
    test: permutation test, 1000 permutations
    p: 0.001
    n: 102 responsive channels
  depends_on:
  - responsive-channels
  expected:
    quantity: EA-candidate channels
    value: 41
    tolerance: 4.1
  criterion: Channels as method F, permutations as method G. What is shuffled has two readings, both in the
    code (02a). (a) The shuffled DT also sets the end of the window the line is fitted in, so that the
    built-in link of slope and DT stays in the null, the purpose the Results and the Supplementary Discussion
    state. (b) The slopes are kept and only the correlation is recomputed, as the Methods sentence can be
    read. Reproduced when the count is within tolerance and the permutation p < 0.05 under one reading;
    partially reproduced when only the permutation test holds. When (a) and (b) disagree, (a) is the better
    supported.
- id: fig2-ea-channels-all-regions
  statement: EA-candidate channels were found in all seven regions of interest (visual 8, parietal 4, pSMA 7,
    dlPFC 1, IFC 6, OFC 4, insula 11).
  source: Results, Identification of sEEG channels reflecting evidence accumulation, paragraph 1; Figure 2B;
    Table 1; Supplementary Information, Table S2
  quote: Interestingly, channels reflecting evidence accumulation were found across all selected regions of
    interest
  depends_on:
  - ea-candidate-channels
  criterion: The channels of ea-candidate-channels counted per region (method D). Reproduced when each of the
    seven regions has at least one; partially reproduced when six have. The counts are reported
    beside those of Table 1.
- id: figs14-no-positive-correlation-at-decision
  statement: In no EA-candidate channel did high-gamma activity at decision time increase with decision time, as
    a response locked to the stimulus would predict.
  source: Supplementary Information, Supplementary Discussion, Figure S14 (pages 15 and 16)
  quote: none of the EA-candidate channels displayed such a correlation (the correlation between the mean
    high-gamma in a 100 ms window centered on decision time and decision time, Spearman Rank test, one-sided,
    all p-values > 0.05)
  statistics:
  - test: Spearman rank test, one-sided, per channel
    p: 0.05
    p_relation: ">"
    n: 41 EA-candidate channels
  depends_on:
  - ea-candidate-channels
  criterion: A claim of absence, judged on the paper's test. Per EA-candidate channel, mean HGA in the 100 ms
    centred on DT against DT, trials as method A, one-sided Spearman for a positive correlation
    (SI_fig14). Reproduced when no channel has p < 0.05, without correction, as in the paper. The
    coefficients are reported.
- id: confidence-channels-before-decision
  statement: In 9 EA-candidate channels (21.95%), located in the visual and parietal cortex and the pSMA,
    high-gamma activity in the 400 ms before the decision correlated with confidence, more than expected by
    chance.
  source: Results, Identification of sEEG channels reflecting confidence, paragraph 1
  quote: To do so, we correlated mean high-gamma activity in a 400 ms window preceding decision time with
    confidence judgements. We found 9 such channels in the visual cortex, parietal cortex, and the pSMA,
    corresponding to 21.95 % of the EA-candidates channels (permutation test, p = 0.0019)
  statistics:
  - test: permutation test
    p: 0.0019
    n: 41 EA-candidate channels
  depends_on:
  - ea-candidate-channels
  expected:
    quantity: EA-candidate channels correlated with confidence before the decision
    value: 9
    tolerance: 0.9
  criterion: Trials as method A without the four patients excluded from confidence analyses. Mean HGA from -400
    to 0 ms around DT against confidence, per channel, kept when p < 0.05 and positive (Methods, Single
    channels reflecting confidence judgements). The Results and the code use Spearman; the Methods print
    "Pearson Rank Correlation", read as Spearman, with Pearson as a variant. Permutations as method G with
    confidence shuffled. The null has two readings, (a) shuffles over the EA-candidate channels, as the text
    says; (b) the code's (02c), shuffles over all responsive channels and in the window after the decision,
    compared with the count among EA-candidate channels. Reproduced when the count is within
    tolerance, the permutation p < 0.05 under one reading, and the channels lie in the three named regions;
    partially reproduced when only the permutation test holds.
- id: fig3-confidence-channels-after-decision
  statement: In 11 EA-candidate channels (26.82%) high-gamma activity in the 400 ms after the decision
    correlated positively with confidence, more than expected by chance.
  source: Results, Identification of sEEG channels reflecting confidence, paragraph 1; Figure 3
  quote: We found 11 channels with a positive correlation (Spearman Rank Order correlation test),
    corresponding to 26.82% of the EA-candidate channel pool
  statistics:
  - test: permutation test
    p: 0.001
    n: 41 EA-candidate channels
  depends_on:
  - ea-candidate-channels
  expected:
    quantity: EA-candidate channels correlated with confidence after the decision
    value: 11
    tolerance: 1.1
  criterion: As confidence-channels-before-decision, with the window from 0 to 400 ms after DT (02b). The
    null has the readings (a) shuffles over the EA-candidate channels and (b) the code's, over all responsive
    channels. Reproduced when the count is within tolerance and the permutation p < 0.05 under one
    reading; partially reproduced when only the permutation test holds.
- id: confidence-channels-after-decision-frontal
  statement: The EA-candidate channels reflecting confidence after the decision were mostly in the insula (7) and
    the OFC (2), 9 of 11, the other two being in the visual cortex.
  source: Results, Identification of sEEG channels reflecting confidence, paragraph 1
  quote: the subset of channels reflecting post-decisional confidence was primarily localised in frontal
    areas (81.81 % of channels, 9 out of 11, 7 in the insula and 2 in the OFC, with the two remaining
    channels located in the visual cortex)
  depends_on:
  - fig3-confidence-channels-after-decision
  expected:
    quantity: share of these channels in the insula and OFC
    value: 81.81
    tolerance: 8.181
    unit: '%'
  criterion: The channels of fig3-confidence-channels-after-decision counted per region. Reproduced when the
    share in the insula and OFC is within tolerance; partially reproduced when it is above half, which is what
    "primarily" says.
- id: confidence-channels-overlap-windows
  statement: Five of the 11 channels reflecting confidence after the decision also did so before it.
  source: Results, Identification of sEEG channels reflecting confidence, paragraph 1
  quote: Five of these channels (all but one localised in the pSMA and the OFC) also reflected
    pre-decisional evidence accumulation
  depends_on:
  - confidence-channels-before-decision
  - fig3-confidence-channels-after-decision
  expected:
    quantity: channels selected in both windows
    value: 5
    tolerance: 0.5
  criterion: Channels in both the set before and the set after the decision. The paper writes "pre-decisional
    evidence accumulation", but all 11 are EA-candidate channels already, so this is read as the
    pre-decisional correlation with confidence; 9 + 11 - 5 = 15 is the number of mixed channels in Table S2.
    The regions named (pSMA and OFC) do not fit the other counts of the same paragraph, which place no channel
    of the later set in the pSMA and none of the earlier set in the OFC, so they are reported and not judged.
- id: confidence-channels-outside-ea
  statement: Among all 102 responsive channels, 10 further channels reflected confidence before the decision
    and 5 after it without being EA-candidate channels, more than expected by chance.
  source: Results, Identification of sEEG channels reflecting confidence, paragraph 1
  quote: We also performed a similar analysis, including all 102 responsive channels, and found that 10
    additional channels reflected confidence preceding the decision, and 5 following the decision, which were
    not labelled as EA-candidate channels (permutation test on all responsive channels, p = 0.001, see
    methods)
  statistics:
  - test: permutation test on all responsive channels
    p: 0.001
    n: 102 responsive channels
  depends_on:
  - responsive-channels
  - ea-candidate-channels
  expected:
  - quantity: further channels before the decision
    value: 10
    tolerance: 1
  - quantity: further channels after the decision
    value: 5
    tolerance: 0.5
  criterion: The two selections of the claims above run on all responsive channels, less the EA-candidate
    channels. Permutations as method G with confidence shuffled, over all responsive channels. One p is
    printed for two windows, so it is computed for each. Reproduced when both counts are within tolerance and
    both p < 0.05; partially reproduced when the permutation test holds in at least one window.
- id: confidence-stronger-than-decision-time
  statement: In channels reflecting confidence after the decision, high-gamma activity correlated more strongly
    with confidence than with decision time.
  source: Results, Identification of sEEG channels reflecting confidence, paragraph 1; Supplementary
    Information, Relationship between neural markers of confidence and decision time (page 9)
  quote: we verified that the magnitude of the correlation between high-gamma activity and decision time was
    significantly lower than that of the correlation between high-gamma activity and confidence
  depends_on:
  - fig3-confidence-channels-after-decision
  criterion: Per selected channel, absolute Spearman coefficients of mean HGA 0 to 400 ms after DT with
    confidence and with DT, compared by a one-sided two-sample t test (02b). The paper names no test and
    prints no p. Reproduced when p < 0.05 with confidence larger; partially reproduced when the mean is larger
    without significance. The selection favours confidence, as channels are chosen on that correlation; this is
    the paper's design and is to be stated. The same test in the window before the decision, for which the
    Supplementary Information reports the same result, is shown as well.
- id: fig4-roi-evidence-accumulation
  statement: At the level of regions, high-gamma activity after the stimulus decreased with decision time in the
    pSMA, the IFC and the insula.
  source: Results, Analysis of regions of interest, paragraph 1; Figure 4A to 4C; Table 1
  quote: Only the pSMA (7 EA-candidate channels), the IFC (6 EA-candidate channels), and insula (11
    EA-candidate channels) qualified as compatible with evidence accumulation ROIs
  statistics:
  - about: high-gamma activity against decision time, per time point
    test: generalised linear mixed-effects regression
    p: 0.05
    p_relation: "<"
    corrected: FDR
  depends_on:
  - ea-candidate-channels
  criterion: Models as method H with DT, stimulus-aligned, 200 to 1000 ms. A region shows the effect when at
    least one corrected time point has p < 0.05 with a negative coefficient; the paper sets no minimum
    duration, and the rule of five consecutive points the code uses for onsets (03a) is the second reading.
    Reproduced when all three regions show it under one reading, partially reproduced when two do.
- id: table1-roi-no-evidence-accumulation
  statement: The visual, parietal and orbitofrontal regions did not show the effect of decision time at the
    level of regions.
  source: Results, Analysis of regions of interest, paragraph 1; Table 1
  quote: visual (8 EA-candidate channels), parietal (4 EA-candidate channels), and orbitofrontal (4
    EA-candidate channels) areas did not exhibit a significant effect at the ROI level
  depends_on:
  - ea-candidate-channels
  criterion: A claim of absence, judged on the paper's test. Models as method H with DT, stimulus-aligned, 200
    to 1000 ms. Reproduced when none of the three regions has a corrected time point with p < 0.05 and a
    negative coefficient, the effect the paper predicts; not reproduced when one has. Significant positive
    coefficients, the size of the largest coefficients and the movement-aligned window are reported. The
    dlPFC, also "No" in Table 1, has a single channel, which the code skips.
- id: fig4d-peak-latency-after-stimulus
  statement: The effect of decision time peaked at similar latencies after the stimulus in the pSMA (537 ms) and
    the insula (553 ms).
  source: Results, Analysis of regions of interest, paragraph 1; Figure 4D
  quote: the insula and the pSMA had similar peak effect latencies after the stimulus onset (pSMA, 537 ms,
    insula, 553 ms
  depends_on:
  - fig4-roi-evidence-accumulation
  expected:
  - quantity: peak latency after stimulus onset, pSMA
    value: 537
    tolerance: 53.7
    unit: ms
  - quantity: peak latency after stimulus onset, insula
    value: 553
    tolerance: 55.3
    unit: ms
  criterion: Peak latency as method H, stimulus-aligned, between 200 and 1000 ms. The paper has no test of the
    difference. Reproduced when both are within tolerance, partially reproduced when one is.
- id: fig4d-peak-before-or-after-decision
  statement: Aligned to movement, the effect of decision time peaked before the decision in the pSMA and after it
    in the insula.
  source: Results, Analysis of regions of interest, paragraph 1; Figure 4A, 4C and 4D
  quote: significant regression coefficients were maximal before the decision in the pSMA, while they were
    observed after the decision in the insula
  depends_on:
  - fig4-roi-evidence-accumulation
  criterion: Peak latency as method H with DT, movement-aligned, -400 to 400 ms. Reproduced when the peak is
    below 0 ms in the pSMA and above 0 ms in the insula, each at a corrected p < 0.05. Partially reproduced
    when one holds. The paper says it could not test the difference between the two regions (Limitations).
- id: table1-roi-ea-postdecisional
  statement: In the pSMA, IFC and insula the effect of decision time was also present after the decision.
  source: Table 1, Correlates of Evidence-accumulation, ROI analysis, Post-decisional effect
  inferred: Read from the "Yes" entries of Table 1 for these three regions in the column "Post-decisional
    effect"; no sentence states it.
  depends_on:
  - fig4-roi-evidence-accumulation
  criterion: Models as method H with DT, movement-aligned. Reproduced when each of the three regions has a
    corrected time point with p < 0.05 and a negative coefficient after 0 ms, partially reproduced when two
    have. The paper does not define the column; this reading follows its use of "post-decisional" for
    activity after decision time.
- id: fig5-roi-confidence
  statement: At the level of regions, high-gamma activity around the decision increased with confidence in the
    parietal cortex, the pSMA, the OFC and the insula.
  source: Results, Analysis of regions of interest, paragraph 2; Figure 5; Table 1; Supplementary
    Information, Figure S3
  quote: Among ROIs reflecting confidence (see Table 1 ), two different temporal profiles emerged. The first
    group of areas, including the parietal cortex and the pSMA ... By contrast, the orbitofrontal and insular
    cortices
  statistics:
  - about: high-gamma activity against confidence, per time point
    test: generalised linear mixed-effects regression
    p: 0.05
    p_relation: "<"
    corrected: Benjamini-Hochberg
  depends_on:
  - ea-candidate-channels
  criterion: Models as method H with confidence. A region shows the effect when a corrected time point has
    p < 0.05 with a positive coefficient. Table 1 does not say in which window. The readings are (a)
    movement-aligned, as the latencies of Figure 5C; (b) either window, as Figure 5 marks effects in both.
    Reproduced when all four regions show it under one reading, partially reproduced when two or three do.
- id: table1-roi-no-confidence
  statement: The visual cortex, the dlPFC and the IFC did not reflect confidence at the level of regions.
  source: Table 1, Correlates of Confidence, ROI analysis, Confidence
  quote: Visual Cortex 8 Channels No No 2 Channels No No No ... dlPFC 1 Channel No No 1 Channel No No Yes IFC 6
    Channels Yes Yes 0 Channel No No No
  depends_on:
  - ea-candidate-channels
  criterion: A claim of absence, judged on the paper's test. Models as method H with confidence,
    movement-aligned (the window of Figure 5C). Reproduced when neither the visual cortex nor the IFC has a
    corrected time point with p < 0.05 and a positive coefficient; not reproduced when one has. The
    stimulus-aligned window and negative effects are reported. The dlPFC has one EA-candidate channel, which
    the code skips, so its "No" is not judged.
- id: fig5-confidence-early-profile
  statement: In the parietal cortex and the pSMA the effect of confidence peaked before the decision (on average
    at -246 ms) and ended before it.
  source: Results, Analysis of regions of interest, paragraph 2; Figure 5A and 5C; Supplementary Information,
    Figure S3A
  quote: The first group of areas, including the parietal cortex and the pSMA exhibited early peak effect
    latencies (average peak latency −246 ms) with short-lived effects disappearing before decision time
  depends_on:
  - fig5-roi-confidence
  expected:
    quantity: peak latency of the confidence effect, mean of parietal cortex and pSMA
    value: -246
    tolerance: 24.6
    unit: ms
  criterion: Peak latency as method H with confidence, movement-aligned, averaged over the two regions (03b).
    Reproduced when the mean is within tolerance and neither region has a corrected time point with p < 0.05
    and a positive coefficient after 0 ms (Table 1, no post-decisional effect). Partially reproduced when
    both peaks come before 0 ms but one of these conditions fails.
- id: fig5-confidence-late-profile
  statement: In the OFC and the insula the effect of confidence peaked later (134 ms on average, given as after
    the decision) and lasted well beyond the decision.
  source: Results, Analysis of regions of interest, paragraph 2; Figure 5B and 5C; Supplementary Information,
    Figure S3B
  quote: By contrast, the orbitofrontal and insular cortices showed later peak effect latencies (average −134
    ms after decision time), with long-lasting effects extending well beyond decision time
  depends_on:
  - fig5-roi-confidence
  criterion: Peak latency as method H with confidence, movement-aligned, averaged over the two regions (03b).
    "−134 ms after decision time" can be read as (a) 134 ms after the decision or (b) 134 ms before it, both
    later than -246 ms; the tolerance is 13.4 ms. "Well beyond" has no number. Reproduced when the mean is
    within tolerance under (a) or (b), is later than that of the parietal cortex and pSMA, and both regions have
    corrected time points with p < 0.05 and a positive coefficient after 0 ms (Table 1, post-decisional
    effect). Partially reproduced when all but the value of the latency holds. The last significant time is
    reported. The code (03b) reads that time for the movement window off the stimulus axis; the movement axis
    is used here.
- id: roi-both-markers-psma-insula
  statement: Only the pSMA and the insula reflected both evidence accumulation and confidence at the level of
    regions.
  source: Results, Analysis of regions of interest, paragraph 2; Table 1
  quote: Although only the pSMA and insula exhibited both markers of evidence accumulation-like activity and
    confidence at the ROI level, a majority of regions with EA-candidate channels also correlated with
    confidence
  depends_on:
  - fig4-roi-evidence-accumulation
  - table1-roi-no-evidence-accumulation
  - fig5-roi-confidence
  - table1-roi-no-confidence
  criterion: Regions with both effects, each as defined in the claims named in depends_on, main readings.
    Reproduced when they are the pSMA and the insula and no other. Partially reproduced when both have the
    two effects and another region does too.
- id: roi-effects-with-decision-time-interaction
  statement: The effect of confidence on high-gamma activity remained when decision time and its interaction
    with confidence were added to the model.
  source: Results, Analysis of regions of interest, paragraph 2; Supplementary Information, Relationship
    between neural markers of confidence and decision time (pages 9 and 10)
  quote: we ran a similar mixed-effects regression including confidence, decision time, and their interaction
    ... This model yielded similar results as the ones described above, with minimal interaction effects
  depends_on:
  - fig5-roi-confidence
  criterion: Hga ~ Confidence * Decision Time + (1|Participant/channel), gamma with log link, on HGA averaged
    from the first to the last significant time point of the simple confidence model, both predictors centred
    per participant (SI_r1). Regions are the pSMA and the insula in one sentence of the Supplementary
    Information and "all ROI" in the next. The readings are (a) those two; (b) the four of fig5-roi-confidence.
    Reproduced when confidence keeps a positive coefficient with p < 0.05 in every region of one reading.
    The interaction is reported; "minimal" has no threshold.
- id: roi-effects-with-mouse-velocity
  statement: The regional effects of decision time and of confidence were unchanged when instantaneous mouse
    velocity was added to the models.
  source: Discussion, Evidence accumulation and changes of mind, paragraph 1; Supplementary Information,
    Table S2
  quote: we accounted for motor contributions to our results by re-running population analyses for evidence
    accumulation and confidence while including instantaneous mouse velocity as a covariate of no interest,
    with no impact on our main results
  depends_on:
  - fig4-roi-evidence-accumulation
  - fig5-roi-confidence
  criterion: Hga ~ X * Vel(t) + (1|Participant/channel) (Methods, Generalised mixed-effects linear models), X
    being DT or confidence, otherwise as method H. Velocity is resampled from 60 to 64 Hz and z-scored per
    participant over trials (04a, 04b). Reproduced when the main effect of X is present (one corrected time
    point with p < 0.05 and the expected sign) in the regions marked "Yes" in Table S2, pSMA, IFC and insula
    for DT and parietal cortex, pSMA, OFC and insula for confidence, and absent in the others; partially
    reproduced when all the "Yes" regions hold but another appears. The code corrects over every sample from
    0.2 s after the start of the window, shown as a variant of the windows in the Methods.
- id: figs7-sensory-evidence-covariate
  statement: With sensory evidence added to the model the effect of decision time was unchanged; sensory evidence
    had an effect only briefly in the insula and did not interact with decision time.
  source: Supplementary Information, Effect of sensory evidence on decision time, Figure S7 (pages 4 and 5)
  quote: revealed an effect of sensory evidence only for a short duration in the insula and no effect of
    interaction between decision times and sensory evidence (Fig. S7). The main effect of decision time was
    unchanged in all cases
  depends_on:
  - fig4-roi-evidence-accumulation
  criterion: HGA ~ decision time * sensory evidence, with the random effects and steps of method H, in the pSMA,
    IFC and insula. Sensory evidence is the motion coherence of the trial (00, SI_fig07). Reproduced when DT
    keeps a corrected time point with p < 0.05 and a negative coefficient in all three, no interaction point has
    a corrected p < 0.05, and sensory evidence reaches it in the insula only; partially reproduced when the
    first holds and one of the others fails. The absences are judged on this test alone.
- id: results-without-exclusions
  statement: The selection of EA-candidate channels and the regional effects of decision time and confidence were
    similar when error trials, or trials with decision times above 2.5 s, were included.
  source: Results, Behavioural results, paragraph 1; Supplementary Information, Additional analyses without
    exclusion criteria, Figures S8 and S9
  quote: all neural analyses were also performed without excluding these trials, which produced qualitatively
    similar results
  depends_on:
  - ea-candidate-channels
  - fig4-roi-evidence-accumulation
  - fig5-roi-confidence
  criterion: Methods E, F and H repeated with (i) errors added and (ii) DT up to 6 s (SI_fig08, SI_fig09), the
    channels being selected again each time. "Qualitatively similar" has no measure in the paper. It is read
    from Figures S8 and S9, which compare the regional effects, as the same regions showing an effect of DT
    (pSMA, IFC, insula) and of confidence (pSMA, insula). Reproduced when this holds in both (i) and (ii),
    partially reproduced in one. The overlap of channels is reported. The code leaves sub-12 out of the
    channel selection here without a reason, shown as a variant.
- id: standardized-confidence-effects
  statement: The standardized effect of confidence on high-gamma activity was of similar size in the pSMA
    (0.188) and the insula (0.193).
  source: Supplementary Information, Computation of standardized coefficient for the effect of confidence in
    ROIs (page 7)
  quote: We obtained similar standardized beta coefficients for the pSMA and the Insula (0.188 and 0.193,
    respectively)
  depends_on:
  - fig5-roi-confidence
  expected:
  - quantity: standardized coefficient of confidence, pSMA
    value: 0.188
    tolerance: 0.0188
  - quantity: standardized coefficient of confidence, insula
    value: 0.193
    tolerance: 0.0193
  criterion: A linear mixed-effects model on standardized HGA and confidence, with the random effects of method
    H. The paper does not say which time points enter and the code has no such model. The readings are HGA
    averaged over the significant cluster of fig5-roi-confidence, (a) movement-aligned or (b)
    stimulus-aligned (the clusters of SI_r1), and (c) the time of the peak coefficient. Standardizing is open
    too, (i) over all data of the region or (ii) within participant. Reproduced when both are within
    tolerance under one combination.
- id: fig5-simulated-confidence-traces
  statement: Simulated accumulator traces split by confidence gave an early, transient difference as in the pSMA
    when accumulation stopped at the decision, and a late, sustained one as in the insula when it continued.
  source: Results, Analysis of regions of interest, paragraph 2; Figure 5A and 5B, bottom; Supplementary
    Information, Figure S6
  quote: effectively limiting the model to pre-decisional evidence accumulation, we could reproduce
    early/transient correlates of confidence similar to the ones we found in the pSMA. By contrast, allowing
    post-decisional accumulation to take place until the end of the trial resulted in traces resembling the
    late and sustained correlates of confidence we found in the insula
  depends_on:
  - fig1c-model-fit
  criterion: Simulations with the fitted parameters (method I), difference of winning and losing accumulator for
    high against low confidence, with 100 ms of non-decision time before accumulation and the rest after the
    decision (Methods, Evidence accumulation model), averaged over patients, aligned to movement. The paper
    compares traces by eye. Its words "early", "transient", "late" and "sustained" are read as
    follows. Reproduced when the high minus low difference peaks before movement onset and is falling
    at 500 ms in the first simulation, and in the second peaks after movement onset and is still positive at
    500 ms (the end of the window of Figure 5). Open is which patients are averaged, (a) all 15 or (b) those
    with channels in the region (the lists in Model/config.m).
- id: figs5-roi-accuracy
  statement: High-gamma activity did not increase after errors in the pSMA, while in the insula and the OFC it
    was higher for correct than for incorrect trials.
  source: Discussion, Evidence accumulation and confidence, paragraph 3, and Post-decisional evidence
    accumulation in the insula, paragraph 1; Supplementary Information, Figure S5
  quote: we could not confirm that activity in the pSMA increased after errors (Fig. S5 ) ... contrary to what
    we found in the pSMA, high-gamma activity in the insula and the OFC was higher for correct than incorrect
    trials
  depends_on:
  - responsive-channels
  criterion: Hga ~ Accuracy + (1|Participant/channel), steps as method H, all responsive channels of the region,
    errors kept and CoM trials left out, movement-aligned (SI_fig05, Figure S5). Reproduced when the pSMA
    has no corrected time point with p < 0.05 and higher activity for errors after 0 ms, and the insula and
    the OFC each have one with higher activity for correct trials; partially reproduced when the pSMA part
    and one of the two others hold. The pSMA part is a claim of absence, judged on this test alone. The
    stimulus-aligned window is reported. The Supplementary Information counts four regions with an effect of
    accuracy and says none was systematically higher for correct trials, which sits badly with the Discussion;
    the number of regions is reported.
- id: channels-outside-rois
  statement: Of 724 channels outside the regions of interest 69 responded to the stimulus, of which 31 were
    EA-candidate channels, more than chance, and 3 reflected confidence, no more than chance.
  source: Supplementary Information, Analysis of channels outside ROIs (page 9)
  quote: Of the total of 724 channels initially excluded from our analysis 69 were found to be responsive to
    the stimulus ... Among these, 31 channels were selected as EA-candidate channels, a number that
    significantly exceeded what was expected by chance (permutation test, p = 0.0009). Similarly, among the 69
    responsive channels, 3 were found to reflect confidence, failing permutation testing (permutation test, p
    >0.01)
  statistics:
  - about: EA-candidate channels outside the ROIs
    test: permutation test
    p: 0.0009
    n: 69 responsive channels
  - about: confidence channels outside the ROIs
    test: permutation test
    p: 0.01
    p_relation: ">"
    n: 69 responsive channels
  expected:
  - quantity: channels outside the regions of interest
    value: 724
    tolerance: 72.4
  - quantity: responsive channels among them
    value: 69
    tolerance: 6.9
  - quantity: EA-candidate channels among them
    value: 31
    tolerance: 3.1
  criterion: Methods E, F and G on channels with a MarsAtlas label outside the seven regions (SI_r2a), and the
    correlation with confidence after the decision as in fig3-confidence-channels-after-decision (SI_r2b).
    Reproduced when the three counts are within tolerance, the permutation p is below 0.05 for EA-candidate
    channels and not for confidence channels; partially reproduced when the two permutation results
    hold. The paper prints p > 0.01 for confidence, so a p between 0.01 and 0.05 there also gives partially
    reproduced.
- id: com-proportion
  statement: The initial movement predicted the final response in 90.36% of trials, and 9.64% of trials were
    changes of mind.
  source: Results, Behavioural and neural markers of changes of mind, paragraph 1
  quote: We found that the initial movement direction was predictive of the final response in 90.36% of
    trials ... The remaining 9.64% of trials (sd = 5.88%, Fig. 6A ) were considered CoMs
  expected:
    quantity: share of trials with a change of mind
    value: 9.64
    tolerance: 0.964
    unit: '%'
  criterion: CoM as marked by the authors, a crossing of the vertical midline after a third of the vertical
    distance to the target (Methods, Behavioural analyses), confirmed by hand in the code (extract_chmind.m).
    An sd is given, so the share is read as the mean over participants. Open are the participants, (a) all 21,
    (b) the 14 of the CoM analyses or (c) the 15 of the model; and the trials, (i) method A with CoM and errors
    kept or (ii) all trials with a response. The share over pooled trials is shown too. Reproduced when one is
    within tolerance.
- id: figs4-com-accuracy
  statement: Accuracy was lower on trials with a change of mind (beta = -0.306).
  source: Supplementary Information, Performance and Confidence across nCoM and CoM trials, Figure S4 (page 3)
  quote: CoMs led to an overall decrease in accuracy (β = -0.306, p = 0.019), with high inter-individual
    variability
  statistics:
  - test: mixed generalised linear model
    statistic: β = -0.306
    p: 0.019
  expected:
    quantity: coefficient of change of mind on accuracy
    value: -0.306
    tolerance: 0.0306
  criterion: Accuracy ~ CoM + (1|Participant), binomial with logit link (SI_fig04; the text names no model), in
    participants with enough CoM trials, trials as method A with CoM and errors kept. The Methods keep 14
    patients, "more than 10" in Participants and not "<10" in Changes of Mind; the code uses 10 or more, the
    main reading. Reproduced when the coefficient is within tolerance and p < 0.05, partially reproduced when
    it is negative with p < 0.05.
- id: com-confidence
  statement: Confidence was lower on trials with a change of mind (beta = -4.872).
  source: Supplementary Information, Performance and Confidence across nCoM and CoM trials (page 3)
  quote: We also observed a significant negative effect of CoMs on confidence (β = -4.872, p<0.01)
  statistics:
  - test: mixed linear model
    statistic: β = -4.872
    p: 0.01
    p_relation: "<"
  expected:
    quantity: coefficient of change of mind on confidence (0 to 100)
    value: -4.872
    tolerance: 0.4872
  criterion: Confidence ~ CoM + (1|Participant), Gaussian, confidence from 0 to 100 (SI_fig04; the text names no
    model). Participants and trials as figs4-com-accuracy. The code keeps the patients excluded from
    confidence analyses, the Methods exclude them from "confidence-related analyses"; both are readings.
    Reproduced when under one the coefficient is within tolerance and p < 0.05, partially reproduced when it is
    negative with p < 0.05.
- id: fig6b-com-timing-model
  statement: The model, with a threshold on the accumulator difference fitted to the proportion of changes of
    mind, predicted the distribution of their onset times.
  source: Results, Behavioural and neural markers of changes of mind, paragraph 1; Figure 6B
  quote: By fitting this threshold to the behavioural data of individual patients, our model could predict the
    distribution of CoM onset timing
  depends_on:
  - fig1c-model-fit
  criterion: Per patient, the threshold on winner minus loser in the 2 s after the decision that gives the
    observed share of CoM, and the times at which it is crossed (Methods, Evidence accumulation model;
    Model/step4_analyse.m), against observed CoM onsets minus DT in bins of 0.25 s, averaged over patients. The
    legend says 15 patients; the code (Figure6B.m) keeps those with at least 10 CoM trials; both are shown. The
    paper gives no test and no measure of agreement. What Figure 6B draws is read as (a) agreement when the
    95% CI of the simulated and observed means overlap in each bin up to 2 s, or (b) agreement in most of
    those bins. Reproduced when (a) holds, partially reproduced when only (b) does.
- id: figs1d-com-timing-not-correlated
  statement: Across patients, the mean simulated timing of changes of mind did not correlate with the observed
    timing (R = -0.24, p = 0.58).
  source: Supplementary Information, Figure S1D (page 1)
  quote: Mean CoM timing (R = -0.24, p = 0.58)
  statistics:
  - test: Spearman correlation
    statistic: R = -0.24
    p: 0.58
  depends_on:
  - fig6b-com-timing-model
  criterion: A claim of absence, judged on the paper's test, a Spearman correlation over patients of simulated
    and observed mean CoM onset minus DT, patients with at least 10 CoM trials (Figure6B.m). Reproduced when
    p > 0.05. The coefficient is reported.
- id: fig6c-roi-com
  statement: High-gamma activity ramped up before a change of mind, differed from trials without one aligned to
    comparable times, and resembled the activity before an initial decision, in the pSMA, OFC, insula and, by
    the text, the parietal cortex.
  source: Results, Behavioural and neural markers of changes of mind, paragraph 1; Figure 6C; Table 1;
    Supplementary Information, Table S2
  quote: we defined an ROI as reflecting CoM if its activity was (1) ramping up in the interval leading to CoM
    and different from similarly aligned activity in non-CoM trials (CoM-like time) and (2) showed a similar
    pattern of high-gamma activity leading to CoM in CoM trials and to move onset in non-CoM trials. Such ROIs
    included the parietal cortex, pSMA, OFC, and insula
  statistics:
  - about: CoM against non-CoM trials, per time point
    test: generalised linear model
    p: 0.05
    p_relation: "<"
    corrected: Benjamini-Hochberg
  depends_on:
  - responsive-channels
  criterion: The text and the tables disagree. The text lists the parietal cortex, pSMA, OFC and insula; Tables
    1 and S2 give "No" for the parietal cortex and "Yes" for the dlPFC. Both lists are readings, (T) text and
    (B) tables. All responsive channels (code), participants with at least 10 CoM trials. Hga ~ Condition,
    gamma with log link, no random effects, at 64 Hz from -400 to 400 ms, Benjamini-Hochberg (Methods, Changes
    of Mind). CoM trials at CoM onset are compared with trials without CoM at CoM-like times and, apart,
    with trials without CoM at DT. CoM-like times are drawn from a Gaussian fitted to each participant's CoM
    times, 50 draws (Methods); the code uses a kernel density and 100 draws, a variant. Trials without CoM are
    correct ones; for CoM trials the Methods do not say, and the code uses correct ones to count and fit times
    and all of them in the test, which is followed. In the second comparison the code enters CoM trials at DT
    where the Methods name trials without CoM; the Methods are followed. Condition 1 holds when a corrected
    time point before 0 ms has p < 0.05 with higher activity for CoM and the mean rises from -400 to 0 ms.
    Condition 2, "similar pattern", has no threshold. It is read as (i) no corrected time point with p < 0.05
    before 0 ms in the second comparison, or (ii) a mean rising to 0 ms in both. Reproduced when the regions
    that meet both conditions are those of (T) or (B) under one reading; partially reproduced when the pSMA,
    OFC and insula, common to both lists, meet them.
- id: com-ea-channels-no-effect
  statement: The same comparison restricted to EA-candidate channels gave no significant result.
  source: Results, Behavioural and neural markers of changes of mind, paragraph 1
  quote: the same analysis restricted to EA-candidate channels did not yield any significant result, possibly
    due to lack of statistical power, as CoMs were rare
  depends_on:
  - ea-candidate-channels
  - fig6c-roi-com
  criterion: A claim of absence, judged on the paper's test. The comparison of fig6c-roi-com between CoM trials
    at CoM onset and trials without CoM at CoM-like times, as the Methods describe it, in the EA-candidate
    channels of each region. Reproduced when no region has a corrected time point with p < 0.05 from -400 to
    400 ms. The number of CoM trials and the largest effect per region are reported.
- id: no-signature-of-motion-direction
  statement: Neither single-variable nor multivariate analyses of high-gamma activity distinguished rightward
    from leftward motion.
  source: Discussion, Evidence accumulation and confidence, paragraph 2
  quote: we could not find univariate or multivariate signatures of rightward vs leftward visual motion
  criterion: A claim of absence for which the paper gives no method, in the text, the supplement or the code.
    The test, the channels, the time window, the classifier and its validation are all open, and no reading can
    be drawn from the paper. Absence has to be judged on the paper's own test, so the claim cannot be decided
    as published (methods_underspecified).
- id: no-common-code-ea-com
  statement: Multivariate analyses found no common population code between evidence accumulation and changes of
    mind.
  source: Discussion, Single channel level vs regional functional markers, paragraph 1
  quote: we could not find a common population code between evidence accumulation and CoMs using multivariate
    analyses
  criterion: A claim of absence for which the paper gives no method, in the text, the supplement or the code.
    The features, the decoder, the training and test sets and the threshold are all open, and no reading can be
    drawn from the paper, so the claim cannot be decided as published (methods_underspecified).
E
python tools/claims_check.py claims/goueytes-2025.yaml paper/*.txt; echo ----; python tools/claims_check.py claims/goueytes-2025.yaml paper/*.txt "$TMPDIR/s/supp1.txt"
grep -n -i "\brather\b\|—" claims/goueytes-2025.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/goueytes-2025.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),[k+str(sum(k in x for x in c)) for k in('quote','inferred','statistics','criterion','expected')],[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/goueytes-2025.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""  quote: To do so, we correlated mean high-gamma activity in a 400 ms window preceding decision time with
    confidence judgements. We found 9 such channels in the visual cortex, parietal cortex, and the pSMA,
    corresponding to 21.95 % of the EA-candidates channels (permutation test, p = 0.0019)""","""  quote: 'To do so, we correlated mean high-gamma activity in a 400 ms window preceding decision time with
    confidence judgements. We found 9 such channels in the visual cortex, parietal cortex, and the pSMA,
    corresponding to 21.95 % of the EA-candidates channels (permutation test: p = 0.0019)'""")
r("""  quote: the insula and the pSMA had similar peak effect latencies after the stimulus onset (pSMA, 537 ms,
    insula, 553 ms""","""  quote: 'the insula and the pSMA had similar peak effect latencies after the stimulus onset (pSMA: 537 ms,
    insula: 553 ms'""")
r("Figure 4A, 4C and 4D","Figure 4A to 4D")
open(p,'w').write(s)
E
cat > "$TMPDIR/im.py" <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import pymupdf
d=pymupdf.open("paper/10.1038-s41467-025-61744-8.supp-41467_2025_61744_MOESM1_ESM.pdf")
for n in (3,5,6,7): d[n-1].get_pixmap(dpi=110).save(f"{sys.argv[2]}/p{n}.png")
E
python -I "$TMPDIR/im.py" "$TMPDIR/pylib" "$TMPDIR/s"
python tools/claims_check.py claims/goueytes-2025.yaml paper/*.txt "$TMPDIR/s/supp1.txt"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p6.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p7.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p5.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -i 's/(3,5,6,7)/(1,2,4)/' "$TMPDIR/im.py"; python -I "$TMPDIR/im.py" "$TMPDIR/pylib" "$TMPDIR/s"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p2.png"
}
```

```
(Bash completed with no output)
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > "$TMPDIR/ed.py" <<'E'
p='claims/goueytes-2025.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""# page. No image of a main figure was at hand, so values shown only inside figures are not given.
""","""# page. Pages 1 to 7 of the supplement (Figures S1 to S9) were also read as images. No image of a main
# figure was at hand, so values shown only inside main figures are not given.
""")
r("""#     paper's figures do for HGA) and a split at the middle of each participant's range of ratings.
""","""#     paper's figures do for HGA) and a split at the middle of each participant's range of ratings. Figure S1C
#     shows near 0.55 to 0.6 of correct trials as high confidence in every patient, which fits the first.
""")
r("""    negative coefficient, the effect the paper predicts; not reproduced when one has. Significant positive
    coefficients, the size of the largest coefficients and the movement-aligned window are reported. The
    dlPFC,""","""    negative coefficient, the effect the paper predicts; not reproduced when one has. The window is fixed by
    Figure S8A, where the parietal cortex has an effect aligned to movement and none aligned to the stimulus,
    yet counts as "No" in Table 1. Significant positive coefficients, the size of the largest coefficients and
    the movement-aligned window are reported. The dlPFC,""")
r("""    have. The paper does not define the column; this reading follows its use of "post-decisional" for
    activity after decision time.""","""    have. The paper does not define the column; this reading follows its use of "post-decisional" for
    activity after decision time. In Figure S8A the effect in the IFC ends at about 0 ms, so the time of its
    last significant point is to be reported.""")
r("""    p < 0.05 with a positive coefficient. Table 1 does not say in which window. The readings are (a)
    movement-aligned, as the latencies of Figure 5C; (b) either window, as Figure 5 marks effects in both.""","""    p < 0.05 with a positive coefficient. Table 1 does not say in which window. The readings are (a)
    movement-aligned, as the latencies of Figure 5C and the only window with an effect in the parietal
    cortex in Figure S3A; (b) either window, as the figures mark effects in both.""")
r("""  statement: In the OFC and the insula the effect of confidence peaked later (134 ms on average, given as after
    the decision) and lasted well beyond the decision.""","""  statement: In the OFC and the insula the effect of confidence peaked later than in the parietal cortex and the
    pSMA (on average at -134 ms from the decision) and lasted well beyond the decision.""")
r("""    "−134 ms after decision time" can be read as (a) 134 ms after the decision or (b) 134 ms before it, both
    later than -246 ms; the tolerance is 13.4 ms.""","""    "−134 ms after decision time" can be read as (a) 134 ms before the decision, as the sign says and as
    Figure S3B supports, where the OFC peaks shortly before 0 ms, or (b) 134 ms after it, as the words say.
    Both are later than -246 ms; the tolerance is 13.4 ms.""")
r("""    follows. Reproduced when the high minus low difference peaks before movement onset and is falling
    at 500 ms in the first simulation, and in the second peaks after movement onset and is still positive at
    500 ms (the end of the window of Figure 5).""","""    follows, with Figure S6A and S6C as the guide. Reproduced when the high minus low difference peaks before
    movement onset and is back near zero (below 10% of its peak) at 500 ms in the first simulation, and in the
    second peaks after movement onset and is still positive at 500 ms (the end of the window of Figure 5).
    The 10% is a standard choice, as the paper gives no number.""")
r("""    from Figures S8 and S9, which compare the regional effects, as the same regions showing an effect of DT
    (pSMA, IFC, insula) and of confidence (pSMA, insula). Reproduced""","""    from Figures S8 and S9, which compare the regional effects, as the same regions showing an effect of DT
    (pSMA, IFC, insula) and of confidence (pSMA, insula), one corrected time point with p < 0.05 and the
    expected sign in either window. Either window is used because in Figure S8B and S8C the insula has an
    effect of DT aligned to movement only. Reproduced""")
r("""    the number of regions is reported.""","""    the number of regions is reported (Figure S5 shows the visual cortex, pSMA, OFC and insula).""")
open(p,'w').write(s)
E
python "$TMPDIR/ed.py"; python tools/claims_check.py claims/goueytes-2025.yaml paper/*.txt "$TMPDIR/s/supp1.txt"; python tools/claims_check.py claims/goueytes-2025.yaml paper/*.txt
grep -n -i "\brather\b\|—" claims/goueytes-2025.yaml; awk 'length>112' claims/goueytes-2025.yaml | head; git status --short claims paper
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/goueytes-2025.yaml` with 50 claims. It fits the schema, and all quotes check out when the checker is given the main text plus the supplement.

**If the checker gets only `paper/*.txt`, it reports 11 problems.** They come from 8 claims that quote the supplement, which is under `paper/` only as a PDF. I extracted its text to a temporary folder, which is not kept. The file's opening comment says to give the checker that text as a second file.

## What was read
- **Main text:** the version of record (PMC12311133), including Methods, legends and Table 1.
- **Supplement:** all 18 pages as text, and pages 1 to 7 (Figures S1 to S9) also as images. The second PDF holds only a "Please wait" page.
- **Code:** OSF 2KT97 links to GitLab `nfaivre/meta_rdk_public`, read at commit `4c3c988e`. I did not open the notebook outputs or its two tables of trial data.

## Counts
| | Claims |
|---|---|
| Total | 50 |
| With a quote | 49 (one is inferred from Table 1) |
| With statistics | 18 |
| With expected values | 24 |
| With a criterion | 50 |

One claim uses only the controls' data (`elsewhere`), and one compares patients with controls (`with_inputs`).

## Open details and contradictions, with the readings named
- **Responsive channels:** the Methods, Results and code each describe a different test and baseline. The Methods reading is the main one.
- **Accuracy effects on decision time and confidence:** the Methods give a gamma model, but the code fits a binomial model with the variables swapped.
- **Permutation tests:** it is unclear whether the fitting window is shuffled too, and which channels form the null.
- **Low-confidence trials:** the code drops every trial rated 50 or less, which the paper never mentions. I followed the code, with a variant that keeps them.
- **Regions showing changes of mind:** the text lists the parietal cortex, while the tables say no for it and yes for the dlPFC. Both lists are readings, and "similar pattern" has no threshold.
- **Late confidence peak:** "−134 ms after decision time" could mean before or after. Figure S3B favours before.
- **Also open:**
  - which trials and patients enter the behavioural averages, the AUROC and the change-of-mind rate
  - how confidence is split for the model
  - which correlation links readout time to AUROC
  - how accuracy-sensitive channels are selected
  - how the standardized coefficients are computed
  - how agreement on change-of-mind timing is judged

## Missing from the paper
- There is no method for the null results on motion direction or on a shared population code. Both claims are marked as not decidable as published.
- The repository has no code for the AUROC or the single-channel accuracy test.
- The printed model correlations for confidence (0.96 and 0.90) may be wrong: the code reprints the decision-time values there. They are not used as targets.
- No main-figure images were available, so values shown only in those figures are left out.

## End of run

50 turns, 6 minutes, $3.63 at API prices, result: success.
