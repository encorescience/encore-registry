# mazor-2020 · verifier-1 · run 53005140935

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | head -100; wc -c paper/* 2>/dev/null; cat *.y*ml claims* 2>/dev/null | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc *.yaml *.py; sed -n 1,420p mazor-2020.yaml | cut -c1-1500 | head -c 29500
```

**Agent calls Bash**

```bash
head -c 58000 mazor-2020.yaml | tail -c +29500
```

```
1062   9616  63796 mazor-2020.yaml
     0      0      0 pnpm-lock.yaml
   287   1715  13573 detconf.py
  1101   6489  52221 fmri.py
   126    666   5296 models.py
  2576  18486 134886 total
# Claims for the paper doi:10.7554/elife.53900, "Distinct neural contributions to metacognition
# for detecting, but not discriminating visual stimuli" (Mazor, Friston and Fleming, eLife 2020),
# on OpenNeuro ds003669.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read. The published article as served by PubMed Central (PMC7170652, JATS), in
# paper/10.7554-elife.53900.txt, with the Methods, all legends and Appendices 1 to 11. No PDF was
# supplied and no figure was seen. Numbers shown only in a figure (the mean AUROC2 values of
# Figure 2, the zROC slopes, the marks of significance in Figures 3 to 5) are not given here.
#
# Code read.
# - github.com/matanmazor/detectionVsDiscrimination_fMRI at 300b454 ("the code"). It holds the
#   behavioural analysis (analysis/BehaviourElaborated.mlx, makeFig2.mlx), the extraction of
[... 406 more lines not kept]
```

```
d under its first
    reading, with the second reported. Reproduced when nothing survives, not reproduced when
    something does. The peak statistic of each contrast in the ROI is reported.
- id: wholebrain-no-task-by-confidence
  statement: No region of the brain showed a linear effect of confidence that differed between
    detection and discrimination.
  source: Results, Interaction of nonlinear confidence effects with task and response, paragraph 1
  quote: An exploratory whole brain analysis (p<0.05, corrected for multiple comparisons at the
    cluster-level) revealed no differential confidence effect as a function of task anywhere in
    the brain.
  criterion: M1, M4 to M6 and M11, the confidence by task contrast of DM-1, both directions, under
    O3, O4 and O6. A claim of absence. Reproduced when no cluster survives, not reproduced when one
    does. The largest cluster and peak are reported either way.
- id: rtpj-confidence-by-response
  statement: In detection, the linear effect of confidence was more negative for "no" than for
    "yes" responses in the right temporoparietal junction, in a cluster of 101 voxels with its
    peak at [54,-46,26].
  source: Results, Interaction of nonlinear confidence effects with task and response, paragraph 1;
    Figure 3b
  quote: 'whole-brain analysis revealed that the linear effect of confidence was significantly more
[... 497 more lines not kept]
```

**Agent calls Bash**

```bash
cat detconf.py | head -c 29900
```

```
"""Loading and behavioural measures for OpenNeuro ds003669 (Mazor, Friston and Fleming 2020).

Every file is read from the snapshot 1.0.0 (doi:10.18112/openneuro.ds003669.v1.0.0) at the address the
archive's API gives for that snapshot, into memory. "M1", "O1" and so on are the numbered methods and open
details in the opening comment of claims/mazor-2020.yaml, which cites the paper and its code.
"""
import io
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
from scipy import integrate, optimize, stats

DATASET = "ds003669"
VERSION = "1.0.0"
API = "https://openneuro.org/crn/graphql"
TR = 3.36           # s; Methods, Scanning parameters, and task-detectdiscrim_bold.json
N_DUMMY = 5         # volumes discarded; Methods, fMRI data preprocessing
[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
cat fmri.py | head -c 29900
```

```
"""Preprocessing, first-level models and group inference for the fMRI claims of Mazor et al. (2020).

SPM12 needs MATLAB, so its steps are written here in Python, in the order the Methods give (fMRI data
preprocessing): drop five volumes, realign and unwarp with the field map, slice timing, normalize to MNI,
smooth by 6 mm. "M4", "O3" and so on are the numbered notes of claims/mazor-2020.yaml. Settings marked
[code] come from the files the paper's repository holds (commit 300b454): analysis/project_params.mat (slice
order, 3 mm voxels, 6 mm kernel, 128 s) and the SPM.mat files of analyzed/DM431555 (AR(1), microtime 48 bins
with reference 24, modulators not orthogonalized, explicit ICV mask and no other threshold, motion columns
per run, event onsets).
"""
import io
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_v, "1")   # before numpy: four participants run side by side

import tarfile
import zlib
from concurrent.futures import ThreadPoolExecutor

[... 608 more lines not kept]
```

**Agent calls Bash**

```bash
cat models.py | head -c 29900; tail -c +58000 mazor-2020.yaml
```

```
"""The three simulated models of Mazor et al. (2020), Appendices 9 to 11 and simulation/simulations.mlx.

Each returns, for 35 simulated participants, the linear and quadratic coefficients (M10) of the model's quantity
against six levels of confidence, for the responses yes, no, clockwise and anticlockwise. The Appendices give the
values; what they leave to the code (six equal-count bins, taken separately for yes and no, 200 trials per task) is
as the claims' criteria say.
"""
import numpy as np
from scipy.stats import norm

from detconf import quadratic

PEOPLE, TRIALS, BLOCK = 35, 200, 40


def level(x):
    """Six equal-count levels (MATLAB's prctile and discretize)."""
    edges = np.percentile(x, 100 / 6 * np.arange(7), method="hazen")
    return np.clip(np.searchsorted(edges, x, side="right"), 1, 6)

[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29900 fmri.py
```

```
y, x, n_runs, n_interest):
    """AR(1) coefficient of each run, pooled over the voxels an F-test at p < 0.001 selects (as spm_est_non_sphericity
    pools), corrected for the pull of the fitted columns on the residuals' autocorrelation."""
    k = Whitener(n_runs)
    kx, ky = k(x), k(y)
    q, _ = np.linalg.qr(kx)
    q0, _ = np.linalg.qr(kx[:, n_interest:])
    total = (ky ** 2).sum(0)
    rss, rss0 = total - ((q.T @ ky) ** 2).sum(0), total - ((q0.T @ ky) ** 2).sum(0)
    df1, df2 = q.shape[1] - q0.shape[1], len(x) - q.shape[1] - n_runs * k.dct.shape[1]
    with np.errstate(all="ignore"):
        use = (rss0 - rss) / df1 / (rss / df2) > stats.f.isf(1e-3, df1, df2)
    if use.sum() < 50:
        use = rss > 0
    e = ky[:, use] - q @ (q.T @ ky[:, use])
    e /= e.std(0)
    n, grid = NVOL, np.linspace(-.1, .7, 9)
    res = np.eye(len(x)) - q @ q.T
    out = []
    for r in range(n_runs):
[... 455 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/id: zroc-slopes/,/id: wholebrain-no-task-by-confidence/p' mazor-2020.yaml | tail -n +10; sed -n '/id: model-sdt/,/id: model-dyn/p' mazor-2020.yaml|tail -12; grep -c '^- id:' mazor-2020.yaml
```

```
tolerance: 0.1
  criterion: M1. Response and confidence make a 12-step scale with 11 criteria, at each of which
    z(hit rate) is set against z(false alarm rate), with the grating-present or clockwise
    stimulus as signal. The paper and code do not give the fit. The readings are (a) a
    least-squares line through the mean curve over participants, which is what the figure shows;
    (b) a line for each participant, slopes averaged. Points at rates of 0 or 1 are (i) left out;
    (ii) kept after adding 0.1 to every count, as the code does for meta-d'. Reproduced when the
    discrimination slope is within tolerance and the detection slope is lower; partially
    reproduced when only the second holds. The paper reports no test and no detection slope; a
    paired t-test of the slopes and the R2 of the lines are reported.
- id: confidence-linear-rois
  statement: Across tasks and responses, higher confidence went with more activation in the
    ventromedial prefrontal cortex, ventral striatum and precuneus, and with less in the
    posterior medial frontal cortex.
  source: Results, Parametric effect of confidence; Figure 3a
  quote: higher confidence ratings were associated with increased activation in the ventromedial
    prefrontal cortex (vmPFC), the ventral striatum, and the precuneus. Conversely, activations
    in the posterior medial frontal cortex (pMFC) were negatively correlated with confidence
  data: with_inputs
  criterion: M1, M4 to M6 and M12, the confidence contrast of DM-1, under O3, O4 and O6 to O8. The
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s.py <<'E'
import json,sys
for f in sys.argv[1:]:
    nb=json.load(open(f))
    print("=====",f)
    for i,c in enumerate(nb['cells']):
        print(f"--- [{i}] {c['cell_type']}"); print(''.join(c['source']))
        for o in c.get('outputs',[]):
            if 'text' in o: print(">>",''.join(o['text']))
            elif 'data' in o: print(">>",{k:(''.join(v) if k.startswith('text/plain') else '...') for k,v in o['data'].items()})
            else: print(">> ERR",o)
E
python3 $TMPDIR/s.py behaviour_mazor_2020.ipynb > $TMPDIR/b.txt; python3 $TMPDIR/s.py fmri_mazor_2020.ipynb > $TMPDIR/f.txt; wc $TMPDIR/?.txt; head -c 29900 $TMPDIR/b.txt
```

```
<persisted-output>
Output too large (29.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/17eda235-1f51-48ee-82f1-035d06adb0fa/tool-results/boznkx6u1.txt

Preview (first 2KB):
   669   7075  47590 /tmp/claude-1001/b.txt
  1100  12681  87481 /tmp/claude-1001/f.txt
  1769  19756 135071 total
===== behaviour_mazor_2020.ipynb
--- [0] markdown
# Mazor, Friston and Fleming (2020) from ds003669, part 1: data checks, behaviour and models

**Paper.** Mazor M, Friston KJ, Fleming SM (2020). Distinct neural contributions to metacognition for detecting,
but not discriminating visual stimuli. *eLife* 9:e53900. [doi:10.7554/elife.53900](https://doi.org/10.7554/elife.53900).
The claims file was written from the published article as PubMed Central serves it (PMC7170652), with its appendices.

**Dataset.** [OPENNEURO:ds003669](https://openneuro.org/datasets/ds003669/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds003669.v1.0.0. The paper cites no version. This is the only published snapshot. Every file is
read from the address the archive's API gives for that snapshot; the `id` of each kind of file read is printed below.

**What the dataset holds.** 46 participants with a structural image, field maps and five runs of BOLD, and events files
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29900 $TMPDIR/f.txt
```

```
===== fmri_mazor_2020.ipynb
--- [0] markdown
# Mazor, Friston and Fleming (2020) from ds003669, part 2: imaging

**Paper.** Mazor M, Friston KJ, Fleming SM (2020). Distinct neural contributions to metacognition for detecting,
but not discriminating visual stimuli. *eLife* 9:e53900. [doi:10.7554/elife.53900](https://doi.org/10.7554/elife.53900).
The claims file was written from the published article as PubMed Central serves it (PMC7170652), with its appendices.

**Dataset.** [OPENNEURO:ds003669](https://openneuro.org/datasets/ds003669/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds003669.v1.0.0. The paper cites no version. This is the only published snapshot. Every file is
read from the address the archive's API gives for that snapshot; the `id` of each kind of file read is printed below.

**What was done.** The images of 42 participants are preprocessed and modelled from the raw files, in Python, following the Methods (SPM12)
with the settings of the paper's code. Part 1 (`behaviour_mazor_2020.ipynb`) has the data checks, the exclusions, the behaviour and the simulations. M1, O1 and
so on are the numbered notes in the opening comment of `claims/mazor-2020.yaml`.

**Readings.** Where the paper leaves a method open, every reading is run and printed under these names:

- main: the 35 participants; the model fitted to a region's mean series (O7a); contrast weights rebalanced over the regressors a participant has (O6a);
  maximum-probability atlas labels (O8a); slice timing after realignment, as the Methods have it (O3); no physiological regressors, as the dataset has no recordings (O4b);
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29900 $TMPDIR/f.txt | head -c 29900
```

```
xel FWE p 0.958 | largest cluster none | surviving: 0
39 participants      n 39 | peak t 3.10 at (12, 50, 2), voxel FWE p 0.726 | largest cluster none | surviving: 0
confidence by task | opposite

>> main                 n 35 | peak t 3.07 at (6, 68, -7), voxel FWE p 0.747 | largest cluster none | surviving: 0
complete only (O6b)  n 33 | peak t 3.13 at (-15, 62, -4), voxel FWE p 0.736 | largest cluster none | surviving: 0
authors' physiology  n 35 | peak t 2.61 at (-12, 68, 11), voxel FWE p 0.966 | largest cluster none | surviving: 0

>> slice timing first   n 35 | peak t 2.84 at (6, 68, -7), voxel FWE p 0.885 | largest cluster none | surviving: 0
39 participants      n 39 | peak t 2.89 at (6, 68, -7), voxel FWE p 0.864 | largest cluster none | surviving: 0
confidence by response | detection above / yes above
main                 n 35 | peak t 3.52 at (-30, 44, 23), voxel FWE p 0.396 | largest cluster 2 voxels at (-30, 44, 23), z 3.23, p 0.267 | surviving: 0

>> complete only (O6b)  n 33 | peak t 3.16 at (27, 35, 23), voxel FWE p 0.683 | largest cluster none | surviving: 0
authors' physiology  n 35 | peak t 3.20 at (-33, 44, 23), voxel FWE p 0.667 | largest cluster none | surviving: 0
slice timing first   n 35 | peak t 3.45 at (-30, 44, 23), voxel FWE p 0.440 | largest cluster 2 voxels at (-30, 44, 23), z 3.17, p 0.267 | surviving: 0

>> 39 participants      n 39 | peak t 3.22 at (27, 35, 23), voxel FWE p 0.605 | largest cluster none | surviving: 0
confidence by response | opposite
main                 n 35 | peak t 2.56 at (-27, 62, -13), voxel FWE p 0.966 | largest cluster none | surviving: 0
[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59800 $TMPDIR/f.txt | head -c 29900
```

```
es"), "no": ("quadratic", "no")}, ["FPl", "FPm", "right STS", "pre-SMA", "right BA10"])
>> main, yes - no: FPl t(33) = -1.18, p = 0.245, mean -0.0243, 17 of 34 above 0; FPm t(33) = -0.47, p = 0.64, mean -0.0117, 21 of 34 above 0; right STS t(33) = 0.34, p = 0.736, mean 0.00677, 17 of 34 above 0; pre-SMA t(33) = 1.48, p = 0.147, mean 0.0356, 22 of 34 above 0; right BA10 t(33) = -0.04, p = 0.967, mean -0.00176, 20 of 34 above 0
main, yes: FPl t(34) = 2.17, p = 0.0371, mean 0.0318, 25 of 35 above 0; FPm t(34) = 1.66, p = 0.106, mean 0.0285, 22 of 35 above 0; right STS t(34) = 4.85, p = 2.66e-05, mean 0.077, 29 of 35 above 0; pre-SMA t(34) = 4.98, p = 1.81e-05, mean 0.086, 27 of 35 above 0; right BA10 t(34) = 1.54, p = 0.132, mean 0.0486, 24 of 35 above 0

>> main, no: FPl t(33) = 4.08, p = 0.000267, mean 0.0569, 25 of 34 above 0; FPm t(33) = 2.43, p = 0.0209, mean 0.0414, 22 of 34 above 0; right STS t(33) = 4.07, p = 0.000274, mean 0.07, 28 of 34 above 0; pre-SMA t(33) = 3.06, p = 0.00433, mean 0.0517, 26 of 34 above 0; right BA10 t(33) = 2.22, p = 0.0334, mean 0.0522, 21 of 34 above 0

>> 
t (p), * below 0.05
                                         FPl             FPm       right STS         pre-SMA      right BA10
test     reading                                                                                            
no       main                 +4.08 (0.000)*  +2.43 (0.021)*  +4.07 (0.000)*  +3.06 (0.004)*  +2.22 (0.033)*
         voxel mean (O7b)     +3.93 (0.000)*  +2.48 (0.019)*  +4.11 (0.000)*  +3.16 (0.003)*  +2.16 (0.038)*
         atlas at 25% (O8b)   +3.92 (0.000)*  +2.54 (0.016)*  +4.07 (0.000)*  +3.06 (0.004)*  +2.22 (0.033)*
         atlas at 50% (O8b)   +3.77 (0.001)*  +2.41 (0.022)*  +4.07 (0.000)*  +3.06 (0.004)*  +2.22 (0.033)*
         authors' physiology  +3.15 (0.003)*  +2.27 (0.030)*  +4.52 (0.000)*  +3.54 (0.001)*  +1.57 (0.127) 
         slice timing first   +3.71 (0.001)*  +2.28 (0.029)*  +4.01 (0.000)*  +3.10 (0.004)*  +1.99 (0.055) 
   
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29900 $TMPDIR/b.txt | head -c 29900; echo; echo =========F; tail -c +89700 $TMPDIR/f.txt | head -c 15000
```

```
ean  -0.1014  t(34) =  -5.45  p = 4.4e-06  d = -0.92  BF01 = 0.000226
(b) no - dis [confidence rule over all d]      mean  -0.0878  t(38) =  -5.64  p = 1.76e-06  d = -0.90  BF01 = 9.88e-05
(b) no - dis [rates over the whole run (]      mean  -0.1062  t(35) =  -5.82  p = 1.32e-06  d = -0.97  BF01 = 7.28e-05
(b) no - dis [motion by range (O1b)]           mean  -0.1000  t(34) =  -5.42  p = 4.92e-06  d = -0.92  BF01 = 0.000251
(b) yes - dis [the paper's 35]                 mean   0.0772  t(34) =   4.21  p = 0.000178  d = 0.71  BF01 = 0.00725
(b) yes - dis [confidence rule over all d]     mean   0.0676  t(38) =   3.83  p = 0.000471  d = 0.61  BF01 = 0.0187
(b) yes - dis [rates over the whole run (]     mean   0.0643  t(35) =   3.54  p = 0.00114  d = 0.59  BF01 = 0.0409
(b) yes - dis [motion by range (O1b)]          mean   0.0775  t(34) =   4.23  p = 0.000169  d = 0.71  BF01 = 0.00691

participants with at most one false alarm: {'MP02333': 1} | next lowest: 4
their two detection areas set to 0, as makeFig2.m leaves them:
yes - no                                       mean   0.1687  t(34) =   7.84  p = 4.02e-09  d = 1.32  BF01 = 2.88e-07
(a) no - dis                                   mean  -0.1215  t(34) =  -4.20  p = 0.00018  d = -0.71  BF01 = 0.00736
(a) yes - dis                                  mean   0.0472  t(34) =   1.41  p = 0.168  d = 0.24  BF01 = 2.96
(b) no - dis                                   mean  -0.1193  t(34) =  -4.13  p = 0.000222  d = -0.70  BF01 = 0.00894
(b) yes - dis                                  mean   0.0494  t(34) =   1.49  p = 0.145  d = 0.25  BF01 = 2.65

--- [30] markdown
### Metacognitive sensitivity, the two orientations

[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 15500 $TMPDIR/b.txt | tail -c +1900
```

```
ttention-monitoring | tested, simulation |
| the other 23 claims | tested in part 2 |

No claim is blocked.
--- [1] code
import warnings
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import detconf as dc
import fmri
import models

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 120)

[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 30200 $TMPDIR/b.txt | tail -c +15500
```

```
ble runs {c.to_dict()}"
print("\nThe paper:                                35 participants, by usable runs {5: 15, 4: 14, 3: 5, 2: 1}")
print("confidence rule on the last run (the code):", tell(main))
for k, v in others.items():
    print(f"{k + ':':42s}", tell(v), "| added", sorted(set(v) - set(main)), "lost", sorted(set(main) - set(v)))
print("\nruns dropped among those kept:", {s: sorted(set(people[s]) - {int(k) for k in r}) for s, r in main.items() if len(r) < 5})
>> runs measured: 230; largest shift from the first volume, mm: median 0.77, max 3.73
runs over 4 mm by displacement (a): {}
runs over 4 mm by range (b): {('MP02377', 2): 4.1, ('MP02377', 3): 4.0}

>> 
The paper:                                35 participants, by usable runs {5: 15, 4: 14, 3: 5, 2: 1}
confidence rule on the last run (the code): 35 participants, by usable runs {5: 15, 4: 14, 3: 5, 2: 1}
confidence rule over all data (Methods):   39 participants, by usable runs {6: 1, 5: 17, 4: 16, 3: 4, 2: 1} | added ['MP02349', 'MP02367', 'MP02368', 'MP02408', 'MP02428', 'MP02506', 'MP02523'] lost ['MP02333', 'MP02360', 'MP02399']
rates over the whole run (O1b):            36 participants, by usable runs {5: 22, 4: 11, 3: 3} | added ['MP02398'] lost []
motion by range (O1b):                     35 participants, by usable runs {5: 15, 4: 13, 3: 6, 2: 1} | added [] lost []

runs dropped among those kept: {'MP02319': [2], 'MP02320': [1], 'MP02328': [1], 'MP02332': [2, 4], 'MP02336': [3], 'MP02337': [1, 5], 'MP02339': [2], 'MP02341': [3], 'MP02351': [3, 4], 'MP02360': [3, 4], 'MP02363': [4], 'MP02364': [1, 2, 4], 'MP02376': [4], 'MP02377': [2], 'MP02378': [2, 4], 'MP02417': [1], 'MP02425': [5], 'MP02500': [2], 'MP02522': [2], 'MP02552': [3]}

--- [14] markdown
[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "excluded|exclusion|orthogon|concatenat|Appendix 3|global confidence|seven|criterion.*equal|decoding|median|onTask|rightmost|switch|repeat|physiolog|stimulus offset|instruction" *.txt | cut -c1-1500 | head -c 29000
```

```
19:Under one family of models ( first-order models ), confidence in detection judgments is formed in the same way as confidence in discrimination judgments. For example, in evidence-accumulation models, confidence can be evaluated as the distance of the losing accumulator from the threshold at the time of decision ( Vickers, 1979 ; Merkle and Van Zandt, 2006 ). Similarly, in models of discrimination confidence based on Signal Detection Theory (SDT), decision confidence is assumed to be proportional to the strength of the available evidence supporting the decision, which is modeled as the distance of the perceptual sample from the decision criterion on a strength-of-evidence axis ( Wickens, 2002 , section 5.2). While first-order models are traditionally symmetric, they can be adapted to account for the asymmetry between judgments about presence and absence. For example, unequal-variance (uv-SDT) and multi-dimensional SDT models account for the inherent difference between presence and absence by making the signal distribution wider than the noise distribution ( Wickens, 2002 , section 3.4), or by assuming a high-dimensional stimulus space, in which the absence of a signal is represented as a distribution centered around the origin ( King and Dehaene, 2014 ; Wickens, 2002 , section 7.2). Importantly, first-order models treat the process of metacogntive evaluation of detection and discrimination as qualitatively similar, with any differences between detection and discrimination e
37:Task performance was similar for detection (75% accuracy, d’=1.48) and discrimination blocks (76% accuracy, d’=1.50). Repeated measures t-tests failed to detect a difference between tasks both in mean accuracy (t(34) = −0.90, p=0.37, BF 01 = 5.15), and d’ ( t(34) = −0.30, p=0.76, BF 01 =7.29), indicating that performance was well matched. Responses were also balanced for the two tasks. The probability of responding yes (target present) in the detection task was 0.49 ± 0.11, and not significa
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q.py <<'E'
import sys; sys.path.insert(0,'.')
import detconf as dc, collections
f=dc.list_files()
print(len(f), collections.Counter(n.split('/')[-1].split('_')[-1] for n in f))
print([n for n in f if any(k in n.lower() for k in('physio','derivat','readme','stim'))])
print(sorted(n for n in f if '/' not in n))
E
python3 $TMPDIR/q.py; ls docs 2>&1
```

```
Exit code 2
Traceback (most recent call last):
  File "/tmp/claude-1001/q.py", line 2, in <module>
    import detconf as dc, collections
ModuleNotFoundError: No module named 'detconf'
ls: cannot access 'docs': No such file or directory
```

**Agent calls Bash**

```bash
cd  sed -n '337,352p;425,470p' paper/*.txt | cut -c1-2500; echo ======; sed -n '675,800p' paper/*.txt | cut -c1-1800 | head -c 14000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '175,206p;340,352p' paper/*.txt | cut -c1-2500; grep -n -i "echo spacing\|readout\|polynomial\|slice timing\|two-tailed\|decode\|29 part\|t(29)" paper/*.txt | cut -c1-1200 | head -c 12000; sed -i "s#'\.'#' $TMPDIR/q.py; python3 $TMPDIR/q.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, pandas as pd
from scipy import ndimage, stats
import detconf as dc, fmri
# pair_kind: detection, present CW then present ACW
t=pd.DataFrame(dict(run=1,block=0,trial_type='x',stimulus=[1.,3.,3.,0.,0.,1.],said=[1.,0.,1.,0.,1.,1.],missed=False))
for r in 'ab': print(r, list(fmri.pair_kind(t,r)))
rng=np.random.default_rng(0)
# expected share of pairs lost
S=rng.choice([0,0,1,3],size=(20000,40)); same=(S[:,1:]==S[:,:-1]); cat=((S[:,1:]>0)==(S[:,:-1]>0))
print('detection pairs per block: same code',same.sum(1).mean(),'same category',cat.sum(1).mean())
# auroc, meta_d, quadratic, jzs
from scipy.stats import norm
n=200000; s=rng.integers(0,2,n); x=rng.normal(np.where(s,.75,-.75)); said=(x>0.1)*1
ed=np.quantile(np.abs(x-.1),np.arange(1,6)/6); conf=1+np.searchsorted(ed,np.abs(x-.1))
step=np.where(said==1,5+conf,6-conf); C=np.stack([np.bincount(step[s==k],minlength=12) for k in (0,1)])
print('metad ratio,d',dc.meta_d(C),'zroc slope',dc.line(*dc.zroc(C)))
y=[1,2,2.5,4,7,9]; X=np.arange(1,7)-3.5; print(dc.quadratic(y),np.polyfit(X,y,2)); print('BF',dc.jzs_bf01(-.9,35))
# RFT on null
g=np.stack(np.meshgrid(*[np.arange(-22,23)]*3,indexing='ij')); mask=(g**2).sum(0)<=20**2
for f in (2.5,3.3):
  fp=vx=0;N=60;est=[]
  for i in range(N):
    e=np.array([ndimage.gaussian_filter(rng.normal(size=mask.shape),f/2.3548)[mask] for _ in range(35)])
    T,res,k=fmri.one_sample(e); rows,info=fmri.clusters(T,res,mask,34)
    est.append(info['fwhm']); fp+=any(r['p_cluster']<.05 for r in rows); vx+=info['max_p_fwe']<.05
  print('fwhm true',f,'est',np.mean(est,0),'cluster FWE',fp/N,'voxel FWE',vx/N)
# hrf / ar / slice timing
print('hrf peak s',fmri.HRF.argmax()*fmri.DT)
tt=np.arange(179)*fmri.TR; sig=lambda u:np.sin(2*np.pi*u/40)
Y=np.stack([sig(tt+k*fmri.TR/48) for k in (0,23,47)]).astype(np.float32); o=fmri.slice_timing(Y,np.array([0,23,47])); 
print('slice timing err',np.abs(o-sig(tt+23*fmri.TR/48))[:,15:-15].max(1), 'raw',np.abs(Y-sig(tt+23*fmri.TR/48))[:,15:-15].max(1))
b=rng.normal(size=(5,4,300)); print('xclass null',np.mean([fmri.cross_classify(rng.normal(size=(5,4,300))) for _ in range(150)]))
b=rng.normal(size=(5,4,300)); b[:,[0,2]]+=.5; print('xclass signal',fmri.cross_classify(b))
E
python3 $TMPDIR/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np, pandas as pd
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/a.py <<'E'
import sys; sys.path.insert(0,'
import fmri, detconf as dc, tarfile, io, numpy as np, re
b=dc.get(fmri.FSL_ATLASES)
with tarfile.open(fileobj=io.BytesIO(b),mode='r:bz2') as t:
    for m in t:
        if m.name.endswith('.xml') and re.search('triatum|entralFrontal',m.name):
            print(m.name); print('\n'.join(l for l in t.extractfile(m).read().decode('latin1').splitlines() if '<label' in l)[:2500])
g=fmri.atlas_masks(fmri.load_atlases()); xyz=fmri.grid_mm()
for k,v in g['label'].items():
    p=xyz[v.ravel()]; r=p[p[:,0]>0]; print(k,v.sum(),r.mean(0).round(0))
E
python3 $TMPDIR/a.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/a.py", line 2, in <module>
    import fmri, detconf as dc, tarfile, io, numpy as np, re
  File "fmri.py", line 21, in <module>
    import nibabel as nib
ModuleNotFoundError: No module named 'nibabel'
```

**Agent**

The read-through is done, but this Python has no numpy, so I'm setting up a throwaway environment to test the helper functions on synthetic inputs.

**Agent calls Bash**

```bash
cd  python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pandas requests nibabel scikit-learn 2>&1 | tail -5; $TMPDIR/v/bin/python $TMPDIR/q.py; $TMPDIR/v/bin/python $TMPDIR/t.py
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
1095 Counter({'events.tsv': 236, 'bold.json': 231, 'bold.nii': 230, 'magnitude1.json': 50, 'magnitude1.nii': 50, 'magnitude2.json': 50, 'magnitude2.nii': 50, 'phasediff.json': 50, 'phasediff.nii': 50, 'T1w.json': 46, 'T1w.nii': 46, '.gitattributes': 2, 'CHANGES': 1, 'description.json': 1, '.bidsignore': 1, 'config': 1})
[]
['.bidsignore', '.gitattributes', 'CHANGES', 'dataset_description.json', 'task-detectdiscrim_bold.json']
a ['', '', 'switch', '', 'switch', '']
b ['', '', 'switch', '', 'switch', 'repeat']
detection pairs per block: same code 14.62535 same category 19.50615
metad ratio,d (np.float64(1.00267602524172), np.float64(1.484189613238045)) zroc slope (np.float64(0.9976203620882477), np.float64(0.9999748524647596))
[1.61428571 0.26785714] [0.26785714 1.61428571 3.46875   ]
BF 5.150019831786276
fwhm true 2.5 est [2.67165534 2.67239564 2.67400857] cluster FWE 0.03333333333333333 voxel FWE 0.0
fwhm true 3.3 est [3.42804187 3.42416512 3.42508082] cluster FWE 0.03333333333333333 voxel FWE 0.0
hrf peak s 4.97
slice timing err [2.56587150e-03 4.70061893e-08 2.47602580e-03] raw [2.52224723e-01 2.94078714e-08 2.63120598e-01]
xclass null 0.01733333333333333
xclass signal 0.5
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/a.py <<'E'
import sys; sys.path.insert(0,'
import fmri, tarfile, io, re
want={"Striatum/striatum-structural-1mm":"striatum","NeubertVentralFrontalParcellation/VentralFrontal_thr25_1mm":"neubert"}
got={}
with tarfile.open(sys.argv[1],mode='r|bz2') as t:
    for m in t:
        if re.search('triatum|entralFrontal',m.name): print(m.name,m.size)
        if m.name.endswith('.xml') and re.search('triatum|entralFrontal',m.name):
            print('\n'.join(l for l in t.extractfile(m).read().decode('latin1').splitlines() if '<label' in l)[:2000])
        for k,n in want.items():
            if m.name.endswith(k+'.nii.gz'): got[n]=fmri.nifti(t.extractfile(m).read())
g=fmri.atlas_masks(got); xyz=fmri.grid_mm()
for k,v in g['label'].items():
    p=xyz[v.ravel()]; r=p[p[:,0]>0]; print(k,v.sum(),r.mean(0).round(0))
E
U=$($TMPDIR/v/bin/python -c "import sys;sys.path.insert(0,'.');import fmri;print(fmri.FSL_ATLASES)")
curl -sIL "$U" | grep -i -E "HTTP|length"
timeout 100 curl -sSL -o $TMPDIR/atl.tar.bz2 "$U"; ls -l $TMPDIR/atl.tar.bz2
timeout 150 $TMPDIR/v/bin/python $TMPDIR/a.py $TMPDIR/atl.tar.bz2
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/m.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, models, detconf as dc, warnings; warnings.filterwarnings('ignore')
P=[];D=[];S=[]
for k in range(40):
    c=models.attention(np.random.default_rng(k)); l=dc.paired(c[:,0,0],c[:,1,0]); P.append((l['p']<.05,all(dc.paired(c[:,i,1])['mean']>0 and dc.paired(c[:,i,1])['p']<.05 for i in range(4))))
    c=models.static(np.random.default_rng(k),1.0); S.append(dc.paired(c[:,0,1],c[:,1,1])['p']<.05)
print('attention: linear int sig, all quad sig',np.mean(P,0),'static equal var yes-no sig',np.mean(S))
E
timeout 100 $TMPDIR/v/bin/python $TMPDIR/m.py &
curl -s "https://s3.amazonaws.com/openneuro.org/ds003669/task-detectdiscrim_bold.json" | head -c 3000; wait
```

```
HTTP/2 200 
content-length: 43655793
-rw-r--r-- 1 runner runner 43655793 Dec 31 18:27 /tmp/claude-1001/atl.tar.bz2
data/atlases/Striatum/striatum-structural-2mm.nii.gz 5322
data/atlases/Striatum/striatum-con-label-thr50-3sub-2mm.nii.gz 5542
data/atlases/Striatum/striatum-con-label-thr25-3sub-2mm.nii.gz 5546
data/atlases/Striatum/striatum-con-label-thr25-7sub-2mm.nii.gz 5737
data/atlases/Striatum/striatum-con-label-thr50-7sub-2mm.nii.gz 5758
data/atlases/NeubertVentralFrontalParcellation/VentralFrontal_thr75_summaryimage_2mm.nii.gz 7275
data/atlases/Striatum/striatum-structural-1mm.nii.gz 35297
data/atlases/Striatum/striatum-con-label-thr25-3sub-1mm.nii.gz 36507
data/atlases/Striatum/striatum-con-prob-thr50-2mm.nii.gz 36761
data/atlases/Striatum/striatum-con-label-thr50-3sub-1mm.nii.gz 36831
data/atlases/Striatum/striatum-con-label-thr25-7sub-1mm.nii.gz 37595
data/atlases/Striatum/striatum-con-label-thr50-7sub-1mm.nii.gz 37752
data/atlases/NeubertVentralFrontalParcellation/VentralFrontal_thr75_summaryimage_1mm.nii.gz 40911
data/atlases/Striatum/striatum-con-prob-thr25-2mm.nii.gz 44069
data/atlases/NeubertVentralFrontalParcellation/VentralFrontal_thr25_2mm.nii.gz 55654
data/atlases/Striatum/striatum-con-prob-thr50-1mm.nii.gz 264291
data/atlases/Striatum/striatum-con-prob-thr25-1mm.nii.gz 306808
[... 36 more lines not kept]
```

Result: the fetched text is not kept.

**Agent**

**Verdict: 29 claims reproduced, 4 partially reproduced, 5 not reproduced, 0 blocked, out of the 38 in the claims file.** I ran no analysis on the recordings. I tested the helper functions on synthetic inputs and queried the archive's file list. `docs/` (the protocol and archive pages) was not among my files, so I worked from your instructions alone.

"Main" below is the notebook's 35-participant primary reading. Cell numbers are 0-based: B = `behaviour_mazor_2020.ipynb`, F = `fmri_mazor_2020.ipynb`.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| performance-matched | reproduced | Accuracy is 75.1% and 76.1%, d' is 1.479 and 1.502. Paired tests give t = -0.90 and -0.30 (B17). |
| responses-balanced | reproduced | Rates are 0.493 (p = 0.70) and 0.503 (p = 0.83), within tolerance (B19). |
| highest-confidence-most-common | reproduced | Level 6 has the highest mean count for all four responses, and also in proportions (B21). |
| confidence-higher-for-yes | reproduced | 4.71 against 4.09, t(34) = 4.82 (B23). |
| maximum-confidence-share | reproduced | Shares are 45.5% and 26.2%, t = 5.63. Without the top rating, t = 2.39, p = 0.022 (B25). |
| auroc2-yes-above-no | reproduced | t(34) = 8.29, yes higher (B27). |
| auroc2-no-below-discrimination | partially_reproduced | "No" is below the baseline (t = -5.63 and -5.45). "Yes" is significantly above it under both readings (t = 4.03 and 4.21), where the paper has p = 0.07 (B29). |
| auroc2-equal-for-orientations | reproduced | t(34) = 0.06, p = 0.95 (B31). |
| rt-correct-faster | reproduced | Raw means are 850 and 939 ms; log-time t = 10.49 (B33). |
| rt-yes-faster | reproduced | Raw means are 850 and 896 ms; t = 3.37, p = 0.002 (B35). |
| button-presses-equal | reproduced | No level differs (smallest p = 0.143). Levels 1 and 6 need more presses than 3 and 4 in both tasks (B37). |
| zroc-slopes | reproduced | Discrimination slopes are 1.007 to 1.015 and detection slopes 0.68 to 0.71, in all readings (B39). |
| model-sdt | reproduced | "Yes" exceeds the other three (t > 23, all seeds). With signal SD 1 the yes/no difference is gone in 4 of 5 seeds; the fifth has p = 0.038 (B43). |
| model-dynamic-criterion | reproduced | With the Appendix values, detection is positive in all 5 seeds and discrimination is never positive. It fails if the Appendix values are combined with the code's criterion search (B45). |
| model-attention-monitoring | reproduced, fragile | All four quadratic terms are positive in every seed. The linear yes/no difference is significant at the base seed (p = 0.0003) but in only 3 of 5 seeds (B47). |
| confidence-linear-rois | reproduced | All four signs are as stated, p ≤ 0.007, in every reading (F18). |
| confidence-linear-no-interaction-rois | reproduced | None of the 12 tests is significant in any reading (F20). |
| confidence-linear-no-interaction-fpc | reproduced | Nothing survives at voxel or cluster level under any mask (F22). |
| wholebrain-no-task-by-confidence | reproduced | No cluster survives in either direction (F24). |
| rtpj-confidence-by-response | not_reproduced | The main cluster has 14 voxels at the exact printed peak, z 3.70, FWE p = 0.615. It survives (40 voxels, z 4.76) only with the authors' physiological columns, which are not in the dataset (F26). |
| rtpj-quadratic | reproduced | Overall t = 5.57; detection minus discrimination t = 2.11, p = 0.042. The task part is lost with physiology (p = 0.130) and with 39 participants (p = 0.074) (F28). |
| rtpj-linear-interaction-survives | not_reproduced | t(33) = 0.81, p = 0.43; not significant in any reading (F30). |
| prespecified-rois-no-quadratic | partially_reproduced | The ventral striatum is significant (t = 2.34, p = 0.025); the other three are not. With slice timing first it is p = 0.055, which would be "reproduced" (F32). |
| prespecified-rois-no-interaction-categorical | reproduced | None of 16 tests is significant in main. One is (vmPFC, linear yes minus no) under O7b, p = 0.041 (F34). |
| fpc-positive-quadratic | reproduced | FPl, FPm and BA46 give p = 0.003, 0.031 and 0.003. FPm fails under O7b (p = 0.071) (F36). |
| fpc-quadratic-in-detection | reproduced | FPm t = 2.89 and FPl t = 4.35; holds in every reading (F38). |
| fpc-no-quadratic-in-discrimination | reproduced | p = 0.99 and 0.35; null in every reading (F40). |
| fpm-linear-interactions | partially_reproduced | Detection is more negative than discrimination (t = -2.50, p = 0.018). Yes minus no is not significant (t = 0.90, p = 0.38) (F42). |
| wholebrain-quadratic-detection-clusters | not_reproduced | One cluster survives (45 voxels at [6,35,32]) and it holds none of the three printed peaks. With the authors' physiology it holds the pre-SMA peak, which would be "partial" (F44). |
| wholebrain-no-quadratic-discrimination | reproduced | Nothing survives; the largest cluster has 4 voxels (F46). |
| rba10-linear-by-task | reproduced | t(34) = -3.09, p = 0.004, in the authors' cluster. With physiology p = 0.060 (F48). |
| quadratic-similar-for-yes-and-no | reproduced | None of five regions differs (smallest p = 0.147) (F50). |
| metacognitive-efficiency-uncorrelated | reproduced | 0 of 12 Spearman correlations are significant (F52). |
| variance-ratio-uncorrelated | reproduced | 0 of 6 are significant and all are below 0.25 in absolute value, under (i) and (ii) (F54). |
| switch-against-repeat | partially_reproduced, provisional | The four "none" regions hold. FPl is p = 0.0547 under (a)(i), which rounds to 0.05 and passes, but p = 0.060 to 0.134 under the other three readings (F56). The pair coding is also wrong (B1). |
| global-confidence-correct-trials | not_reproduced | vmPFC is positive (t = 3.36) and BA46 negative (t = -3.64), both opposite to the paper; pMFC and ventral striatum also pass correction (F58). |
| no-main-effect-of-task | reproduced | None of seven ROIs is significant (smallest p = 0.29). No main whole-brain cluster survives, but one does in each of two variants (p = 0.046 and 0.047) (F60). |
| cross-classification-visibility | not_reproduced | Neither region passes correction in any split, correction or sidedness; the smallest corrected p is 0.147 (F62). |

**Blocked claims:** the notebook lists none, and I agree. The archive's file list (1,095 files) confirms that there are no physiological recordings. That limits the first-level models but blocks no claim.

**Chance level:** cross-classification chance is 50% in both the paper's design and the notebook. On random data `cross_classify` averaged +1.7 points over 150 draws, which I take as sampling noise.

## B. Problems

1. **[affects a conclusion] `fmri.pair_kind`, F56.** The paper pairs trials of the same stimulus *category*, for example signal present followed by signal present.
   - The function compares raw `stimulus` codes. In detection, "present" is coded 1 or 3 by grating orientation, so a present trial followed by a present trial of the other orientation is not a pair.
   - My synthetic test confirmed this. About a quarter of valid detection pairs are lost (14.6 against 19.5 per 40-trial block). Reading (b) has the same fault.
   - FPl sits at p = 0.0547, so the outcome could move either way. Fix the coding and rerun.

2. **[affects a conclusion] Missing readings for switch-against-repeat, F56.** The criterion names O3 and O7. The table omits the voxel mean (O7b), although those betas exist, and slice timing first, which was never fitted for this model. Neither omission is stated in the notebook.

3. **[affects a conclusion] No physiological regressors, F11, F26, F44.** The Methods include them and the dataset lacks them, so O4(b) is the right main reading. However, two "not reproduced" outcomes become "partially reproduced" with the authors' columns: rtpj-confidence-by-response and wholebrain-quadratic-detection-clusters. The conclusions should say that these failures may reflect missing data.

4. **[affects a conclusion] Outcomes near threshold depend on the reading.**
   - They are prespecified-rois-no-quadratic, prespecified-rois-no-interaction-categorical, fpc-positive-quadratic, rtpj-quadratic and rba10-linear-by-task.
   - The tables show this; the conclusions must state it.

5. **[affects a conclusion] Appendix 3 may be mislabelled, F58.**
   - The authors' "global confidence" map correlates 0.89 with the notebook's *main effect of correct trials* and -0.04 with its confidence modulator.
   - That main effect also gives vmPFC -3.22, pMFC -2.42 and BA46 +4.55, close to the printed -3.06, -2.48 and 3.77. FPl does not match (-1.61 against +1.52).
   - This is strong evidence of a wrong contrast, not proof. The outcome stays "not reproduced".

6. **[affects a conclusion] Seed dependence of model-attention-monitoring, B47.** In my 40 extra simulations the linear yes/no difference was significant in 48%, and all four quadratic terms in 98%. The direction was the same in all five notebook seeds, but one run of 35 simulated participants is close to a coin flip.

7. **[does not affect a conclusion] Regions under O9.** The introduction says the authors' clusters are used "where this analysis finds none". `fmri.regions` uses them always, even though F44 finds its own medial frontal cluster and the physiology variant finds an rTPJ cluster. These clusters come from the same participants, so tests in them are not independent of selection.

8. **[does not affect a conclusion] Unsettled run timing, F8 and F9.** In six runs the best-fitting clock is 6.7 to 26.9 s away from the one used. They are kept, with no check that leaves them out. Its effect on the cluster claims is unknown.

9. **[does not affect a conclusion] SPM replaced by Python and ANTs.** This is stated and reasonable. Agreement with the authors' maps is moderate (0.60 to 0.85), so exact cluster sizes should not be expected.

10. **[does not affect a conclusion] Unsourced or unprinted settings.** The readout time (0.030625 s) and echo difference (2.46 ms) are typed into `preprocess` and `field_hz` without a source. O5(b) is not run because the authors' `orth` field is 0, but that value is never printed.

11. **[does not affect a conclusion] AUROC2 variant, B29.** Setting one participant's two detection areas to 0 gives yes minus no t = 7.84, against 7.83 printed. It does not recover the paper's other two values (-4.20 against -4.89, and 1.41 against 1.84), so it explains the discrepancy only in part.

12. **[does not affect a conclusion] Dropped participants in cross-classification, F62.** Split (a)(i) uses 26 of 29 participants. This shows only in the degrees of freedom.

13. **Claims file, reported and not corrected.**
    - [affects a conclusion] switch-against-repeat says "same stimulus" where the paper says "same stimulus category". This probably led to problem 1.
    - [does not affect a conclusion] M5 says that onsets count from the sixth volume. In this dataset that holds for only two participants, and the notebook rightly follows the data (B7).

**Checks that passed:**
- **On synthetic inputs:** meta-d', the zROC slope, polynomial coefficients, the Bayes factor, slice timing and the HRF peak. Smoothness was estimated slightly high, and cluster error was about 3% on null data.
- **Atlas labels:** the indices match FSL's own label files.
- **Sample:** the 35 participants and their run counts match the paper exactly.

## C. What I could not check

- **Switch against repeat with correct pairs.** Needed: F56 rerun with detection stimuli coded present or absent, under O7b and slice timing first as well.
- **Normalization quality.** The match to the template falls to 0.62 (MP02364), and only numbers are given. Needed: overlays of the normalized structural and mean functional images for the worst cases.
- **Influence of the six badly timed runs.** Needed: F26 and F44 repeated without them.
- **Whether the surviving medial frontal cluster overlaps the authors' pre-SMA cluster.** Needed: the voxel overlap, and the region tests repeated in this analysis's own cluster.
- **Claims about the authors' files** (`orth` = 0, the 35 names and runs, onset shifts, `makeFig2.m`). I did not open the repository. Needed: these values printed by a cell.
- **Field-map direction.** It was tested in three participants, with small differences in match (for example 0.342 against 0.332). Needed: the same comparison for everyone.

## End of run

25 turns, 3 minutes, $1.78 at API prices, result: success.
