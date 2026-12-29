# jeong-2026 · author-revise-2 · run 52543642610

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls . entries/jeong-2026 transcripts/jeong-2026 paper questions; cat transcripts/jeong-2026/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1d7052d4-ac7a-4c2a-85da-cd2ce9b77952/tool-results/bwvjilcce.txt

Preview (first 2KB):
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
[... 19 more lines not kept]
```

```
Tue Dec 29 15:05:02 UTC 2026
.:
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
[... 532 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,330p docs/protocol.md
```

```
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,700p docs/protocol.md; ls attempts | grep jeong; cat entries/jeong-2026/entry.yaml
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
[... 387 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/jeong-2026-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: jeong-2026-01
3	datasets:
4	- archive: dryad
5	  id: v9s4mw78c
6	  version: '418976'
7	  doi: 10.5061/dryad.v9s4mw78c
8	  relation: primary
9	paper: doi:10.7554/elife.93994
10	date: 2026-12-29
11	entry: jeong-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1087 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/jeong-2026/ann.py entries/jeong-2026/README.md; ls -la executed executed/jeong-2026; nproc; free -g|head -2; cat questions/jeong-2026.yaml 2>&1|head; git status --short|head
```

```
"""The paper's distance regressor, trained with mini-batches so that it fits a CPU."""
from __future__ import annotations

import numpy as np

SIZES = (100, 50, 50, 1)


class Net:
    def __init__(self, n_in, rng):
        dims = (n_in,) + SIZES
        self.W = [rng.normal(0, 0.2, (a, b)).astype(np.float32) for a, b in zip(dims[:-1], dims[1:])]
        # PyTorch's default bias, uniform within 1/sqrt(inputs)
        self.b = [rng.uniform(-1, 1, b).astype(np.float32) / np.float32(np.sqrt(a)) for a, b in zip(dims[:-1], dims[1:])]
        self.v = [np.zeros_like(p) for p in self.W + self.b]

    def predict(self, X):
        W, b = self.W, self.b
        h = np.maximum(X @ W[0] + b[0], 0)
        h = np.maximum(h @ W[1] + b[1], 0)
[... 307 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jeong-2026; cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); 
for i,c in enumerate(nb['cells']):
    if len(sys.argv)>2 and str(i) not in sys.argv[2].split(','): continue
    print(f"=== [{i}] {c['cell_type']} {c.get('id')} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('--> ',t[:6000])
E
python3 $TMPDIR/show.py training_schedule_and_unit_checks.ipynb
```

```
=== [0] markdown 7fab2e2c 
# Jeong & Choi: checks of the training schedule, one session's clock and doubtful units
Paper. Jeong JH, Choi JS. Population analyses reveal heterogenous encoding in the medial prefrontal cortex
during naturalistic foraging. *eLife*. [doi:10.7554/elife.93994](https://doi.org/10.7554/elife.93994). The claims
file was written from the version of record (PubMed Central, PMC12768408) and Supplementary file 1.

Dataset. [DRYAD:v9s4mw78c](https://doi.org/10.5061/dryad.v9s4mw78c), version id 418976. The paper cites the
DOI without a version. This is the only version the archive lists as published (its `versionNumber` is 4), so it is
the one pinned. SHA-256 of the files read, from Dryad's file list:

- `BehaviorData.zip` 7b87df5f92304ebc6c453ab2c8f4ee44c0bd511665471cd6e8ed8c3f26a1b81c
- `EventClassificationData_4C.zip` ed1e4551cc96acff35b895da5c608857c36c448e7b997f6f8fb4f7fefd462f2a
- `FineDistanceDataset.zip` be7cf486bda0d3510333d7de4349b932b1514a06b5100370bee4c14878488d48
- `raw.zip` ef5d21db304f17483dce2a4cf2053cd334ea7d5f4ec92ed76645b7afb7f38024
- `README.md` baeb34644d086d2d9318248750068b063940e04d263f5ef1763ddcc5262d5cc2

This notebook decides no claim. It holds checks an independent verifier asked for on claims of `distance_regressor.ipynb` and
`behaviour_and_events.ipynb`: whether the shorter training schedule gives the errors of the code's own, whether the spikes and the tracking of
#21JAN5-210723-180401_IL share a clock, and whether units that share spikes or fire below 0.5 Hz change what is found.

[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/jeong-2026; python3 $TMPDIR/show.py training_schedule_and_unit_checks.ipynb 3,5,6,9,10,11,14,15; python3 $TMPDIR/show.py equalised_data_and_other_decoders.ipynb; cat result.json; cat .clean-run.json
```

```
<persisted-output>
Output too large (35.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1d7052d4-ac7a-4c2a-85da-cd2ce9b77952/tool-results/bzdwqtpbq.txt

Preview (first 2KB):
=== [3] code 733bcd6c ['sanity']
print("sessions", len(lob), "; units", len(session), "; 50 ms bins", sum(map(len, dist.values())), "; trials", sum(map(len, events.values())))
print("distance (cm), smallest and largest:", round(min(d.min() for d in dist.values()), 1), round(max(d.max() for d in dist.values()), 1))
print("columns of the deposited vectors equal the sorted units in every session:", all(fine[n]["X"].shape[1] == len(spikes[n]) for n in lob))
-->  sessions 40 ; units 632 ; 50 ms bins 1415260 ; trials 2313
distance (cm), smallest and largest: 3.9 104.1
columns of the deposited vectors equal the sorted units in every session: True

=== [5] code e1cce274 
some = lob[::4]

def units_kept(n, which):
    order = fine[n]["rank"] - 1
    return np.arange(len(order)) if which == "all" else np.sort(order[: -int(np.round(len(order) * 0.2))])

def one_fold(args):
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/jeong-2026; python3 $TMPDIR/show.py distance_regressor.ipynb > $TMPDIR/dr.txt; wc -c $TMPDIR/dr.txt; head -c 48000 $TMPDIR/dr.txt
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1d7052d4-ac7a-4c2a-85da-cd2ce9b77952/tool-results/bg1ahiyns.txt

Preview (first 2KB):
53109 /tmp/claude-1001/dr.txt
=== [0] markdown 6c4def74 
# Jeong & Choi: decoding distance from prefrontal ensembles
Paper. Jeong JH, Choi JS. Population analyses reveal heterogenous encoding in the medial prefrontal cortex
during naturalistic foraging. *eLife*. [doi:10.7554/elife.93994](https://doi.org/10.7554/elife.93994). The claims
file was written from the version of record (PubMed Central, PMC12768408) and Supplementary file 1.

Dataset. [DRYAD:v9s4mw78c](https://doi.org/10.5061/dryad.v9s4mw78c), version id 418976. The paper cites the
DOI without a version. This is the only version the archive lists as published (its `versionNumber` is 4), so it is
the one pinned. SHA-256 of the files read, from Dryad's file list:

- `BehaviorData.zip` 7b87df5f92304ebc6c453ab2c8f4ee44c0bd511665471cd6e8ed8c3f26a1b81c
- `EventClassificationData_4C.zip` ed1e4551cc96acff35b895da5c608857c36c448e7b997f6f8fb4f7fefd462f2a
- `FineDistanceDataset.zip` be7cf486bda0d3510333d7de4349b932b1514a06b5100370bee4c14878488d48
- `raw.zip` ef5d21db304f17483dce2a4cf2053cd334ea7d5f4ec92ed76645b7afb7f38024
- `README.md` baeb34644d086d2d9318248750068b063940e04d263f5ef1763ddcc5262d5cc2
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +48001 $TMPDIR/dr.txt
```

```
ms, with what the dataset shows of them

## glm-decoding-error (blocked)

The model needs the error of the nine control sessions, and the dataset has no neural data for them.
Its Lobsterbot part, error on number of units and recording site over the 40 sessions, is fitted here.
=== [44] code 23ca7319 
units = np.array([fine[n]["X"].shape[1] for n in lob])
A = np.c_[np.ones(len(lob)), units, is_il]
coef, *_ = np.linalg.lstsq(A, mae, rcond=None)
res = mae - A @ coef
s2 = (res ** 2).sum() / (len(mae) - 3)
se = np.sqrt(np.diag(s2 * np.linalg.inv(A.T @ A)))
for name, b, e in zip(("intercept", "units", "site (0 PL, 1 IL)"), coef, se):
    print(f"{name}: b {b:.3f}, SE {e:.3f}, p {2 * stats.t.sf(abs(b / e), len(mae) - 3):.3g}")
print(f"R2 {1 - (res ** 2).sum() / ((mae - mae.mean()) ** 2).sum():.3f} over {len(mae)} Lobsterbot sessions, without the term for the experiment")
-->  intercept: b 23.577, SE 1.558, p 1.99e-17
units: b -0.450, SE 0.095, p 3.26e-05
site (0 PL, 1 IL): b 1.017, SE 0.974, p 0.303
R2 0.377 over 40 Lobsterbot sessions, without the term for the experiment
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/jeong-2026; python3 $TMPDIR/show.py behaviour_and_events.ipynb > $TMPDIR/be.txt; grep -n "^=== " $TMPDIR/be.txt | awk -F: '{print $1": "$2}' | cut -c1-110; for i in 17 18 51 58 59 60 61 62 87 88; do python3 $TMPDIR/show.py behaviour_and_events.ipynb $i; done; git -C  log --oneline | head -3; curl -sS -m 20 -o /dev/null -w '%{http_code}\n' https://github.com/ ; grep -rn "github.com" claims/jeong-2026.yaml | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd executed/jeong-2026; cat > $TMPDIR/out.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        t=''.join(''.join(o.get('text',[])) for o in c['outputs'])
        print(f'=== [{i}] {c["id"]}',c['metadata'].get('execution',{}).get('iopub.status.busy','')[11:19]); print(t[:5000])
E
python3 $TMPDIR/out.py training_schedule_and_unit_checks.ipynb
```

```
=== [1] c6f4fecc 13:42:09

=== [3] 733bcd6c 13:42:15
sessions 40 ; units 632 ; 50 ms bins 1415260 ; trials 2313
distance (cm), smallest and largest: 3.9 104.1
columns of the deposited vectors equal the sorted units in every session: True

=== [5] e1cce274 13:42:15
1621 s
error (cm) on one fold; step of the best weights and steps taken by the code's schedule:
                 session           units  error code  best  steps  error batches  batches minus code
#20JUN1-200814-120239_PL without top 20%       20.52  8497   9498          20.92                0.39
#20JUN1-200902-112156_PL without top 20%       16.30  9709  10710          17.12                0.81
#20JUN1-200923-142219_PL without top 20%       12.70  6251   7252          12.71                0.01
#21AUG3-211027-181235_PL without top 20%       23.15  5045   6046          23.20                0.05
#21AUG3-211116-180128_PL without top 20%       19.55  7567   8568          19.92                0.37
#21AUG4-211116-172339_PL without top 20%       18.87  7113   8114          18.51               -0.36
#21JAN2-210408-165218_IL without top 20%       19.10  8196   9197          19.40                0.30
#21JAN2-210422-184754_IL without top 20%       20.93  7491   8492          20.92               -0.02
#21JAN5-210622-180202_PL without top 20%       21.35  7708   8709          21.57                0.22
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 27000 $TMPDIR/dr.txt | tail -c +2500
```

```
kes several minutes on this runner and there are 200
fits per pass, so each fit here takes 4500 steps on random batches of 512 bins with a falling learning rate. `training_schedule_and_unit_checks.ipynb` runs the
code's schedule to its own stopping point on ten sessions and compares the two. There the code's schedule has the lower error by 0.23 cm on average.

Seeds. The main regressor is run in full under the claim's seed. Under the four further seeds one fold of five is
scored in every session (a time limit), so those errors rest on a fifth of the bins.
=== [1] code 6339e1ad 
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"     # many small fits run in parallel
# One code path in the numerical libraries on every x86 machine, so that the digits do not depend on the processor.
os.environ["OPENBLAS_CORETYPE"] = "Haswell"
os.environ["NPY_DISABLE_CPU_FEATURES"] = "X86_V4 AVX512_ICL AVX512_SPR"
import time
import warnings

import numpy as np
import pandas as pd
from scipy import stats

import ann
[... 348 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 48100 $TMPDIR/dr.txt | tail -c +27000
```

```
df 39, p 9.823e-13, p_sidak 2.947e-12
      N-E diff 2.401, t 1.958, df 39, p 0.05743, p_sidak 0.1626
      F-E diff -6.391, t -6.588, df 39, p 7.914e-08, p_sidak 2.374e-07
+3000: N, F, E [22.84 14.12 20.48]; F(1.66, 64.92) = 38.61, p = 1.1e-10
      N-F diff 8.727, t 10.33, df 39, p 1.01e-12, p_sidak 3.03e-12
      N-E diff 2.36, t 1.92, df 39, p 0.06218, p_sidak 0.1752
      F-E diff -6.367, t -6.558, df 39, p 8.711e-08, p_sidak 2.613e-07
+4000: N, F, E [22.87 14.1  20.5 ]; F(1.67, 64.98) = 38.72, p = 1.03e-10
      N-F diff 8.764, t 10.31, df 39, p 1.069e-12, p_sidak 3.206e-12
      N-E diff 2.364, t 1.918, df 39, p 0.06248, p_sidak 0.176
      F-E diff -6.4, t -6.59, df 39, p 7.876e-08, p_sidak 2.363e-07
shuffled control, N, F, E: [31.93 17.02 32.05]

=== [23] markdown 21c2b4f1 
**Result: reproduced.** N 22.90, F 14.07 and E 20.41 cm, with F below both others. The shuffled regressor also errs least in the F-zone (17.02 against 31.93 and 32.05), as it holds the middle distances.
=== [24] markdown fb4c7b32 
### fig3b-n-and-e-zones-equal

> Decoding error did not differ significantly between the N-zone and the E-zone.

[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://raw.githubusercontent.com/knowblesse/Lobster/2b74d2c; curl -sS -m 30 "https://api.github.com/repos/knowblesse/Lobster/git/trees/2b74d2c?recursive=1" | grep -oE '"path": "[^"]*LocationRegress[^"]*"'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; B=https://raw.githubusercontent.com/knowblesse/Lobster/2b74d2c/PythonCode/LocationRegression/LocationRegressor; curl -sS -m 30 $B/LocationRegressor.py | sed -n 1,330p; curl -sS -m 30 $B/LocationRegressor_FI.py | sed -n 60,260p
```

```
Tue Dec 29 15:05:38 UTC 2026
import re
from scipy.io import savemat
from sklearn.model_selection import StratifiedKFold
from tqdm import tqdm
from LocationRegressionHelper import *
import time
from numpy.random import default_rng
import argparse
import platform
import numpy as np
from pathlib import Path

import requests


print("Code is running on : " + ("cuda" if torch.cuda.is_available else "cpu"))
time.sleep(1)

parser = argparse.ArgumentParser(prog='LocationRegressor_PFI')
[... 466 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 4200 $TMPDIR/dr.txt | tail -c 2600; grep -n "criterion\|1500\|control\|shuffl" claims/jeong-2026.yaml | cut -c1-220 | head -80; for i in 0 94; do python3 $TMPDIR/show.py entries/jeong-2026/behaviour_and_events.ipynb $i; done; python3 $TMPDIR/show.py entries/jeong-2026/equalised_data_and_other_decoders.ipynb; python3 $TMPDIR/out.py executed/jeong-2026/equalised_data_and_other_decoders.ipynb
```

```
<persisted-output>
Output too large (35KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1d7052d4-ac7a-4c2a-85da-cd2ce9b77952/tool-results/b1kd38yp5.txt

Preview (first 2KB):
, fig2e-outbound-inbound-equal | tested |
| door-closed-decoding | tested |
| fig3b-error-lowest-in-f-zone, fig3b-n-and-e-zones-equal | tested |
| fig7b-distance-importance-small, fig7c-distance-without-top-units, fig7f-importance-scores-uncorrelated | tested |
| type-no-difference-distance-importance, distance-units-modulated-in-e-zone | tested |
| glm-decoding-error | blocked, the control sessions have no neural data; its Lobsterbot part is shown |
| fig3d-non-navigational-behavior-higher-error, fig3e-excluding-non-navigational-improves | blocked, labels for one session of 21; that session is shown |

The regressor. Network, loss, optimiser, gradient clipping, folds, control and the choice of weights at the
lowest loss on the test fold follow the paper's code (`ann.py` says which file gives what). The code trains for up to
20000 steps on the whole training set, on a GPU. Such a fit takes several minutes on this runner and there are 200
fits per pass, so each fit here takes 4500 steps on random batches of 512 bins with a falling learning rate. `training_schedule_and_unit_checks.ipynb` runs the
code's schedule to its own stopping point on ten sessions and compares the two. There the code's schedule has the lower error by 0.23 cm on average.

Seeds. The main regressor is run in full under the claim's seed. Under the four further seeds one fold of five is
scored in every session (a time limit), so those errors rest on a fifth of the bins.
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def \|fresh\|stamp\|timeout\|--" tools/entry.py | head -150; python3 $TMPDIR/show.py entries/jeong-2026/behaviour_and_events.ipynb 0,1,94; date -u
```

```
25:`run` builds a fresh virtual environment from the lock file and executes each
28:go to --output-dir (default: executed/<name>/, which git ignores). A notebook
29:that takes longer than --max-minutes fails, even if it ran without error.
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
33:so, without executing anything; --fresh executes all the same.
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
180:# --- check --------------------------------------------------------------------
[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py entries/jeong-2026/equalised_data_and_other_decoders.ipynb | head -c 16000; python3 $TMPDIR/out.py executed/jeong-2026/equalised_data_and_other_decoders.ipynb; grep -n "id: \|expected\|criterion" claims/jeong-2026.yaml | sed -n 1,5p; python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/jeong-2026.yaml'))
for c in d['claims']:
    if c['id'] in('fig2d-distance-decoded-above-shuffle','fig7b-distance-importance-small','fig2s1-ann-against-other-decoders'): print(yaml.dump(c,width=200))
E
```

```
=== [0] markdown 51098053 
# Jeong & Choi: distance decoding from equalised data, and with other algorithms
Paper. Jeong JH, Choi JS. Population analyses reveal heterogenous encoding in the medial prefrontal cortex
during naturalistic foraging. *eLife*. [doi:10.7554/elife.93994](https://doi.org/10.7554/elife.93994). The claims
file was written from the version of record (PubMed Central, PMC12768408) and Supplementary file 1.

Dataset. [DRYAD:v9s4mw78c](https://doi.org/10.5061/dryad.v9s4mw78c), version id 418976. The paper cites the
DOI without a version. This is the only version the archive lists as published (its `versionNumber` is 4), so it is
the one pinned. SHA-256 of the files read, from Dryad's file list:

- `BehaviorData.zip` 7b87df5f92304ebc6c453ab2c8f4ee44c0bd511665471cd6e8ed8c3f26a1b81c
- `EventClassificationData_4C.zip` ed1e4551cc96acff35b895da5c608857c36c448e7b997f6f8fb4f7fefd462f2a
- `FineDistanceDataset.zip` be7cf486bda0d3510333d7de4349b932b1514a06b5100370bee4c14878488d48
- `raw.zip` ef5d21db304f17483dce2a4cf2053cd334ea7d5f4ec92ed76645b7afb7f38024
- `README.md` baeb34644d086d2d9318248750068b063940e04d263f5ef1763ddcc5262d5cc2

This notebook tests two claims. `behaviour_and_events.ipynb` has the full data check and the table of all claims, and
`distance_regressor.ipynb` the main regressor.

| Claim | Status |
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jeong-2026; cp -r . $TMPDIR/orig; python3 - <<'E'
s=open('ann.py').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("""# training_schedule_and_unit_checks.ipynb runs the code's schedule (`train_code`) to its own stopping point and compares the two.
""","""# The control takes STEPS_CONTROL steps and keeps its last weights, where the code trains it beside the original, stops both on
# the original's test loss and restores the control from the original's best step (EarlyStopping in LocationRegressor.py).
# training_schedule_and_unit_checks.ipynb and importance_and_control_by_the_codes_schedule.ipynb run the code's schedule
# (`train_code`) to its own stopping point and compare the two.
""")
rep("""def train_code(X, y, watch, rng, epochs=20000, tolerance=1000, lr=0.005):""","""def train_code(X, y, watch, rng, epochs=20000, tolerance=1000, lr=0.005, stop_at=None):""")
rep("""    Returns the network, the step of the best weights and the number of steps taken.\"\"\"""","""    Returns the network, the step of the best weights and the number of steps taken. With `stop_at`, for the control,
    `watch` is not used and the weights are those after that many steps, the original's best.\"\"\"""")
rep("""            lr, cool, bad = lr * 0.1, 100, 0
        test =""","""            lr, cool, bad = lr * 0.1, 100, 0
        if stop_at is not None:
            if s + 1 == stop_at:
                return net, stop_at, stop_at
            continue
        test =""")
rep("""def cross_validate(job: dict)""","""def shuffled_errors(net, X, test, y, repeats, rng):
    \"\"\"Permutation importance: for each unit, |error| (cm) at every test bin with that unit's values shuffled over the whole
    session and the test rows then taken (LocationRegressor.py), averaged over `repeats`. X all bins, y (px) the test bins.\"\"\"
    W, b, Xe = net.W, net.b, X[test]
    a0 = Xe @ W[0] + b[0]
    for u in range(X.shape[1]):
        total = np.zeros(len(test))
        for _ in range(repeats):
            new = X[rng.choice(len(X), len(test), replace=False), u]
            h = np.maximum(a0 + np.outer(new - Xe[:, u], W[0][u]), 0)
            h = np.maximum(h @ W[1] + b[1], 0)
            total += np.abs((np.tanh(h @ W[2] + b[2]) @ W[3] + b[3])[:, 0] - y) * PX2CM
        yield total / repeats


def cross_validate(job: dict)""")
a=s.index("            W, b = net.W, net.b\n            a0 = Xe"); b=s.index("        net.restore(last)\n        out[\"last\"]")
s=s[:a]+"""            z = job["zone"][te]
            for u, e in enumerate(shuffled_errors(net, X, te, ye, rep, rng)):
                err[u] += np.r_[e.sum(), np.bincount(z, e, 3)]
"""+s[b:]
open('ann.py','w').write(s)
E
git diff ann.py | head -90
cat > $TMPDIR/t.py <<'E'
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["OPENBLAS_CORETYPE"]="Haswell"; os.environ["NPY_DISABLE_CPU_FEATURES"]="X86_V4 AVX512_ICL AVX512_SPR"
import sys,time; sys.path.insert(0,'entries/jeong-2026')
import numpy as np, ann, lobster as L
from concurrent.futures import ProcessPoolExecutor
lob,_=L.session_names(); some=lob[::4]; fine=L.load_fine(lob)
def f(n):
    X=np.clip(fine[n]["X"],-5,5).astype(np.float32); y=(fine[n]["dist"]/ann.PX2CM).astype(np.float32); tr,te=ann.make_folds(fine[n]["zone"])[0]
    t=time.time(); net,b,s=ann.train_code(X[tr],y[tr],(X[te],y[te]),np.random.default_rng(1),epochs=400); t1=time.time()-t
    t=time.time(); c=ann.train_code(X[tr],y[tr],None,np.random.default_rng(1),stop_at=300); t2=time.time()-t
    t=time.time(); v=list(ann.shuffled_errors(net,X,te,y[te],50,np.random.default_rng(1))); return n,X.shape,b,s,round(t1/400,4),round(t2/300,4),round(time.time()-t,1)
with ProcessPoolExecutor(4) as ex:
    for r in ex.map(f,some[:4]): print(r)
E
cat ../../executed/jeong-2026/.venv/pyvenv.cfg | head -5; time ../../executed/jeong-2026/.venv/bin/python $TMPDIR/t.py; date -u
```

```
diff --git a/entries/jeong-2026/ann.py b/entries/jeong-2026/ann.py
index bc705f23..bc7d4de4 100644
--- a/entries/jeong-2026/ann.py
+++ b/entries/jeong-2026/ann.py
@@ -83,7 +83,10 @@ class Net:
 # the test fold (`best`). What does not: the code takes up to 20000 steps on the whole training set at a learning rate
 # of 0.005 on a GPU. Here a fit takes STEPS steps on random batches of BATCH bins, the learning rate falling along a
 # cosine from LR. The gradient is clipped in nearly every step, so the length of a step is set by the learning rate.
-# training_schedule_and_unit_checks.ipynb runs the code's schedule (`train_code`) to its own stopping point and compares the two.
+# The control takes STEPS_CONTROL steps and keeps its last weights, where the code trains it beside the original, stops both on
+# the original's test loss and restores the control from the original's best step (EarlyStopping in LocationRegressor.py).
+# training_schedule_and_unit_checks.ipynb and importance_and_control_by_the_codes_schedule.ipynb run the code's schedule
+# (`train_code`) to its own stopping point and compare the two.
 
 STEPS, STEPS_CONTROL, BATCH, LR, FLOOR, EVERY = 4500, 1500, 512, 0.09, 0.02, 200
 POOL = 200_000
@@ -119,11 +122,12 @@ def train(X, y, rng, steps=STEPS, watch=None):
     return net, last
 
 
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n "^def \|^RATE\|Trials\|trials" lobster.py | head -60; sed -n '/def load_behavior/,/^def event_times/p' lobster.py; sed -n '/^def load_fine/,/^def /p' lobster.py; python3 - <<'E'
import json
nb=json.load(open('training_schedule_and_unit_checks.ipynb')); print(nb['metadata'],nb['nbformat'],nb['nbformat_minor'],{k:v for k,v in nb['cells'][5].items() if k!='source'}); raw=open('training_schedule_and_unit_checks.ipynb').read(); print(repr(raw[:80])); print(raw==json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
E
grep -n "schema\|importance\|enum" ../../schemas/attempt*.json | head -20; grep -n "finding" ../../schemas/attempt*.json | head; git -C ../.. log -3 --format=%h -- attempts | head; grep -rln "round: 2\|Round 2" ../../attempts | head -5; date -u
```

```
Tue Dec 29 15:07:47 UTC 2026
43:RATE = 20                 # bins per second
47:def seed(claim: str, extra: int = 0) -> int:
52:def gausswin(n: int = 999, alpha: float = 999 / 200) -> np.ndarray:
60:def _zip(name):
64:def session_names() -> tuple[list[str], list[str]]:
72:def rat(name: str) -> str:
76:def region(name: str) -> str:
80:def load_behavior(name: str) -> dict:
81:    """One session's events. `trials` lists dicts with times in s; `on`, `off` absolute, `ir`, `lick`,
85:    trials = []
89:        trials.append(dict(on=on, off=off, ir=ir, lick=lick, attack=attack))
90:    return dict(name=name, trials=trials, Trials=m["Trials"], IRs=m["IRs"], Licks=m["Licks"], Attacks=m["Attacks"])
93:def event_times(beh: dict) -> pd.DataFrame:
98:    for t in beh["trials"]:
112:def _spikes(name: str) -> list[tuple[str, np.ndarray, int, int]]:
122:def load_spikes(names: list[str], workers: int = 4) -> dict[str, list]:
128:def _fine(name: str) -> dict:
152:def load_fine(names: list[str], workers: int = 4) -> dict[str, dict]:
159:        ir = np.vstack([x["ir"] for x in beh["trials"]])
[... 102 more lines not kept]
```

**Agent**

Next, the new notebook and the code edits that print what the verifier found missing. I'll test each new cell on a subset before the one full run.

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'E'
import json
T=json.load(open('training_schedule_and_unit_checks.ipynb'))
hdr=''.join(T['cells'][0]['source']); setup=''.join(T['cells'][1]['source'])
i=hdr.index('This notebook decides'); 
hdr=hdr[:i].replace("# Jeong & Choi: checks of the training schedule, one session's clock and doubtful units","# Jeong & Choi: unit importance and the shuffled control under the code's own training schedule")+"""This notebook decides no claim. It holds checks an independent verifier asked for in its second round: whether the median importance of
fig7b-distance-importance-small is low because of the entry's shorter training schedule, and whether the shuffled control's shorter training matters.

| Claim | Status |
|---|---|
| fig7b-distance-importance-small | tested in `distance_regressor.ipynb`; importance under the code's schedule is checked here |
| fig2d-distance-decoded-above-shuffle and the other claims that compare with the shuffled regressor | tested in `distance_regressor.ipynb`; the control's training is checked here |
"""
setup=setup.replace('from concurrent.futures import ProcessPoolExecutor','from concurrent.futures import ProcessPoolExecutor, as_completed')
a=setup.index('spikes = L.load_spikes'); b=setup.index('dist = {n')
setup=setup[:a]+setup[b:]
setup=setup.replace('session = np.repeat(np.arange(len(lob)), [len(spikes[n]) for n in lob])\n','')
setup=setup.replace('MAIN = "fig2d-distance-decoded-above-shuffle"','MAIN, F7B = "fig2d-distance-decoded-above-shuffle", "fig7b-distance-importance-small"').replace('import prism\n','import prism\n')
assert 'spikes' not in setup
cells=[('markdown','c0a1e001',[],hdr.rstrip()),('code','c0a1e002',[],setup.rstrip()),
('markdown','c0a1e003',[],'## Data check'),
('code','c0a1e004',['sanity'],'''some = lob[::4]
print("sessions", len(lob), "; units", sum(fine[n]["X"].shape[1] for n in lob), "; 50 ms bins", sum(map(len, dist.values())))
print("sessions trained by the code's schedule:", len(some), "; units in them", sum(fine[n]["X"].shape[1] for n in some))'''),
('markdown','c0a1e005',[],'''## Training

The first fold of every fourth session (ten), with all units, as in `training_schedule_and_unit_checks.ipynb`. The original network is trained by the code's schedule (`ann.train_code`) and by the entry's
(`ann.train`), and each unit's importance is measured in both with 50 repeats.

The control. LocationRegressor.py trains it beside the original on shuffled rows, stops both when the original's test loss stalls, and restores it from the original's best step. The entry trains it for 1500 steps
on batches and keeps the last weights. Here it is trained by the code's rule in every second of the ten sessions (five, for the time limit), and by the entry's batches for 1500 steps and for the original's 4500 in all 40.'''),
('code','c0a1e006',[],'''def data(n):
    X, y = np.clip(fine[n]["X"], -5, 5).astype(np.float32), (dist[n] / ann.PX2CM).astype(np.float32)
    return X, y, *ann.make_folds(zone[n])[0]

def cm(net, X, y):
    return float(np.abs(net.predict(X) - y).mean() * ann.PX2CM)

def original(args):
    n, schedule = args
    X, y, train, test = data(n)
    rng, watch = np.random.default_rng(L.seed(MAIN)), (X[test], y[test])
    if schedule == "code":
        net, best, steps = ann.train_code(X[train], y[train], watch, rng)
    else:
        net, best, steps = ann.train(X[train], y[train], rng, watch=watch)[0], 0, ann.STEPS
    e = cm(net, *watch)
    fi = [v.mean() - e for v in ann.shuffled_errors(net, X, test, y[test], REPEATS, np.random.default_rng(L.seed(F7B)))]
    return dict(session=n, schedule=schedule, error=e, best=best, steps=steps, importance=np.array(fi))

def control(args):
    n, schedule, steps = args
    X, y, train, test = data(n)
    rng = np.random.default_rng(L.seed(MAIN, 1))
    S = X[train][rng.permutation(len(train))]
    net = ann.train_code(S, y[train], None, rng, stop_at=steps)[0] if schedule == "code" else ann.train(S, y[train], rng, steps)[0]
    return dict(session=n, control=f"{schedule}, {'best step of the original' if schedule == 'code' else steps}", error=cm(net, X[test], y[test]))

REPEATS, t0 = 50, time.time()
fits, controls = [], []
with ProcessPoolExecutor(4) as ex:
    first = [ex.submit(original, (n, "code")) for n in some]
    later = []
    for f in as_completed(first):
        r = f.result()
        fits.append(r)
        if r["session"] in some[::2]:
            later.append(ex.submit(control, (r["session"], "code", r["best"])))
    fits += list(ex.map(original, [(n, "batches") for n in some]))
    controls = [f.result() for f in later] + list(ex.map(control, [(n, "batches", s) for s in (ann.STEPS_CONTROL, ann.STEPS) for n in lob]))
print(f"{time.time() - t0:.0f} s")
fit = {(r["session"], r["schedule"]): r for r in fits}'''),
('markdown','c0a1e007',[],'## Unit importance'),
('code','c0a1e008',[],'''table = pd.DataFrame([dict(session=n, units=len(fit[n, "code"]["importance"]), best=fit[n, "code"]["best"], steps=fit[n, "code"]["steps"],
                           **{f"error {s}": fit[n, s]["error"] for s in ("code", "batches")}, **{f"median importance {s}": np.median(fit[n, s]["importance"]) for s in ("code", "batches")}) for n in some])
print("one fold, all units; errors and importances in cm:")
print(table.round(3).to_string(index=False))
d = (table["error batches"] - table["error code"]).to_numpy()
half = stats.t.ppf(0.975, len(d) - 1) * d.std(ddof=1) / np.sqrt(len(d))
print(f"error, batches minus code: {d.mean():.3f} cm (95% interval {d.mean() - half:.3f} to {d.mean() + half:.3f}), t-test p {stats.ttest_1samp(d, 0).pvalue:.2g}")

I = {s: [fit[n, s]["importance"] for n in some] for s in ("code", "batches")}
both = {s: np.concatenate(v) for s, v in I.items()}
print(f"\\n{len(both['code'])} units of the ten sessions:")
for s, v in both.items():
    print(f"  {s}: median {np.median(v):.3f}, 95th percentile {np.percentile(v, 95):.3f} cm")
print(f"  rank correlation between the two {stats.spearmanr(both['code'], both['batches'])[0]:.3f}; median over units of code over batches {np.median(both['code'] / both['batches']):.3f}; higher under the code's in {(both['code'] > both['batches']).sum()} units")

# How much the statistic moves from one schedule to the other, resampling sessions, and what that makes of the main run's values over all 632 units
rng = np.random.default_rng(L.seed(F7B, 1))
draws = [rng.integers(0, len(some), len(some)) for _ in range(5000)]
main = {"median": (50, 0.657, 0.803), "95th percentile": (95, 1.7982, 2.1978)}
whole = np.concatenate([r["importance"][:, 0] for r in ann.run_all([dict(X=fine[n]["X"], dist=dist[n], strata=zone[n], zone=zone[n], seed=L.seed(MAIN) + i, repeats=REPEATS) for i, n in enumerate(lob)])])
print(f"\\nthe main run of distance_regressor.ipynb, made again (five folds, {len(whole)} units):")
for name, (q, low, high) in main.items():
    ratio = np.percentile(both["code"], q) / np.percentile(both["batches"], q)
    b = [np.percentile(np.concatenate([I["code"][k] for k in x]), q) / np.percentile(np.concatenate([I["batches"][k] for k in x]), q) for x in draws]
    lo, hi = np.percentile(b, [2.5, 97.5])
    m = np.percentile(whole, q)
    print(f"  {name} {m:.3f} cm; code over batches {ratio:.3f} (95% interval {lo:.3f} to {hi:.3f}); scaled by it {m * ratio:.3f} ({m * lo:.3f} to {m * hi:.3f}); the claim allows {low:.3f} to {high:.3f}")'''),
('markdown','c0a1e009',[],'TODO1'),
('markdown','c0a1e010',[],'## The shuffled control'),
('code','c0a1e011',[],'''C = pd.DataFrame(controls).pivot(index="session", columns="control", values="error").loc[lob]
short, long, coded = f"batches, {ann.STEPS_CONTROL}", f"batches, {ann.STEPS}", "code, best step of the original"
guess = pd.Series({n: float(np.abs(dist[n][ann.make_folds(zone[n])[0][1]] - np.median(dist[n])).mean()) for n in lob})
print("error of the control on the first fold (cm):")
five = C.dropna()
print(five.assign(original=[fit[n, "code"]["error"] for n in five.index]).round(2).to_string())
print(f"\\nfive sessions: code's rule {five[coded].mean():.2f}, 1500 steps {five[short].mean():.2f}, 4500 steps {five[long].mean():.2f}, the original by the code's schedule {np.mean([fit[n, 'code']['error'] for n in five.index]):.2f}, guessing the median {guess[five.index].mean():.2f} cm")
print("  1500 steps minus the code's rule:", prism.show(prism.paired(five[short], five[coded])))
print("  original minus control, both by the code:", prism.show(prism.paired(np.array([fit[n, "code"]["error"] for n in five.index]), five[coded])))
print(f"all 40 sessions: 1500 steps {C[short].mean():.2f}, 4500 steps {C[long].mean():.2f}, guessing the median {guess.mean():.2f} cm")
print("  1500 minus 4500 steps:", prism.show(prism.paired(C[short], C[long])))
print(f"\\nnotebook {(time.time() - started) / 60:.0f} min")'''),
('markdown','c0a1e012',[],'TODO2'),('markdown','c0a1e013',[],'TODO3')]
nb=dict(cells=[],metadata=T['metadata'],nbformat=4,nbformat_minor=5)
for t,i,tags,src in cells:
    c=dict(cell_type=t,id=i,metadata={'tags':tags} if tags else {},source=src.splitlines(True))
    if t=='code': c=dict(cell_type=t,execution_count=None,id=i,metadata=c['metadata'],outputs=[],source=c['source'])
    nb['cells'].append(c)
json.dump(nb,open('importance_and_control_by_the_codes_schedule.ipynb','w'),indent=1,ensure_ascii=False); open('importance_and_control_by_the_codes_schedule.ipynb','a').write('\n')

# edits of code cells elsewhere
def edit(path,pairs):
    nb=json.load(open(path))
    for i,a,b in pairs:
        s=''.join(nb['cells'][i]['source']); assert s.count(a)==1,(path,i,a,s.count(a)); nb['cells'][i]['source']=s.replace(a,b).splitlines(True)
    open(path,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
edit('training_schedule_and_unit_checks.ipynb',[
 (5,'''todo = [(n, "without top 20%") for n in some] + [(n, "all") for n in (some[3], some[6])]''','''todo = [(n, "without top 20%") for n in some]'''),
 (6,'''{d.mean():.2f} cm (95% interval {d.mean() - half:.2f} to {d.mean() + half:.2f})''','''{d.mean():.3f} cm (95% interval {d.mean() - half:.3f} to {d.mean() + half:.3f})'''),
])
edit('distance_regressor.ipynb',[
 (4,'''print(r[r[0.0] <= far].round(3).to_string())''','''print(r[r[0.0] <= far].round(3).to_string())
for near in (2.0, 10.0):
    beats = r[0.0] > r[[-near, near]].max(axis=1)
    print(f"Sessions where zero shift beats both shifts of {near:.0f} s:", int(beats.sum()), "of", len(r), "; not in", list(r.index[~beats]))
beats = r[0.0] > r.drop(columns=0.0).max(axis=1)
print("Sessions where zero shift beats every other shift tried:", int(beats.sum()), "of", len(r))'''),
 (46,'''print("label files in FineDistanceDataset.zip:", files, "; sessions:", len(L.session_names()[0]))''','''print("label files in FineDistanceDataset.zip:", files, "; sessions:", len(L.session_names()[0]))
for n in (f.split("/")[0] for f in files):
    flag = fine[n]["nnb"][np.round(fine[n]["frame"]).astype(int)].astype(bool)
    print(n, "50 ms bins marked:", int((flag & (zone[n] == 0)).sum()), "inside the N-zone and", int((flag & (zone[n] != 0)).sum()), "outside it")'''),
])
edit('behaviour_and_events.ipynb',[
 (17,'''kept = {round(t["on"], 3) for t in behav[n0]["trials"]}''','''def rows_left_out(n):
    kept = {round(t["on"], 3) for t in behav[n]["trials"]}
    return [i for i, r in enumerate(behav[n]["Trials"]) if round(r[0], 3) not in kept]
def happens(n, i, what):                                    # an event of this kind starts between gate opening and closing
    a, b = behav[n]["Trials"][i][:2]
    x = np.asarray(behav[n][what], float).reshape(-1, 2)[:, 0]
    return bool(((x >= a) & (x <= b)).any())
for label, rows in (("left out", [(n, i) for n, *_ in short for i in rows_left_out(n)]), ("kept", [(n, i) for n in lob + control for i in set(range(len(behav[n]["Trials"]))) - set(rows_left_out(n))])):
    has = np.array([[happens(n, i, w) for w in ("IRs", "Licks", "Attacks")] for n, i in rows])
    print(f"trials {label}: {len(rows)}; without a beam break {(~has[:, 0]).sum()}, without a lick {(~has[:, 1]).sum()}, without an attack {(~has[:, 2]).sum()}, without at least one of beam break and lick {(~has[:, :2].all(1)).sum()}, without any of the three {(~has.any(1)).sum()}")'''),
 (17,'''[i + 1 for i, r in enumerate(behav[n0]["Trials"]) if round(r[0], 3) not in kept])''','''[i + 1 for i in rows_left_out(n0)])'''),
])
E
python3 $TMPDIR/build.py && git diff --stat
# quick tests
cat > $TMPDIR/q.py <<'E'
import json,sys,re,os
os.chdir('entries/jeong-2026'); sys.path.insert(0,'.')
import matplotlib; matplotlib.use('Agg')
path,idx,subs=sys.argv[1],sys.argv[2],sys.argv[3:]
nb=json.load(open(path)); g={'__name__':'__main__'}
for i in map(int,idx.split(',')):
    s=''.join(nb['cells'][i]['source'])
    for x in subs:
        a,b=x.split('=>'); s=s.replace(a,b)
    exec(compile(s,f'cell{i}','exec'),g)
E
P=../../executed/jeong-2026/.venv/bin/python
($P $TMPDIR/q.py behaviour_and_events.ipynb 1,17 > $TMPDIR/o1 2>&1; $P $TMPDIR/q.py distance_regressor.ipynb 1,4,46 > $TMPDIR/o2 2>&1) &
time $P $TMPDIR/q.py importance_and_control_by_the_codes_schedule.ipynb 1,3,5,7,10 'net, best, steps = ann.train_code(X[train], y[train], watch, rng)=>net, best, steps = ann.train_code(X[train], y[train], watch, rng, epochs=60)' 'REPEATS, t0 = 50=>REPEATS, t0 = 1' 'ann.train(X[train], y[train], rng, watch=watch)=>ann.train(X[train], y[train], rng, 400, watch=watch)' 'ann.train(S, y[train], rng, steps)=>ann.train(S, y[train], rng, 100)' 'strata=zone[n], zone=zone[n], seed=L.seed(MAIN) + i, repeats=REPEATS=>strata=zone[n], zone=zone[n], seed=1, repeats=1, n_folds=1, control=False'; wait; cat $TMPDIR/o1 $TMPDIR/o2; date -u
```

```
entries/jeong-2026/ann.py                          | 41 +++++++++++++++-------
 entries/jeong-2026/behaviour_and_events.ipynb      | 13 +++++--
 entries/jeong-2026/distance_regressor.ipynb        | 12 +++++--
 .../training_schedule_and_unit_checks.ipynb        |  4 +--
 4 files changed, 51 insertions(+), 19 deletions(-)
sessions 40 ; units 632 ; 50 ms bins 1415260
sessions trained by the code's schedule: 10 ; units in them 142
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/queues.py", line 262, in _feed
    obj = _ForkingPickler.dumps(obj)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/reduction.py", line 51, in dumps
    cls(buf, protocol).dump(obj)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^
_pickle.PicklingError: Can't pickle <function original at 0x7fb8d9b49620>: attribute lookup original on __main__ failed
"""

The above exception was the direct cause of the following exception:

[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/pp.py <<'E'
import sys; sys.path.insert(0,'entries/jeong-2026')
import numpy as np, lobster as L
lob,c=L.session_names()
def st(b,k,a,e):
    x=np.asarray(b[k],float).reshape(-1,2); m=(x[:,0]>=a)&(x[:,0]<=e); return x[m]
from collections import Counter
C=Counter()
for n in lob+c:
    b=L.load_behavior(n); kept={round(t["on"],3) for t in b["trials"]}
    for i,r in enumerate(b["Trials"]):
        a,e=r[:2]; ir,li,at=(st(b,k,a,e) for k in("IRs","Licks","Attacks")); out=round(a,3) not in kept
        s=(out,n in c,len(ir)>0,len(li)>0,len(at)>0); C[s]+=1
        if out and len(ir) and len(li): print(n,i+1,'of',len(b["Trials"]),f'dur {e-a:.1f} ir {len(ir)} lick {len(li)} atk {len(at)} | first ir {ir[0]-a} last ir {ir[-1]-a} first lick {li[0]-a} last lick {li[-1]-a} atk {[list((x-a).round(2)) for x in at]}')
for k,v in sorted(C.items()): print(k,v)
E
P=executed/jeong-2026/.venv/bin/python
($P $TMPDIR/pp.py > $TMPDIR/o3 2>&1) &
cd $TMPDIR; curl -sS -m 30 "https://api.github.com/repos/knowblesse/Lobster/git/trees/2b74d2c?recursive=1" | grep -oE '"path": "[^"]*(Parse|parse|Behavior)[^"]*\.(m|py)"'
python3 - <<'E'
import json,os
nb=json.load(open('entries/jeong-2026/importance_and_control_by_the_codes_schedule.ipynb'))
s="import sys; sys.path.insert(0,'entries/jeong-2026')\n"+'\n'.join(''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code')
for a,b in [('watch, rng)\n    else','watch, rng, epochs=60)\n    else'),('REPEATS, t0 = 50','REPEATS, t0 = 1'),('ann.train(X[train], y[train], rng, watch','ann.train(X[train], y[train], rng, 400, watch'),('ann.train(S, y[train], rng, steps)','ann.train(S, y[train], rng, 100)'),('repeats=REPEATS)','repeats=1, n_folds=1, control=False)')]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(os.environ['TMPDIR']+'/nbq.py','w').write(s)
E
time $P nbq.py; wait; cat o3; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sS -m 30 https://raw.githubusercontent.com/knowblesse/Lobster/2b74d2c/MatlabCode/Behavior/BehavDataParser.m; curl -sS -m 30 https://raw.githubusercontent.com/knowblesse/Lobster/2b74d2c/MatlabCode/Behavior/BehaviorScripts.m | head -40; curl -sS -m 30 "https://api.github.com/repos/knowblesse/Lobster/git/trees/2b74d2c?recursive=1" | grep -oE '"path": "[^"]*(BehaviorData|ValidTrial|DataValid|Clear)[^"]*"'; grep -n -i "ParsedData\|behavior" -r papers/datasets/jeong-2026.yaml | head -3; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/prof.py <<'E'
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["OPENBLAS_CORETYPE"]="Haswell"; os.environ["NPY_DISABLE_CPU_FEATURES"]="X86_V4 AVX512_ICL AVX512_SPR"
import sys,time; sys.path.insert(0,'entries/jeong-2026')
import numpy as np, ann
from concurrent.futures import ProcessPoolExecutor
def grad_fast(net,X,y,m1,m2,buf):
    W,b=net.W,net.b; n=len(X)
    a1,h1,a2,h2,h3,out,d4,d3,d2,d1=[k[:n] for k in buf]
    np.matmul(X,W[0],out=a1); a1+=b[0]; np.maximum(a1,0,out=h1); h1*=m1
    np.matmul(h1,W[1],out=a2); a2+=b[1]; np.maximum(a2,0,out=h2); h2*=m2
    np.matmul(h2,W[2],out=h3); h3+=b[2]; np.tanh(h3,out=h3)
    np.matmul(h3,W[3],out=out); out+=b[3]
    np.subtract(out,y,out=d4); loss=float((d4**2).sum()); d4*=2
    np.matmul(d4,W[3].T,out=d3); t=h3*h3; np.subtract(1,t,out=t); d3*=t
    np.matmul(d3,W[2].T,out=d2); d2*=m2; d2*=(a2>0)
    np.matmul(d2,W[1].T,out=d1); d1*=m1; d1*=(a1>0)
    return loss,[X.T@d1,h1.T@d2,h2.T@d3,h3.T@d4,d1.sum(0),d2.sum(0),d3.sum(0),d4.sum(0)]
def work(i):
    rng=np.random.default_rng(i); X=rng.normal(size=(28480,17)).astype(np.float32); y=rng.normal(size=(28480,1)).astype(np.float32)*100; m1,m2=ann._masks(); net=ann.Net(17,rng); n=len(X); r=[]
    t=time.time(); [net.step_whole(X,y,m1[:n],m2[:n],.005) for _ in range(60)]; r.append((time.time()-t)/60)
    buf=[np.empty((1024,k),np.float32) for k in (100,100,50,50,50,1,1,50,50,100)]
    def run(net,chunk=1024):
        l,g=0.0,None
        for i in range(0,n,chunk):
            j=slice(i,i+chunk); a,k=grad_fast(net,X[j],y[j],m1[j],m2[j],buf); l+=a
            if g is None: g=k
            else:
                for p,q in zip(g,k): p+=q
        net.update([p/np.float32(n) for p in g],.005); return l
    t=time.time(); [run(net) for _ in range(60)]; r.append((time.time()-t)/60)
    a=ann.Net(17,np.random.default_rng(5)); b=ann.Net(17,np.random.default_rng(5))
    for _ in range(30): a.step_whole(X,y,m1[:n],m2[:n],.005); run(b)
    r.append(all((p==q).all() for p,q in zip(a.copy(),b.copy())))
    t=time.time(); [net.predict(X[k:k+1024]) for _ in range(60) for k in range(0,7120,1024)]; r.append((time.time()-t)/60)
    A=X[:1024]; W=net.W; t=time.time()
    for _ in range(300):
        h=A@W[0]; q=h@W[1]; z=q@W[2]; z@W[3]; z@W[2].T; q@W[1].T; A.T@h; h.T@q; q.T@z
    r.append((time.time()-t)/300*28)
    return np.round(r,4).tolist()
if __name__=='__main__':
    print('one',work(0))
    with ProcessPoolExecutor(4) as ex: print(*ex.map(work,range(4)),sep='\n')
E
time executed/jeong-2026/.venv/bin/python $TMPDIR/prof.py; lscpu | grep -E "Model name|Thread|Core"; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/prof.py", line 41, in <module>
    print('one',work(0))
                ~~~~^^^
  File "/tmp/claude-1001/prof.py", line 30, in work
    t=time.time(); [run(net) for _ in range(60)]; r.append((time.time()-t)/60)
                    ~~~^^^^^
  File "/tmp/claude-1001/prof.py", line 25, in run
    j=slice(i,i+chunk); a,k=grad_fast(net,X[j],y[j],m1[j],m2[j],buf); l+=a
                            ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/prof.py", line 9, in grad_fast
    np.matmul(X,W[0],out=a1); a1+=b[0]; np.maximum(a1,0,out=h1); h1*=m1
                                                                 ^^^^^^
ValueError: operands could not be broadcast together with shapes (832,100) (1024,100) (832,100) 

real	0m3.039s
user	0m2.968s
sys	0m0.071s
Model name:                              INTEL(R) XEON(R) PLATINUM 8573C
Thread(s) per core:                      2
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/a,k=grad_fast(net,X\[j\],y\[j\],m1\[j\],m2\[j\],buf)/a,k=grad_fast(net,X[j],y[j],m1[:n][j],m2[:n][j],buf)/' $TMPDIR/prof.py; time executed/jeong-2026/.venv/bin/python $TMPDIR/prof.py; date -u
```

```
one [0.0442, 0.0423, 1.0, 0.0038, 0.0236]
[0.0731, 0.0696, 1.0, 0.0066, 0.0402]
[0.0751, 0.0702, 1.0, 0.0065, 0.0418]
[0.0751, 0.0697, 1.0, 0.0064, 0.0433]
[0.0736, 0.0693, 1.0, 0.0066, 0.0399]

real	0m22.513s
user	1m3.463s
sys	0m0.162s
Tue Dec 29 15:12:25 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/bench.py <<'E'
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["OPENBLAS_CORETYPE"]="Haswell"; os.environ["NPY_DISABLE_CPU_FEATURES"]="X86_V4 AVX512_ICL AVX512_SPR"
import sys,time; sys.path.insert(0,'entries/jeong-2026')
import numpy as np, ann, lobster as L
if __name__=='__main__':
    lob,_=L.session_names(); f=L.load_fine(lob); t=time.time()
    r=ann.run_all([dict(X=f[n]["X"],dist=f[n]["dist"],strata=f[n]["zone"],zone=f[n]["zone"],seed=L.seed("fig2d-distance-decoded-above-shuffle",1000)+i,repeats=10,n_folds=1) for i,n in enumerate(lob)])
    v=np.vstack([x["importance"] for x in r])[:,0]
    print(f'{time.time()-t:.0f} s (76 before); median {np.median(v):.3f} (0.628), p95 {np.percentile(v,95):.3f} (1.930), error {np.mean([ann.mae(x,f[n]["dist"]) for x,n in zip(r,lob)]):.2f} (16.84)')
E
executed/jeong-2026/.venv/bin/python $TMPDIR/bench.py; date -u
```

```
103 s (76 before); median 0.628 (0.628), p95 1.930 (1.930), error 16.84 (16.84)
Tue Dec 29 15:14:56 UTC 2026
```

**Agent**

The refactored helper reproduces the earlier numbers exactly, but this machine took 103 s against 76. Before accepting that, I'm checking that nothing else is using the CPUs.

**Agent calls Bash**

```bash
uptime; ps aux --sort=-%cpu | head -8; vmstat 1 3; sed -n 596,688p tools/entry.py
```

```
15:15:14 up 29 min,  0 users,  load average: 3.41, 2.65, 1.46
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
runner         2 40.0  0.0  10624  6304 ?        S    15:15   0:00 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/snapshot-bash-bpssiwvknoxc.sh 2>/dev/null || true && export TMPDIR=/tmp/claude-1001 && \builtin shopt -u extglob failglob 2>/dev/null || true && { \builtin unalias -- 'which'; \builtin unset -f -- 'which'; } >/dev/null 2>&1 || true && { \builtin unalias -- 'unsetenv'; \builtin unset -f -- 'unsetenv'; } >/dev/null 2>&1 || true && { 'eval' 'case ":${LD_LIBRARY_PATH:-/}:" in *[:\;[:cntrl:]][!/]*) __cc_lib_rest="${LD_LIBRARY_PATH}:"; __cc_lib_kept=; __cc_lib_drop=; while :; do case "$__cc_lib_rest" in '"'"''"'"') break;; esac; __cc_lib_size=${#__cc_lib_rest}; __cc_lib_entry="${__cc_lib_rest%%[:;[:cntrl:]]*}"; __cc_lib_rest="${__cc_lib_rest#"$__cc_lib_entry"?}"; case $((${#__cc_lib_rest} < __cc_lib_size)) in 0*) __cc_lib_drop=1; break;; esac; case "$__cc_lib_entry" in /*|'"'"'$ORIGIN'"'"'|'"'"'$ORIGIN/'"'"'*|'"'"'${ORIGIN}'"'"'|'"'"'${ORIGIN}/'"'"'*) __cc_lib_kept="${__cc_lib_kept:+${__cc_lib_kept}:}$__cc_lib_entry";; *) __cc_lib_drop=1;; esac; done; case "$__cc_lib_drop" in '"'"''"'"') ;; *) ( LD_LIBRARY_PATH= ) 2>/dev/null && LD_LIBRARY_PATH="${__cc_lib_kept:-/dev/null/none}";; esac; unset -v __cc_lib_rest __cc_lib_kept __cc_lib_entry __cc_lib_size __cc_lib_drop;; esac' 2>/dev/null || :; } && { { \builtin test -x /home/runner/.claude/rm-guard/b1cbc5f347543a03701354923cd95344/rm && PATH="/bin:${PATH-}" /home/runner/.claude/rm-guard/b1cbc5f347543a03701354923cd95344/rm -f >/dev/null && \builtin test -x /bin/sh && \builtin export PATH=/home/runner/.claude/rm-guard/b1cbc5f347543a03701354923cd95344"${PATH:+:$PATH}" && \builtin shopt -s checkhash; } 2>/dev/null || :; } && eval 'uptime; ps aux --sort=-%cpu | head -8; vmstat 1 3; sed -n 596,688p tools/entry.py' < /dev/null && pwd -P >| /tmp/claude-1
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
ls .github/workflows; grep -n "executed\|entry.py\|timeout\|clean-run\|revise" .github/workflows/attempt.yml | cut -c1-260 | head -90; git check-ignore executed
```

**Agent calls Bash**

```bash
sed -n 40,60p docs/protocol.md; grep -n "entry.py\|executed" docs/*.md docs/agents/*.md | grep -v "^docs/protocol" | cut -c1-240 | head -50; date -u
```

```
attempt.yml
check.yml
colab.yml
intake.yml
manifest.yml
notify.yml
papers.yml
preview.yml
run-requests.yml
site.yml
targets.yml
28:        options: [author, author-answers, verifier-1, author-revise-1, verifier-2, author-revise-2, verifier-3, author-revise-3, reconcile, recorder]
executed
```

```
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jeong-2026; cat > $TMPDIR/build2.py <<'E'
import re,os
p=os.environ['TMPDIR']+'/build.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep('fits += list(ex.map(original, [(n, "batches") for n in some]))','fits += list(ex.map(original, [(n, "batches") for n in lob]))')
rep('''whole = np.concatenate([r["importance"][:, 0] for r in ann.run_all([dict(X=fine[n]["X"], dist=dist[n], strata=zone[n], zone=zone[n], seed=L.seed(MAIN) + i, repeats=REPEATS) for i, n in enumerate(lob)])])
print(f"\\\\nthe main run of distance_regressor.ipynb, made again (five folds, {len(whole)} units):")''','''whole = np.concatenate([fit[n, "batches"]["importance"] for n in lob])
print(f"\\\\nthe entry's schedule on this fold of all {len(lob)} sessions, {len(whole)} units:")''')
rep("and each unit's importance is measured in both with 50 repeats.","and each unit's importance is measured in both with 50 repeats. The entry's schedule is also run on that fold of all 40 sessions, so that the ratio between the schedules can be carried to all 632 units.")
rep("# How much the statistic moves from one schedule to the other, resampling sessions, and what that makes of the main run's values over all 632 units","# How much each statistic moves from one schedule to the other, resampling sessions, and what that makes of the value over all 632 units")
# the ParsedData cell
a=s.index("def happens(n, i, what):"); b=s.index("'''),\n (17,'''[i + 1 for i, r")
s=s[:a]+'''def why(n, i):                                               # the rule of BehavDataParser.m, in its order
    a, b = behav[n]["Trials"][i][:2]
    ir, lick, attack = (x[((x >= a) & (x < b)).all(1)] for x in (np.asarray(behav[n][k], float).reshape(-1, 2) for k in ("IRs", "Licks", "Attacks")))
    if len(lick) and not ((ir[:, 0] < lick[0, 0]) & (lick[0, 0] < ir[:, 1])).any():
        return "first lick outside every beam break" if len(ir) else "no beam break"
    return "no beam break" if not len(ir) else "no lick" if not len(lick) else "no attack" if n in lob and not len(attack) else "none"
out = {(n, i) for n, *_ in short for i in rows_left_out(n)}
every = [(n, i) for n in lob + control for i in range(len(behav[n]["Trials"]))]
for label, rows in (("left out", [t for t in every if t in out]), ("kept", [t for t in every if t not in out])):
    print(f"trials {label}: {len(rows)}; reason to leave out by the rule of BehavDataParser.m:", pd.Series([why(*t) for t in rows]).value_counts().to_dict())'''+s[b:]
open(p,'w').write(s)
E
python3 $TMPDIR/build2.py && git checkout behaviour_and_events.ipynb distance_regressor.ipynb training_schedule_and_unit_checks.ipynb && python3 $TMPDIR/build.py
P=../../executed/jeong-2026/.venv/bin/python
$P $TMPDIR/q.py behaviour_and_events.ipynb 1,17
cat > $TMPDIR/part.sh <<'E'
#!/bin/bash
# run one notebook of the entry with the registry's own tool: a copy of the entry that lists only that notebook
set -e; R= nb=$1; D=$TMPDIR/part_$nb/jeong-2026
rm -rf $TMPDIR/part_$nb; mkdir -p $TMPDIR/part_$nb; cp -r $R/entries/jeong-2026 $D; rm -rf $D/__pycache__
python3 - $D/entry.yaml $nb.ipynb <<'P'
import sys,yaml
p,n=sys.argv[1:]; d=yaml.safe_load(open(p)); d['notebooks']=[x for x in d['notebooks'] if x['path']==n] or [dict(path=n,title=n,runtime_minutes=40)]
yaml.safe_dump(d,open(p,'w'),sort_keys=False)
P
cd $R; date -u; python tools/entry.py run $D --output-dir $TMPDIR/out_$nb --max-minutes 80; date -u
E
chmod +x $TMPDIR/part.sh; $TMPDIR/part.sh behaviour_and_events; date -u
```

```
Updated 3 paths from the index
loaded 40 Lobsterbot and 9 control sessions in 8 s
sessions where ParsedData has fewer rows than Trials: 31 of 49; trials left out 58
trials left out: 58; reason to leave out by the rule of BehavDataParser.m: {'no beam break': 39, 'first lick outside every beam break': 13, 'no lick': 4, 'no attack': 2}
trials kept: 2828; reason to leave out by the rule of BehavDataParser.m: {'none': 2828}
for example #21JAN5-210803-182450_IL : rows of Trials without a row in ParsedData: [18, 19, 30, 31, 70]
Tue Dec 29 15:16:09 UTC 2026
Installed kernelspec registry-jeong-2026 in /tmp/claude-1001/out_behaviour_and_events/.venv/share/jupyter/kernels/registry-jeong-2026
pass  behaviour_and_events.ipynb  (187 s)
Tue Dec 29 15:19:22 UTC 2026
Tue Dec 29 15:19:22 UTC 2026
```

**Agent**

The code's own rule explains all 58 trials left out and none of the 2828 kept. Now the new analysis, which should take roughly 50 minutes at this machine's speed.

**Agent calls Bash**

```bash
$TMPDIR/part.sh importance_and_control_by_the_codes_schedule; python3 $TMPDIR/out.py $TMPDIR/out_importance_and_control_by_the_codes_schedule/importance_and_control_by_the_codes_schedule.ipynb
```

```
Tue Dec 29 15:19:28 UTC 2026
Installed kernelspec registry-jeong-2026 in /tmp/claude-1001/out_importance_and_control_by_the_codes_schedule/.venv/share/jupyter/kernels/registry-jeong-2026
pass  importance_and_control_by_the_codes_schedule.ipynb  (2763 s)
Tue Dec 29 16:05:36 UTC 2026
=== [1] c0a1e002 15:19:35

=== [3] c0a1e004 15:19:40
sessions 40 ; units 632 ; 50 ms bins 1415260
sessions trained by the code's schedule: 10 ; units in them 142

=== [5] c0a1e006 15:19:40
2754 s

=== [7] c0a1e008 16:05:34
one fold, all units; errors and importances in cm:
                 session  units  best  steps  error code  error batches  median importance code  median importance batches
#20JUN1-200814-120239_PL     10  5689   6690      16.916         16.451                   0.224                      0.406
#20JUN1-200902-112156_PL     17  7685   8686      14.018         14.179                   0.724                      0.742
#20JUN1-200923-142219_PL     22  8671   9672       8.195          8.438                   0.444                      0.434
#21AUG3-211027-181235_PL     10 11711  12712      22.451         22.871                   0.454                      0.213
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/prose.py <<'E'
import json
def edit(path,pairs):
    nb=json.load(open(path))
    for i,a,b in pairs:
        s=''.join(nb['cells'][i]['source'])
        if a is None: s=b
        else:
            assert s.count(a)==1,(path,i,a,s.count(a)); s=s.replace(a,b)
        nb['cells'][i]['source']=s.splitlines(True)
    open(path,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
N='importance_and_control_by_the_codes_schedule.ipynb'
edit(N,[
(8,None,'''Under the code's schedule the importance is higher in 99 of the 142 units and the median rises from 0.597 to 0.691 cm, while the 95th percentile falls from 2.261 to 2.143 cm. Carried to all 632 units, the median would be about 0.72 cm (95% interval 0.61 to
0.81), on either side of the lower limit of 0.657, and the 95th percentile about 1.77 cm (1.72 to 2.09), on either side of its lower limit of 1.798. The low median of fig7b-distance-importance-small may therefore come from the entry's schedule, and that miss is not settled. By these
estimates the median would match and the 95th percentile would just miss, which is a partial match too, so nothing here speaks for another outcome.

With all units the code's schedule gives an error lower by 0.16 cm on average, not significantly (95% interval -0.07 to 0.39, p = 0.16).'''),
(11,None,'''The control's shorter training makes no difference that can be seen. Trained for 1500 or 4500 steps its mean error is 22.60 cm over 40 sessions (p = 0.85), and in five sessions the code's rule gives 23.24 cm against 23.16. By the code's own schedule for both networks the original
(15.53 cm) is below the control (23.24 cm) in those five sessions, p = 0.022.'''),
(12,None,'''## Summary

| Check | Result |
|---|---|
| Unit importance under the code's schedule, ten sessions | The median would be about 0.72 cm in place of 0.63, so the miss of fig7b-distance-importance-small is not settled. The 95th percentile would be near its lower limit |
| The shuffled control, trained for 1500 steps | The same error as with 4500 steps, or with the code's rule |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method. The table of all claims is in `behaviour_and_events.ipynb`.'''),
])
T='training_schedule_and_unit_checks.ipynb'
edit(T,[
(0,"It holds checks an independent verifier asked for on claims","It holds checks an independent verifier asked for in its first round on claims"),
(4,"""Both are run here on the first fold: without the top 20% of units in every fourth session (ten), where the tolerance of fig7c-distance-without-top-units is close, and
with all units in two of them.""","""Both are run here on the first fold, without the top 20% of units, in every fourth session (ten), as the tolerance of fig7c-distance-without-top-units is close. `importance_and_control_by_the_codes_schedule.ipynb` does the
same with all units."""),
(7,None,"""The code's schedule stops after 6046 to 10951 steps here. Without the top 20% it gives an error lower than the entry's by 0.23 cm on average over ten sessions. The difference is not significant (95% interval -0.01 to 0.46, p = 0.054). Against differences of several centimetres between
conditions this changes nothing, but fig7c-distance-without-top-units misses its tolerance by less: with the code's schedule the mean over sessions would be about 18.95 cm (18.72 to 19.18), on either side of the limit of 19.085. That claim's miss is not settled by this data."""),
(12,"The optimum at 6 s comes from pooling a session in which the relation between activity and distance changes, not from an offset.","The first third has a second, lower peak at 6 s (r = 0.28). Why the whole session is decoded best at 6 s is not shown. That the clock has no offset rests on the stamps."),
(17,"| Training schedule | The entry's errors are about 0.2 cm above the code's; only the tolerance of fig7c-distance-without-top-units is that close |","| Training schedule | Without the top 20% of units the entry's errors are 0.23 cm above the code's (95% interval -0.01 to 0.46), which leaves the miss of fig7c-distance-without-top-units open. `importance_and_control_by_the_codes_schedule.ipynb` has the same check with all units and for fig7b-distance-importance-small |"),
])
D='distance_regressor.ipynb'
edit(D,[
(0,"The regressor. Network, loss, optimiser, gradient clipping, folds, control and the choice of weights at the\nlowest loss on the test fold follow","The regressor. Network, loss, optimiser, gradient clipping, folds and the choice of the original's weights at the\nlowest loss on the test fold follow"),
(0,"so each fit here takes 4500 steps on random batches of 512 bins with a falling learning rate. `training_schedule_and_unit_checks.ipynb` runs the\ncode's schedule to its own stopping point on ten sessions and compares the two. There the code's schedule has the lower error by 0.23 cm on average.","""so each fit of an original here takes 4500 steps on random batches of 512 bins with a falling learning rate.

The shuffled control differs more. The code trains it beside the original and restores it from the original's best step. Here it takes 1500 such steps and keeps its last weights.

Two notebooks run the code's schedule to its own stopping point on ten sessions. Its error is lower by 0.16 cm on average with all units (`importance_and_control_by_the_codes_schedule.ipynb`, which also checks the control) and by 0.23 cm without the
top 20% (`training_schedule_and_unit_checks.ipynb`). Neither difference is significant."""),
(5,"Distance is decoded best with no shift in 39 of 40 sessions, so tracking and spikes share a clock there. In the other, #21JAN5-210723-180401_IL, this linear decoder finds nothing over the whole session.\n`training_schedule_and_unit_checks.ipynb` shows that its spikes, events and video frames carry the stamps of one clock, and that distance is decoded best at zero shift within the first and the second third of it.",
"""Distance is decoded better with no shift than with any shift of 30 s or more in 39 of 40 sessions. No shift beats both shifts of 10 s in 38 sessions and both of 2 s in 35, so this decoder alone does not fix the clock to within seconds everywhere. In #21JAN5-210723-180401_IL it finds nothing over the
whole session. `training_schedule_and_unit_checks.ipynb` settles the clock: in every session the spikes, events and video frames carry the recording system's stamps, to within 3 ms."""),
(11,"with\ncontiguous blocks the error is 19.62 cm and still below shuffled.","with\ncontiguous blocks the error is 19.62 cm and still below shuffled. The control's 1500 steps do not explain its higher error, which is the same after 4500 (`importance_and_control_by_the_codes_schedule.ipynb`)."),
(28,"under every seed. Leaving out","under every seed. The miss is not settled. By the code's own training schedule, run on ten sessions, the median\nwould be about 0.72 cm (95% interval 0.61 to 0.81) and the 95th percentile about 1.77 cm (1.72 to 2.09), near its own lower limit of 1.798 (`importance_and_control_by_the_codes_schedule.ipynb`). Leaving out"),
(48,"which costs about 0.2 cm, and","which costs about 0.2 cm (0.16 with all units, 0.23 without the top 20%, neither significant), the shuffled control takes 1500 steps, and"),
(48,"| fig7b-distance-importance-small | Partially reproduced |","| fig7b-distance-importance-small | Partially reproduced (the miss may come from the training schedule) |"),
])
B='behaviour_and_events.ipynb'
edit(B,[
(0,"`training_schedule_and_unit_checks.ipynb` holds checks that decide no claim.","`training_schedule_and_unit_checks.ipynb` and `importance_and_control_by_the_codes_schedule.ipynb` hold checks that decide no claim."),
(94,"| fig7b-distance-importance-small | Partially reproduced |","| fig7b-distance-importance-small | Partially reproduced (the miss may come from the training schedule) |"),
(94,"The regressor is trained on batches with a shorter schedule.","The regressor is trained on batches with a shorter schedule, and its shuffled control for fewer steps still."),
])
E
python3 $TMPDIR/prose.py && python3 $TMPDIR/show.py distance_regressor.ipynb 0,5,11,28,48 | tail -75; cat > $TMPDIR/dashcheck.sh <<'E'
grep -nP "—|–|\brather\b" entries/jeong-2026/*.{ipynb,py,md,yaml} | head
E
bash $TMPDIR/dashcheck.sh; date -u
```

```
Tue Dec 29 16:06:26 UTC 2026
during naturalistic foraging. *eLife*. [doi:10.7554/elife.93994](https://doi.org/10.7554/elife.93994). The claims
file was written from the version of record (PubMed Central, PMC12768408) and Supplementary file 1.

Dataset. [DRYAD:v9s4mw78c](https://doi.org/10.5061/dryad.v9s4mw78c), version id 418976. The paper cites the
DOI without a version. This is the only version the archive lists as published (its `versionNumber` is 4), so it is
the one pinned. SHA-256 of the files read, from Dryad's file list:

- `BehaviorData.zip` 7b87df5f92304ebc6c453ab2c8f4ee44c0bd511665471cd6e8ed8c3f26a1b81c
- `EventClassificationData_4C.zip` ed1e4551cc96acff35b895da5c608857c36c448e7b997f6f8fb4f7fefd462f2a
- `FineDistanceDataset.zip` be7cf486bda0d3510333d7de4349b932b1514a06b5100370bee4c14878488d48
- `raw.zip` ef5d21db304f17483dce2a4cf2053cd334ea7d5f4ec92ed76645b7afb7f38024
- `README.md` baeb34644d086d2d9318248750068b063940e04d263f5ef1763ddcc5262d5cc2

This notebook trains the paper's distance regressor on the 40 Lobsterbot sessions and tests the claims that rest
on it. `behaviour_and_events.ipynb` holds the data check, the behaviour, the event responses, the classifier and the
table of all claims; `equalised_data_and_other_decoders.ipynb`
retrains on data equalised over distance and compares algorithms.

| Claim | Status |
[... 57 more lines not kept]
```

**Agent**

Now the entry metadata and README. Then the regressor notebook runs, and I'll edit the record alongside it, since that costs almost no CPU.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entry.yaml'; s=open(p).read()
a="""helpers:
"""
s=s.replace(a,"""- path: importance_and_control_by_the_codes_schedule.ipynb
  title: Unit importance and the shuffled control under the code's training schedule
  runtime_minutes: 46
helpers:
""",1); open(p,'w').write(s)
p='README.md'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("Two more outcomes are close calls. The importance for the event classifier matches under the claim's seed and under none of four others.\nThe error without the top 20% of units misses its tolerance by 0.12 cm, and the entry's shorter training schedule could account for that.",
"""Three more outcomes are close calls. The importance for the event classifier matches under the claim's seed and under none of four others.
The error without the top 20% of units misses its tolerance by 0.12 cm, and the median importance for distance by 0.03 cm. The entry's shorter
training schedule could account for either miss, as runs of the code's own schedule on ten sessions show.

The regressor's shuffled control is trained for 1500 steps and keeps its last weights, where the code trains it beside the original and restores
it from the original's best step. Its error is the same with 4500 steps, and by the code's rule in five sessions.""")
rep("- `lobster.py`: loading","""- `importance_and_control_by_the_codes_schedule.ipynb`: the importance of units and the shuffled control under the code's own training
  schedule, in ten sessions. Decides no claim. About 46 minutes.
- `lobster.py`: loading""")
open(p,'w').write(s)
E
$TMPDIR/part.sh distance_regressor; python3 $TMPDIR/out.py $TMPDIR/out_distance_regressor/distance_regressor.ipynb > $TMPDIR/dr_new.txt; python3 $TMPDIR/out.py ../../executed/jeong-2026/distance_regressor.ipynb > $TMPDIR/dr_old.txt; diff $TMPDIR/dr_old.txt $TMPDIR/dr_new.txt | grep -v "^[<>] ===" | head -40
```

**Agent calls Bash**

```bash
cd  date -u; sed -n 440,508p schemas/attempt.schema.json; python3 - <<'E'
import yaml,glob
d=yaml.safe_load(open('attempts/yuan-2025-01.yaml')); v=d['verifications'][1]; print(v['reviewed'],v['results'][:2],v.get('findings'))
E
head -c 300 tools/entry.py | head -5; grep -n "width=" tools/*.py | head
```

```
Tue Dec 29 16:06:37 UTC 2026
Installed kernelspec registry-jeong-2026 in /tmp/claude-1001/out_distance_regressor/.venv/share/jupyter/kernels/registry-jeong-2026
pass  distance_regressor.ipynb  (3378 s)
Tue Dec 29 17:03:00 UTC 2026
1,2c1,2
< loaded 40 sessions in 1 s
---
> loaded 40 sessions in 2 s
4c4
---
50c50
---
65,68c65,71
< 
< main run 525 s
< with four further seeds 828 s
---
> Sessions where zero shift beats both shifts of 2 s: 35 of 40 ; not in ['#20JUN1-200827-171419_PL', '#21AUG4-211118-161543_PL', '#21JAN2-210412-182215_IL', '#21JAN2-210423-194013_IL', '#21JAN5-210723-180401_IL']
> Sessions where zero shift beats both shifts of 10 s: 38 of 40 ; not in ['#20JUN1-200827-171419_PL', '#21JAN2-210423-194013_IL']
> Sessions where zero shift beats every other shift tried: 35 of 40
[... 24 more lines not kept]
```

```
Tue Dec 29 17:03:00 UTC 2026
                  "type": "boolean"
                },
                "reason": {
                  "description": "The verifier's reason, in its own words.",
                  "type": "string"
                },
                "response": {
                  "description": "What the author changed or replied, kept apart from the verifier's reason.",
                  "type": "string"
                },
                "outcome": {
                  "description": "The outcome the verifier would give.",
                  "enum": [
                    "reproduced",
                    "partially_reproduced",
                    "not_reproduced",
                    "blocked"
                  ]
                }
[... 65 more lines not kept]
```

**Agent**

The regressor's numbers are identical to the verified run (56 minutes here). Next is the training-schedule notebook, with the record edited alongside.

**Agent calls Bash**

```bash
$TMPDIR/part.sh training_schedule_and_unit_checks; python3 $TMPDIR/out.py $TMPDIR/out_training_schedule_and_unit_checks/training_schedule_and_unit_checks.ipynb > $TMPDIR/ts_new.txt; python3 $TMPDIR/out.py executed/jeong-2026/training_schedule_and_unit_checks.ipynb > $TMPDIR/ts_old.txt; diff $TMPDIR/ts_old.txt $TMPDIR/ts_new.txt | grep -v "^[<>] ==="
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,sys,re
p='attempts/jeong-2026-01.yaml'; src=open('/tmp/claude-1001/rec_orig.yaml').read(); d=yaml.safe_load(src)
dump=lambda d: yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=110)
if len(sys.argv)>1:
    for w in range(98,125):
        t=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w); print(w,t==src,sum(a!=b for a,b in zip(t.split('\n'),src.split('\n'))))
    sys.exit()
o={x['claim']:x for x in d['outcomes']}
def rep(c,a,b,key='notes'):
    s=o[c][key]; assert s.count(a)==1,(c,a,s.count(a)); o[c][key]=s.replace(a,b)
OLD=next(x for x in o['fig2d-distance-decoded-above-shuffle']['deviations'] if x.startswith('The network is trained'))
NEW=("The network is trained for 4500 steps on random batches of 512 bins with a falling learning rate, where the code trains on the whole training set for up to 20000 steps and stops on the test loss (LocationRegressor.py). "
 "Run to its own stopping point on one fold of ten sessions, the code's schedule gives an error lower by 0.16 cm with all units (95% interval -0.07 to 0.39; importance_and_control_by_the_codes_schedule.ipynb) and by 0.23 cm without the top 20% (LOW to 0.46; training_schedule_and_unit_checks.ipynb).").replace('LOW','-0.01')
CTL=("The shuffled control is trained for 1500 steps and keeps its last weights, where the code trains it beside the original and restores it from the original's best step (LocationRegressor.py). "
 "Its error is the same with 4500 steps (22.60 cm in both, one fold of 40 sessions), and 23.24 cm by the code's rule against 23.16 in five sessions (importance_and_control_by_the_codes_schedule.ipynb).")
n=0
for x in d['outcomes']:
    dv=x.get('deviations',[])
    if OLD in dv: dv[dv.index(OLD)]=NEW; n+=1
    if x['claim'] in ('fig2d-distance-decoded-above-shuffle','fig2d-no-pl-il-difference-distance','door-closed-decoding','fig7c-distance-without-top-units'): dv.insert(dv.index(NEW)+1,CTL)
print('schedule deviations replaced',n)
rep('fig7b-distance-importance-small','No unit is at or below zero.',"No unit is at or below zero. The miss is not settled. By the code's own training schedule, on one fold of ten sessions (142 units), the median is 0.691 cm against 0.597 by the entry's, and the 95th percentile 2.143 against 2.261. Carried to all units, the median would be about 0.72 cm (95% interval 0.61 to 0.81), across the limit of 0.657, and the 95th percentile about 1.77 (1.72 to 2.09), across its own of 1.798. By these estimates one of the two values would still miss, so they do not speak for another outcome.")
rep('fig5s2-type1-type2-overlap','The verifier would give partially reproduced.','The verifier gave partially reproduced in round 1 and agreed with not reproduced in round 2.')
rep('fig7d-event-importance-small','The verifier would give partially reproduced; the protocol takes the outcome under the claim\'s own seed.','The protocol takes the outcome under the claim\'s own seed. The verifier gave partially reproduced in round 1 and agreed with reproduced in round 2.')
dv=o['fig5s1-run-and-stop-no-modulation']['deviations']; i=next(i for i,x in enumerate(dv) if x.startswith('Assumed that speed'))
dv[i]=("Assumed that speed is taken over 1 s windows and that the stop may follow the run within 0.5 s. Of the definitions by speed, only those with 1 s windows and a gap find events in every session. The code's own displacement rule works on 1 s displacements, has no such gap, finds 2536 events in all 40 sessions and agrees. Definitions with few events would give the opposite outcome.")
f=d['findings']
def frep(k,a,b):
    s=f[k-1]['statement']; assert s.count(a)==1,(k,a); f[k-1]['statement']=s.replace(a,b)
frep(4,'raises the correlation of the two importance scores from r = 0.100 to 0.229.','raises the correlation of the two importance scores from r = 0.100 to 0.229 (training_schedule_and_unit_checks.ipynb).')
frep(8,'because trials without a beam break, lick or attack are left out. Row numbers of the two therefore do not match.',"because invalid trials are left out. The README does not give the rule. That of BehavDataParser.m in the paper's code explains every one of them, with no beam break in 39, a first lick outside every beam break in 13, no lick in 4 and no attack in 2, and it leaves out none of the 2828 kept. Row numbers of the two therefore do not match.")
frep(10,'Seven claims are affected.',"With the code's clusters six outcomes would differ, those of fig5b-head-entry-clusters, fig5d-head-withdrawal-clusters, fig5s2-type1-type2-overlap, type-proportions-pl-il, fig5s4-clusters-robust-to-hyperparameters and type-no-difference-distance-importance.")
A='I agree with all 43 outcomes.'
NO='No change needed.'
R={
'fig5s2-type1-type2-overlap':("Not reproduced, a change from round 1 (I gave partially_reproduced). The claims file names the first lick as the main reading, and the weighted average is used for every clustering claim. Under that reading HW2 overlaps cluster 3 (45 units) more than HE2 (39), so the partial rule fails (BE 61). Taking the beam break for this claim alone would choose the reading by its result. The notes still say \"The verifier would give partially reproduced\". That should be updated.","The notes now give the verifier's outcome in each round. Outcome kept."),
'fig7d-event-importance-small':("Reproduced and seed_sensitive, a change from round 1 (I gave partially_reproduced). Both values pass under the claim's seed (0.0053 and 0.0643) and under none of the other four (BE 87). I accept this because the record says the protocol takes the claim's own seed. docs/protocol.md was not supplied, so I could not check that rule. The notes still say \"The verifier would give partially reproduced\". That should be updated.","The notes now give the verifier's outcome in each round. The rule is in docs/protocol.md, Author, step 3, \"The outcome is the one under the claim's own seed\". Outcome kept."),
'fig5s1-run-and-stop-no-modulation':("The assumption is stated and reasonable, but one reason given is wrong. The deviation says \"since only definitions that allow this find events in every session\", and BE 58 shows the code's displacement rule finding 2536 events in all 40 sessions, and that rule has no 0.5 s gap. The outcome is unaffected, since that rule also passes.","The deviation now limits the reason to the definitions by speed and says what the code's rule finds. Outcome kept."),
'fig6d-type2-discriminates-aw':("The assumption is stated and reasonable. The code's clusters agree (p = 5.7e-06); the unweighted average does not (p = 0.44) (BE 84).",NO),
'fig7f-importance-scores-uncorrelated':("The assumption is stated and reasonable. The claims file directs it.",NO),
'fig7b-distance-importance-small':("The low median may come from the training schedule, as with fig7c. The code's schedule fits all-unit networks better by about 0.4 cm, against a gain over shuffled of 5.75 cm. If importance scaled with that gain, the median would rise by about 7%, and 5% would bring it inside the limit. This is a rough argument, not a result. The conclusion should say the miss is not settled, or the importance should be run under the code's schedule on a few sessions.","Both were done. A new notebook, importance_and_control_by_the_codes_schedule.ipynb, measures the importance by the code's schedule in ten sessions. The median would be about 0.72 cm over all units (95% interval 0.61 to 0.81) and the 95th percentile about 1.77 (1.72 to 2.09), each across its lower limit. The conclusion, notes, summaries and README now say that the miss is not settled. By these estimates one value would still miss, so no change is proposed. Over the ten sessions the code's schedule has the lower error by 0.16 cm with all units, not the 0.4 of the two sessions run before."),
'fig7c-distance-without-top-units':("Resolved as far as possible. The estimate of 18.95 cm (18.72 to 19.18) spans the limit of 19.085, and the record says the miss is not settled. The reduced-unit difference is not significant (p = 0.054), and the record prints the lower end of its interval as 0.00. I checked the column exchange in the paper's public code; the finding is correct, and its caution that this proves nothing is right.","The text now says that the difference is not significant and gives the interval as -0.01 to 0.46. The control's 1500 steps are declared as a deviation. Outcome kept."),
'fig2d-distance-decoded-above-shuffle':("The control's 1500 steps should be declared as a deviation for every claim tested against the shuffled regressor. In ann.py the shuffled control takes 1500 steps and keeps its last weights. The code trains the control alongside the original and restores it from the original's best epoch. I do not expect it to change an outcome. The main error (16.85 cm) and the reduced one (19.20 cm) are also below guessing the median (21.93 cm).","Declared as a deviation here and for the three other claims tested against the shuffled regressor, and stated in the notebook, ann.py and the README. The control was also trained for 4500 steps in all 40 sessions (22.60 cm, as with 1500) and by the code's rule in five (23.24 against 23.16 cm). The schedule's deviation now gives the difference with all units, over ten sessions. Outcome kept."),
'fig3d-non-navigational-behavior-higher-error':("I agree with all 43 outcomes. The ten blocks hold. The label file is discussed (DR 45, 47). The 9401 and 7179 bins are in DR 47, not DR 46, the cell the finding names.","The finding's cell now prints both counts."),
'fig3e-excluding-non-navigational-improves':("I agree with all 43 outcomes. The ten blocks hold.",NO),
'fig1s1-withdrawal-times-no-3s-peak':("I agree with all 43 outcomes. The weak rule is resolved, stated.",NO),
'distance-units-modulated-in-e-zone':("I agree with all 43 outcomes. False positives of the 3 sigma rule, resolved. 41.3% pass around random times (DR 41).",NO),
}
for c in ('fig2d-no-pl-il-difference-distance','door-closed-decoding'): R[c]=("I agree with all 43 outcomes. The control's 1500 steps should be declared as a deviation for every claim tested against the shuffled regressor. I do not expect it to change an outcome.","Declared as a deviation, with the check described under fig2d-distance-decoded-above-shuffle. Outcome kept.")
for c in ('fig5b-head-entry-clusters','fig5d-head-withdrawal-clusters','type-proportions-pl-il','fig5s4-clusters-robust-to-hyperparameters'): R[c]=("I agree with all 43 outcomes. The clustering algorithm is resolved; the mismatch is stated everywhere. The finding on clustering says \"Seven claims are affected\", and the outputs show six outcomes that change under the code's clusters.","The finding now says six and names them. Outcome kept.")
R['type-no-difference-distance-importance']=("I agree with all 43 outcomes. The mismatch and the reversal of type-no-difference are stated everywhere. The finding on clustering says \"Seven claims are affected\", and the outputs show six outcomes that change under the code's clusters.","The finding now says six and names them. Outcome kept.")
res=[]
for x in d['outcomes']:
    r=R.get(x['claim']) or (('I agree with all 43 outcomes. The ten blocks hold.' if x['outcome']=='blocked' else A),NO)
    res.append(dict(claim=x['claim'],agrees=True,outcome=x['outcome'],reason=r[0],response=r[1]))
assert set(R)<= {x['claim'] for x in d['outcomes']}
d['verifications'].append(dict(date='2026-12-29',kind='agent',by=d['verifications'][0]['by'],reviewed=(
"Round 2. The full executed notebooks of the first revision, with their conclusions and summaries, the helper modules, the entry README, the claims file and the attempt record, with the paper. "
"The verifier agreed with all 43 outcomes. It found that no finding is rated critical, and would raise none of them. Its points that belong to no one claim were answered as follows. "
"The clock sentence of distance_regressor.ipynb said more than its cell shows; the cell now prints the sessions in which zero shift beats shifts of 2 s (35 of 40) and of 10 s (38), and the text rests on the recording system's stamps. "
"The reading of the 6 s optimum in #21JAN5-210723-180401_IL is withdrawn as not shown. The cell of the ParsedData finding now prints why each trial was left out, which corrected the reason the finding gave. "
"The finding on units that share spikes names the notebook that prints the correlations. "
"Run times are those of the last run. Cell numbers in its reasons are 0-based (BE is behaviour_and_events, DR distance_regressor). No outcome changed and none is proposed."),results=res))
out=dump(d) if False else yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=W) if (W:=106) else ''
open(p,'w').write(out)
E
cp attempts/jeong-2026-01.yaml $TMPDIR/rec_orig.yaml; python3 $TMPDIR/rec.py w | sort -k3 -n | head -4
```

```
Tue Dec 29 17:03:12 UTC 2026
Installed kernelspec registry-jeong-2026 in /tmp/claude-1001/out_training_schedule_and_unit_checks/.venv/share/jupyter/kernels/registry-jeong-2026
pass  training_schedule_and_unit_checks.ipynb  (2453 s)
Tue Dec 29 17:44:10 UTC 2026
1c1
---
3c3
---
8,9c8,9
< 1621 s
---
> 1945 s
22,23d21
< #21AUG3-211027-181235_PL             all       22.45 11711  12712          22.87                0.42
< #21JAN2-210408-165218_IL             all       14.23  8416   9417          14.58                0.35
25,26c23,24
< without the top 20%, 10 sessions: code 19.10, batches 19.33; batches minus code 0.23 cm (95% interval -0.00 to 0.46), t-test p 0.054
---
> without the top 20%, 10 sessions: code 19.10, batches 19.33; batches minus code 0.226 cm (95% interval -0.005 to 0.458), t-test p 0.054
30c28
[... 13 more lines not kept]
```

```
100 True 0
122 False 965
123 False 966
124 False 966
```

**Agent**

The interval's lower end prints as -0.005, so I'm correcting my "-0.01" in the text to the printed values. Only Markdown changes. The last long notebook runs next, while I finalise the record.

**Agent calls Bash**

```bash
$TMPDIR/part.sh equalised_data_and_other_decoders; python3 $TMPDIR/out.py $TMPDIR/out_equalised_data_and_other_decoders/equalised_data_and_other_decoders.ipynb > $TMPDIR/eq_new.txt; python3 $TMPDIR/out.py executed/jeong-2026/equalised_data_and_other_decoders.ipynb > $TMPDIR/eq_old.txt; diff $TMPDIR/eq_old.txt $TMPDIR/eq_new.txt | grep -v "^[<>] ==="
```

**Agent calls Bash**

```bash
sed -i "s/95% interval -0.01 to 0.46/95% interval -0.005 to 0.458/" entries/jeong-2026/training_schedule_and_unit_checks.ipynb
sed -i "s/replace('LOW','-0.01')/replace('LOW to 0.46','-0.005 to 0.458')/; s/as -0.01 to 0.46\./as -0.005 to 0.458./; s/width=W) if (W:=106) else ''/width=100)/" $TMPDIR/rec.py
python3 $TMPDIR/rec.py; grep -c "0.005 to 0.458" entries/jeong-2026/training_schedule_and_unit_checks.ipynb attempts/jeong-2026-01.yaml; grep -n "LOW\|-0.01 to" attempts/jeong-2026-01.yaml; git diff --stat; grep -nP "—|–|\brather\b" attempts/jeong-2026-01.yaml entries/jeong-2026/README.md; python3 tools/entry.py check entries/jeong-2026; bash $TMPDIR/dashcheck.sh; git diff attempts | head -150; date -u
```

```
Tue Dec 29 17:44:32 UTC 2026
Installed kernelspec registry-jeong-2026 in /tmp/claude-1001/out_equalised_data_and_other_decoders/.venv/share/jupyter/kernels/registry-jeong-2026
pass  equalised_data_and_other_decoders.ipynb  (2309 s)
Tue Dec 29 18:23:06 UTC 2026
1,2c1,2
< loaded 40 sessions in 1 s
---
> loaded 40 sessions in 2 s
4c4
---
49c49
---
86c86
---
88,91c88,91
< polynomial 2: 4 s
< polynomial 3: 106 s
< svr: 444 s
< forest: 280 s
---
[... 10 more lines not kept]
```

```
schedule deviations replaced 13
entries/jeong-2026/training_schedule_and_unit_checks.ipynb:2
attempts/jeong-2026-01.yaml:13
 attempts/jeong-2026-01.yaml                        | 408 ++++++++++++++++++---
 entries/jeong-2026/README.md                       |  10 +-
 entries/jeong-2026/ann.py                          |  41 ++-
 entries/jeong-2026/behaviour_and_events.ipynb      |  22 +-
 entries/jeong-2026/distance_regressor.ipynb        |  35 +-
 entries/jeong-2026/entry.yaml                      |   3 +
 .../training_schedule_and_unit_checks.ipynb        |  19 +-
 7 files changed, 454 insertions(+), 84 deletions(-)
attempts/jeong-2026-01.yaml:852:    reason: There are no pre-surgery sessions (BE 11–12).
attempts/jeong-2026-01.yaml:859:      11–12).
attempts/jeong-2026-01.yaml:884:      last-step weights (16.84 cm) (DR 11–12). The schedule's validation is not in the outputs. The errors
0 error(s)
diff --git a/attempts/jeong-2026-01.yaml b/attempts/jeong-2026-01.yaml
index 25ae604a..f2e06461 100644
--- a/attempts/jeong-2026-01.yaml
+++ b/attempts/jeong-2026-01.yaml
@@ -103,8 +103,13 @@ outcomes:
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jeong-2026; python3 - <<'E'
import re
s=open('entry.yaml').read()
for nb,m in (('distance_regressor',56),('equalised_data_and_other_decoders',38),('training_schedule_and_unit_checks',41)):
    s,n=re.subn(r'(- path: %s\.ipynb\n  title: [^\n]*\n  runtime_minutes: )\d+'%nb,r'\g<1>%d'%m,s); assert n==1
open('entry.yaml','w').write(s)
s=open('README.md').read()
for a,b in (('rest on it. About 45 minutes','rest on it. About 56 minutes'),('other algorithms. About 36 minutes','other algorithms. About 38 minutes'),('Decides no claim. About 38 minutes','Decides no claim. About 41 minutes')):
    assert s.count(a)==1,a; s=s.replace(a,b)
open('README.md','w').write(s)
E
cd ../..; $TMPDIR/part.sh behaviour_and_events
for n in behaviour_and_events distance_regressor equalised_data_and_other_decoders training_schedule_and_unit_checks importance_and_control_by_the_codes_schedule; do cp $TMPDIR/out_$n/$n.ipynb executed/jeong-2026/; done
rm -f executed/jeong-2026/.clean-run.json
python3 - <<'E'
import json,glob,os
for p in sorted(glob.glob('entries/jeong-2026/*.ipynb')):
    a=json.load(open(p)); b=json.load(open('executed/jeong-2026/'+os.path.basename(p)))
    j=lambda c:''.join(c['source'])
    print(os.path.basename(p),'code same',[j(c) for c in a['cells'] if c['cell_type']=='code']==[j(c) for c in b['cells'] if c['cell_type']=='code'],'text differs in',[i for i,(x,y) in enumerate(zip(a['cells'],b['cells'])) if j(x)!=j(y)],'errors',sum(o['output_type']=='error' for c in b['cells'] for o in c.get('outputs',[])),'outputs in source',sum(len(c.get('outputs',[])) for c in a['cells']))
E
diff $TMPDIR/orig/ann.py entries/jeong-2026/ann.py >/dev/null; for n in ann.py lobster.py prism.py; do for x in $TMPDIR/part_*/jeong-2026/$n; do cmp $x entries/jeong-2026/$n && echo ok $n; done; done | sort | uniq -c
python3 $TMPDIR/show.py executed/jeong-2026/behaviour_and_events.ipynb 17 | tail -6; python3 $TMPDIR/out.py executed/jeong-2026/behaviour_and_events.ipynb > $TMPDIR/be_new.txt
python3 $TMPDIR/show.py executed/jeong-2026/distance_regressor.ipynb 46 | tail -4
cp $TMPDIR/be_new.txt $TMPDIR/x; python3 - <<'E'
import re,os
t=os.environ['TMPDIR']; a=open(t+'/be.txt').read(); b=open(t+'/be_new.txt').read()
L=lambda s:[l.replace('-->  ','').rstrip() for l in s.split('\n')]
A=set(L(a)); print('new output lines not in the earlier run:'); print(*[l for l in L(b) if l and l not in A and not l.startswith('===')][:25],sep='\n')
E
python3 tools/entry.py check entries/jeong-2026; python3 -c "
import yaml;from collections import Counter
n=yaml.safe_load(open('attempts/jeong-2026-01.yaml'));o=yaml.safe_load(open('$TMPDIR/rec_orig.yaml'))
print(Counter(x['outcome'] for x in n['outcomes']),[x['outcome'] for x in n['outcomes']]==[x['outcome'] for x in o['outcomes']],len(n['verifications'][1]['results']),n['verifications'][0]==o['verifications'][0])"
git status --short | grep -v "^?? \.[a-z]"; date -u
```

```
Tue Dec 29 18:23:42 UTC 2026
Installed kernelspec registry-jeong-2026 in /tmp/claude-1001/out_behaviour_and_events/.venv/share/jupyter/kernels/registry-jeong-2026
pass  behaviour_and_events.ipynb  (187 s)
Tue Dec 29 18:26:56 UTC 2026
behaviour_and_events.ipynb code same True text differs in [] errors 0 outputs in source 0
distance_regressor.ipynb code same True text differs in [] errors 0 outputs in source 0
equalised_data_and_other_decoders.ipynb code same True text differs in [] errors 0 outputs in source 0
importance_and_control_by_the_codes_schedule.ipynb code same True text differs in [8, 11, 12] errors 0 outputs in source 0
training_schedule_and_unit_checks.ipynb code same True text differs in [7, 17] errors 0 outputs in source 0
      5 ok ann.py
      5 ok lobster.py
      5 ok prism.py
print("for example", n0, ": rows of Trials without a row in ParsedData:", [i + 1 for i in rows_left_out(n0)])
-->  sessions where ParsedData has fewer rows than Trials: 31 of 49; trials left out 58
trials left out: 58; reason to leave out by the rule of BehavDataParser.m: {'no beam break': 39, 'first lick outside every beam break': 13, 'no lick': 4, 'no attack': 2}
trials kept: 2828; reason to leave out by the rule of BehavDataParser.m: {'none': 2828}
for example #21JAN5-210803-182450_IL : rows of Trials without a row in ParsedData: [18, 19, 30, 31, 70]

    print(n, "50 ms bins marked:", int((flag & (zone[n] == 0)).sum()), "inside the N-zone and", int((flag & (zone[n] != 0)).sum()), "outside it")
-->  label files in FineDistanceDataset.zip: ['#21JAN5-210803-182450_IL/bool_distracted.csv'] ; sessions: 40
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
ls -laR scripts | head; git log --oneline -- scripts | head -3; sed -n '/^- date.*/,$p' attempts/jeong-2026-01.yaml | grep -n "Round 2" ; python3 -c "
import yaml;d=yaml.safe_load(open('attempts/jeong-2026-01.yaml'));v=d['verifications'][1];print(v['reviewed']);[print(r['claim'],'|',r['reason'],'|',r['response']) for r in v['results'] if r['response']!='No change needed.']"; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 14:46 scripts
317:  reviewed: 'Round 2. The full executed notebooks of the first revision, with their conclusions and summaries,
Round 2. The full executed notebooks of the first revision, with their conclusions and summaries, the helper modules, the entry README, the claims file and the attempt record, with the paper. The verifier agreed with all 43 outcomes. It found that no finding is rated critical, and would raise none of them. Its points that belong to no one claim were answered as follows. The clock sentence of distance_regressor.ipynb said more than its cell shows; the cell now prints the sessions in which zero shift beats shifts of 2 s (35 of 40) and of 10 s (38), and the text rests on the recording system's stamps. The reading of the 6 s optimum in #21JAN5-210723-180401_IL is withdrawn as not shown. The cell of the ParsedData finding now prints why each trial was left out, which corrected the reason the finding gave. The finding on units that share spikes names the notebook that prints the correlations. Run times are those of the last run. Cell numbers in its reasons are 0-based (BE is behaviour_and_events, DR distance_regressor). No outcome changed and none is proposed.
fig2d-distance-decoded-above-shuffle | The control's 1500 steps should be declared as a deviation for every claim tested against the shuffled regressor. In ann.py the shuffled control takes 1500 steps and keeps its last weights. The code trains the control alongside the original and restores it from the original's best epoch. I do not expect it to change an outcome. The main error (16.85 cm) and the reduced one (19.20 cm) are also below guessing the median (21.93 cm). | Declared as a deviation here and for the three other claims tested against the shuffled regressor, and stated in the notebook, ann.py and the README. The control was also trained for 4500 steps in all 40 sessions (22.60 cm, as with 1500) and by the code's rule in five (23.24 against 2
[... 14 more lines not kept]
```

**Agent**

The round-2 revision is finished and `tools/entry.py check` gives 0 errors, but I could not complete one `tools/entry.py all` run of the whole entry. This machine was about 1.4 times slower than the last one, so a single run would have passed the two-hour limit on one command.

Instead I ran each of the five notebooks with `tools/entry.py run`, on a copy of the entry listing only that notebook. All five passed. As a result there is no whole-entry run stamp, and the next `all` will execute everything. The regressor notebook took 56 minutes here, close to the 60-minute limit.

**Outcomes**
- No outcome changed and none is proposed: 21 reproduced, 8 partially reproduced, 4 not reproduced and 10 blocked.
- The verifier agreed with all 43, and no finding is rated critical.
- Numbers that were already in the entry came out the same as in the verified run.

**Added**
- **New notebook:** `importance_and_control_by_the_codes_schedule.ipynb` runs the code's own training schedule on ten sessions with all units.
- **fig7b-distance-importance-small:** the miss is now stated as not settled.
  - With the code's schedule, the median would be about 0.72 cm (95% interval 0.61 to 0.81; lower limit 0.657).
  - The 95th percentile would be about 1.77 cm (1.72 to 2.09; lower limit 1.798). One of the two values would still miss, so the outcome stays partial.
- **Shuffled control:** its 1500 training steps are now a declared deviation on the four claims tested against it. Training it longer, or by the code's rule, gives practically the same error.

**Corrected**
- The wrong reason given for the run-and-stop assumption.
- "Seven claims are affected" is now six, and they are named.
- The clock sentence, the unsupported explanation of the 6 s optimum, the schedule intervals, the two outdated notes about the verifier and the run times.
- The `ParsedData` finding gave the wrong reason for the 58 trials left out. The rule in the paper's `BehavDataParser.m` explains all 58.

**Not done**
- The code's schedule was run on one fold of ten sessions, not all 40, because of time. The fig7b and fig7c misses therefore stay open.
- After their runs I changed only text cells in two notebooks: the conclusions of the new one, and one interval in `training_schedule_and_unit_checks.ipynb`. Their executed copies show the earlier text.
- I added no question for a reader, since the verifier found no misreading of the paper that changes an outcome.

## End of run

42 turns, 202 minutes, $3.77 at API prices, result: success.
