# aksenov-2026 · claims · run 48158516648

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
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

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -150; wc -l paper/*.txt; cat papers/datasets/aksenov-2026.yaml 2>/dev/null; grep -rl "001689" papers/ targets* 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuroimage.2025.121676.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/001689.yaml; python -c "
import json;d=json.load(open('targets/dandisets.json'))
items=d if isinstance(d,list) else d.get('dandisets',d)
for x in (items if isinstance(items,list) else items.values()):
  if '001689' in json.dumps(x)[:300]: print(json.dumps(x,indent=1)[:3000])
"
```

```
# Whether each paper DANDI:001689 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dandi
  id: 001689
date: '2026-12-08'
papers:
- doi: 10.1016/j.neuroimage.2025.121676
  relation: IsDescribedBy
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names DANDI:001689 and no other dataset.
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuroimage.2025.121676.txt",
 "offset": 266
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text has Methods, main legends, and Table 1. The supplement (Figures S1 to S4) is not under `paper/`. Next I'll read the linked code.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/eddoubov/AssessingChanceinNeuroVascularInteractions code && cd code && git log -1 --format='%H %ci' && find . -type f -not -path './.git/*' | head -100
```

```
cb6269caf76e87c9f0467ba35426e028364d6bb4 2025-09-18 13:54:39 -0500
./PO2_LFP_Data/rs_exp32.csv
./PO2_LFP_Data/rs_exp17.csv
./PO2_LFP_Data/rs_exp37.csv
./PO2_LFP_Data/rs_exp1.csv
./PO2_LFP_Data/rs_exp39.csv
./PO2_LFP_Data/rs_exp26.csv
./PO2_LFP_Data/rs_exp42.csv
./PO2_LFP_Data/rs_exp34.csv
./PO2_LFP_Data/rs_exp11.csv
./PO2_LFP_Data/rs_exp23.csv
./PO2_LFP_Data/rs_exp16.csv
./PO2_LFP_Data/rs_exp35.csv
./PO2_LFP_Data/rs_exp2.csv
./PO2_LFP_Data/rs_exp7.csv
./PO2_LFP_Data/README
./PO2_LFP_Data/rs_exp21.csv
./PO2_LFP_Data/rs_exp28.csv
./PO2_LFP_Data/rs_exp27.csv
./PO2_LFP_Data/rs_exp4.csv
[... 74 more lines not kept]
```

**Agent**

The repo also holds data CSVs; I'll read only the READMEs and the code, not the CSVs.

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat README PO2_LFP_Data/README PO2_SU_Data/README_PO2_SU; wc -l PaperCode/*; python - <<'E'
import json
for f in ["PaperCode/Bootstrap Testing Final.ipynb","PaperCode/Output_Bootstrap_Data_fin.ipynb"]:
    nb=json.load(open(f)); print("=====",f,len(nb['cells']))
    for i,c in enumerate(nb['cells']):
        print(f"--- cell {i} [{c['cell_type']}]"); print(''.join(c['source'])[:3000])
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
            if t: print(">>>",t[:1500])
E
```

```
<persisted-output>
Output too large (49.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a99c009e-e750-486c-9f68-9f8211730370/tool-results/bkkze4hjg.txt

Preview (first 2KB):
Description: This is the repository for experiments used in the paper. Folders "PO2_SU_Data" and "PO2_LFP_Data" contain the PO2/Single Unit and PO2/LFP data for all of the 43 experiments (the single unit folder contains an additional optogenetics experiments). The folder "PaperCode" contains all the code used for analysis and generation of figures. The folder "PTX_data" contains both PO2 and LFP data pertaining to the PTX experiments (LFP data was not needed for control experiments). Each folder has a seperate README file explaining the files in more detail. Surrogate data is available at the link: https://www.dropbox.com/scl/fo/4y7m8hesbbp41qr0s1an2/AOLfZx2d770P-YOidGFmT2c?rlkey=phzrhe2xuzecalxna0vfvynr7&st=gs2p3mvt&dl=0
Description: PO2 and LFP band data for all 43 resting state experiments. The LFP data is smoothed and normalized in accordance with the Methodology descriped in manuscript. Data has been detrended to remove any potential slow drift.

File names: Filenames consist of "[experiment type]_exp[experiment number].csv". Experiment type is either "rs" (resting state) or "opto" (optogenetics). Experiment number denotes the unique number identifier for each distinct experiment per each experiment type. Note that all LFP data is from resting state.

Data Format: The columns denote the time (in seconds), PO2 channel (A.u.), LFP band data (A.u.) for the first column, second column, and third column to the last column, respectively. LFP band data, in order, consists of the delta, theta, alpha, beta, gamma1, gamma2, and gamma3 bands, respectively. See Methods in paper for details on frequency binning for each band.
Description: PO2 and single unit data for all 43 resting state experiments. The single unit data is smoothed and normali
[... 4 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a99c009e-e750-486c-9f68-9f8211730370/tool-results/bkkze4hjg.txt"
}
```

```
1	Description: This is the repository for experiments used in the paper. Folders "PO2_SU_Data" and "PO2_LFP_Data" contain the PO2/Single Unit and PO2/LFP data for all of the 43 experiments (the single unit folder contains an additional optogenetics experiments). The folder "PaperCode" contains all the code used for analysis and generation of figures. The folder "PTX_data" contains both PO2 and LFP data pertaining to the PTX experiments (LFP data was not needed for control experiments). Each folder has a seperate README file explaining the files in more detail. Surrogate data is available at the link: https://www.dropbox.com/scl/fo/4y7m8hesbbp41qr0s1an2/AOLfZx2d770P-YOidGFmT2c?rlkey=phzrhe2xuzecalxna0vfvynr7&st=gs2p3mvt&dl=0
2	Description: PO2 and LFP band data for all 43 resting state experiments. The LFP data is smoothed and normalized in accordance with the Methodology descriped in manuscript. Data has been detrended to remove any potential slow drift.
3	
4	File names: Filenames consist of "[experiment type]_exp[experiment number].csv". Experiment type is either "rs" (resting state) or "opto" (optogenetics). Experiment number denotes the unique number identifier for each distinct experiment per each experiment type. Note that all LFP data is from resting state.
5	
6	Data Format: The columns denote the time (in seconds), PO2 channel (A.u.), LFP band data (A.u.) for the first column, second column, and third column to the last column, respectively. LFP band data, in order, consists of the delta, theta, alpha, beta, gamma1, gamma2, and gamma3 bands, respectively. See Methods in paper for details on frequency binning for each band.
7	Description: PO2 and single unit data for all 43 resting state experiments. The single unit data is smoothed and normalized in accordance with the Methodology descriped in manuscript. Data has been detrended to remove any potential slow drift.
8	
9	File names: Filenames consist of "[experiment type]_exp[experiment number].csv". Experiment
[... 1374 more lines not kept]
```

**Agent**

Code notes so far: the notebook's participation-index threshold is 0.3 while the Methods say 0.15, and the code uses N=100 surrogates for SI. I'll read the full core function and the helper module.

**Agent calls Bash**

```bash
cd $TMPDIR/code && python - <<'E'
import json
nb=json.load(open("PaperCode/Bootstrap Testing Final.ipynb"))
for i in [1,3]:
    print(f"--- cell {i}"); print(''.join(nb['cells'][i]['source']))
nb=json.load(open("PaperCode/Output_Bootstrap_Data_fin.ipynb"))
for i in [4,5]:
    print(f"--- out cell {i}"); print(''.join(nb['cells'][i]['source'])[2500:])
E
cat PaperCode/NeuronVasomotionFunc.py
```

```
--- cell 1
@ray.remote
def Coincidence_Distr(num_iter, des_num_neurons, rand_seed, PO2_ch, beg_ind, end_ind, alpha, 
                      lmbda, Tw, w, ma_w, max_tau, N, lasso, tl_alpha, smooth_files,
                      num_files, create_simulation, randomize, LFP_ind):    
    
    # Initialize Random Seed
    np.random.seed(rand_seed)
    
    print(num_iter)
    
    LFP_identifier = LFP_ind
    
    # Create list of lags
    tau_list = np.arange(max_tau+1)
    
    bs_sig_exp = np.zeros((num_iter,1))
    bs_score_mat = np.empty((num_iter, num_files, (end_ind-beg_ind) - Tw))
    bs_neuron_data_storage = np.empty((num_iter, num_files, Tw, des_num_neurons))
    bs_PO2_data_storage = np.empty((num_iter, num_files, Tw, 1))
[... 697 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && python - <<'E'
import json
nb=json.load(open("PaperCode/Bootstrap Testing Final.ipynb"))
s=''.join(nb['cells'][2]['source']); i=s.find('if create_simulation:\n                ## '); print(s[2500:])
E
python - <<'E'
from scipy.stats import binom
rows={'delta':(16,5.95,0.1384,1.14e-4),'theta':(8,4.25,0.110,0.0935),'alpha':(7,4.25,0.0988,0.127),'beta':(4,4.39,0.102,0.652),'g1':(6,4.63,0.108,0.316),'g2':(4,3.25,0.0756,0.411),'g3':(7,4.70,0.109,0.185),'SU':(15,None,0.124,6.53e-6)}
for k,(z,m,p,pv) in rows.items():
    print(k, 'mean/43=',m and round(m/43,4), 'P(>=z|MAP)=%.3g'%binom.sf(z-1,43,p), 'paper',pv)
E
```

```
Exit code 1
rons)
                    X = X[:, rand_inds_neur]
                
                if des_num_neurons == 1:
                    num_neurons = 1
                else:    
                    num_neurons = X.shape[1]
            
            T = temp_data_smooth[beg_ind:end_ind, 0]
            L = temp_data_smooth[beg_ind:end_ind, PO2_ch]

            # Standardize the data
            X_strd = (X - np.mean(X, axis = 0))/np.std(X, axis = 0)
            L_strd = (L - np.mean(L))/np.std(L)

            # Determine number of neurons
            m = num_neurons

            if create_simulation:
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
from math import comb
def sf(z,n,p): return sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(z,n+1))
rows={'delta':(16,5.95,0.1384,1.14e-4),'theta':(8,4.25,0.110,0.0935),'alpha':(7,4.25,0.0988,0.127),'beta':(4,4.39,0.102,0.652),'g1':(6,4.63,0.108,0.316),'g2':(4,3.25,0.0756,0.411),'g3':(7,4.70,0.109,0.185),'SU':(15,None,0.124,6.53e-6)}
for k,(z,m,p,pv) in rows.items():
    print(k, 'mean/43=',m and round(m/43,4), 'P(>=z|MAP)=%.3g'%sf(z,43,p), 'paper',pv)
E
```

```
delta mean/43= 0.1384 P(>=z|MAP)=0.000114 paper 0.000114
theta mean/43= 0.0988 P(>=z|MAP)=0.0943 paper 0.0935
alpha mean/43= 0.0988 P(>=z|MAP)=0.127 paper 0.127
beta mean/43= 0.1021 P(>=z|MAP)=0.651 paper 0.652
g1 mean/43= 0.1077 P(>=z|MAP)=0.318 paper 0.316
g2 mean/43= 0.0756 P(>=z|MAP)=0.411 paper 0.411
g3 mean/43= 0.1093 P(>=z|MAP)=0.183 paper 0.185
SU mean/43= None P(>=z|MAP)=0.000123 paper 6.53e-06
```

**Agent calls Bash**

```bash
python3 - <<'E'
from math import comb
def sf(z,n,p): return sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(z,n+1))
print('theta 0.110:', sf(8,43,0.110))
for z in range(14,20): print(z, sf(z,43,0.124))
lo,hi=0.0,0.124
for _ in range(60):
    m=(lo+hi)/2
    if sf(15,43,m)>6.53e-6: hi=m
    else: lo=m
print('p_null giving 6.53e-6 at z=15:',m, m*43)
E
```

```
theta 0.110: 0.09430199091901485
14 0.0004660422698848651
15 0.0001234936913132542
16 2.9749042261236444e-05
17 6.526908877346204e-06
18 1.3061391641267225e-06
19 2.386758488413593e-07
p_null giving 6.53e-6 at z=15: 0.09672924751796719 4.159357643272589
```

**Agent**

The printed 6.53e-6 equals P(Z ≥ 17) under p_null 0.124, so it does not match the stated z_obs of 15. I'll flag that in the claim. Next, the dataset's archive description.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def walk(x):
    if isinstance(x,dict):
        if any('001689' in str(v) for v in x.values() if not isinstance(v,(dict,list))): print(json.dumps(x,indent=1)[:4000]); return True
        for v in x.values():
            if walk(v): return True
    elif isinstance(x,list):
        for v in x:
            if walk(v): return True
walk(d)
E
grep -n -A8 "001689" targets/description_papers.yaml | head -30
```

```
{
 "dandiset": "001689",
 "name": "Assessing Chance in Neuro-Vascular Interactions",
 "published_version": "0.251225.2239",
 "asset_count": 86,
 "size_gb": 0.03,
 "data_standards": [
  "Neurodata Without Borders (NWB)"
 ],
 "species": [
  "Oryctolagus cuniculus - Rabbits"
 ],
 "approaches": [],
 "papers": [
  {
   "doi": "10.1016/j.neuroimage.2025.121676",
   "title": "Assessing chance in neuro-vascular interactions",
   "relation": "IsDescribedBy",
   "resource_type": null,
   "preprint": false,
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; grep -n "inferred\|open\|kind:" claims/*.yaml | awk -F: '{print $3}' | sort | uniq -c | sort -rn | head -20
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

[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"; grep -l "Details the paper leaves open, with the readings named" claims/*.yaml | head -2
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
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)[:4000])"; head -60 claims/bhogal-2017.yaml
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
[... 142 more lines not kept]
```

**Agent**

The Table 1 arithmetic and the code settle most of the method. I'm writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/aksenov-2026.yaml",
 "content": "# Claims for Aksenov, Doubovikov, Serdyukova, Gascoigne, Miller, Drobyshevsky & Linsenmeier,\n# \"Assessing chance in neuro-vascular interactions\", NeuroImage (2026), 121676, on DANDI:001689.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-08, protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the version of record, open access, as served by Europe PMC (PMC12863138, JATS\n# flattened to paper/10.1016-j.neuroimage.2025.121676.txt). Main text, Methods, Table 1 and\n# the legends of Figures 1 to 5. No PDF was supplied, so the figures were not seen. The\n# supplement (Figures S1 to S4, and the \"Supplement\" the Results cite for the Lasso\n# regression) is not under paper/ and was not read. Only one finding rests on it (Figure\n# S4, claim figs4-no-total-synchronization), and the main text states that finding; its\n# statistics are not in the main text.\n#\n# Code read: github.com/eddoubov/AssessingChanceinNeuroVascularInteractions, commit\n# cb6269caf76e87c9f0467ba35426e028364d6bb4 (2025-09-18), linked in the Data and code\n# availability statement. It holds PaperCode/NeuronVasomotionFunc.py (lag matrix, rolling\n# windows, AAFT surrogates through pyunicorn, the surrogate p-value, the CMA synchronization\n# index and participation index), \"Bootstrap Testing Final.ipynb\" (the rolling window\n# correlation and Lasso analysis for recorded and surrogate experiments, single units and\n# LFP bands) and \"Output_Bootstrap_Data_fin.ipynb\" (counts of Bonferroni-correlated\n# experiments, SI and participation clusters, outputs to CSV). The repository also holds\n# processed data CSVs (not opened). It has no code for the MAP estimate, the binomial\n# p-values, the paired t-tests or the MUA model of Figure 4. What the code fixes, where the\n# Methods are silent:\n#   - Lags are 0 to 10 samples (0 to 5 s at 2 Hz); the neuron or band series leads PO2\n#     (PO2 at t against the unit at t - lag). The correlation kept for a window is the signed\n#     maximum over lags (argmax, not the largest absolute value).\n#   - Windows are 240 samples stepped by 1 sample, over samples 0 to 1200 for single units\n#     and 0 to 1190 for LFP bands. Each window is z-scored before the correlation.\n#   - The window's Lasso uses the lag-shifted units (each at the lag of its maximum\n#     correlation) plus a constant column, sklearn Lasso(alpha=0.1); R is the square root of\n#     the fit's R-squared.\n#   - The p-value of a correlation is computed at the experiment's best-fit window (largest\n#     Lasso R): 1000 pairs of AAFT surrogates of that window's z-scored unit and PO2 series,\n#     each giving the maximum correlation over the same lags; p is two-sided from the z-score\n#     of the observed value against the mean and SD of this null. An experiment is\n#     Bonferroni-correlated when any unit has p < 0.05/M (M its units) or, for an LFP band,\n#     p < 0.05/7.\n#   - Surrogate experiments draw one of the 43 experiments at random with replacement, make\n#     AAFT surrogates of the whole PO2 series and of the whole unit (or band) series, and run\n#     the same analysis, 100 iterations of 43. For single units the run used the Cholesky\n#     version, which in each window whitens the surrogate units and imposes the correlation\n#     matrix of the recorded units in the same window.\n#   - The SI is computed with 100 AAFT surrogates of the window's units, each smoothed with a\n#     6-point moving average; the eigenvalue threshold uses K = z(1 - a/2) with a = 0.05/M\n#     passed in and divided by M again inside CMA_Sync (0.05/M^2 in effect).\n#   - The participation threshold in the output notebook is 0.3.\n# The arithmetic of Table 1 confirms the Methods' Bayesian step. Each MAP equals the mean\n# surrogate count divided by 43 (for example 5.95/43 = 0.1384), which is the MAP of the\n# posterior Beta(1 + sum z, 1 + sum (43 - z)) under the uniform prior with sequential\n# updating, and each LFP p-value equals P(Binomial(43, MAP) >= recorded count) to the\n# printed precision. The single-unit p-value does not match. With p_null 0.124 and 15 of 43,\n# P(Z >= 15) is 1.2e-4. The printed 6.53e-6 equals P(Z >= 17).\n#\n# Data the paper used: 11 female Dutch-belted rabbits, awake and head restrained, a bundle of\n# four microwires in whisker barrel (somatosensory) cortex, layer IV. 43 resting state\n# experiments of 10 min each. Per experiment, tissue PO2 (one microwire polarized to -0.7 V,\n# digitized at 20 Hz), single units (spike sorted with KlustaKwik in SpikeSort 3D; 638\n# neurons in total) and LFP (1 to 150 Hz). Processing (Methods, Data processing and LFP band\n# data analysis): signals normalized, outliers beyond 5 SD filtered, single units and PO2\n# brought to 2 Hz by linear interpolation, PO2 and unit series smoothed with a 6-point moving\n# average, PO2 detrended by OLS. LFP resampled to 200 Hz, integrated power in delta 0-4 Hz,\n# theta 4-7 Hz, alpha 8-15 Hz, beta 16-31 Hz, gamma1 30-50 Hz, gamma2 50-80 Hz and gamma3\n# 80-100 Hz from a spectrogram with 2 s windows and 1.995 s overlap, z-scored. The code\n# repository's README describes its CSVs as these processed 2 Hz series (PO2 and single\n# units; PO2 and the seven bands) for the 43 experiments; the dandiset (86 NWB assets, 0.03\n# GB) is described as the data for reproducing this paper's analysis. Whether it holds the\n# processed series, the raw signals, or MUA is the author's to find. Supplementary\n# stimulation data (Figure S2) are not part of the claims.\n#\n# Details the paper leaves open, with the readings named in the criteria:\n#   - W, the window that defines a Bonferroni-correlated single-unit experiment. The Methods\n#     say the Lasso best-fit window \"is not used to define Bonferroni-correlated\n#     experiments\", which \"are based solely on the rolling window correlation matrix\", and\n#     define z_obs as experiments with a significant neuron \"during a specific time window\".\n#     The code tests each unit only at the Lasso best-fit window. Readings: (W-a) the code,\n#     the best-fit window only; (W-b) the Methods text, any window of the rolling matrix P'\n#     with its own surrogate p-value, Bonferroni over the M units. The Methods come first,\n#     so W-b is the main reading and W-a the code's variant; both are run, with the\n#     surrogate experiments run the same way. For LFP bands the Methods fix the best-fit\n#     window by Lasso R (LFP band data analysis), so W does not arise.\n#   - S, the size of surrogate single-unit experiments. Methods, \"at most 15 surrogate\n#     single units\", all of them when the drawn experiment has 15 or fewer. The code skips a\n#     draw with fewer than 15 units (it counts as not significant). Readings: (S-a) the\n#     Methods; (S-b) the code.\n#   - L, the Lasso penalty. The Methods write the objective as (1/N)||y - Xb||^2 + lambda\n#     ||b||_1 with lambda 0.1; the code uses sklearn's (1/2N)||y - Xb||^2 + alpha ||b||_1\n#     with alpha 0.1. Readings: (L-a) the Methods' objective (sklearn alpha 0.05); (L-b) the\n#     code (sklearn alpha 0.1). The code adds a constant column; with z-scored series it\n#     has no effect.\n#   - K, the SI significance threshold (Eq. 2). Methods, \"the z-score value corresponding to\n#     a 5 % Bonferroni significance level\", and the null from 1000 surrogates (Surrogate\n#     testing for p-values, \"we always set I = 1000\"). Code, 0.05/M^2 two-sided and 100\n#     surrogates. Readings: (K-a) 0.05/M two-sided, 1000 surrogates; (K-b) the code.\n#   - P, the participation threshold. Methods and Results, PI greater than 0.15; the output\n#     notebook, 0.3. Readings: (P-a) 0.15, the main reading; (P-b) 0.3, the code's variant.\n#   - Preprocessing, only if the dataset holds unprocessed signals. The 5 SD outlier filter\n#     can be read as (a) samples beyond 5 SD removed and interpolated or (b) clipped at 5 SD;\n#     the moving average is taken as trailing, as in the code's smooth_mat.\n#   - Random seeds of the surrogates, a standard choice that cannot change the outcome\n#     beyond the sampling spread the tolerances allow.\nschema_version: 2\npaper: doi:10.1016/j.neuroimage.2025.121676\nclaims:\n- id: su-neuron-count\n  statement: 638 single neurons were recorded across the 43 resting state experiments.\n  source: Results, Genuine and random correlations between neuronal activity and PO2,\n    paragraph 1; Methods, Data processing\n  quote: We recorded 638 neurons, with an average firing rate similar to previous studies in\n    awake rabbits\n  expected:\n  - quantity: single units over the 43 experiments\n    value: 638\n    tolerance: 63.8\n  - quantity: resting state experiments of 10 min\n    value: 43\n    tolerance: 0\n  criterion: Count of sorted single units over all 43 resting state experiments. The\n    experiment count is exact, since every surrogate test is built on N_E = 43 (Methods,\n    Surrogate testing for Bonferroni correlated experiments).\n- id: su-bonferroni-experiments\n  statement: 15 of the 43 recorded experiments are Bonferroni-correlated (at least one\n    single unit correlated with PO2 beyond the surrogate null after Bonferroni correction);\n    surrogate experiments give about 5 by chance, p_null is estimated at 0.124, and 15 is\n    very unlikely under the binomial null.\n  source: Results, Genuine and random correlations between neuronal activity and PO2,\n    paragraph 3; Methods, Surrogate testing for Bonferroni correlated experiments,\n    paragraph 4; Figure 2E and 2F\n  quote: In our surrogate analysis of 43 experiments, we found that, on average, about 5\n    surrogate experiments showed significant correlation by chance alone ... Bayesian\n    analysis converged to estimate the probability of chance correlations ( p null ) at 0.124\n    ... The likelihood of observing 15 significant experiments in our recorded data,\n    according to a binomial distribution, was very low p = 6.53 × 10 - 6\n  statistics:\n  - test: one-sided binomial test, P(Z_null >= z_obs) with Z_null ~ B(43, p_null), p_null\n      the MAP from 100 iterations of 43 surrogate experiments\n    p: 6.53e-6\n    n: 43 experiments, 15 Bonferroni-correlated\n  expected:\n  - quantity: Bonferroni-correlated recorded experiments, of 43\n    value: 15\n    tolerance: 1.5\n  - quantity: mean Bonferroni-correlated surrogate experiments per iteration of 43\n    value: 5\n    tolerance: 0.5\n  - quantity: MAP estimate of p_null\n    value: 0.124\n    tolerance: 0.0124\n  criterion: Method from the Methods (Rolling window correlation analysis; Surrogate testing\n    for p-values; Surrogate testing for Bonferroni correlated experiments; Simulation of\n    neuronal synchronization) and the code. Per unit and window, the signed maximum Pearson\n    correlation with PO2 over lags of 0 to 5 s; its p-value two-sided from 1000 AAFT\n    surrogate pairs; Bonferroni at 0.05/M. Under readings W-a and W-b (header), each with S-a\n    and S-b for the surrogate experiments (Cholesky-synchronized units, 100 iterations of 43,\n    experiments drawn with replacement) and L-a and L-b where the best-fit window is used.\n    p_null is the MAP of the sequentially updated Beta posterior from a uniform prior (the\n    sum of surrogate counts over 4300), and p is P(B(43, p_null) >= z_obs). Reproduced when,\n    under one reading, the three values are within tolerance and p < 0.05. Partially\n    reproduced when p < 0.05 but a value is out of tolerance. The printed p (6.53e-6) is not\n    a target. It does not follow from 15 and 0.124 (which give 1.2e-4; it equals the\n    probability of 17 or more), so the p computed from the counts found is reported beside\n    it.\n- id: su-significant-neurons\n  statement: 20 of the 638 neurons were significantly correlated with PO2 after correction\n    for multiple comparisons, and these periods of correlation took about 10% of the\n    recording time.\n  source: Results, Genuine and random correlations between neuronal activity and PO2,\n    paragraph 1\n  quote: Out of these, 20 neurons showed significant correlation with PO2 after correcting\n    for multiple comparisons. These periods of correlation accounted for about 10 % of the\n    total recording time.\n  depends_on:\n  - su-bonferroni-experiments\n  expected:\n  - quantity: Bonferroni-significant neurons\n    value: 20\n    tolerance: 2\n  - quantity: fraction of total recording time in periods of significant correlation\n    value: 0.10\n    tolerance: 0.01\n  criterion: Same test as su-bonferroni-experiments. Neurons are counted under W-a (units\n    with p < 0.05/M at their experiment's best-fit window) and W-b (units with p < 0.05/M in\n    any window). The paper does not say how the time fraction is measured. Readings, (a)\n    under W-b, the union over experiments of the time covered by windows in which any unit\n    is significant, over the 430 min recorded; (b) under W-b, the number of windows with\n    any significant unit over all windows; (c) under W-a, the time covered by the 2 min\n    best-fit windows of the Bonferroni-correlated experiments over 430 min (15 such windows\n    give 7%). Reproduced when, under one reading, both values are within tolerance;\n    partially reproduced when only the neuron count is.\n- id: fig2ab-example-correlations\n  statement: Example recorded neurons reach correlations with PO2 of r = 0.53 (an irregular\n    neuron) and r = 0.42 (a relatively regular neuron, rare in the data).\n  source: Figure 2A and 2B legend; Results, Genuine and random correlations between\n    neuronal activity and PO2, paragraph 2\n  quote: A and B show examples of experimental data with high correlations between PO 2 and\n    single units ( r = 0.53 , r = 0.42 , respectively)\n  depends_on:\n  - su-bonferroni-experiments\n  expected:\n  - quantity: correlation, example of Figure 2A\n    value: 0.53\n    tolerance: 0.053\n  - quantity: correlation, example of Figure 2B\n    value: 0.42\n    tolerance: 0.042\n  criterion: The legend does not name the experiments. Among the Bonferroni-significant\n    neurons of su-significant-neurons (under W-a, then W-b), the correlations at their\n    significant window, signed maximum over lags of 0 to 5 s. Reproduced when at least one\n    neuron falls within each tolerance. Which neuron is regular cannot be checked from the\n    text.\n- id: lfp-delta-exceeds-chance\n  statement: For the delta band (0 to 4 Hz), 16 of 43 recorded experiments are\n    Bonferroni-correlated with PO2 against 5.95 +/- 2.46 in surrogate experiments; the MAP\n    estimate of p_null is 0.1384 and p = 1.14e-4, significant at the Bonferroni level. Delta\n    is the only band above chance.\n  source: Table 1, Delta row; Results, Genuine and random correlations between LFP and PO2,\n    paragraph 3; Figure 1C and 1D\n  quote: These results indicate that the number of Bonferroni correlated experiments from our\n    actual recordings for every band, with the exception of the delta band, is too low to\n    conclude a statistically significant relationship to PO 2\n  statistics:\n  - test: one-sided binomial test, P(Z_null >= z_obs) with Z_null ~ B(43, MAP of p_null)\n    p: 1.14e-4\n    corrected: Bonferroni (\"significance at the Bonferroni level\", Table 1 footnote)\n    n: 43 experiments, 16 Bonferroni-correlated\n  expected:\n  - quantity: Bonferroni-correlated recorded experiments, delta\n    value: 16\n    tolerance: 1.6\n  - quantity: mean Bonferroni-correlated surrogate experiments, delta\n    value: 5.95\n    tolerance: 2.46\n    unit: experiments of 43\n  - quantity: MAP estimate of p_null, delta\n    value: 0.1384\n    tolerance: 0.0572\n  criterion: Method from the Methods (LFP band data analysis; Surrogate testing for\n    Bonferroni correlated experiments) and the code. Per experiment, the band's best 2 min\n    window is the one with the largest Lasso R of PO2 on the lag-shifted band (L-a and L-b);\n    there the signed maximum correlation over lags of 0 to 5 s is tested against 1000 AAFT\n    surrogate pairs, two-sided, at 0.05/7. Surrogate experiments draw experiments with\n    replacement, make AAFT surrogates of the whole PO2 and band series and apply the same\n    best-window selection, 100 iterations of 43. MAP and p as in su-bonferroni-experiments.\n    The tolerance of the surrogate mean is the SD Table 1 gives, and that of the MAP is the\n    same SD over 43. Reproduced when the three values are within tolerance and p < 0.05/7\n    (0.0071; the Bonferroni level over the seven bands). Partially reproduced when p <\n    0.05/7 but a value is out of tolerance.\n- id: lfp-theta-not-above-chance\n  statement: For the theta band (4 to 7 Hz), 8 of 43 recorded experiments are\n    Bonferroni-correlated against 4.25 +/- 1.75 in surrogates (MAP of p_null 0.110), p =\n    0.0935, not significant.\n  source: Table 1, Theta row; Results, Genuine and random correlations between LFP and PO2,\n    paragraph 3\n  quote: These results indicate that the number of Bonferroni correlated experiments from our\n    actual recordings for every band, with the exception of the delta band, is too low to\n    conclude a statistically significant relationship to PO 2\n  statistics:\n  - test: one-sided binomial test, P(Z_null >= z_obs) with Z_null ~ B(43, MAP of p_null)\n    p: 0.0935\n    n: 43 experiments, 8 Bonferroni-correlated\n  expected:\n  - quantity: Bonferroni-correlated recorded experiments, theta\n    value: 8\n    tolerance: 0.8\n  - quantity: mean Bonferroni-correlated surrogate experiments, theta\n    value: 4.25\n    tolerance: 1.75\n    unit: experiments of 43\n  criterion: A claim of absence, judged on the paper's test as in lfp-delta-exceeds-chance.\n    Reproduced when the binomial p is not below 0.05/7; not reproduced when it is. The\n    counts and the MAP are reported either way. Table 1 prints a MAP of 0.110 for theta,\n    which does not equal 4.25/43 (0.0988, the alpha row's value); both give p near 0.094, so\n    the MAP is reported and not used as a target.\n- id: lfp-alpha-not-above-chance\n  statement: For the alpha band (8 to 15 Hz), 7 of 43 recorded experiments are\n    Bonferroni-correlated against 4.25 +/- 1.75 in surrogates (MAP of p_null 0.0988), p =\n    0.127, not significant.\n  source: Table 1, Alpha row; Results, Genuine and random correlations between LFP and PO2,\n    paragraph 3\n  quote: These results indicate that the number of Bonferroni correlated experiments from our\n    actual recordings for every band, with the exception of the delta band, is too low to\n    conclude a statistically significant relationship to PO 2\n  statistics:\n  - test: one-sided binomial test, P(Z_null >= z_obs) with Z_null ~ B(43, MAP of p_null)\n    p: 0.127\n    n: 43 experiments, 7 Bonferroni-correlated\n  expected:\n  - quantity: Bonferroni-correlated recorded experiments, alpha\n    value: 7\n    tolerance: 0.7\n  - quantity: mean Bonferroni-correlated surrogate experiments, alpha\n    value: 4.25\n    tolerance: 1.75\n    unit: experiments of 43\n  - quantity: MAP estimate of p_null, alpha\n    value: 0.0988\n    tolerance: 0.0407\n  criterion: A claim of absence, judged on the paper's test as in lfp-delta-exceeds-chance.\n    Reproduced when the binomial p is not below 0.05/7; not reproduced when it is. The\n    counts are reported either way.\n- id: lfp-beta-not-above-chance\n  statement: For the beta band (16 to 31 Hz), 4 of 43 recorded experiments are\n    Bonferroni-correlated against 4.39 +/- 1.95 in surrogates (MAP of p_null 0.102), p =\n    0.652, not significant.\n  source: Table 1, Beta row; Results, Genuine and random correlations between LFP and PO2,\n    paragraph 3\n  quote: These results indicate that the number of Bonferroni correlated experiments from our\n    actual recordings for every band, with the exception of the delta band, is too low to\n    conclude a statistically significant relationship to PO 2\n  statistics:\n  - test: one-sided binomial test, P(Z_null >= z_obs) with Z_null ~ B(43, MAP of p_null)\n    p: 0.652\n    n: 43 experiments, 4 Bonferroni-correlated\n  expected:\n  - quantity: Bonferroni-correlated recorded experiments, beta\n    value: 4\n    tolerance: 0.4\n  - quantity: mean Bonferroni-correlated surrogate experiments, beta\n    value: 4.39\n    tolerance: 1.95\n    unit: experiments of 43\n  - quantity: MAP estimate of p_null, beta\n    value: 0.102\n    tolerance: 0.0453\n  criterion: A claim of absence, judged on the paper's test as in lfp-delta-exceeds-chance.\n    Reproduced when the binomial p is not below 0.05/7; not reproduced when it is. The\n    counts are reported either way.\n- id: lfp-gamma1-not-above-chance\n  statement: For the gamma 1 band (30 to 50 Hz), 6 of 43 recorded experiments are\n    Bonferroni-correlated against 4.63 +/- 2.24 in surrogates (MAP of p_null 0.108), p =\n    0.316, not significant.\n  source: Table 1, Gamma 1 row; Results, Genuine and random correlations between LFP and\n    PO2, paragraph 3\n  quote: These results indicate that the number of Bonferroni correlated experiments from our\n    actual recordings for every band, with the exception of the delta band, is too low to\n    conclude a statistically significant relationship to PO 2\n  statistics:\n  - test: one-sided binomial test, P(Z_null >= z_obs) with Z_null ~ B(43, MAP of p_null)\n    p: 0.316\n    n: 43 experiments, 6 Bonferroni-correlated\n  expected:\n  - quantity: Bonferroni-correlated recorded experiments, gamma 1\n    value: 6\n    tolerance: 0.6\n  - quantity: mean Bonferroni-correlated surrogate experiments, gamma 1\n    value: 4.63\n    tolerance: 2.24\n    unit: experiments of 43\n  - quantity: MAP estimate of p_null, gamma 1\n    value: 0.108\n    tolerance: 0.0521\n  criterion: A claim of absence, judged on the paper's test as in lfp-delta-exceeds-chance.\n    Reproduced when the binomial p is not below 0.05/7; not reproduced when it is. The\n    counts are reported either way.\n- id: lfp-gamma2-not-above-chance\n  statement: For the gamma 2 band (50 to 80 Hz), 4 of 43 recorded experiments are\n    Bonferroni-correlated against 3.25 +/- 1.67 in surrogates (MAP of p_null 0.0756), p =\n    0.411, not significant.\n  source: Table 1, Gamma 2 row; Results, Genuine and random correlations between LFP and\n    PO2, paragraph 3\n  quote: These results indicate that the number of Bonferroni correlated experiments from our\n    actual recordings for every band, with the exception of the delta band, is too low to\n    conclude a statistically significant relationship to PO 2\n  statistics:\n  - test: one-sided binomial test, P(Z_null >= z_obs) with Z_null ~ B(43, MAP of p_null)\n    p: 0.411\n    n: 43 experiments, 4 Bonferroni-correlated\n  expected:\n  - quantity: Bonferroni-correlated recorded experiments, gamma 2\n    value: 4\n    tolerance: 0.4\n  - quantity: mean Bonferroni-correlated surrogate experiments, gamma 2\n    value: 3.25\n    tolerance: 1.67\n    unit: experiments of 43\n  - quantity: MAP estimate of p_null, gamma 2\n    value: 0.0756\n    tolerance: 0.0388\n  criterion: A claim of absence, judged on the paper's test as in lfp-delta-exceeds-chance.\n    Reproduced when the binomial p is not below 0.05/7; not reproduced when it is. The\n    counts are reported either way.\n- id: lfp-gamma3-not-above-chance\n  statement: For the gamma 3 band (80 to 100 Hz), 7 of 43 recorded experiments are\n    Bonferroni-correlated against 4.70 +/- 2.09 in surrogates (MAP of p_null 0.109), p =\n    0.185, not significant.\n  source: Table 1, Gamma 3 row; Results, Genuine and random correlations between LFP and\n    PO2, paragraph 3\n  quote: These results indicate that the number of Bonferroni correlated experiments from our\n    actual recordings for every band, with the exception of the delta band, is too low to\n    conclude a statistically significant relationship to PO 2\n  statistics:\n  - test: one-sided binomial test, P(Z_null >= z_obs) with Z_null ~ B(43, MAP of p_null)\n    p: 0.185\n    n: 43 experiments, 7 Bonferroni-correlated\n  expected:\n  - quantity: Bonferroni-correlated recorded experiments, gamma 3\n    value: 7\n    tolerance: 0.7\n  - quantity: mean Bonferroni-correlated surrogate experiments, gamma 3\n    value: 4.70\n    tolerance: 2.09\n    unit: experiments of 43\n  - quantity: MAP estimate of p_null, gamma 3\n    value: 0.109\n    tolerance: 0.0486\n  criterion: A claim of absence, judged on the paper's test as in lfp-delta-exceeds-chance.\n    Reproduced when the binomial p is not below 0.05/7; not reproduced when it is. The\n    counts are reported either way.\n- id: fig1b-surrogates-correlate-every-band\n  statement: Independently generated surrogate LFP and PO2 series, analysed like the\n    recorded data, give Bonferroni-significant correlations in every LFP band.\n  source: Results, Genuine and random correlations between LFP and PO2, paragraph 1; Figure\n    1B\n  quote: Creating surrogates for all 43 experiments and applying the same correlation\n    analysis methodology that we did for our recorded experimental data revealed that\n    multiple correlations existed between our surrogate LFP and PO 2 data across every band\n    of interest\n  criterion: The surrogate experiments of lfp-delta-exceeds-chance, for each of the seven\n    bands. Reproduced when every band has Bonferroni-correlated surrogate experiments (p <\n    0.05/7) in at least half of the 100 iterations, as means of 3.25 to 5.95 per 43\n    (Table 1) imply. The per-band mean is reported.\n- id: fig1c-delta-surrogate-histogram\n  statement: In the delta band, about 22% of the 100 surrogate iterations contain exactly 5\n    Bonferroni-correlated surrogate experiments, and the histogram follows the binomial with\n    the MAP p_null.\n  source: Figure 1C legend\n  quote: For example, around 22 % (0.22,Y axis) of the total number of iterations include 5\n    Bonferroni correlated cases (X axis) for the delta band\n  depends_on:\n  - lfp-delta-exceeds-chance\n  expected:\n  - quantity: fraction of iterations with 5 Bonferroni-correlated surrogate experiments,\n      delta\n    value: 0.22\n    tolerance: 0.041\n  criterion: From the delta surrogate iterations of lfp-delta-exceeds-chance. The tolerance\n    is the sampling SE of a proportion of 0.22 over 100 iterations (0.041), wider than 10%\n    of the value because the paper's own value is one draw of 100 iterations. The binomial\n    B(43, MAP) probability of 5 is reported beside it (the red line of Figure 1C).\n- id: figs4-no-total-synchronization\n  statement: In the Bonferroni-correlated experiments, the synchronization index of single\n    units does not differ between the window of best Lasso fit to PO2 and the window of\n    weakest fit; correlated periods are not periods of total synchronization.\n  source: Results, Total neuronal synchronization and aggregated single unit activity,\n    paragraph 3; Figure S4A and S4B (supplement, not read); Methods, Statistical test for\n    total synchronization\n  quote: We analyzed the distribution of synchronization index values ( Li et al., 2007 ) and\n    found no significant difference between periods of high vs. low correlation between\n    single units and PO 2 ( Figure S4A and S4B )\n  depends_on:\n  - su-bonferroni-experiments\n  criterion: A claim of absence, judged on the paper's test (Methods, Statistical test for\n    total synchronization). For each of the Bonferroni-correlated experiments (15 in the\n    paper; the set found under W-a, and under W-b as a variant), the Lasso R of PO2 on all\n    lag-shifted units in every window (L-a and L-b), and the SI (Eq. 2, all units, K-a and\n    K-b) at the windows of maximal and minimal R. Paired t-test of the two SI values over\n    the experiments. Reproduced when p > 0.05 under each reading run; not reproduced when p\n    <= 0.05 with SI higher at the best-fit window. The mean SI at both windows and the p are\n    reported. The supplement's statistics were not read.\n- id: fig3-bulk-activity-does-not-track-po2\n  statement: In example experiments where single neurons are correlated with PO2 (one\n    positively, with 15 recorded units; one negatively, with a single Bonferroni-correlated\n    neuron), the averaged single-unit activity and the multi-unit activity are not\n    correlated with PO2.\n  source: Figure 3 legend; Results, Total neuronal synchronization and aggregated single\n    unit activity, paragraph 5\n  quote: Activity of certain single neurons is positively correlated to PO 2 (A) whereas\n    averaged single unit activity (B) or multi-unit activity (MUA) (C) are not\n  depends_on:\n  - su-bonferroni-experiments\n  criterion: The paper gives no test for this. The measure that fits its Methods is the\n    same surrogate test as for a unit (signed maximum correlation over lags of 0 to 5 s,\n    1000 AAFT surrogate pairs, two-sided) applied to the mean of all z-scored units (and to\n    MUA if the dataset holds it) at the experiment's best-fit window, at p < 0.05. The two\n    experiments are not named. Readings, (a) the Bonferroni-correlated experiment with 15\n    units and a positive significant neuron, and the one with exactly one significant\n    neuron, negatively correlated (when either is not unique, all candidates); (b) every\n    Bonferroni-correlated experiment, as the Results generalize (\"bulk measures such as MUA\n    and mean SU perform poorly in predicting PO 2\"). Reproduced when the mean (and MUA)\n    is not significant in both examples under (a), or in at least half of the experiments\n    under (b), while their significant neuron is. The correlations are reported.\n- id: fig4-mua-model-synchrony-needed\n  statement: In a model MUA built from 90 surrogate units with random weights, a reference\n    unit reaches a correlation of 0.6 with MUA only when at least 30% of neurons are\n    partially synchronized (rho = 0.5); when 25% of the synchronized neurons are negatively\n    correlated with the other 75%, at least 50% must be synchronized.\n  source: Figure 4 legend; Methods, MUA analysis\n  quote: found that at least 30 % of neurons should be partially synchronized neurons to have\n    0.6 correlation between MUA and a reference single unit ... The model showed that in the\n    case of partial synchronization, at least 50 % of neurons should be synchronized to get\n    0.6 correlation between MUA and the reference single unit\n  expected:\n  - quantity: fraction of 90 units partially synchronized (rho 0.5, all positive) for a\n      correlation of 0.6\n    value: 0.30\n    tolerance: 0.03\n  - quantity: fraction synchronized (rho 0.5, 75% positive and 25% negative) for a\n      correlation of 0.6\n    value: 0.50\n    tolerance: 0.05\n  criterion: Method from the Methods (MUA analysis). Q = 90 surrogate units, each an AAFT\n    surrogate of a randomly drawn unit of the experiment in one 2 min window; MUA = sum of\n    the units weighted by U[0,1] draws; a sample of increasing size synchronized with\n    Cholesky decomposition to pairwise correlation 0.5 (for rho = 1, set equal to the\n    reference unit); 1000 iterations per size, mean Pearson correlation of the reference\n    unit with MUA. For the mixed case, the synchronized sample split into 75% and 25% with\n    +0.5 within each part and -0.5 between them, the reference unit in the 75% part (the\n    paper does not give the within and between correlations; this is the one valid matrix\n    its words describe). The threshold is the smallest synchronized fraction whose mean\n    correlation reaches 0.6. The experiment and window are open. Readings, (a) the best-fit\n    window of the Figure 3A experiment (15 units, see fig3-bulk-activity-does-not-track-po2);\n    (b) the best-fit window of every Bonferroni-correlated experiment, the median threshold.\n    Reproduced when both thresholds are within tolerance under one reading; partially when\n    one is.\n- id: fig5i-participating-clusters-predict-po2\n  statement: Across the Bonferroni-correlated experiments, Lasso regression of PO2 on the\n    neurons of the participating cluster (participation index above 0.15) explains PO2\n    significantly better than regression on the non-participating neurons.\n  source: Figure 5I and its legend; Results, Limited synchronization reveals effect of\n    single unit activity on PO2, paragraph 5; Methods, Statistical test for limited\n    synchronization\n  quote: Generalizing these results to all Bonferroni correlated experiments, Lasso\n    regression on participating clusters showed significantly higher explanatory power\n    compared to non-participating clusters ( Fig. 5I )\n  statistics:\n  - test: comparison of Fisher's Z-transformed regression R, participating against\n      non-participating clusters (paired t-test, Methods)\n    p: 0.0009\n    p_relation: <\n    n: Bonferroni-correlated experiments (15)\n  depends_on:\n  - su-bonferroni-experiments\n  criterion: Method from the Methods (Single unit synchronization index; Statistical test\n    for limited synchronization) and the Figure 5 legend. In each Bonferroni-correlated\n    experiment, at the best-fit window, PI_i = lambda_1 v_i1^2 from the eigen-decomposition\n    of the units' correlation matrix; the participating cluster is the units with PI above\n    the threshold (P-a 0.15, P-b 0.3), the rest non-participating. Lasso of PO2 on each\n    cluster's lag-shifted units (L-a and L-b), R the square root of R-squared, Fisher's Z\n    (arctanh R), paired t-test between clusters. An experiment with an empty cluster is open.\n    Readings, (i) it is left out; (ii) the empty cluster's R is 0. Reproduced when, under\n    one reading, R is higher for participating clusters with p < 0.05; partially when\n    higher but p >= 0.05. The p is reported against the paper's p < 0.0009.\n- id: fig5-example-clusters-fit-better\n  statement: In the two Figure 3 experiments, one with positive and one with mainly negative\n    correlations, Lasso regression on the neurons of the participating cluster fits PO2\n    better, during periods of high synchronization.\n  source: Figure 5A to 5H legend; Results, Limited synchronization reveals effect of single\n    unit activity on PO2, paragraphs 3 and 4\n  quote: Both examples of positive (A-D) and negative (E-H) correlation between single\n    neurons and PO 2 show a better fit for PO 2 after Lasso regression was applied to\n    neurons selected based on their participating clusters (PC)\n  depends_on:\n  - fig3-bulk-activity-does-not-track-po2\n  - fig5i-participating-clusters-predict-po2\n  criterion: The experiments of fig3-bulk-activity-does-not-track-po2, reading (a). The\n    paper does not say what the fit is better than. Readings, (a) the Lasso R of the\n    participating cluster exceeds the absolute correlation of the best single\n    Bonferroni-correlated neuron at the best-fit window (Figure 3A and 3G, which Figure 5\n    uses \"for comparison\"); (b) it exceeds the Lasso R of the non-participating cluster.\n    Participating cluster and Lasso as in fig5i-participating-clusters-predict-po2 (P-a and\n    P-b, L-a and L-b). Reproduced when both examples hold under one reading; partially when\n    one does. The SI at the best-fit window is reported.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/aksenov-2026.yaml paper/10.1016-j.neuroimage.2025.121676.txt; grep -n "—\|rather" claims/aksenov-2026.yaml; grep -nE "^[^#]*[^\"']: [^|>]*: " claims/aksenov-2026.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import yaml
d=yaml.safe_load(open('claims/aksenov-2026.yaml'))
def w(x,p=''):
    if isinstance(x,dict): [w(v,p+'/'+str(k)) for k,v in x.items()]
    elif isinstance(x,list): [w(v,p) for v in x]
    elif isinstance(x,str) and ': ' in x: print(p,x[:80])
w(d)
for c in d['claims']: print(c['id'], c.get('p_relation'), [s.get('p_relation') for s in c.get('statistics',[])])
" | head -30
```

```
su-neuron-count None []
su-bonferroni-experiments None [None]
su-significant-neurons None []
fig2ab-example-correlations None []
lfp-delta-exceeds-chance None [None]
lfp-theta-not-above-chance None [None]
lfp-alpha-not-above-chance None [None]
lfp-beta-not-above-chance None [None]
lfp-gamma1-not-above-chance None [None]
lfp-gamma2-not-above-chance None [None]
lfp-gamma3-not-above-chance None [None]
fig1b-surrogates-correlate-every-band None []
fig1c-delta-surrogate-histogram None []
figs4-no-total-synchronization None []
fig3-bulk-activity-does-not-track-po2 None []
fig4-mua-model-synchrony-needed None []
fig5i-participating-clusters-predict-po2 None ['<']
fig5-example-clusters-fit-better None []
```

**Agent calls Bash**

```bash
git status --short
```

```
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? claims/aksenov-2026.yaml
?? scripts
```

**Agent**

I wrote `claims/aksenov-2026.yaml`. The quote checker passes it: 18 claims, 18 quotes, 9 statistical values, 0 problems.

**Text read:** the version of record, open access, from Europe PMC (PMC12863138): main text, Methods, Table 1 and the legends of Figures 1 to 5. There was no PDF, so I didn't see the figures themselves.

**Code read:** github.com/eddoubov/AssessingChanceinNeuroVascularInteractions at commit cb6269c: `NeuronVasomotionFunc.py` and the two notebooks. The repository also holds data files, which I did not open.

**Claims:** 18 findings, all with quotes.
- **With statistics:** 9. These are the binomial tests for the single units and the seven LFP bands, and the Figure 5I comparison (p < 0.0009).
- **With criteria:** all 18. Six are claims of absence (theta, alpha, beta and the three gamma bands, judged at p ≥ 0.05/7), and one more is Figure S4, judged by a paired t-test at p > 0.05.
- **What they cover:** the 638 neurons; the 15 correlated experiments with p_null 0.124; the 20 significant neurons and about 10% of recording time; the r = 0.53 and r = 0.42 examples; Table 1 band by band; surrogate correlations in every band; the 22% histogram value; the Figure S4 synchronization result; bulk activity in Figure 3; the Figure 4 MUA model at 30% and 50%; Figure 5I; the Figure 5 examples.

**Details left open, and the readings named:**
- **Which window defines a correlated single-unit experiment.** The Methods say the Lasso best-fit window is not used; the code tests only that window. Main reading: any window (Methods). Variant: the best-fit window only (code).
- **Size of surrogate experiments.** The Methods use all units when an experiment has 15 or fewer; the code skips draws with fewer than 15.
- **Lasso penalty.** The Methods' objective with λ = 0.1 equals sklearn alpha 0.05; the code uses alpha 0.1.
- **Synchronization index threshold.** The Methods use 0.05/M with 1000 surrogates; the code uses 0.05/M² with 100.
- **Participation index threshold.** The Methods say 0.15; the code uses 0.3.
- **Per claim:**
  - How the "10% of recording time" is measured: three readings.
  - Which experiments are the unnamed examples in Figures 2, 3 and 4.
  - What the Figure 5 fit is "better" than: the best single neuron, or the non-participating cluster.
  - How to treat an empty cluster: leave the experiment out, or set R to 0.
  - The correlations in the 75/25 MUA model, taken as +0.5 within each part and −0.5 between them.
  - Outlier handling, only if the dataset holds raw signals: removed or clipped.

**Problems in the paper itself:**
- **Single-unit p-value.** The printed p = 6.53e-6 does not follow from 15 of 43 experiments with p_null 0.124; those give about 1.2e-4. The printed value equals the probability of 17 or more. The claim does not use it as a target and reports the computed p beside it.
- **Theta MAP.** Table 1 prints 0.110, but its surrogate mean gives 0.0988. Both lead to p ≈ 0.094, so the outcome is unaffected.
- **Code gaps.** The code has no MAP or binomial step, no t-tests and no MUA model. The Table 1 arithmetic confirms the Methods' Bayesian step for the LFP bands.

**Missing from the paper:** the supplement (Figures S1 to S4, and the "Supplement" the Results cite for the Lasso) is not under `paper/`. Only the Figure S4 claim rests on it. Its finding is stated in the main text, but its statistics are not, so that claim has none. The Methods give the Lasso details, so nothing else needed the supplement.

## End of run

23 turns, 5 minutes, $2.04 at API prices, result: success.
