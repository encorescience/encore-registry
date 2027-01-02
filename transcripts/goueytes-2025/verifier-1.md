# goueytes-2025 · verifier-1 · run 53338472031

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -60; wc -c paper/* docs/* docs/*/* 2>/dev/null; cat claims* */claims* 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 40000 goueytes-2025.yaml
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/65025161-1ae5-4f69-b37b-438d36c7b2e3/tool-results/bcki999dd.txt

Preview (first 2KB):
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
# page. Pages 1 to 7 of the supplement (Figures S1 to S9) were also read as images. No image of a main
# figure was at hand, so values shown only inside main figures are not given.
# Claims whose source says "Supplementary Information" quote that PDF. To check them, give the quote checker
# the supplement's extracted text as a second file; against the main text alone their quotes are not found.
#
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +40001 goueytes-2025.yaml
```

```
<persisted-output>
Output too large (34.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/65025161-1ae5-4f69-b37b-438d36c7b2e3/tool-results/bjlrqdq5i.txt

Preview (first 2KB):
annels) areas did not exhibit a significant effect at the ROI level
  depends_on:
  - ea-candidate-channels
  criterion: A claim of absence, judged on the paper's test. Models as method H with DT, stimulus-aligned, 200
    to 1000 ms. Reproduced when none of the three regions has a corrected time point with p < 0.05 and a
    negative coefficient, the effect the paper predicts; not reproduced when one has. The window is fixed by
    Figure S8A, where the parietal cortex has an effect aligned to movement and none aligned to the stimulus,
    yet counts as "No" in Table 1. Significant positive coefficients, the size of the largest coefficients and
    the movement-aligned window are reported. The dlPFC, also "No" in Table 1, has a single channel, which the code skips.
