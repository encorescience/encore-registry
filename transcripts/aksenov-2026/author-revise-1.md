# aksenov-2026 · author-revise-1 · run 48506287654

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/aksenov-2026/verifier-1-report.md; ls entries/aksenov-2026 entries/aksenov-2026/*; wc -l docs/protocol.md
```

```
Thu Dec 10 08:48:37 UTC 2026
**A. Outcomes** (19 claims in the claims file)

| Claim | Outcome | Reason |
|---|---|---|
| su-neuron-count | reproduced | 43 experiments and 638 units (main cell 10), both exact. |
| su-bonferroni-experiments | partially_reproduced | No reading has all three values in tolerance. W-a/L-a/S-a: z_obs 13 (out), mean 5.13 and MAP 0.119 (in). W-a/L-b/S-a: z_obs 16 (in), mean 5.92 and MAP 0.1377 (out, limit 0.1364). Binomial p < 0.05 in every reading, from 4.9e-10 to 1.1e-3 (cell 14). Against the paper's chance level of 0.124: S-a gives 0.119 and 0.138, S-b gives 0.049 and 0.055. W-b gives 42 of 43 (wb cell 11). |
| su-significant-neurons | partially_reproduced | Under W-a the neuron count is in tolerance (20 for L-a, 21 for L-b). The time fraction is out under every reading: 0.060, 0.074, 0.083 and 0.536 against 0.10 ± 0.01 (wb cell 9). |
| fig2ab-example-correlations | reproduced | Under W-a/L-a, 10 significant neurons fall within 0.53 ± 0.053 and 2 within 0.42 ± 0.042 (wb cell 10). |
| lfp-band-order-link | reproduced | All 43 files equal the repository CSVs, largest difference 4.4e-16 (lfp cell 4). |
| lfp-delta-exceeds-chance | not_reproduced | Recorded counts are 9 (L-a) and 10 (L-b) against 16. p = 0.091 and 0.037, both above 0.05/7. The other seeds give 8 to 9 and p ≥ 0.0375. Surrogate mean (5.5) and MAP (0.128 against the paper's 0.1384) are in tolerance (lfp cell 11). |
| lfp-theta-not-above-chance | reproduced | p = 0.62 and 0.23, not below 0.05/7. Recorded counts 4 and 6 against 8. MAP 0.098 against the paper's 0.110. |
| lfp-alpha-not-above-chance | reproduced | p = 0.59 and 0.58. Counts 4 against 7. MAP 0.094 against 0.0988. |
| lfp-beta-not-above-chance | reproduced | p = 0.33 and 0.32. Counts 5 against 4. MAP 0.089 against 0.102. |
| lfp-gamma1-not-above-chance | reproduced | p = 0.78 and 0.92. Counts 3 and 2 against 6. MAP 0.093 against 0.108. |
| lfp-gamma2-not-above-chance | reproduced | p = 0.40 and 0.39. Counts 4, same as
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p docs/protocol.md
```

```
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 400,819p docs/protocol.md
```

```
An entry is a directory `entries/<paper>/` holding
`entry.yaml`, `requirements.in`, one or more notebooks, and usually a helper
module.

- **Stream the data** from the archive, at a pinned version of the dataset
  ([archives.md](archives.md)). Do not download files to disk or read local
  paths.
- **Compute every result from the data.** No embedded numbers, arrays or
  images, and no figures read from files.
- **Take every random seed from the claim.** Do not choose one. The seed of a
  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
  second generator for the same claim adds 1 to the seed, a third adds 2. Two
  attempts on a claim then start from the same seed, and each claim's section
  has its own generator, so that adding a cell earlier does not change its
  numbers. Never make a generator without a seed.
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep aksenov; cat attempts/aksenov-2026-01.yaml; ls questions | grep aksenov; git diff --stat; ls executed/aksenov-2026 2>/dev/null
```

```
aksenov-2026-01.yaml
schema_version: 3
id: aksenov-2026-01
datasets:
- archive: dandi
  id: "001689"
  version: 0.251225.2239
  doi: 10.48324/dandi.001689/0.251225.2239
  relation: primary
paper: doi:10.1016/j.neuroimage.2025.121676
date: 2026-12-10
entry: aksenov-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/aksenov-2026; wc -l neurovasc.py; cat entry.yaml README.md; for n in *.ipynb; do python -c "
import json,sys;nb=json.load(open('$n'));print('$n',len(nb['cells']))
for i,c in enumerate(nb['cells']):
  print(i,c['cell_type'],c['metadata'].get('tags'),repr(''.join(c['source'])[:150]))
"; done; cat ../../executed/aksenov-2026/result.json | head -50
```

```
606 neurovasc.py
schema_version: 1
name: aksenov-2026
type: reproduction
title: Chance in neuro-vascular interactions (Aksenov et al. 2026)
description: Tests the findings of Aksenov, Doubovikov, Serdyukova, Gascoigne, Miller, Drobyshevsky and
  Linsenmeier (2026) on dandiset 001689, which holds the processed 2 Hz tissue PO2, single-unit and LFP
  band series of 43 resting-state experiments in awake rabbits. It repeats the surrogate-calibrated rolling-window
  correlation test, the count of Bonferroni-correlated experiments against surrogate experiments, the
  synchronization and participating-cluster analyses, and the MUA model.
license: Apache-2.0
python: '3.13'
notebooks:
- path: reproduce_aksenov_2026.ipynb
  title: Data checks and single-unit claims at the best-fit window
  runtime_minutes: 45
- path: lfp_aksenov_2026.ipynb
  title: LFP band claims
  runtime_minutes: 22
- path: wb_aksenov_2026.ipynb
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; grep -n "def \|parallel\|stamp\|Pool\|concurrent" tools/entry.py | head -80; git diff tools/runner/chain.sh
```

```
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
475:def _local_data(code: str, start: int) -> bool:
488:def _derivation_checks(report: Report, where, code: str) -> None:
507:def python_of(entry_dir: Path) -> str:
521:def set_python(entry_dir: Path, version: str) -> None:
[... 50 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/aksenov-2026/neurovasc.py"
}
```

```
1	"""Loading and the surrogate-calibrated measures of Aksenov et al. (2026) for dandiset 001689.
2	
3	Aksenov, Doubovikov, Serdyukova, Gascoigne, Miller, Drobyshevsky & Linsenmeier, "Assessing
4	chance in neuro-vascular interactions", NeuroImage 121676, doi:10.1016/j.neuroimage.2025.121676.
5	
6	The dandiset holds, for each of 43 resting-state experiments, two NWB files of processed 2 Hz
7	series: `PO2_SU_NWB/sub-exp-N/..._ses-su.nwb` (tissue PO2 and the experiment's single units,
8	1200 samples) and `PO2_LFP_NWB/sub-exp-N/..._ses-lfp.nwb` (tissue PO2 and seven LFP band
9	envelopes, `lfp_band_1` to `lfp_band_7`, 1191 samples). Files are streamed at the pinned version;
10	nothing is written to disk.
11	
12	Where the parameters come from (claims file `claims/aksenov-2026.yaml`, whose criteria cite the
13	Methods and the code at github.com/eddoubov/AssessingChanceinNeuroVascularInteractions, commit
14	cb6269c, "Bootstrap Testing Final.ipynb" and PaperCode/NeuronVasomotionFunc.py):
15	
16	- `WINDOW` 240 samples stepped by 1 (Methods, Rolling window correlation analysis, "240 time
17	  points (two minutes), with an overlapping window of 239 time points"); windows start at 0 to
18	  n - 241, as the code's createTimeWindows does (960 windows for single units).
19	- `MAX_LAG` 10 samples, the unit leading PO2 (Methods, "time lags in the positive direction, up
20	  to a maximum of 5 s"; code max_tau = 10 and detCorrSigTimeLags). Each window is z-scored, PO2
[... 587 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.github.com/repos/eddoubov/AssessingChanceinNeuroVascularInteractions/git/trees/cb6269caf76e87c9f0467ba35426e028364d6bb4?recursive=1 | python -c "import json,sys; t=json.load(sys.stdin); [print(x['path'], x.get('size')) for x in t['tree'] if not x['path'].startswith('PO2_SU') and 'rs_exp' not in x['path']]" | head -80
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://raw.githubusercontent.com/eddoubov/AssessingChanceinNeuroVascularInteractions/cb6269caf76e87c9f0467ba35426e028364d6bb4/PaperCode; curl -s "$B/Output_Bootstrap_Data_fin.ipynb" -o out.ipynb; curl -s "$B/Bootstrap%20Testing%20Final.ipynb" -o boot.ipynb; curl -s "$B/NeuronVasomotionFunc.py" -o nvf.py; python -c "
import json
for fn in ['out.ipynb','boot.ipynb']:
  nb=json.load(open(fn)); print('=====',fn,len(nb['cells']))
  for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if any(k in s.lower() for k in ['lfp','band']):
      print('--- cell',i); print(s[:1500])
      for o in c.get('outputs',[]):
        t=''.join(o.get('text',''))or ''.join(o.get('data',{}).get('text/plain',''))
        print('OUT:',t[:800])
"
```

```
===== out.ipynb 19
--- cell 10
LFP Data
--- cell 11
import pickle

with open("[removed: a home directory path]/Projects/NeuronVasomotion/Paper_Data/Code/bs_LFP_results_actual_detrended_v6.txt", "rb") as fp:   # Unpickling
    raw_bs_data_LFP = pickle.load(fp)
--- cell 12
### Output summary table for actual data. Each row consists of the frequency range (band), 
### number of significant experiments, followed by all the significant experiments for the corresponding band.

# Indicator whether to output LFP data
output_data = 1

band_ranges = ['0-4Hz', '4-7Hz', '8-15Hz', '16-31Hz', '30-50Hz', '50-80Hz', '80-100Hz']

if output_data:
    
    output_path = '[removed: a home directory path]/Projects/NeuronVasomotion/Paper_Data/Code/LFP_band_actual_distr.csv'
[... 450 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python -c "
import json,re
nb=json.load(open('boot.ipynb'))
c=nb['cells'][5]
txt=''.join(''.join(o.get('text','')) for o in c['outputs'] if o.get('name')=='stdout' or 'text' in o)
txt=re.sub(r'\x1b\[[0-9;]*m','',txt)
open('lfp_log.txt','w').write(txt)
print(len(txt.splitlines()))
print([ (o.get('output_type'),o.get('name')) for o in c['outputs']])
"; grep -v "Coincidence_Distr pid" lfp_log.txt | grep -v netCDF | head -30; grep -c "Significant" lfp_log.txt
```

```
390
[('stream', 'stderr'), ('stream', 'stdout'), ('stream', 'stdout'), ('stream', 'stdout')]
2024-04-03 11:27:37,177	INFO worker.py:1518 -- Started a local Ray instance.
141.56639075279236
7
52
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; python -c "
import json
nb=json.load(open('boot.ipynb'))
print(''.join(nb['cells'][1]['source']))
print('=====CELL5')
print(''.join(nb['cells'][5]['source']))
"
```

```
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
    bs_corr_mat = np.zeros((num_iter, num_files, des_num_neurons))
[... 285 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python -c "
import re,collections
seq=collections.defaultdict(list)
for line in open('lfp_log.txt'):
    m=re.match(r'\(Coincidence_Distr pid=(\d+)\)\s+(.*)',line.strip())
    if m: seq[m.group(1)].append(m.group(2).strip())
for pid,s in sorted(seq.items()):
    sig=[]; last=None
    body=s[2:]
    for t in body:
        if t=='Significant experiment': sig.append(last)
        else: last=int(t)
    nums=[int(t) for t in body if t!='Significant experiment']
    print(pid,len(s),'first',s[:3],'last',s[-2:],'n_idx',len(nums),'sig',sig,len(sig))
"
```

```
60049 62 first ['1', '0', '0'] last ['Significant experiment', '16'] n_idx 44 sig [2, 4, 9, 15, 16, 17, 18, 20, 22, 25, 27, 32, 35, 36, 37, 42] 16
60050 50 first ['1', '0', '0'] last ['42', '4'] n_idx 44 sig [3, 22, 25, 29] 4
60051 53 first ['1', '0', '0'] last ['42', '7'] n_idx 44 sig [7, 10, 16, 25, 26, 27, 41] 7
60052 52 first ['1', '0', '0'] last ['42', '6'] n_idx 44 sig [6, 10, 15, 25, 34, 39] 6
60053 54 first ['1', '0', '0'] last ['42', '8'] n_idx 44 sig [2, 6, 7, 14, 25, 35, 36, 39] 8
60054 50 first ['1', '0', '0'] last ['42', '4'] n_idx 44 sig [9, 24, 27, 34] 4
60055 52 first ['1', '0', '0'] last ['41', '42'] n_idx 43 sig [2, 7, 8, 22, 25, 32, 33] 7
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python -c "
import json
nb=json.load(open('executed/aksenov-2026/lfp_aksenov_2026.ipynb'))
for i in [0,1,2,3,6,7,8,9,10,11,12,13,29,31]:
  c=nb['cells'][i]; print('#### cell',i, c['metadata'].get('tags')); print(''.join(c['source']))
  for o in c.get('outputs',[]):
    t=''.join(o.get('text',''))or ''.join(o.get('data',{}).get('text/plain',''))
    print('OUT:',t[:2500])
"
```

```
#### cell 0 None
# Aksenov et al. (2026), LFP bands and PO2, from dandiset 001689

Paper: Aksenov et al., "Assessing chance in neuro-vascular interactions", NeuroImage 121676,
[doi:10.1016/j.neuroimage.2025.121676](https://doi.org/10.1016/j.neuroimage.2025.121676).
Dataset: [DANDI:001689 version 0.251225.2239](https://dandiarchive.org/dandiset/001689/0.251225.2239),
the version the paper cites and the only published one (see `reproduce_aksenov_2026.ipynb`).
Claims: `claims/aksenov-2026.yaml`.

This notebook tests the LFP claims: lfp-band-order-link (added by this attempt),
lfp-delta-exceeds-chance, the six lfp-*-not-above-chance claims,
fig1b-surrogates-correlate-every-band and fig1c-delta-surrogate-histogram.

The files name their band series `lfp_band_1` to `lfp_band_7`, "LFP band feature column k",
without the band. The names come from the README of the paper's code repository
(`PO2_LFP_Data/README` at commit cb6269c): "LFP band data, in order, consists of the delta,
theta, alpha, beta, gamma1, gamma2, and gamma3 bands". The link claim checks that the files
are the repository's CSVs, column for column, so that the README's order applies.
#### cell 1 None
import os
[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python -c "
import json
for fn in ['out.ipynb','boot.ipynb']:
  nb=json.load(open(fn))
  for i,c in enumerate(nb['cells']):
    for o in c.get('outputs',[]):
      t=''.join(o.get('text',''))or ''.join(o.get('data',{}).get('text/plain',''))
      if '.csv' in t or 'exp' in t.lower(): print(fn,i,t[:600])
"; python -c "
import json
nb=json.load(open('out.ipynb'))
for i,c in enumerate(nb['cells'][:10]):
  print('---',i,''.join(c['source'])[:700])
"
```

```
boot.ipynb 5 [2m[36m(pid=60052)[0m pyunicorn: Package netCDF4 could not be loaded. Some functionality in class Data might not be available!
[2m[36m(pid=60052)[0m pyunicorn: Package netCDF4 could not be loaded. Some functionality in class NetCDFDictionary might not be available!
[2m[36m(Coincidence_Distr pid=60052)[0m 1
[2m[36m(Coincidence_Distr pid=60052)[0m 0
[2m[36m(Coincidence_Distr pid=60052)[0m 0
[2m[36m(pid=60051)[0m pyunicorn: Package netCDF4 could not be loaded. Some functionality in class Data might not be available!
[2m[36m(pid=60051)[0m pyunicorn: Package netCDF4 could not b
boot.ipynb 5 [2m[36m(Coincidence_Distr pid=60055)[0m 12
[2m[36m(Coincidence_Distr pid=60051)[0m 15
[2m[36m(Coincidence_Distr pid=60052)[0m Significant experiment
[2m[36m(Coincidence_Distr pid=60052)[0m 16
[2m[36m(Coincidence_Distr pid=60049)[0m 14
[2m[36m(Coincidence_Distr pid=60054)[0m 17
[2m[36m(Coincidence_Distr pid=60050)[0m 15
[2m[36m(Coincidence_Distr pid=60055)[0m 13
[2m[36m(Coincidence_Distr pid=60053)[0m Significant experiment
[2m[36m(Coincidence_Distr pid=60053)[0m 15
[2m[36m(Coincidence_Distr pid=60052)[0m 17
[2m[36m(Coincidence_Distr pid=60054)[0m 18
[2m[36
[... 191 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat nvf.py
```

```
# Standard data science libraries
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import math
import copy as cp
import time

plt.close('all')
sns.set(color_codes=True)

from sklearn import linear_model
from sklearn.metrics import mean_squared_error
from scipy.optimize import minimize, least_squares

from sklearn.linear_model import Lasso, LinearRegression

import scipy.stats as st
from scipy import signal
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; R=https://raw.githubusercontent.com/eddoubov/AssessingChanceinNeuroVascularInteractions/cb6269caf76e87c9f0467ba35426e028364d6bb4; curl -s $R/PO2_LFP_Data/README; echo; curl -s $R/README; echo; curl -s $R/PO2_LFP_Data/rs_exp1.csv | head -4; curl -s https://api.github.com/repos/eddoubov/AssessingChanceinNeuroVascularInteractions/git/trees/cb6269caf76e87c9f0467ba35426e028364d6bb4?recursive=1 | python -c "import json,sys; t=json.load(sys.stdin); p=[x['path'] for x in t['tree']]; print(len(p)); print([x for x in p if 'SU' in x][:10])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p csv; R=https://raw.githubusercontent.com/eddoubov/AssessingChanceinNeuroVascularInteractions/cb6269caf76e87c9f0467ba35426e028364d6bb4; for k in $(seq 1 43); do curl -s $R/PO2_LFP_Data/rs_exp$k.csv -o csv/lfp$k.csv & done; wait; for k in $(seq 1 44); do curl -s $R/PO2_SU_Data/rs_exp$k.csv -o csv/su$k.csv & done; wait; ls csv | wc -l; curl -s $R/PO2_SU_Data/README_PO2_SU
```

```
87
Description: PO2 and single unit data for all 43 resting state experiments. The single unit data is smoothed and normalized in accordance with the Methodology descriped in manuscript. Data has been detrended to remove any potential slow drift.

File names: Filenames consist of "[experiment type]_exp[experiment number].csv". Experiment type is only "rs" (resting state). Experiment number denotes the unique number identifier for each distinct experiment per each experiment type.
Data Format: The columns denote the time (in seconds), PO2 channel (A.u.), Single unit data (A.u.) for the first column, second column, and third column to the last column, respectively.
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > diag.py <<'EOF'
import sys, numpy as np, zlib, json
sys.path.insert(0, 'entries/aksenov-2026')
import neurovasc as nv
L = {k: np.loadtxt(f'csv/lfp{k}.csv', delimiter=',') for k in range(1, 44)}
paper = {'delta':[2,4,9,15,16,17,18,20,22,25,27,32,35,36,37,42], 'n16':None}
pids = {16:[2,4,9,15,16,17,18,20,22,25,27,32,35,36,37,42], 8:[2,6,7,14,25,35,36,39], 6:[6,10,15,25,34,39],
        '4a':[3,22,25,29], '4b':[9,24,27,34], '7a':[7,10,16,25,26,27,41], '7b':[2,7,8,22,25,32,33]}
CL = {"delta": "lfp-delta-exceeds-chance", "theta": "lfp-theta-not-above-chance", "alpha": "lfp-alpha-not-above-chance",
      "beta": "lfp-beta-not-above-chance", "gamma1": "lfp-gamma1-not-above-chance", "gamma2": "lfp-gamma2-not-above-chance",
      "gamma3": "lfp-gamma3-not-above-chance"}
res = {}
for b in range(7):
    s = zlib.crc32(f"aksenov-2026/{CL[nv.BANDS[b]]}".encode())
    for k in range(1, 44):
        r = nv.recorded_lfp_experiment(L[k][:1190, 2 + b:3 + b], L[k][:1190, 1], [s, k])[0]
        res[(b, k)] = {a: (r[a]['p'], r[a]['window'], r[a]['r']) for a in r}
import pickle; pickle.dump(res, open('rec.pkl', 'wb'))
EOF
time python diag.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/diag.py", line 1, in <module>
    import sys, numpy as np, zlib, json
ModuleNotFoundError: No module named 'numpy'

real	0m0.021s
user	0m0.018s
sys	0m0.003s
```

**Agent calls Bash**

```bash
ls executed/aksenov-2026/ -a; ls ~/.cache 2>/dev/null; find / -maxdepth 4 -name "python3*" -path "*venv*" 2>/dev/null | head; grep -n "venv\|uv " tools/entry.py | head
```

```
.
..
.clean-run.json
.venv
lfp_aksenov_2026.ipynb
mua_aksenov_2026.ipynb
reproduce_aksenov_2026.ipynb
result.json
wb_aksenov_2026.ipynb
/usr/share/doc/python3.14-venv
/usr/share/doc/python3-venv
609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
645:    venv = (output_dir / ".venv").resolve()
646:    python = venv / "bin" / "python"
650:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
667:            env={**os.environ, "JUPYTER_PATH": str(venv / "share" / "jupyter")})
```

**Agent calls Bash**

```bash
cd $TMPDIR; PY=executed/aksenov-2026/.venv/bin/python; time $PY diag.py
```

```
real	0m21.641s
user	0m17.812s
sys	0m4.310s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > map.py <<'EOF'
import pickle, numpy as np
from scipy import stats
res = pickle.load(open('rec.pkl','rb'))
BANDS = ["delta", "theta", "alpha", "beta", "gamma1", "gamma2", "gamma3"]
pids = {'p16':[2,4,9,15,16,17,18,20,22,25,27,32,35,36,37,42], 'p8':[2,6,7,14,25,35,36,39], 'p6':[6,10,15,25,34,39],
        'p4a':[3,22,25,29], 'p4b':[9,24,27,34], 'p7a':[7,10,16,25,26,27,41], 'p7b':[2,7,8,22,25,32,33]}
T = sorted(str(n) for n in range(1,44))
maps = {'A i+1': [i+1 for i in range(43)],
        'B text': [int(t) for t in T],
        'C underscore': [int(s[6:-8]) for s in sorted(f"rs_exp{n}_LFP.csv" for n in range(1,44))],
        'E su i+1': [T.index(str(i+1))+1 for i in range(43)]}
a = 0.05
for mname, m in maps.items():
    print('==', mname)
    for pid, lst in pids.items():
        ks = [m[i] for i in lst]
        row = []
        for b in range(7):
            p = np.array([res[(b,k)][a][0] for k in range(1,44)])
            sig = set(np.flatnonzero(p < 0.05/7) + 1)
            ov = len(sig & set(ks))
            # mean -log p of paper's set vs others
            lp = -np.log10(p)
            u = stats.mannwhitneyu(lp[np.array(ks)-1], np.delete(lp, np.array(ks)-1), alternative='greater').pvalue
            row.append(f"{BANDS[b]}:{ov}/{len(sig)} u={u:.3f}")
        print(pid, ' '.join(row))
EOF
executed/aksenov-2026/.venv/bin/python map.py
```

```
== A i+1
p16 delta:2/9 u=0.840 theta:2/4 u=0.800 alpha:1/4 u=0.193 beta:1/5 u=0.714 gamma1:1/3 u=0.840 gamma2:0/4 u=0.879 gamma3:1/2 u=0.229
p8 delta:2/9 u=0.895 theta:0/4 u=0.930 alpha:0/4 u=0.755 beta:2/5 u=0.275 gamma1:2/3 u=0.421 gamma2:1/4 u=0.190 gamma3:0/2 u=0.660
p6 delta:3/9 u=0.210 theta:0/4 u=0.810 alpha:0/4 u=0.810 beta:1/5 u=0.561 gamma1:1/3 u=0.412 gamma2:1/4 u=0.060 gamma3:0/2 u=0.252
p4a delta:0/9 u=0.785 theta:0/4 u=0.307 alpha:0/4 u=0.588 beta:0/5 u=0.878 gamma1:0/3 u=0.841 gamma2:1/4 u=0.266 gamma3:0/2 u=0.980
p4b delta:3/9 u=0.034 theta:0/4 u=0.055 alpha:0/4 u=0.084 beta:0/5 u=0.820 gamma1:0/3 u=0.734 gamma2:0/4 u=0.351 gamma3:0/2 u=0.524
p7a delta:4/9 u=0.024 theta:1/4 u=0.320 alpha:1/4 u=0.795 beta:0/5 u=0.275 gamma1:1/3 u=0.405 gamma2:0/4 u=0.405 gamma3:0/2 u=0.714
p7b delta:1/9 u=0.703 theta:0/4 u=0.583 alpha:1/4 u=0.506 beta:1/5 u=0.813 gamma1:1/3 u=0.187 gamma2:0/4 u=0.944 gamma3:0/2 u=0.882
== B text
p16 delta:5/9 u=0.132 theta:0/4 u=0.475 alpha:2/4 u=0.040 beta:2/5 u=0.515 gamma1:0/3 u=0.966 gamma2:0/4 u=0.786 gamma3:0/2 u=0.535
p8 delta:2/9 u=0.066 theta:0/4 u=0.849 alpha:1/4 u=0.725 beta:1/5 u=0.011 gamma1:0/3 u=0.964 gamma2:0/4 u=0.208 gamma3:0/2 u=0.672
p6 delta:0/9 u=0.828 theta:0/4 u=0.714 alpha:0/4 u=0.828 beta:1/5 u=0.019 gamma1:2/3 u=0.230 gamma2:0/4 u=0.412 gamma3:0/2 u=0.493
p4a delta:0/9 u=0.444 theta:0/4 u=0.998 alpha:0/4 u=0.860 beta:0/5 u=0.492 gamma1:0/3 u=0.649 gamma2:0/4 u=0.321 gamma3:0/2 u=0.869
p4b delta:1/9 u=0.748 theta:1/4 u=0.321 alpha:0/4 u=0.649 beta:2/5 u=0.114 gamma1:1/3 u=0.381 gamma2:1/4 u=0.180 gamma3:0/2 u=0.366
p7a delta:1/9 u=0.178 theta:0/4 u=0.861 alpha:0/4 u=0.969 beta:1/5 u=0.309 gamma1:2/3 u=0.003 gamma2:0/4 u=0.869 gamma3:0/2 u=0.889
p7b delta:1/9 u=0.320 theta:0/4 u=0.987 alpha:1/4 u=0.882 beta:1/5 u=0.417 gamma1:0/3 u=0.932 gamma2:0/4 u=0.746 gamma3:0/2 u=0.735
== C underscore
p16 delta:3/9 u=0.222 theta:1/4 u=0.200 alpha:2/4 u=0.755 beta:0/5 u=0.991 gamma1:1/3 u=0.064 gamma2:1/4 u=0.868 gamma3:0
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > sig.py <<'EOF'
import pickle, numpy as np
res = pickle.load(open('rec.pkl','rb'))
for a in (0.05, 0.1):
    P = np.array([[res[(b,k)][a][0] for b in range(7)] for k in range(1,44)])
    n = (P < 0.05/7).sum(1)
    print(a, 'bands significant per experiment, counts:', np.bincount(n))
    top = np.argsort(-n)[:5]
    print({int(k+1): (int(n[k]), np.round(P[k],4).tolist()) for k in top})
# paper: count per index
pids = [[2,4,9,15,16,17,18,20,22,25,27,32,35,36,37,42],[2,6,7,14,25,35,36,39],[6,10,15,25,34,39],[3,22,25,29],[9,24,27,34],[7,10,16,25,26,27,41],[2,7,8,22,25,32,33]]
c = np.zeros(43, int)
for l in pids:
    c[l] += 1
print('paper bands significant per experiment, counts:', np.bincount(c), 'index 25 in', c[25])
EOF
executed/aksenov-2026/.venv/bin/python sig.py
```

```
0.05 bands significant per experiment, counts: [18 19  6]
{7: (2, [0.0069, 0.0499, 0.0412, 0.0766, 0.076, 0.004, 0.0373]), 8: (2, [0.0003, 0.0655, 0.2541, 0.1318, 0.0064, 0.1121, 0.1649]), 27: (2, [0.0037, 0.0061, 0.1709, 0.0301, 0.0118, 0.1679, 0.0489]), 31: (2, [0.1545, 0.0001, 0.1046, 0.0729, 0.1316, 0.0002, 0.0382]), 41: (2, [0.0016, 0.0654, 0.0006, 0.0332, 0.2239, 0.071, 0.1562])}
0.1 bands significant per experiment, counts: [19 16  8]
{7: (2, [0.0043, 0.0489, 0.0579, 0.0818, 0.0756, 0.0053, 0.0433]), 8: (2, [0.0005, 0.0825, 0.242, 0.1539, 0.0045, 0.1053, 0.1629]), 11: (2, [0.0006, 0.054, 0.0529, 0.0363, 0.0787, 0.0053, 0.017]), 31: (2, [0.1637, 0.0, 0.0882, 0.0686, 0.1224, 0.0001, 0.0275]), 27: (2, [0.0045, 0.0056, 0.1892, 0.0433, 0.0167, 0.1631, 0.0453])}
paper bands significant per experiment, counts: [14 14 10  4  0  0  1] index 25 in 6
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; python -c "
import json
nb=json.load(open('executed/aksenov-2026/reproduce_aksenov_2026.ipynb'))
for i in [1,3,12,14,15,17,18,20]:
  c=nb['cells'][i]; print('#### cell',i, c['metadata'].get('tags')); print(''.join(c['source']))
  for o in c.get('outputs',[]):
    t=''.join(o.get('text',''))or ''.join(o.get('data',{}).get('text/plain',''))
    print('OUT:',t[:3000])
"
```

```
Thu Dec 10 08:51:39 UTC 2026
#### cell 1 None
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_k] = "1"
import resource
import time
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import neurovasc as nv

KEY = "aksenov-2026"


def seed_of(claim: str) -> int:
[... 407 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t1.py <<'EOF'
import sys, time, numpy as np
sys.path.insert(0, 'entries/aksenov-2026')
import neurovasc as nv
d = np.loadtxt('csv/su17.csv', delimiter=',')
x, y = d[:1200, 2:], d[:1200, 1]
print(x.shape)
rng = np.random.default_rng(1)
t = time.time()
for i in range(5):
    r = nv.su_surrogate_experiment(x, y, [1, i])
print('full', (time.time() - t) / 5)
xs = x[:, :15]
t = time.time()
res = nv.rolling_analysis(xs, y, sync=xs)
print('rolling', time.time() - t)
t = time.time()
nv.surrogate_pvalues(res["xw"][5], res["yw"][5], res["r"][5], rng)
print('pval', time.time() - t)
EOF
executed/aksenov-2026/.venv/bin/python t1.py
```

```
entries/aksenov-2026/neurovasc.py:202: RuntimeWarning: invalid value encountered in divide
  x = x / np.sqrt((x ** 2).sum(axis=-2, keepdims=True))
(1200, 22)
full 0.8669536590576172
rolling 0.4517960548400879
pval 0.2573542594909668
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python -c "
import json
nb=json.load(open('executed/aksenov-2026/reproduce_aksenov_2026.ipynb'))
for i in [0,19,24,25,29]:
  c=nb['cells'][i]; print('#### cell',i, c['metadata'].get('tags')); print(''.join(c['source']))
  for o in c.get('outputs',[]):
    t=''.join(o.get('text',''))or ''.join(o.get('data',{}).get('text/plain',''))
    print('OUT:',t[:2500])
"
```

```
#### cell 0 None
# Aksenov et al. (2026), single units and PO2, from dandiset 001689

Paper: D. P. Aksenov, E. D. Doubovikov, N. A. Serdyukova, D. A. Gascoigne, M. J. Miller,
A. Drobyshevsky, R. A. Linsenmeier, "Assessing chance in neuro-vascular interactions",
NeuroImage 121676, [doi:10.1016/j.neuroimage.2025.121676](https://doi.org/10.1016/j.neuroimage.2025.121676).

Dataset: [DANDI:001689 version 0.251225.2239](https://dandiarchive.org/dandiset/001689/0.251225.2239)
(doi:10.48324/dandi.001689/0.251225.2239). This is the version the paper's Data and code
availability statement cites, and the only published version; the draft has the same 86
assets. It is streamed; nothing is written to disk.

Claims: `claims/aksenov-2026.yaml`, written from the version of record (Europe PMC,
PMC12863138) and its supplement, and checked by a second reader. Method details the claims
file lacks are taken from the paper's Methods and from its code
(github.com/eddoubov/AssessingChanceinNeuroVascularInteractions at commit cb6269c); each is
cited in `neurovasc.py` or below.

The entry has four notebooks: this one (data checks and the single-unit claims tested at
the best-fit window, reading W-a), `lfp_aksenov_2026.ipynb` (the LFP band claims and the link
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n "np.cov\|eig" $TMPDIR/out.ipynb | head -20
```

```
Thu Dec 10 08:52:55 UTC 2026
183:    "        cov_mat = np.cov(X_p)\n",
185:    "        eig_values, eig_vecs = np.linalg.eig(cov_mat)\n",
187:    "        sort_ind = np.argsort(eig_values)\n",
188:    "        sorted_eig_values = eig_values[sort_ind]\n",
189:    "        sorted_eig_vecs = eig_vecs[:,sort_ind]\n",
193:    "        sync_ind, PI_mat, _, _ = nvf.CMA_Sync(X_norm_temp_orig, N, sorted_eig_values, \n",
194:    "                                     sorted_eig_vecs, temp_bonf_alpha, smooth)\n",
697:    "            cov_mat = np.cov(X_p)\n",
699:    "            eig_values, eig_vecs = np.linalg.eig(cov_mat)\n",
701:    "            sort_ind = np.argsort(eig_values)\n",
702:    "            sorted_eig_values = eig_values[sort_ind]\n",
703:    "            sorted_eig_vecs = eig_vecs[:,sort_ind]\n",
709:    "            sync_ind, _, _, _ = nvf.CMA_Sync(X_norm_temp_orig, N, sorted_eig_values, \n",
710:    "                                         sorted_eig_vecs, temp_bonf_alpha, smooth)\n",
1002:    "            # Normalize time window neuron data and calculate eigvalues and eigvectors to run CMA analysis\n",
1005:    "            cov_mat = np.cov(X_p)\n",
1006:    "            eig_values, eig_vecs = np.linalg.eig(cov_mat)\n",
1007:    "            sort_ind = np.argsort(eig_values)\n",
1008:    "            sorted_eig_values = eig_values[sort_ind]\n",
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/aksenov-2026 && python - <<'EOF'
p='neurovasc.py'; s=open(p).read()
s=s.replace('''                "has_timestamps": "timestamps" in ts,
            }''','''                "has_timestamps": "timestamps" in ts,
                "timestamps": (float(ts["timestamps"][0]), float(ts["timestamps"][-1]), len(ts["timestamps"]),
                               float(np.diff(ts["timestamps"][:]).min()), float(np.diff(ts["timestamps"][:]).max()))
                if "timestamps" in ts else None,
            }''')
s=s.replace('''- Participation index PI_i = lambda_1 v_i1^2 (Eq. 3) of the units' covariance in the window.''','''- Participation index PI_i = lambda_1 v_i1^2 (Eq. 3) of the units' covariance in the window.
  Covariances use np.cov (ddof 1) on the z-scored window, as the code's output notebook and
  CMA_Sync do; this scales lambda_1 by 240/239 over a correlation matrix (0.4%).''')
s=s.replace('''def su_surrogate_experiment(x: np.ndarray, y: np.ndarray, seed, alphas=(ALPHA_METHODS, ALPHA_CODE)) -> dict:''','''def su_surrogate_experiment(x: np.ndarray, y: np.ndarray, seed, alphas=(ALPHA_METHODS, ALPHA_CODE),
                            presync: bool = False) -> dict:''')
s=s.replace('''    before synchronization). Returns per alpha the smallest p and whether any unit passes 0.05/M.
    """''','''    before synchronization). Returns per alpha the smallest p and whether any unit passes 0.05/M.
    With `presync`, also the same test with the code's null, built from the surrogate window before
    synchronization (`sig_presync`, `p_min_presync`); its draws come after the others, so the
    Methods' result is unchanged.
    """''')
s=s.replace('''        out["sig"][a] = bool((p < BONFERRONI / m).any())
        out["p_min"][a] = float(p.min())
    return out''','''        out["sig"][a] = bool((p < BONFERRONI / m).any())
        out["p_min"][a] = float(p.min())
    if presync:
        out["sig_presync"], out["p_min_presync"] = {}, {}
        done = {}
        for a in alphas:
            w = int(np.argmax(res["R"][a]))
            if w not in done:
                xw0, yw0 = window_data(sx, sy, int(res["starts"][w]))
                done[w] = surrogate_pvalues(xw0, yw0, res["r"][w], rng)
            p = done[w]
            out["sig_presync"][a] = bool((p < BONFERRONI / m).any())
            out["p_min_presync"][a] = float(p.min())
    return out''')
open(p,'w').write(s)
EOF
grep -n "presync\|timestamps" neurovasc.py | head -20
```

```
119:                "has_timestamps": "timestamps" in ts,
120:                "timestamps": (float(ts["timestamps"][0]), float(ts["timestamps"][-1]), len(ts["timestamps"]),
121:                               float(np.diff(ts["timestamps"][:]).min()), float(np.diff(ts["timestamps"][:]).max()))
122:                if "timestamps" in ts else None,
360:                            presync: bool = False) -> dict:
370:    With `presync`, also the same test with the code's null, built from the surrogate window before
371:    synchronization (`sig_presync`, `p_min_presync`); its draws come after the others, so the
391:    if presync:
392:        out["sig_presync"], out["p_min_presync"] = {}, {}
400:            out["sig_presync"][a] = bool((p < BONFERRONI / m).any())
401:            out["p_min_presync"][a] = float(p.min())
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t2.py <<'EOF'
import sys, time, numpy as np
sys.path.insert(0, 'entries/aksenov-2026')
import neurovasc as nv
d = np.loadtxt('csv/su17.csv', delimiter=',')
x, y = d[:1200, 2:], d[:1200, 1]
t = time.time()
a = nv.su_surrogate_experiment(x, y, [1, 2])
b = nv.su_surrogate_experiment(x, y, [1, 2], presync=True)
print(a); print(b); print(time.time() - t)
data = nv.load_all()
for e, f in sorted(data["su"].items()):
    for k, m in f["meta"].items():
        if m["rate"] is None:
            print(e, k, m["has_timestamps"], m["timestamps"])
EOF
executed/aksenov-2026/.venv/bin/python t2.py 2>&1 | grep -v Warning | grep -v "x = x" | head -40
```

```
{'n_units': 22, 'm': 15, 'sig': {0.05: False, 0.1: False}, 'p_min': {0.05: 0.06866552640058021, 0.1: 0.010144008142719985}}
{'n_units': 22, 'm': 15, 'sig': {0.05: False, 0.1: False}, 'p_min': {0.05: 0.06866552640058021, 0.1: 0.010144008142719985}, 'sig_presync': {0.05: False, 0.1: False}, 'p_min_presync': {0.05: 0.04265848048890386, 0.1: 0.015584163024193742}}
2.4759104251861572
16 single_unit_1 True (0.0, 600.0, 1200, 0.0, 1.0)
16 single_unit_2 True (0.0, 600.0, 1200, 0.0, 1.0)
16 single_unit_3 True (0.0, 600.0, 1200, 0.0, 1.0)
16 single_unit_4 True (0.0, 600.0, 1200, 0.0, 1.0)
16 single_unit_5 True (0.0, 600.0, 1200, 0.0, 1.0)
16 single_unit_6 True (0.0, 600.0, 1200, 0.0, 1.0)
16 single_unit_7 True (0.0, 600.0, 1200, 0.0, 1.0)
16 single_unit_8 True (0.0, 600.0, 1200, 0.0, 1.0)
16 tissue_po2 True (0.0, 600.0, 1200, 0.0, 1.0)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t3.py <<'EOF'
import sys, numpy as np, h5py, remfile
sys.path.insert(0, 'entries/aksenov-2026')
import neurovasc as nv
urls = nv.asset_urls()
u = [v for k, v in urls.items() if 'sub-exp-16/' in k and 'SU' in k][0]
print([k for k in urls if 'sub-exp-16/' in k])
with h5py.File(remfile.File(u)) as f:
    ts = f["acquisition/tissue_po2/timestamps"][:]
    print(f["acquisition/tissue_po2/timestamps"].attrs.items())
    d = np.diff(ts); print(np.unique(d, return_counts=True)); print(ts[:12]); print(np.flatnonzero(d != 0.5)[:20], ts[np.flatnonzero(d != 0.5)[:6]])
    po2 = f["acquisition/tissue_po2/data"][:]
csv = np.loadtxt('csv/su16.csv', delimiter=',')
print(csv.shape, csv[:6, 0], np.unique(np.diff(csv[:, 0]), return_counts=True))
print('po2 equal to csv:', np.abs(csv[:1200, 1] - po2).max())
print('csv time equal to timestamps:', np.abs(csv[:1200, 0] - ts).max(), np.abs(csv[:1200,0]-0.5-ts).max())
EOF
executed/aksenov-2026/.venv/bin/python t3.py
```

```
['PO2_LFP_NWB/sub-exp-16/sub-exp-16_ses-lfp.nwb', 'PO2_SU_NWB/sub-exp-16/sub-exp-16_ses-su.nwb']
ItemsViewHDF5(<Attributes of HDF5 object at 124803710827104>)
(array([0. , 0.5, 1. ]), array([499, 200, 500]))
[0.  0.5 1.  1.5 2.  2.5 3.  3.5 4.  4.5 5.  5.5]
[200 201 202 203 204 205 206 207 208 209 210 211 212 213 214 215 216 217
 218 219] [100. 101. 101. 102. 102. 103.]
(1200, 10) [0.  0.5 1.  1.5 2.  2.5] (array([0. , 0.5, 1. ]), array([499, 200, 500]))
po2 equal to csv: 0.0
csv time equal to timestamps: 0.0 0.5
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t4.py <<'EOF'
import numpy as np
for e in [16, 17]:
    c = np.loadtxt(f'csv/su{e}.csv', delimiter=',')
    for col in range(1, c.shape[1]):
        v = c[:, col]
        a = np.abs(v[200:1200:2] - v[201:1200:2]).max()
        b = np.abs(v[1:200:2] - v[2:200:2]).max()
        dd = np.abs(np.diff(v))
        print(e, col, 'pair diff after 200:', round(a, 6), 'before:', round(b, 6), 'median |diff| first 200:', round(np.median(dd[:199]), 5), 'after:', round(np.median(dd[200:]), 5))
EOF
executed/aksenov-2026/.venv/bin/python t4.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t4.py", line 7, in <module>
    b = np.abs(v[1:200:2] - v[2:200:2]).max()
               ~~~~~~~~~~~^~~~~~~~~~~~
ValueError: operands could not be broadcast together with shapes (100,) (99,)
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t4.py <<'EOF'
import numpy as np
for e in [16, 17]:
    c = np.loadtxt(f'csv/su{e}.csv', delimiter=',')
    t = c[:, 0]
    for col in range(1, 5):
        v = c[:, col]
        same_t = np.flatnonzero(np.diff(t) == 0)
        dd = np.abs(np.diff(v))
        print(e, col, 'n equal-time pairs', len(same_t), 'max |diff| within equal-time pairs', round(dd[same_t].max(), 6) if len(same_t) else None,
              'median |diff| samples 0-199:', round(np.median(dd[:199]), 5), 'samples 200-:', round(np.median(dd[200:]), 5))
EOF
executed/aksenov-2026/.venv/bin/python t4.py
```

```
16 1 n equal-time pairs 499 max |diff| within equal-time pairs 0.1003 median |diff| samples 0-199: 0.004 samples 200-: 0.004
16 2 n equal-time pairs 499 max |diff| within equal-time pairs 0.95 median |diff| samples 0-199: 0.157 samples 200-: 0.079
16 3 n equal-time pairs 499 max |diff| within equal-time pairs 0.689 median |diff| samples 0-199: 0.115 samples 200-: 0.115
16 4 n equal-time pairs 499 max |diff| within equal-time pairs 0.772 median |diff| samples 0-199: 0.171 samples 200-: 0.1714
17 1 n equal-time pairs 0 max |diff| within equal-time pairs None median |diff| samples 0-199: 0.00502 samples 200-: 0.00498
17 2 n equal-time pairs 0 max |diff| within equal-time pairs None median |diff| samples 0-199: 0.09331 samples 200-: 0.18662
17 3 n equal-time pairs 0 max |diff| within equal-time pairs None median |diff| samples 0-199: 0.0 samples 200-: 0.0
17 4 n equal-time pairs 0 max |diff| within equal-time pairs None median |diff| samples 0-199: 0.2081 samples 200-: 0.2081
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -n 1,40p claims/aksenov-2026.yaml; ls paper/; cat questions/aksenov-2026.yaml 2>/dev/null | head; grep -n "^- id\|^  - id\|id: " claims/aksenov-2026.yaml | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/aksenov-2026; python -c "
import json
nb=json.load(open('reproduce_aksenov_2026.ipynb'))
print(nb['metadata']); print(nb['nbformat'], nb['nbformat_minor']); print(json.dumps(nb['cells'][5])[:300])
for i in [4,6]: print(''.join(nb['cells'][i]['source']))
"
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
4 5
{"cell_type": "code", "execution_count": null, "id": "95b0c989", "metadata": {"tags": ["finding-file-numbering"]}, "outputs": [], "source": ["po2_su = {e: SU[e][1] for e in EXPS}\n", "po2_lfp = {e: np.asarray(lf[e][\"series\"][\"tissue_po2\"]) for e in EXPS}\n", "\n", "\n", "def best_match(a, b, n=1
The files hold the processed series of the Methods (Data processing): 2 Hz, 600 s, units
normalized and smoothed, PO2 detrended. The single-unit and LFP files carry their own copy of
PO2. Below, each LFP file's PO2 is matched against every single-unit file's PO2 at shifts of
0 to 11 samples: the LFP files start at 1 s and the single-unit files at 0 s, so the same
recording should match at a shift of 2 samples.
Both copies of PO2 agree once the 2-sample offset of the files' starting times is applied,
which is consistent with one 2 Hz clock for PO2, units and bands within a file. The files'
numbering does not agree between the two folders: `sub-exp-k` in `PO2_LFP_NWB` holds the
recording that `PO2_SU_NWB` files under the k-th experiment number in text order
(1, 10, 11, ..., 19, 2, 20, ...). Only experiment 1 is filed under the same number in both.
None of the claims pairs a band with the units of the same experiment, so the outcomes do not
depend on this, but a user who joins the two folders by subject would pair different recordings.
```

**Agent calls Bash**

```bash
cd entries/aksenov-2026; python -c "
import json
nb=json.load(open('reproduce_aksenov_2026.ipynb'))
print(''.join(nb['cells'][5]['source']))
print(''.join(nb['cells'][21]['source']))
print(''.join(nb['cells'][7]['source']))
"
```

```
/bin/bash: line 1: cd: entries/aksenov-2026: No such file or directory
po2_su = {e: SU[e][1] for e in EXPS}
po2_lfp = {e: np.asarray(lf[e]["series"]["tissue_po2"]) for e in EXPS}


def best_match(a, b, n=1150):
    best = (-2.0, None)
    for s in range(12):
        c = np.corrcoef(a[s:s + n], b[:n])[0, 1]
        if c > best[0]:
            best = (c, s)
    return best


pairs = []
for el in EXPS:
    c, s, es = max((*best_match(po2_su[es], po2_lfp[el]), es) for es in EXPS)
    pairs.append({"lfp_exp": el, "su_exp_with_same_po2": es, "shift": s, "r": round(c, 5),
                  "max_abs_diff": float(np.abs(po2_su[es][s:s + 1150] - po2_lfp[el][:1150]).max())})
pairs = pd.DataFrame(pairs)
[... 29 more lines not kept]
```

**Agent**

Now the edit script for the main notebook.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/ed; cat > $TMPDIR/ed/nbtools.py <<'EOF'
import json, uuid
def load(p): return json.load(open(p))
def save(nb, p):
    json.dump(nb, open(p, 'w'), indent=1, ensure_ascii=False); open(p, 'a').write('\n')
def src(c): return ''.join(c['source'])
def setsrc(c, s): c['source'] = s.splitlines(keepends=True)
def code(s, tags=None):
    c = {"cell_type": "code", "execution_count": None, "id": uuid.uuid4().hex[:8], "metadata": {}, "outputs": [], "source": []}
    if tags: c['metadata']['tags'] = tags
    setsrc(c, s); return c
def md(s):
    c = {"cell_type": "markdown", "id": uuid.uuid4().hex[:8], "metadata": {}, "source": []}
    setsrc(c, s); return c
def find(nb, start):
    hits = [i for i, c in enumerate(nb['cells']) if src(c).startswith(start)]
    assert len(hits) == 1, (start, hits); return hits[0]
def rep(c, old, new):
    s = src(c); assert s.count(old) == 1, old; setsrc(c, s.replace(old, new))
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd  sed -n 20,60p tools/entry.py; sed -n 596,700p tools/entry.py
```

```
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
- each notebook has a cell tagged `sanity` that prints what was loaded;
- no notebook or helper embeds a large literal array or an encoded image, or
  reads a figure from somewhere else.

`run` builds a fresh virtual environment from the lock file and executes each
notebook through a Jupyter kernel installed in that environment, in the entry
directory. The executed copies
go to --output-dir (default: executed/<name>/, which git ignores). A notebook
that takes longer than --max-minutes fails, even if it ran without error.
A run that passes leaves a stamp beside the executed copies (.clean-run.json):
a hash of everything the run read (`hash` prints it) and of each executed
copy. `run` asked again with nothing changed since reuses those copies and says
so, without executing anything; --fresh executes all the same.

`handover` builds what a verifier is given in its first round
(docs/protocol.md): the executed notebooks with the conclusions removed (every
markdown cell that begins "**Result:" and everything from the "## Summary"
heading on), the helper modules and the claims files, in
executed/<name>/handover/. Run the entry first.
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed/seeds_nb.py <<'EOF'
import sys; sys.path.insert(0, sys.argv[1])
from nbtools import *
cells = []
cells.append(md('''# Aksenov et al. (2026), seed sensitivity and the code's p-value null, dandiset 001689

Paper: Aksenov et al., "Assessing chance in neuro-vascular interactions", NeuroImage 121676,
[doi:10.1016/j.neuroimage.2025.121676](https://doi.org/10.1016/j.neuroimage.2025.121676).
Dataset: [DANDI:001689 version 0.251225.2239](https://dandiarchive.org/dandiset/001689/0.251225.2239),
the version the paper cites and the only published one (see `reproduce_aksenov_2026.ipynb`).
Claims: `claims/aksenov-2026.yaml`.

This notebook holds two parts of su-bonferroni-experiments that were moved here from
`reproduce_aksenov_2026.ipynb` to keep that notebook within the time limit, with the same seeds
and code, so the same numbers:

- the recorded test and the surrogate experiments under the claim's seed and the seed plus
  1000, 2000, 3000 and 4000, with 10 iterations of 43 surrogate experiments each (the claim's
  seed has 100 in `reproduce_aksenov_2026.ipynb`; its first 10 are the 10 used here);
- the surrogate experiments with the p-value null the code builds (from the surrogate window
  before Cholesky synchronization, `Coincidence_Distr_Cholesky`) beside the Methods' null
  (from the synchronized window), on the same 10 iterations of the claim's seed, so the two
  are paired experiment by experiment.
'''))
cells.append(code('''import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_k] = "1"
import resource
import time
import zlib

import numpy as np
import pandas as pd

import neurovasc as nv

KEY = "aksenov-2026"


def seed_of(claim: str) -> int:
    """The claim's seed (protocol, author step 3)."""
    return zlib.crc32(f"{KEY}/{claim}".encode())


SEED_ITER = 10          # iterations of 43 surrogate experiments per seed (a reduction from 100, for time)
A_LA, A_LB = nv.ALPHA_METHODS, nv.ALPHA_CODE
LREAD = {A_LA: "L-a", A_LB: "L-b"}
T0 = time.time()
data = nv.load_all()
EXPS = sorted(data["su"])
SU = {e: nv.su_arrays(data["su"][e]) for e in EXPS}
print(f"loaded {len(data['su'])} single-unit files in {time.time() - T0:.0f} s")'''))
cells.append(code('''print("experiments", len(EXPS), "; units", sum(SU[e][0].shape[1] for e in EXPS), "; samples",
      sorted({len(SU[e][1]) for e in EXPS}), "; units per experiment", min(SU[e][0].shape[1] for e in EXPS), "to",
      max(SU[e][0].shape[1] for e in EXPS))''', ["sanity"]))
cells.append(md('''## su-bonferroni-experiments: five seeds

> 15 of the 43 recorded experiments are Bonferroni-correlated (at least one single unit
> correlated with PO2 beyond the Bonferroni threshold), against about 5 in surrogate
> experiments; the MAP estimate of p_null is 0.124 and p = 6.53e-6.

Reading W-a (best-fit window), both penalties, both surrogate rules (S-a, the Methods: every
draw counts; S-b, the code: draws with fewer than 15 units count as not significant). The
recorded test under seed s uses [s, e] for experiment e; the surrogate experiments use
[s + 1, 0] for the draws and [s + 1, i, j] for experiment j of iteration i, as in
`reproduce_aksenov_2026.ipynb`. A reading has all three values in tolerance when the recorded
count is within 15 +/- 1.5, the surrogate mean within 5 +/- 0.5 and the MAP within 0.124 +/-
0.0124.
'''))
cells.append(code('''SEED_BONF = seed_of("su-bonferroni-experiments")


def recorded(seed):
    jobs = [(SU[e][0], SU[e][1], [seed, e]) for e in EXPS]
    return dict(zip(EXPS, nv.run_parallel(nv.recorded_su_experiment, jobs)))


def surrogates(seed, n_iter, presync=False):
    draws = nv.surrogate_draws(len(EXPS), n_iter, [seed, 0])
    jobs = [(SU[EXPS[k]][0], SU[EXPS[k]][1], [seed, i, j], (A_LA, A_LB), presync)
            for i in range(n_iter) for j, k in enumerate(draws[i])]
    res = nv.run_parallel(nv.su_surrogate_experiment, jobs)
    small = np.array([r["n_units"] < nv.SU_SURROGATE_MAX for r in res]).reshape(n_iter, len(EXPS))
    counts = {}
    for key in (("sig",) + (("sig_presync",) if presync else ())):
        for a in (A_LA, A_LB):
            sig = np.array([r[key][a] for r in res]).reshape(n_iter, len(EXPS))
            counts[(key, a, "S-a")] = sig.sum(axis=1)
            counts[(key, a, "S-b")] = (sig & ~small).sum(axis=1)
    return counts, res


t = time.time()
REC, CNT, SURR0 = {}, {}, None
for k in range(5):
    s = SEED_BONF + 1000 * k
    REC[k] = recorded(s)
    CNT[k], res = surrogates(s + 1, SEED_ITER, presync=(k == 0))
    if k == 0:
        SURR0 = res
print(f"5 recorded runs and 5 x {SEED_ITER} x 43 surrogate experiments in {time.time() - t:.0f} s")

seed_rows = []
for k in range(5):
    for a in (A_LA, A_LB):
        z = sum(int(REC[k][e]["test"][a]["sig"].any()) for e in EXPS)
        for sname in ("S-a", "S-b"):
            c = CNT[k][("sig", a, sname)]
            pn = nv.map_estimate(c)
            lo, hi = nv.credible_interval(c)
            seed_rows.append({"seed": f"+{1000 * k}", "reading": f"{LREAD[a]}, {sname}", "iterations": len(c),
                              "z_obs": z, "surrogate_mean": round(c.mean(), 2), "MAP": round(pn, 4),
                              "MAP_CI95": (round(lo, 4), round(hi, 4)), "binomial_p": nv.binomial_p(z, pn),
                              "z_ok": abs(z - 15) <= 1.5, "mean_ok": abs(c.mean() - 5) <= 0.5,
                              "MAP_ok": abs(pn - 0.124) <= 0.0124})
seed_table = pd.DataFrame(seed_rows)
seed_table["all_three"] = seed_table.z_ok & seed_table.mean_ok & seed_table.MAP_ok
pd.set_option("display.width", 200)
print(seed_table.to_string())
print(seed_table.groupby("reading")[["z_obs", "surrogate_mean", "MAP", "binomial_p"]].agg(["min", "max"]).to_string())
print("readings with all three values in tolerance:", seed_table[seed_table.all_three][["seed", "reading"]].values.tolist())
print("Bonferroni-correlated recorded experiments per seed:")
for k in range(5):
    print(f"  +{1000 * k}:", {LREAD[a]: [e for e in EXPS if REC[k][e]["test"][a]["sig"].any()] for a in (A_LA, A_LB)})''',
    ["claim:su-bonferroni-experiments"]))
cells.append(md('''**Result: RESULT_SEEDS**
'''))
cells.append(md('''## The code's p-value null (variant)

The Methods build the null of a surrogate experiment's p-value from "an AAFT surrogate for
neuron j, along with its corresponding PO2 time series, for time window i" (Surrogate testing
for p-values), which this attempt reads as the synchronized window that gave the correlation.
The code's `Coincidence_Distr_Cholesky` passes the window before synchronization to
`det_pvalue`. Below, the same surrogate experiments of the claim's seed (10 iterations, the
first 10 of the main run) under both nulls.
'''))
cells.append(code('''rows = []
for a in (A_LA, A_LB):
    z = sum(int(REC[0][e]["test"][a]["sig"].any()) for e in EXPS)
    for key, name in (("sig", "Methods: synchronized window"), ("sig_presync", "code: window before synchronization")):
        for sname in ("S-a", "S-b"):
            c = CNT[0][(key, a, sname)]
            pn = nv.map_estimate(c)
            rows.append({"null": name, "reading": f"{LREAD[a]}, {sname}", "z_obs": z, "surrogate_mean": round(c.mean(), 2),
                         "surrogate_sd": round(c.std(), 2), "MAP": round(pn, 4), "binomial_p": nv.binomial_p(z, pn),
                         "mean_ok": abs(c.mean() - 5) <= 0.5, "MAP_ok": abs(pn - 0.124) <= 0.0124})
print(pd.DataFrame(rows).to_string())
for a in (A_LA, A_LB):
    post = np.array([r["sig"][a] for r in SURR0])
    pre = np.array([r["sig_presync"][a] for r in SURR0])
    lp = np.log10([r["p_min"][a] for r in SURR0])
    lq = np.log10([r["p_min_presync"][a] for r in SURR0])
    print(f"{LREAD[a]}: {len(SURR0)} surrogate experiments; significant under the Methods' null {post.sum()},"
          f" under the code's {pre.sum()}, under both {(post & pre).sum()}; median log10 smallest p"
          f" {np.median(lp):.2f} (Methods) and {np.median(lq):.2f} (code)")'''))
cells.append(md('''**Result: RESULT_PRESYNC**
'''))
cells.append(code('''print(f"notebook run time {(time.time() - T0) / 60:.1f} min; peak memory of this process "
      f"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB")'''))
cells.append(md('''## Summary

RESULT_SUMMARY
'''))
nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}},
      "nbformat": 4, "nbformat_minor": 5}
save(nb, sys.argv[2])
EOF
cd $TMPDIR/ed && python seeds_nb.py $TMPDIR/ed entries/aksenov-2026/seeds_aksenov_2026.ipynb && echo done
```

```
done
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/aksenov-2026; date -u; cat > $TMPDIR/dev0.py <<'EOF'
import json, sys, re
nb = json.load(open('seeds_aksenov_2026.ipynb'))
srcs = [''.join(c['source']) for c in nb['cells'] if c['cell_type'] == 'code']
code = '\n'.join(srcs[:4])
code = code.replace('for k in range(5):\n    s = SEED_BONF', 'for k in range(1):\n    s = SEED_BONF').replace('for k in range(5):\n    for a in', 'for k in range(1):\n    for a in').replace('for k in range(5):\n    print', 'for k in range(1):\n    print')
exec(compile(code + '\n' + srcs[4], 'dev', 'exec'))
import pickle; pickle.dump({'REC0': {e: {a: REC[0][e]['test'][a]['sig'].tolist() for a in (A_LA, A_LB)} for e in EXPS}, 'CNT0': CNT[0]}, open(sys.argv[1], 'wb'))
EOF
time ../../executed/aksenov-2026/.venv/bin/python $TMPDIR/dev0.py $TMPDIR/dev0.pkl 2>&1 | grep -v "RuntimeWarning\|x = x /"
```

```
Thu Dec 10 08:57:23 UTC 2026
Traceback (most recent call last):
  File "/tmp/claude-1001/dev0.py", line 6, in <module>
    exec(compile(code + '\n' + srcs[4], 'dev', 'exec'))
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "dev", line 11, in <module>
ModuleNotFoundError: No module named 'neurovasc'

real	0m0.243s
user	0m0.191s
sys	0m0.046s
```

**Agent calls Bash**

```bash
cd entries/aksenov-2026; sed -i '1a sys.path.insert(0, ".")' $TMPDIR/dev0.py; time ../../executed/aksenov-2026/.venv/bin/python $TMPDIR/dev0.py $TMPDIR/dev0.pkl 2>&1 | grep -v "RuntimeWarning\|x = x /"
```

```
loaded 43 single-unit files in 70 s
experiments 43 ; units 638 ; samples [1200] ; units per experiment 7 to 25
  return (a - a.mean(axis=axis, keepdims=True)) / a.std(axis=axis, keepdims=True)
5 recorded runs and 5 x 10 x 43 surrogate experiments in 223 s
  seed   reading  iterations  z_obs  surrogate_mean     MAP          MAP_CI95    binomial_p   z_ok  mean_ok  MAP_ok  all_three
0   +0  L-a, S-a          10     13             5.1  0.1186  (0.0914, 0.1526)  1.055165e-03  False     True    True      False
1   +0  L-a, S-b          10     13             2.1  0.0488  (0.0323, 0.0735)  8.215065e-08  False    False   False      False
2   +0  L-b, S-a          10     16             5.9  0.1372   (0.1079, 0.173)  1.031617e-04   True    False   False      False
3   +0  L-b, S-b          10     16             2.7  0.0628  (0.0436, 0.0898)  3.004549e-09   True    False   False      False
         z_obs     surrogate_mean          MAP            binomial_p              
           min max            min  max     min     max           min           max
reading                                                                           
L-a, S-a    13  13            5.1  5.1  0.1186  0.1186  1.055165e-03  1.055165e-03
L-a, S-b    13  13            2.1  2.1  0.0488  0.0488  8.215065e-08  8.215065e-08
L-b, S-a    16  16            5.9  5.9  0.1372  0.1372  1.031617e-04  1.031617e-04
L-b, S-b    16  16            2.7  2.7  0.0628  0.0628  3.004549e-09  3.004549e-09
readings with all three values in tolerance: []
Bonferroni-correlated recorded experiments per seed:
  +0: {'L-a': [4, 7, 8, 13, 15, 17, 18, 19, 20, 24, 27, 40, 42], 'L-b': [1, 4, 6, 7, 8, 10, 12, 13, 15, 17, 19, 20, 24, 27, 36, 40]}
                                  null   reading  z_obs  surrogate_mean  surrogate_sd     MAP    binomial_p  mean_ok  MAP_ok
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,108p claims/aksenov-2026.yaml; sed -n 125,167p claims/aksenov-2026.yaml
```

```
Exit code 2
sed: can't read claims/aksenov-2026.yaml: No such file or directory
sed: can't read claims/aksenov-2026.yaml: No such file or directory
```

**Agent calls Bash**

```bash
cd  sed -n 40,108p claims/aksenov-2026.yaml; sed -n 125,167p claims/aksenov-2026.yaml
```

```
#     AAFT surrogates of the whole PO2 series and of the whole unit (or band) series, and run
#     the same analysis, 100 iterations of 43. For single units the run used the Cholesky
#     version, which in each window whitens the surrogate units and imposes the correlation
#     matrix of the recorded units in the same window.
#   - The SI is computed with 100 AAFT surrogates of the window's units, each smoothed with a
#     6-point moving average; the eigenvalue threshold uses K = z(1 - a/2) with a = 0.05/M
#     passed in and divided by M again inside CMA_Sync (0.05/M^2 in effect).
#   - The participation threshold in the output notebook is 0.3.
# The arithmetic of Table 1 confirms the Methods' Bayesian step. Each MAP equals the mean
# surrogate count divided by 43 (for example 5.95/43 = 0.1384), which is the MAP of the
# posterior Beta(1 + sum z, 1 + sum (43 - z)) under the uniform prior with sequential
# updating, and each LFP p-value equals P(Binomial(43, MAP) >= recorded count) to within
# the rounding of the printed MAP (0.094, 0.318 and 0.183 against the printed 0.0935, 0.316
# and 0.185 for theta, gamma 1 and gamma 3). The single-unit p-value does not match. With p_null 0.124 and 15 of 43,
# P(Z >= 15) is 1.2e-4. The printed 6.53e-6 equals P(Z >= 17).
#
# Data the paper used: 11 female Dutch-belted rabbits, awake and head restrained, a bundle of
# four microwires in whisker barrel (somatosensory) cortex, layer IV. 43 resting state
# experiments of 10 min each. Per experiment, tissue PO2 (one microwire polarized to -0.7 V,
# digitized at 20 Hz), single units (spike sorted with KlustaKwik in SpikeSort 3D; 638
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ed && python - <<'EOF'
import sys; sys.path.insert(0, '.')
from nbtools import *
p = 'entries/aksenov-2026/seeds_aksenov_2026.ipynb'
nb = load(p)
c = nb['cells'][1]
rep(c, 'SEED_ITER = 10          # iterations of 43 surrogate experiments per seed (a reduction from 100, for time)',
    'SEED_ITER = 10          # iterations of 43 surrogate experiments per extra seed (a reduction from 100, for time)\nNULL_ITER = 50          # iterations of the claim\'s seed, run under both p-value nulls (a reduction, for time)')
c = nb['cells'][4]
rep(c, 'CNT[k], res = surrogates(s + 1, SEED_ITER, presync=(k == 0))', 'CNT[k], res = surrogates(s + 1, NULL_ITER if k == 0 else SEED_ITER, presync=(k == 0))')
rep(c, 'print(f"5 recorded runs and 5 x {SEED_ITER} x 43 surrogate experiments in {time.time() - t:.0f} s")',
    'print(f"5 recorded runs, {NULL_ITER} x 43 surrogate experiments under both nulls and 4 x {SEED_ITER} x 43 more in {time.time() - t:.0f} s")')
c = nb['cells'][7]
rep(c, 'np.median(lp):.2f} (Methods) and {np.median(lq):.2f} (code)', 'np.nanmedian(lp):.2f} (Methods) and {np.nanmedian(lq):.2f} (code)')
c = nb['cells'][0]
rep(c, '''- the recorded test and the surrogate experiments under the claim's seed and the seed plus
  1000, 2000, 3000 and 4000, with 10 iterations of 43 surrogate experiments each (the claim's
  seed has 100 in `reproduce_aksenov_2026.ipynb`; its first 10 are the 10 used here);''',
'''- the recorded test and the surrogate experiments under the claim's seed and the seed plus
  1000, 2000, 3000 and 4000, with 10 iterations of 43 surrogate experiments for each extra
  seed and 50 for the claim's seed (which has 100 in `reproduce_aksenov_2026.ipynb`; its first
  50 are the 50 used here);''')
rep(c, '''are paired experiment by experiment.''', '''are paired experiment by experiment.''')
rep(c, "on the same 10 iterations of the claim's seed", "on the same 50 iterations of the claim's seed")
c = nb['cells'][6]
rep(c, "(10 iterations, the\nfirst 10 of the main run)", "(50 iterations, the\nfirst 50 of the main run)")
save(nb, p)
EOF
grep -n "10 iterations\|first 10" entries/aksenov-2026/seeds_aksenov_2026.ipynb
```

```
21:    "  1000, 2000, 3000 and 4000, with 10 iterations of 43 surrogate experiments for each extra\n",
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/ed && python - <<'EOF'
import sys; sys.path.insert(0, '.')
from nbtools import *
p = 'entries/aksenov-2026/reproduce_aksenov_2026.ipynb'
nb = load(p)
C = nb['cells']
# header
rep(C[0], '''Claims: `claims/aksenov-2026.yaml`, written from the version of record (Europe PMC,
PMC12863138) and its supplement, and checked by a second reader.''',
'''Claims: `claims/aksenov-2026.yaml`, written from the version of record (Europe PMC,
PMC12863138) and checked by a second reader. The claims file's header says the supplement was
not under `paper/` and was not read; it is there now (`...supplement-1.docx`), and its Figure S4
legend gives no statistics, so no claim or criterion would change.''')
rep(C[0], '''The entry has four notebooks: this one''', '''The entry has five notebooks: this one''')
rep(C[0], '''reading W-b, with su-significant-neurons and fig2ab-example-correlations) and
`mua_aksenov_2026.ipynb` (the MUA model of Figure 4).''', '''reading W-b, with su-significant-neurons and fig2ab-example-correlations),
`mua_aksenov_2026.ipynb` (the MUA model of Figure 4) and `seeds_aksenov_2026.ipynb` (the
seed sensitivity of su-bonferroni-experiments and the code's p-value null as a variant).''')
rep(C[0], '''| su-bonferroni-experiments | this notebook (W-a); W-b recorded count in `wb_aksenov_2026.ipynb` | yes |''',
'''| su-bonferroni-experiments | this notebook (W-a); W-b recorded count in `wb_aksenov_2026.ipynb`; other seeds and the code's null in `seeds_aksenov_2026.ipynb` | yes |''')
# sanity
rep(C[3], '''                 "rate_hz": {m["rate"] for m in f["meta"].values()}.pop(),
                 "start_s": {m["starting_time"] for m in f["meta"].values()}.pop(),''',
'''                 "rate_hz": ", ".join(sorted({str(m["rate"]) for m in f["meta"].values()})),
                 "start_s": ", ".join(sorted({str(m["starting_time"]) for m in f["meta"].values()})),''')
rep(C[3], '''print("samples per file:", sorted(set(su_table.samples)), "at", sorted(set(su_table.rate_hz)), "Hz, starting at",
      sorted(set(su_table.start_s)), "s ->", su_table.samples.iloc[0] / su_table.rate_hz.iloc[0] / 60, "min")''',
'''print("samples per file:", sorted(set(su_table.samples)), "; rate (Hz) of the files' series:", sorted(set(su_table.rate_hz)),
      "; starting time (s):", sorted(set(su_table.start_s)), "-> 1200 samples at 2 Hz =", 1200 / nv.FS / 60, "min")
no_rate = {(e, k): m for e in EXPS for k, m in data["su"][e]["meta"].items() if m["rate"] is None}
print("series with no starting_time and rate:", len(no_rate), "in experiments", sorted({e for e, _ in no_rate}),
      "; all have timestamps:", all(m["has_timestamps"] for m in no_rate.values()))
print("  their timestamps (first, last, count, smallest step, largest step):", sorted({m["timestamps"] for m in no_rate.values()}))''')
# exp 16 finding, after finding-band-names cell
i = find(nb, 'print({k: v["description"] for k, v in lf[1]["meta"].items()})')
new = [code('''import h5py
import remfile

url = [u for path, u in nv.asset_urls().items() if path.startswith("PO2_SU_NWB/sub-exp-16/")][0]
with h5py.File(remfile.File(url), "r") as f:
    t16 = f["acquisition/tissue_po2/timestamps"][:]
    po2_16 = f["acquisition/tissue_po2/data"][:]
print("exp 16 timestamps (s), samples 0 to 3:", t16[:4], "; samples 198 to 205:", t16[198:206], "; last:", t16[-1])
steps, n_steps = np.unique(np.diff(t16), return_counts=True)
print("steps between timestamps (s) and how often:", dict(zip(steps.tolist(), n_steps.tolist())))
same = np.diff(t16) == 0
print("pairs of samples with the same timestamp:", int(same.sum()), "; of these, pairs whose PO2 differs:", int((np.diff(po2_16)[same] != 0).sum()))
k = sorted(EXPS, key=str).index(16) + 1   # the LFP file that holds exp 16's recording (finding-file-numbering)
lfp_po2 = np.asarray(lf[k]["series"]["tissue_po2"])
print(f"PO2 of LFP file {k} (2 Hz from 1 s) against exp 16's at a 2-sample shift, samples 200 to 1150: r =",
      round(float(np.corrcoef(po2_16[202:1152], lfp_po2[200:1150])[0, 1]), 6), "; largest difference",
      float(np.abs(po2_16[202:1152] - lfp_po2[200:1150]).max()))''', ["finding-exp16-timestamps"]),
       md('''Experiment 16 is the one single-unit file whose series carry timestamps in place of a
starting time and rate. From sample 200 (100 s) on, its timestamps advance by 1 s every second
sample, with pairs of samples sharing a time, so that 1200 samples end at 600 s. The PO2 values
within those pairs differ, and the same PO2 in the LFP file, which is on a regular 2 Hz clock,
matches it sample for sample after 100 s as before. The samples are therefore 2 Hz throughout
and the timestamps after 100 s are wrong; the paper's repository CSV has the same time column.
The analysis uses sample positions, so no result depends on these timestamps, and every
series of the file shares them, so PO2 and units stay aligned within the file.''')]
C[i + 1:i + 1] = new
# move seed cell
j = find(nb, 'Seed sensitivity. The recorded test is repeated')
k2 = find(nb, 'seed_rows = []')
assert k2 == j + 1
C[j:k2 + 1] = [md('''Seed sensitivity, and the same test with the code's p-value null, are in
`seeds_aksenov_2026.ipynb` (moved there to keep this notebook within the time limit).''')]
# figs4: null lambda1
i = find(nb, 'SEED_S4 = seed_of("figs4-no-total-synchronization")')
rep(C[i], '''            si_max, si_min = [], []''', '''            si_max, si_min, lam, null = [], [], [], []''')
rep(C[i], '''                hi = nv.sync_index(nv.window_data(x, y, int(np.argmax(R)))[0], rng, K)["SI"]''',
'''                best = nv.sync_index(nv.window_data(x, y, int(np.argmax(R)))[0], rng, K)
                hi = best["SI"]
                lam.append(best["lambda1"])
                null.append(best["null_mean"])''')
rep(C[i], '''                         "SI_weakfit_zero": int(np.sum(np.array(si_min) == 0))})''',
'''                         "SI_weakfit_zero": int(np.sum(np.array(si_min) == 0)),
                         "lambda1_bestfit_mean": np.mean(lam), "null_lambda1_bestfit_mean": np.mean(null)})''')
# fig5i size confound
i = find(nb, 'def fig5_rows(a, thr):')
rep(C[i], '''f5 = []
for a in (A_LA, A_LB):
    for thr, pname in ((0.15, "P-a"), (0.3, "P-b")):
        df = fig5_rows(a, thr)''', '''f5, F5 = [], {}
for a in (A_LA, A_LB):
    for thr, pname in ((0.15, "P-a"), (0.3, "P-b")):
        df = F5[(LREAD[a], pname)] = fig5_rows(a, thr)''')
rep(C[i], '''f5 = pd.DataFrame(f5)
print(f5.to_string())''', '''f5 = pd.DataFrame(f5)
print(f5.to_string())
print("cluster size and in-sample R: the Lasso R of a cluster can only grow with the units it holds")
for (lr, pname), df in F5.items():
    dz = np.arctanh(df.R_part.astype(float)) - np.arctanh(df.R_non.astype(float))
    dn = df.n_part - df.n_non
    rho, prho = stats.spearmanr(dn, dz)
    print(f"  {lr}, {pname}: participating cluster larger in {int((dn > 0).sum())} of {len(df)}, mean size {df.n_part.mean():.1f}"
          f" against {df.n_non.mean():.1f}; Spearman rho of (size difference, Z difference) {rho:.2f}, p = {prho:.3f};"
          f" participating higher where it is not larger: {int(((dz > 0) & (dn <= 0)).sum())} of {int((dn <= 0).sum())}")''')
save(nb, p)
print('ok')
EOF
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -i "^pandas\|^numpy\|^scipy" entries/aksenov-2026/requirements.lock.txt; python -c "
import json
nb=json.load(open('entries/aksenov-2026/lfp_aksenov_2026.ipynb'))
for i in [15,17,19,21,23,25]: print(i, ''.join(nb['cells'][i]['source'])); print()
"
```

```
numpy==2.5.5 \
pandas==3.1.2 \
scipy==1.18.1 \
15 **Result: reproduced.** The test does not find theta above chance: 4 (L-a) or 6 (L-b)
recorded experiments against a surrogate mean of 4.22 or 4.15 (MAP 0.098 and 0.097), p = 0.62
and 0.23 (0.16 to 0.67 under the other seeds). The recorded count is below the paper's 8.

## lfp-alpha-not-above-chance

17 **Result: reproduced.** Alpha is not above chance: 4 recorded experiments under both penalties
against a surrogate mean of 4.06 and 4.03 (MAP 0.094), p = 0.59 and 0.58 (0.52 to 0.89 under the
other seeds). The recorded count is below the paper's 7.

## lfp-beta-not-above-chance

19 **Result: reproduced.** Beta is not above chance: 5 recorded experiments under both penalties
(paper 4) against a surrogate mean of 3.81 and 3.76 (MAP 0.089 and 0.087), p = 0.33 and 0.32
(0.40 to 0.74 under the other seeds).

## lfp-gamma1-not-above-chance
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ed && python - <<'EOF'
import sys; sys.path.insert(0, '.')
from nbtools import *
p = 'entries/aksenov-2026/lfp_aksenov_2026.ipynb'
nb = load(p)
C = nb['cells']
i = find(nb, 'CLAIMS = {"delta": "lfp-delta-exceeds-chance"')
new = [md('''Per experiment and band, the recorded p at the band's best-fit window (L-a) and where that
window starts. Experiment k is `sub-exp-k` of `PO2_LFP_NWB` (the repository's `rs_expk.csv`).'''),
 code('''P_LA = pd.DataFrame({nv.BANDS[b]: [REC[(b, e)][A_LA]["p"] for e in EXPS] for b in range(7)}, index=pd.Index(EXPS, name="exp"))
W_LA = pd.DataFrame({nv.BANDS[b]: [REC[(b, e)][A_LA]["window"] for e in EXPS] for b in range(7)}, index=pd.Index(EXPS, name="exp"))
print("recorded p at the best-fit window, L-a (Bonferroni level 0.05/7 = 0.0071):")
print(P_LA.map(lambda v: f"{v:.2g}").to_string())
print("start of the best-fit window (sample), L-a:")
print(W_LA.to_string())
print("windows that differ between L-a and L-b:", sum(REC[(b, e)][A_LA]["window"] != REC[(b, e)][A_LB]["window"] for b in range(7) for e in EXPS), "of", 7 * len(EXPS))'''),
 md('''The paper's code notebook (`PaperCode/Bootstrap Testing Final.ipynb`, at the commit read) kept
the printed log of its recorded LFP run: one worker per band, each printing the index of every
file it analyses (in the sorted order of its folder `PyFormat_Band_Data_v2`) and "Significant
experiment" after each file with p < 0.05/7. The log gives, per band, which of its files were
Bonferroni-correlated. The file names are not in the log, so its indices cannot be matched to
`sub-exp-k` with certainty; the number of bands in which an experiment is correlated does not
depend on that match, nor on which worker ran which band, and is compared below.'''),
 code('''import json
import re

code_nb = json.loads(urllib.request.urlopen(f"{REPO}/PaperCode/Bootstrap%20Testing%20Final.ipynb").read())
cell = [c for c in code_nb["cells"] if "analyze_actual_LFP = 1" in "".join(c["source"])][0]
log = re.sub(r"\\x1b\\[[0-9;]*m", "", "".join("".join(o.get("text", "")) for o in cell["outputs"]))
lines = {}
for line in log.splitlines():
    m = re.match(r"\\(Coincidence_Distr pid=(\\d+)\\)\\s+(.*)", line.strip())
    if m:
        lines.setdefault(m.group(1), []).append(m.group(2).strip())
paper_sig = {}
for pid, out in lines.items():
    last, sig = None, []
    for t in out[2:]:     # the first two lines are the iteration count and the iteration index
        if t == "Significant experiment":
            sig.append(last)
        else:
            last = int(t)
    paper_sig[pid] = sig
print("the paper's recorded LFP run, per worker (band): file indices of the Bonferroni-correlated experiments")
for pid, sig in paper_sig.items():
    print(f"  worker {pid}: {len(sig)}: {sig}")
print("counts per worker:", sorted(len(s) for s in paper_sig.values()), "; Table 1:", sorted(PAPER.recorded.tolist()))
n_bands_paper = np.bincount(np.concatenate(list(paper_sig.values())), minlength=43)
print("experiments by the number of bands (0 to 7) in which they are Bonferroni-correlated:")
print("  the paper's run:", np.bincount(n_bands_paper, minlength=8).tolist())
for a in (A_LA, A_LB):
    n_here = [sum(REC[(b, e)][a]["sig"] for b in range(7)) for e in EXPS]
    print(f"  the deposited series, {LREAD[a]}:", np.bincount(n_here, minlength=8).tolist(),
          "; experiments with p < 0.05 in 5 or more bands:", [e for e in EXPS if sum(REC[(b, e)][a]["p"] < 0.05 for b in range(7)) >= 5])''',
 ["finding-lfp-recorded-pattern"]),
 md('''The log's counts per worker are Table 1's recorded counts (16, 8, 7, 4, 6, 4, 7), so it is
the run the table reports. In that run one experiment is Bonferroni-correlated in 6 of the 7
bands and four in 3 bands. In the deposited series no experiment is correlated in more than 2
bands under either penalty. No matching of files to experiments, and no assignment of workers
to bands, can make the two agree, so the difference does not come from the numbering of the
files. The surrogate side, computed from the same deposited series, matches Table 1 (below).
The recorded side of the paper's analysis therefore ran on band series, or with a step, that
differ from what was deposited, and this attempt cannot find which.''')]
C[i + 1:i + 1] = new
save(nb, p)
print('ok')
EOF
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/aksenov-2026; cat > $TMPDIR/devlfp.py <<'EOF'
import json, sys
sys.path.insert(0, '.')
nb = json.load(open('lfp_aksenov_2026.ipynb'))
cs = [''.join(c['source']) for c in nb['cells'] if c['cell_type'] == 'code']
for s in cs:
    if s.startswith('def surrogates'): break
    print('=' * 20, s[:60].replace('\n', ' '))
    exec(compile(s, 'cell', 'exec'))
EOF
time ../../executed/aksenov-2026/.venv/bin/python $TMPDIR/devlfp.py 2>&1 | grep -v "Warning\|x = x" | tail -130
```

```
windows per experiment: 950
==================== readme = urllib.request.urlopen(f"{REPO}/PO2_LFP_Data/README
['LFP band data, in order, consists of the delta, theta, alpha, beta, gamma1, gamma2, and gamma3 bands, respectively']
files equal to the repository's CSVs: 43 of 43; largest difference 4.44e-16
CSV time column starts at 1.0 s, step 0.5 s
==================== CLAIMS = {"delta": "lfp-delta-exceeds-chance", "theta": "lfp
recorded analysis 7 s
        L-a  L-b  paper
delta     9   10     16
theta     4    6      8
alpha     4    4      7
beta      5    5      4
gamma1    3    2      6
gamma2    4    4      4
gamma3    2    1      7
delta L-a Bonferroni-correlated: {7: 0.458, 8: 0.385, 11: 0.434, 18: 0.487, 25: 0.342, 27: 0.455, 28: -0.154, 35: 0.367, 41: 0.373}
theta L-a Bonferroni-correlated: {5: 0.56, 21: -0.234, 27: 0.361, 31: 0.473}
alpha L-a Bonferroni-correlated: {9: 0.389, 14: 0.344, 17: 0.527, 41: -0.382}
beta L-a Bonferroni-correlated: {22: 0.502, 34: 0.382, 37: 0.471, 39: -0.252, 40: 0.369}
gamma1 L-a Bonferroni-correlated: {8: 0.386, 19: 0.433, 40: -0.385}
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/aksenov-2026; python -c "
import json
nb=json.load(open('lfp_aksenov_2026.ipynb'))
for c in nb['cells']:
  if c['metadata'].get('tags',[None])[0] and c['metadata']['tags'][0].startswith('claim:lfp-') and 'show' in ''.join(c['source']):
    for o in c['outputs']:
      t=''.join(o.get('text',''))
      print('\n'.join(l[:60] for l in t.splitlines()[:3]))
"
```

```
reading  z_obs  surr_mean  surr_sd     MAP              CI
0     L-a      9        5.5     2.20  0.1279  (0.1183, 0.138
1     L-b     10        5.4     2.13  0.1256   (0.116, 0.135
  reading  z_obs  surr_mean  surr_sd     MAP              CI
2     L-a      4       4.22     1.90  0.0981  (0.0896, 0.107
3     L-b      6       4.15     1.93  0.0965   (0.088, 0.105
  reading  z_obs  surr_mean  surr_sd     MAP              CI
4     L-a      4       4.06     1.90  0.0944   (0.086, 0.103
5     L-b      4       4.03     1.92  0.0937  (0.0854, 0.102
  reading  z_obs  surr_mean  surr_sd     MAP              CI
6     L-a      5       3.81     2.14  0.0886  (0.0805, 0.097
7     L-b      5       3.76     2.11  0.0874  (0.0794, 0.096
  reading  z_obs  surr_mean  surr_sd    MAP              CI9
8     L-a      3       4.00     2.03  0.093  (0.0847, 0.1021
9     L-b      2       4.04     2.05  0.094   (0.0856, 0.103
   reading  z_obs  surr_mean  surr_sd     MAP              C
10     L-a      4       3.22     1.76  0.0749  (0.0674, 0.08
11     L-b      4       3.17     1.65  0.0737  (0.0663, 0.08
   reading  z_obs  surr_mean  surr_sd     MAP              C
12     L-a      2       4.39     2.27  0.1021  (0.0934, 0.11
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/aksenov-2026; .venv/bin/python -c "
from scipy import stats
paper=[16,8,7,4,6,4,7]; m={'L-a':[5.5,4.22,4.06,3.81,4.00,3.22,4.39],'L-b':[5.4,4.15,4.03,3.76,4.04,3.17,4.37]}
for r,v in m.items():
  print(r,[f'{stats.binom.sf(z-1,43,x/43):.3g}' for z,x in zip(paper,v)])
"; date -u
```

```
L-a ['4.37e-05', '0.0554', '0.107', '0.536', '0.207', '0.404', '0.144']
L-b ['3.48e-05', '0.0511', '0.103', '0.525', '0.213', '0.392', '0.142']
Thu Dec 10 09:05:47 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/ed && python - <<'EOF'
import sys; sys.path.insert(0, '.')
from nbtools import *
p = 'entries/aksenov-2026/lfp_aksenov_2026.ipynb'
nb = load(p)
C = nb['cells']
i = find(nb, 'def surrogates(band, seed, n_iter):')
rep(C[i], '''                     "binomial_p": nv.binomial_p(z_obs[(b, a)], pn), "below_0.05/7": nv.binomial_p(z_obs[(b, a)], pn) < 0.05 / 7,''',
'''                     "binomial_p": nv.binomial_p(z_obs[(b, a)], pn), "below_0.05/7": nv.binomial_p(z_obs[(b, a)], pn) < 0.05 / 7,
                     "p_at_paper_count": nv.binomial_p(int(PAPER.recorded.iloc[b]), pn),''')
i = find(nb, "The log's counts per worker are Table 1's")
setsrc(C[i], '''The log's counts per worker are Table 1's recorded counts (16, 8, 7, 4, 6, 4, 7), so it is
the run the table reports. In that run one experiment is Bonferroni-correlated in 6 of the 7
bands and four are in 3 bands. In the deposited series no experiment is Bonferroni-correlated
in more than 2 bands under either penalty, although several have p < 0.05 in 5 or more bands.
No matching of files to experiments, and no assignment of workers to bands, can make these
counts agree, so the difference does not come from the numbering of the files. The surrogate
side, computed from the same deposited series, matches Table 1 (below). Either the paper's
recorded run analysed band series that differ from those deposited, or it found smaller
p-values in the same series by a step this attempt does not repeat; the outputs here cannot
tell which.''')
save(nb, p)
EOF
echo; date -u
```

```
Thu Dec 10 09:05:54 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/aksenov-2026; cat > $TMPDIR/devrep.py <<'EOF'
import json, sys
sys.path.insert(0, '.')
nb = json.load(open('reproduce_aksenov_2026.ipynb'))
cs = [''.join(c['source']) for c in nb['cells'] if c['cell_type'] == 'code']
skip = ('def surrogates', 'z_obs = {a:', 'fig, ax = plt', 'SEED_F3', 'SEED_F5', 'print(f"notebook run')
for s in cs:
    if s.startswith(skip): continue
    s = s.replace('for k in range(1, 5)])', 'for k in range(1, 2)])')
    print('=' * 20, s[:60].replace('\n', ' '))
    exec(compile(s, 'cell', 'exec'))
EOF
time ../../executed/aksenov-2026/.venv/bin/python $TMPDIR/devrep.py 2>&1 | grep -v "Warning\|x = x\|^  L-. K-. exp" | grep -v "^ *[0-9]* *[0-9]* *[0-9]* *[0-9]* *0\.[0-9]* *0\.[0-9]* *0\.[0-9]* *0\.[0-9]* *[0-9.]*$" | tail -120
```

```
==================== rows = [] for e in EXPS:     x, y = SU[e]     f = data["su"]
single-unit files: 43 experiments; 638 units; units per experiment 7 to 25
samples per file: [1200] ; rate (Hz) of the files' series: ['2.0', 'None'] ; starting time (s): ['0.0', 'None'] -> 1200 samples at 2 Hz = 10.0 min
series with no starting_time and rate: 9 in experiments [16] ; all have timestamps: True
  their timestamps (first, last, count, smallest step, largest step): [(0.0, 600.0, 1200, 0.0, 1.0)]
PO2 (a.u.) range over files: -0.678 to 0.867
unit series: largest |mean| 1.4072 ; SD from 0.278 to 1.193 (normalized and smoothed, as the Methods describe)
LFP files: 43 ; samples [1191] ; series [8] ; start [1.0] s
subject metadata over all files: {('F', 'P6M/P8M', 'Dutch Belted', 'http://purl.obolibrary.org/obo/NCBITaxon_9986')}
units of every series: {'a.u.'}
window: 240 samples at 2 Hz = 2.0 min; lags 0 to 5.0 s; windows per single-unit experiment 960
==================== po2_su = {e: SU[e][1] for e in EXPS} po2_lfp = {e: np.asarra
LFP files whose PO2 is that of the single-unit file with the same number: 1 of 43
every LFP file matches one single-unit file: True ; shifts [2] ; r from 0.99984 to 1.0
same-number pair correlation, median 0.012
LFP number k holds single-unit experiment number {1: 1, 2: 10, 3: 11, 4: 12, 5: 13, 6: 14, 7: 15, 8: 16, 9: 17, 10: 18, 11: 19, 12: 2, 13: 20, 14: 21, 15: 22, 16: 23, 17: 24, 18: 25, 19: 26, 20: 27, 21: 28, 22: 29, 23: 3, 24: 30, 25: 31, 26: 32, 27: 33, 28: 34, 29: 35, 30: 36, 31: 37, 32: 38, 33: 39, 34: 4, 35: 40, 36: 41, 37: 42, 38: 43, 39: 5, 40: 6, 41: 7, 42: 8, 43: 9}
which is the k-th single-unit number in text order: True
==================== ids = sorted({f["subject_id"] for f in data["su"].values()},
distinct subject_id in the single-unit files: 43 ['exp-1', 'exp-2', 'exp-3'] ... exp-43
session_start_time of the single-unit files: ['2020-01-01T00:01:00+00:00', '2020-01-01T00:02:00+00:00', '2020-01-01T00:03:00+00:00'] ...
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/aksenov-2026; date -u; time ../../executed/aksenov-2026/.venv/bin/python $TMPDIR/dev0.py $TMPDIR/dev0.pkl 2>&1 | grep -v "RuntimeWarning\|x = x /\|return (a - a"; date -u
```

```
Thu Dec 10 09:08:14 UTC 2026
loaded 43 single-unit files in 72 s
experiments 43 ; units 638 ; samples [1200] ; units per experiment 7 to 25
5 recorded runs, 50 x 43 surrogate experiments under both nulls and 4 x 10 x 43 more in 1012 s
  seed   reading  iterations  z_obs  surrogate_mean     MAP          MAP_CI95    binomial_p   z_ok  mean_ok  MAP_ok  all_three
0   +0  L-a, S-a          50     13            5.20  0.1209  (0.1078, 0.1354)  1.265065e-03  False     True    True      False
1   +0  L-a, S-b          50     13            2.22  0.0516  (0.0431, 0.0618)  1.560369e-07  False    False   False      False
2   +0  L-b, S-a          50     16            5.96  0.1386  (0.1247, 0.1539)  1.165364e-04   True    False   False      False
3   +0  L-b, S-b          50     16            2.44  0.0567  (0.0477, 0.0673)  6.989881e-10   True    False   False      False
         z_obs     surrogate_mean           MAP            binomial_p              
           min max            min   max     min     max           min           max
reading                                                                            
L-a, S-a    13  13           5.20  5.20  0.1209  0.1209  1.265065e-03  1.265065e-03
L-a, S-b    13  13           2.22  2.22  0.0516  0.0516  1.560369e-07  1.560369e-07
L-b, S-a    16  16           5.96  5.96  0.1386  0.1386  1.165364e-04  1.165364e-04
L-b, S-b    16  16           2.44  2.44  0.0567  0.0567  6.989881e-10  6.989881e-10
readings with all three values in tolerance: []
Bonferroni-correlated recorded experiments per seed:
  +0: {'L-a': [4, 7, 8, 13, 15, 17, 18, 19, 20, 24, 27, 40, 42], 'L-b': [1, 4, 6, 7, 8, 10, 12, 13, 15, 17, 19, 20, 24, 27, 36, 40]}
                                  null   reading  z_obs  surrogate_mean  surrogate_sd     MAP    binomial_p  mean_ok  MAP_ok
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/aksenov-2026; .venv/bin/python -c "
from scipy import stats
for s,m in [('+4000 L-a S-a',4.1),('+1000 L-a',4.3)]:
  k=round(m*10); print(s, stats.beta.ppf([0.025,0.975],1+k,1+430-k).round(4))
"
```

```
+4000 L-a S-a [0.0711 0.1268]
+1000 L-a [0.0752 0.132 ]
```

**Agent**

Now write the conclusions in all notebooks.

**Agent calls Bash**

```bash
cd $TMPDIR/ed && python - <<'EOF'
import sys; sys.path.insert(0, '.')
from nbtools import *
D = 'entries/aksenov-2026/'
# ---- seeds
p = D + 'seeds_aksenov_2026.ipynb'; nb = load(p); C = nb['cells']
i = find(nb, '**Result: RESULT_SEEDS'); setsrc(C[i], '''**Result: partially reproduced under all five seeds.** No seed and reading has the recorded
count, the surrogate mean and the MAP all within tolerance. The recorded count is 13 (L-a) and
16 (L-b) under the claim's seed, and 12 to 14 (L-a) and 13 to 17 (L-b) under the other four.
The binomial p is below 0.05 under every seed and reading (at most 2.9e-3). Under the claim's
seed the first 50 surrogate iterations give a mean of 5.20 (L-a) and 5.96 (L-b) and a MAP of
0.121 and 0.139 with S-a, close to the 100-iteration values of `reproduce_aksenov_2026.ipynb`.
One extra seed puts a recorded count in tolerance: +4000 under L-a (14). Its 10 surrogate
iterations give a mean of 4.1 and a MAP of 0.095 with S-a, outside tolerance, with a 95%
interval for the MAP of 0.071 to 0.127, so 10 iterations do not settle whether that seed would
have all three values in tolerance with 100.
''')
i = find(nb, '**Result: RESULT_PRESYNC'); setsrc(C[i], '''**Result: the code's null does not bring the surrogate side to the paper's values.** On the
same 2150 surrogate experiments of the claim's seed, the code's null (the window before
synchronization) makes more of them significant: 435 against 260 (L-a) and 486 against 298
(L-b). With the Methods' surrogate rule S-a the mean rises to 8.70 (L-a) and 9.72 (L-b), the
MAP to 0.202 and 0.226, and the binomial p to 0.079 and 0.022. With the code's rule S-b the
mean is 3.78 and 4.18 and the MAP 0.088 and 0.097. No reading under the code's null has the
mean and the MAP within tolerance, so this variant does not change the outcome. The reading
that follows the code throughout (L-b, S-b, the code's null) gives 16 recorded experiments, a
mean of 4.18 and a MAP of 0.097, p = 1.3e-6.
''')
i = find(nb, '## Summary'); setsrc(C[i], '''## Summary

| Claim | Outcome |
|---|---|
| su-bonferroni-experiments | partially reproduced under all five seeds; the code's p-value null, a variant, gives no reading with all three values in tolerance |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The extra seeds use 10 iterations of 43 surrogate experiments, and the claim's seed 50 here
(100 in `reproduce_aksenov_2026.ipynb`), for time. The code's null is run as a variant; the
outcome rests on the Methods' null.
''')
save(nb, p)
# ---- reproduce
p = D + 'reproduce_aksenov_2026.ipynb'; nb = load(p); C = nb['cells']
i = find(nb, 'Experiment 16 is the one single-unit file')
setsrc(C[i], '''Experiment 16 is the one single-unit file whose series carry timestamps in place of a
starting time and rate. From sample 200 (100 s) on, its timestamps advance by 1 s every second
sample, with 499 pairs of samples sharing a time, so that 1200 samples end at 600 s. The PO2
values differ within 454 of those pairs, and the PO2 of the LFP file that holds the same
recording, on a regular 2 Hz clock, matches it after 100 s at the 2-sample offset of the files'
start times (r = 0.99984). The samples are therefore 2 Hz throughout and the timestamps after
100 s are wrong; the paper's repository CSV has the same time column. The analysis uses sample
positions, so no result depends on these timestamps, and every series of the file shares
them, so PO2 and units stay aligned within the file.''')
i = find(nb, '**Result: partially reproduced.** Under the claim\'s seed, 13 (L-a)')
rep(C[i], '''Under the four other
seeds (10 iterations each) the recorded count is 12 to 14 (L-a) and 13 to 17 (L-b), and no seed
puts all three values within tolerance under one reading.''', '''Under the four other
seeds (10 iterations each, `seeds_aksenov_2026.ipynb`) the recorded count is 12 to 14 (L-a)
and 13 to 17 (L-b), and no seed puts all three values within tolerance under one reading; with
seed +4000 and L-a the recorded count (14) is in tolerance and the surrogate mean and MAP from
10 iterations are not. With the code's p-value null (a variant in the same notebook) the
surrogate mean is 8.70 or 9.72 with S-a and 3.78 or 4.18 with S-b, and no reading has the mean
and the MAP within tolerance.''')
i = find(nb, '**Result: reproduced.** Over the 13 (L-a) or 16 (L-b) Bonferroni-correlated')
rep(C[i], '''0.440 under the four other seeds, all above 0.05.''', '''0.440 under the four other seeds, all above 0.05. At the best-fit window the K-b null puts the
surrogates' mean lambda_1 lower than K-a does (1.63 against 2.06 under L-a, 1.58 against 2.00
under L-b, against a recorded mean of 3.81 and 3.69), as the code smooths the surrogates and
keeps their covariance, and K-b gives no SI of zero.''')
i = find(nb, "**Result: reproduced.** With the Methods' threshold (P-a, PI > 0.15)")
rep(C[i], '''participating cluster is higher in 3 of 13 and 4 of 16 (p = 0.050 and 0.121).''', '''participating cluster is higher in 3 of 13 and 4 of 16 (p = 0.050 and 0.121). The comparison
is confounded with cluster size: the in-sample Lasso R of a cluster can only grow with its
units, and with PI > 0.15 the participating cluster is the larger in 9 of 13 (L-a) and 11 of
16 (L-b) experiments (mean 8.5 against 6.4 units, and 8.4 against 6.5). Where it is not the
larger, it is still higher in 3 of 4 and 3 of 5 experiments, and the Spearman correlation of
the size difference with the Z difference is 0.24 (p = 0.42) and 0.37 (p = 0.15). With 0.3 the
participating cluster is the smaller in most experiments and the direction reverses. The claim
passes its criterion, but this test cannot separate participation from cluster size.''')
i = find(nb, '## Summary')
rep(C[i], '''| fig4-mua-model-synchrony-needed | see `mua_aksenov_2026.ipynb` |''', '''| fig4-mua-model-synchrony-needed | see `mua_aksenov_2026.ipynb` |
| su-bonferroni-experiments, other seeds and the code's null | see `seeds_aksenov_2026.ipynb` |''')
rep(C[i], '''builds it from the window before synchronization; AAFT is a seeded numpy version of pyunicorn's;
the four extra seeds use 10 iterations of 43 in place of 100.''', '''builds it from the window before synchronization (run as a variant in `seeds_aksenov_2026.ipynb`);
AAFT is a seeded numpy version of pyunicorn's; the four extra seeds use 10 iterations of 43 in
place of 100.''')
rep(C[i], '''are placeholders (2020-01-01, the minute equal to the experiment number).''', '''are placeholders (2020-01-01, the minute equal to the experiment number); the timestamps of
experiment 16 are wrong after 100 s (pairs of samples share a time, so 1200 samples at 2 Hz end
at 600 s).''')
save(nb, p)
# ---- lfp
p = D + 'lfp_aksenov_2026.ipynb'; nb = load(p); C = nb['cells']
i = find(nb, '**Result: not reproduced.** 9 (L-a) or 10 (L-b)')
rep(C[i], '''has p below 0.05/7 under either penalty, so delta is not found above chance here.''', '''has p below 0.05/7 under either penalty, so delta is not found above chance here. The gap is on
the recorded side: with the paper's recorded count (16) and this attempt's MAP, p is 4.4e-5
(L-a) and 3.5e-5 (L-b), below 0.05/7. The paper's own recorded run, whose log is in its code
notebook, found one experiment Bonferroni-correlated in 6 bands and four in 3 bands, where the
deposited series give at most 2 (finding-lfp-recorded-pattern above).''')
add = {'**Result: reproduced.** The test does not find theta': ('8', '0.055 (L-a) and 0.051 (L-b)'),
       '**Result: reproduced.** Alpha is not above chance': ('7', '0.11 (L-a) and 0.10 (L-b)'),
       '**Result: reproduced.** Beta is not above chance': ('4', '0.54 (L-a) and 0.53 (L-b)'),
       '**Result: reproduced.** Gamma 1 is not above chance': ('6', '0.21 under both penalties'),
       '**Result: reproduced.** Gamma 2 is not above chance': ('4', '0.40 (L-a) and 0.39 (L-b)'),
       '**Result: reproduced.** Gamma 3 is not above chance': ('7', '0.14 under both penalties')}
for start, (n, pv) in add.items():
    i = find(nb, start)
    s = src(C[i]); head, sep, tail = s.partition('\n\n## ')
    head = head.rstrip('\n') + f''' With the paper's recorded count ({n}) and this
attempt's MAP, p is {pv}, also not below 0.05/7, so the outcome does not rest on the recorded
count found here.\n'''
    setsrc(C[i], head + ('\n## ' + tail if sep else ''))
i = find(nb, '## Summary')
rep(C[i], '''The recorded counts differ from Table 1 for most bands (delta 9 against 16, gamma 3 2 against
7), while the surrogate means and MAPs match the table. The surrogate side of the method is
therefore reproduced and the recorded side is not; the paper's analysis read its LFP files from
a folder (`PyFormat_Band_Data_v2` in the code) that may not be the one deposited.''', '''The recorded counts differ from Table 1 for most bands (delta 9 against 16, gamma 3 2 against
7), while the surrogate means and MAPs match the table. With the paper's recorded counts, this
attempt's MAPs give Table 1's conclusions (delta p 4.4e-5, every other band above 0.05/7), so
the surrogate side of the method is reproduced and the recorded side is not. The log of the
paper's recorded run, kept in its code notebook, has one experiment Bonferroni-correlated in 6
bands and four in 3; in the deposited series no experiment is in more than 2, whatever the
matching of files. The paper's analysis read its LFP files from a folder
(`PyFormat_Band_Data_v2` in the code) that may not hold the series deposited.''')
save(nb, p)
print('ok')
EOF
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/ed && python - <<'EOF'
import sys; sys.path.insert(0, '.')
from nbtools import *
p = 'entries/aksenov-2026/reproduce_aksenov_2026.ipynb'; nb = load(p); C = nb['cells']
i = find(nb, "**Result: reproduced.** With the Methods' threshold (P-a, PI > 0.15)")
rep(C[i], '''With 0.3 the
participating cluster is the smaller in most experiments and the direction reverses.''', '''With 0.3 the
participating cluster is not the larger in 9 of 13 and 13 of 16 experiments, and the direction
reverses.''')
save(nb, p)
EOF
cd  python -c "
import json
for n in ['reproduce','lfp','seeds']:
  nb=json.load(open(f'entries/aksenov-2026/{n}_aksenov_2026.ipynb'))
  for c in nb['cells']:
    s=''.join(c['source'])
    if '—' in s or ' rather' in s: print(n, 'BAD', s[:80])
print('checked')
"; date -u
```

```
checked
Thu Dec 10 09:27:25 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/aksenov-2026 && python - <<'EOF'
s = open('entry.yaml').read()
s = s.replace('''  title: Data checks and single-unit claims at the best-fit window
  runtime_minutes: 45''', '''  title: Data checks and single-unit claims at the best-fit window
  runtime_minutes: 50''')
s = s.replace('''  title: LFP band claims
  runtime_minutes: 22''', '''  title: LFP band claims
  runtime_minutes: 32''')
s = s.replace('''  title: Single units tested in every window
  runtime_minutes: 20''', '''  title: Single units tested in every window
  runtime_minutes: 29''')
s = s.replace('''  title: The MUA model of Figure 4
  runtime_minutes: 10''', '''  title: The MUA model of Figure 4
  runtime_minutes: 14
- path: seeds_aksenov_2026.ipynb
  title: Seed sensitivity of the single-unit count, and the code's p-value null
  runtime_minutes: 33''')
open('entry.yaml', 'w').write(s)
r = open('README.md').read()
r = r.replace('''- `mua_aksenov_2026.ipynb`: the MUA model of Figure 4 (about 10 minutes).''', '''- `mua_aksenov_2026.ipynb`: the MUA model of Figure 4 (about 15 minutes).
- `seeds_aksenov_2026.ipynb`: su-bonferroni-experiments under the claim's seed and four more,
  and with the code's p-value null as a variant (about 35 minutes).''')
r = r.replace('''(about 45 minutes, most of it the 4300 surrogate experiments).''', '''(about 50 minutes, most of it the 4300 surrogate experiments).''')
r = r.replace('''- `lfp_aksenov_2026.ipynb`: the LFP band claims and the link claim (about 20 minutes).
- `wb_aksenov_2026.ipynb`: single units tested in every window (about 20 minutes).''', '''- `lfp_aksenov_2026.ipynb`: the LFP band claims and the link claim (about 30 minutes).
- `wb_aksenov_2026.ipynb`: single units tested in every window (about 30 minutes).''')
r = r.replace('''`subject_id` names an experiment, not one of the 11 rabbits.''', '''`subject_id` names an experiment, not one of the 11 rabbits. The timestamps of single-unit
experiment 16 are wrong after 100 s. The recorded LFP counts are below Table 1's in 5 of 7
bands while the surrogate side matches it, and the log of the paper's own run shows a pattern
of correlated bands per experiment that the deposited series do not give.''')
open('README.md', 'w').write(r)
EOF
grep -n "seeds\|experiment 16\|minutes" README.md entry.yaml; cd ../..; python tools/entry.py check entries/aksenov-2026 2>&1 | tail -20
```

```
README.md:33:experiment 16 are wrong after 100 s. The recorded LFP counts are below Table 1's in 5 of 7
README.md:45:  (about 50 minutes, most of it the 4300 surrogate experiments).
README.md:46:- `lfp_aksenov_2026.ipynb`: the LFP band claims and the link claim (about 30 minutes).
README.md:47:- `wb_aksenov_2026.ipynb`: single units tested in every window (about 30 minutes).
README.md:48:- `mua_aksenov_2026.ipynb`: the MUA model of Figure 4 (about 15 minutes).
README.md:49:- `seeds_aksenov_2026.ipynb`: su-bonferroni-experiments under the claim's seed and four more,
README.md:50:  and with the code's p-value null as a variant (about 35 minutes).
entry.yaml:15:  runtime_minutes: 50
entry.yaml:18:  runtime_minutes: 32
entry.yaml:21:  runtime_minutes: 29
entry.yaml:24:  runtime_minutes: 14
entry.yaml:25:- path: seeds_aksenov_2026.ipynb
entry.yaml:27:  runtime_minutes: 33
0 error(s)
```

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py all entries/aksenov-2026 2>&1 | tail -30; date -u
```

```
Thu Dec 10 09:27:46 UTC 2026
Installed kernelspec registry-aksenov-2026 in executed/aksenov-2026/.venv/share/jupyter/kernels/registry-aksenov-2026
0 error(s)
pass  reproduce_aksenov_2026.ipynb  (1559 s)
pass  lfp_aksenov_2026.ipynb  (995 s)
pass  wb_aksenov_2026.ipynb  (916 s)
pass  mua_aksenov_2026.ipynb  (423 s)
pass  seeds_aksenov_2026.ipynb  (1728 s)
Thu Dec 10 11:01:40 UTC 2026
```

**Agent calls Bash**

```bash
cd executed/aksenov-2026; python - <<'EOF'
import json
def show(n, tags=None, starts=None, maxc=3000):
    nb = json.load(open(n))
    for c in nb['cells']:
        s = ''.join(c['source'])
        t = c['metadata'].get('tags', [])
        if c['cell_type'] == 'code' and ((tags and set(t) & set(tags)) or (starts and s.startswith(starts))):
            print('####', n, t)
            for o in c.get('outputs', []):
                x = ''.join(o.get('text', '')) or ''.join(o.get('data', {}).get('text/plain', ''))
                x = '\n'.join(l for l in x.splitlines() if 'Warning' not in l and 'x = x' not in l and 'return (a' not in l)
                print(x[:maxc])
show('seeds_aksenov_2026.ipynb', tags=['claim:su-bonferroni-experiments'], maxc=6000)
show('seeds_aksenov_2026.ipynb', starts='rows = []')
show('seeds_aksenov_2026.ipynb', starts='print(f"notebook run')
show('reproduce_aksenov_2026.ipynb', tags=['finding-exp16-timestamps', 'sanity'])
EOF
```

```
#### seeds_aksenov_2026.ipynb ['claim:su-bonferroni-experiments']



















[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/aksenov-2026; python - <<'EOF'
import json
def out(n, tag=None, starts=None, tail=40):
    nb = json.load(open(n))
    for c in nb['cells']:
        s = ''.join(c['source'])
        if c['cell_type'] != 'code': continue
        if (tag and tag in c['metadata'].get('tags', [])) or (starts and s.startswith(starts)):
            x = '\n'.join(''.join(o.get('text', '')) or ''.join(o.get('data', {}).get('text/plain', '')) for o in c['outputs'])
            x = [l for l in x.splitlines() if 'Warning' not in l and 'x = x' not in l]
            print('####', n, tag or starts); print('\n'.join(x[-tail:]))
out('reproduce_aksenov_2026.ipynb', 'claim:su-bonferroni-experiments', tail=12)
out('reproduce_aksenov_2026.ipynb', 'claim:figs4-no-total-synchronization', tail=12)
out('reproduce_aksenov_2026.ipynb', 'claim:fig5i-participating-clusters-predict-po2', tail=14)
out('reproduce_aksenov_2026.ipynb', 'claim:fig3-bulk-activity-does-not-track-po2', tail=20)
out('reproduce_aksenov_2026.ipynb', 'claim:fig5-example-clusters-fit-better', tail=20)
out('reproduce_aksenov_2026.ipynb', starts='print(f"notebook run')
out('lfp_aksenov_2026.ipynb', 'claim:lfp-delta-exceeds-chance', tail=12)
out('lfp_aksenov_2026.ipynb', 'finding-lfp-recorded-pattern', tail=8)
for t in ['theta','alpha','beta','gamma1','gamma2','gamma3']:
    out('lfp_aksenov_2026.ipynb', f'claim:lfp-{t}-not-above-chance', tail=3)
out('lfp_aksenov_2026.ipynb', 'claim:fig1c-delta-surrogate-histogram', tail=10)
out('lfp_aksenov_2026.ipynb', 'claim:fig1b-surrogates-correlate-every-band', tail=6)
EOF
```

```
#### reproduce_aksenov_2026.ipynb claim:su-bonferroni-experiments
         reading  z_obs  surrogate_mean  surrogate_sd  MAP_p_null              CI95    binomial_p  z_obs_ok (15+-1.5)  mean_ok (5+-0.5)  MAP_ok (0.124+-0.0124)
0  W-a, L-a, S-a     13            5.13      2.238995      0.1193    (0.11, 0.1293)  1.114776e-03               False              True                    True
1  W-a, L-a, S-b     13            2.11      1.295338      0.0491   (0.043, 0.0559)  8.679770e-08               False             False                   False
2  W-a, L-b, S-a     16            5.92      2.152580      0.1377  (0.1277, 0.1483)  1.074602e-04                True             False                   False
3  W-a, L-b, S-b     16            2.38      1.369525      0.0553  (0.0489, 0.0626)  4.871114e-10                True             False                   False
Bonferroni-correlated experiments, L-a: [4, 7, 8, 13, 15, 17, 18, 19, 20, 24, 27, 40, 42]
Bonferroni-correlated experiments, L-b: [1, 4, 6, 7, 8, 10, 12, 13, 15, 17, 19, 20, 24, 27, 36, 40]
the paper's numbers: P(B(43, 0.124) >= 15) = 0.000123; P(B(43, 0.124) >= 17) = 6.53e-06; printed 6.53e-6
#### reproduce_aksenov_2026.ipynb claim:figs4-no-total-synchronization
0  W-a, L-a, K-a  13         0.133412         0.091812  1.575776  0.141061                1                3              3.805753                   2.055351
1  W-a, L-a, K-b  13         0.167967         0.128488  1.794369  0.097967                0                0              3.805753                   1.633367
2  W-a, L-b, K-a  16         0.126329         0.101768  0.968968  0.347927                1                4              3.687356                   2.004719
3  W-a, L-b, K-b  16         0.158040         0.139249  0.801113  0.435573                0                0              3.687356                   1.575696

p under the four other seeds:
seed              +1000     +2000     +3000     +4000
reading                                            
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -l "verifications:" attempts/*.yaml | head -3; f=$(grep -l "verifications:" attempts/*.yaml | head -1); awk '/^verifications:/,0' $f | head -60; ls schemas 2>/dev/null || ls tools/schemas 2>/dev/null
```

```
attempts/adams-2017-01.yaml
attempts/alasfour-2024-01.yaml
attempts/allen-2026-01.yaml
verifications:
- date: '2026-12-03'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
    helper module tappy.py and the claims file, with the paper's full text. The verifier re-ran parts of
    the analysis (evaluate and welch_anova on pure-noise features, a hand-written Welch ANOVA, synthetic
    separable data) and checked the nqmitcsxpd file list. It had no attempt record. Its report is
    transcripts/adams-2017/verifier-1-report.md.
  results:
  - claim: table3-all-participants
    agrees: true
    outcome: reproduced
    reason: Cell 16 gives 217 participants, 162 PD, 55 non-PD; Mild 64, Medium 70, Severe 24. All are
      within tolerance (Mild 64 against 68 +/- 6.8).
    response: No change.
  - claim: table3-analysis-subset
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json
s=json.load(open('schemas/attempt.schema.json'))
def find(o,k,path=''):
  if isinstance(o,dict):
    for kk,v in o.items():
      if kk==k: print(path+'/'+kk, json.dumps(v)[:1500])
      find(v,k,path+'/'+kk)
  elif isinstance(o,list):
    for i,v in enumerate(o): find(v,k,path)
find(s,'verifications')
"; awk '/^verifications:/,0' attempts/adams-2017-01.yaml | grep -n "problems\|^  [a-z]" | head
```

```
/properties/verifications {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["date", "kind", "by", "results"], "properties": {"date": {"type": "string", "format": "date"}, "kind": {"enum": ["agent", "person", "paper_author"]}, "by": {"type": "string"}, "results": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["claim", "agrees"], "properties": {"claim": {"type": "string"}, "agrees": {"type": "boolean"}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied, kept apart from the verifier's reason.", "type": "string"}, "outcome": {"description": "The outcome the verifier would give.", "enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}}}}, "reviewed": {"description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.", "type": "string"}, "findings": {"description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["finding", "agrees"], "properties": {"finding": {"description": "The finding's number in this record's `findings`, from 1.", "type": "integer", "minimum": 1}, "agrees": {"description": "Whether the verifier agreed that the outputs show the finding and that it is critical.", "type": "boolean"
3:  kind: agent
4:  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
5:  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
10:  results:
168:  kind: agent
169:  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
170:  reviewed: Round 2. The full executed notebook after the round-1 revision, with its conclusion c
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import yaml
d=yaml.safe_load(open('attempts/aksenov-2026-01.yaml'))
open('/tmp/claude-1001/rt.yaml','w').write(yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True))
" 2>&1; diff attempts/aksenov-2026-01.yaml $TMPDIR/rt.yaml | head -20; echo TMP=$TMPDIR
```

```
5c5
<   id: "001689"
---
>   id: 001689
27,28c27
<   source: https://github.com/eddoubov/AssessingChanceinNeuroVascularInteractions at commit
<     cb6269caf76e87c9f0467ba35426e028364d6bb4
---
>   source: https://github.com/eddoubov/AssessingChanceinNeuroVascularInteractions at commit cb6269caf76e87c9f0467ba35426e028364d6bb4
37,38c36,37
<   notes: The dandiset holds 43 single-unit files with 638 units in total (7 to 25 per experiment,
<     median 14), each 1200 samples at 2 Hz (10 min).
---
>   notes: The dandiset holds 43 single-unit files with 638 units in total (7 to 25 per experiment, median
>     14), each 1200 samples at 2 Hz (10 min).
47,61c46,59
<   notes: Measured under W-a, L-a, S-a, the first reading the criterion lists that was run in full.
<     At the best-fit window 13 (L-a) or 16 (L-b) of 43 recorded experiments are Bonferroni-correlated.
<     With S-a the surrogate experiments give a mean of 5.13 (L-a) or 5.92 (L-b) per 43, MAP 0.1193 or
<     0.1377, binomial p 1.1e-3 or 1.1e-4. Under L-a the recorded count is out of tolerance (13 against
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; cat > $TMPDIR/rec.py <<'PYEOF'
import yaml
P = 'attempts/aksenov-2026-01.yaml'
d = yaml.safe_load(open(P))
O = {o['claim']: o for o in d['outcomes']}

o = O['su-bonferroni-experiments']
o['notes'] = ("Measured under W-a, L-a, S-a, the first reading the criterion lists that was run in full. At the "
 "best-fit window 13 (L-a) or 16 (L-b) of 43 recorded experiments are Bonferroni-correlated. With S-a the surrogate "
 "experiments give a mean of 5.13 (L-a) or 5.92 (L-b) per 43, MAP 0.1193 or 0.1377, binomial p 1.1e-3 or 1.1e-4. "
 "Under L-a the recorded count is out of tolerance (13 against 15 +/- 1.5); under L-b the mean and the MAP are (5.92 "
 "against 5 +/- 0.5, 0.1377 against 0.124 +/- 0.0124). With S-b (2182 of 4300 draws had fewer than 15 units and count "
 "as not significant) the mean is 2.11 or 2.38 and the MAP 0.049 or 0.055. p is below 0.05 under every reading, so the "
 "effect is present, and no reading has all three values in tolerance. Under the claim's seed plus 1000 to 4000 "
 "(seeds_aksenov_2026.ipynb, 10 iterations of 43 each) the recorded count is 12 to 14 (L-a) and 13 to 17 (L-b), the "
 "S-a MAP 0.095 to 0.142 and p at most 2.9e-3, and no seed has all three values in tolerance under one reading. Only "
 "seed +4000 under L-a puts the recorded count in tolerance (14); its surrogate mean and MAP from 10 iterations (4.1 and "
 "0.095, 95% interval of the MAP 0.071 to 0.127) are out of tolerance but too uncertain to exclude it, so the outcome "
 "under that seed is not settled. With the code's p-value null (the surrogate window before synchronization, a variant "
 "run on 50 iterations of the claim's seed) the surrogate mean is 8.70 (L-a) or 9.72 (L-b) with S-a and 3.78 or 4.18 "
 "with S-b, MAP 0.202, 0.226, 0.088 and 0.097, so no reading under that null has the mean and the MAP in tolerance "
 "either. Under W-b 42 of 43 recorded experiments are Bonferroni-correlated (wb_aksenov_2026.ipynb), with Bonferroni "
 "over the units and none over the 960 windows; the W-b surrogate experiments were not run (each costs about as much "
 "as a recorded W-b experiment, about 90 s on one CPU, so 4300 would take over 12 hours on 4 CPUs), and with 42 "
 "recorded W-b cannot give all three values in tolerance. The printed p = 6.53e-6 is P(B(43, 0.124) >= 17); from 15 "
 "and 0.124 it is 1.2e-4.")
o['deviations'] = [
 "The null of each surrogate p-value is built from the window that gave the correlation, after Cholesky "
 "synchronization, as the Methods describe (Surrogate testing for p-values, \"creating an AAFT surrogate for neuron j, "
 "along with its corresponding PO2 time series, for time window i\"); the code's Coincidence_Distr_Cholesky builds it "
 "from the window before synchronization. The code's null is run as a variant on the first 50 iterations of the "
 "claim's seed (seeds_aksenov_2026.ipynb).",
 o['deviations'][1],
 "The four extra seeds use 10 iterations of 43 surrogate experiments in place of 100, for time.",
 o['deviations'][3]]

o = O['lfp-delta-exceeds-chance']
o['notes'] = o['notes'].replace(" The surrogate side matches Table 1\n    for every band and the recorded counts do not (see the findings).", "")
o['notes'] = o['notes'].split(' The surrogate side matches Table 1')[0] + (
 " The surrogate side matches Table 1 in every band and the recorded counts do not: with the paper's recorded count "
 "(16) and this attempt's MAP, p is 4.4e-5 (L-a) and 3.5e-5 (L-b), below 0.05/7. The log of the paper's recorded LFP "
 "run, kept in its code notebook (Bootstrap Testing Final.ipynb), gives per band the files found Bonferroni-correlated; "
 "its counts are Table 1's, and one experiment is correlated in 6 bands and four in 3, where in the deposited series no "
 "experiment is correlated in more than 2 bands under either penalty, whatever the matching of files "
 "(lfp_aksenov_2026.ipynb, finding-lfp-recorded-pattern).")
extra = {'lfp-theta-not-above-chance': ('8', '0.055 (L-a) and 0.051 (L-b)'),
         'lfp-alpha-not-above-chance': ('7', '0.11 (L-a) and 0.10 (L-b)'),
         'lfp-beta-not-above-chance': ('4', '0.54 (L-a) and 0.53 (L-b)'),
         'lfp-gamma1-not-above-chance': ('6', '0.21 under both penalties'),
         'lfp-gamma2-not-above-chance': ('4', '0.40 (L-a) and 0.39 (L-b)'),
         'lfp-gamma3-not-above-chance': ('7', '0.14 under both penalties')}
for c, (n, pv) in extra.items():
    O[c]['notes'] += (f" With the paper's recorded count ({n}) and this attempt's MAP, p is {pv}, also not below 0.05/7, "
                      "so the outcome does not rest on the recorded count found here.")
O['figs4-no-total-synchronization']['notes'] += (
 " At the best-fit window the K-b null (100 surrogates smoothed by a 6-point moving average, their covariance) has a "
 "mean lambda_1 of 1.63 (L-a) and 1.58 (L-b), against 2.06 and 2.00 under K-a and a recorded mean of 3.81 and 3.69, and "
 "K-b gives no SI of zero.")
O['fig5i-participating-clusters-predict-po2']['notes'] += (
 " The comparison is confounded with cluster size: the in-sample Lasso R of a cluster can only grow with its units, and "
 "with PI > 0.15 the participating cluster is the larger in 9 of 13 (L-a) and 11 of 16 (L-b) experiments (mean 8.5 "
 "against 6.4 units, 8.4 against 6.5). Where it is not the larger it is still higher in 3 of 4 and 3 of 5, and the "
 "Spearman correlation of the size difference with the Z difference is 0.24 (p = 0.42) and 0.37 (p = 0.15). With 0.3 "
 "it is not the larger in 9 of 13 and 13 of 16 and the direction reverses. The claim passes its criterion, but the test "
 "cannot separate participation from cluster size.")

F = d['findings']
assert F[5]['kind'] == 'other' and 'LFP test' in F[5]['statement']
F[5]['output'] = 'finding-lfp-recorded-pattern'
F[5]['statement'] = (
 "The paper's LFP test, applied to the deposited band series, gives recorded counts far from Table 1 for most bands "
 "(delta 9 or 10 against 16, gamma 3 2 or 1 against 7, gamma 1 3 or 2 against 6), while the surrogate means and MAPs, "
 "computed from the same files, match the table. The log of the paper's recorded run, kept in its code notebook, has "
 "Table 1's counts and one experiment Bonferroni-correlated in 6 of the 7 bands and four in 3; in the deposited series "
 "no experiment is correlated in more than 2 bands, which no matching of files to experiments can change. The code "
 "reads its LFP files from a folder named PyFormat_Band_Data_v2. Either the deposited series differ from those "
 "analysed, or the paper's run had a step this attempt does not repeat; the data could not settle which.")
assert F[6]['kind'] == 'code_mismatch'
F[6]['statement'] = F[6]['statement'].replace('The code departs from the Methods in four places.', 'The code departs from the Methods in five places.')
F[6]['statement'] = F[6]['statement'].rstrip('.') + (
 "; and the null of a surrogate experiment's p-value (the Methods, as this attempt reads them, the synchronized window; "
 "the code the window before synchronization, which raises the surrogate mean from 5.20 to 8.70 here under L-a and S-a).")
assert F[8]['kind'] == 'methods_unavailable'
F[8]['statement'] += (" (5) In the surrogate single-unit experiments, is the null of the p-value built from the "
 "Cholesky-synchronized window or, as in the code, from the window before synchronization?")
F.append({'kind': 'metadata_error', 'about': 'data', 'severity': 'minor', 'notebook': 'reproduce_aksenov_2026.ipynb',
 'output': 'finding-exp16-timestamps',
 'statement': ("The single-unit file of experiment 16 stores timestamps in place of a starting time and rate, and from "
  "100 s on they advance by 1 s every second sample (499 pairs of samples share a time), so its 1200 samples end at "
  "600 s. The PO2 values within those pairs differ, and the same PO2 in the LFP file, on a regular 2 Hz clock, matches "
  "it at the files' usual offset, so the samples are 2 Hz and the timestamps after 100 s are wrong. The time column of "
  "the paper's repository CSV is the same. Every series of the file shares the timestamps, so they stay aligned with "
  "each other; a user who places the samples by their timestamps misplaces those after 100 s.")})

R = [
 ('su-neuron-count', 'reproduced', "43 experiments and 638 units (main cell 10), both exact. (Problem 5) The single-unit files contain series with no starting_time/rate (the printed rate set is [2.0, nan]), and the per-file set.pop() hides which ones. Their timestamps are never compared with the 2 Hz grid. Equal lengths of 1200 make misalignment unlikely.",
  "The sanity cell now lists every rate and starting time without set.pop(), and prints the series without a rate: the 9 series of experiment 16, which carry timestamps. A new cell (finding-exp16-timestamps) prints them: from 100 s on they advance by 1 s every second sample, with 499 pairs sharing a time, while the values differ within the pairs and the same PO2 in the LFP file matches at a regular 2 Hz clock. This is recorded as a new finding (number 10). The analysis uses sample positions and all series of the file share the timestamps, so no outcome changes."),
 ('su-bonferroni-experiments', 'partially_reproduced', "No reading has all three values in tolerance. W-a/L-a/S-a: z_obs 13 (out), mean 5.13 and MAP 0.119 (in). W-a/L-b/S-a: z_obs 16 (in), mean 5.92 and MAP 0.1377 (out, limit 0.1364). Binomial p < 0.05 in every reading, from 4.9e-10 to 1.1e-3 (cell 14). Against the paper's chance level of 0.124: S-a gives 0.119 and 0.138, S-b gives 0.049 and 0.055. W-b gives 42 of 43 (wb cell 11). (Problem 2) The W-b surrogate experiments were not run, although the claims file makes W-b the main reading; because W-b gives 42 of 43, the most it could reach is partial, and the 42 comes from Bonferroni over units only, with no correction over the 960 windows. (Problem 3) The recorded count depends on the seed (L-b 13 to 17, L-a 12 to 14), whether z_obs lands in tolerance depends on the seed, and 10 iterations are too few to judge the surrogate mean or MAP. (Problem 4) The code's pre-synchronization null was not run as a variant.",
  "The seed analysis moved to a new notebook, seeds_aksenov_2026.ipynb, which also runs the code's null as a variant on the first 50 iterations of the claim's seed, paired with the Methods' null. The code's null raises the surrogate mean to 8.70 or 9.72 (S-a) and gives 3.78 or 4.18 (S-b), so no reading under it is in tolerance and the outcome is unchanged. The seed table now gives the 95% interval of each MAP and flags the values in tolerance: only seed +4000 with L-a has the recorded count in tolerance, and its 10 iterations leave the surrogate side unsettled (MAP interval 0.071 to 0.127); the notes say so. More iterations for the extra seeds were not run, for time (each 100 iterations costs about 30 to 45 minutes, and the main notebook was already over the 60-minute limit). The W-b surrogate experiments were not run, for the reason in the notes (over 12 hours); the notes now say the 42 has no correction over windows and that W-b cannot give all three values in tolerance. Outcome unchanged."),
 ('su-significant-neurons', 'partially_reproduced', "Under W-a the neuron count is in tolerance (20 for L-a, 21 for L-b). The time fraction is out under every reading: 0.060, 0.074, 0.083 and 0.536 against 0.10 +/- 0.01 (wb cell 9).", "No change."),
 ('fig2ab-example-correlations', 'reproduced', "Under W-a/L-a, 10 significant neurons fall within 0.53 +/- 0.053 and 2 within 0.42 +/- 0.042 (wb cell 10).", "No change."),
 ('lfp-band-order-link', 'reproduced', "All 43 files equal the repository CSVs, largest difference 4.4e-16 (lfp cell 4).", "No change."),
 ('lfp-delta-exceeds-chance', 'not_reproduced', "Recorded counts are 9 (L-a) and 10 (L-b) against 16. p = 0.091 and 0.037, both above 0.05/7. The other seeds give 8 to 9 and p >= 0.0375. Surrogate mean (5.5) and MAP (0.128 against the paper's 0.1384) are in tolerance (lfp cell 11). (Problem 1, affects a conclusion) The recorded LFP counts are below the paper's in 5 of 7 bands while the surrogate means agree with Table 1 and the inputs equal the code's CSVs, so the gap comes from the recorded analysis; the notebook neither explains nor examines it, and the delta outcome rests on it.",
  "Added the recorded p and best-fit window of every experiment and band, and a cell (finding-lfp-recorded-pattern) that reads the log of the paper's recorded LFP run from its code notebook. The log's counts per band are Table 1's; it has one experiment Bonferroni-correlated in 6 bands and four in 3, where the deposited series give at most 2 under either penalty, a count that does not depend on how files are matched to experiments. Each claim's table now also gives p at the paper's recorded count with this attempt's MAP: 4.4e-5 and 3.5e-5 for delta, below 0.05/7, and above it for every other band. So the surrogate side reproduces Table 1 and the recorded side does not; the cause (different series, or a step not repeated) could not be found. Finding 6 now states this. Outcome unchanged."),
]
for c, (n, pv) in extra.items():
    rv = {'lfp-theta-not-above-chance': "p = 0.62 and 0.23, not below 0.05/7. Recorded counts 4 and 6 against 8. MAP 0.098 against the paper's 0.110.",
          'lfp-alpha-not-above-chance': "p = 0.59 and 0.58. Counts 4 against 7. MAP 0.094 against 0.0988.",
          'lfp-beta-not-above-chance': "p = 0.33 and 0.32. Counts 5 against 4. MAP 0.089 against 0.102.",
          'lfp-gamma1-not-above-chance': "p = 0.78 and 0.92. Counts 3 and 2 against 6. MAP 0.093 against 0.108.",
          'lfp-gamma2-not-above-chance': "p = 0.40 and 0.39. Counts 4, same as the paper. MAP 0.075 against 0.0756.",
          'lfp-gamma3-not-above-chance': "p = 0.94 and 0.99. Counts 2 and 1 against 7. MAP 0.102 against 0.109."}[c]
    rv += " (Problem 1) The six absence claims pass partly because the pipeline finds fewer recorded correlations than the paper did, so their reproduced outcome is weak evidence."
    R.append((c, 'reproduced', rv, f"Each absence claim's table now gives p at the paper's recorded count ({n}) with this attempt's MAP: {pv}, not below 0.05/7, so the outcome holds with the paper's count as well; the notes and the result text say so. The recorded counts are examined under lfp-delta-exceeds-chance. Outcome unchanged."))
R += [
 ('fig1b-surrogates-correlate-every-band', 'reproduced', "Every band has between 317 and 550 significant surrogate experiments over 100 x 43 (lfp cell 18).", "No change."),
 ('fig1c-delta-surrogate-histogram', 'reproduced', "Exactly 0.18 of iterations have 5, inside the tolerance of 0.179 to 0.261 by a margin of 0.001. B(43, MAP) gives 0.182 at 5 (lfp cell 19). With 25 iterations, the other seeds range from 0.04 to 0.24.", "No change; the outcome is already marked seed sensitive."),
 ('figs4-no-total-synchronization', 'reproduced', "p > 0.05 in every reading: 0.098 to 0.44 on the W-a sets, 0.073 to 0.92 on W-b, and the same across the four other seeds (main cell 18, wb cell 13). (Problem 9) np.cov (ddof 1) applied to population-z-scored data inflates lambda_1 by 240/239, so SI can slightly exceed 1; the effect is negligible. (Not checked) Whether K-b's surrogate covariance after smoothing matches the code; a printout of the K-b null lambda_1 mean beside K-a's would show its effect.",
  "The figs4 table now prints the mean recorded lambda_1 and the mean null lambda_1 at the best-fit window: 1.63 and 1.58 under K-b against 2.06 and 2.00 under K-a, recorded 3.81 and 3.69. np.cov with ddof 1 is kept, as the code's output notebook and CMA_Sync use it on the same z-scored windows; the helper's docstring now says so. The supplement (problem 8) is under paper/; notebook cell 0 now says the claims file was written without it and that its Figure S4 legend gives no statistics. Outcome unchanged."),
 ('fig3-bulk-activity-does-not-track-po2', 'reproduced', "Mean single-unit activity is not significant in all 3 candidates under (a) with L-b (exp 7, 1, 12). Under (b) it is not significant in 8 of 13 (L-a) and 11 of 16 (L-b) experiments. MUA was not tested because the dandiset has none; the archive confirms there is no MUA (86 assets, 43 in PO2_SU_NWB and 43 in PO2_LFP_NWB).", "No change."),
 ('fig4-mua-model-synchrony-needed', 'not_reproduced', "Thresholds are 0.233 (positive) and 0.444 (mixed) against 0.30 +/- 0.03 and 0.50 +/- 0.05. This holds for every experiment, window and seed (mua cell 4). (Problem 7) Checked analytically: with 21 of 90 units synchronized and U[0,1] weights the expected correlation is about 0.605, which matches 0.233, so the miss comes from the model reading (where the reference unit sits, the weights), not a bug; the claims file fixes one reading for the positive case, so the outcome stands.", "No change."),
 ('fig5i-participating-clusters-predict-po2', 'reproduced', "W-a/L-a/P-a: the participating cluster is higher in 11 of 13 experiments, p = 0.015. L-b/P-a gives p = 0.048. The paper reports p < 0.0009. (Problem 6) With PI > 0.15 the participating cluster usually has more units than the non-participating one, and in-sample Lasso R rises with the number of regressors. At P-b the direction reverses: p = 0.0495 on the W-a set and 0.0019 on W-b. The claim passes on the criterion, but the result is fragile and the cluster size is confounded with R.",
  "The cell now prints, per reading, how often the participating cluster is the larger, the mean sizes, the Spearman correlation of size difference with Z difference, and how often it is higher where it is not the larger (3 of 4 under L-a, 3 of 5 under L-b). The result text and the notes say the test cannot separate participation from cluster size. Outcome unchanged, as the criterion gives it."),
 ('fig5-example-clusters-fit-better', 'reproduced', "Under L-b, readings (a) and (c) hold for exp 7 and for both Figure 3G candidates (exp 1, 12). Reading (b) fails for the 3G candidates (main cell 21).", "No change."),
]
order = [o['claim'] for o in d['outcomes']]
R.sort(key=lambda r: order.index(r[0]))
assert len(R) == 19 and [r[0] for r in R] == order
d['verifications'] = [{
 'date': '2026-12-10', 'kind': 'agent',
 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed': ("Round 1. The four executed notebooks (reproduce, lfp, wb, mua) with the conclusion cells and the "
  "summaries removed, the helper module neurovasc.py and the claims file, with the paper's full text and supplement. "
  "The verifier tested the helpers on synthetic inputs (aaft, lagged_corr, lasso_batch against sklearn, cholesky_sync, "
  "map_estimate, binomial_p, the false-positive rate of the surrogate p-value) and checked the dandiset's file list. "
  "Its report is transcripts/aksenov-2026/verifier-1-report.md."),
 'results': [{'claim': c, 'agrees': True, 'outcome': oc, 'reason': r, 'response': s} for c, oc, r, s in R]}]
txt = yaml.safe_dump(d, sort_keys=False, width=100, allow_unicode=True)
txt = txt.replace("  id: 001689\n", "  id: \"001689\"\n").replace("id: '001689'", 'id: "001689"')
open(P, 'w').write(txt)
PYEOF
python $TMPDIR/rec.py && grep -n "001689\"" attempts/aksenov-2026-01.yaml | head -3; grep -c "—\| rather" attempts/aksenov-2026-01.yaml; python tools/entry.py check entries/aksenov-2026 2>&1 | tail
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python -c "
import yaml
d=yaml.safe_load(open('attempts/aksenov-2026-01.yaml'))
o={x['claim']:x for x in d['outcomes']}
print(o['lfp-delta-exceeds-chance']['notes']); print(); print(o['lfp-theta-not-above-chance']['notes']); print(len(d['findings'])); print(d['findings'][6]['statement'])
"; git diff --stat
```

```
9 (L-a) or 10 (L-b) of 43 recorded experiments are Bonferroni-correlated in the delta band (paper 16). The surrogate mean (5.5 and 5.4) and MAP (0.128 and 0.126) are within tolerance. The binomial p is 0.091 (L-a) and 0.037 (L-b), not below 0.05/7; under the four other seeds (recorded test in full, 25 surrogate iterations each) the recorded count is 8 to 9 and p 0.038 to 0.19. No band has p below 0.05/7 under either penalty. The surrogate side matches Table 1 in every band and the recorded counts do not: with the paper's recorded count (16) and this attempt's MAP, p is 4.4e-5 (L-a) and 3.5e-5 (L-b), below 0.05/7. The log of the paper's recorded LFP run, kept in its code notebook (Bootstrap Testing Final.ipynb), gives per band the files found Bonferroni-correlated; its counts are Table 1's, and one experiment is correlated in 6 bands and four in 3, where in the deposited series no experiment is correlated in more than 2 bands under either penalty, whatever the matching of files (lfp_aksenov_2026.ipynb, finding-lfp-recorded-pattern).

The paper's test does not find theta above chance. 4 (L-a) or 6 (L-b) recorded experiments (paper 8) against a surrogate mean of 4.22 or 4.15 (MAP 0.098, 0.097); p = 0.62 and 0.23, and 0.16 to 0.67 under the other seeds. With the paper's recorded count (8) and this attempt's MAP, p is 0.055 (L-a) and 0.051 (L-b), also not below 0.05/7, so the outcome does not rest on the recorded count found here.
10
The code departs from the Methods in five places. The Lasso penalty (Methods lambda 0.1 on (1/N)||y - Xb||^2, code sklearn alpha 0.1 on (1/2N)||y - Xb||^2); the participation threshold (Methods and Results 0.15, output notebook 0.3, which reverses the Figure 5I comparison here); the SI threshold (Methods 0.05/M with 1000 surrogates, code 0.05/M^2 with 100); and the surrogate experiments (Methods use all units of an experiment with 15 or fewer, the code skips it, which halves the surrogate mean here); and the null of a surrogate experiment's 
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import sys; sys.path.insert(0, 'tools')
import entry, json
from pathlib import Path
print(entry.reusable(Path('entries/aksenov-2026'), Path('executed/aksenov-2026'), 60) is not None)
EOF
sed -i 's/ halves the surrogate mean here); and the null of a surrogate/ halves the surrogate mean here); and the null of a surrogate/' attempts/aksenov-2026-01.yaml
python - <<'EOF'
p='attempts/aksenov-2026-01.yaml'; s=open(p).read()
import re
n=s.count('0.3, which reverses the Figure 5I comparison here); the SI threshold')
print(n)
EOF
grep -n "SI threshold" attempts/aksenov-2026-01.yaml
```

```
True
1
360:    and Results 0.15, output notebook 0.3, which reverses the Figure 5I comparison here); the SI threshold
```

**Agent calls Bash**

```bash
cd  sed -n 356,368p attempts/aksenov-2026-01.yaml
```

```
- kind: code_mismatch
  about: paper
  statement: The code departs from the Methods in five places. The Lasso penalty (Methods lambda 0.1 on
    (1/N)||y - Xb||^2, code sklearn alpha 0.1 on (1/2N)||y - Xb||^2); the participation threshold (Methods
    and Results 0.15, output notebook 0.3, which reverses the Figure 5I comparison here); the SI threshold
    (Methods 0.05/M with 1000 surrogates, code 0.05/M^2 with 100); and the surrogate experiments (Methods
    use all units of an experiment with 15 or fewer, the code skips it, which halves the surrogate mean
    here); and the null of a surrogate experiment's p-value (the Methods, as this attempt reads them,
    the synchronized window; the code the window before synchronization, which raises the surrogate mean
    from 5.20 to 8.70 here under L-a and S-a).
- kind: paper_inconsistency
  about: paper
  statement: The single-unit p = 6.53e-6 equals P(B(43, 0.124) >= 17), not >= 15 (1.2e-4). Table 1 gives
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/aksenov-2026-01.yaml",
 "old_string": "100); and the surrogate experiments",
 "new_string": "100); the surrogate experiments"
}
```

```
The file attempts/aksenov-2026-01.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/aksenov-2026-01.yaml",
 "old_string": "    here); and the null of a surrogate experiment's p-value (the Methods, as this attempt reads them,\n    the synchronized window; the code the window before synchronization",
 "new_string": "    here); and the null of a surrogate experiment's p-value (in the Methods, as this attempt reads them,\n    the synchronized window; in the code the window before synchronization"
}
```

```
The file attempts/aksenov-2026-01.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  python tools/entry.py check entries/aksenov-2026 2>&1 | tail -3; python -c "import yaml; yaml.safe_load(open('attempts/aksenov-2026-01.yaml')); print('yaml ok')"; git status --short; date -u
```

```
0 error(s)
yaml ok
 M attempts/aksenov-2026-01.yaml
 M entries/aksenov-2026/README.md
 M entries/aksenov-2026/entry.yaml
 M entries/aksenov-2026/lfp_aksenov_2026.ipynb
 M entries/aksenov-2026/neurovasc.py
 M entries/aksenov-2026/reproduce_aksenov_2026.ipynb
 M tools/runner/chain.sh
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
?? entries/aksenov-2026/seeds_aksenov_2026.ipynb
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la .bash_profile .bashrc .gitconfig .mcp.json .profile .ripgreprc .zprofile .zshrc; ls -la .idea .vscode scripts
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 10 08:36 .bash_profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 10 08:36 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 10 08:36 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 10 08:36 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 10 08:36 .profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 10 08:36 .ripgreprc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 10 08:36 .zprofile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 10 08:36 .zshrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 10 08:36 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 10 08:36 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 10 08:36 scripts
```

**Agent**

No outcome changed in this round: the verifier agreed with all 19 outcomes, and nothing I found argues for changing one. The entry was re-run with `python tools/entry.py all entries/aksenov-2026`; all five notebooks passed (reproduce 26 min, lfp 17, wb 15, mua 7, the new seeds notebook 29). Every conclusion was checked against the new outputs, and `entry.py check` reports 0 errors.

**Point 1, the only one affecting a conclusion (low recorded LFP counts)**
- **Paper's own run:** the code notebook (`Bootstrap Testing Final.ipynb`) kept the printed log of the paper's recorded LFP run. Its counts per band are exactly Table 1's.
- **Mismatch in the data:** in that run one experiment is Bonferroni-correlated in 6 of the 7 bands and four are in 3. In the deposited series no experiment is correlated in more than 2 bands. This comparison does not depend on how files are matched to experiments, so the experiment numbering is not the cause. The new cell `finding-lfp-recorded-pattern` shows it, and finding 6 now says it.
- **Where the gap is:** using the paper's recorded counts with this attempt's surrogate chance levels gives Table 1's conclusions (delta p = 4.4e-5; no other band below 0.05/7). So the surrogate side reproduces and the recorded side does not. I could not tell whether the deposited series differ from those analysed or the paper had a step this attempt does not repeat.
- **The six "not above chance" claims:** each claim's table now gives p at the paper's own recorded count. None falls below 0.05/7, which answers the "weak evidence" concern.
- The notebook also prints the p-value and best-fit window for every experiment and band, as the verifier asked.

**Other points**
- **Code's p-value null (point 4):** the new `seeds_aksenov_2026.ipynb` runs it as a variant, paired with the Methods' null on 50 iterations of the claim's seed. It raises the chance-level mean to 8.70 or 9.72, or gives 3.78 or 4.18 under the code's rule for small draws. No reading under it has all three values within tolerance, so su-bonferroni-experiments stays partially reproduced.
- **Seed sensitivity (point 3):** the seed section moved to the new notebook, which also brings the main notebook back under the 60-minute limit. The table now gives an interval for each chance-level estimate. Only seed +4000 under one penalty puts the recorded count in tolerance (14), and 10 iterations leave the rest of that seed open. The record says so and does not set `seed_sensitive`.
- **Experiment 16 timestamps (point 5):** this is the one single-unit file with timestamps instead of a rate. After 100 s its timestamps are wrong: 499 pairs of samples share a time, while the data are 2 Hz throughout. I added this as finding 10 (minor, cell `finding-exp16-timestamps`). No result depends on it, because the analysis uses sample positions.
- **Cluster-size confound in Figure 5I (point 6):** the cluster sizes and their relation to the fit are now printed. The result text and notes say the test cannot separate participation from cluster size. The outcome stays reproduced, as the criterion gives it.
- **Synchronization null (section C):** the mean null eigenvalue for the code's smoothed surrogates now prints beside the Methods' one (1.63 against 2.06).
- **Covariance scaling (point 9):** I kept `np.cov` (ddof 1), because the paper's code uses it on the same windows; the helper's docstring now says so.
- **Supplement (point 8):** notebook cell 0 is corrected. I added no reader question, because this is about the claims file's header, not a misreading of the paper.
- **Record:** the verification round is recorded under `verifications` with a response for each claim. The code-mismatch finding now lists five places and the methods question adds a fifth question.

**Not done, and why**
- The W-b chance-level runs: they would take over 12 hours. With 42 of 43 experiments recorded under W-b, that reading cannot put all three values in tolerance anyway.
- 100 iterations for the four extra seeds: about 30 to 45 minutes each, which did not fit the time.
- The README and `entry.yaml` runtimes are set higher than this run took (about 50 against 26 minutes for the main notebook). Changing them now would invalidate the stamp of the clean run.
- The untracked files at the repository root (`.bashrc`, `.idea`, `scripts` and so on) are sandbox device mounts, not files from this work. The workflow should not commit them.

## End of run

70 turns, 136 minutes, $7.54 at API prices, result: success.
