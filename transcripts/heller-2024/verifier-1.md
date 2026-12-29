# heller-2024 · verifier-1 · run 52465368932

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -name '.*' | head -100 | xargs ls -la; ls docs docs/archives
```

```
Exit code 2
-rw-r--r-- 1 runner runner       0 Dec 29 06:50 ./bunfig.toml
-rw-r--r-- 1 runner runner   49130 Dec 29 06:43 ./heller-2024.yaml
-rw-r--r-- 1 runner runner       0 Dec 29 06:50 ./package-lock.json
-rw-r--r-- 1 runner runner       0 Dec 29 06:50 ./package.json
-rw-r--r-- 1 runner runner   95829 Dec 29 06:50 ./paper/10.7554-elife.89936.txt
-rw-r--r-- 1 runner runner       0 Dec 29 06:50 ./pnpm-lock.yaml
-rw-r--r-- 1 runner runner  306514 Dec 29 06:43 ./reproduce_heller_2024.ipynb
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 06:32 ./scripts
-rw-r--r-- 1 runner runner   28913 Dec 29 06:43 ./tin.py
-rw-r--r-- 1 runner runner       0 Dec 29 06:50 ./yarn.lock
ls: cannot access 'docs': No such file or directory
ls: cannot access 'docs/archives': No such file or directory
```

**Agent calls Bash**

```bash
cat heller-2024.yaml
```

```
<persisted-output>
Output too large (48KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b21e6dbc-cc1a-499f-b33e-0592ec4cad23/tool-results/b2t0hp23m.txt

Preview (first 2KB):
# Claims for Heller, Hamersky & David (2024), "Task-specific invariant representation in auditory
# cortex" (eLife), doi:10.7554/elife.89936 (heller-2024), whose data are in DRYAD:z08kprrp4.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The version of record from PubMed Central (PMC11341091, JATS flattened, in
# paper/10.7554-elife.89936.txt): main text, Methods, and the legends of Figures 1 to 5 and of all
# their figure supplements, which are the paper's whole supplement. No PDF was supplied. The images
# of Figures 1 to 5, Figure 2-S2, 3-S1, 3-S2, 4-S1, 5-S1 and 5-S2 were viewed on eLife's image
# server (version 1 files) for the counts, directions and significance marks printed in the panels
# only. "Figure 3-S1" below means Figure 3, figure supplement 1, and so on.
#
# Code read. https://github.com/crheller/eLife2024_Task, commit
# 1e9dea8e63d63f4f5fd2d18d0455ce215aad7e9a (cache scripts for the analyses, one script per figure,
# helpers), and the package it uses for dimensionality reduction and d-prime,
# https://github.com/crheller/dDR (master branch, dDR/dDR.py and dDR/utils/decoding.py; the paper's
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat tin.py
```

```
"""Loading and measures for the tone-in-noise recordings of DRYAD:z08kprrp4 (version id 307094).

Heller, Hamersky & David (2024), eLife, doi:10.7554/elife.89936. The dataset is one zip of NEMS
recordings (one .tgz per site and bin rate), a site table, behavior summaries and cached results.
Files are read in place, into memory; nothing is written.

Where the choices come from. "Header X" is the shared method X at the top of claims/heller-2024.yaml,
which cites the Methods and the authors' code (https://github.com/crheller/eLife2024_Task, commit
1e9dea8e63d63f4f5fd2d18d0455ce215aad7e9a, and https://github.com/crheller/dDR, commit
5ba8ee78be76531f09f2d1bef8a1d895610823c7). No code of theirs is imported; it was read.

- Epochs become bins by rounding time x rate, and an epoch belongs to a state when every bin of it does,
  as the NEMS library does (nems/tools/signal.py, get_epoch_indices), which the paper's code uses.
- Response window 0.1 to 0.4 s of the epoch at 10 Hz; active = hit, correct reject, miss (D1, D2).
- z-scoring over all single-trial responses of the session used in the analysis (D3 reading a),
  or none (D3 reading b).
- dDR plane, d-prime, pairs, change, pupil correction: D4 to D8.
- Factor analysis: header F. scikit-learn's FactorAnalysis as in cache_FA.py, with the exact
  ("lapack") decomposition in place of the default randomized one, so that no seed enters (a standard
  choice; the two agree with the authors' cached fits where these are stable).
[... 618 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_heller_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out')
        if 'text' in o: print(''.join(o['text']))
        elif 'data' in o:
            print(''.join(o['data'].get('text/plain','')), list(o['data']))
        else: print(o.get('evalue'))
E
wc $TMPDIR/nb.txt; head -c 60000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (58.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b21e6dbc-cc1a-499f-b33e-0592ec4cad23/tool-results/b812912w2.txt

Preview (first 2KB):
  1601  17031 122023 /tmp/claude-1001/nb.txt

##### [0] markdown
# Task-specific sound coding in ferret auditory cortex (Heller et al. 2024)

Tests the findings of Heller, Hamersky and David (2024), "Task-specific invariant representation in auditory cortex", eLife, [doi:10.7554/elife.89936](https://doi.org/10.7554/elife.89936), on the dataset the authors deposited with it, [DRYAD:z08kprrp4](https://doi.org/10.5061/dryad.z08kprrp4), version id 307094.

- Version. 307094 is the only published version, and the paper cites none.
- Files. `elife2024.zip` (SHA-256 `f32c23fd56ee1dad4e2d2e475aa56baebc69a9da84041896d49778f42c02db47`) and `README.md` (`40b26780f334988cac898a58fd8c50c62412308f2c23eea00e3e0bf8874a10c9`), digests from Dryad's file list. They are read in place, into memory.
- Text. The claims file, `claims/heller-2024.yaml`, was written from the version of record in PubMed Central (PMC11341091), with the legends of all figure supplements. "D3", "S1" and similar labels refer to the shared methods at its top.
- Code read. The authors' analysis code, [eLife2024_Task](https://github.com/crheller/eLife2024_Task) at commit 1e9dea8, and [dDR](https://github.com/crheller/dDR) at commit 5ba8ee7, for method only. None of it is run.

Four ferrets detected tones in noise while neurons were recorded in primary (A1) and non-primary (dPEG) auditory cortex, in active and passive blocks. The files call dPEG "PEG".

| Claim | |
|---|---|
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "heller-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Heller, Hamersky & David (2024), "Task-specific invariant representation in auditory
2	# cortex" (eLife), doi:10.7554/elife.89936 (heller-2024), whose data are in DRYAD:z08kprrp4.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
4	# protocol as stated in docs/protocol.md (Reader).
5	#
6	# Text read. The version of record from PubMed Central (PMC11341091, JATS flattened, in
7	# paper/10.7554-elife.89936.txt): main text, Methods, and the legends of Figures 1 to 5 and of all
8	# their figure supplements, which are the paper's whole supplement. No PDF was supplied. The images
9	# of Figures 1 to 5, Figure 2-S2, 3-S1, 3-S2, 4-S1, 5-S1 and 5-S2 were viewed on eLife's image
10	# server (version 1 files) for the counts, directions and significance marks printed in the panels
11	# only. "Figure 3-S1" below means Figure 3, figure supplement 1, and so on.
12	#
13	# Code read. https://github.com/crheller/eLife2024_Task, commit
14	# 1e9dea8e63d63f4f5fd2d18d0455ce215aad7e9a (cache scripts for the analyses, one script per figure,
15	# helpers), and the package it uses for dimensionality reduction and d-prime,
16	# https://github.com/crheller/dDR (master branch, dDR/dDR.py and dDR/utils/decoding.py; the paper's
17	# environment file does not pin a commit). The repository holds no data and no printed outputs.
18	#
19	# The dataset, by its archive title and description only: spike-sorted data of all the
20	# electrophysiology experiments as spike counts at 10 Hz and 50 Hz, in the NEMS recording format,
[... 631 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l $TMPDIR/nb.txt; echo $TMPDIR
```

```
1601 /tmp/claude-1001/nb.txt
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "allow_large": true
}
```

```
1	
2	##### [0] markdown
3	# Task-specific sound coding in ferret auditory cortex (Heller et al. 2024)
4	
5	Tests the findings of Heller, Hamersky and David (2024), "Task-specific invariant representation in auditory cortex", eLife, [doi:10.7554/elife.89936](https://doi.org/10.7554/elife.89936), on the dataset the authors deposited with it, [DRYAD:z08kprrp4](https://doi.org/10.5061/dryad.z08kprrp4), version id 307094.
6	
7	- Version. 307094 is the only published version, and the paper cites none.
8	- Files. `elife2024.zip` (SHA-256 `f32c23fd56ee1dad4e2d2e475aa56baebc69a9da84041896d49778f42c02db47`) and `README.md` (`40b26780f334988cac898a58fd8c50c62412308f2c23eea00e3e0bf8874a10c9`), digests from Dryad's file list. They are read in place, into memory.
9	- Text. The claims file, `claims/heller-2024.yaml`, was written from the version of record in PubMed Central (PMC11341091), with the legends of all figure supplements. "D3", "S1" and similar labels refer to the shared methods at its top.
10	- Code read. The authors' analysis code, [eLife2024_Task](https://github.com/crheller/eLife2024_Task) at commit 1e9dea8, and [dDR](https://github.com/crheller/dDR) at commit 5ba8ee7, for method only. None of it is run.
11	
12	Four ferrets detected tones in noise while neurons were recorded in primary (A1) and non-primary (dPEG) auditory cortex, in active and passive blocks. The files call dPEG "PEG".
13	
14	| Claim | |
15	|---|---|
16	| `fig1b-psychometric-dependence` | Tested |
17	| `fig2bc-a1-discriminable-neurons` | Tested |
18	| `fig2s2-dpeg-discriminable-neurons` | Tested |
19	| `fig2d-a1-dprime-change` | Tested |
20	| `fig2e-dpeg-dprime-change` | Tested |
[... 1582 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; f=10.7554-elife.89936.txt; grep -n -i "^.\{0,120\}$" $f | head -120; grep -n -i -E "z-score|bootstrap|shuffl|leave-one|cross-valid|factor analysis|miss trials|minimum of|at least|licks|750|arousal control|isolat|percentile" $f | cut -c1-1800
```

```
<persisted-output>
Output too large (47.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b21e6dbc-cc1a-499f-b33e-0592ec4cad23/tool-results/bt7vzci91.txt

Preview (first 2KB):
1:DOI: 10.7554/elife.89936
2:Version: version of record
3:Source: PubMed Central (NCBI E-utilities) JATS XML (PMC11341091)
4:Stored: 2026-12-20
5:Extracted: JATS XML flattened
6:------------------------------------------------------------------------
7:Task-specific invariant representation in auditory cortex
8:
10:
11:## Introduction
12:
14:
16:
18:
20:
21:## Results
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for u in "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.z08kprrp4" "https://datadryad.org/api/v2/versions/307094/files" ; do curl -sS -m 60 "$u" | head -c 5000; echo; done
mkdir -p gh && cd gh && for p in cacheScripts/cache_popDecoding.py cacheScripts/cache_FA.py cacheScripts/cache_popChoiceDecoding.py cacheScripts/cache_singleNeuronDprime.py helpers/loaders.py helpers/decoding.py helpers/preprocessing.py helpers/fametrics.py figure_scripts/fig5/fig5b.py figure_scripts/fig5/fig5c-d_and_S2.py figure_scripts/fig4/S1.py; do curl -sSf -m 60 "https://raw.githubusercontent.com/crheller/eLife2024_Task/1e9dea8e63d63f4f5fd2d18d0455ce215aad7e9a/$p" -o $(echo $p|tr / _) || echo fail $p; done; ls -la
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 86,400p paper/10.7554-elife.89936.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "## Materials\|## Methods\|## Statistical\|## Data\|## Factor\|## Neural pop\|## Choice\|## Single neuron evoked" paper/*.txt; awk '/## Analysis of behavioral performance/{p=1} p' paper/*.txt | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/gh; cat helpers_loaders.py | head -c 21000
```

**Agent calls Bash**

```bash
cd $TMPDIR/gh; cat cacheScripts_cache_popChoiceDecoding.py | head -c 21000
```

```
import os
rdir = os.path.dirname(__file__)
import sys
sys.path.append(rdir)

from nems.tools import recording

from settings import RESULTS_DIR
import preprocessing as preproc
import tin_helpers as thelp
import numpy as np
import pandas as pd
import pickle
import logging

log = logging.getLogger(__name__)


db = pd.read_csv(os.path.join(RESULTS_DIR, "db.csv"), index_col=0)

[... 407 more lines not kept]
```

```
"""
Cache final choice decoding models for all recording sites.

Original analysis ran parallelized on David lab compute cluster.

Reproduced here running all analyses in series. Could take a little while.
"""

# STEP 1: Import modules and set up queue job
import os
rdir = os.path.dirname(os.path.dirname(__file__))
import sys
sys.path.append(rdir)

from settings import RESULTS_DIR
import helpers.loaders as loaders
import helpers.decoding as decoding
from settings import RESULTS_DIR
from helpers.path_helpers import local_results_file
import pandas as pd
[... 391 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gh; cat cacheScripts_cache_FA.py helpers_fametrics.py helpers_preprocessing.py figure_scripts_fig4_S1.py
```

```
"""
Cache FA model and metrics for all sites.

Inspired by Umakanthan 2021 neuron paper -- bridging neuronal correlations / dim reduction
Cache script --  
for each site, calculate:
    - % shared variance
    - loading similarity
    - dimensionality
    - also compute dimensionality / components of full space, including stimuli, using PCA (trial-averaged or raw data?)
        - think raw data is okay, but we'll do both. The point we want to make is that variability coflucates in a space with dim < total dim
"""
import os
rdir = os.path.dirname(os.path.dirname(__file__))
import sys
sys.path.append(rdir)

import helpers.fametrics as fhelp
from settings import RESULTS_DIR
import pandas as pd
[... 553 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gh; cat cacheScripts_cache_popDecoding.py figure_scripts_fig5_fig5b.py figure_scripts_fig5_fig5c-d_and_S2.py
```

```
"""
Cache final decoding models for all recording sites.

Original analysis ran parallelized on David lab compute cluster.

Reproduced here running all analyses in series. Could take a little while.
"""
import os
rdir = os.path.dirname(os.path.dirname(__file__))
import sys
sys.path.append(rdir)

from settings import RESULTS_DIR
import helpers.loaders as loaders
import helpers.decoding as decoding
from helpers.path_helpers import local_results_file
import pandas as pd
from itertools import combinations
import logging
log = logging.getLogger(__name__)
[... 501 more lines not kept]
```

**Agent**

The materials and the authors' code at the cited commit are read. Next I'm testing the helpers on synthetic data and checking the claims file's quotes against the paper.

**Agent calls Bash**

```bash
cd $TMPDIR/gh; B=https://raw.githubusercontent.com/crheller/eLife2024_Task/1e9dea8e63d63f4f5fd2d18d0455ce215aad7e9a; for p in helpers/tin_helpers.py figure_scripts/fig4/fig4a-b.py figure_scripts/fig3/S1.py figure_scripts/fig5/S1.py figure_scripts/fig1/fig1_and_S1.py; do curl -sSf -m 60 $B/$p -o $(echo $p|tr / _) || echo fail $p; done
cat figure_scripts_fig4_fig4a-b.py | head -120; grep -n "dim\|CAT\|wilcoxon" figure_scripts_fig5_S1.py | head -40; grep -n "FALSE\|HIT" figure_scripts_fig3_S1.py | head
cd 
grep -n -i -E "catch stimul|reminder|catch trial|correct reject|incorrect hit" paper/*.txt | sed -n '1,40p' | cut -c1-1500 | grep -i -E "Behavioral|trial" | head -12
python3 -I -c "import yaml" ; python3 -I -c "import numpy,scipy,sklearn,pandas,h5py;print(sklearn.__version__)"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/## (Behavioral|Tone-in-noise|Animal|Auditory|Acoustic|Surg|Stim|Task|Training)/{print NR": "$0}' paper/*.txt; sed -n 193,228p paper/*.txt | cut -c1-3500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v && v/bin/pip -q install numpy scipy pandas scikit-learn h5py 2>&1 | tail -2
cat > t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, tin
rng=np.random.default_rng(0)
# 1 loo_choice vs brute force
def brute(h,m,W):
    X=np.r_[h@W.T,m@W.T]; l=np.r_[np.zeros(len(h)),np.ones(len(m))]; ok=0
    for i in range(len(l)):
        k=np.arange(len(l))!=i; a=X[k&(l==0)]; b=X[k&(l==1)]
        w=np.linalg.solve((np.cov(a.T)+np.cov(b.T))/2,a.mean(0)-b.mean(0)); p=X[i]@w
        ok+=(abs(p-(a@w).mean())<abs(p-(b@w).mean()))==(l[i]==0)
    return ok/len(l)
d=[]
for _ in range(50):
    h=rng.poisson(1.,(int(rng.integers(5,30)),20)).astype(float); m=rng.poisson(1.2,(int(rng.integers(5,30)),20)).astype(float)
    W=tin.choice_plane(h,m,rng); d.append(abs(brute(h,m,W)-tin.loo_choice(h,m,W)))
print('loo max diff',max(d))
# null CP with no choice information, realistic Ns
for n in (10,30,60):
  v=[]
  for _ in range(200):
    h=rng.poisson(.5,(20,n)).astype(float); m=rng.poisson(.5,(12,n)).astype(float)
    v.append(tin.loo_choice(h,m,tin.choice_plane(h,m,rng)))
  print('null CP, no signal, neurons',n,np.mean(v).round(3))
# same but plane from independent trials
v=[]
for _ in range(200):
    f=lambda k:rng.poisson(.5,(k,30)).astype(float)
    v.append(tin.loo_choice(f(20),f(12),tin.choice_plane(f(20),f(12),rng)))
print('null CP, plane from other trials',np.mean(v).round(3))
# 2 FA with duplicate pair
def sim(n,N,dup):
    g=rng.standard_normal((n,1)); x=g*.45*np.ones(N)+rng.standard_normal((n,N))
    if dup: x[:,1]=x[:,0]+.1*rng.standard_normal(n)
    return x
for dup in (0,1):
    L=[];top=[];sv=[]
    for _ in range(20):
        f=tin.fit_fa(sim(60,25,dup),25); L.append(tin.loading_similarity(f['first'])); top.append((np.sort(f['first']**2)[-2:]).sum()); sv.append(f['sv'])
    print('dup',dup,'loading sim',np.mean(L).round(3),'weight^2 on top two',np.mean(top).round(3),'sv',np.mean(sv).round(3))
# 3 d-prime analytic, neuron null rate
x=rng.standard_normal((20000,5)); y=rng.standard_normal((20000,5))+np.array([1,0,0,0,0])
W=tin.plane(np.array([1.,0,0,0,0]),np.array([0,1.,0,0,0])); print('dprime (1)',tin.dprime(x,y,W)[0])
A=[rng.poisson(1,(k,2000)).astype(float) for k in (30,12,40,25)]
for dr in (False,True):
    t=tin.neuron_tests(*A,rng,draw=dr); print('null rates draw',dr,t.sig_active.mean(),t.sig_passive.mean(),(t.up|t.down).mean())
# different means/variance active vs passive, unequal N: false pos of change with no dprime difference
A=[rng.poisson(m,(k,2000)).astype(float) for k,m in ((12,3),(8,3),(60,1),(40,1))]
for dr in (False,True):
    t=tin.neuron_tests(*A,rng,draw=dr); print('no selectivity, small active N, draw',dr,t.up.mean(),t.down.mean())
# 4 snr order
s=['TAR_1000+InfdB+Noise','CAT_1000+-InfdB+Noise','TAR_1000+-5dB+Noise','TAR_1000+0dB+Noise']
print(sorted(s,key=lambda n:(tin.freq(n),tin.snr(n))))
E
v/bin/python -W ignore t.py
cat > q.py <<'E'
import yaml,re,glob
E
v/bin/pip -q install pyyaml; v/bin/python - <<'E'
import yaml,re,glob
W=''
t=re.sub(r'\s+',' ',open(glob.glob(W+'paper/*.txt')[0]).read()).replace('’',"'")
n=lambda s:re.sub(r'\s+','',s).replace('’',"'")
C=yaml.safe_load(open(W+'heller-2024.yaml'))['claims'];print(len(C))
for c in C:
    for p in (c.get('quote') or '').split('...'):
        if p.strip() and n(p) not in n(t): print(c['id'],'|',p.strip()[:150])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t2.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, tin
rng=np.random.default_rng(1)
for dup in (0,1):
    L=[];top=[]
    for _ in range(12):
        n,N=50,25; g=rng.standard_normal((n,1)); x=g*np.abs(rng.normal(.3,.2,N))+rng.standard_normal((n,N))
        if dup: x[:,1]=x[:,0]+.2*rng.standard_normal(n)
        f=tin.fit_fa(x,8); w=f['first']**2; L.append(tin.loading_similarity(f['first'])); top.append(w[:2].sum())
    print('dup',dup,'loading sim',np.round([np.mean(L),np.median(L)],3),'weight^2 on units 0,1: mean',np.mean(top).round(3))
E
time timeout 60 v/bin/python -W ignore t2.py
```

```
dup 0 loading sim [0.485 0.54 ] weight^2 on units 0,1: mean 0.081
dup 1 loading sim [0.444 0.496] weight^2 on units 0,1: mean 0.36

real	0m2.999s
user	0m3.148s
sys	0m0.172s
Shell cwd was reset to
```

**Agent**

## A. Outcomes

`docs/protocol.md` and `docs/archives/` were not in my materials, so I applied the claims file's criteria directly. For a positive claim with open readings, I count it as reproduced if it holds under a reading the claims file allows, and I say when it depends on that reading. Medians are over the notebook's five seeds. "z" is D3 reading (a), z-scored. "Raw" is D3 reading (b), spike counts.

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-psychometric-dependence | reproduced | Means over animals rise 0.146, 0.334, 0.594, 0.858. Inf dB is highest and above 0 in all four animals (cell 15). The -10 dB point rests on two animals; those two alone also rise at each step. |
| fig2bc-a1-discriminable-neurons | not_reproduced | Reading (a) gives 137–142 passive (limit 135.3) and 143–145 active (limit 127.6). Reading (b) fractions of about 0.30 and 0.31 are also out. Only the code variant fits (claim seed 127 and 119) (cell 19). |
| fig2s2-dpeg-discriminable-neurons | not_reproduced | Active is 142–153 under both readings (limit 127.6). Passive has a median of 114 (limit 113.3), just out. The code variant fits (cell 21). |
| fig2d-a1-dprime-change | not_reproduced | 52–54 of 481 against 40±4; reading (b) is 0.116 against 0.083. The code variant gives 37–41 (cell 23). |
| fig2e-dpeg-dprime-change | not_reproduced | 57–64 of 377 against 33±3.3. The code variant gives 29–36 (cell 25). |
| fig2de-bidirectional | reproduced | Both directions occur in both areas (cell 27). This is weak evidence: decreases (A1 11–17, dPEG 11–15) are close to the 12 and 9 expected by chance. |
| fig3bc-a1-general-enhancement | reproduced | All three categories hold under z (a), z (b) and raw (a). Under raw (b), D vs. D fails (p = 0.054–0.081) (cell 31). |
| fig3c-a1-not-selective | reproduced | z: T vs. C against T vs. T has median p = 0.61; against D vs. D, 0.14 (cell 33). With hit and correct reject trials only, the second becomes significant (p = 0.023). |
| fig3c-a1-distractor-smaller-than-target | reproduced, borderline | Direction is right throughout. Raw median p = 0.043; z median p = 0.060 (cell 35). Significance changes with the subsampling seed. |
| fig3e-dpeg-target-catch-enhanced | reproduced | Holds for both D3 readings, both criteria and all seeds (cell 37). |
| fig3f-dpeg-selective-enhancement | reproduced, raw only | Raw: both comparisons have median p = 0.016. z: only D vs. D holds (0.034); T vs. T is 0.077, which alone would be partial (cell 39). |
| fig3s2-dpeg-selective-without-pupil-correction | reproduced, raw only | Raw median p = 0.009 and 0.012. Under z neither holds (0.064 and 0.23) (cell 41). |
| fig3s2-a1-not-selective-without-pupil-correction | reproduced | All z tests have p ≥ 0.14 across seeds (cell 43). |
| fig3s2-larger-gain-without-pupil-correction | reproduced | Every category is larger without correction, in both areas, for all seeds and scalings (cell 45). |
| fig3s1a-pupil-larger-active | reproduced | 0.584 against 0.461, p = 5e-8; the 4 s reading agrees (cell 50). |
| fig3s1b-baseline-pupil-outcome | reproduced | Miss 0.543 < hit 0.581 < false alarm 0.603, p = 2.8e-5 and 2.1e-6. Hit against correct reject p = 0.39 (cell 52). |
| fig3s1c-evoked-pupil-outcome | reproduced | Hit 0.074 exceeds miss 0.036 and false alarm 0.046, p = 5.6e-5 and 9.9e-6. Hit against correct reject p = 0.35 (cell 54). |
| fig4-dpeg-behavior-correlation | reproduced | r = 0.45 (z) and 0.48 (raw), above the null for all seeds (cell 58). It fails with pupil correction and raw counts. n = 40, not 44. |
| fig4-a1-no-behavior-correlation | reproduced | z: r = 0.11–0.24, never above the 97.5th percentile (cell 60). The recomputed-behavior variant contradicts this (r = 0.46), but see B3. |
| fig4s1-choice-above-chance | reproduced by the criterion only | Every window is above 0.5 in both areas (cell 65). The 0.5 chance level is wrong for this estimator; see B1. |
| fig4s1-choice-early-late-same | reproduced | Median p = 0.088 (A1) and 0.58 (dPEG) (cell 67). A1 is fragile: late is higher by 0.047, and one seed gives p = 0.047. |
| fig5s1a-loading-similarity | partially_reproduced | dPEG p = 0.009. A1 has the right direction but p = 0.099. A1 is significant only with targets included (cell 71). |
| fig5s1bc-dimensionality-shared-variance-unchanged | reproduced | The four main p-values are 0.25, 1.0, 0.67 and 0.68 (cell 73). The dimensionality test has little power: 242 of 270 models have one factor. |
| fig5b-a1-alignment-increases | not_reproduced | Reading (a) p = 0.196; reading (b) p = 0.11–0.20 (cell 76). |
| fig5b-dpeg-alignment-unchanged | reproduced, very marginal | p = 0.052, with alignment falling from 0.376 to 0.226; over pairs p = 0.002 (cell 78). Passive alignment is not lower than in A1 (0.333), so "low" is not supported. |
| fig5cd-dpeg-gain-sufficient | partially_reproduced | Raw: condition 1 holds in all seeds, condition 2 in two of five. z: neither holds in four of five seeds (cell 82). The code variant S1 reproduces it. |
| fig5d-only-null-model-worse | not_reproduced | Under the Methods' models the outcome is "fails" in both areas, both scalings and all seeds, because gain only also differs from shared variance (cell 84). S1 mostly holds, except in dPEG raw. |
| fig5s2-a1-covariability-improves-prediction | reproduced | r rises at each step and all three models differ, in both scalings and all seeds (cell 86). |
| fig5s2-dpeg-covariability-no-improvement | not_reproduced | Independent variance differs from shared variance in every main run (z r = 0.54 against 0.94) (cell 88). S1 gives the paper's result under z. |
| fig5s2a-a1-mean-gain-without-covariability | reproduced | Shared minus independent is +0.009 (z), p = 0.10–0.35 (cell 90). |
| choice-gain-sufficient | blocked (methods_underspecified) | The readings disagree in both areas: (a) fails (p ≤ 0.001), (b) holds in all seeds (cell 93). The paper gives no measure to choose between them. |

**Totals:** 21 reproduced, 2 partially_reproduced, 7 not_reproduced, 1 blocked (31 claims).

**Blocked claim and the archive.** Dryad version 307094 lists two files, `elife2024.zip` and `README.md`, and the digests match cell 0. Hit and miss trials are present, so this is not a data gap. The claim can be computed, and cell 93 does so.

## B. Problems

1. **[affects a conclusion]** `choice_plane` / `choice_probability`, cell 65: leakage between training and test data.
   - The dDR plane is found from all trials, including the held-out one. This follows the authors' script, but it makes 0.5 the wrong chance level.
   - On Poisson noise with no choice signal (20 hits, 12 misses), I got a mean choice probability of 0.65, 0.77 and 0.84 for 10, 30 and 60 neurons. With the plane taken from other trials I got 0.50.
   - The notebook's own shuffle before the plane is found gives 0.705 against 0.736 in A1 (p = 0.005) and 0.709 against 0.728 in dPEG (p = 0.083).
   - "Well above chance" is therefore not shown, and dPEG is not significant for the claim seed. The script-style shuffle (0.50) hides this. Any "reproduced" must carry this caveat.

2. **[affects a conclusion]** Cells 69–90: duplicate units are not removed from the factor analysis.
   - Cell 6 finds nine duplicate pairs (five A1, four dPEG). They are dropped as a variant only for single neurons and decoding.
   - A near-identical pair can capture the first factor. In my synthetic one-factor data, one pair raised the squared weight on those two units from 0.08 to 0.36.
   - Loading similarity, alignment and the simulations all use these fits. The A1 loading result (p = 0.099) and the dPEG alignment result (p = 0.052) are close enough to change.

3. **[does not affect a conclusion]** `load_site`, used by `behavior_from_trials`: catch trials can be mislabeled.
   - The Methods say every catch trial ends with a pure-tone reminder target. `tars` is sorted with the catch first, so a later `TAR_…InfdB` epoch overwrites the catch label. The authors' loader keeps the catch.
   - If the reminders are in the epoch table, the recomputed false alarm rates are wrong. The recomputed-behavior variants in cells 58 and 60, including the A1 r = 0.46, should not be used as evidence until this is fixed.
   - The main results use deposited d-prime and are not touched.

4. **[does not affect a conclusion]** Cells 19 and 21: the variant using the Methods' z-scored d-prime reports only medians and a correlation, not counts of significant neurons. All four Figure 2 counts miss their tolerance, so the paper's stated definition should have been counted too.

5. **[does not affect a conclusion]** Cells 19–25: the count mismatch comes from Methods against code, not from the data. `neuron_tests` matches the deposited d-primes to 3e-15, and the deposited table gives 128/119/37 (A1) and 103/116/31 (dPEG). The conclusion should say so.

6. **[does not affect a conclusion]** Cell 0 against cell 93: the claim is labeled "Blocked" but is fully run under both readings. Reading (a) is also uninformative. The simulated values use 2000 draws per class, and even the shared variance model exceeds the recorded value by 0.08–0.10.

7. **[does not affect a conclusion]** `alignment`, cells 76 and 78: the exact `fig5b.py` combination is never run. That is the active axis for both states, projected on the plane, with catch uncorrected, the first listed factor and pairs as samples. The paper's p < 0.001 is therefore not traced.

8. **[does not affect a conclusion]** Seeds: the claims file says the median over seeds is used, but most cells lead with the claim seed. The two differ for fig3c-a1-distractor-smaller-than-target under z (0.054 against 0.060) and for fig2s2 passive (113 in, 114 out).

9. **[does not affect a conclusion]** Sample sizes: 36 pupil sites against 39, and 40 dPEG pairs against 44. The first is printed in cell 10. The second is never discussed, though the authors' cached decoding also gives 40.

10. **[does not affect a conclusion]** Claims file: I found no misreading that changes an outcome, and all quotes match the paper. Two omissions matter: the reminder target after each catch (B3), and that shuffling after the plane is found does not correct for the leakage (B1).

**Checks that passed:**
- `loo_choice` equals a brute-force version exactly.
- `dprime` recovers a known value (1.01 for 1).
- The Methods null gives false positive rates of about 5–7% on matched data.
- Recomputed decoding correlates at 0.995 or more with the cached results.

## C. What I could not check

- **Raw data:** I did not open it, as instructed. Loading, epoch alignment and the 0.75 s pupil shift rest on the printed checks.
- **Protocol rules:** I could not see how the protocol combines conflicting readings. This matters most for fig3f, fig3s2-dpeg, fig3c-a1-distractor-smaller-than-target and fig5cd.
- **Duplicates in the factor analysis:** cells 71–90 rerun without the duplicate units would settle B2.
- **Reminder targets:** the number of trials holding both a catch and a target epoch, by outcome, with `n_target` and `n_catch` per site, would settle B3.
- **Choice above true chance:** choice probability with the plane refitted without the held-out trial would settle B1.
- **Trial start:** a printout confirming that the first distractor begins at the start of each trial would verify the "early" windows.
- **Figure 2 variant:** counts of significant neurons under the z-scored d-prime.
- **Figure 5B:** the p-value from the exact `fig5b.py` combination.

## End of run

20 turns, 3 minutes, $2.00 at API prices, result: success.