- id: fig4d-peak-latency-after-stimulus
  statement: The effect of decision time peaked at similar latencies after the stimulus in the pSMA (537 ms) and
    the insula (553 ms).
  source: Results, Analysis of regions of interest, paragraph 1; Figure 4D
  quote: 'the insula and the pSMA had similar peak effect latencies after the stimulus onset (pSMA: 537 ms,
    insula: 553 ms'
  depends_on:
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 45000 paper/*.txt
```

**Agent calls Bash**

```bash
tail -c +45001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat metardk.py
```

```
"""Loading, selection and regression for OPENNEURO:ds006253 (Goueytes et al. 2025).

Where a parameter comes from is given next to it. "Method A" to "Method I" are
the shared methods in the opening comment of claims/goueytes-2025.yaml, which
cite the paper (doi:10.1038/s41467-025-61744-8) and its code
(gitlab.com/nfaivre/meta_rdk_public at commit
4c3c988e42e806398381a059e947b43f9f5c262f, "the code" below).

Everything is streamed from the pinned snapshot into memory. The high-gamma
files are Python pickles. They are read with an unpickler that accepts numpy
arrays and nothing else, so that a file cannot run code.
"""

import io
import json
import pickle
import re
import zlib
from concurrent.futures import ProcessPoolExecutor

[... 546 more lines not kept]
```

**Agent calls Bash**

```bash
cat racemodel.py regions.py figures.py
```

```
<persisted-output>
Output too large (34.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/65025161-1ae5-4f69-b37b-438d36c7b2e3/tool-results/b45sv75j0.txt

Preview (first 2KB):
"""The race model of Goueytes et al. 2025 (Methods, Evidence accumulation model; Method I of the claims file).

A port of the authors' MATLAB (gitlab.com/nfaivre/meta_rdk_public, Model/, commit
4c3c988e42e806398381a059e947b43f9f5c262f). Two accumulators with unit noise per 1 ms step and
correlation -sqrt(0.5), means -v and +v, floor 0. The first to pass the bound decides. Every
function below names the file it follows.
"""

import numba as nb
import numpy as np
from scipy.optimize import minimize
from scipy.stats import binom, rankdata

DT = 1e-3                # s, config.m (opts.dt)
K = 7000                 # steps simulated, config.m (opts.L = 7 s)
N = 1000                 # simulated trials, Methods
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        if o.get('output_type')=='error': t=o['evalue']
        print('--- OUT', 'IMG' if 'image/png' in o.get('data',{}) else ''); print(t[:9000])
E
python3 $TMPDIR/d.py behaviour_and_race_model.ipynb > $TMPDIR/b.txt; python3 $TMPDIR/d.py high_gamma.ipynb > $TMPDIR/h.txt; wc $TMPDIR/*.txt; head -c 48000 $TMPDIR/b.txt
```

```
<persisted-output>
Output too large (47KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/65025161-1ae5-4f69-b37b-438d36c7b2e3/tool-results/bhwexnruw.txt

Preview (first 2KB):
  1348  11302  92548 /tmp/claude-1001/b.txt
  1857  16578 133864 /tmp/claude-1001/h.txt
  3205  27880 226412 total

=== [0] markdown
# Goueytes et al. (2025) on OpenNeuro ds006253: behaviour and the race model

**Paper.** Goueytes et al. (2025). Evidence accumulation in the pre-supplementary motor area and
insula drives confidence and changes of mind. *Nature Communications* 16, 6998.
[doi:10.1038/s41467-025-61744-8](https://doi.org/10.1038/s41467-025-61744-8). The claims were written from the
version of record with its Methods and legends, the Supplementary Information and the paper's code
(gitlab.com/nfaivre/meta_rdk_public at commit 4c3c988e, "the code").

**Dataset.** [OPENNEURO:ds006253](https://openneuro.org/datasets/ds006253/versions/1.0.3), snapshot 1.0.3,
doi:10.18112/openneuro.ds006253.v1.0.3. The paper cites snapshot 1.0.1. Snapshot 1.0.3 is pinned because 1.0.1 has
no changes of mind marked for sub-02 (shown below); they were added in 1.0.2, and with them the share of changes of
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "goueytes-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for Goueytes et al. (2025), Nature Communications 16, 6998, doi:10.1038/s41467-025-61744-8,
2	# "Evidence accumulation in the pre-supplementary motor area and insula drives confidence and changes of
3	# mind". Data in OPENNEURO:ds006253.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
5	# protocol as stated in docs/protocol.md. The dataset's files were not opened. What its archive page says
6	# was read only as the registry records it (papers/match/openneuro-ds006253.yaml and the entry in
7	# targets/openneuro.json: name, 21 subjects, folder names).
8	#
9	# TEXT READ. The version of record as served by PubMed Central (PMC12311133, JATS flattened), main text with
10	# Methods, legends and Table 1, and the Supplementary Information PDF (MOESM1, 18 pages, Figures S1 to S14,
11	# Tables S1 to S4), read as text extracted from the PDF. The second PDF (MOESM2) holds only a "Please wait"
12	# page. Pages 1 to 7 of the supplement (Figures S1 to S9) were also read as images. No image of a main
13	# figure was at hand, so values shown only inside main figures are not given.
14	# Claims whose source says "Supplementary Information" quote that PDF. To check them, give the quote checker
15	# the supplement's extracted text as a second file; against the main text alone their quotes are not found.
16	#
17	# CODE READ. The paper links OSF 2KT97, whose only content is a linked GitLab repository,
18	# gitlab.com/nfaivre/meta_rdk_public, read at commit 4c3c988e42e806398381a059e947b43f9f5c262f (2025-07-31).
19	# It holds the task (Paradigm), MATLAB preprocessing (Preprocessing), Python notebooks (Analysis) and the
20	# race model (Model). Only the source of the notebooks was read, not their saved outputs. Not opened:
[... 1098 more lines not kept]
```

**Agent calls Bash**

```bash
echo $TMPDIR; ls $TMPDIR
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.txt",
 "allow_large": true
}
```

```
/tmp/claude-1001
-home-runner-work--temp
-home-runner-work--temp-work
b.txt
bash-edit-diff
d.py
h.txt
plugin-tool-staging
```

```
1	
2	=== [0] markdown
3	# Goueytes et al. (2025) on OpenNeuro ds006253: behaviour and the race model
4	
5	**Paper.** Goueytes et al. (2025). Evidence accumulation in the pre-supplementary motor area and
6	insula drives confidence and changes of mind. *Nature Communications* 16, 6998.
7	[doi:10.1038/s41467-025-61744-8](https://doi.org/10.1038/s41467-025-61744-8). The claims were written from the
8	version of record with its Methods and legends, the Supplementary Information and the paper's code
9	(gitlab.com/nfaivre/meta_rdk_public at commit 4c3c988e, "the code").
10	
11	**Dataset.** [OPENNEURO:ds006253](https://openneuro.org/datasets/ds006253/versions/1.0.3), snapshot 1.0.3,
12	doi:10.18112/openneuro.ds006253.v1.0.3. The paper cites snapshot 1.0.1. Snapshot 1.0.3 is pinned because 1.0.1 has
13	no changes of mind marked for sub-02 (shown below); they were added in 1.0.2, and with them the share of changes of
14	mind is the paper's. That table is the only data file that differs between 1.0.1 and 1.0.3.
15	
16	**This notebook** tests the claims on behaviour (`derivatives/beh`) and on the race model. The claims on high-gamma
17	activity are in `high_gamma.ipynb`. The ids of the files read are printed by the first cell.
18	
19	**Outside input.** The controls' trials are not in the dataset. They come from the code repository at the commit above
20	(`Model/data_summary_ctr.csv`). The numbers of the trials marked as artifacts come from
[... 1329 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/h.txt",
 "allow_large": true
}
```

```
1	
2	=== [0] markdown
3	# Goueytes et al. (2025) on OpenNeuro ds006253: high-gamma activity
4	
5	**Paper.** Goueytes et al. (2025). Evidence accumulation in the pre-supplementary motor area and insula drives
6	confidence and changes of mind. *Nature Communications* 16, 6998.
7	[doi:10.1038/s41467-025-61744-8](https://doi.org/10.1038/s41467-025-61744-8). The claims were written from the
8	version of record with its Methods and legends, the Supplementary Information and the paper's code
9	(gitlab.com/nfaivre/meta_rdk_public at commit 4c3c988e, "the code"). "Method A" to "Method I" are the shared methods
10	in the opening comment of `claims/goueytes-2025.yaml`.
11	
12	**Dataset.** [OPENNEURO:ds006253](https://openneuro.org/datasets/ds006253/versions/1.0.3), snapshot 1.0.3,
13	doi:10.18112/openneuro.ds006253.v1.0.3. The paper cites snapshot 1.0.1, in which sub-02 has no changes of mind marked;
14	`behaviour_and_race_model.ipynb` shows the difference. Every other data file is the same in both.
15	
16	**This notebook** uses `derivatives/hga` (high-gamma activity, HGA), `derivatives/beh`, `derivatives/anat` and
17	`derivatives/velocities`. The ids of the files read are printed by the first cell. The raw recordings are not in the
18	dataset, so the preprocessing (Method C) is taken as deposited.
19	
20	**Outside input.** The artifact trials, the channels moved to the insula after a look at the MRI and the channels
[... 1838 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "racemodel.py"
}
```

```
1	"""The race model of Goueytes et al. 2025 (Methods, Evidence accumulation model; Method I of the claims file).
2	
3	A port of the authors' MATLAB (gitlab.com/nfaivre/meta_rdk_public, Model/, commit
4	4c3c988e42e806398381a059e947b43f9f5c262f). Two accumulators with unit noise per 1 ms step and
5	correlation -sqrt(0.5), means -v and +v, floor 0. The first to pass the bound decides. Every
6	function below names the file it follows.
7	"""
8	
9	import numba as nb
10	import numpy as np
11	from scipy.optimize import minimize
12	from scipy.stats import binom, rankdata
13	
14	DT = 1e-3                # s, config.m (opts.dt)
15	K = 7000                 # steps simulated, config.m (opts.L = 7 s)
16	N = 1000                 # simulated trials, Methods
17	RHO = -np.sqrt(0.5)      # Methods
18	ND_SD = 0.06             # s, Methods
19	LO, HI = 0.1, 2.5        # s, config.m (opts.cens, cens2)
20	POST = 2000              # steps kept after the decision (evacc.m, tpostdecacc = 2 s)
[... 283 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "regions.py"
}
```

```
1	"""Channel selection, permutation tests and region models for OPENNEURO:ds006253 (Goueytes et al. 2025).
2	
3	Builds on metardk.py, whose docstring says what "Method A" to "Method I" and "the code" are. Call
4	`setup(files, beh, data)` once; the functions that take a participant or a model then run in worker
5	processes that share the loaded high gamma with the parent (fork), so nothing is copied.
6	"""
7	
8	import io
9	import multiprocessing as mp
10	from concurrent.futures import ProcessPoolExecutor
11	
12	import numpy as np
13	import pandas as pd
14	import scipy.stats as st
15	from scipy.signal import resample
16	
17	import metardk as m
18	
19	WORKERS = 4
20	MIN_COM = 10        # correct CoM trials a participant needs (code, 03c; "not <10" in Methods, Changes of Mind)
[... 418 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-025-61744-8.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext R Rscript; python3 -c "
import numba,scipy,statsmodels,pandas,sys;print(sys.version,numba.__version__,scipy.__version__,statsmodels.__version__)"; python3 -c "import fitz" ; python3 -c "import pypdf"; pdftotext -layout paper/*MOESM1* $TMPDIR/s.txt; wc $TMPDIR/s.txt
curl -s -m 60 -H 'Content-Type: application/json' https://openneuro.org/crn/graphql -d '{"query":"{ snapshot(datasetId: \"ds006253\", tag: \"1.0.3\") { files(recursive:true){filename size directory} } }"}' -o $TMPDIR/f.json; python3 - <<'E'
import json,os,collections
d=json.load(open(os.environ['TMPDIR']+'/f.json'))['data']['snapshot']['files']
f=[x['filename'] for x in d if not x['directory']]
print(len(f)); print([x for x in f if '/' not in x]); print([x for x in f if 'sub-11' in x]); print([x for x in f if 'sub-04' in x])
E
curl -s -m 30 -o /dev/null -w '%{http_code}\n' "https://gitlab.com/api/v4/projects/nfaivre%2Fmeta_rdk_public/repository/tree?ref=4c3c988e42e806398381a059e947b43f9f5c262f&recursive=true&per_page=100"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -m venv v && v/bin/pip -q install numba numpy scipy pandas requests statsmodels pymupdf 2>&1 | tail -2; v/bin/python - <<'E'
import fitz
d=fitz.open([__import__('glob').glob('paper/*MOESM1*')][0][0])
open('s.txt','w').write('\n'.join(f'##P{i+1}\n'+p.get_text() for i,p in enumerate(d)))
E
wc s.txt
mkdir -p code; cd code; git clone -q --depth 50 https://gitlab.com/nfaivre/meta_rdk_public.git repo 2>&1|tail -2; cd repo && git log --oneline | head -3; find . -type f -not -path './.git/*' | head -80
```

**Agent calls Bash**

```bash
cat $TMPDIR/s.txt | cut -c1-1500 | head -c 29000
```

Result: not kept, because it reads the paper's text.

```
##P1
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
 
 
[... 650 more lines not kept]
```

**Agent**

The materials are read. Next I'm checking the authors' linked code and running the helpers on synthetic data.

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/Analysis; cat > $TMPDIR/n.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='code' and s.strip():
        print(f'--[{i}]');print(s[:3500])
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
            if t: print('  >>',t[:500])
E
python3 -I $TMPDIR/n.py 02a_EA_el_selection.ipynb | head -c 14000; echo; echo ======FUNC; grep -n "^def" func.py
```

```
--[0]
%run imports.py
%load_ext autoreload
%autoreload 2
import cf
from sklearn.linear_model import LinearRegression
from scipy.stats import spearmanr
import pickle
mars_atlas = pd.read_csv(cf.mars_atlas_path)
--[1]
### Loading dataset
with open('sub_dataset.pickle', 'rb') as handle:
    data = pickle.load(handle)
--[3]
data_path = cf.data_path
resp_el_new = {}
total_el = 0
resp_el_count = 0
WM_el = 0
for sub in cf.subs:
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/Analysis; python3 -I $TMPDIR/n.py 03c_ROI_CoM_analysis.ipynb | head -c 20000
```

```
--[1]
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
mars_atlas = pd.read_csv(cf.mars_atlas_path)
--[3]
with open('sub_dataset_CoM.pickle', 'rb') as handle:
    data = pickle.load(handle)
with open('resp_el.pickle', 'rb') as handle:
        resp_el = pickle.load(handle) 
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/Model; cat config.m step3_modelcomp.m step2_fitconf.m functions/fitconf.m functions/fitrt.m functions/evacc.m functions/dv2conf.m | head -c 24000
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
[... 672 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, scipy.stats as st, metardk as m, regions as R, racemodel as rm, statsmodels.api as sm
rng=np.random.default_rng(1)
# gamma glmm recovery and null calibration
ps=[];bs=[];ses=[]
for rep in range(150):
    ns,nc,nt=4,8,100
    so=np.repeat(np.arange(ns),2); u=rng.normal(0,.1,ns); v=rng.normal(0,.1,nc)
    ch=np.repeat(np.arange(nc),nt); x=rng.normal(size=nc*nt)
    mu=np.exp(.1+u[so[ch]]+v[ch]+(-.05 if rep>=100 else 0)*x)
    y=rng.gamma(8,mu/8)
    b,se,p=m.gamma_glmm(y,x,ch,so)
    if rep<100: ps.append(p[0])
    else: bs.append(b[0]);ses.append(se[0])
print('null rate',np.mean(np.array(ps)<.05),'recovered',np.mean(bs),'sd',np.std(bs),'se',np.mean(ses))
# glm2 vs statsmodels
a=rng.gamma(5,.2,200); l=rng.integers(0,2,200).astype(float)
g=sm.GLM(a,sm.add_constant(l),family=sm.families.Gamma(sm.families.links.Log())).fit()
n1=l.sum();print(g.params[1],g.bse[1],g.pvalues[1],R.glm2(n1,(a*l).sum(),(a*a*l).sum(),200-n1,(a*(1-l)).sum(),(a*a*(1-l)).sum()))
# binom glmm
gp=np.repeat(np.arange(15),100);uu=rng.normal(0,.4,15);xx=rng.normal(size=1500)
yy=rng.random(1500)<1/(1+np.exp(-(.5+uu[gp]-.3*xx)));print('binom -0.3:',m.binom_glmm(yy,xx,gp))
# ks_p
x1,x2=rng.normal(size=150),rng.normal(.2,1,300);print(rm.ks_p(x1,x2),st.ks_2samp(x1,x2,method='asymp').pvalue)
print('auroc',rm.auroc(xx,yy), (lambda p:st.mannwhitneyu(xx[yy],xx[~yy]).statistic/(yy.sum()*(~yy).sum()))(0))
# epochs
X=np.tile(np.arange(-256,3584)/512,(1,2,1)).astype('f4');e=m.epochs(X,np.array([1.,2.]),.5,.5,[0,1]);print(e[0,:,0],e[0,:,256],e[0,:,-1])
# velocity alignment
c=rng.uniform(1,5,50);L=np.insert(c+.03,[5,20],[9,7]);print('align',R.align(L,c)[[4,5,19,20,49]])
# binomial pmf cell
E
time $TMPDIR/v/bin/python $TMPDIR/t.py
```

```
metardk.py:539: RuntimeWarning: overflow encountered in exp
  p = 1 / (1 + np.exp(-(eta0 + th * u[g])))
null rate 0.01 recovered -0.05321543962650679 sd 0.012191627487062704 se 0.012509550864627055
0.027781081690328745 0.06519548439962645 0.6700206099451478 (np.float64(0.027781081690328932), np.float64(0.0651954843996265), np.float64(0.670020609945146))
binom -0.3: (np.float64(-0.2589495198529493), np.float64(0.05776104830606967), np.float64(7.356067625992702e-06))
0.1431510946191935 0.14178048963770506
auroc 0.43338316439159297 0.43338316439159297
[0.5 1.5] [1. 2.] [1.4980469 2.4980469]
align [ 4  6 20 22 51]

real	0m4.238s
user	0m4.663s
sys	0m0.193s
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/Analysis; sed -n 145,191p func.py; sed -n 385,530p func.py; grep -il "svm\|svc\|LogisticRegression\|decod\|stim_dir\|cross_val" *.ipynb *.py; python3 -I $TMPDIR/n.py research.ipynb | head -c 1500; cat cf.py | head -60
```

```
def run_MGLM_EA_CA(p_crit, window, an_window, downsample, data, var, nest): 
    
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
    ROI_data = {}
[... 245 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/Analysis; python3 -I $TMPDIR/n.py 03b_ROI_analysis_conf.ipynb | head -c 9000; echo; echo =====02b; python3 -I $TMPDIR/n.py 02b_conf_el_selection.ipynb | grep -n -i "perm\|pval\|count" | head -70
```

```
--[1]
%run imports.py
%load_ext autoreload
%autoreload 2
import cf
from sklearn.linear_model import LinearRegression
from scipy.stats import spearmanr
import pickle
from scipy.signal import resample
from scipy.signal import savgol_filter
--[2]
### Loading dataset
with open('sub_dataset.pickle', 'rb') as handle:
    data = pickle.load(handle)
with open('resp_el.pickle', 'rb') as handle:
    resp_el = pickle.load(handle)
with open('EA_el.pickle', 'rb') as handle:
    EA_el = pickle.load(handle)
--[4]
data_stim = {}
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; python3 - <<'E'
import json
s=json.load(open('Analysis/03c_ROI_CoM_analysis.ipynb'))['cells'][9]['source'];s=''.join(s);i=s.find('### Testing CoM vs nCoM');print(s[i:i+3500])
E
head -3 Model/data_summary_pat.csv Model/data_summary_ctr.csv; sed -n 20,110p Model/step1_fitrt.m; nproc
```

```
### Testing CoM vs nCoM
        cond_data = df_ROI.loc[df_ROI["cond"]!='Move']
        pval = run_GLM_CoM(cf.min_RT, cf.pvalue, cf.downsample, cond_data, "C(cond)", cf.cor_window_move, cf.window_move)
        plot_pval_mGLM(pval, ax1, np.linspace(-cf.window_move[0], cf.window_move[1], int((cf.window_move[0]+cf.window_move[1])*cf.downsample)), 'k')
        ax2.plot(x_axis, np.mean(np.concatenate(all_move_CoM), axis = 0), color = 'b',label = 'CoM move-aligned')
        res = bootstrap((np.concatenate(all_move_CoM),), np.mean, vectorized = True, method="basic", n_resamples = 2000)
        
        ax2.fill_between(x_axis, res.confidence_interval[0], res.confidence_interval[1], alpha = 0.1)
        ax2.plot(x_axis, np.mean(np.concatenate(all_move), axis = 0), color = 'orange',label = 'nCoM Move-aligned')
        ci = CI(np.concatenate(all_move))
        mean_m = np.mean(np.concatenate(all_move), axis = 0)
        ax2.fill_between(x_axis, mean_m-ci, mean_m+ci, alpha = 0.1)
        ax2.axvline(0, color = 'k', linestyle = '--')
        ax1.set_ylabel("Mean Hga")
        ax1.set_xlabel("Time (s)")
        ax2.set_xlabel("Time (s)")
        
        ### Testing CoM vs Move
        cond_data = df_ROI.loc[df_ROI["cond"]!='nCoM']
        pval = run_GLM_CoM(cf.min_RT, cf.pvalue, cf.downsample, cond_data, "C(cond)", cf.cor_window_move, cf.window_move)
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/u.py <<'E'
import os,pandas as pd,numpy as np,scipy.stats as st
D=os.environ['TMPDIR']+'/code/repo/Model/'
P=pd.read_csv(D+'data_summary_pat.csv');C=pd.read_csv(D+'data_summary_ctr.csv')
M=['sub-pat%02d'%i for i in (1,2,3,4,6,7,8,9,10,12,13,18,19,22,23)]
K=['sub-ctr%02d'%i for i in (1,3,5,6,7,8,9,11,12,13,14,15)]
def per(d):
    d=d[(d.cor!=99)&d.mvonset.between(.1,2.5)]
    return pd.DataFrame({s:dict(acc=(g.cor==1).mean(),dc=g.mvonset[g.cor==1].mean(),de=g.mvonset[g.cor!=1].mean()) for s,g in d.groupby('suj')}).T
print(P.columns.tolist(),P.suj.nunique(),C.suj.nunique(),C.columns.tolist())
for pn,p in (('with CoM',per(P)),('no CoM',per(P[P.CoM==0]))):
  for a,S in (('15',M),('all16',list(p.index))):
    for b,T in (('12',K),('13',None),('15',list(per(C).index))):
      c=per(C)
      if T is None: continue
      print(pn,a,b,[(float(st.mannwhitneyu(c.loc[T,k],p.loc[S,k]).statistic),round(float(st.mannwhitneyu(c.loc[T,k],p.loc[S,k]).pvalue),2)) for k in ('acc','dc','de')])
E
$TMPDIR/v/bin/python -I $TMPDIR/u.py
cat > $TMPDIR/g.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, metardk as m
from concurrent.futures import ProcessPoolExecutor
def j(s):
    rng=np.random.default_rng(s);ns,nc,nt=4,8,100;so=np.repeat(np.arange(ns),2);ch=np.repeat(np.arange(nc),nt)
    u=rng.normal(0,.1,ns);v=rng.normal(0,.1,nc);x=rng.normal(size=nc*nt);y=rng.gamma(8,np.exp(u[so[ch]]+v[ch])/8)
    return m.gamma_glmm(y,x,ch,so)[2][0]
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e: p=np.array(list(e.map(j,range(1500),chunksize=50)))
    print('null rejection at .05',(p<.05).mean(),'at .01',(p<.01).mean())
E
time $TMPDIR/v/bin/python $TMPDIR/g.py
```

```
['suj', 'group', 'stim', 'mvonset', 'dir', 'cor', 'rt', 'triconf', 'biconf', 'contconf', 'CoM', 'CoM_RT'] 16 15 ['suj', 'group', 'stim', 'mvonset', 'dir', 'cor', 'rt', 'biconf']
with CoM 15 12 [(114.0, 0.25), (108.0, 0.39), (104.0, 0.51)]
with CoM 15 15 [(146.0, 0.17), (133.0, 0.41), (nan, nan)]
with CoM all16 12 [(115.0, 0.39), (109.0, 0.56), (105.0, 0.69)]
with CoM all16 15 [(148.0, 0.28), (135.0, 0.57), (nan, nan)]
no CoM 15 12 [(108.0, 0.39), (111.0, 0.32), (107.0, 0.42)]
no CoM 15 15 [(138.0, 0.3), (137.0, 0.32), (nan, nan)]
no CoM all16 12 [(109.0, 0.56), (112.0, 0.47), (108.0, 0.59)]
no CoM all16 15 [(140.0, 0.44), (139.0, 0.46), (nan, nan)]
null rejection at .05 0.04933333333333333 at .01 0.008666666666666666

real	0m6.686s
user	0m22.907s
sys	0m0.475s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/r.py <<'E'
import sys,os; sys.path.insert(0,'
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,pandas as pd,scipy.stats as st,racemodel as rm
from concurrent.futures import ProcessPoolExecutor
P=pd.read_csv(os.environ['TMPDIR']+'/code/repo/Model/data_summary_pat.csv')
M=['sub-pat%02d'%i for i in (1,2,3,4,6,7,8,9,10,12,13,18,19,22,23)]
P=P[(P.CoM==0)]
def j(a):
    seed,s=a;g=P[P.suj==s]
    if seed not in rm._NOISE: rm._NOISE.clear(); rm._NOISE[seed]=rm.noise(seed)
    nz=rm._NOISE[seed];dt=g.mvonset.to_numpy();c=(g.cor==1).to_numpy();h=(g.biconf==2).to_numpy()
    par=rm.fit_decision(dt,c,nz);sim=rm.simulate(par,nz);f=rm.fit_confidence(dt,c,h,sim)
    pr=rm.predict(par,f,sim);ob=rm.observe(dt,c,h)
    return dict(seed=seed,s=s,post=f['start']>0,readout=f['readout'],thr=f['thr'],kept=len(sim['rt']),**{k:par[k] for k in('bound','drift','nd')},**{'o'+k:v for k,v in ob.items()},**{'s'+k:pr[k] for k in ob})
if __name__=='__main__':
    rm.fit_decision(np.array([.5,.6]),np.array([True,False]),(rm.noise(0)[0][:20],rm.noise(0)[1][:20]))
    with ProcessPoolExecutor(4) as e: d=pd.DataFrame(list(e.map(j,[(k,s) for k in (11,12,13,14,15) for s in M])))
    for k,g in d.groupby('seed'):
        print(k,'post',g.post.sum(),'readout %.3f'%g.readout.mean(),g[['bound','drift','nd','thr']].mean().round(4).to_dict(),'kept min',g.kept.min(),{q:round(st.spearmanr(g['o'+q],g['s'+q]).statistic,2) for q in('dt_correct','dt_error','accuracy','high_correct','high_error')})
E
time $TMPDIR/v/bin/python $TMPDIR/r.py
```

**Agent calls Bash**

```bash
U=$(curl -s -m 60 -H 'Content-Type: application/json' https://openneuro.org/crn/graphql -d '{"query":"{ snapshot(datasetId: \"ds006253\", tag: \"1.0.3\") { readme } }"}'); echo "$U" | head -c 5000
```

```
11 post 9 readout 0.223 {'bound': 44.0245, 'drift': 0.0195, 'nd': 0.1644, 'thr': 39.0785} kept min 328 {'dt_correct': np.float64(0.97), 'dt_error': np.float64(0.91), 'accuracy': np.float64(0.71), 'high_correct': np.float64(0.92), 'high_error': np.float64(0.84)}
12 post 12 readout 0.276 {'bound': 43.8919, 'drift': 0.0209, 'nd': 0.1523, 'thr': 38.1122} kept min 493 {'dt_correct': np.float64(0.97), 'dt_error': np.float64(0.91), 'accuracy': np.float64(0.58), 'high_correct': np.float64(0.98), 'high_error': np.float64(0.94)}
13 post 13 readout 0.226 {'bound': 47.4302, 'drift': 0.0182, 'nd': 0.2452, 'thr': 39.5307} kept min 10 {'dt_correct': np.float64(0.95), 'dt_error': np.float64(0.82), 'accuracy': np.float64(0.41), 'high_correct': np.float64(0.91), 'high_error': np.float64(0.94)}
14 post 11 readout 0.238 {'bound': 43.9133, 'drift': 0.0208, 'nd': 0.1451, 'thr': 37.4325} kept min 534 {'dt_correct': np.float64(0.97), 'dt_error': np.float64(0.87), 'accuracy': np.float64(0.51), 'high_correct': np.float64(0.94), 'high_error': np.float64(0.94)}
15 post 8 readout 0.237 {'bound': 43.7719, 'drift': 0.0211, 'nd': 0.171, 'thr': 39.9302} kept min 505 {'dt_correct': np.float64(0.97), 'dt_error': np.float64(0.9), 'accuracy': np.float64(0.61), 'high_correct': np.float64(0.89), 'high_error': np.float64(0.91)}

real	2m29.712s
user	9m39.981s
sys	0m1.474s
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  grep -c '^- id:' goueytes-2025.yaml; grep '^- id:' goueytes-2025.yaml | cut -c7- | tr '\n' ' '; grep -n -i "pooled\|robust\|draws" high_gamma.ipynb regions.py | cut -c1-200 | head
```

```
50
behaviour-descriptives behaviour-long-decision-times behaviour-accuracy-decision-time behaviour-accuracy-confidence behaviour-auroc behaviour-patients-controls fig1c-model-fit model-postdecisional-better model-readout-time model-parameters model-readout-auroc figs2-model-controls responsive-channels channels-higher-for-correct ea-candidate-channels fig2-ea-channels-all-regions figs14-no-positive-correlation-at-decision confidence-channels-before-decision fig3-confidence-channels-after-decision confidence-channels-after-decision-frontal confidence-channels-overlap-windows confidence-channels-outside-ea confidence-stronger-than-decision-time fig4-roi-evidence-accumulation table1-roi-no-evidence-accumulation fig4d-peak-latency-after-stimulus fig4d-peak-before-or-after-decision table1-roi-ea-postdecisional fig5-roi-confidence table1-roi-no-confidence fig5-confidence-early-profile fig5-confidence-late-profile roi-both-markers-psma-insula roi-effects-with-decision-time-interaction roi-effects-with-mouse-velocity figs7-sensory-evidence-covariate results-without-exclusions standardized-confidence-effects fig5-simulated-confidence-traces figs5-roi-accuracy channels-outside-rois com-proportion figs4-com-accuracy com-confidence fig6b-com-timing-model figs1d-com-timing-not-correlated fig6c-roi-com com-ea-channels-no-effect no-signature-of-motion-direction no-common-code-ea-com high_gamma.ipynb:3080:      "  kernel density, 100 draws (code)   2i   ['OFC', 'pSMA']  equals the text False, the tables False, holds pSMA, OFC and insula False\n",
high_gamma.ipynb:3081:      "  kernel density, 100 draws (code)   2ii  ['Insula', 'OFC', 'pSMA']  equals the text False, the tables False, holds pSMA, OFC and insula True\n"
high_gamma.ipynb:3103:    "SUMS[\"kernel density, 100 draws (code)\"] = R.com_sums(resp[\"a\"], main10, m.seed(\"fig6c-roi-com\"), 100, True)\n",
regions.py:21:N_DRAWS = 50        # CoM-like times per trial (Methods, Changes of Mind); the code draws 100
regions.py:364:
[... 4 more lines not kept]
```

**Agent**

# Verifier report, round 1: Goueytes et al. 2025, ds006253 v1.0.3

My outcomes for the 50 claims are 30 reproduced, 12 partially reproduced, 6 not reproduced and 2 blocked. Cell indices are `B[n]` for `behaviour_and_race_model.ipynb` and `H[n]` for `high_gamma.ipynb`.

**How I checked**
- I read both notebooks, the helper modules, the claims file, the main text and the supplement's extracted text.
- I queried the OpenNeuro API for the file list and README.
- I read the authors' linked code at commit 4c3c988e.
- I tested the helpers on synthetic data.
- I ran one extra race-model check: 5 new seeds on the authors' public trial table, without change-of-mind (CoM) trials. I did not download the dataset or re-run the notebooks.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| behaviour-descriptives | reproduced | B[12] reading (a): 78.77%, 78.82%, 1.44 s, 2.89 s. All four are within 10%. |
| behaviour-long-decision-times | reproduced | B[14] reading (a): 17.03%. The other readings give 21 to 25%. |
| behaviour-accuracy-decision-time | reproduced | B[16]: gamma model β = -0.085, p = 4e-5; binomial model β = -0.204, p = 0.037. Both are in tolerance. The binomial model matches the printed -0.2, but its p is not < 0.001. |
| behaviour-accuracy-confidence | reproduced | B[18]: the binomial reading gives 2.32 (17 patients) and 1.84 (21 patients), both in tolerance. The gamma model printed in the Methods gives 0.049, far outside it. |
| behaviour-auroc | reproduced | B[20]: 0.604 (SE 0.020), and 0.60 to 0.63 under most other readings. |
| behaviour-patients-controls | partially_reproduced | B[22]: accuracy and decision times (DT) show no difference (p ≥ 0.32). The six low/mid/high confidence tests cannot be made because the controls' table has only two bins (data_missing for that part). |
| fig1c-model-fit | partially_reproduced | B[32], claim's seed: 4 of 5 correlations pass, accuracy ρ = 0.475. All five pass in 2 of 5 seeds, and in 5 of 5 with CoM trials kept. |
| model-postdecisional-better | not_reproduced | B[34], claim's seed: 7 of 15. Main-reading seeds give 7, 11, 8, 12, 13 and my five give 9, 12, 13, 11, 8, so 4 of 10 reach 12 to 14. With CoM trials kept it is 12 to 13 in every seed (see problem 1). |
| model-readout-time | reproduced, seed-dependent | B[36]: the claim's seed gives 0.131 s, which fails. I judge over seeds: 8 of 10 (3 of 5 theirs, 5 of 5 mine) lie in 0.21 to 0.39 s, mean 0.24 s. On the claim's seed alone it is not reproduced. |
| model-parameters | partially_reproduced, seed-dependent | B[38]: 0, 2, 3, 4, 4 values in tolerance by seed; my seeds give 4, 4, 3, 4, 3. On the claim's seed alone it is not reproduced. |
| model-readout-auroc | partially_reproduced | B[40]: both correlations are positive with p < 0.05 in all 5 main seeds. At the claim's seed the values (0.69 and 0.52, Spearman, ratings) are outside tolerance. |
| figs2-model-controls | partially_reproduced | B[42], claim's seed: 4 of 5 pass, accuracy ρ = 0.594. All five pass in 3 of 5 seeds. |
| fig5-simulated-confidence-traces | reproduced | B[44], all 15 patients: the first simulation peaks at -177 ms and ends at 0. The second peaks at +264 ms and is at 90% of its peak at 500 ms. Both hold in 5 of 5 seeds. |
| fig6b-com-timing-model | partially_reproduced, weak | B[46]: 5 of 9 bins overlap; seeds give 5, 6, 5, 4, 3. Simulated onsets are later than observed (1.38 against 1.07 s). |
| figs1d-com-timing-not-correlated | reproduced | B[48]: p > 0.05 in every seed and patient set. With n = 13 only \|R\| above about 0.55 is detectable. |
| com-proportion | reproduced | B[24]: 9.64%, mean over the 21 patients. |
| figs4-com-accuracy | reproduced | B[26]: β = -0.307, p = 0.018. |
| com-confidence | reproduced | B[28]: β = -4.871, p < 1e-15. |
| responsive-channels | reproduced | H[14]: 1138, 412 and 103 under (a), 102 under (c). |
| channels-higher-for-correct | partially_reproduced | H[16]: 8 higher for correct (permutation p = 0.001), but 3 higher for errors. The run-of-five rule gives 4 and 1. Neither gives 6 and 0. |
| ea-candidate-channels | partially_reproduced | H[18]: the count is 41. Against null (a), the one the paper describes, the shuffled mean is 35.7 and p = 0.09 to 0.13. Only null (b) gives p = 0.001 (see problem 2). |
| fig2-ea-channels-all-regions | reproduced | H[20]: all seven regions have at least one channel. |
| figs14-no-positive-correlation-at-decision | reproduced | H[22]: 0 of 41, smallest p = 0.166. |
| confidence-channels-before-decision | reproduced | H[26]: 9 channels, p = 0.001, each named region has one. Five of the 9 lie outside those regions (4 insula, 1 OFC). |
| fig3-confidence-channels-after-decision | reproduced | H[28]: 11 channels, p = 0.001 under both nulls. |
| confidence-channels-after-decision-frontal | reproduced | H[30]: 9 of 11 (81.8%), 7 insula and 2 OFC. |
| confidence-channels-overlap-windows | reproduced | H[32]: 5. |
| confidence-channels-outside-ea | reproduced | H[34]: 10 and 5 further channels; all responsive channels, p = 0.001 in both windows. The 5 alone give p ≈ 0.016 against non-EA shuffles and ≈ 0.07 against all. |
| confidence-stronger-than-decision-time | reproduced | H[36]: 0.294 against 0.189, p = 0.0067. The same test before the decision fails (p = 0.15), against the supplement. |
| fig4-roi-evidence-accumulation | partially_reproduced | H[38], main filing: pSMA and insula yes, IFC no (corrected p = 0.71). All three hold under the code's filing. |
| table1-roi-no-evidence-accumulation | reproduced | H[40]: no corrected point after the stimulus in the three regions. Visual and parietal effects do appear aligned to movement. |
| fig4d-peak-latency-after-stimulus | reproduced | H[42]: 531 ms in both regions. |
| fig4d-peak-before-or-after-decision | reproduced | H[44]: pSMA -141 ms, insula +344 ms, both significant. |
| table1-roi-ea-postdecisional | partially_reproduced | H[46]: pSMA and insula yes. The IFC has none under either filing; its effect ends at -16 ms under the code's. |
| fig5-roi-confidence | reproduced | H[48]: all four regions, movement-aligned. |
| table1-roi-no-confidence | not_reproduced | H[50]: the visual cortex has 22 corrected points (smallest p = 0.005) under every channel set. This rests on 2 channels of one patient. |
| fig5-confidence-early-profile | reproduced | H[52]: mean peak -250 ms, last significant points at -188 and -125 ms. |
| fig5-confidence-late-profile | reproduced | H[54]: mean +133 ms fits reading (b), and effects last to 375 ms. The mean averages OFC -94 and insula +359 ms, so neither region peaks near 134 ms. |
| roi-both-markers-psma-insula | reproduced | H[56]: exactly pSMA and insula in every variant. |
| roi-effects-with-decision-time-interaction | reproduced | H[58]: confidence stays positive with p < 0.001 in all four regions; no interaction reaches p < 0.05. |
| roi-effects-with-mouse-velocity | not_reproduced | H[60], main filing: the IFC lacks the DT effect and the visual cortex shows confidence. The region lists are the same with and without velocity, so the substance holds. The code's filing gives partial. |
| figs7-sensory-evidence-covariate | not_reproduced | H[62], main filing: no DT effect in the IFC, which the criterion requires. Coherence acts in the insula only and there is no interaction. Everything holds under the code's filing. |
| results-without-exclusions | not_reproduced | H[64], main filing: the IFC fails in both (i) and (ii), as it does in the main analysis. Both hold under the code's filing. 40 of 41 channels are shared. |
| standardized-confidence-effects | reproduced | H[66], reading (a)(ii): 0.178 and 0.189. This is one of 8 combinations. |
| figs5-roi-accuracy | reproduced | H[68]: no error effect in the pSMA; OFC (31 points) and insula (8) are higher for correct. Three regions show an effect of accuracy, not four. |
| channels-outside-rois | partially_reproduced | H[70]: 724, 66, 30 and 3 are all in tolerance, and confidence p = 0.11. EA p = 0.001 with fixed slopes but 0.28 with null (a). |
| fig6c-roi-com | partially_reproduced | H[72]: pSMA, OFC and insula meet both conditions under (ii) in all 5 seeds. The text's list is matched in only 2 of 5, and not at the claim's seed. |
| com-ea-channels-no-effect | not_reproduced | H[74]: the insula has 4 to 6 corrected points in every seed (smallest p = 0.026 at the claim's seed). See problem 4. |
| no-signature-of-motion-direction | blocked (methods_underspecified) | See below. |
| no-common-code-ea-com | blocked (methods_underspecified) | See below. |

**Blocked claims.** The archive holds high gamma, `stim_dir`, `ch_mind` and `rt_chmind` for every patient, so data are not the obstacle. The README describes no such analysis. A keyword search of the linked code found no classifier or decoder. A direction or cross-decoding test could be run as exploration, but it would not be the paper's own test, so neither claim can be partly decided.

## B. Problems

1. **[affects a conclusion] Model trial set (claims file Method I; B[30]).** The claims file fits the model without CoM trials.
   - The authors' `step1_fitrt.m` fits every trial in their table, which includes 295 CoM trials, using the direction at movement onset. The claims file does not say so.
   - The notebook runs this as a variant, and it changes the result: 12 to 13 of 15 patients, readout 0.22 to 0.30 s, and five of five correlations, in all seeds.
   - It makes model-readout-auroc worse (p > 0.05 for observed data at the claim's seed).
2. **[affects a conclusion] Ambiguous criterion for ea-candidate-channels (H[18], H[70]).** It says "reproduced under one reading", then that (a) is better supported when the two disagree.
   - Read literally, the claim is reproduced through null (b).
   - Null (b) does not remove the built-in link of slope and DT, which the paper says its test rules out. I therefore gave partial.
   - The conclusion should state that the count is not above chance under null (a). The same applies to channels-outside-rois.
3. **[affects a conclusion] Seed dependence of the race model (B[30] to B[48]).** The claim's seed is atypical.
   - For sub-06 it gives a degenerate fit: bound 139.8, drift 0.002, and apparently the 12 of 1000 simulated trials kept. This raises the mean bound from 42.6 to 49.1.
   - Any verdict from that seed alone is fragile, so the spread over seeds should be stated.
4. **[affects a conclusion] CoM-like draws are pooled (`regions._com`, `com_region`).** The 50 draws are summed and treated as independent trials, as in the authors' code.
   - The Methods say the procedure was "repeated 50 times to test the robustness", which also allows one test per draw. That reading was not run, and the pooling is not stated as an assumption.
   - I estimate standard errors about 7% larger with single draws, which could remove the 4 to 6 insula points in H[74].
   - The variant with 10 or more CoM of any outcome gives 30 insula points, so my outcome probably stands.
5. **[affects a conclusion] IFC filing (claims file Method D; H[38], H[60], H[62], H[64]).** The code's filing gives exactly the paper's Table 1 counts (IFC 6, insula 11); the main filing gives 3 and 14. Four outcomes depend on this choice alone. The criteria make the Methods filing decisive, so I followed it.
6. **[affects a conclusion] Criterion of roi-effects-with-mouse-velocity.** The claim says the effects were unchanged, but the criterion compares with Table S2 rather than with the model without velocity. That turns an unchanged result into "not reproduced".
7. **[does not affect a conclusion] CoM patient set (H[72], H[74]).** The main set has 11 patients and the variant 15. The paper's 14 is obtained with more than 10 CoM trials of any outcome (B[26]), which was not run on high gamma.
8. **[does not affect a conclusion] Patients against controls (B[22]).** CoM trials are removed from patients but cannot be removed from controls, whose table has no CoM column. This is not stated. With CoM trials kept in patients I still find p ≥ 0.17.
9. **[does not affect a conclusion] confidence-channels-before-decision.** The statement places the 9 channels in three regions, but the criterion does not hold the other 5 against it. The conclusion should say the location is not reproduced.
10. **[does not affect a conclusion] First simulation in B[44].** `traces(cut=True)` sets the difference to 0 after the decision, so "back near zero at 500 ms" is true by construction. Only the peak time is a real test.
11. **[does not affect a conclusion] EA permutation (`regions._permute`).** Null (a) uses only trials with 2.5 s of signal, while the observed count uses trials with 2 s. This follows the code, but the number of trials lost is not printed.
12. **[does not affect a conclusion] Mixed-model check (H[11]).** The agreement with lme4 is stated but not shown.

**Checks that passed**
- `gamma_glmm` rejects a true null at 4.9% (1,500 simulations) and recovers a known effect with correct standard errors.
- `glm2` equals statsmodels. `ks_p` and `auroc` agree with scipy, closely and exactly respectively.
- `binom_glmm`, `epochs` and `align` behave correctly.
- All reported numbers derive from loaded data. I found no train/test leakage, because nothing is cross-validated.

## C. What I could not check

- **lme4 equivalence on the real designs.** A table of coefficients, standard errors and p from `glmer` beside `gamma_glmm` for a few region models would settle it.
- **com-ea-channels-no-effect per draw.** Needed: the share of the 50 draws in which each region has a corrected point.
- **CoM results with the paper's 14 patients.** Needed: H[72] and H[74] with more than 10 CoM trials.
- **Trials behind null (a).** Needed: trials per participant with 2.5 s of signal, and the observed count on those trials.
- **Cause of the seed spread.** Needed: the 24 starting-point likelihoods and the number of simulated trials kept, per patient and seed.
- **Main figures 4 to 6.** They are not among the materials, so readings taken from them rest on legends and text.
- **Preprocessing.** The raw signals are not in the archive, so the deposited high gamma is taken as given. The README says five non-overlapping bands, while the paper says seven half-overlapping ones.

## End of run

30 turns, 6 minutes, $3.04 at API prices, result: success.
