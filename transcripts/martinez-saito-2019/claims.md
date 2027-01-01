# martinez-saito-2019 · claims · run 52937795642

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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
grep -n '^#' docs/protocol.md; ls -la paper; ls claims | wc -l; wc paper/*.txt; wc -l tools/claims_check.py; head -60 tools/claims_check.py; awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 26000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 53000 paper/*.txt | tail -c +26001
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +53001 paper/*.txt | head -c 20000; which pdftotext; cat schemas/claims.schema.json; ls papers/datasets | grep -i mart; cat papers/datasets/martinez*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0076230-a5fe-4832-880f-8ba9adae910b/tool-results/bmo3gxsyb.txt; tail -c +1500 $f | head -c 21500
```

```
m. The fitting process was informed by plausible assumptions about the players strategies, such as initializing prior bid values (see section “Computational algorithms of adaptive learning” for details). We selected the best algorithm based on BIC scores. Then, we derived time series of expected values (PBV) and prediction error (DS, pseudo‐RPE) signals from each of the learning algorithms by making each of the artificial bidding agents to enact human subjects behaviour. This entailed pitting the artificial bidders against the same sequences of stimuli that the human subjects played against, and in each trial computing the proxy variables (PBV, pseudo‐RPE, DS) furnished by their underlying learning algorithm, conditioned on the fact that they selected the same bids as the human subject they were enacting.

We standardized all algorithm proxy variables as z‐scores across subjects before entering them as parametric regressors in the design matrix. In the group‐level analysis, we used this analysis to link between‐subject differences to activations (Haruno et al., 2004 ).

Finally, a neural model comparison routine based on a SPM Bayesian model selection module was performed on anatomical ROIs encompassing striatum and inferior posterior parietal cortex. To assess the goodness of fit of both DL and RL algorithms to neural activity, we defined GLMs in OUTCOME, including either DS or RPE parametric modulators, respectively, and then estimated them using Bayesian statistics, which provided a measure of the evidence of the model for each subject. Log evidence was then fed to a BMS random effect analysis (Palminteri et al., 2015 ; Stephan, Penny, Daunizeau, Moran, & Friston, 2009 ), which computed the exceedance probability of each GLM within the anatomical mask.

## RESULTS

## Behaviour across market types indicates heuristic (DL) learning of valuation

Overall, subjects successfully performed the double auction task under all types of social competition (72.47% of succes
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0076230-a5fe-4832-880f-8ba9adae910b/tool-results/bmo3gxsyb.txt; tail -c +23000 $f; grep -niE 'github|osf|code|suppl|openneuro|availab|figshare|zenodo' paper/*.txt | cut -c1-400
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1111-ejn.14492.supp-EJN-50-3327-s001.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement is the peer-review file. Next I'll read the rest of the paper and clone the linked code, listing its file names before opening anything so I don't open data files.

**Agent calls Bash**

```bash
sed -n '1040,1062p;1127,1186p' paper/*.txt; sed -n '940,1040p' paper/*.txt | grep -v '^$' | paste -sd'|'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone https://github.com/mmartinezsaito/action-in-auctions aia 2>&1 | tail -3; cd aia && git log --format='%H %ad %s' | head; git ls-files | head -150; git ls-files | xargs -d '\n' wc -c | tail -80
```

```
Cloning into 'aia'...
6c4b22a92cc8f12b5aa38f1616baec51158fde63 Sun Oct 18 05:57:07 2020 +0300 adding missing files
4c681f5992f7032fc2e9c016055201e242996412 Sun Oct 18 05:52:57 2020 +0300 adding missing files
097412c146b90db3b22e076531422b17be0af6be Sun Oct 18 05:32:51 2020 +0300 adding missing files
24fb132fe037fc735200242abb786817c4cfaf3f Tue Apr 23 22:08:00 2019 +0300 renaming
dee7cd6444c93e9b6c64c0254e214eabff3d9f2c Tue Apr 23 22:00:23 2019 +0300 Update README.md
081203f959afb8e559fbd0f8cb5700fc88cf0854 Sun Apr 21 20:30:35 2019 +0300 Update README.md
42b1a25236dc0e0f9a54818fafabd503755b310e Sat Apr 20 23:15:22 2019 +0300 README update
d1bd50d2271c9f0bb6fabd1a9363895df9845496 Sat Apr 20 23:10:44 2019 +0300 README update
64d010a680697a74f8dfa349d04963af01b84e58 Sat Apr 20 23:05:28 2019 +0300 main commit
0320d9c5680cfbd7cc1fc30474f41a8391973ea1 Thu Jan 24 15:05:32 2019 +0800 Merge pull request #1 from mmartinezsaito/add-license-1
.gitignore
LICENSE
README.md
data/PrerecordedData.csv
data/data.csv
fitdat/behvars_dr_avf1.csv
fitdat/behvars_dr_avf3.csv
fitdat/behvars_dr_avf4.csv
fitdat/behvars_drlepkurnudger6.csv
[... 87 more lines not kept]
```

**Agent**

The repository holds behavioural data (`data/`, `fitdat/`), so I'll leave those closed and read only the source and README.

**Agent calls Bash**

```bash
cd $TMPDIR/code/aia; cat README.md; cat src/main.py src/optimization.py src/utils.py
```

```
## action-in-auctions
Python code and behavioral data for the article "Action in auctions: neural and computational mechanisms of bidding behaviour".


### Contents index
- /src
 Python 3.6.7 source code (src/) for: 
  * Model fits
  * Artificial bidder agents simulations
  * Simulation plots
  * BIC and corrected AIC calculation 
  * A few examples can be found in src/main.py

- /fitdat 
 Analysis results for
  * Numerical MLE optimization fits
  * Simulation results for DL-type and RL-type agents

- /data
  * data.csv: raw data
[... 590 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aia; cat src/bidding_models.py; cat src/fits_results_actioninauctions.py
```

```
<persisted-output>
Output too large (29.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0076230-a5fe-4832-880f-8ba9adae910b/tool-results/btacackqo.txt

Preview (first 2KB):
from .utils import *
from .main import *



###############################
###  Some benchmark models  ###
###############################

# Null model
def null_agent():
    return 1.0 / len(B)
   
# Game theoretic Nash equilibrium double auction solution  
"""Policy: choose always 9.9 in BC, choose anything in the other conditions"""
def gt_NE_agent(m):
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aia; cat src/likelihood_functions.py
```

```
<persisted-output>
Output too large (29.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0076230-a5fe-4832-880f-8ba9adae910b/tool-results/toolu_01DvuJFGvsTQaqqvFHCZQYHz.txt

Preview (first 2KB):
from .main import *


# Explicit computation of L, yoked parameters
class llhf_ffx_explicit:  # numerical log-likelihood  function
    def __init__(self, mms_a, mms_b):
        if not mms_a:
            mms_a = 0, 1, 10**-2
        if not mms_b:
            mms_b = 10**-2, 1, 10**-2
        self.mms_a = mms_a
        self.mms_b = mms_b
        self.dom_a = sp.arange(*mms_a)
        self.dom_b = sp.arange(*mms_b)
        self.f = sp.zeros((len(self.dom_a), len(self.dom_b)))
         # self.f = {(a, b): 0 for a, b in zip(self.dom_a, self.dom_b)}
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aia; cat src/simulation_plots.py
```

```
<persisted-output>
Output too large (29.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0076230-a5fe-4832-880f-8ba9adae910b/tool-results/bga60ters.txt

Preview (first 2KB):
from .main import *
from .utils import sample_bd



## functions for plotting simulation results 
# this serves as a posterior predictive check 


def play_avf(params):
    initQ = {}
    if len(params[2]) == 5:
        a = {m:params[2][0] for m in markets}
        b = {m:params[2][1] for m in markets}
        bda, bdb, bdc = params[2][2:5]
        initQ = {m: beta_distB(bda, bdb, bdc, isab = False) for m in markets}
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aia; sed -n '75,420p' src/bidding_models.py | grep -v '^\s*$'
```

```
A[bi] += r - r_m 
    return p, A
# Model-based RL: rule understanding: acceptance if, seller reserve price > bid
# Simple delta rule batch asymmetrical updating
def dr_unilatupd_agent(a, b, Q, bi, r):
    p = boltzmann_dist(b, Q, bi) 
    if r == 0: # rejected
        for j in range(len(Q)):
            if j <= bi: 
                Q[j] += a * (0 - Q[j]) # r=0 always
            else:
                pass
    else:  # accepted
        for j in range(len(Q)):
            if j >= bi: 
                Q[j] += a * (initQ_CH0[j] - Q[j]) 
            else:
                pass
    return p, Q
def pu_unilatupd_agent(b, Q, bi, r):
[... 304 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aia; cat src/fits_results_actioninauctions.py; cat src/estimate_param_variance.py | head -60
```

```
from .main import ns, sp, D, B, D2
from .utils import confint_fisherinfo, bic, caic


# List of fitted models:
# model name, log-likelihood, parameters list

a = 0.285; b = 1.001 # dr naive init0(1,1,0); L = -1935.242998 
a = 0.444; b = 0.965 # dr unilatup init0(1,1,0); L = -1965.695041
a = 0.477; b = 1.003 # dr unilatup init5(1,1,5); L = -2044.705100  

fp = list()
fp.append(['11111_ffx_dr_naive_avf_11',    -4839.56, [0.025, 5.381, 5.396,  1.252,  1], [], []]) # su, minInbound, L-BFGS-B  
fp.append(['11111_ffx_dr_unilatupd_11',    -4864.24, [0.344, 1.143, 5.228,  2.026,  2.390], [], []]) # su, minInbound
fp.append(['1111_ffx_pu_naive_avf_11',     -5565.28, [       0.081, 5.472,  8.836,  5.042], [], []]) # su 
fp.append(['1111_ffx_pu_unilatupd_11',     -5638.25, [       0.089, 9.777, 12.120,  4.999], [], []]) # su
fp.append(['1111_ffx_naive_3p_nudger',     -3094.51, [       0.121, 0.009,  9.450,  6.443], [], []]) # su
fp.append(['1111_ffx_naive_gausnudger',    -2128.26, [       0.228, 0.075,  1.018,  1.134], [], []]) # su
fp.append(['111_ffx_kalman_nudger',        -2049.24, [       2.556, 6.900,  5.844,       ], [], []])
fp.append(['null',                         -6325.64, [                                   ], [], []])
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aia; grep -n '^def \|^class ' src/likelihood_functions.py; awk '/def nll_ffx_dr_nudger/{p=1} p' src/likelihood_functions.py | head -190; awk '/def nll_ffx_dr_avf/{p=1} p' src/likelihood_functions.py | head -95
```

```
6:class llhf_ffx_explicit:  # numerical log-likelihood  function
23:def mle_ffx_yoked_explicit():
78:def mle_ffx_yoked_explicit_nudging(initq = 5):
131:def nll_ffx_dr_avf(params, D = D2):
276:def nll_ffx_dr_naive_avf_jac(params, D = D): # deprecated: too complex 
341:def nll_ffx_pu_avf(params, D = D):
393:def nll_null():
397:def nll_ffx_dr_nudger(params, D = D2):  # pana.nll_ffx_dr_nudger(pana.fp[38][2])
557:def nll_ffx_kde(params, D = D):  
662:def ls_ffx_dr_max(params):
690:def emnll():
694:def nll_ffx_kalman_nudger(params):
738:def bayesian_estimator_ffx(i):
def nll_ffx_dr_nudger(params, D = D2):  # pana.nll_ffx_dr_nudger(pana.fp[38][2])
    if len(params) == 2:
        fn = 'behvars_drnudger1.csv'
        a, sig = params
        mu0 = copy.deepcopy(initbid)
        q = dict((m, mu0[m]) for m in markets)
    elif len(params) == 3:
[... 279 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aia; grep -n '^def ' src/simulation_plots.py; awk '/def play_dr_nudger/{p=1} p' src/simulation_plots.py | head -220; grep -n 'comply\|complian\|MDI\|mdi\|pearson\|corr' src/*.py | head -30; head -1 data/data.csv
```

```
10:def play_avf(params):
207:def play_dr_nudger(params):
548:def play_kalman_nudger(params):
def play_dr_nudger(params):
    if len(params[2]) == 3 and params[0]=='111_ffx_naive_gausnudger1':
        a, sig, mu0 = params[2]
        q = dict((m, mu0) for m in markets)
    if len(params[2]) == 3 and params[0]=='111_ffx_dr_lepkurnudger2':
        a = {m: params[2][0] for m in markets}
        siga = {m: params[2][1] for m in markets}
        sigr = {m: params[2][2] for m in markets}
        mu0 = copy.deepcopy(initbid)
        q = dict((m, mu0[m]) for m in markets)
    elif len(params[2]) == 5 and params[0]=='131_ffx_dr_gausnudger1':
        a = {m: params[2][0] for m in markets}
        sig = {m: params[2][1] for m in markets}
        mu0 = {i[1]: params[2][2:5][i[0]] for i in enumerate(markets)}
        q = dict((m, mu0[m]) for m in markets)
    elif len(params[2]) == 5 and params[0]=='11111_ffx_dr_lepkurnudger4':
        a = {m: params[2][0] for m in markets}
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aia; sed -n '415,640p' src/bidding_models.py | grep -v '^\s*$'; cd - >/dev/null; grep -n 'To localize potential\|^## ' paper/*.txt; grep -n -A6 'To localize potential' paper/*.txt | cut -c1-2500; grep -n -A60 'REJECTED bid increase' paper/*.txt | grep -v -- '-$' | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '60,112p' tools/claims_check.py; ls -t claims/*.yaml | head -400 | xargs grep -l 'SPM12' | head -5; grep -l 'ds00' papers/datasets/*.yaml | head -20
```

```
return False


def printed_forms(v: float) -> set[str]:
    """Ways a paper prints a number: 0.002, .002, 2 × 10-5, 2e-5, 0.00002, 10-10."""
    out = {f"{v:g}", f"{v:g}".lstrip("0") if abs(v) < 1 else f"{v:g}"}
    if 0 < abs(v) < 1:
        m, e = f"{v:.3e}".split("e")
        m, e = f"{float(m):g}", str(int(e))
        out |= {f"{m}×10{e}", f"{m} × 10{e}", f"{m} x 10{e}", f"{m}x10{e}", f"{m}e{e}"}
        if m == "1":
            out.add(f"10{e}")
    if 0 < abs(v) < 0.001:
        plain = f"{v:.12f}".rstrip("0")
        out |= {plain, plain.lstrip("0")}
    return {f.lower() for f in out}


def check(claims_path: Path, paper_paths: list[Path]) -> int:
    doc = yaml.safe_load(claims_path.read_text())
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l 'peak' claims/*.yaml | xargs grep -l 'openneuro\|SPM12' | head; grep -n -i 'mm of\|within .* mm' claims/*.yaml | head -30; grep -n -A25 'criterion' claims/schneider-2019.yaml | head -90
```

```
claims/aminoff-2015.yaml
claims/capurro-2026.yaml
claims/decramer-2019.yaml
claims/dimakopoulos-2022.yaml
claims/freedberg-2020.yaml
claims/gaston-2023.yaml
claims/hammer-2015.yaml
claims/hassall-2022.yaml
claims/holtze-2022.yaml
claims/jackson-2019.yaml
claims/alagapan-2016.yaml:649:    frequency was raised within 20 mm of the stimulation electrodes and unchanged further away.
claims/anderson-2025.yaml:164:    power. Reproduced when both values are within tolerance under one reading. The 21 mm is not tested
claims/armstrong-2026.yaml:27:# the snout within 0.2 s to 2 mm and stays for 1.8 s before retracting. OL_L (left turn) trials
claims/azcorra-2023.yaml:706:  criterion: Recordings of the locomotion selection within 0.5 mm (in the coronal plane) of
claims/balakrishnan-2025.yaml:61:# EDGE. Bouts starting within 4 mm of the chamber sides are dropped (Methods). Chamber limits are the
claims/bech-2026.yaml:860:    run). For pixels, the earliest crossing among the pixels within each ROI's 1 mm circle, after
claims/beest-2019.yaml:118:    0.5 mm of V1's lateral border, and the region includes pixels of LM, AL or RL. The
claims/beinlich-2024.yaml:446:    Within a single frame recorded at 1 Hz 8.12 ± 0.04 hypoxic pockets were observed per mm 2
claims/bierlich-2024.yaml:67:#      (b) a local maximum of a significant cluster lies within 8 mm (4 voxels on the 2 mm grid)
claims/bierlich-2024.yaml:612:  - Open. Detail C (matching clusters by peak inside a cluster or a maximum within 8 mm) and the tfce-cluster-leakage partial rule (largest cluster over five times the largest cluster-mass cluster) are this file's operational choices; the paper gives no rule.
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
from scipy import stats as s, special
import numpy as np
print('F',s.f.sf(18.93,2,137))
for t,d in((4.44,588),(14.264,587),(2.01,588)):print(t,2*s.t.sf(t,d),s.t.sf(t,d))
for r in(.524,.466):print(r,r*np.sqrt(27/(1-r*r)),r*np.sqrt(25/(1-r*r)))
print(4.959574*47,5.131915*47,6.554348*46,6.554348*47)
print((869+702+472)/(940+940+939),1586/2115,1586/2015,453/594,1133/1421)
for L,k in((28.04,5),(31.79,2),(35.9,4),(96.19,2),(101.13,2),(100.65,2)):print(2*L+k*np.log10(60))
for L,k in((990.245/29,5),(1137.209/29,2),(1341.618/29,4),(2957.472/29,2),(3012.662/29,2),(2999.914/29,2)):print(L,2*L+k/27*np.log10(60),2*L+k/29*np.log10(60))
print(s.f.sf(11.08,1,26),s.f.sf(11.08,1,104),s.f.sf(11.08,1,112), s.t.isf(.001,26))
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'scipy'
```

**Agent calls Bash**

```bash
python - <<'E'
from math import *
def tp(t,d,n=200000):
    c=exp(lgamma((d+1)/2)-lgamma(d/2))/sqrt(d*pi);h=60/n
    f=lambda x:c*(1+x*x/d)**(-(d+1)/2)
    return h*(f(t)/2+sum(f(t+i*h) for i in range(1,n)))
for t,d in((4.44,588),(14.264,587),(2.01,588)):print(t,'two',2*tp(t,d),'one',tp(t,d))
print('F2,137',(1+2*18.93/137)**(-137/2))
for r in(.524,.466):print(r,r*sqrt(27/(1-r*r)),r*sqrt(25/(1-r*r)))
print('first bids x47/46',4.959574*47,5.131915*47,6.554348*46)
print((869+702+472)/(940+940+939),1586/2115,1586/2015,453/594,1133/1421,453+1133,594+1421)
l=log10(60)
for L,k in((28.04,5),(31.79,2),(35.9,4),(96.19,2),(101.13,2),(100.65,2)):print('rfx',2*L+k*l,2*L+k*log(60))
for L,k in((990.245,5),(1137.209,2),(1341.618,4),(2957.472,2),(3012.662,2),(2999.914,2)):print('ffx',L/29,L/27,2*L/29+k/27*l,2*L/29+k/29*l)
print('F1',[2*tp(sqrt(11.08),d) for d in(26,28,78,104)])
print('lnnull',60*log10(101))
E
```

```
4.44 two 1.0746553128004879e-05 one 5.3732765640024394e-06
14.264 two 7.538635077120272e-40 one 3.769317538560136e-40
2.01 two 0.04488744547174695 one 0.022443722735873476
F2,137 5.508855460199018e-08
0.524 3.196812827544109 3.0761345775524
0.466 2.7367188598535095 2.633408950721249
first bids x47/46 233.099978 241.200005 301.500008
0.7247250798155375 0.7498817966903073 0.7870967741935484 0.7626262626262627 0.7973258268824771 1586 2015
rfx 64.97075625191822 76.5517228111105
rfx 67.13630250076729 71.7686891244442
rfx 78.91260500153457 88.1773782488884
rfx 195.93630250076728 200.5686891244442
rfx 205.81630250076728 210.4486891244442
rfx 204.8563025007673 209.48868912444422
ffx 34.14637931034483 36.67574074074074 68.62204588927922 68.59933642247994
ffx 39.214103448275864 42.11885185185185 78.55992180398755 78.55083801726784
ffx 46.26268965517241 49.68955555555555 92.78880912521647 92.77064155177705
ffx 101.98179310344828 109.536 204.0953011143324 204.08621732761267
ffx 103.88489655172413 111.58007407407406 207.90150801088407 207.89242422416436
ffx 103.44531034482759 111.10792592592594 207.022335597091 207.0132518103713
[... 2 more lines not kept]
```

**Agent**

The full text and code cover what the claims need. The arithmetic checks also show some sample-size facts worth recording, so I'm writing the file now.

**Agent calls Bash**

```bash
cat > claims/martinez-saito-2019.yaml <<'EOF'
# Claims for Martinez-Saito, Konovalov, Piradov, Shestakova, Gutkin & Klucharev (2019), "Action in
# auctions: neural and computational mechanisms of bidding behaviour", Eur J Neurosci 50, 3327.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md. The dataset's data and files were not looked at.
#
# TEXT READ. The version of record as served by PubMed Central (PMC6899836, JATS flattened to
# text): main text, Methods, Tables 1 to 4, figure legends. The one supplementary file supplied
# (EJN-50-3327-s001.pdf) is the peer-review file (reviews and authors' response), read in full and
# cited below as "authors' response". The PMC page lists four supporting files; the other three were
# not supplied. The response names one of them, fig4c_supp.tif (a scatterplot), and no result below
# rests on it. No PDF of the article was supplied, so the figures were read from their legends only.
#
# CODE READ. github.com/mmartinezsaito/action-in-auctions, commit 6c4b22a92cc8f12b5aa38f1616baec51158fde63
# (18 Oct 2020): README.md and src/*.py. It holds the learning models, their fitting and simulation
# and the fitted values typed into src/fits_results_actioninauctions.py. It holds no fMRI code, no
# script for the behavioural statistics (ANOVA, mixed models, correlations) and no definition of the
# DL-compliance score. Its behavioural tables (data/, fitdat/) were not read, except that the column
# header line of data/data.csv was displayed; no criterion uses it.
#
# DATA THE PAPER USED. 29 subjects scanned, 2 dropped for head motion, 27 kept (9 male, 2
# left-handed). Each played 72 trials as buyer, 24 per market type, in 24 blocks of 3 markets in a
# fixed order per subject. SC is seller competition (2 sellers, 1 buyer), NC is no competition (1 and
# 1), BC is buyer competition (1 seller, 2 buyers). Stages are MARKET (5 s), LOTTERY (2 s; 1 in 6
# trials barred from the market, so 20 bids per market), CHOICE (self-paced bid, 0 to 10 MU in 0.1
# steps) and OUTCOME (6 s, ACCEPTED or REJECTED), with 5 to 7 s jitter between. Payoff is 10 minus
# the bid when accepted, 0 when rejected. Opponents were prerecorded (a pilot of 32 subjects).
# fMRI is 3T EPI, TR 2280 ms (printed "2280 m"), 35 slices, about 1263 volumes, with T1 and field maps.
# The Data accessibility section names OpenNeuro ds001966; the registry's dataset is ds003012.
#
# SHARED DETAILS, cited in the criteria by letter.
#
# [S] Subjects behind the behavioural numbers. OPEN. The Methods say 27. The paper's own numbers
#   say otherwise. (i) 940 bids per market at 20 per subject is 47 subjects, as are the ANOVA's 137
#   residual df (140 first bids); the code's initial bids 4.959574 and 5.131915 are whole tenths when
#   multiplied by 47. (ii) Both correlations have df = 27, which is 29 subjects, while the
#   Figure 3 legend says N = 27. (iii) Table 1's fixed-effects values are the code's 29-subject sums
#   (list fp29) divided by 29, and src/main.py takes subjects 19 onward of its table for those fits. The
#   paper does not say who the 18 further subjects are. Readings: (S1) the 27 kept subjects, (S2) all 29
#   scanned subjects, (S3) every subject with behaviour in the dataset, if more than 29.
#
# [M] The best-fitting model (Table 1, rank 1, "Leptokurtic DL with delta rule", 5 parameters
#   alpha, sigma_a, sigma_r, sigma_0, k). Policy, from Methods (DL delta rule with asymmetric
#   leptokurtic noise) and the code (dr_lepkurnudger7_agent): Laplace density of the bid around the
#   preferred bid A. After an accepted trial of the same market, bids at or below A have scale sigma_a
#   and weight 2(1-k), bids above A have scale sigma_0 and weight 2k. After a rejected trial, bids at
#   or above A have scale sigma_r and weight 2(1-k), bids below A have scale sigma_0 and weight 2k. A
#   starts at the pooled mean first bid of the market (Methods; 4.96, 5.13 and 6.55 in the code) and
#   the first trial counts as following an acceptance (code). Trials with no bid leave A unchanged (code).
#   Update rule. The Methods print A <- A + alpha (r - A), with r "the reward", which would move a
#   bid towards a payoff and lower it after every rejection, against the paper's own account of DL.
#   Readings: (M1) the code's rule for this model, A <- A + alpha (bid - A) after every bid; (M2) the
#   rule as printed. M1 is the code's reading of what r stands for; M2 is run beside it.
#
# [P] Model variables for fMRI (GLM analysis; Methods, model-based paragraph; code). PB is A before the
#   trial's update, PBV = 10 - PB, pseudo-RPE = r - PBV with r the reward obtained (code, "rpei").
#   They come from the model enacting each subject's own bids. The parameters are the yoked
#   fixed-effects ones (Methods, Learning algorithms optimization). DS is +1 for positive and -1 for negative
#   RPEs. OPEN, because an accepted bid above PB has a negative pseudo-RPE: (P1) DS is the sign of the
#   pseudo-RPE (GLM analysis; authors' response, point 8), or (P2) DS is +1 when the bid was accepted
#   and -1 when rejected (DL section, "whether the previous bid was accepted or rejected").
#   z-scoring "across subjects" is OPEN: (P3) over all subjects' trials pooled, or (P4) within subject.
#
# [G] fMRI pipeline (Preprocessing, GLM analysis, fMRI statistics). SPM12: realignment, unwarping
#   with the field map, slice timing to TR/2, bias correction, coregistration to T1, segmentation and
#   normalization to MNI, 8 mm smoothing, 128 s high-pass. Main GLM: eight delta-stick onset
#   regressors (MARKET x SC, NC, BC; LOTTERY won, lost; CHOICE; OUTCOME ACCEPTED, REJECTED) and five
#   parametric modulators (PBV at MARKET, LOTTERY and CHOICE; pseudo-RPE and DS at OUTCOME),
#   canonical HRF, motion parameters as covariates, ReML serial-correlation model. Group level: one-sample t
#   tests on subject contrasts, 27 subjects (df = 26 without a covariate; the authors'
#   response, point 7, has df = 25 for a correlation). Boxcars in place of delta sticks are a variant ("no additional
#   effects"). OPEN: the voxel size after normalization (most table peaks lie on a 3 mm grid, so 3 mm
#   is used); whether SPM's default serial orthogonalization was on in the main GLM (on, the SPM12
#   default, is the main reading; off is run as a second).
#
# [T] Thresholds. DS and pseudo-RPE maps, voxelwise FWE p < 0.05; every other map and the
#   orthogonalized DS and pseudo-RPE maps, voxelwise p < 0.001 uncorrected with an extent of 10
#   voxels (fMRI statistics). The tables list clusters of 5 to 9 voxels in uncorrected maps, against the extent
#   rule. Readings: (T1) extent of 10 voxels, (T2) no extent threshold.
#   Region names are Neuromorphometrics labels (Table 2, Note). The paper gives no rule for matching a
#   cluster; the rule used here is a choice of this file: a region is found when a cluster passing
#   the threshold has voxels inside the Neuromorphometrics label the table names. The distance to
#   the reported peak and the peak T are reported and do not decide.
schema_version: 2
paper: doi:10.1111/ejn.14492
claims:
- id: transaction-rates
  statement: Subjects completed 72.47% of transactions overall, most often under seller
    competition (92.44%), less without competition (74.68%) and least under buyer competition (50.26%).
  source: Results, Behaviour across market types, paragraph 1
  quote: Overall, subjects successfully performed the double auction task under all types of social
    competition (72.47% of successful transactions). Transaction rates per market type were 92.44%
    (869/940) in SC, 74.68% (702/940) in NC and 50.26% (472/939) in BC market.
  expected:
  - quantity: accepted bids, all markets
    value: 72.47
    tolerance: 7.25
    unit: '%'
  - quantity: accepted bids, SC
    value: 92.44
    tolerance: 9.24
    unit: '%'
  - quantity: accepted bids, NC
    value: 74.68
    tolerance: 7.47
    unit: '%'
  - quantity: accepted bids, BC
    value: 50.26
    tolerance: 5.03
    unit: '%'
  criterion: Accepted bids over all bids made (trials that lost the lottery have no bid and are left
    out, as the denominators of about 20 per subject show), pooled over subjects, per market and
    overall. The subjects are open, readings S1, S2 and S3 of the header; the printed counts need 47
    subjects, so the percentages are compared and not the counts. Reproduced when, under one
    reading, all four are within tolerance and the order is SC > NC > BC. Partially reproduced when
    only the order holds.
- id: first-bids-differ
  statement: Bids on the first trial already differed among markets, averaging 4.96 MU in SC, 5.13 in
    NC and 6.55 in BC.
  source: Results, Behaviour across market types, paragraph 2
  quote: On average, subjects bid 4.96, 5.13 and 6.55 monetary units (MUs) in the SC, NC and BC
    markets, respectively. A one-way ANOVA test rejected the hypothesis that first mean bids were equal
  statistics:
  - test: one-way ANOVA
    statistic: F(2,137) = 18.93
    p: 6.0e-08
    n: 140 first bids by the degrees of freedom (47 subjects at 3 each, less one)
  expected:
  - quantity: mean first bid, SC
    value: 4.96
    tolerance: 0.5
    unit: MU
  - quantity: mean first bid, NC
    value: 5.13
    tolerance: 0.51
    unit: MU
  - quantity: mean first bid, BC
    value: 6.55
    tolerance: 0.66
    unit: MU
  criterion: One-way ANOVA of the first bids on market, one bid per subject and market, bids
    treated as independent as the reported df imply. The first trial is open when a subject
    lost the lottery on it, (a) the bid of block 1 only, missing if there was none, which is how the
    code's block_n of 1 works, or (b) the subject's first bid made in that market. The subjects are
    open, S1, S2 and S3. Reproduced when, under one reading, p < 0.05 and the three means are
    within tolerance. Partially reproduced when p < 0.05 with BC highest but a mean is outside.
- id: reaction-times-similar
  statement: Mean reaction times were similar across markets, 11.2 s in SC, 11.1 s in NC and 11.8 s in BC.
  source: Results, Behaviour across market types, paragraph 2
  quote: Mean reaction times (RT) were similar across market types (mean ± SD ) ... 11.2 ± 3.6s,
    11.1 ± 3.8s and 11.8 ± 3.8s for SC, NC and BC, respectively.
  expected:
  - quantity: mean reaction time, SC
    value: 11.2
    tolerance: 1.12
    unit: s
  - quantity: mean reaction time, NC
    value: 11.1
    tolerance: 1.11
    unit: s
  - quantity: mean reaction time, BC
    value: 11.8
    tolerance: 1.18
    unit: s
  criterion: Reaction time is the duration of the self-paced CHOICE stage (Methods, Task
    description). The paper reports no test, so "similar" is judged on the means alone. Reproduced when
    the three means are within tolerance under one reading of the subjects (S1, S2 or S3).
    Whether the SD is over trials or over subject means is not said; both are shown and neither
    decides. A comparison across markets is shown as a variant, with its size.
- id: fig1b-sc-bids-decrease
  statement: Over the session subjects gradually lowered their bids in the SC market (slope -0.027).
  source: Results, Behaviour across market types, paragraph 3; Figure 1B
  quote: Subjects gradually decreased bids in SC (beta = −0.027, t 588 = −4.44, p = 5.4*10 ‐6 )
  statistics:
  - test: linear mixed-effects model with random intercepts, slope of bid on trial
    statistic: t(588) = -4.44
    p: 5.4e-06
  expected:
  - quantity: slope of bid over trials, SC
    value: -0.027
    tolerance: 0.0027
    unit: MU per trial
  criterion: As in Results, a linear mixed-effects model of the bids of the SC market with a fixed slope
    over time and a random intercept per subject. The time variable is open, (a) the block number, 1
    to 24, or (b) the count of bids made in that market, 1 to 20. The subjects are open, S1, S2
    and S3; the 588 df match none of 27, 29 or 47 subjects at 20 bids under the usual count (bids
    minus subjects minus 1). The printed p is one-sided for this t (two-sided it is 1.1e-5), which
    does not affect the outcome. Reproduced when, under one reading, the slope is negative with
    p < 0.05 and within tolerance. Partially reproduced when it is negative with p < 0.05 but outside.
- id: fig1b-bc-bids-increase
  statement: Over the session subjects raised their bids in the BC market (slope 0.086), a larger change
    than the decrease in SC.
  source: Results, Behaviour across market types, paragraph 3; Figure 1B
  quote: and increased bids in BC (beta = 0.086, t 587 = 14.264, p = 4*10 ‐40 ) ... Notice that the
    decreases in SC and increases in BC are not symmetric ... subjects tended to increase the bids much more
    than decreasing them.
  statistics:
  - test: linear mixed-effects model with random intercepts, slope of bid on trial
    statistic: t(587) = 14.264
    p: 4.0e-40
  expected:
  - quantity: slope of bid over trials, BC
    value: 0.086
    tolerance: 0.0086
    unit: MU per trial
  criterion: The model and the open readings of fig1b-sc-bids-decrease, on the BC bids. Reproduced when,
    under one reading, the slope is positive with p < 0.05, within tolerance, and larger in size
    than the SC slope of the same reading. Partially reproduced when the sign, p and asymmetry hold but
    the value is outside tolerance.
- id: fig1b-nc-bids-trend
  statement: In the NC market bids showed a weak downward trend (slope -0.009, p = 0.045).
  source: Results, Behaviour across market types, paragraph 3; Figure 1B
  quote: whereas in NC, we found a trend (beta = −0.009, t 588 = −2.01, p = 0.045)
  statistics:
  - test: linear mixed-effects model with random intercepts, slope of bid on trial
    statistic: t(588) = -2.01
    p: 0.045
  expected:
  - quantity: slope of bid over trials, NC
    value: -0.009
    tolerance: 0.0045
    unit: MU per trial
  criterion: The model and the open readings of fig1b-sc-bids-decrease, on the NC bids. The tolerance is
    the standard error the paper's beta and t imply (0.009/2.01). Reproduced when, under one
    reading, the slope is negative, within tolerance and p < 0.05. Partially reproduced when it is negative
    and within tolerance with p of 0.05 or more.
- id: fig1c-adjustment-skew
  statement: Bid changes from one trial to the next of the same market depend on the previous outcome,
    with oppositely skewed distributions, downward after acceptance and upward after rejection.
  source: Results, Behaviour across market types, paragraph 4; Figure 1C
  quote: The distribution of these bid increments conditioned on the outcome of the previous trial
    displayed a skewed shape, with opposite skewness for the previous trial-accept and previous
    trial-reject bids. Such distribution can be roughly sketched as an asymmetric accept-down/reject-up
    rule
  criterion: Increment is the bid minus the previous bid of the same subject and market (Results,
    paragraph 4), pooled over subjects and markets and split by whether the previous bid was
    accepted. The paper gives no statistic; the sample skewness is a choice of this file that follows
    its wording. When the trial before had no bid (lottery lost) the pair is open, (a) use the last
    bid made in that market or (b) drop the pair. Reproduced when, under both, skewness is negative after
    acceptance and positive after rejection, and decreases outnumber increases after acceptance
    and the reverse after rejection. Partially reproduced when only the counts hold.
- id: fig1c-adjustment-market-invariant
  statement: The outcome-dependent distributions of bid changes were qualitatively the same in all three markets.
  source: Results, Behaviour across market types, paragraph 4
  quote: Furthermore, the distributions of bid increments were qualitatively invariant across all
    market conditions, suggesting that the trial-by-trial learning rule underlying bid adjustments is
    independent of the market type.
  depends_on:
  - fig1c-adjustment-skew
  criterion: The increments of fig1c-adjustment-skew, computed per market. The paper calls the invariance
    qualitative and gives no test, so it is judged on the pattern. Reproduced when in each of SC, NC
    and BC decreases outnumber increases after acceptance and increases outnumber decreases after
    rejection. Partially reproduced when that holds in two markets. The skewness and the median
    increment per market are reported.
- id: fig3b-mdi-profit
  statement: Subjects who separated the markets more in their bids (market discrimination index) earned
    more (r = 0.52).
  source: Results, Behaviour across market types, paragraph 5 (which cites the panel as Figure 2b); Figure 3B
  quote: Indeed, we found a correlation between profit earned and the MDI ( r = 0.52, Pearson's
    product-moment correlation, t = 3.20, df = 27, p = 0.003, 95% CI = [0.1955, 0.7473]).
  statistics:
  - test: Pearson's product-moment correlation
    statistic: r = 0.52, t(27) = 3.20
    p: 0.003
    ci:
      level: 0.95
      low: 0.1955
      high: 0.7473
    n: 29 subjects by the degrees of freedom; the Figure 3 legend says N = 27
  expected:
  - quantity: Pearson r, MDI against profit
    value: 0.52
    tolerance: 0.28
  criterion: MDI is the mean bid over all BC trials minus the mean bid over all SC trials (Results,
    paragraph 5). Profit is averaged over the whole task (Figure 3 legend), and is open as (a) the
    mean over trials with a bid or (b) the mean over all 72 trials, those barred by the lottery
    counting 0. The subjects are open, S1 or S2. The tolerance is the wider half of the
    reported confidence interval, asymmetric about r, so the interval itself decides. Reproduced
    when, under one reading, r is positive with p < 0.05 and lies in 0.1955 to 0.7473.
- id: table1-dl-beats-rl
  statement: All three directional learning models fitted the bids better than all three
    reinforcement learning models, by BIC.
  source: Results, Adaptive learning algorithm fits, paragraph 1; Table 1; Figure 3A
  quote: We fitted six adaptive learning algorithms to the behavioural data. All DL algorithms fitted
    better than RL algorithms
  expected:
  - quantity: BIC per subject, fixed effects, leptokurtic DL with delta rule
    value: 68.63
    tolerance: 5.41
  - quantity: BIC per subject, fixed effects, Gaussian DL with delta rule
    value: 78.55
    tolerance: 5.21
  - quantity: BIC per subject, fixed effects, leptokurtic naive DL
    value: 92.78
    tolerance: 4.32
  - quantity: BIC per subject, fixed effects, model-based counterfactual RL
    value: 204.09
    tolerance: 4.21
  - quantity: BIC per subject, fixed effects, model-free RL with coarse bid space
    value: 207.89
    tolerance: 3.22
  - quantity: BIC per subject, fixed effects, model-free RL
    value: 207.03
    tolerance: 3.44
  criterion: Fixed effects, the paper's preferred analysis (Learning algorithms optimization), one yoked
    parameter set over all subjects, L-BFGS-B within basin hopping of 10 hops (Methods;
    T = 10, step 0.1, starts and bounds in src/optimization.py). DL models are M of the header; the
    Gaussian one, 2 parameters, where the code moves A towards an accepted bid and leaves it after a rejection
    (dr_gausnudger1_agent); and the naive one, 4 parameters, where the code raises A by n_up after a rejection and
    lowers it by n_down after an acceptance (naive_lepkurnudger2_agent), the Methods equation
    printing the reverse. The printed delta rule (M2) is run as a second reading for both
    delta-rule models. RL models are softmax over 101 bids, or over 11 for the coarse one, with
    values starting from the scaled Beta prior of nll_ffx_dr_avf (2-parameter case); the counterfactual one updates
    bids at or above an accepted bid towards their own payoff 10 - i and bids at or below a rejected
    one towards 0 (Methods text; dr_unilatupd_agent). Units, settled by
    the code, are log base 10 throughout, with BIC = 2 NLL + (parameters) log10(60) for one subject
    and, for fixed effects, mean NLL over subjects with the parameter count divided by 27. Tolerances are the SEMs of
    Table 1. The subjects are open, S1 or S2 (Table 1 was made with 29). Reproduced when, under one
    reading, each DL model has a lower BIC than each RL model and the six values are within
    tolerance; partially reproduced when the order holds and a value does not. Variant to show,
    because the DL likelihoods are densities per MU while the RL ones are probabilities of 0.1 MU
    bins, is the comparison with DL densities multiplied by 0.1.
- id: table1-best-model
  statement: The best model was directional learning with a delta rule and asymmetric leptokurtic noise,
    with learning rate 0.53 and choice noise wider after rejections than after acceptances.
  source: Methods, DL delta rule with asymmetric leptokurtic noise; Table 1, rank 1, fixed effects
  quote: This algorithm incorporates both the asymmetric leptokurtic policy distribution and the delta
    rule-based updating of the preferred bid. This was the best-fitting algorithm
  depends_on:
  - table1-dl-beats-rl
  expected:
  - quantity: learning rate alpha, fixed effects
    value: 0.53
    tolerance: 0.053
  - quantity: sigma_a, fixed effects
    value: 0.7
    tolerance: 0.07
  - quantity: sigma_r, fixed effects
    value: 0.79
    tolerance: 0.079
  - quantity: sigma_0, fixed effects
    value: 0.65
    tolerance: 0.065
  - quantity: k, fixed effects
    value: 0.39
    tolerance: 0.039
  criterion: The fits of table1-dl-beats-rl, model M of the header, with M1 and M2 as readings of the
    update rule and S1 or S2 for the subjects. Reproduced when, under one reading, this model has the
    lowest BIC of the six and all five parameters are within tolerance. Partially reproduced when it has
    the lowest BIC and sigma_r > sigma_a but a parameter is outside.
- id: dl-compliance-rate
  statement: About three quarters of trials followed the best DL model's predictions (74.99%), 76.26%
    after a rejected bid and 79.73% after an accepted one.
  source: Results, Adaptive learning algorithm fits, paragraph 2
  quote: Across all subjects, 74.99% (1586/2115) of the trials matched the behavioural predictions of the
    best DL algorithm. Conditioned on the outcome of the previous trial of the same market type,
    subjects behaved according to the DL algorithm in 76.26% (453/594) and 79.73% (1133/1421) of trials
    when their bids were rejected and accepted, respectively.
  depends_on:
  - table1-best-model
  expected:
  - quantity: compliant trials, all
    value: 74.99
    tolerance: 7.5
    unit: '%'
  - quantity: compliant trials after a rejection
    value: 76.26
    tolerance: 7.63
    unit: '%'
  - quantity: compliant trials after an acceptance
    value: 79.73
    tolerance: 7.97
    unit: '%'
  criterion: When a trial matches the model is not defined in the Methods or the code. Readings the text
    allows are (a) the bid moved the DL way from the previous bid of the same market, not up after an
    acceptance and not down after a rejection, repeats counting as compliant; (b) the same with
    repeats not compliant; (c) the bid lies on the side of the model's preferred bid where the
    policy puts most of its mass, at or below it after an acceptance and at or above it after a
    rejection (Methods, naive DL and M). For (c), M1 and M2 are both run. The denominator is
    open too. The two conditional counts add to 1586 of 2015, not 2115, so the overall
    rate is taken (d) over trials with a previous bid in the market or (e) over those plus the first
    trials, counted as not compliant. The subjects are open, S1, S2 and S3. Reproduced when, under
    one reading, the three percentages are within tolerance. Partially reproduced when the two
    conditional ones are.
- id: fig3c-compliance-profit
  statement: Subjects whose bids complied more often with directional learning earned more (r = 0.47).
  source: Results, Adaptive learning algorithm fits, paragraph 4; Figure 3C
  quote: We found a between-subjects correlation between the profit earned and the proportion of trials
    compliant with DL ( r = 0.47, Pearson's product-moment, t = 2.74, df = 27, p = 0.011, 95% CI =
    [0.1204, 0.7113]).
  statistics:
  - test: Pearson's product-moment correlation
    statistic: r = 0.47, t(27) = 2.74
    p: 0.011
    ci:
      level: 0.95
      low: 0.1204
      high: 0.7113
    n: 29 subjects by the degrees of freedom; the Figure 3 legend says N = 27
  depends_on:
  - dl-compliance-rate
  expected:
  - quantity: Pearson r, DL-compliance score against profit
    value: 0.47
    tolerance: 0.35
  criterion: The score is the fraction of a subject's trials that complied (Results, paragraph 4),
    under readings (a), (b) and (c) of dl-compliance-rate, over trials with a previous bid in
    the market. Profit has the two readings of fig3b-mdi-profit and the subjects are S1 or S2. The
    tolerance is the wider half of the reported interval, and the interval decides. The
    outcome is taken first from the compliance reading that matches the rates of
    dl-compliance-rate, if one does. Reproduced when, under one reading, r is positive with p < 0.05
    and lies in 0.1204 to 0.7113.
- id: fig2b-dl-learns-faster
  statement: Simulated against the same opponents, the best DL model quickly learned profitable
    bids in each market, while the best RL model learned slowly.
  source: Results, Adaptive learning algorithm fits, paragraph 3; Figure 2B
  quote: This confirmed that DL-type algorithms were able to learn rapidly profitable bids in each market
    type (Figure 2 b, lower right), whereas RL-type algorithms learned slowly, even when furnished with ad
    hoc rules to learn faster
  depends_on:
  - table1-best-model
  criterion: Simulations as in the Figure 2B legend and src/simulation_plots.py, each model playing
    the 29 sessions (S1 is a second reading) against the opponents' recorded bids and ask prices, with
    its fitted parameters, drawing its own bids and learning from its own outcomes, averaged by
    trial and market. The best RL model is the counterfactual one by Table 1. The
    opponents' bids and asks are inputs the simulation needs, and the code repository carries a
    file of them. The paper gives no measure of learning speed, so
    one is fixed here. For each model and market, the change of the learned bid from the first to the
    last trial, the learned bid being the preferred bid (DL) or the bid of highest value (RL; the
    code's opb). Reproduced when the DL bid rises in BC, the bids at the last trial are ordered
    BC > NC and BC > SC, the DL change in BC exceeds the RL change, and DL's mean simulated profit is above
    RL's. Partially reproduced when all but the profit condition hold. The height
    of the RL value maximum by trial, which Figure 2B plots, is shown. The number of simulation
    repeats is not stated; 1000 with a fixed seed is a standard choice.
  data: with_inputs
- id: prerecorded-buyers-indistinguishable
  statement: Buyers in the prerecorded pilot data behaved indistinguishably from the buyers of this study.
  source: Methods, Task description, last paragraph
  quote: In a post-experiment check, we found that the behaviour of buyers in the prerecorded data was
    indistinguishable from the behaviour of buyers in the current participant cohort.
  data: with_inputs
  criterion: A claim of absence for which the paper names no measure, test or threshold, in the
    text, the authors' response or the code, so there is no test to judge it on and it is
    methods_underspecified as written. The pilot opponents are in the code repository
    (data/PrerecordedData.csv), where src/main.py indexes buyers for the BC market only. If they are used,
    the mean BC bid and its trend over 24 trials are shown for both cohorts, with the size of the
    difference, and do not decide the claim.
- id: lottery-no-market-difference
  statement: The response to being barred from the market by the lottery did not differ among market types.
  source: Methods, Task description, paragraph 2
  quote: The LOTTERY stage was included to assess the subject's differential neural response to being
    rejected from each market type. However, we found no differences in this respect.
  criterion: A claim of absence. The paper names no contrast; its GLM has one regressor for lost
    lotteries over all markets (GLM analysis), so the lost-lottery onsets must be split by market. The
    contrasts taken are the three pairwise differences between markets, both directions, in the
    pipeline G. The threshold is the paper's for contrasts of this kind, T of the header.
    Reproduced when no cluster passes under T1 in the regions of interest the Methods list
    (orbitofrontal, frontopolar, dorsolateral prefrontal, anterior cingulate and medial prefrontal
    cortex, temporo-parietal junction). The maps and largest T are reported. With about 4 lost
    lotteries per market the test is weak, which is to be said.
- id: fig4a-bc-vs-nc-ppc
  statement: At market announcement, bilateral superior parietal cortex was more active for the buyer
    competition market than for the no competition market.
  source: Results, Fronto-parietal cortical activity, paragraph 1; Figure 4A left; Table 2
  quote: We found that neural activity in the posterior parietal cortex (PPC) increased when subjects
    entered the competitive BC and SC markets (Figure 4 a, Table 2 ) as compared to NC.
  statistics:
  - about: left SPL cluster, 43 voxels, peak at -33 -46 48
    test: SPM group t test, cluster level
    statistic: peak T = 5.31
    p: 0.085
    corrected: FWE
    n: 27 subjects
  - about: right SPL cluster, 53 voxels, peak at 36 -46 60
    test: SPM group t test, cluster level
    statistic: peak T = 4.55
    p: 0.044
    corrected: FWE
    n: 27 subjects
  criterion: Contrast MARKET BC minus MARKET NC in the main GLM of G, thresholds and region rule T.
    Reproduced when, under T1 or T2, clusters are found in the left and in the right superior parietal
    lobule. Partially reproduced when in one only.
- id: fig4a-sc-vs-nc-ppc
  statement: At market announcement, left superior parietal cortex was more active for the seller
    competition market than for the no competition market.
  source: Figure 4A right; Table 2; Results, Fronto-parietal cortical activity, paragraph 1
  quote: stronger left superior parietal cortex activity in SC market as compared to NC market during
    market entrance
  statistics:
  - about: left SPL cluster, 9 voxels, peak at -33 -52 48
    test: SPM group t test, cluster level
    statistic: peak T = 3.75
    p: 0.818
    corrected: FWE
    n: 27 subjects
  criterion: Contrast MARKET SC minus MARKET NC in the main GLM of G, thresholds and region rule T.
    The paper's own cluster (9 voxels) fails the extent of 10 its Methods set, so T2 is the reading
    that yields it. Reproduced when, under T1 or T2, a cluster is found in the left superior parietal
    lobule.
- id: fig4a-ppc-not-value
  statement: The parietal response to competitive markets remained when the expected reward of the preferred
    bid was regressed out.
  source: Results, Fronto-parietal cortical activity, paragraph 1
  quote: The effect remained when the expected reward based on the preferred bid was regressed out, ruling
    out that it was a value-related activation.
  depends_on:
  - fig4a-bc-vs-nc-ppc
  - fig4a-sc-vs-nc-ppc
  - table1-best-model
  criterion: The two contrasts of fig4a-bc-vs-nc-ppc and fig4a-sc-vs-nc-ppc with and without PBV at the
    MARKET stage. How PBV was regressed out is open, (a) as the MARKET_PBV modulator the main GLM
    already has (GLM analysis), compared with the GLM without it, or (b) with one PBV modulator on each
    market's onset regressor. M1 and M2 give PBV. Reproduced when, with PBV in the model under
    (a) and (b), every parietal region found without it is still found at the same threshold.
    Partially reproduced when that holds for BC minus NC only or under one of the two.
- id: fig4a-other-market-contrasts-null
  statement: No other pairwise contrast between market types at market announcement showed a difference.
  source: Results, Fronto-parietal cortical activity, paragraph 1
  quote: The other pairwise subtraction contrasts between market types revealed no differences in activity.
  criterion: A claim of absence, judged at the paper's threshold as T1 states it. The contrasts are NC
    minus BC, NC minus SC, BC minus SC and SC minus BC at MARKET in the main GLM of G. The search
    space is open, because the Methods apply the uncorrected threshold only to regions of
    interest and voxelwise FWE p < 0.05 elsewhere. The test as written is therefore
    p < 0.001 with 10 voxels in the listed regions and in posterior parietal cortex, and FWE
    p < 0.05 in the rest of the brain. Reproduced when no cluster passes in any of the four contrasts, not
    reproduced when one does. The clusters at p < 0.001 anywhere are listed as a variant.
- id: fig4b-pbv-ppc
  statement: During bid choice, activity in left superior parietal cortex varied with the preferred bid
    value given by the fitted DL model.
  source: Results, Posterior parietal cortex activity, paragraph 1; Figure 4B; Table 2
  quote: we used the preferred bids provided by the fitted DL algorithm as a covariate regressor at the
    CHOICE stage. We found activity modulation in the PPC (Figure 4 b). This indicates that learned
    preferred bids are encoded in the PPC.
  statistics:
  - about: left SPL cluster, 15 voxels, peak at -47 -48 52
    test: SPM group t test, cluster level
    statistic: peak T = 3.99
    p: 0.63
    corrected: FWE
    n: 27 subjects
  depends_on:
  - table1-best-model
  criterion: The CHOICE_PBV modulator in the main GLM of G, group t test, thresholds and region rule T. PBV is
    10 minus the preferred bid (GLM analysis), while the Results speak of the preferred bid, so the
    sign is open, (a) positive for PBV, as the contrast name in Table 2 says, or (b)
    positive for the preferred bid. M1 and M2, P3 and P4 are run. Reproduced when, under one
    reading, a cluster is found in the left superior parietal lobule; the sign found is reported.
- id: fig4c-mdi-prefrontal
  statement: Subjects who discriminated the markets more showed a stronger difference between rejected and accepted
    outcomes in bilateral superior frontal (frontopolar) and medial frontal cortex.
  source: Results, Fronto-parietal cortical activity, paragraph 2; Figure 4C; Table 2
  quote: The between-subject differences were manifested only in the prefrontal activity during processing
    of outcomes (OUTCOME stage, Figure 4 b), specifically in a region bridging the bilateral medial
    frontal and superior frontal gyrus, adjacent to the frontopolar prefrontal cortex (fpPFC) and in mPFC
  statistics:
  - about: right SFG cluster, 76 voxels, peak at 21 59 19
    test: SPM group regression on MDI, cluster level
    statistic: peak T = 5.05
    p: 0.031
    corrected: FWE
    n: 27 subjects
  - about: left SFG cluster, 47 voxels, peak at -24 53 23
    test: SPM group regression on MDI, cluster level
    statistic: peak T = 4.53
    p: 0.125
    corrected: FWE
    n: 27 subjects
  - about: right MFC cluster, 17 voxels, peak at 6 29 -14
    test: SPM group regression on MDI, cluster level
    statistic: peak T = 4.46
    p: 0.582
    corrected: FWE
    n: 27 subjects
  criterion: MDI as in fig3b-mdi-profit, entered as a covariate in the group analysis of the OUTCOME contrast of
    REJECTED and ACCEPTED in the main GLM of G, thresholds and region rule T. The direction is
    open, (a) REJECTED minus ACCEPTED, as Figure 4C and Table 2 write it, or (b) ACCEPTED minus
    REJECTED, as the authors' response (point 7) writes it, each with a positive MDI slope.
    Reproduced when, under one reading, clusters are found in the left and right superior
    frontal gyrus and in the medial frontal cortex. Partially reproduced when in at least one of them. Table 2 also lists right
    angular, right inferior frontal and left medial superior frontal clusters, which are reported. "Only"
    in the quote is checked by the same covariate on the MARKET contrasts, shown as a variant.
- id: bms-dl-over-rl
  statement: Bayesian model comparison in striatum and parietal cortex favoured the DL learning
    signal (DS) over the RL one (pseudo-RPE), with exceedance probability 0.9533 against 0.0467.
  source: Results, Striatal activity, paragraph 1
  quote: The analysis confirmed the explanatory power of the DL algorithm to be stronger than that of the
    RL algorithms ... the P exc (DL) = 0.9533 > P exc (RL) = 0.0467.
  depends_on:
  - table1-best-model
  expected:
  - quantity: exceedance probability of the DS model
    value: 0.9533
    tolerance: 0.0953
  criterion: As in Methods (model-based paragraphs, last) and Results. Two first-level GLMs per subject
    with the OUTCOME onset and one modulator, DS or pseudo-RPE, estimated with SPM's Bayesian
    first-level option; the log evidences go to SPM's random-effects model selection within an
    anatomical mask of striatum and inferior posterior parietal cortex. OPEN, (a) one value
    per subject from the log evidence summed over the mask, or (b) voxelwise selection
    averaged over the mask; the mask as (c) both areas together, or (d) striatum alone and
    parietal cortex alone; whether other regressors were included, (e) none but motion or (f) all those of the
    main GLM. The masks are not deposited, so atlas labels stand in for them, an assumption.
    P1 and P2 are run for DS; only under P1 or P2 does DS differ from a scaled pseudo-RPE. Reproduced
    when, under one reading, the DS model's exceedance probability is within tolerance. Partially
    reproduced when it is above 0.5 but below that range.
- id: fig5a-ds-striatum
  statement: At outcome, the binary directional signature (DS) correlated with activity in bilateral
    putamen and caudate.
  source: Results, Striatal activity, paragraph 3; Figure 5A; Table 3
  quote: Neural correlates of both DS and pseudo-RPE were found in the striatum
  statistics:
  - about: left putamen cluster, 47 voxels, peak at -30 -10 8
    test: SPM group t test, cluster level
    statistic: peak T = 7.90
    p: 0.001
    p_relation: "<"
    corrected: FWE
    n: 27 subjects
  - about: right putamen cluster, 35 voxels, peak at 30 -10 4
    test: SPM group t test, cluster level
    statistic: peak T = 7.62
    p: 0.001
    p_relation: "<"
    corrected: FWE
    n: 27 subjects
  - about: left caudate cluster, 16 voxels, peak at -24 -19 23
    test: SPM group t test, cluster level
    statistic: peak T = 7.30
    p: 0.001
    p_relation: "<"
    corrected: FWE
    n: 27 subjects
  - about: right caudate cluster, 51 voxels, peak at 24 -10 26
    test: SPM group t test, cluster level
    statistic: peak T = 7.29
    p: 0.001
    p_relation: "<"
    corrected: FWE
    n: 27 subjects
  depends_on:
  - table1-best-model
  criterion: The separate learning-signal GLM (GLM analysis, second paragraph), three regressors, the
    OUTCOME onset with DS as first and pseudo-RPE as second modulator, serially orthogonalized, plus motion. The
    non-orthogonalized DS map is the first modulator (Figure 5 legend). Group t test at
    voxelwise FWE p < 0.05 over the whole brain (fMRI statistics), region rule of T. Readings M1 or
    M2, P1 or P2, P3 or P4. Reproduced when, under one reading, DS clusters are found in the left and right
    putamen and the left and right caudate. Partially reproduced when in at least one of the four.
- id: fig5a-pseudo-rpe-striatum
  statement: At outcome, the pseudo reward prediction error correlated with activity in the right
    nucleus accumbens and right putamen, in the anterior and ventral striatum.
  source: Results, Striatal activity, paragraph 3; Discussion, paragraph 3; Figure 5A; Table 3
  quote: We found that the pseudo-RPE signal was observed in the anterior and ventral striatal areas
  statistics:
  - about: right NAcc cluster (with right putamen), 48 voxels, peak at 12 17 -11
    test: SPM group t test, cluster level
    statistic: peak T = 7.18
    p: 0.001
    p_relation: "<"
    corrected: FWE
    n: 27 subjects
  - about: right putamen cluster, 14 voxels, peak at 30 -13 8
    test: SPM group t test, cluster level
    statistic: peak T = 6.87
    p: 0.001
    p_relation: "<"
    corrected: FWE
    n: 27 subjects
  depends_on:
  - table1-best-model
  criterion: The second learning-signal GLM, with pseudo-RPE as first and DS as second modulator at
    OUTCOME, otherwise as fig5a-ds-striatum, first modulator, same threshold and readings.
    Reproduced when, under one reading, clusters are found in the right nucleus accumbens and the right
    putamen. Partially reproduced when in one of them or only on the left.
- id: fig5a-ort-ds-posterior-putamen
  statement: DS orthogonalized to the pseudo-RPE was tied to activity mainly in the posterior putamen,
    with the dorsal caudate.
  source: Results, Striatal activity, paragraph 3; Figure 5A right; Table 3
  quote: Interestingly, ort-DS- related activity was found primarily in the posterior putamen
  statistics:
  - about: left caudate and putamen cluster, 56 voxels, peaks at -27 -7 26 and -27 -10 8
    test: SPM group t test, cluster level
    statistic: peak T = 5.36 (putamen 4.43)
    p: 0.07
    corrected: FWE
    n: 27 subjects
  - about: right caudate and putamen cluster, 34 voxels, peaks at 24 -10 26 and 27 -10 11
    test: SPM group t test, cluster level
    statistic: peak T = 5.06 (putamen 4.15)
    p: 0.227
    corrected: FWE
    n: 27 subjects
  depends_on:
  - table1-best-model
  criterion: The second modulator (DS after pseudo-RPE) of the GLM of fig5a-pseudo-rpe-striatum, group t
    test, p < 0.001 uncorrected (Figure 5 legend), T1 or T2, region rule of T, readings M1 or M2,
    P1 or P2, P3 or P4. Posterior is y < 0, a boundary the paper does not give; its slices are y =
    -10 (posterior) and y = 16 (anterior). Reproduced when, under one reading, clusters are found in the left
    and right putamen with their putamen maxima at y < 0. Partially reproduced when on one side.
- id: fig5a-ort-rpe-ventral-striatum
  statement: The pseudo-RPE orthogonalized to DS modulated activity in the caudate and ventral striatum.
  source: Results, Striatal activity, paragraph 3; Figure 5A centre right; Table 3
  quote: whereas ort-pseudo-RPE strongly modulated activity of the caudate and ventral striatum
  statistics:
  - about: left NAcc cluster, 16 voxels, peak at -9 8 -7
    test: SPM group t test, cluster level
    statistic: peak T = 4.01
    p: 0.609
    corrected: FWE
    n: 27 subjects
  - about: left caudate cluster, 10 voxels, peak at -15 -4 23
    test: SPM group t test, cluster level
    statistic: peak T = 3.89
    p: 0.788
    corrected: FWE
    n: 27 subjects
  depends_on:
  - table1-best-model
  criterion: The second modulator (pseudo-RPE after DS) of the GLM of fig5a-ds-striatum, group t test,
    p < 0.001 uncorrected (Figure 5 legend), T1 or T2, region rule of T, readings M1 or M2, P1 or
    P2, P3 or P4. Reproduced when, under one reading, clusters are found in the nucleus accumbens and the
    caudate, on the left as in Table 3. Partially reproduced when in one of them or on the right only.
- id: fig5b-region-by-signal
  statement: Within the striatum the two signals dissociate by region, orthogonalized DS being
    stronger posteriorly and orthogonalized pseudo-RPE anteriorly (interaction, p = 0.0012).
  source: Results, Striatal activity, paragraph 4; Figure 5B
  quote: anterior and ventral regions encode an RPE learning signal, whereas the dorsal and posterior
    regions encode a binary DS learning signal ... yielded an interaction ( p = 0.0012; F = 11.08, df = 1)
  statistics:
  - test: two-way ANOVA, region by learning signal interaction
    statistic: F = 11.08, df = 1
    p: 0.0012
    n: 27 subjects
  data: with_inputs
  depends_on:
  - fig5a-ort-ds-posterior-putamen
  - fig5a-ort-rpe-ventral-striatum
  criterion: Betas of the two orthogonalized modulators averaged over the voxels of an anterior and a
    posterior striatal mask per subject (GLM analysis, third paragraph), then a two-way ANOVA of
    region by signal. The masks are manual ones made as in Palminteri et al. (2015), both
    hemispheres, and are not deposited in the sources read. Without them the split is an assumption, with readings (a)
    Neuromorphometrics caudate, putamen and accumbens cut at y = 0, or (b) accumbens and
    anterior putamen (y > 0) against posterior putamen (y < 0). The ANOVA's error term is open,
    (c) all 108 values treated as independent, whose 104 residual df give the printed p for F = 11.08, or
    (d) repeated measures within subject. Readings M1 or M2, P1 or P2, P3 or P4. Reproduced when, under one
    reading, the interaction has p < 0.05 with DS minus pseudo-RPE larger in the posterior mask.
- id: fig5b-ppc-learning-signals
  statement: The parietal region that tracked the preferred bid value was also modulated by both the pseudo-RPE and
    the DS signals.
  source: Results, Posterior parietal cortex activity, paragraph 1; Figure 5B
  quote: Moreover, the PPC region associated with the preferred bid value was also strongly modulated by
    both pseudo-RPE and DS signals (Figure 5 b).
  depends_on:
  - table1-best-model
  criterion: Betas averaged over 8 mm spheres centred at MNI -47 -48 52 and 47 -48 52 (GLM analysis,
    third paragraph) for the non-orthogonalized DS and pseudo-RPE (first modulators of the two
    learning-signal GLMs). The paper gives no test for these bars, so a one-sample t test over
    subjects at p < 0.05 is a choice of this file. The two spheres are open, (a)
    averaged or (b) each alone. Readings M1 or M2, P1 or P2, P3 or P4. Reproduced when, under
    one reading, both signals have a mean beta above zero with p < 0.05. Partially reproduced when
    one has.
- id: fig6a-accepted-bid-adjustment
  statement: After accepted bids, activity in dorsolateral prefrontal cortex and ventral striatum rose
    with the size of the next bid change in the same market (repetition as against lowering).
  source: Results, Striatal activity, paragraph 5; Figure 6A; Table 4
  quote: the activity of the dorsolateral prefrontal cortex (dlPFC) and the ventral striatum in accepted
    trials was associated with subsequent bid repetition
  statistics:
  - about: right putamen cluster, 59 voxels, peak at 18 8 -11
    test: SPM group t test, cluster level
    statistic: peak T = 5.13
    p: 0.02
    corrected: FWE
    n: 27 subjects
  - about: left MFG cluster, 51 voxels, peak at -30 41 34
    test: SPM group t test, cluster level
    statistic: peak T = 4.62
    p: 0.035
    corrected: FWE
    n: 27 subjects
  - about: left putamen cluster, 28 voxels, peak at -21 8 -7
    test: SPM group t test, cluster level
    statistic: peak T = 4.50
    p: 0.202
    corrected: FWE
    n: 27 subjects
  criterion: A modulator on the ACCEPTED outcome onsets equal to the bid in the next trial of the same
    market minus the current bid (Results, paragraph 5), positive effect, group t test, thresholds and
    region rule T. The GLM around it is open, (a) the main GLM of G with the modulator added
    in place of pseudo-RPE and DS, or (b) a GLM with only the ACCEPTED and REJECTED onsets and
    their adjustment modulators. When the next trial had no bid the value is open, (c) the next
    bid actually made in the market, or (d) the trial left out of the modulated
    regressor. Reproduced when, under one reading, clusters are found in the left middle frontal gyrus and
    in the putamen of both sides. Partially reproduced when in the frontal or the striatal region only,
    or in the putamen of one side.
- id: fig6b-rejected-bid-adjustment
  statement: After rejected bids, activity in the right putamen rose with the size of the following bid increase.
  source: Results, Striatal activity, paragraph 5; Figure 6B; Table 4
  quote: activity of the right putamen during rejected trials was associated with subsequent bid increase
    (Figure 6 b).
  statistics:
  - about: right putamen cluster, 9 voxels, peak at 24 14 -3
    test: SPM group t test, cluster level
    statistic: peak T = 4.19
    p: 0.818
    corrected: FWE
    n: 27 subjects
  criterion: As fig6a-accepted-bid-adjustment with the modulator on the REJECTED outcome onsets and the
    same open readings. The paper's cluster (9 voxels) fails its own extent of 10, so T2 is the reading
    that yields it. Reproduced when, under T1 or T2, a cluster with a positive effect is found in the right putamen.
EOF
python tools/claims_check.py claims/martinez-saito-2019.yaml paper/10.1111-ejn.14492.txt; grep -n -i 'rather\|—' claims/martinez-saito-2019.yaml; git status --short; python - <<'E'
import yaml
c=yaml.safe_load(open('claims/martinez-saito-2019.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','expected','criterion')], sum(len(x.get('statistics',[])) for x in c))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/martinez-saito-2019.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("    value: 0.52\n    tolerance: 0.28\n","    value: 0.52\n    tolerance: 0.3245\n")
r("    P1 and P2 are run for DS; only under P1 or P2 does DS differ from a scaled pseudo-RPE. Reproduced\n","    M1 and M2, P1 and P2, P3 and P4 are run. Reproduced\n")
r("reported confidence interval, asymmetric about r, so the interval itself decides.","reported confidence interval, which is asymmetric about r, so the interval itself decides.")
open(p,'w').write(s)
E
python tools/claims_check.py claims/martinez-saito-2019.yaml paper/10.1111-ejn.14492.txt; ls -la scripts .idea | head; echo $TMPDIR; grep -n -o 'p = 6\*10.\{0,6\}\|p = 5.4\*10.\{0,6\}\|p = 4\*10.\{0,6\}' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/martinez-saito-2019.yaml` with 31 claims. It passes the schema, and the checker finds all 31 quotes word for word. It still exits non-zero on two p-values, 6e-08 and 5.4e-06. The paper prints these as "6*10 ‐8" and "5.4*10 ‐6", a form the checker does not parse; I confirmed both by reading.

**Text read**
- I read the version of record (PMC6899836): main text, Methods, Tables 1 to 4 and figure legends.
- The one supplement supplied is the peer-review file, which I read in full.
- I read the paper's code at commit 6c4b22a: the README and `src/` only. It has no fMRI code and no scripts for the behavioural statistics.
- I did not open the repository's behavioural tables, except that one command printed the column header line of `data/data.csv`. No criterion uses it.

**Counts**

| Item | Number |
|---|---|
| Claims | 31 |
| With quotes | 31 |
| With criteria | 31 |
| With statistics | 17 (28 entries) |
| With expected values | 12 |

**Details the paper leaves open, with the readings named**
- **Subjects:**
  - The Methods say 27, but the transaction counts and the ANOVA imply 47, and the correlations and Table 1 imply 29.
  - Readings: 27, 29, or every subject in the dataset.
- **Update rule of the best model:** the printed equation contradicts the paper's own account. Readings: the code's rule, or the rule as printed.
- **DS signal:** the sign of the pseudo-RPE, or accepted against rejected.
- **Z-scoring:** over all subjects pooled, or within subject.
- **DL compliance:**
  - It is never defined, so three readings are named.
  - The two conditional counts sum to 2015 trials, not the 2115 used for the overall rate.
- **Cluster extent:** the Methods set 10 voxels, but the tables list smaller clusters. Readings: 10 voxels, or no extent.
- **Behavioural measures:**
  - time variable in the mixed models
  - first-trial definition
  - profit average
  - handling of trials with no bid
- **fMRI choices:**
  - SPM orthogonalization
  - sign of the preferred bid value effect
  - direction of the Figure 4C contrast
  - model-comparison mask and pooling
  - ANOVA error term
  - GLM for Figure 6

Some decision rules are my own because the paper gives none, and each is marked as such in the file. They cover matching clusters by atlas label, skewness signs, simulated learning speed, the parietal t test and the anterior/posterior striatum split.

**Missing from the paper**
- **Pilot buyers:** no test is named for the claim that they behaved "indistinguishably", so it is marked `methods_underspecified`.
- **Striatal masks:** the manual masks are not in the sources I read, so atlas labels stand in as an assumption.
- **Files not supplied:** three of the four supporting files and the article PDF. Figures were read from legends only, and no claim rests on the missing files.
- **Dataset accession:** the paper cites OpenNeuro ds001966, while the registry lists ds003012. Someone should confirm these are the same data.

**One caution for the author:** the DL fits use probability densities and the RL fits use bin probabilities, which favours DL in the BIC comparison. The file asks for a corrected comparison as a variant.

## End of run

27 turns, 5 minutes, $2.64 at API prices, result: success.
