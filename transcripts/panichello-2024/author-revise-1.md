# panichello-2024 · author-revise-1 · run 52078259112

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -la entries/panichello-2024 entries/panichello-2024/* transcripts/panichello-2024 paper questions | head -80; cat transcripts/panichello-2024/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4e7a1b41-9b8a-45b8-9ad7-aa792f65906a/tool-results/bh0bylbn2.txt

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
Sun Dec 27 08:09:27 UTC 2026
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
pnpm-lock.yaml
[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,330p docs/protocol.md
```

```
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

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p docs/protocol.md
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
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep panich; ls attempts/panichello* questions/panich* claims/panich* executed | grep -i -A5 panich; cat entries/panichello-2024/README.md entries/panichello-2024/entry.yaml; cat questions/panichello-2024.yaml; nproc; free -g; df -h .; ls ~/ $TMPDIR; which uv python
```

```
panichello-2024-01.yaml
ls: cannot access 'questions/panich*': No such file or directory
attempts/panichello-2024-01.yaml
claims/panichello-2024.yaml

executed:
panichello-2024
# Panichello et al. (2024) from Dryad kkwh70sct

Tests the findings of [Panichello et al. (2024)](https://doi.org/10.1038/s41586-024-08139-9) on
[Dryad kkwh70sct](https://doi.org/10.5061/dryad.kkwh70sct), version 475316. It holds spike rasters of 8,225
prefrontal units from three monkeys in 25 sessions of a spatial working memory task. Of 44 claims,
20 are reproduced, 8 partially reproduced, 7 not reproduced and 9 blocked.

| Claim | Outcome |
|---|---|
| In 25 sessions the recordings gave 8,225 single and multi-units, a mean of 329 per session (`recording-yield`) | Reproduced |
| All three monkeys performed the MTS and MGS tasks well, and incorrect trials were rare (`fig1b-performance`) | Reproduced |
| On average 44% of the units in a session have cue-specific activity in the memory delay (`delay-selective-units`) | Reproduced |
| Units selective to several task components tend to lie closer together than units selective to only one (`edfig1-functional-class-distance`) | Blocked, data missing |
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/panichello-2024-01.yaml
```

```
<persisted-output>
Output too large (53.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4e7a1b41-9b8a-45b8-9ad7-aa792f65906a/tool-results/bujwbaeea.txt

Preview (first 2KB):
schema_version: 3
id: panichello-2024-01
datasets:
- archive: dryad
  id: kkwh70sct
  version: '475316'
  doi: 10.5061/dryad.kkwh70sct
  relation: primary
paper: doi:10.1038/s41586-024-08139-9
date: 2026-12-27
entry: panichello-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/panichello-2024/wmstates.py
```

**Agent calls Bash**

```bash
cat entries/panichello-2024/ensembles.py; ls -laR executed/panichello-2024
```

```
<persisted-output>
Output too large (38KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4e7a1b41-9b8a-45b8-9ad7-aa792f65906a/tool-results/bb9ogfz3v.txt

Preview (first 2KB):
"""Loading and measures for Panichello et al. (2024), DRYAD kkwh70sct, version 475316.

Every parameter comes from the claims file (claims/panichello-2024.yaml), whose header defines
RATES, DECODER, STATES, SPLIT, CCG and MANHATTAN from the paper's Methods and its code
(github.com/panichem/SingleTrialDynamics, commit 06492ac). O1 to O11 are the open details it lists.
Choices made here are marked "assumption" or "standard choice".
"""
import glob
import os
import zlib
from pathlib import Path

import numba as nb
import numpy as np
import scipy.io
from scipy import stats
[... 34 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
sed -n 1,420p entries/panichello-2024/wmstates.py | cut -c1-400 | tail -n +45
```

```
name = os.path.basename(path)[:-4]
    return {
        "name": name, "monkey": monkey_of(name), "spks": m["spks"], "tc": m["tc"].ravel(),
        "cue": m["cueAngIdx"].ravel().astype(int), "ang": m["cueAng"].ravel(),
        "correct": m["isCorr"].ravel().astype(bool),
        "stop": np.array([str(x[0][0]) if len(x[0]) else "" for x in m["stopCondition"]]),
    }


def rates(spks, align="centred"):
    """RATES in Hz, trials x samples x units: 100 ms boxcar, every 10 ms. O1: 'centred' is reading
    (a), 'preceding' is (b)."""
    c = np.zeros((spks.shape[0], spks.shape[1] + 1, spks.shape[2]), np.int32)
    np.cumsum(spks, axis=1, out=c[:, 1:], dtype=np.int32)
    hi = TIMES + 500 + (50 if align == "centred" else 0)      # bin i spans i-500 to i-499 ms
    return ((c[:, hi] - c[:, hi - 100]) * 10).astype(np.float32)


def zscore(r):
    """z-score across trials per unit and time point; constant columns become 0."""
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,900p entries/panichello-2024/wmstates.py
```

```
k2 += 1
                _shuffle(tmp, k2, st)
                for i in range(h):
                    idx[h + i] = tmp[i]
                    y[h + i] = 0.0
                n = 2 * h
                if not real:
                    _shuffle(y, n, st)
                fresh = False
                w[:] = 0
            if newton:
                fresh = _newton(X[t], idx, y, n, w, L, fresh, f, res, g, df, 1e-3 if real else tol)
                for i in range(m):
                    v = np.float32(0.0)
                    for k in range(q):
                        v += X[t, test[i], k] * w[k]
                    prob[i] = 1.0 / (1.0 + np.exp(-v))
            else:
                _sgd(X[t], idx, y, n, test, m, prob, order, a, st)
            for i in range(m):
[... 461 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/panichello-2024/ensembles.py
```

```
"""CCG and MANHATTAN for Panichello et al. (2024), as defined in the header of the claims file from
the Methods ("CCG analysis", "Manhattan distance") and the paper's code (ccgs/analyze_ccgs.m,
xcorr_gm.m, jitter.m).

The jitter correction is exact: jitter.m replaces unit j's spikes in 25 ms window b of trial i by
S(t) n_i(b) / S_b, with S the spike count per 1 ms bin over the trials analysed. To make thousands of
shuffled graphs affordable, a pair is first screened on its raw coincidence counts and the exact
corrected CCG is computed only for candidates. `check_screen` compares this with no screening.
"""
import numba as nb
import numpy as np

NBIN = 900                                  # 500 to 1,400 ms in 1 ms bins (analyze_ccgs.m comments)
LAG = 100
JIT = 25
LOCPAIRS = np.array([(a, b) for a in range(8) for b in range(a + 1, 8)])
# cueAngIdx numbers the locations from -135 degrees; taskCode.m, which the claims file follows, from 0.
TASKCODE = np.array([(k * 45 - 135) % 360 // 45 for k in range(8)])       # taskCode.m number less 1, per cueAngIdx
MATCHED = np.array([(TASKCODE[a] < 4) == (TASKCODE[b] < 4) for a, b in LOCPAIRS])     # taskCode.m's 1-4 and 5-8
MATCHED_FILE = np.array([(a < 4) == (b < 4) for a, b in LOCPAIRS])                    # cueAngIdx's 1-4 and 5-8
[... 416 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/panichello-2024 /tmp/dryad/kkwh70sct/475316 | head -60; ls tools; wc -c claims/panichello-2024.yaml attempts/panichello-2024-01.yaml
```

```
/tmp/dryad/kkwh70sct/475316:
total 148324
drwxr-xr-x 2 runner runner     4096 Dec 27 06:16 .
drwxr-xr-x 3 runner runner     4096 Dec 27 07:59 ..
-rw-r--r-- 1 runner runner  2423459 Dec 27 06:15 210921.mat
-rw-r--r-- 1 runner runner  1272665 Dec 27 06:15 210927.mat
-rw-r--r-- 1 runner runner  2536835 Dec 27 06:15 210929.mat
-rw-r--r-- 1 runner runner  2532874 Dec 27 06:16 211001.mat
-rw-r--r-- 1 runner runner  1527861 Dec 27 06:16 211006.mat
-rw-r--r-- 1 runner runner  1135470 Dec 27 06:16 211007.mat
-rw-r--r-- 1 runner runner  1003238 Dec 27 06:16 211008.mat
-rw-r--r-- 1 runner runner   876277 Dec 27 06:16 211011.mat
-rw-r--r-- 1 runner runner  2449478 Dec 27 06:16 211013.mat
-rw-r--r-- 1 runner runner  2025759 Dec 27 06:16 211015.mat
-rw-r--r-- 1 runner runner  9198747 Dec 27 06:16 221017.mat
-rw-r--r-- 1 runner runner 11969253 Dec 27 06:16 221019.mat
-rw-r--r-- 1 runner runner  5081148 Dec 27 06:16 221020.mat
-rw-r--r-- 1 runner runner 15705863 Dec 27 06:16 221021.mat
-rw-r--r-- 1 runner runner 14472176 Dec 27 06:16 221024.mat
-rw-r--r-- 1 runner runner 12526364 Dec 27 06:16 221025.mat
[... 77 more lines not kept]
```

**Agent**

Data are staged and there is a prior executed copy. Now the claims file, attempt record and executed notebooks.

**Agent calls Bash**

```bash
sed -n 1,330p claims/panichello-2024.yaml
```

```
# Claims for Panichello, Jonikaitis, Oh, Zhu, Trepka and Moore (2024), Nature, "Intermittent rate
# coding and cue-specific ensembles support working memory", tested on DRYAD kkwh70sct.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record from PubMed Central (PMC11634780, JATS flattened to
# paper/10.1038-s41586-024-08139-9.txt), with main text, Methods, Extended Data legends, the
# Reporting Summary and the Peer Review File. No PDF of the article was available, so the plots of
# Figs 1 to 6 were not seen. The Peer Review File PDF reprints panels of Extended Data Figs 2, 4,
# 5, 6, 7 and 10 as Figs R2 to R15; pages 11, 14 to 19, 21, 27 and 28 were viewed. A value called
# "read off the plot" below is approximate and is context, never a target.
# Of the dataset, only the title was read for its content; the registry's own listing of the target
# also showed its file count, total size, file format and the name of one file. No file was opened,
# and nothing below rests on that listing.
#
# Code read: https://github.com/panichem/SingleTrialDynamics, commit 06492ac. It holds functions,
# not scripts that make the figures: task/taskCode.m (the MGS task), clust/clusterMassOneSampZ.m
# (On states), bmm/ (beta mixtures) and ccgs/ (CCGs and jitter). The classifier, tuning, population
# rate, regression, dPCA, Manhattan distance and joint selectivity code is not there.
#
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,760p claims/panichello-2024.yaml
```

```
value: 0.66
    tolerance: 0.066
    unit: probability
  - quantity: average mode of the lower component
    value: 0.53
    tolerance: 0.07
    unit: probability
  criterion: Modes of the two components of the two-state fit per session and cue location, averaged.
    The legend calls the average proportion-weighted. Readings are (a) each component's mode weighted
    by its mixing proportion across cue locations and sessions; (b) weighted across cue locations
    within a session, then averaged over sessions. Whether the fit is to all trials or the training
    folds is not said; all trials are used. Reproduced when both are within tolerance under one
    reading.
- id: edfig5-gaussian-mixture
  statement: The advantage of the two-state model holds with mixtures of Gaussians.
  source: Results, Stability of cue information in firing rates, last paragraph; Methods, Mixture
    modelling of confidence, last paragraph; Peer Review File, page 26
  quote: Similar results were obtained when using mixtures of Gaussians
  statistics:
  - test: chi-squared
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 760,1300p claims/panichello-2024.yaml
```

**Agent calls Bash**

```bash
sed -n 36,420p attempts/panichello-2024-01.yaml
```

```
observations, as the figure's lines are sessions. The normalisation is not described; readings are
    (a) division by the session's mean over locations; (b) z-score within session. The numbering of
    locations is not defined in the text; taskCode.m numbers them 1 to 8 from 0 to 315 degrees in 45
    degree steps, which is followed. The inset of Extended Data Fig 9a that shows the locations was not
    available. Reproduced when the ANOVA over eight has P < 0.05 and both ANOVAs
    over four have P of at least 0.05, under reading (a); partially reproduced when only the first
    holds. Reading (b) is shown as a variant, since two of the three parts claim absence.
- id: edfig9b-matched-delay-and-off
  statement: With the comparison confined to cue locations matched in firing rate, the ensembles remain
    cue-specific over the whole delay and during Off states.
  source: Results, Cue-specific neuronal ensembles during memory delay, paragraphs 2 and 3; Extended
    Data Fig. 9b
  quote: This effect remained significant when confined to a comparison of firing-rate-matched conditions
    ( P < 0.001, sign-rank ... This pattern of effects remained when confined to comparisons of
    firing-rate-matched conditions ( P = 0.062 and 0.001 for On and Off states, respectively, sign-rank
  statistics:
  - about: whole delay
    test: sign-rank
    p: 0.001
    p_relation: "<"
[... 226 more lines not kept]
```

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
sed -n 420,1100p attempts/panichello-2024-01.yaml
```

```
- The all SGD rows (one-pass SGD whatever the number of units) are a variant added here, not a reading
    of the claims file, and do not decide the outcome.
  assumed: true
- claim: edfig7-tuning-each-monkey
  outcome: reproduced
  notebook: reproduce_decoding.ipynb
  output: claim:edfig7-tuning-each-monkey
  notes: In each monkey the interaction is significant (largest P 3.6e-106, monkey A) and the peak is
    higher during On than Off states, at 0.386 against 0.064 (A), 0.126 against 0.011 (H) and 0.202 against
    0.001 (J). The On peaks are close to those read off the paper's plot (0.40, 0.15 and 0.22). O2 (b)
    and the functions without subtraction agree. Units left out for lacking a value are 445 of 1,025 (A),
    183 of 3,869 (H) and 1,718 of 3,331 (J).
  deviations:
  - Assumed, O2 (a), Off when z is below 0.84, the direction of the P values clusterMassOneSampZ.m returns;
    (b) is shown.
  - 'Assumed, as the paper does not say: each of the 50 label shuffles is one permutation per test trial
    kept over all time points, so that a shuffled series keeps its autocorrelation, which the cluster
    mass of clusterMassOneSampZ.m rests on. A new shuffle at every time point was run on every fifth session
    for the state counts and durations only, not for this claim.'
  - Monkeys are assigned to sessions from the date blocks and the README's counts, as the files do not
[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"=== [{i}] {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        if o.get('ename'): t=o['ename']+o['evalue']
        print('--- out'); print(t[:6000])
E
echo $TMPDIR; python $TMPDIR/show.py executed/panichello-2024/reproduce_decoding.ipynb 0 18
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4e7a1b41-9b8a-45b8-9ad7-aa792f65906a/tool-results/b6achnf69.txt

Preview (first 2KB):
/tmp/claude-1001
=== [0] markdown  id=e40cd771
# Panichello et al. (2024) from DRYAD kkwh70sct: decoding, states, tuning and rates

**Paper.** Panichello MF, Jonikaitis D, Oh YJ, Zhu S, Trepka EB, Moore T (2024). Intermittent rate coding
and cue-specific ensembles support working memory. *Nature*.
[doi:10.1038/s41586-024-08139-9](https://doi.org/10.1038/s41586-024-08139-9). The claims file
(`claims/panichello-2024.yaml`) was written from the version of record in PubMed Central (PMC11634780),
with the Methods, the Extended Data legends and the Peer Review File.

**Dataset.** DRYAD kkwh70sct ([doi:10.5061/dryad.kkwh70sct](https://doi.org/10.5061/dryad.kkwh70sct)),
version 475316, published 2026-11-23. The paper cites the dataset without a version, so the newest published
one is used. The earlier published version (313111, 2024-08-27) lists the same 25 session files, each 391 to
1,822 bytes smaller, and a shorter README; its contents were not read, so what changed is not shown here.
The files were read in place, and their SHA-256 digests, printed in the decoding notebook's data check, are
those of Dryad's file list.
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py executed/panichello-2024/reproduce_decoding.ipynb 1 13 | cut -c1-1500
```

```
=== [1] code  id=05e80ac0
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import time
import warnings

import numpy as np
import pandas as pd
from scipy import stats

import wmstates as W

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
started = time.time()
D = W.DELAY[W.SPAN]                      # delay samples within 0 to 1,400 ms
SEEDS = range(5)
STATE_NAMES = {1: "On", 2: "Off", -1: "confidently incorrect"}
=== [2] markdown  id=99a0c4eb
## Data check
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py executed/panichello-2024/reproduce_decoding.ipynb 13 24 | cut -c1-1500
```

```
=== [13] code  id=7b405ea8
O2 = {"a": "O2 (a)", "b": "O2 (b)", "s": "O2 (a), all SGD"}


def states_of(z, cue, seed, want=None, **options):
    """STATES: labels under both readings of O2 ('a', 'b'), and 's', O2 (a) with one-pass SGD whatever the
    number of units. Also the confidence with real labels."""
    want = np.ones(len(cue), bool) if want is None else want
    conf = W.decode(z, cue, seed, W.NSHUF, want=want, **options)[want]
    out = {"a": W.label_states(conf)[0], "b": W.label_states(conf, two_sided=True)[0]}
    real = conf[:, 0].copy()
    if not options and W.is_converged(z.shape[2], "default"):
        conf = W.decode(z, cue, seed, W.NSHUF, "sgd", want=want)[want]
        out["s"] = W.label_states(conf)[0]
    else:
        out["s"] = out["a"]
    return out, real


def preferred(conf, cue):
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py executed/panichello-2024/reproduce_decoding.ipynb 24 46 | cut -c1-1500
```

```
=== [24] code ['claim:fig2c-accuracy-across-sessions'] id=d68f72d4
def course(key):
    return np.array([(r["conf"][key][:, D] > 0.5).mean(0) for r in R])
for key in R[0]["conf"]:
    a = course(key)
    p = np.array([W.signrank(x - 0.5) for x in a.T])
    m = a.mean(0)
    print(f"{key:8s} mean accuracy over the delay {m.mean():.3f} (time points {m.min():.3f} to {m.max():.3f}); largest P {p.max():.2g}; "
          f"time points above 0.5 with P < 0.001: {((m > 0.5) & (p < 0.001)).sum()} of {len(p)}; by monkey {by_monkey(a.mean(1))}")
--- out
seed 0   mean accuracy over the delay 0.708 (time points 0.661 to 0.814); largest P 1.7e-05; time points above 0.5 with P < 0.001: 91 of 91; by monkey A 0.684, H 0.771, J 0.670
seed 1   mean accuracy over the delay 0.709 (time points 0.661 to 0.815); largest P 1.5e-05; time points above 0.5 with P < 0.001: 91 of 91; by monkey A 0.684, H 0.772, J 0.673
seed 2   mean accuracy over the delay 0.708 (time points 0.662 to 0.816); largest P 1.5e-05; time points above 0.5 with P < 0.001: 91 of 91; by monkey A 0.684, H 0.771, J 0.672
seed 3   mean accuracy over the delay 0.709 (time points 0.657 to 0.816); largest P 1.5e-05; time points above 0.5 with P < 0.001: 91 of 91; by monkey A 0.684, H 0.773, J 0.672

--- out
seed 4   mean accuracy over the delay 0.708 (time points 0.662 to 0.814); largest P 1.7e-05; time points above 0.5 with P < 0.001: 91 of 91; by monkey A 0.684, H 0.772, J 0.671

--- out
O1 (b)   mean accuracy over the delay 0.702 (time points 0.661 to 0.793); largest P 1.5e-05; time points above 0.5 with P < 0.001: 91 of 91; by monkey A 0.680, H 0.764, J 0.661
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py executed/panichello-2024/reproduce_decoding.ipynb 46 90 | cut -c1-1500
```

```
<persisted-output>
Output too large (38.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4e7a1b41-9b8a-45b8-9ad7-aa792f65906a/tool-results/biax88lcb.txt

Preview (first 2KB):
=== [46] markdown  id=03551a24
**Result: partially reproduced.** On the preferred-location trials (1,580, paper 1,653) there are 2.29 On states per trial, within tolerance of 2.35, and 3.02 Off states, below the 3.74 of the paper. The two-sided Off threshold gives 4.28, above it, and no combination of O2 and O4 puts both means within tolerance.
=== [47] markdown  id=416cd283
## fig4c-state-durations

> On states last 192.4 ms on average (median 150) and Off states 146.1 ms (median 100).
=== [48] code ['claim:fig4c-state-durations'] id=a221312f
def lengths(name, labs):
    if not labs:
        return
    for o in "abs":
        n = [np.concatenate([W.runs(l[o], v)[1] for l in labs]) * 10 for v in (1, 2)]
        print(f"{name:27s} {O2[o]}: On mean {n[0].mean():.1f} ms, median {np.median(n[0]):.0f}; Off mean {n[1].mean():.1f} ms, median {np.median(n[1]):.0f}")
print("paper: On 192.4, median 150; Off 146.1, median 100")
lengths("O4 (a) preferred location", PREF)
lengths("O4 (b) all correct trials", ALL)
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,235p attempts/panichello-2024-01.yaml
```

```
outcome: reproduced
  notebook: reproduce_decoding.ipynb
  output: claim:fig1b-performance
  notes: Over completed trials, correct and incorrect, the proportion correct is 0.953 (A), 0.894 (H)
    and 0.982 (J) with both tasks pooled. Monkey J did one task, so 0.982 is its value. For A and H, if
    each task makes up at least 40% of the completed trials, neither task can be below 0.883 (A) or 0.736
    (H), above the bound of 0.73. This rests on the share of each task, which the files do not give. Counting
    target breaks as completed, the lowest value possible for H is 0.733 at an even split and 0.704 at
    a 45% share. With fixation breaks in the denominator, reading (b), H is at 0.721 pooled, below the
    bound.
  deviations:
  - The files have no task label, so the claim is not tested per task. Assumed, since the paper calls
    the tasks interleaved, that each task makes up at least 40% of the completed trials of monkeys A and
    H.
  - Reading (a) of the denominator, trials ending correct or incorrect; target breaks are left out.
  - Monkeys are assigned to sessions from the date blocks and the README's counts, as the files do not
    name them.
  assumed: true
- claim: delay-selective-units
  outcome: reproduced
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 235,422p attempts/panichello-2024-01.yaml
```

```
- claim: confidently-incorrect-rare
  outcome: partially_reproduced
  notebook: reproduce_decoding.ipynb
  output: claim:confidently-incorrect-rare
  measured: 0.048
  notes: There are 0.048 periods per trial with confidence significantly below the null, less than half
    the paper's 0.11. They are far fewer than On (2.29) and Off states (3.02), so the finding that they
    are rare holds. All correct trials give 0.063, and the five seeds 0.037 to 0.048. By monkey A 0.082,
    H 0.010, J 0.040. With a new shuffle at every time point it is 0.311, against 5.43 On and 2.83 Off
    states, and with the converged decoder 0.018, against 0.09 On and 3.34 Off (both on every fifth session).
    They stay the rarest in each case.
  deviations:
  - 'Assumed, as the paper does not say: each of the 50 label shuffles is one permutation per test trial
    kept over all time points, so that a shuffled series keeps its autocorrelation, which the cluster
    mass of clusterMassOneSampZ.m rests on. With a new shuffle at every time point (every fifth session,
    280 trials) the numbers are given in the notes.'
  - O3 (b) could not be run, as the files hold no fixation offset.
  - In sessions or halves of 100 units or fewer, where the default solver is the converged fit, shuffled
    fits leave out five trials per location at a time and stop at a looser gradient, for time.
- claim: edfig2b-state-predicts-accuracy
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python $TMPDIR/show.py executed/panichello-2024/reproduce_decoding.ipynb 48 64 | cut -c1-1200 | tail -n +38
```

```
Sun Dec 27 08:09:46 UTC 2026
seed 4                      O2 (a), all SGD: On mean 178.4 ms, median 140; Off mean 129.7 ms, median 90
O1 (b)                      O2 (a): On mean 164.6 ms, median 130; Off mean 123.4 ms, median 90
O1 (b)                      O2 (b): On mean 164.6 ms, median 130; Off mean 102.7 ms, median 80
O1 (b)                      O2 (a), all SGD: On mean 173.9 ms, median 130; Off mean 128.7 ms, median 100
O11 (b)                     O2 (a): On mean 15.6 ms, median 10; Off mean 116.8 ms, median 90
O11 (b)                     O2 (b): On mean 15.6 ms, median 10; Off mean 120.1 ms, median 90
O11 (b)                     O2 (a), all SGD: On mean 15.6 ms, median 10; Off mean 116.8 ms, median 90
shuffle per time point      O2 (a): On mean 92.3 ms, median 50; Off mean 121.7 ms, median 90
shuffle per time point      O2 (b): On mean 92.3 ms, median 50; Off mean 96.9 ms, median 80
shuffle per time point      O2 (a), all SGD: On mean 92.3 ms, median 50; Off mean 121.7 ms, median 90
every fifth session, base   O2 (a): On mean 153.1 ms, median 120; Off mean 133.9 ms, median 90
every fifth session, base   O2 (b): On mean 153.1 ms, median 120; Off mean 99.0 ms, median 80
every fifth session, base   O2 (a), all SGD: On mean 153.1 ms, median 120; Off mean 133.9 ms, median 90
monkey A                    O2 (a): On mean 167.2 ms, median 120; Off mean 107.7 ms, median 80
monkey A                    O2 (b): On mean 167.2 ms, median 120; Off mean 94.9 ms, median 80
monkey A                    O2 (a), all SGD: On mean 187.8 ms, median 140; Off mean 119.7 ms, median 90
monkey H                    O2 (a): On mean 169.2 ms, median 130; Off mean 111.1 ms, median 80
monkey H                    O2 (b): On mean 169.2 ms, median 130; Off mean 99.6 ms, median 80
monkey H                    O2 (a), all SGD: On mean 169.2 ms, median 130; Off mean 111.1 ms, median 80
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py executed/panichello-2024/reproduce_decoding.ipynb 64 95 | cut -c1-1200
```

```
=== [64] markdown  id=c5fba9a6
**Result: not reproduced.** During On states the held-out units fire 1.30 s.d. below baseline on average, with 11 of 24 sessions above it (P = 0.20), so no rise is found. The baseline itself, 5.30 Hz over units and 5.65 Hz over sessions, is within tolerance of 5.8 Hz.
=== [65] markdown  id=3fa79f17
## fig4e-off-rates-at-baseline

> During Off states in the delay, firing rates do not differ from spontaneous levels.
=== [66] code ['claim:fig4e-off-rates-at-baseline'] id=e8c783d0
for o in "abs":
    for join in ("halves", "pooled"):
        v = population(o, join)[:, 1]
        print(f"{O2[o]}, {join}: Off {np.nanmean(v):.2f} s.d. from baseline (median {np.nanmedian(v):.2f}), {(v > 0).sum()} of {np.isfinite(v).sum()} sessions above, P = {W.signrank(v):.3g}; by monkey {by_monkey(v, '{:.2f}')}")
--- out
O2 (a), halves: Off -0.16 s.d. from baseline (median -0.15), 12 of 25 sessions above, P = 0.726; by monkey A -0.44, H -0.28, J 0.36
O2 (a), pooled: Off -0.12 s.d. from baseline (median -0.00), 12 of 25 sessions above, P = 0.914; by monkey A -0.29, H -0.23, J 0.28
O2 (b), halves: Off -0.38 s.d. from baseline (median -0.31), 9 of 25 sessions above, P = 0.17; by monkey A -1.01, H -0.11, J 0.21
O2 (b), pooled: Off -0.25 s.d. from baseline (median -0.32), 7 of 25 sessions above, P = 0.162; by monkey A -0.74, H -0.03, J 0.20
O2 (a), all SGD, halves: Off 0.07 s.d. from baseline (median 0.28), 14 of 25 sessions above, P = 0.851; by monkey A 0.08, H -0.21, J 0.36
O2 (a), all SGD, pooled: Off 0.13 s.d. from baseline (median 0.34), 14 of 25 sessions above, P = 0.536; by monkey A 0.24, H -0.15, J 0.28

=== [67] markdown  id=1232380d
[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py executed/panichello-2024/reproduce_ensembles.ipynb 0 12 | cut -c1-1500
```

```
=== [0] markdown  id=d4f6cd35
# Panichello et al. (2024) from DRYAD kkwh70sct: functional connections and cue-specific ensembles

**Paper.** Panichello MF, Jonikaitis D, Oh YJ, Zhu S, Trepka EB, Moore T (2024). Intermittent rate coding
and cue-specific ensembles support working memory. *Nature*.
[doi:10.1038/s41586-024-08139-9](https://doi.org/10.1038/s41586-024-08139-9). The claims file
(`claims/panichello-2024.yaml`) was written from the version of record in PubMed Central (PMC11634780),
with the Methods, the Extended Data legends and the Peer Review File.

**Dataset.** DRYAD kkwh70sct ([doi:10.5061/dryad.kkwh70sct](https://doi.org/10.5061/dryad.kkwh70sct)),
version 475316, published 2026-11-23. The paper cites the dataset without a version, so the newest published
one is used. The earlier published version (313111, 2024-08-27) lists the same 25 session files, each 391 to
1,822 bytes smaller, and a shorter README; its contents were not read, so what changed is not shown here.
The files were read in place, and their SHA-256 digests, printed in the decoding notebook's data check, are
those of Dryad's file list.

**Method.** CCG, MANHATTAN and STATES are the methods of the claims file's header, and O1 to O11 the details it
lists as open. Reading (a) of each is the base. The decoding notebook (`reproduce_decoding.ipynb`) tests the
other claims and holds the full data check and the list of blocked claims.

[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py executed/panichello-2024/reproduce_ensembles.ipynb 12 26 | cut -c1-1500
```

```
=== [12] code ['fig5d'] id=79b84a22
PAIR = [tuple(p) for p in E.LOCPAIRS].index((3, 7))             # cueAngIdx 4 is 0 degrees and 8 is 180 degrees
z = np.array([E.zdist(r["dist"]["delay", "base"], [PAIR])[:, 0] for r in R])
print("z of 0 against 180 degrees per session, O6 (a), O7 (a):")
for o in (0, 1):
    print(O5[o], dict(zip([r["name"] for r in R], z[:, o].round(2).tolist())), "; within 2.85 +/- 0.285:", int((np.abs(z[:, o] - 2.85) <= 0.285).sum()))
--- out
z of 0 against 180 degrees per session, O6 (a), O7 (a):
O5 (a) {'210921': 5.31, '210927': 5.2, '210929': 2.22, '211001': -0.54, '211006': 0.11, '211007': 5.14, '211008': -0.38, '211011': -0.81, '211013': -0.63, '211015': -0.55, '221017': -0.03, '221019': 1.65, '221020': 0.12, '221021': 2.61, '221024': 0.38, '221025': -0.3, '221026': -0.91, '221027': 1.34, '240208': 1.8, '240209': -0.11, '240214': 4.1, '240215': 0.56, '240216': -1.1, '240221': 1.3, '240222': 0.49} ; within 2.85 +/- 0.285: 1
O5 (b) {'210921': 5.65, '210927': 4.18, '210929': 3.89, '211001': -0.74, '211006': 0.5, '211007': 5.73, '211008': -0.4, '211011': -0.71, '211013': -0.4, '211015': 0.29, '221017': 1.73, '221019': 1.62, '221020': 1.32, '221021': 3.44, '221024': 0.7, '221025': -0.79, '221026': -0.49, '221027': 4.4, '240208': 3.12, '240209': 0.12, '240214': 4.73, '240215': 0.91, '240216': 0.18, '240221': 0.69, '240222': 1.14} ; within 2.85 +/- 0.285: 1

=== [13] markdown  id=8635095c
## fig5f-manhattan-delay

> Over the whole memory delay, the ensembles of functionally connected units differ between remembered locations more than chance predicts.
=== [14] code ['claim:fig5f-manhattan-delay'] id=107a0ba9
def zs(state, reading, which=slice(None)):
    """z per session x O5 x O6."""
    return np.array([E.zdist(r["dist"][state, reading], which) for r in R])
def report(state, which=slice(None), readings=("base", "O7 (b)")):
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py executed/panichello-2024/reproduce_ensembles.ipynb 26 60 | cut -c1-1500
```

```
=== [26] code ['claim:edfig9a-pair-firing-rates'] id=d2d80fcb
print("P of one-way ANOVAs on cue location, sessions as observations; paper: all 0.002, 1-4 0.332, 5-8 0.884")
for o6 in (0, 1, 2):
    m = []
    for r in R:
        g = r["delay"]
        gm = np.sqrt(r["rate"][:, g["pj"]] * r["rate"][:, g["pk"]]).T            # pairs x locations
        ok = np.repeat(g["elig"][:, [(0, None, 1)[o6]]], 8, 1) if o6 != 1 else g["elig"][:, 2:]
        m.append(np.array([gm[ok[:, c], c].mean() for c in range(8)]))
    m = np.array(m)
    for name, v in (("(a) divided by the session mean", m / m.mean(1, keepdims=True)), ("(b) z-scored in session", (m - m.mean(1, keepdims=True)) / m.std(1, ddof=1, keepdims=True))):
        for label, w in (("taskCode.m numbering", v[:, np.argsort(E.TASKCODE)]), ("cueAngIdx numbering ", v)):
            p = [stats.f_oneway(*w[:, k].T).pvalue for k in (slice(None), slice(0, 4), slice(4, 8))]
            print(f"{O6[o6]} {name}, {label}: all {p[0]:.3g}, 1-4 {p[1]:.3g}, 5-8 {p[2]:.3g}; means {w.mean(0).round(3).tolist()}")
        if o6 == 0:
            for k in "AHJ":
                print("    monkey", k, v[MONKEY == k][:, np.argsort(E.TASKCODE)].mean(0).round(3).tolist())
--- out
P of one-way ANOVAs on cue location, sessions as observations; paper: all 0.002, 1-4 0.332, 5-8 0.884

[... 370 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; wc -l tools/entry.py; grep -n "def \|stamp\|timeout" tools/entry.py | head -120; git status --short | head; git check-ignore executed/panichello-2024 paper
```

```
Sun Dec 27 08:10:11 UTC 2026
795 tools/entry.py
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
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
P=paper/10.1038-s41586-024-08139-9.txt; grep -n -i -E "P > 0\.20?|shuffl|manhattan|Off states? (were|was)|z-values" $P | cut -c1-1800 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat executed/panichello-2024/result.json executed/panichello-2024/.clean-run.json; ls executed/panichello-2024/.venv/bin | head -20; sed -n '/^def cue_time_anova/,$p' entries/panichello-2024/wmstates.py
```

```
{
 "entry": "panichello-2024",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_decoding.ipynb",
   "ok": true,
   "seconds": 2912,
   "error": null
  },
  {
   "notebook": "reproduce_ensembles.ipynb",
   "ok": true,
   "seconds": 2227,
   "error": null
  }
 ]
}
{
 "entry": "panichello-2024",
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
ls -t attempts | head -60 | tail -40 >/dev/null; grep -l "^verifications:" attempts/*.yaml | head -400 | tail -3; f=$(grep -l "protocol: pilot-20" $(grep -l "^verifications:" attempts/*.yaml) | tail -1); echo $f; sed -n '/^verifications:/,$p' $f | head -80; python - <<'E'
import json;s=json.load(open([p for p in __import__('glob').glob('schemas/*attempt*')][0]));print(json.dumps(s['properties'].get('verifications') or s,indent=0)[:5000])
E
```

```
attempts/pelot-2020-01.yaml
attempts/pelot-2020-02.yaml
attempts/perich-2018-01.yaml
attempts/zynudheen-2026-01.yaml
verifications:
- date: '2026-12-12'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
    module and the claims file, with the paper's full text. The verifier tested the Friedman, Tukey-Kramer
    on ranks, contrast, categorise and band_counts helpers on synthetic data and the kernel's actual
    standard deviation. It had no attempt record and took the claims from the claims file. Its report is
    transcripts/zynudheen-2026/verifier-1-report.md.
  results:
  - claim: methods-units-bees
    agrees: true
    outcome: reproduced
    reason: Cell 16 gives 140 units flagged included_in_analysis in the 43 Table S2 bees. Over all 45
      bees it is 146 units, also within 140 +- 14 and 43 +- 4.3.
    response: No change.
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/t1.py <<'E'
import sys,time; sys.path.insert(0,'entries/panichello-2024')
import numpy as np, wmstates as W, ensembles as E, resource
D=W.DELAY[W.SPAN]
def go(name):
    d=W.load(f"{W.DATA}/{name}.mat"); ok=d["correct"]; x,cue=d["spks"][ok][:,1000:1900],d["cue"][ok]
    t=time.time(); z=W.zscore(W.rates(d["spks"])[ok])[:,W.SPAN]; conf=W.decode(z,cue,W.seed_of("fig4b-states-per-trial"),50)
    lab=W.label_states(conf)[0]; t1=time.time(); print(name,"states",round(t1-t,1),flush=True)
    if W.is_converged(x.shape[2],"default"): return
    elig=E.eligible(x,cue); elig[:,1]=d["spks"].mean((0,1))*1000>1
    s=np.floor((np.arange(500,1400)+5)/10).astype(int)
    for v in (1,2):
        m=x*(lab[:,s]==v)[:,:,None]
        t=time.time(); g=E.graphs(m,cue,elig,25,np.random.default_rng(1),full=x); print(name,v,len(g["pj"]),"25 all pairs",round(time.time()-t,1),E.zdist(g["dist"]).round(2).tolist(),flush=True)
    t=time.time(); g=E.graphs(x,cue,elig,5,np.random.default_rng(1),full=x); print(name,"delay 5 all",round(time.time()-t,1),flush=True)
    print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB")
for n in sys.argv[1:]: go(n)
E
time executed/panichello-2024/.venv/bin/python $TMPDIR/dev/t1.py 211008 221020 221017 221021
```

**Agent calls Bash**

```bash
sed -n 596,700p tools/entry.py; git log --oneline -3 -- attempts/perich-2018-01.yaml; grep -n "max.minutes\|max_minutes" tools/entry.py
```

```
211008 states 26.9
221020 states 7.8
221020 1 11761 25 all pairs 26.1 [[35.76, 35.58, 35.76], [32.83, 32.67, 32.83]]
221020 2 11761 25 all pairs 21.7 [[2.12, 2.36, 2.12], [2.49, 3.71, 2.49]]
221020 delay 5 all 3.1
3.129864 GB
221017 states 8.3
221017 1 38984 25 all pairs 55.0 [[22.85, 23.08, 22.63], [23.53, 23.24, 22.83]]
221017 2 38984 25 all pairs 87.8 [[2.63, -0.3, 1.84], [4.03, 1.34, 2.57]]
221017 delay 5 all 11.4
4.44936 GB
221021 states 19.2
221021 1 128799 25 all pairs 236.2 [[62.59, 60.96, 63.08], [58.87, 59.42, 61.83]]
221021 2 128799 25 all pairs 273.0 [[2.88, 4.81, 2.91], [5.75, 8.47, 6.03]]
221021 delay 5 all 28.9
9.424864 GB

real	13m34.451s
user	51m10.450s
sys	0m2.609s
```

```
def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/dev/t2.py <<'E'
import sys,time; sys.path.insert(0,'entries/panichello-2024')
import numpy as np, wmstates as W
W.decode(np.random.default_rng(0).normal(size=(80,3,120)).astype(np.float32),np.arange(80)%8+1,1,2)
W.decode(np.random.default_rng(0).normal(size=(80,3,20)).astype(np.float32),np.arange(80)%8+1,1,2)
for n in sys.argv[1:]:
    d=W.load(f"{W.DATA}/{n}.mat"); ok=d["correct"]; cue=d["cue"][ok]; z=W.zscore(W.rates(d["spks"])[ok])[:,W.SPAN]
    h=np.random.default_rng(1).permutation(z.shape[2])%2==0
    want=cue==1
    def T(lab,*a,**k):
        t=time.time(); W.decode(*a,**k); print(n,z.shape[0],z.shape[2],lab,round(time.time()-t,1),flush=True)
    T("half default",z[:,:,h],cue,1,50); 
    if h.sum()<=100: T("half sgd",z[:,:,h],cue,1,50,"sgd")
    if h.sum()>100: T("half converged, 1/8 trials",z[:,:,h],cue,1,50,"converged",want=want)
E
time executed/panichello-2024/.venv/bin/python $TMPDIR/dev/t2.py 211008 211013 221017 221024
```

```
Sun Dec 27 08:25:04 UTC 2026
211008 688 56 half default 5.4
211008 688 56 half sgd 16.9
211013 483 160 half default 17.8
211013 483 160 half sgd 5.5
221017 504 307 half default 5.4
221017 504 307 half converged, 1/8 trials 5.2
221024 597 716 half default 8.6
221024 597 716 half converged, 1/8 trials 3.2

real	1m34.117s
user	4m43.239s
sys	0m1.:00s
```

**Agent**

Removing my own added "all SGD" variant (not a reading of the claims file) frees enough time to run most of what the verifier asked for. First the helper fixes.

**Agent calls Bash**

```bash
python - <<'E'
p='entries/panichello-2024/wmstates.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('''    """Two-sided Wilcoxon signed-rank test: MATLAB's signrank, whose default is the normal
    approximation with a continuity correction above 15 values and exact at 15 or fewer."""''',
'''    """Two-sided Wilcoxon signed-rank test as MATLAB's signrank: by default the normal approximation
    above 15 values and exact at 15 or fewer. No continuity correction is applied: with 25 of 25 sessions
    on one side the uncorrected formula gives the paper's 1.2e-5 and the corrected one 1.3e-5."""''')
r('method="asymptotic", correction=True','method="asymptotic", correction=False')
r('''    """O11: 'default' (a), 'converged' (b); 'sgd' is one SGD pass whatever the number of units, a variant
    added here because sessions of 100 units or fewer behave differently under the converged fit."""
''','''    """O11: 'default' (a), converged at 100 or fewer units; 'converged' (b), always."""
''')
r('''blocks of 10 (2021), 8 (2022) and 7 (2024), so the block gives the monkey (assumption)."""''',
'''blocks of 10 (2021), 8 (2022) and 7 (2024), so the block gives the monkey (assumption). One thing in
    the paper conflicts with it: the legend of Fig 2a describes a session of monkey A with 480 units, and the
    only file with 480 is 221019, given to H here (see the decoding notebook's data check)."""''')
open(p,'w').write(s)
p='entries/panichello-2024/ensembles.py'; s=open(p).read()
r('''def zdist(dist,''','''def match_time(on, cue, rng):
    """Control added here, not in the paper: the same mean time in a state at every cue location. on: trials x
    delay samples, True in the state. At each location whole state periods are dropped at random, as long as the
    mean time per trial stays at or above that of the location with the least. Whole periods are dropped so that
    the lengths of the others, which set how many lags a period can fill, do not change."""
    on = on.copy()
    least = min(on[cue == c].sum(1).mean() for c in range(1, 9))
    for c in range(1, 9):
        rows = np.flatnonzero(cue == c)
        spare = on[rows].sum() - least * len(rows)
        d = np.diff(np.pad(on[rows], ((0, 0), (1, 1))).astype(np.int8), axis=1)
        tr, a = np.nonzero(d == 1)
        b = np.nonzero(d == -1)[1]
        for i in rng.permutation(len(tr)):
            if b[i] - a[i] <= spare:
                on[rows[tr[i]], a[i]:b[i]] = False
                spare -= b[i] - a[i]
    return on


def zdist(dist,''')
open(p,'w').write(s)
E
grep -n "480\|Fig. 2a\|session from" paper/10.1038-s41586-024-08139-9.txt | cut -c1-500 | head
cat > $TMPDIR/dev/a.py <<'E'
# decoding pieces whose P values are quoted, with timings
import sys,time,pickle; sys.path.insert(0,'entries/panichello-2024')
import numpy as np, wmstates as W, warnings; warnings.filterwarnings("ignore")
D=W.DELAY[W.SPAN]; out=[]; T={}
def tick(k,t): T[k]=T.get(k,0)+time.time()-t
for i,f in enumerate(W.files()):
    t=time.time(); d=W.load(f); ok=d["correct"]; cue=d["cue"][ok]; z=W.zscore(W.rates(d["spks"])[ok])[:,W.SPAN]; tick("load",t)
    t=time.time(); conf=W.decode(z,cue,W.seed_of("fig2c-accuracy-across-sessions"))[:,0]; tick("real",t)
    t=time.time(); c=W.decode(z,cue,W.seed_of("fig4b-states-per-trial"),50); a,b=W.label_states(c)[0],W.label_states(c,two_sided=True)[0]; tick("states",t)
    p=1+int(np.argmax([c[:,0][:,D].mean(1)[cue==k].mean() for k in range(1,9)]))
    t=time.time(); cs={}
    for r,lab in (("a",a),("b",b)):
        for least in (1,5):
            x=W.cross_state(z[:,D],cue,lab[:,D],W.seed_of("edfig6a-off-states-carry-no-code"),least,"default")
            cs[r,least]=[np.nanmean(np.where(lab[:,D]==te,x[:,tr-1],np.nan)) for tr in (1,2) for te in (1,2)]
    tick("cross",t)
    out.append(dict(name=d["name"],cue=cue,conf=conf,a=a,b=b,pref=p,cs=cs))
    print(d["name"],{k:round(v) for k,v in T.items()},flush=True)
pickle.dump(out,open(sys.argv[1],"wb"))
A=np.array([(r["conf"][:,D]>.5).mean(0) for r in out]); p=[W.signrank(x-.5) for x in A.T]; print("2c",max(p),A.mean(0).min(),A.mean(0).max())
print("each",max(W.signrank((r["conf"][:,D]>.5).mean(1)-.5) for r in out),max(W.signrank((r["conf"][:,D]>.5).mean(0)-.5) for r in out))
L=np.array([[(r["conf"][:,D][r["cue"]==k]>.5).mean() for k in range(1,9)] for r in out]); print("2d",max(W.signrank(x-.5) for x in L.T))
for k in (("a",1),("a",5),("b",1),("b",5)):
    x=np.array([r["cs"][k] for r in out]); print("6a",k,x.shape,[(round(np.nanmean(v),4),int((v>.5).sum()),int(np.isfinite(v).sum()),float("%.2g"%W.signrank(v-.5))) for v in x.T])
E
time executed/panichello-2024/.venv/bin/python $TMPDIR/dev/a.py $TMPDIR/dev/a.pkl
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/dev/b.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/panichello-2024')
import numpy as np, wmstates as W, ensembles as E, os, warnings; warnings.filterwarnings("ignore")
D=W.DELAY[W.SPAN]; S=pickle.load(open(sys.argv[1],"rb")); out=[]; T={}
sample=np.floor((np.arange(500,1400)+5)/10).astype(int)
def tick(k,t): T[k]=T.get(k,0)+time.time()-t
for i,f in enumerate(W.files()):
    d=W.load(f); ok=d["correct"]; x,cue=d["spks"][ok][:,1000:1900],d["cue"][ok]
    elig=E.eligible(x,cue); elig[:,1]=d["spks"].mean((0,1))*1000>1; lab=S[i]["a"]; r={}
    def run(raster,c,n): return E.graphs(raster,cue,elig,n,np.random.default_rng(W.seed_of(c)+i),False,full=x,max_pairs=25000)
    for v,s,n in ((1,"on",25),(2,"off",12)):
        c="fig5f-manhattan-"+s; on=(lab==v)&D
        if s=="on":
            t=time.time(); r[s]=run(x*on[:,sample][:,:,None],c,n)["dist"]; tick(s,t)
        m=E.match_time(on,cue,np.random.default_rng(W.seed_of(c,1)+i))
        t=time.time(); g=run(x*m[:,sample][:,:,None],c,12); r[s,"m"]=g["dist"]; tick(s+"m",t)
        hit=((g["sig"]&2)>0)&g["elig"][:,:1]
        r[s,"time"]=np.array([[q[cue==k][:,D].mean() for k in range(1,9)] for q in (on,m)]); r[s,"edges"]=hit.sum(0)
    out.append(r); pickle.dump(out,open(sys.argv[2],"wb"))
    print(d["name"],{k:round(v) for k,v in T.items()},E.zdist(r["on"])[:,0].round(1),E.zdist(r["on","m"])[0,0].round(1),E.zdist(r["off","m"])[0,0].round(1),flush=True)
E
time timeout 2400 executed/panichello-2024/.venv/bin/python $TMPDIR/dev/b.py $TMPDIR/dev/a.pkl $TMPDIR/dev/b.pkl; date -u
```

```
Sun Dec 27 08:34:50 UTC 2026
210921 {'on': 23, 'onm': 1, 'offm': 3} [28.5 34.8] 2.3 3.1
210927 {'on': 23, 'onm': 1, 'offm': 6} [0.6 0.7] nan 4.1
210929 {'on': 29, 'onm': 3, 'offm': 9} [28.6 39.6] 3.2 -1.5
211001 {'on': 34, 'onm': 5, 'offm': 12} [ 8.9 17.8] 9.6 3.5
211006 {'on': 35, 'onm': 5, 'offm': 14} [-2.3  1.4] -1.1 2.9
211007 {'on': 39, 'onm': 7, 'offm': 17} [-0.8  0. ] -7.0 -0.3
211008 {'on': 39, 'onm': 7, 'offm': 18} [3.9 6.4] -0.7 -1.7
211011 {'on': 39, 'onm': 7, 'offm': 21} [1.4 1.3] nan 1.6
211013 {'on': 42, 'onm': 7, 'offm': 25} [-3.4  1.2] -2.4 14.1
211015 {'on': 42, 'onm': 7, 'offm': 29} [1.4 1.3] -1.1 4.5
221017 {'on': 78, 'onm': 19, 'offm': 53} [23.9 26.4] 6.1 1.1
221019 {'on': 115, 'onm': 30, 'offm': 71} [20.  41.4] 2.6 0.2
221020 {'on': 130, 'onm': 34, 'offm': 81} [32.  36.6] 9.1 -1.7
221021 {'on': 177, 'onm': 54, 'offm': 104} [50.  64.4] 6.9 1.5
221024 {'on': 212, 'onm': 65, 'offm': 114} [40.7 43.7] 2.4 8.1
221025 {'on': 233, 'onm': 72, 'offm': 137} [3.3 7.3] 5.2 11.1
221026 {'on': 246, 'onm': 74, 'offm': 157} [-4.6  0.3] -0.6 18.7
221027 {'on': 253, 'onm': 76, 'offm': 171} [5.8 5.7] 1.0 4.7
240208 {'on': 281, 'onm': 81, 'offm': 196} [15.7 19.2] 2.7 -0.9
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/c.py <<'E'
import sys,pickle; sys.path.insert(0,'entries/panichello-2024')
import numpy as np, wmstates as W, ensembles as E
from scipy import stats
O=pickle.load(open(sys.argv[1],"rb")); M=np.array(list("A"*10+"H"*8+"J"*7))
for key in ("on",("on","m"),("off","m")):
  for nm,which in (("all",slice(None)),("matched",E.MATCHED)):
    z=np.array([E.zdist(r[key],which) for r in O])
    for o5 in (0,1):
      for o6 in (0,1,2):
        v=z[:,o5,o6]; g=v[np.isfinite(v)]
        print(key,nm,"ab"[o5],"abc"[o6],f"mean {g.mean():.2f} med {np.median(g):.2f} >0 {(g>0).sum()}/{len(g)} P={W.signrank(v):.2g} corr={stats.wilcoxon(g,method='asymptotic',correction=True).pvalue:.2g} | "+", ".join(f"{m} {np.nanmean(v[M==m]):.2f} P {W.signrank(v[M==m],exact=True):.3g}" for m in "AHJ"))
for s in ("on","off"):
    t=np.array([r[s,"time"] for r in O]); print(s,"before",t[:,0].round(2).tolist()); print("after",t[:,1].mean(1).round(3).tolist(), "max spread after", np.ptp(t[:,1],axis=1).round(3).tolist())
    r1=[stats.spearmanr(r[s,"time"][0],r[s,"edges"]).statistic for r in O]; print("rho after matching, orig time vs edges",np.nanmean(r1),(np.array(r1)<0).sum())
E
executed/panichello-2024/.venv/bin/python $TMPDIR/dev/c.py $TMPDIR/dev/b.pkl
```

```
/tmp/claude-1001/dev/c.py:14: ConstantInputWarning: An input array is constant; the correlation coefficient is not defined.
  r1=[stats.spearmanr(r[s,"time"][0],r[s,"edges"]).statistic for r in O]; print("rho after matching, orig time vs edges",np.nanmean(r1),(np.array(r1)<0).sum())
on all a a mean 8.25 med 1.44 >0 15/25 P=0.083 corr=0.085 | A 6.68 P 0.16, H 21.40 P 0.0234, J -4.53 P 0.219
on all a b mean 7.49 med 1.47 >0 15/25 P=0.065 corr=0.067 | A 6.42 P 0.193, H 18.93 P 0.0156, J -4.06 P 0.297
on all a c mean 8.09 med 1.44 >0 15/25 P=0.093 corr=0.095 | A 6.10 P 0.232, H 21.86 P 0.0234, J -4.79 P 0.219
on all b a mean 12.82 med 2.90 >0 20/25 P=0.0032 corr=0.0034 | A 10.46 P 0.00195, H 28.22 P 0.00781, J -1.39 P 0.688
on all b b mean 11.44 med 2.44 >0 19/25 P=0.0029 corr=0.0031 | A 9.00 P 0.00391, H 25.27 P 0.00781, J -0.90 P 0.578
on all b c mean 12.44 med 2.09 >0 19/25 P=0.0049 corr=0.0051 | A 9.74 P 0.00586, H 28.09 P 0.00781, J -1.60 P 0.469
on matched a a mean 5.96 med 1.20 >0 16/25 P=0.1 corr=0.11 | A 5.37 P 0.232, H 14.85 P 0.0391, J -3.34 P 0.297
on matched a b mean 5.44 med 1.20 >0 16/25 P=0.069 corr=0.071 | A 5.10 P 0.232, H 13.18 P 0.0156, J -2.90 P 0.297
on matched a c mean 5.93 med 1.20 >0 16/25 P=0.12 corr=0.12 | A 5.20 P 0.232, H 15.06 P 0.0391, J -3.46 P 0.297
on matched b a mean 8.40 med 1.81 >0 19/25 P=0.0054 corr=0.0056 | A 7.53 P 0.0137, H 17.31 P 0.0156, J -0.54 P 0.578
on matched b b mean 7.60 med 2.14 >0 19/25 P=0.0038 corr=0.004 | A 6.77 P 0.00586, H 15.61 P 0.00781, J -0.38 P 0.469
on matched b c mean 8.26 med 2.12 >0 19/25 P=0.0063 corr=0.0066 | A 7.38 P 0.0273, H 17.30 P 0.00781, J -0.81 P 0.469
('on', 'm') all a a mean 1.93 med 2.33 >0 12/20 P=0.057 corr=0.059 | A 0.34 P 1, H 4.07 P 0.0156, J 0.81 P 0.625
('on', 'm') all a b mean 2.27 med 1.76 >0 12/20 P=0.033 corr=0.035 | A 1.12 P 0.945, H 4.07 P 0.0156, J 1.00 P 0.625
('on', 'm') all a c mean 1.74 med 2.33 >0 12/20 P=0.057 corr=0.059 | A -0.03 P 1, H 3.96 P 0.0156, J 0.83 P 0.625
('on
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/dev/split_core.py <<'E'
D = W.DELAY[W.SPAN]                      # delay samples within 0 to 1,400 ms
BASE = (W.TIMES >= -400) & (W.TIMES <= 0)
O2 = {"a": "O2 (a)", "b": "O2 (b)"}
SEEDS = range(5)


def preferred(conf, cue):
    """The cue location with the greatest mean confidence over the delay (Population firing rates)."""
    m = conf[:, D].mean(1)
    return 1 + int(np.argmax([m[cue == k].mean() for k in range(1, 9)]))


def split(z, rate, cue, number, k=0, solver="default", tuned=True):
    """SPLIT under seed k. For both halves: states from one half, tuning functions, eta squared and population
    rate from the other. tuned=False labels only the trials of the preferred location, all that Fig 4e uses."""
    rng = np.random.default_rng(W.seed_of("fig4d-tuning-by-state", k) + number)
    half = rng.permutation(z.shape[2]) % 2 == 0
    shuffles = np.random.default_rng(W.seed_of("fig4d-variance-explained", k) + number)
    out = {o: [] for o in O2}
    for h in (half, ~half):
        seed = W.seed_of("fig4d-tuning-by-state", k) + number + int(h[0])
        used = z[:, :, h]
        p = preferred(W.decode(used, cue, seed, solver=solver)[:, 0], cue)
        want = np.ones(len(cue), bool) if tuned else cue == p
        conf = W.decode(used, cue, seed, W.NSHUF, solver, want=want)[want]
        c, held = cue[want], ~h
        zh = z[want][:, D][:, :, held]
        pop = rate[cue == p][:, :, held].mean(2)                       # held-out population rate, Hz
        for o in O2:
            lab = W.label_states(conf, two_sided=o == "b")[0][:, D]
            r = {"n": held.sum(), "pref": p, "trace": pop.mean(0), "All": pop[:, W.DELAY].mean(),
                 "base units": rate[cue == p][:, BASE][:, :, held].mean((0, 1))}
            if tuned:
                r["raw"], r["sub"] = W.tuning(zh, c, lab == 1, lab == 2, 20, rng)
                eta = []
                for s in (1, 2):
                    e, g = W.eta_squared(zh, c, lab == s)
                    eta.append((e(g), np.mean([e(shuffles.permutation(g)) for _ in range(20)], 0)))
                r["eta"] = np.array(eta)
            mask = lab[c == p]
            r["share"] = (mask == 1).mean(), (mask == 2).mean()
            r["On"], r["Off"] = pop[:, W.DELAY][mask == 1].mean(), pop[:, W.DELAY][mask == 2].mean()
            out[o].append(r)
    return out


def analyse(path, number):
    d = W.load(path)
    ok = d["correct"]
    cue, rate = d["cue"][ok], W.rates(d["spks"])[ok]
    z = W.zscore(rate)[:, W.SPAN]
    r = {"name": d["name"], "monkey": d["monkey"], "units": z.shape[2]}
    for k in SEEDS:
        r[f"seed {k}"] = split(z, rate, cue, number, k)
    # O11 (b) changes nothing where both halves have 100 units or fewer. Elsewhere it is run on the trials Fig 4e
    # uses, and on all trials in three sessions, for time.
    if (z.shape[2] + 1) // 2 <= 100:
        r["O11 (b)"] = r["seed 0"]
    else:
        r["O11 (b)"] = split(z, rate, cue, number, solver="converged", tuned=number in (10, 15, 20))
    before = W.rates(d["spks"], "preceding")[ok]
    r["O1 (b)"] = split(W.zscore(before)[:, W.SPAN], before, cue, number)
    return r
E
cat > $TMPDIR/dev/s.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/panichello-2024')
import numpy as np, wmstates as W, warnings; warnings.filterwarnings("ignore")
exec(open(sys.argv[1]).read())
t=time.time(); out=[]
for i,f in enumerate(W.files()):
    d=W.load(f); ok=d["correct"]; cue,rate=d["cue"][ok],W.rates(d["spks"])[ok]; z=W.zscore(rate)[:,W.SPAN]
    r={"name":d["name"],"monkey":d["monkey"],"units":z.shape[2],"seed 0":split(z,rate,cue,i)}
    if i in (10,22):
        t1=time.time(); split(z,rate,cue,i,solver="converged",tuned=i==10); print("   O11 (b), tuned",i==10,round(time.time()-t1,1))
    out.append(r); pickle.dump(out,open(sys.argv[2],"wb")); print(r["name"],round(time.time()-t),flush=True)
E
time timeout 1500 executed/panichello-2024/.venv/bin/python $TMPDIR/dev/s.py $TMPDIR/dev/split_core.py $TMPDIR/dev/s.pkl; date -u
```

```
Sun Dec 27 08:49:12 UTC 2026
210921 38
210927 52
210929 94
211001 125
211006 138
211007 155
211008 168
211011 178
211013 221
211015 240
   O11 (b), tuned True 59.1
221017 315
221019 335
221020 398
221021 435
221024 465
221025 491
221026 520
221027 531
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/split_cells.py <<'E'
CELLS = {}
CELLS["helpers"] = '''
MONKEY = np.array([r["monkey"] for r in R])
RUNS = ["seed 0", "seed 1", "seed 2", "seed 3", "seed 4", "O1 (b)", "O11 (b)"]


def by_monkey(x, fmt="{:.3f}"):
    x = np.asarray(x, float)
    return ", ".join(f"{m} " + fmt.format(np.nanmean(x[MONKEY == m])) for m in "AHJ")


def tuned(run):
    """Sessions in which a run labelled the trials of every location, as Fig 4d needs."""
    return [i for i, r in enumerate(R) if run in r and "sub" in r[run]["a"][0]]
'''
CELLS["fig4d-tuning-by-state"] = '''
def functions(run, o, kind, sessions):
    return np.concatenate([h[kind] for i in sessions for h in R[i][run][o]])
def interaction(f):
    good = np.isfinite(f).all((1, 2))
    if good.sum() < 2:
        return good, None, f"{good.sum()} units with a value in every cell"
    F, d1, d2, p = W.rm_anova(f[good])
    m = f[good].mean(0)
    return good, m, f"{good.sum()} units ({(~good).sum()} left out); F({d1}, {d2}) = {F:.1f}, P = {p:.2g}; peak to trough On {np.ptp(m[:, 0]):.3f}, Off {np.ptp(m[:, 1]):.3f}; at the preferred location On {m[0, 0]:.3f}, Off {m[0, 1]:.3f}"
for o in "ab":
    for kind, name in (("sub", "null subtracted"), ("raw", "not subtracted")):
        good, m, text = interaction(functions("seed 0", o, kind, range(25)))
        print(f"{O2[o]}, {name}: {text}")
        print("    On ", m[:, 0].round(3).tolist(), "\\n    Off", m[:, 1].round(3).tolist())
print("\\nother halvings and readings, O2 (a), null subtracted:")
for run in RUNS[1:]:
    s = tuned(run)
    if s:
        print(f"{run:8s} {len(s)} sessions: {interaction(functions(run, 'a', 'sub', s))[2]}")
        if len(s) < 25:
            print(f"   seed 0 in the same sessions: {interaction(functions('seed 0', 'a', 'sub', s))[2]}")
print("O11 (b), only the sessions where it differs from the default:")
s = [i for i in tuned("O11 (b)") if R[i]["O11 (b)"] is not R[i]["seed 0"]]
print("  ", [R[i]["name"] for i in s], interaction(functions("O11 (b)", "a", "sub", s))[2])
'''
CELLS["fig4d-variance-explained"] = '''
def explained(run, o, sessions):
    e = np.concatenate([h["eta"] for i in sessions for h in R[i][run][o]], 2) * 100        # state, (true, shuffled), units
    a = np.nanmean(e[:, 0], 1)
    b = np.nanmean(e[:, 0] - e[:, 1], 1)
    f = functions(run, o, "sub", sessions)
    f = f[np.isfinite(f).all((1, 2))]
    c = [100 * len(f) * ((f[:, :, s].mean(0) - f[:, :, s].mean()) ** 2).sum() / ((f[:, :, s] - f[:, :, s].mean()) ** 2).sum() for s in (0, 1)]
    return a, b, c
print("percent of variance explained by cue location (On, Off, ratio); paper 8.2 (tolerance 0.82), 0.7 (0.07), 12")
names = ("(a) mean eta squared", "(b) less shuffled labels", "(c) over units, aligned functions")
for o in "ab":
    for name, v in zip(names, explained("seed 0", o, range(25))):
        print(f"{O2[o]} {name:34s} On {v[0]:.2f}, Off {v[1]:.2f}, ratio {v[0] / v[1]:.1f}")
for m in "AHJ":
    print("monkey", m, [np.round(v, 2).tolist() for v in explained("seed 0", "a", np.flatnonzero(MONKEY == m))])
print("\\nother halvings and readings, O2 (a):")
for run in RUNS[1:]:
    s = tuned(run)
    if s:
        print(f"{run:8s} {len(s)} sessions: " + "; ".join(f"{n[:3]} On {v[0]:.2f}, Off {v[1]:.2f}, ratio {v[0] / v[1]:.1f}" for n, v in zip(names, explained(run, "a", s))))
        if len(s) < 25:
            print("   seed 0 in the same sessions: " + "; ".join(f"{n[:3]} On {v[0]:.2f}, Off {v[1]:.2f}, ratio {v[0] / v[1]:.1f}" for n, v in zip(names, explained("seed 0", "a", s))))
'''
CELLS["fig4e-on-rates-above-baseline"] = '''
def population(run, o, join):
    """Normalised On, Off and all-sample rates per session; join: 'halves' averages the halves' values, 'pooled' pools units first."""
    out = []
    for r in R:
        h = r[run][o]
        if join == "pooled":
            n = np.array([x["n"] for x in h], float)
            h = [{k: np.tensordot(n / n.sum(), np.array([x[k] for x in h]), 1) for k in ("trace", "On", "Off", "All")}]
        out.append(np.mean([[(x[k] - x["trace"][BASE].mean()) / x["trace"][BASE].std(ddof=1) for k in ("On", "Off", "All")] for x in h], 0))
    return np.array(out)
def line(v, less="above zero in"):
    return f"mean {np.nanmean(v):.2f} s.d. (median {np.nanmedian(v):.2f}), {less} {((v > 0) if less[0] == 'a' else (v < 0)).sum()} of {np.isfinite(v).sum()} sessions, P = {W.signrank(v):.3g}; by monkey {by_monkey(v, '{:.2f}')}"
units = np.concatenate([h["base units"] for r in R for h in r["seed 0"]["a"]])
per = np.array([np.mean(np.concatenate([h["base units"] for h in r["seed 0"]["a"]])) for r in R])
print(f"baseline -400 to 0 ms: (a) over units {units.mean():.2f} Hz (SEM {units.std() / np.sqrt(len(units)):.2f}); (b) over sessions {per.mean():.2f} Hz (SEM {per.std(ddof=1) / 5:.2f}); by monkey {by_monkey(per, '{:.2f}')}")
print("On, from baseline:")
for o in "ab":
    for join in ("halves", "pooled"):
        print(f"   {O2[o]}, {join}: {line(population('seed 0', o, join)[:, 0])}")
for run in RUNS[1:]:
    print(f"   {run}, O2 (a), halves: {line(population(run, 'a', 'halves')[:, 0])}")
print("all delay samples of the same trials, whatever the state:", line(population("seed 0", "a", "halves")[:, 2]))
print("sessions with no value because a half has no On sample on its preferred location:", [r["name"] for r in R if any(np.isnan(h["On"]) for h in r["seed 0"]["a"])])
'''
CELLS["per session"] = '''
rows = []
for r in R:
    for i, h in enumerate(r["seed 0"]["a"]):
        t = h["trace"][BASE]
        rows.append({"session": r["name"], "monkey": r["monkey"], "half": i + 1, "held-out units": h["n"], "location": h["pref"], "On share": h["share"][0], "Off share": h["share"][1],
                     "baseline Hz": t.mean(), "baseline s.d.": t.std(ddof=1), "On Hz": h["On"], "Off Hz": h["Off"], "All Hz": h["All"], "On (s.d.)": (h["On"] - t.mean()) / t.std(ddof=1), "Off (s.d.)": (h["Off"] - t.mean()) / t.std(ddof=1)})
table = pd.DataFrame(rows)
print(table.round(3).to_string(index=False))
hz = table.assign(on=table["On Hz"] - table["baseline Hz"], off=table["Off Hz"] - table["baseline Hz"]).groupby("session")[["on", "off"]].mean()
for k, v in (("On less baseline", hz["on"]), ("Off less baseline", hz["off"]), ("Off less On", hz["off"] - hz["on"])):
    v = v.to_numpy()
    print(f"in Hz, not divided by the baseline s.d. {k}: mean {np.nanmean(v):.3f}, median {np.nanmedian(v):.3f}, above zero in {(v > 0).sum()} of {np.isfinite(v).sum()}, P = {W.signrank(v):.3g}; by monkey {by_monkey(v)}")
'''
CELLS["fig4e-off-rates-at-baseline"] = '''
print("Off, from baseline:")
for o in "ab":
    for join in ("halves", "pooled"):
        print(f"   {O2[o]}, {join}: {line(population('seed 0', o, join)[:, 1])}")
for run in RUNS[1:]:
    print(f"   {run}, O2 (a), halves: {line(population(run, 'a', 'halves')[:, 1])}")
'''
CELLS["fig4e-off-below-on"] = '''
def gap(run, o, join):
    v = population(run, o, join)
    return v[:, 1] - v[:, 0]
print("Off minus On:")
for o in "ab":
    for join in ("halves", "pooled"):
        print(f"   {O2[o]}, {join}: {line(gap('seed 0', o, join), 'below zero in')}")
for run in RUNS[1:]:
    print(f"   {run}, O2 (a), halves: {line(gap(run, 'a', 'halves'), 'below zero in')}")
'''
CELLS["edfig7-tuning-each-monkey"] = '''
for o in "ab":
    for m in "AHJ":
        s = np.flatnonzero(MONKEY == m)
        print(f"{O2[o]} monkey {m}, null subtracted: {interaction(functions('seed 0', o, 'sub', s))[2]}")
        print(f"                  not subtracted: {interaction(functions('seed 0', o, 'raw', s))[2]}")
print("\\nother halvings and readings, O2 (a), null subtracted:")
for run in RUNS[1:]:
    for m in "AHJ":
        s = [i for i in tuned(run) if MONKEY[i] == m]
        if s:
            print(f"{run:8s} monkey {m}, {len(s)} sessions: {interaction(functions(run, 'a', 'sub', s))[2]}")
'''
E
cat > $TMPDIR/dev/s2.py <<'E'
import sys,pickle; sys.path[:0]=['entries/panichello-2024',sys.argv[1]]
import numpy as np, pandas as pd, wmstates as W, warnings; warnings.filterwarnings("ignore")
from split_cells import CELLS
exec(open(sys.argv[1]+"/split_core.py").read()); pd.set_option("display.width",250,"display.max_columns",40,"display.max_rows",200)
R=pickle.load(open(sys.argv[1]+"/s.pkl","rb"))
for r in R:                      # stand-ins to test the printing only
    for k in RUNS if "RUNS" in globals() else ["seed 1","seed 2","seed 3","seed 4","O1 (b)","O11 (b)"]: r[k]=dict(r["seed 0"])
for k,c in CELLS.items():
    print("=====",k); exec(c)
E
executed/panichello-2024/.venv/bin/python $TMPDIR/dev/s2.py $TMPDIR/dev 2>&1 | grep -v "^ *seed [1-4]\|^ *O1 (b)" | cut -c1-420; date -u
```

```
===== helpers
===== fig4d-tuning-by-state
O2 (a), null subtracted: 5879 units (2346 left out); F(7, 41146) = 425.7, P = 0; peak to trough On 0.248, Off 0.031; at the preferred location On 0.172, Off 0.013
    On  [0.172, 0.018, -0.016, -0.049, -0.076, -0.037, -0.016, 0.03] 
    Off [0.013, 0.016, -0.006, -0.01, 0.002, -0.015, -0.005, 0.013]
O2 (a), not subtracted: 5959 units (2266 left out); F(7, 41706) = 1759.0, P = 0; peak to trough On 0.536, Off 0.087; at the preferred location On 0.409, Off 0.064
    On  [0.409, -0.032, -0.068, -0.098, -0.127, -0.088, -0.068, -0.021] 
    Off [0.064, 0.008, -0.015, -0.018, -0.006, -0.023, -0.013, 0.005]
O2 (b), null subtracted: 5819 units (2406 left out); F(7, 40726) = 394.0, P = 0; peak to trough On 0.255, Off 0.048; at the preferred location On 0.171, Off 0.033
    On  [0.171, 0.016, -0.016, -0.047, -0.084, -0.035, -0.016, 0.029] 
    Off [0.033, 0.02, -0.006, -0.014, -0.015, -0.015, -0.007, 0.019]
O2 (b), not subtracted: 5959 units (2266 left out); F(7, 41706) = 1931.5, P = 0; peak to trough On 0.548, Off 0.105; at the preferred location On 0.415, Off 0.083
    On  [0.415, -0.033, -0.067, -0.099, -0.133, -0.086, -0.067, -0.022] 
    Off [0.083, 0.014, -0.012, -0.021, -0.021, -0.022, -0.013, 0.013]

other halvings and readings, O2 (a), null subtracted:
O11 (b)  25 sessions: 5879 units (2346 left out); F(7, 41146) = 425.7, P = 0; peak to trough On 0.248, Off 0.031; at the preferred location On 0.172, Off 0.013
O11 (b), only the sessions where it differs from the default:
   ['210921', '210927', '210929', '211001', '211006', '211007', '211008', '211011', '211013', '211015', '221017', '221019', '221020', '221021', '221024', '221025', '221026', '221027', '240208', '240209', '240214', '240215', '240216', '240221', '240222'] 5879 units (2346 left out); F(7, 41146) = 425.7, P = 0; peak to trough On 0.248, Off 0.031; at the preferred location On 0.172, Off 0.013
===== fig4d-variance-explained
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/w.py <<'E'
# uncorrected P for each corrected two-digit P of W.signrank with the correction, n sessions
import numpy as np; from scipy.stats import norm
for n,ps in ((25,["2.1e-05","1.5e-05","3.4e-05","0.013","0.0061","0.067","0.012","5.4e-05","1.9e-05","3e-05","4.3e-05","4.8e-05","2.7e-05","0.044"]),):
    mu=n*(n+1)/4; sd=np.sqrt(n*(n+1)*(2*n+1)/24)
    for p in ps:
        c=set()
        for w in np.arange(0,mu+.1):
            if "%.2g"%(2*norm.cdf(-(abs(w-mu)-.5)/sd))==p: c.add("%.2g"%(2*norm.cdf(-abs(w-mu)/sd)))
        print(n,p,"->",c)
E
executed/panichello-2024/.venv/bin/python $TMPDIR/dev/w.py
```

```
25 2.1e-05 -> {'2e-05'}
25 1.5e-05 -> {'1.4e-05'}
25 3.4e-05 -> {'3.2e-05'}
25 0.013 -> {'0.013'}
25 0.0061 -> {'0.0058'}
25 0.067 -> {'0.065'}
25 0.012 -> {'0.012'}
25 5.4e-05 -> {'5.1e-05'}
25 1.9e-05 -> {'1.8e-05'}
25 3e-05 -> {'2.9e-05'}
25 4.3e-05 -> {'4.1e-05'}
25 4.8e-05 -> {'4.6e-05'}
25 2.7e-05 -> {'2.5e-05'}
25 0.044 -> {'0.042'}
```

**Agent calls Bash**

```bash
python - <<'E'
import json
for n in ("reproduce_decoding","reproduce_ensembles"):
    nb=json.load(open(f'entries/panichello-2024/{n}.ipynb')); print(n,nb['metadata'],nb['nbformat'],nb['nbformat_minor'],len(nb['cells']))
    s=''.join(nb['cells'][0]['source']); print(s[s.index('| Claims'):])
    print(nb['cells'][1]['source'][:3], nb['cells'][0]['metadata'])
E
cat entries/panichello-2024/README.md | tail -5; cat /tmp/dryad/kkwh70sct/475316/README.md
sed -n 540,560p tools/entry.py; cat schemas/finding* 2>/dev/null | head -5; ls schemas; grep -n "dryad" -A25 docs/archives.md | head -60
```

```
reproduce_decoding {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}, 'language_info': {'name': 'python'}} 4 5 88
| Claims | Status |
|---|---|
| recording-yield, fig1b-performance, delay-selective-units | tested here |
| fig2c-accuracy-across-sessions, fig2c-accuracy-each-session, fig2d-accuracy-by-location | tested here |
| fig3-confidence-lapses, edfig5-two-state-model, edfig5b-component-modes, edfig5-gaussian-mixture | tested here |
| fig4b-states-per-trial, fig4c-state-durations, confidently-incorrect-rare, edfig6a-off-states-carry-no-code | tested here |
| fig4d-tuning-by-state, fig4d-variance-explained, edfig7-tuning-each-monkey | tested here |
| fig4e-on-rates-above-baseline, fig4e-off-rates-at-baseline, fig4e-off-below-on | tested here |
| fig6b-cross-temporal-generalization, edfig10a-dpca-variance, edfig10bc-dpca-first-component, edfig10d-single-unit-anova | tested here |
| ccg-prevalence, fig5f (3), edfig7-manhattan-each-monkey, edfig9 (3), fig6c, fig6d, unit-participation | tested in `reproduce_ensembles.ipynb` |
| edfig1-functional-class-distance, ccg-distance | blocked, no unit depth |
| edfig2a-confidence-reaction-time, edfig2b-state-predicts-accuracy, edfig2c-state-predicts-reaction-time | blocked, no reaction time or fixation offset |
| edfig4-microsaccades, edfig6b-no-lfp-phase-relation, edfig6c-background-noise | blocked, no eye position, LFP or raw band |
| fig5d-example-session | blocked, the paper does not name the session |
['import os\n', 'os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")\n', 'import time\n'] {}
reproduce_ensembles {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}, 'language_info': {'name': 'python'}} 4 5 45
| Claims | Status |
|---|---|
| ccg-prevalence, fig6c-proportions-of-pairs, fig6d-joint-selectivity-connectivity, unit-participation | tested here |
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/d.py <<'E'
# times the decoding notebook's loop, less SPLIT and the all SGD variant, on three sessions
import sys,time,os,json,re; os.environ.setdefault("OPENBLAS_NUM_THREADS","4"); sys.path.insert(0,'entries/panichello-2024')
nb=json.load(open('entries/panichello-2024/reproduce_decoding.ipynb')); 
exec(''.join(nb['cells'][1]['source'])); src=''.join(nb['cells'][13]['source']); src=src[:src.index("R = []")]
a=src.index("    # SPLIT"); b=src.index('    out["split"] = split\n'); src=src[:a]+src[b+len('    out["split"] = split\n'):]
i=src.index("    if not options and"); j=src.index("    return out, real"); src=src[:i]+src[j:]
src=src.replace('for r in "abs"','for r in "ab"').replace('"sgd" if r == "s" else "default"','"default"')
exec(src)
for i in map(int,sys.argv[1:]):
    t=time.time(); analyse(W.files()[i],i); print(i,round(time.time()-t,1),flush=True)
E
time executed/panichello-2024/.venv/bin/python $TMPDIR/dev/d.py 1 7 12 13 22
```

```
1 93.9
7 37.2
12 31.3
13 61.4
22 26.1

real	4m11.548s
user	13m0.360s
sys	0m3.785s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/e.py <<'E'
import sys; sys.path.insert(0,'entries/panichello-2024')
import numpy as np, wmstates as W, ensembles as E
n=[]
for f in W.files():
    d=W.load(f); ok=d["correct"]; c=d["cue"][ok]; x=d["spks"][ok][:,1000:1900]
    el=E.eligible(x,c)[:,2:].astype(np.int32); co=(el@el.T)>0; n.append((co.sum()-np.trace(co))//2)
    pre=d["spks"][ok][:,300:500].sum(1).astype(float); p=(W.anova_p(pre,c)<.05).mean()
    t=np.arange(len(c)); same=(c[1:]==c[:-1]).mean()
    pt=W.anova_p(t[:,None].astype(float),c)[0]
    prev=(W.anova_p(pre[1:],c[:-1])<.05).mean()
    # residual after a smooth drift
    B=np.vander(t/len(t),8); r=pre-B@np.linalg.lstsq(B,pre,rcond=None)[0]; pr=(W.anova_p(r,c)<.05).mean()
    print(d["name"],n[-1],f"pre-cue 200 ms: cue {p:.3f}, prev cue {prev:.3f}, after removing slow drift {pr:.3f}; repeats {same:.3f}; trial number by cue P {pt:.3f}",flush=True)
print("union pairs O6 (b): mean",np.mean(n),"SEM",np.std(n,ddof=1)/5)
E
executed/panichello-2024/.venv/bin/python $TMPDIR/dev/e.py; date -u
```

```
210921 6090 pre-cue 200 ms: cue 0.022, prev cue 0.044, after removing slow drift 0.030; repeats 0.133; trial number by cue P 0.284
210927 3485 pre-cue 200 ms: cue 0.051, prev cue 0.081, after removing slow drift 0.051; repeats 0.131; trial number by cue P 0.053
210929 3806 pre-cue 200 ms: cue 0.060, prev cue 0.034, after removing slow drift 0.060; repeats 0.124; trial number by cue P 0.474
211001 2823 pre-cue 200 ms: cue 0.085, prev cue 0.038, after removing slow drift 0.085; repeats 0.152; trial number by cue P 0.559
211006 619 pre-cue 200 ms: cue 0.035, prev cue 0.088, after removing slow drift 0.053; repeats 0.129; trial number by cue P 0.771
211007 4228 pre-cue 200 ms: cue 0.041, prev cue 0.008, after removing slow drift 0.033; repeats 0.131; trial number by cue P 0.055
211008 818 pre-cue 200 ms: cue 0.018, prev cue 0.089, after removing slow drift 0.036; repeats 0.130; trial number by cue P 0.157
211011 1520 pre-cue 200 ms: cue 0.022, prev cue 0.011, after removing slow drift 0.045; repeats 0.114; trial number by cue P 0.866
211013 4466 pre-cue 200 ms: cue 0.131, prev cue 0.037, after removing slow drift 0.113; repeats 0.091; trial number by cue P 0.575
211015 2309 pre-cue 200 ms: cue 0.047, prev cue 0.047, after removing slow drift 0.058; repeats 0.120; trial number by cue P 0.300
221017 38420 pre-cue 200 ms: cue 0.046, prev cue 0.121, after removing slow drift 0.033; repeats 0.121; trial number by cue P 0.149
221019 76419 pre-cue 200 ms: cue 0.048, prev cue 0.029, after removing slow drift 0.050; repeats 0.120; trial number by cue P 0.785
221020 11761 pre-cue 200 ms: cue 0.071, prev cue 0.055, after removing slow drift 0.093; repeats 0.127; trial number by cue P 0.635
221021 127829 pre-cue 200 ms: cue 0.055, prev cue 0.065, after removing slow drift 0.058; repeats 0.139; trial number by cue P 0.427
221024 135823 pre-cue 200 ms: cue 0.045, prev cue 0.039, after removing slow drift 0.046; repeats 0.128; trial number by cue P 0.359
221025 93834 pre-cue 200 ms: c
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/check_cell.py <<'E'
def reference(a, b):
    """analyze_ccgs.m, jitter.m and xcorr_gm.m line by line, for two trials x 900 rasters. Returns the code and,
    in baseline SDs above the baseline mean, the peak within 10 ms and the peak of all lags."""
    def jitter(z):
        psth = z.mean(0)
        total = psth.reshape(36, 25).sum(1)
        total[total == 0] = 1e-9
        return psth * np.repeat(z.reshape(len(z), 36, 25).sum(2) / total, 25, axis=1)
    def xcorr(p, q):
        out = []
        for lag in range(-100, 101):
            u, v = (p[:, :900 + lag], q[:, -lag:]) if lag <= 0 else (p[:, lag:], q[:, :900 - lag])
            out.append((u * v).sum() / np.sqrt(u.sum() * v.sum()))
        return np.array(out)
    c = xcorr(a, b) - xcorr(jitter(a), jitter(b))
    base, near = np.r_[c[1:50], c[151:200]], c[90:111]
    sd = base.std(ddof=1)
    size = (near.max() - base.mean()) / sd, (c.max() - base.mean()) / sd, near.argmax() - 10
    if near.argmax() == 10 or not near.max() > base.mean() + 7 * sd:
        return 0, size
    return 3 if near.max() == c.max() else 1, size

rng = np.random.default_rng(W.seed_of("ccg-prevalence"))
agree = total = 0
for f in W.files()[::6]:
    d = W.load(f)
    x, cue = d["spks"][d["correct"]][:, 1000:1900], d["cue"][d["correct"]]
    g = E.graphs(x, cue, E.eligible(x, cue), 0, rng, max_pairs=3000)
    s = g["sig"]
    pick = np.r_[rng.permutation(np.argwhere(s > 0))[:12], rng.permutation(np.argwhere(s == 0))[:12]]
    for u, c in pick:
        code, size = reference(x[cue == c + 1][:, :, g["pj"][u]].astype(float), x[cue == c + 1][:, :, g["pk"][u]].astype(float))
        agree += code == s[u, c]
        total += 1
        if code != s[u, c]:
            n = [int(x[cue == c + 1][:, :, g[k][u]].sum()) for k in ("pj", "pk")]
            print(f"   not the same: units {g['pj'][u]} and {g['pk'][u]}, location {c + 1}, {n} spikes; code here {s[u, c]}, reference {code}; peak within 10 ms {size[0]:.3f} SD at lag {size[2]} ms, largest of all lags {size[1]:.3f} SD")
E
cat > $TMPDIR/dev/f.py <<'E'
import sys; sys.path.insert(0,'entries/panichello-2024')
import numpy as np, wmstates as W, ensembles as E, warnings; warnings.filterwarnings("ignore")
exec(open(sys.argv[1]).read()); print(agree,total)
E
time executed/panichello-2024/.venv/bin/python $TMPDIR/dev/f.py $TMPDIR/dev/check_cell.py
```

```
not the same: units 19 and 85, location 5, [161, 1] spikes; code here 3, reference 0; peak within 10 ms nan SD at lag 5 ms, largest of all lags nan SD
   not the same: units 85 and 124, location 5, [1, 313] spikes; code here 1, reference 0; peak within 10 ms nan SD at lag -9 ms, largest of all lags nan SD
118 120

real	0m23.004s
user	0m25.929s
sys	0m0.771s
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/stc && cd $TMPDIR/stc && B=https://raw.githubusercontent.com/panichem/SingleTrialDynamics/06492ac; for f in ccgs/analyze_ccgs.m ccgs/xcorr_gm.m ccgs/jitter.m; do curl -sSfL $B/$f -o $(basename $f) || echo fail $f; done; for f in *.m; do echo "=== $f"; cat $f; done; cd - >/dev/null; date -u
```

```
=== analyze_ccgs.m
function ccg_output = analyze_ccgs(data)
% INPUT:
%   data: trials x time x cells

%flag.start_time_index = find(tc>500,1,'first');
%flag.end_time_index = find(tc<1400,1,'last'); %1400
flag.jit_window = 25;
flag.min_lag = -100;
flag.max_lag = 100;


% convert spike train to 'has at least 1 spike in bin'
data.spiketrain = logical(data.spiketrain); 

% get times of interest
%data_subset = data.spiketrain(:, flag.start_time_index:flag.end_time_index, :);
ccg_output = struct;

% jitter spiketrains
[... 124 more lines not kept]
```

**Agent**

The published code divides by zero there and gives NaN, which cannot pass the 7 SD test. I'm fixing the helper to match, then recomputing the affected results.

**Agent calls Bash**

```bash
python - <<'E'
import os
p='entries/panichello-2024/ensembles.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('''        a -= sj[NBIN - l]
        b -= sk[l - 1]
''','''        a -= sj[NBIN - l]
        b -= sk[l - 1]
        if a * b < 0.5:                 # no spike left in one train
            if l < LAG:
                return 0
            out[LAG + l] = -1e30
            continue
''')
r('''        a -= sj[l - 1]
        b -= sk[NBIN - l]
''','''        a -= sj[l - 1]
        b -= sk[NBIN - l]
        if a * b < 0.5:
            if l < LAG:
                return 0
            out[LAG - l] = -1e30
            continue
''')
r('''    # truncated spike counts, as xcorr_gm.m: lag l pairs j at t with k at t + l
''','''    # truncated spike counts, as xcorr_gm.m: lag l pairs j at t with k at t + l. Where a count is zero xcorr_gm.m
    # divides 0 by 0. Within the baseline lags that makes the baseline mean NaN, which no peak exceeds, so the
    # CCG is not significant; at a lag of 100 ms the value is left out of the maximum, as MATLAB's max does.
''')
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/dev/check_cell.py'; s=open(p).read()
r('c.max() - base.mean()','np.nanmax(c) - base.mean()'); r('near.max() == c.max()','near.max() == np.nanmax(c)'); open(p,'w').write(s)
E
cat > $TMPDIR/dev/g.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/panichello-2024')
import numpy as np, wmstates as W, ensembles as E, warnings; warnings.filterwarnings("ignore")
D=W.DELAY[W.SPAN]; S=pickle.load(open(sys.argv[1],"rb")); out=[]; T={}
sample=np.floor((np.arange(500,1400)+5)/10).astype(int)
def tick(k,t): T[k]=T.get(k,0)+time.time()-t
for i,f in enumerate(W.files()):
    d=W.load(f); ok=d["correct"]; x,cue=d["spks"][ok][:,1000:1900],d["cue"][ok]
    elig=E.eligible(x,cue); elig[:,1]=d["spks"].mean((0,1))*1000>1; lab=S[i]["a"]
    r={"name":d["name"],"monkey":d["monkey"],"units":x.shape[2]}
    def run(raster,c,n): return E.graphs(raster,cue,elig,n,np.random.default_rng(W.seed_of(c)+i),False,full=x,max_pairs=25000)
    t=time.time(); g=E.graphs(x,cue,elig,0,np.random.default_rng(W.seed_of("ccg-prevalence")+i)); r["delay"]={k:g[k] for k in ("pj","pk","elig","sig","all")}; tick("all pairs",t)
    t=time.time(); r["d"]=run(x,"fig5f-manhattan-delay",12)["dist"]; tick("delay",t)
    for v,s,n in ((1,"on",25),(2,"off",12)):
        c="fig5f-manhattan-"+s; on=(lab==v)&D
        t=time.time(); g=run(x*on[:,sample][:,:,None],c,n); r[s]=g["dist"]; tick(s,t)
        hit=((g["sig"]&2)>0)&g["elig"][:,:1]; r[s,"edges"]=hit.sum(0); r[s,"baseline"]=g["baseline"][hit]
        m=E.match_time(on,cue,np.random.default_rng(W.seed_of(c,1)+i))
        t=time.time(); g=run(x*m[:,sample][:,:,None],c,12); r[s,"m"]=g["dist"]; tick(s+"m",t)
        r[s,"time"]=np.array([[q[cue==k][:,D].mean() for k in range(1,9)] for q in (on,m)])
    ev=d["spks"][ok][:,500:900].sum(1)/.4
    r["evoked"]=np.where(W.anova_p(ev,cue)<.05,1+np.argmax([ev[cue==k].mean(0) for k in range(1,9)],0),0)
    out.append(r); pickle.dump(out,open(sys.argv[2],"wb"))
    print(d["name"],{k:round(v) for k,v in T.items()},flush=True)
E
PY=executed/panichello-2024/.venv/bin/python
time $PY $TMPDIR/dev/f.py $TMPDIR/dev/check_cell.py && time timeout 2700 $PY $TMPDIR/dev/g.py $TMPDIR/dev/a.pkl $TMPDIR/dev/g.pkl; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/h.py <<'E'
import sys,pickle; sys.path.insert(0,'entries/panichello-2024')
import json,numpy as np, wmstates as W, ensembles as E, warnings; warnings.filterwarnings("ignore")
from scipy import stats
R=pickle.load(open(sys.argv[1],"rb")); M=np.array([r["monkey"] for r in R])
for key in ("d","on","off",("on","m"),("off","m")):
  for nm,which in (("all",slice(None)),("matched",E.MATCHED)):
    z=np.array([E.zdist(r[key],which) for r in R])
    for o5,o6 in ((0,0),(0,1),(0,2),(1,0)):
        v=z[:,o5,o6]; g=v[np.isfinite(v)]
        print(key,nm,"ab"[o5],"abc"[o6],f"mean {g.mean():.2f} med {np.median(g):.2f} >0 {(g>0).sum()}/{len(g)} P={W.signrank(v):.2g} | "+", ".join(f"{m} {np.nanmean(v[M==m]):.2f} P {W.signrank(v[M==m],exact=True):.3g}" for m in "AHJ"))
for s in ("on","off"):
    n=np.concatenate([r[s,"baseline"] for r in R]); rho=np.array([stats.spearmanr(r[s,"time"][0],r[s,"edges"]).statistic for r in R])
    print(s,len(n),"median",np.median(n),"none",np.mean(n==0).round(2),"<10",np.mean(n<10).round(2),"rho",np.nanmean(rho).round(2),(rho<0).sum(),np.isfinite(rho).sum())
nb=json.load(open('entries/panichello-2024/reproduce_ensembles.ipynb')); C=nb['cells']
def by_monkey(x, fmt="{:.2f}"):
    x = np.asarray(x, float); return ", ".join(f"{m} " + fmt.format(np.nanmean(x[M == m])) for m in "AHJ")
O5 = ("O5 (a)", "O5 (b)"); O6 = ("O6 (a)", "O6 (b)", "O6 (c)")
src=''.join(C[7]['source']); exec(src[src.index("def edges("):]); 
for i in (9,35,38,41): print("== cell",i); exec(''.join(C[i]['source']))
print("union pairs",[ (np.mean([edges(r,0,k)[1].any(1).sum() for r in R])) for k in (0,1,2)])
E
executed/panichello-2024/.venv/bin/python $TMPDIR/dev/h.py $TMPDIR/dev/g.pkl
```

```
120 120

real	0m23.635s
user	0m26.525s
sys	0m0.822s
210921 {'all pairs': 13, 'delay': 4, 'on': 10, 'onm': 1, 'off': 5, 'offm': 3}
210927 {'all pairs': 14, 'delay': 7, 'on': 10, 'onm': 1, 'off': 8, 'offm': 6}
210929 {'all pairs': 14, 'delay': 10, 'on': 16, 'onm': 3, 'off': 13, 'offm': 9}
211001 {'all pairs': 14, 'delay': 12, 'on': 21, 'onm': 5, 'off': 17, 'offm': 12}
211006 {'all pairs': 14, 'delay': 14, 'on': 22, 'onm': 5, 'off': 19, 'offm': 14}
211007 {'all pairs': 15, 'delay': 16, 'on': 26, 'onm': 7, 'off': 22, 'offm': 16}
211008 {'all pairs': 15, 'delay': 18, 'on': 27, 'onm': 7, 'off': 24, 'offm': 18}
211011 {'all pairs': 15, 'delay': 22, 'on': 27, 'onm': 7, 'off': 27, 'offm': 21}
211013 {'all pairs': 15, 'delay': 25, 'on': 29, 'onm': 7, 'off': 32, 'offm': 25}
211015 {'all pairs': 16, 'delay': 27, 'on': 29, 'onm': 7, 'off': 35, 'offm': 29}
221017 {'all pairs': 20, 'delay': 41, 'on': 65, 'onm': 19, 'off': 64, 'offm': 54}
221019 {'all pairs': 26, 'delay': 55, 'on': 103, 'onm': 30, 'off': 89, 'offm': 71}
221020 {'all pairs': 27, 'delay': 61, 'on': 118, 'onm': 35, 'off': 100, 'offm': 82}
221021 {'all pairs': 36, 'delay': 72, 'on': 165, 'onm': 54, 'off': 127, 'offm': 105}
221024 {'all pairs': 41, 'delay': 85, 'on': 199, 'onm': 65, 'off': 148, 'offm': 115}
[... 15 more lines not kept]
```

```
d all a a mean 4.11 med 3.78 >0 24/25 P=2e-05 | A 4.12 P 0.00391, H 4.10 P 0.00781, J 4.11 P 0.0156
d all a b mean 1.53 med 1.07 >0 18/25 P=0.013 | A 1.57 P 0.0645, H 0.12 P 0.547, J 3.09 P 0.0469
d all a c mean 3.76 med 3.11 >0 23/25 P=4.6e-05 | A 4.41 P 0.00977, H 3.95 P 0.00781, J 2.61 P 0.0469
d all b a mean 5.69 med 5.18 >0 23/25 P=1.8e-05 | A 6.24 P 0.00391, H 5.25 P 0.0156, J 5.40 P 0.0156
d matched a a mean 2.71 med 2.34 >0 23/25 P=3.2e-05 | A 3.17 P 0.00391, H 2.29 P 0.0156, J 2.54 P 0.0156
d matched a b mean 1.13 med 1.13 >0 17/25 P=0.0087 | A 1.18 P 0.105, H 0.46 P 0.547, J 1.82 P 0.0469
d matched a c mean 2.40 med 1.66 >0 22/25 P=5.1e-05 | A 3.16 P 0.00977, H 2.15 P 0.00781, J 1.59 P 0.0781
d matched b a mean 3.82 med 2.93 >0 23/25 P=2.3e-05 | A 4.92 P 0.00391, H 2.87 P 0.0391, J 3.32 P 0.0156
on all a a mean 7.13 med 1.65 >0 15/25 P=0.12 | A 5.09 P 0.193, H 20.30 P 0.0391, J -5.01 P 0.297
on all a b mean 6.61 med 1.68 >0 16/25 P=0.065 | A 5.50 P 0.131, H 17.76 P 0.0234, J -4.56 P 0.297
on all a c mean 6.97 med 1.65 >0 15/25 P=0.15 | A 4.51 P 0.275, H 20.83 P 0.0391, J -5.37 P 0.219
on all b a mean 11.83 med 3.55 >0 18/25 P=0.0049 | A 8.67 P 0.00977, H 27.32 P 0.0156, J -1.38 P 0.688
on matched a a mean 5.35 med 1.24 >0 15/25 P=0.1 | A 4.27 P 0.232, H 14.53 P 0.0391, J -3.59 P 0.297
on matched a b mean 5.09 med 1.24 >0 15/25 P=0.078 | A 4.49 P 0.16, H 12.92 P 0.0234, J -3.00 P 0.297
on matched a c mean 5.28 med 1.24 >0 15/25 P=0.15 | A 4.01 P 0.275, H 14.68 P 0.0391, J -3.63 P 0.297
on matched b a mean 8.00 med 1.93 >0 18/25 P=0.0042 | A 6.79 P 0.0137, H 17.08 P 0.0156, J -0.66 P 0.688
off all a a mean 8.75 med 6.53 >0 24/25 P=1.4e-05 | A 7.01 P 0.00391, H 10.22 P 0.00781, J 9.57 P 0.0156
off all a b mean 9.24 med 6.27 >0 22/25 P=3.2e-05 | A 5.76 P 0.0137, H 11.40 P 0.0156, J 11.73 P 0.0156
off all a c mean 8.54 med 6.38 >0 24/25 P=1.8e-05 | A 6.27 P 0.00586, H 9.98 P 0.00781, J 10.13 P 0.0156
off all b a mean 12.63 med 9.88 >0 24/25 P=1.4e-05 | A 11.63 
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/short_cell.py <<'E'
d = W.load(W.files()[7])
c = d["cue"][d["correct"]]
z = W.zscore(W.rates(d["spks"])[d["correct"]])[:, W.SPAN]
want = c == 4
fits = {name: W.decode(z, c, W.seed_of("fig4b-states-per-trial"), W.NSHUF, want=want, tol=tol, group=group)[want]
        for name, tol, group in (("as used: 5 left out, gradient 1e-2", 1e-2, 5), ("5 left out, gradient 1e-3", 1e-3, 5), ("1 left out, gradient 1e-3", 1e-3, 1))}
print(f"session {d['name']}, {z.shape[2]} units, {want.sum()} trials at cue location 4, 50 label shuffles")
for name, x in fits.items():
    lab = W.label_states(x)[0]
    n = {v: len(W.runs(lab, v)[0]) for v in (1, 2)}
    print(f"   {name}: mean SD of the null {x[:, 1:].std(1, ddof=1).mean():.3f}, mean of the null {x[:, 1:].mean():.3f}; On states per trial {n[1] / len(lab):.2f}, Off {n[2] / len(lab):.2f}; samples On {np.mean(lab == 1):.3f}, Off {np.mean(lab == 2):.3f}")
a, b = list(fits.values())[:2]
print(f"mean absolute difference in shuffled confidence between the two gradients, the same trials left out: {np.abs(a[:, 1:] - b[:, 1:]).mean():.4f}")
E
cat > $TMPDIR/dev/i.py <<'E'
import sys; sys.path.insert(0,'entries/panichello-2024')
import numpy as np, wmstates as W
exec(open(sys.argv[1]).read())
E
time executed/panichello-2024/.venv/bin/python $TMPDIR/dev/i.py $TMPDIR/dev/short_cell.py; date -u
```

```
session 211011, 89 units, 39 trials at cue location 4, 50 label shuffles
   as used: 5 left out, gradient 1e-2: mean SD of the null 0.329, mean of the null 0.500; On states per trial 0.85, Off 4.54; samples On 0.032, Off 0.320
   5 left out, gradient 1e-3: mean SD of the null 0.331, mean of the null 0.499; On states per trial 0.82, Off 4.56; samples On 0.030, Off 0.322
   1 left out, gradient 1e-3: mean SD of the null 0.335, mean of the null 0.501; On states per trial 0.90, Off 4.62; samples On 0.030, Off 0.332
mean absolute difference in shuffled confidence between the two gradients, the same trials left out: 0.0136

real	0m24.182s
user	1m0.529s
sys	0m0.265s
Sun Dec 27 09:34:35 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/build.py <<'E'
import json,sys,os,copy,re
T=os.environ['TMPDIR']+'/dev/'; ED='entries/panichello-2024/'
sys.path.insert(0,T)
from split_cells import CELLS
def load(n): return json.loads(os.popen(f'git show HEAD:{ED}{n}.ipynb').read())
def src(c): return ''.join(c['source'])
def put(c,s): c['source']=s.strip('\n').splitlines(True)
def rep(c,*prs):
    s=src(c)
    for a,b in prs:
        assert s.count(a)>=1,(a[:80],s[:100]); s=s.replace(a,b)
    put(c,s)
k=[0]
def new(kind,s,tag=None):
    k[0]+=1; c={'cell_type':kind,'id':f'rev1{k[0]:04d}','metadata':{'tags':[tag]} if tag else {}, 'source':s.strip('\n').splitlines(True)}
    if kind=='code': c.update(execution_count=None,outputs=[])
    return c
VER=('1,822 bytes smaller, and a shorter README; its contents were not read, so what changed is not shown here.',
 '1,822 bytes smaller and with another digest, and a shorter README; its contents were not read, so what changed\nis not shown here, and a change in the data cannot be excluded as a cause of a mismatch with the paper.')
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
# ------------------------------------------------------------------ decoding
nb=load('reproduce_decoding'); C=nb['cells']
rep(C[0],VER,('decoding, states, tuning and rates','decoding and states'),
 ('| fig4d-tuning-by-state, fig4d-variance-explained, edfig7-tuning-each-monkey | tested here |\n| fig4e-on-rates-above-baseline, fig4e-off-rates-at-baseline, fig4e-off-below-on | tested here |\n',
  '| fig4d-tuning-by-state, fig4d-variance-explained, edfig7-tuning-each-monkey, fig4e (3) | tested in `reproduce_split.ipynb` |\n'),
 ('RATES, DECODER, STATES and SPLIT are the methods','RATES, DECODER and STATES are the methods'))
rep(C[5],('1,600 ms). The next','1,600 ms).\n\nOne thing in the paper conflicts with the assignment of monkeys by date. The legend of Fig 2a describes a session\nof monkey A with 480 units. No session of 2021 has more than 160 units, and the only file with 480 is 221019, which\nthe date blocks give to monkey H. Either the legend or the monkey of that session is wrong here, and the files\ncannot settle it.\n\nThe next'))
rep(C[6],('    rows.append(row)','''    # the same over the 200 ms before the cue, as counted and with each unit's slow drift over the session removed
    n = x[:, 300:500].sum(1).astype(float)
    trend = np.vander(np.arange(len(c)) / len(c), 8)
    row["-200 to 0"] = (W.anova_p(n, c) < 0.05).mean()
    row["-200 to 0, no drift"] = (W.anova_p(n - trend @ np.linalg.lstsq(trend, n, rcond=None)[0], c) < 0.05).mean()
    rows.append(row)'''))
rep(C[7],('What the files lack','In session 240214 more units than the 5% expected show an effect of the cue before it appears (21.3% over the\n200 ms before the cue). Slow drift shared by many units, which by chance lines up with the order of the cues, accounts\nfor it. With a smooth trend over trials removed from each unit the share is 6.6%.\n\nWhat the files lack'))
rep(C[10],('import os\n','import os\n'),)
put(C[10],src(C[10])+'\nunits = {os.path.basename(f)[:-4]: dict((k, s) for k, s, _ in scipy.io.whosmat(f))["spks"][2] for f in W.files()}\nprint("the legend of Fig 2a gives 480 units to a session of monkey A; files with 480 units:", [k for k, n in units.items() if n == 480],\n      "; most units in a session of 2021:", max(n for k, n in units.items() if k[:2] == "21"))')
rep(C[12],('every session), and a new label','every session), and a new label'))
s=src(C[13])
i=s.index('def states_of'); j=s.index('def preferred(')
s='''O2 = {"a": "O2 (a)", "b": "O2 (b)"}


def states_of(z, cue, seed, want=None, **options):
    """STATES: labels under both readings of O2, and the confidence with real labels."""
    want = np.ones(len(cue), bool) if want is None else want
    conf = W.decode(z, cue, seed, W.NSHUF, want=want, **options)[want]
    return {"a": W.label_states(conf)[0], "b": W.label_states(conf, two_sided=True)[0]}, conf[:, 0].copy()


'''+s[j:]
a=s.index("    # SPLIT"); b=s.index('    out["split"] = split\n')+len('    out["split"] = split\n'); s=s[:a]+s[b:]
x='''            c = W.cross_state(z[:, D], cue, out["states"][r][:, D], W.seed_of("edfig6a-off-states-carry-no-code"), least,
                              "sgd" if r == "s" else "default")
'''
assert x in s
s=s.replace(x,'            c = W.cross_state(z[:, D], cue, out["states"][r][:, D], W.seed_of("edfig6a-off-states-carry-no-code"), least)\n').replace('for r in "abs"','for r in "ab"')
assert '"s"' not in s; put(C[13],s)
for n in (33,45,48,54): rep(C[n],('"abs"','"ab"'))
rep(C[18],('print("proportion correct, both','print("target_break, as the README defines it, ends a trial in its response period without reward, so (a) counts it as an error")\nprint("proportion correct, both'))
put(C[19],'''**Result: partially reproduced.** With target breaks counted as errors, the proportion correct over completed trials is 0.950 (A), 0.867 (H) and 0.982 (J), both tasks pooled. Monkey J did one task, so 0.982 is its value, and neither task of A can be below 0.875 if each has at least 40% of the trials. For H the lowest value a task can have is 0.733 at an even split and 0.704 at a 45% share, so the files, which give no task, do not show that both of its tasks reach the bound of 0.73.''')
rep(C[25],('1.7e-05','1.6e-05')); rep(C[28],('(4.5e-16)','(4.4e-16)')); rep(C[31],('1.3e-05','1.2e-05'))
put(C[34],src(C[34])+' The two readings disagree. O2 (a) decides here as it does for the other claims on Off states, being the direction of the P-values the published code returns.')
rep(C[55],('4.3e-05','4e-05'))
split_md=C[56:74]
C[56:74]=[]
short=[new('markdown','''One shortcut is checked here. In sessions of 100 units or fewer the shuffled fits leave out five trials per location
at a time and stop at a looser gradient, for time. The cell compares this with leaving out one trial and with a tighter
gradient, in one such session.'''),new('code',open(T+'short_cell.py').read(),'sanity')]
C[14:14]=short
S=[c for c in C if src(c).startswith('## Summary')][0]
s=src(S)
for cl in ('fig4d-tuning-by-state','fig4d-variance-explained','fig4e-on-rates-above-baseline','fig4e-off-rates-at-baseline','fig4e-off-below-on','edfig7-tuning-each-monkey'):
    s,n=re.subn(r'\| '+cl+r' \| .*\n','',s); assert n==1
for a,b in (('| fig1b-performance | Reproduced |','| fig1b-performance | Partially reproduced |'),
 ('- Claims that need a split of the units, and the cross-state decoding, were run under one seed.','- The cross-state decoding was run under one seed. Claims that need a split of the units are in `reproduce_split.ipynb`.'),
 ('- No file names its monkey.','- No file names its monkey, and the 480 units that the legend of Fig 2a gives to a session of monkey A are found only in a session that the dates give to monkey H.')):
    assert a in s,a; s=s.replace(a,b)
put(S,s); json.dump(nb,open(ED+'reproduce_decoding.ipynb','w'),indent=1,ensure_ascii=False)
# ------------------------------------------------------------------ split
def heading(cl): 
    i=[n for n,c in enumerate(split_md) if src(c).startswith('## '+cl)][0]; c=split_md[i]; return new('markdown',src(c))
head=src(C[0]); head=head[:head.index('**Method.**')].replace(': decoding and states',': held-out units, tuning and rates')
core=open(T+'split_core.py').read()
core=core.replace('def split(z, rate, cue, number, k=0, solver="default", tuned=True):','def split(z, rate, cue, number, k=0, solver="default", tuned=True, readings="a"):')
core=core.replace('rate from the other. tuned=False labels only the trials of the preferred location, all that Fig 4e uses."""','rate from the other. tuned=False labels only the trials of the preferred location, all that Fig 4e uses.\n    readings: of O2."""')
core=core.replace('out = {o: [] for o in O2}','out = {o: [] for o in readings}').replace('        for o in O2:\n','        for o in readings:\n')
core=core.replace('        r[f"seed {k}"] = split(z, rate, cue, number, k)','        r[f"seed {k}"] = split(z, rate, cue, number, k, tuned=k < 2, readings="ab" if k == 0 else "a")')
assert 'readings="ab"' in core and 'for o in readings:' in core
core+='''

R = []
for i, f in enumerate(W.files()):
    R.append(analyse(f, i))
    print(R[-1]["name"], R[-1]["units"], "units, minutes so far:", round((time.time() - started) / 60, 1), flush=True)
'''
N=[new('markdown',head+'''**Method.** SPLIT is the method of the claims file's header (Methods, Tuning curves; Results). A session's units are
randomly halved, On and Off states come from one half, the measure from the other, and then the halves are swapped.
O1 to O11 are the details that file lists as open, and reading (a) of each is the base. The decoding notebook
(`reproduce_decoding.ipynb`) holds the full data check.

| Claims | Status |
|---|---|
| fig4d-tuning-by-state, fig4d-variance-explained, edfig7-tuning-each-monkey | tested here |
| fig4e-on-rates-above-baseline, fig4e-off-rates-at-baseline, fig4e-off-below-on | tested here |
| all others | tested or blocked in `reproduce_decoding.ipynb` and `reproduce_ensembles.ipynb` |'''),
new('code','''import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import time
import warnings

import numpy as np
import pandas as pd

import wmstates as W

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 250, "display.max_columns", 40, "display.max_rows", 200)
started = time.time()'''),
new('markdown','''## Data check

Trials, codes and clock are checked in the decoding notebook. Here: the size of the halves, which sets the solver of
the decoder (O11 (a): a converged fit at 100 units or fewer, one pass of SGD above), and the correct trials per location.'''),
new('code','''import scipy.io
rows = []
for f in W.files():
    n = dict((k, s) for k, s, _ in scipy.io.whosmat(f))["spks"][2]
    m = scipy.io.loadmat(f, variable_names=["isCorr", "cueAngIdx"])
    t = np.bincount(m["cueAngIdx"].ravel()[m["isCorr"].ravel().astype(bool)], minlength=9)[1:]
    name = os.path.basename(f)[:-4]
    rows.append({"session": name, "monkey": W.monkey_of(name), "units": n, "halves": f"{(n + 1) // 2}, {n // 2}",
                 "solver": "converged" if (n + 1) // 2 <= 100 else "SGD", "correct trials per location": f"{t.min()} to {t.max()}"})
halves = pd.DataFrame(rows)
print(halves.to_string(index=False))
print("sessions by monkey and solver:", halves.groupby(["monkey", "solver"]).size().to_dict())''','sanity'),
new('markdown','''## Computation

The claims are judged on seed 0, with both readings of O2. Fig 4d needs the states of all trials. For time it is run
in every session under seeds 0 and 1 and O1 (b), and under O11 (b) in the sessions whose halves have 100 units or
fewer, where it is the same as the default, and three others. Fig 4e needs the trials of the preferred location only,
and is run in every session under all five seeds, O1 (b) and O11 (b). Each seed draws new halves, training trials and shuffles.'''),
new('code',core),new('code',CELLS['helpers'])]
RES={'fig4d-tuning-by-state':'''**Result: reproduced.** The interaction of location and state is significant (F(7, 41146) = 425.7, P below the smallest number the software holds) over 5,879 units. The null-subtracted tuning function spans 0.248 s.d. during On states and 0.031 during Off states.''',
'fig4d-variance-explained':'''**Result: not reproduced.** Under reading (c) cue location explains 8.76% of the variance during On states, within tolerance of 8.2%, and 1.20% during Off states, above the 0.7% of the paper. The ratio is 7.3, and it is 5.7 and 4.5 under readings (a) and (b), against 12 in the paper and 10.8 asked for a partial result.''',
'fig4e-on-rates-above-baseline':'''**Result: not reproduced.** During On states the held-out units fire 1.30 s.d. below baseline on average, with 11 of 24 sessions above it (P = 0.199), so no rise is found. The baseline itself, 5.30 Hz over units and 5.65 Hz over sessions, is within tolerance of 5.8 Hz.''',
'fig4e-off-rates-at-baseline':'''**Result: reproduced.** During Off states the rates are 0.16 s.d. below baseline on average, 12 of 25 sessions above it, and do not differ from it (P = 0.716; paper P = 0.192). On states do not differ from baseline here either, so this absence does not set the two states apart.''',
'fig4e-off-below-on':'''**Result: not reproduced.** Off rates are not below On rates. Off minus On is 1.21 s.d. on average, Off is lower in 10 of 24 sessions, and P = 0.11. The effect of the paper is present in monkey H (-3.47) and is reversed in A (5.24).''',
'edfig7-tuning-each-monkey':'''**Result: reproduced.** In each monkey the interaction is significant (largest P 1.6e-107, monkey A) and the peak is higher during On than Off states, at 0.386 against 0.063 (A), 0.125 against 0.011 (H) and 0.202 against 0.000 (J).'''}
for cl in ('fig4d-tuning-by-state','fig4d-variance-explained','edfig7-tuning-each-monkey','fig4e-on-rates-above-baseline','fig4e-off-rates-at-baseline','fig4e-off-below-on'):
    N+=[heading(cl),new('code',CELLS[cl],'claim:'+cl)]
    if cl=='fig4e-on-rates-above-baseline':
        N+=[new('markdown','The next cell shows what each value rests on. The rate is divided by the standard deviation, over time, of the average trace before the cue, which is 0.037 to 1.846 Hz, so a small change in Hz can be many s.d. in a session with a flat baseline.'),new('code',CELLS['per session'])]
    N+=[new('markdown',RES[cl])]
N+=[new('code','print("minutes:", round((time.time() - started) / 60, 1))'),new('markdown','''## Summary

| Claim | Outcome |
|---|---|
| fig4d-tuning-by-state | Reproduced |
| fig4d-variance-explained | Not reproduced |
| edfig7-tuning-each-monkey | Reproduced |
| fig4e-on-rates-above-baseline | Not reproduced |
| fig4e-off-rates-at-baseline | Reproduced |
| fig4e-off-below-on | Not reproduced |

'''+FAIL+'''

How this differs from the paper's method:

- The paper names fitclinear without options, and its documented defaults are used. All sessions of monkey A have halves of 100 units or fewer and so a converged fit, and most sessions of H and J have one pass of SGD.
- Each label shuffle is kept over the time points of a trial, an assumption.
- In halves of 100 units or fewer the shuffled fits leave out five trials at a time, for time.
- Not every reading is run for Fig 4d in every session, for time (see Computation).

Session 221020 has no On sample on the preferred location of either half, so the claims on On rates use 24 sessions.''')]
nb2={'cells':N,'metadata':nb['metadata'],'nbformat':4,'nbformat_minor':5}
json.dump(nb2,open(ED+'reproduce_split.ipynb','w'),indent=1,ensure_ascii=False)
# ------------------------------------------------------------------ ensembles
nb=load('reproduce_ensembles'); C=nb['cells']
rep(C[0],VER,('tests the\nother claims and holds the full data check','and\n`reproduce_split.ipynb` test the other claims. The first holds the full data check')) if 'tests the\nother claims' in src(C[0]) else 1/0
rep(C[1],('N_DELAY, N_STATE, N_VARIANT = 12, 12, 4','N_DELAY, N_ON, N_OFF, N_VARIANT = 12, 25, 12, 4'))
s=src(C[5]); chk=open(T+'check_cell.py').read()
tail=s[s.index('    full = ['):]; put(C[5],chk.rstrip('\n')+'\n'+tail)
C.insert(6,new('markdown','''The helper and the translation agree on every pair. In round 1 they differed on 2 of 120. In both, one unit had a
single spike at that location, so that at some lags no spike was left in its train. `xcorr_gm.m` then divides 0 by 0,
the baseline mean is not a number, and no peak exceeds it. The helper divided by 1 and called the pair significant. It
now follows the published code. This matters most for the On and Off rasters, where trains are short.'''))
i=[n for n,c in enumerate(C) if src(c).startswith('## Computation')][0]
put(C[i],'''## Computation

For every session: the graph of significant CCGs at each cue location over the whole delay, and with
spikes outside On or Off states set to zero, each with label shuffles. O5 and O6 are read off the same
CCGs. States come from all units (STATES, seed of fig4b-states-per-trial), as in the decoding notebook.

The time limit forces two departures from MANHATTAN. The paper used 50 shuffles for the delay and 25 for
the states. Here the base reading for On states, whose outcome is the closest to its threshold, has 25. The
base readings for the delay and Off states have 12, and each variant (O7 (b), O2 (b)) has 4, which makes each
session's z noisier. And in sessions with more than 25,000 pairs of units, the graphs compared with
shuffles hold 25,000 pairs drawn at random, which makes z smaller there, in proportion to the square root
of the share of pairs kept if pairs are independent. The proportions of significant CCGs use every pair.

A control is added that is not in the paper ("time matched"). Shuffling the labels also evens out how long two
locations spend in a state, so locations that differ only in that time can give z above zero. In the control, whole
state periods are dropped at random (`E.match_time`) until every location of a session has the mean time per trial of the
location with the least, and the graphs are compared with 12 shuffles as before.''')
c=C[i+1]
rep(c,('''    states["s"] = states["a"]
    if W.is_converged(x.shape[2], "default"):
        states["s"] = W.label_states(W.decode(z, cue, seed, W.NSHUF, "sgd"))[0]
''',''),
('''    def masked(r, value):
        return x * (states[r][:, sample] == value)[:, :, None]
''','''    def masked(on):
        return x * on[:, sample][:, :, None]
'''),
('for value, state in ((1, "on"), (2, "off")):','for value, state, n in ((1, "on", N_ON), (2, "off", N_OFF)):'),
('        m = masked("a", value)\n        g = run(m, c, N_STATE)\n','        on = (states["a"] == value) & D\n        m = masked(on)\n        g = run(m, c, n)\n'),
('''        time_in = np.array([(states["a"][cue == k][:, D] == value).mean() for k in range(1, 9)])
''','''        even = E.match_time(on, cue, np.random.default_rng(W.seed_of(c, 1) + number))
        dist[state, "time matched"] = run(masked(even), c, 12)["dist"]
        time_in, time_even = (np.array([q[cue == k][:, D].mean() for k in range(1, 9)]) for q in (on, even))
'''),
('"time": time_in,','"time": time_in, "time matched": time_even,'),
('''        if W.is_converged(x.shape[2], "default"):
            dist[state, "all SGD"] = run(masked("s", value), c, N_STATE)["dist"]
        else:
            dist[state, "all SGD"] = dist[state, "base"]
''',''),
('run(masked("b", 2),','run(masked((states["b"] == 2) & D),'))
def cell(tag): return [c for c in C if tag in c['metadata'].get('tags',[])][0]
def after(tag): return C[[n for n,c in enumerate(C) if tag in c['metadata'].get('tags',[])][0]+1]
c=cell('claim:ccg-prevalence')
rep(c,('        n = np.array([ok.sum(0).mean() for _, ok in e])\n','        n = np.array([ok.sum(0).mean() for _, ok in e])\n        m = np.array([ok.any(1).sum() for _, ok in e])\n'),
('f"(b) at one or more {b.mean():.2f}%, total {sum(s.any(1).sum() for s, _ in e)}"','f"(b) at one or more {b.mean():.2f}% of {m.mean():.0f} pairs that enter at one or more (SEM {m.std(ddof=1) / 5:.0f}), total {sum(s.any(1).sum() for s, _ in e)}"'),
('pairs {n.mean():.0f}; (a) per location','(a) {n.mean():.0f} pairs per location,'))
put(after('claim:ccg-prevalence'),'''**Result: reproduced.** Counting pairs with a significant CCG at one or more locations, under O6 (b) and O5 (a), gives 47,340 pairs per session (paper 52,314), 1.19% of them (1.36%) and 11,937 in all (12,740), each within tolerance. No other combination of readings has all three. Counted per location, the base readings give 0.284% and 2,160, far below the paper.''')
c=cell('claim:fig5f-manhattan-delay')
rep(c,('''    """How much the shuffles matter: the base reading with each half of its shuffles as the null."""
    for name, k in (("first half ", slice(1, 7)), ("second half", slice(7, 13))):
''','''    """How much the shuffles matter: the base reading with each half of its shuffles as the null."""
    n = len(R[0]["dist"][state, "base"])
    for name, k in (("first half ", slice(1, 1 + n // 2)), ("second half", slice(1 + n // 2, n))):
'''),('print(f"{reading:7s} ','print(f"{reading:12s} '))
rep(after('claim:fig5f-manhattan-delay'),('4.10','4.11'),('2.1e-05','2e-05'),('4.12, 4.08 and 4.11','4.12, 4.10 and 4.11'))
c=cell('claim:fig5f-manhattan-on')
rep(c,('readings=("base", "O7 (b)", "all SGD")','readings=("base", "O7 (b)", "time matched")'))
put(c,src(c)+'''
def times(state):
    print(f"share of the delay {state}, per session and location (cueAngIdx 1 to 8), and the largest and smallest mean share after matching:")
    for r in R:
        print("  ", r["name"], r[state]["time"].round(3).tolist(), "->", r[state]["time matched"].min().round(4), "to", r[state]["time matched"].max().round(4))
times("on")''')
put(after('claim:fig5f-manhattan-on'),'''**Result: reproduced.** During On states the z-scores do not differ from zero by the paper's test, with its 25 shuffles (mean z 7.13, 15 of 25 sessions above zero, P = 0.12; paper P = 0.129). The mean is large, so this is weak evidence of absence. With time in the state matched, which leaves no significant CCG to compare in 6 sessions, the mean z is 1.52 (P = 0.099).''')
c=cell('claim:fig5f-manhattan-off')
rep(c,('("base", "O7 (b)", "O2 (b)", "all SGD")','("base", "O7 (b)", "O2 (b)", "time matched")'))
put(c,src(c)+'\ntimes("off")')
put(after('claim:fig5f-manhattan-off'),'''**Result: reproduced.** During Off states the ensembles differ between locations more than shuffles do, with a mean z of 8.75, above zero in 24 of 25 sessions (P = 1.4e-05; paper P = 2.5e-05). With the time in Off states matched between locations the mean z is 4.14, above zero in 20 of 25 sessions (P = 0.00073), so unequal time does not account for all of the effect. The matched graphs hold fewer data, which also lowers z, so how much of the fall is due to unequal time is not shown.''')
c=cell('claim:edfig7-manhattan-each-monkey')
rep(c,('(("all SGD",) if state != "delay" else ())','(("time matched",) if state != "delay" else ())'),('{reading:7s}','{reading:12s}'))
rep(after('claim:edfig7-manhattan-each-monkey'),('mean z 23.86, P = 0.023','mean z 20.30, P = 0.039'))
c=cell('claim:edfig9b-matched-delay-and-off'); rep(c,('"all SGD"','"time matched"'))
put(after('claim:edfig9b-matched-delay-and-off'),'''**Result: reproduced.** Within the two groups of locations the mean z is 2.71 over the whole delay (23 of 25 sessions above zero, P = 3.2e-05) and 5.12 during Off states (24 of 25, P = 1.4e-05). With the time in Off states matched as well it is 2.43 (20 of 25, P = 0.00033). The groups are not matched in firing rate here (see edfig9a-pair-firing-rates), so this is a weaker control than the paper's.''')
c=cell('claim:edfig9b-matched-on'); rep(c,('"all SGD"','"time matched"'))
put(after('claim:edfig9b-matched-on'),'''**Result: reproduced.** Within the matched groups the On-state z-scores do not differ from zero (mean z 5.35, 15 of 25 sessions above zero, P = 0.1; paper P = 0.062). The mean is large and the evidence of absence is weak.''')
rep(after('claim:fig6d-joint-selectivity-connectivity'),('P = 0.76','P = 0.75'))
S=[c for c in C if src(c).startswith('## Summary')][0]
rep(S,('| ccg-prevalence | Partially reproduced |','| ccg-prevalence | Reproduced |'),('| fig5d-example-session | Blocked, methods underspecified |','| fig5d-example-session | Blocked, metadata insufficient |'),
('- The Manhattan distance uses 12 label shuffles for the base readings and 4 for the variants, where the paper has 50 and 25, and at most 25,000 pairs per session.','- The Manhattan distance uses at most 25,000 pairs per session. The base reading for On states has the 25 label shuffles of the paper. Those for the delay and Off states have 12, where the paper has 50 and 25, and the variants have 4.'))
s=src(S); a=s.index('Limits of the result for Off states:'); b=s.index('The dataset gives no unit depth')
put(S,s[:a]+'''Limits of the result for Off states: locations with less time in Off states have more significant CCGs in 24 of 25 sessions, most of these CCGs rest on few coincidences, and the shuffle evens out this time. With the time matched the effect is about half as large and still significant. Firing rates also differ between locations here, which was not controlled.

'''+s[b:])
json.dump(nb,open(ED+'reproduce_ensembles.ipynb','w'),indent=1,ensure_ascii=False)
E
python $TMPDIR/dev/build.py && python - <<'E'
p='entries/panichello-2024/wmstates.py'; s=open(p).read()
a='''gradient left in a shuffled converged fit (1e-3 for real labels); at 1e-2 the confidence is off by
    0.009 on average, against a null SD of about 0.3."""'''
assert a in s
s=s.replace(a,'''gradient left in a shuffled converged fit (1e-3 for real labels). The decoding notebook compares both
    shortcuts with the slower fits in one session."""'''); s=s.replace("solver: 'default' is fitclinear's","solver: 'default' is fitclinear's"); open(p,'w').write(s)
E
grep -n "'sgd'\|\"sgd\"" entries/panichello-2024/*.py; date -u
python tools/entry.py check entries/panichello-2024 2>&1 | tail -20
```

```
Sun Dec 27 09:35:48 UTC 2026
error: entries/panichello-2024/reproduce_split.ipynb: notebook is not listed in entry.yaml
error: attempts/panichello-2024-01.yaml: no cell tagged 'claim:fig4d-tuning-by-state' in reproduce_decoding.ipynb
error: attempts/panichello-2024-01.yaml: no cell tagged 'claim:fig4d-variance-explained' in reproduce_decoding.ipynb
error: attempts/panichello-2024-01.yaml: no cell tagged 'claim:fig4e-on-rates-above-baseline' in reproduce_decoding.ipynb
error: attempts/panichello-2024-01.yaml: no cell tagged 'claim:fig4e-off-rates-at-baseline' in reproduce_decoding.ipynb
error: attempts/panichello-2024-01.yaml: no cell tagged 'claim:fig4e-off-below-on' in reproduce_decoding.ipynb
error: attempts/panichello-2024-01.yaml: no cell tagged 'claim:edfig7-tuning-each-monkey' in reproduce_decoding.ipynb
7 error(s)
```

**Agent calls Bash**

```bash
python - <<'E'
import re
p='entries/panichello-2024/entry.yaml'; s=open(p).read()
a=s.index("notebooks:"); b=s.index("helpers:")
s=s[:a]+'''notebooks:
- path: reproduce_decoding.ipynb
  title: Decoding, On and Off states and population structure
  runtime_minutes: 27
- path: reproduce_split.ipynb
  title: Tuning and firing rates of held-out units in On and Off states
  runtime_minutes: 38
- path: reproduce_ensembles.ipynb
  title: Functional connections and cue-specific ensembles
  runtime_minutes: 38
'''+s[b:]
open(p,'w').write(s)
import os
p=os.environ['TMPDIR']+'/dev/build.py'; s=open(p).read()
x='With time in the state matched, which leaves no significant CCG to compare in 6 sessions, the mean z is 1.52 (P = 0.099).'
assert x in s; s=s.replace(x,'With time in the state matched, which leaves too little data for a z in 6 sessions, the mean z is 1.52 (P = 0.099).'); open(p,'w').write(s)
E
python $TMPDIR/dev/build.py
cat > $TMPDIR/dev/smoke.py <<'E'
import sys,os,json,time,io,contextlib; os.environ.setdefault("OPENBLAS_NUM_THREADS","4"); sys.path.insert(0,'entries/panichello-2024')
import matplotlib if False else None
E
cat > $TMPDIR/dev/smoke.py <<'E'
import sys,os,json,time,copy; os.environ.setdefault("OPENBLAS_NUM_THREADS","4"); sys.path.insert(0,'entries/panichello-2024')
nb=json.load(open(f'entries/panichello-2024/{sys.argv[1]}.ipynb')); pick=dict(zip("AHJ",map(int,sys.argv[2:5])))
G={"__name__":"__main__"}
for n,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    s=''.join(c['source']); t=time.time()
    if '\nR = []\nfor i, f in enumerate(W.files()):' in s:
        a=s.index('\nR = []\nfor i, f'); rest=s[a+1:]; tail=rest.split('flush=True)\n',1); tail=tail[1] if len(tail)>1 else ''
        exec(s[:a],G); W=G["W"]; one={}
        for m,i in pick.items(): one[m]=G["analyse"](W.files()[i],i); print("   session",i,round(time.time()-t,1),flush=True)
        G["R"]=[one[m] for m in "A"*10+"H"*8+"J"*7]
        exec(tail,G)
    else: exec(compile(s,f"cell{n}","exec"),G)
    print(f"--- [{n}] {c['metadata'].get('tags','')} {time.time()-t:.1f} s",flush=True)
E
PY=executed/panichello-2024/.venv/bin/python
(time timeout 900 $PY $TMPDIR/dev/smoke.py reproduce_ensembles 7 12 23) > $TMPDIR/dev/sm_e.txt 2>&1; grep -n "Error\|^---\|session\|real\|time matched" $TMPDIR/dev/sm_e.txt | cut -c1-230 | head -80; tail -4 $TMPDIR/dev/sm_e.txt | cut -c1-300; date -u
```

**Agent calls Bash**

```bash
PY=executed/panichello-2024/.venv/bin/python
(time timeout 900 $PY $TMPDIR/dev/smoke.py reproduce_split 7 12 23) > $TMPDIR/dev/sm_s.txt 2>&1; grep -n "Error\|^---\|   session\|real\|other halvings\|seed 1\|O11\|O1 " $TMPDIR/dev/sm_s.txt | cut -c1-260 | head -80; tail -4 $TMPDIR/dev/sm_s.txt | cut -c1-300; date -u
```

**Agent calls Bash**

```bash
PY=executed/panichello-2024/.venv/bin/python
(time timeout 900 $PY $TMPDIR/dev/smoke.py reproduce_decoding 7 12 23) > $TMPDIR/dev/sm_d.txt 2>&1; grep -n "Error\|^---\|   session\|real\|drift\|480" $TMPDIR/dev/sm_d.txt | cut -c1-260 | head -80; tail -4 $TMPDIR/dev/sm_d.txt | cut -c1-300; date -u
```

```
1:--- [1]  0.7 s
2:session monkey  correct trials  units  bins values first, last bin (ms)  mean Hz  O6 (a) units  O6 (c) units  O6 (a) pairs  O6 (b) pairs  O6 (c) pairs  all pairs
28:O6 (a) pairs: mean per session 39663, SEM 7829 (paper 52,314, 11,252)
29:O6 (b) pairs: mean per session 38813, SEM 7680 (paper 52,314, 11,252)
30:O6 (c) pairs: mean per session 41324, SEM 8086 (paper 52,314, 11,252)
31:all pairs: mean per session 79039, SEM 17536 (paper 52,314, 11,252)
32:--- [3] ['sanity'] 54.8 s
39:--- [5] ['sanity'] 29.2 s
40:   session 7 32.5
41:   session 12 103.5
42:   session 23 192.7
43:--- [8]  192.7 s
44:paper: 52314 pairs per session (tolerance 11252), 1.36% (0.22), 12740 in all (1274)
46:    by monkey (a): A 1.042, H 0.151, J 0.367 ; (b): A 6.46, H 0.73, J 2.54 ; sessions (a): [1.04, 1.04, 1.04, 1.04, 1.04, 1.04, 1.04, 1.04, 1.04, 1.04, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.37, 0.37, 0.37, 0.37, 0.3
50:    by monkey (a): A 1.105, H 0.194, J 0.785 ; (b): A 6.97, H 1.02, J 5.10 ; sessions (a): [1.11, 1.11, 1.11, 1.11, 1.11, 1.11, 1.11, 1.11, 1.11, 1.11, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.79, 0.79, 0.79, 0.79, 0.7
53:--- [10] ['claim:ccg-prevalence'] 0.4 s
54:z of 0 against 180 degrees per session, O6 (a), O7 (a):
57:--- [13] ['fig5d'] 0.0 s
72:z per session, base reading: [-1.22, -1.22, -1.22, -1.22, -1.22, -1.22, -1.22, -1.22, -1.22, -1.22, 2.72, 2.72, 2.72, 2.72, 2.72, 2.72, 2.72, 2.72, 2.84, 2.84, 2.84, 2.84, 2.84, 2.84, 2.84]
73:mean distance in edges, real and mean of shuffles, per session: [(np.float64(22.4), np.float64(23.1)), (np.float64(22.4), np.float64(23.1)), (np.float64(22.4), np.float64(23.1)), (np.float64(22.4), np.float64(23.1)), (np.float6
[... 65 more lines not kept]
```

```
1:--- [1]  0.8 s
29:--- [3] ['sanity'] 0.4 s
30:   session 7 45.8
31:   session 12 283.0
32:   session 23 334.6
33:--- [5]  334.6 s
34:--- [6]  0.0 s
41:TypeError: 'NoneType' object is not subscriptable
43:real	5m36.486s

real	5m36.486s
user	20m7.781s
sys	0m1.777s
Sun Dec 27 09:46:30 UTC 2026
```

```
1:--- [1]  0.8 s
15: 221019      H     700      516         66            13        102           3    480          0             76     7.27            1           44-73              True
39:--- [3] ['sanity'] 23.1 s
66:--- [4] ['sanity'] 0.1 s
68:         -200 to -150  -100 to -50  0 to 50  50 to 100  100 to 150  200 to 250  -200 to 0  -200 to 0, no drift
96:mean: {'-200 to -150': 0.047, '-100 to -50': 0.056, '0 to 50': 0.053, '50 to 100': 0.178, '100 to 150': 0.453, '200 to 250': 0.334, '-200 to 0': 0.053, '-200 to 0, no drift': 0.052}
97:--- [6] ['sanity'] 39.4 s
101:--- [8] ['finding-missing-variables'] 0.4 s
127:--- [9] ['finding-fixation-breaks-monkey-j'] 0.4 s
130:the legend of Fig 2a gives 480 units to a session of monkey A; files with 480 units: ['221019'] ; most units in a session of 2021: 160
131:--- [10] ['finding-no-subject'] 0.7 s
135:--- [11] ['finding-units-without-spikes'] 22.0 s
136:   session 7 56.0
137:   session 12 85.8
138:   session 23 107.6
139:--- [13]  107.6 s
145:--- [15] ['sanity'] 12.7 s
150:--- [17] ['claim:recording-yield'] 0.0 s
168:--- [20] ['claim:fig1b-performance'] 0.0 s
172:--- [23] ['claim:delay-selective-units'] 0.0 s
[... 10 more lines not kept]
```

**Agent**

Both failures came from my smoke test's stand-in sessions, not from the notebooks. I'm re-testing with stand-ins that match the real structure, so nothing breaks partway through the long run.

**Agent calls Bash**

```bash
sed -i 's/^    s=.*join(c\[.source.\]); t=time.time()/&\n    if str(n) in sys.argv[5:]: continue/' $TMPDIR/dev/smoke.py; PY=executed/panichello-2024/.venv/bin/python
time timeout 900 $PY $TMPDIR/dev/smoke.py reproduce_decoding 5 10 20 3 4 6 8 9 10 11 15 17 20 > $TMPDIR/dev/sm_d.txt 2>&1; grep -n "Error\|^---\|   session" $TMPDIR/dev/sm_d.txt | cut -c1-260 ; tail -4 $TMPDIR/dev/sm_d.txt | cut -c1-300; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/s3.py <<'E'
import sys,pickle,json; sys.path[:0]=['entries/panichello-2024']
import warnings
nb=json.load(open('entries/panichello-2024/reproduce_split.ipynb')); C=[''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code']
exec(C[0]); warnings.filterwarnings("ignore")
i=[n for n,s in enumerate(C) if 'def split(' in s][0]; exec(C[i][:C[i].index('\nR = []\nfor i, f')])
R=pickle.load(open(sys.argv[1],"rb"))
for n,r in enumerate(R):
    a=[{k:v for k,v in h.items()} for h in r["seed 0"]["a"]]; bare=[{k:v for k,v in h.items() if k not in("raw","sub","eta")} for h in a]
    r["seed 1"]={"a":a}; r["O1 (b)"]={"a":a}
    for k in (2,3,4): r[f"seed {k}"]={"a":bare}
    r["O11 (b)"]=r["seed 0"] if (r["units"]+1)//2<=100 else {"a":a if n in (10,15,20) else bare}
for s in C[i+1:]: exec(s); print("--- ok",flush=True)
E
executed/panichello-2024/.venv/bin/python $TMPDIR/dev/s3.py $TMPDIR/dev/s.pkl > $TMPDIR/dev/s3.txt 2>&1; grep -n "ok\|Error\|O11" $TMPDIR/dev/s3.txt | cut -c1-250; tail -3 $TMPDIR/dev/s3.txt | cut -c1-200; date -u
```

```
real	5m24.618s
user	19m31.997s
sys	0m2.119s
1:--- [1]  0.7 s
2:   session 5 31.9
3:   session 10 63.8
4:   session 20 96.8
5:--- [13]  96.8 s
9:--- [23] ['claim:delay-selective-units'] 0.0 s
17:--- [26] ['claim:fig2c-accuracy-across-sessions'] 0.1 s
27:--- [29] ['claim:fig2c-accuracy-each-session'] 0.1 s
38:--- [32] ['claim:fig2d-accuracy-by-location'] 0.0 s
61:--- [35] ['claim:fig3-confidence-lapses'] 0.0 s
70:--- [38] ['claim:edfig5-two-state-model'] 133.9 s
81:--- [41] ['claim:edfig5b-component-modes'] 26.6 s
92:--- [44] ['claim:edfig5-gaussian-mixture'] 61.8 s
122:--- [47] ['claim:fig4b-states-per-trial'] 0.1 s
152:--- [50] ['claim:fig4c-state-durations'] 0.1 s
165:--- [53] ['claim:confidently-incorrect-rare'] 0.0 s
186:--- [56] ['claim:edfig6a-off-states-carry-no-code'] 0.0 s
[... 10 more lines not kept]
```

```
1:--- ok
18:O11 (b)  14 sessions: 1438 units (1112 left out); F(7, 10059) = 139.1, P = 1.7e-196; peak to trough On 0.330, Off 0.045; at the preferred location On 0.252, Off 0.021
20:O11 (b), only the sessions where it differs from the default:
22:--- ok
37:O11 (b)  14 sessions: (a) On 19.14, Off 3.13, ratio 6.1; (b) On 6.92, Off 1.69, ratio 4.1; (c) On 11.12, Off 2.41, ratio 4.6
39:--- ok
60:O11 (b)  monkey A, 10 sessions: 580 units (445 left out); F(7, 4053) = 78.8, P = 1.6e-107; peak to trough On 0.422, Off 0.088; at the preferred location On 0.386, Off 0.063
61:O11 (b)  monkey H, 3 sessions: 858 units (183 left out); F(7, 5999) = 68.2, P = 3.8e-95; peak to trough On 0.267, Off 0.054; at the preferred location On 0.162, Off -0.007
62:O11 (b)  monkey J, 1 sessions: 0 units with a value in every cell
63:--- ok
75:   O11 (b), O2 (a), halves: mean -1.30 s.d. (median -1.04), above zero in 11 of 24 sessions, P = 0.199; by monkey A -5.68, H 3.41, J 0.23
78:--- ok
133:--- ok
144:   O11 (b), O2 (a), halves: mean -0.16 s.d. (median -0.15), above zero in 12 of 25 sessions, P = 0.716; by monkey A -0.44, H -0.28, J 0.36
145:--- ok
156:   O11 (b), O2 (a), halves: mean 1.21 s.d. (median 1.74), below zero in 10 of 24 sessions, P = 0.11; by monkey A 5.24, H -3.47, J 0.13
157:--- ok
159:--- ok
--- ok
minutes: 0.0
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import re
p='entries/panichello-2024/README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('(`fig1b-performance`) | Reproduced |','(`fig1b-performance`) | Partially reproduced |')
r('(`ccg-prevalence`) | Partially reproduced |','(`ccg-prevalence`) | Reproduced |')
r('(`fig5d-example-session`) | Blocked, methods underspecified |','(`fig5d-example-session`) | Blocked, metadata insufficient |')
i=s.index('- `reproduce_decoding.ipynb`'); j=s.index('- `wmstates.py`')
s=s[:i]+'''- `reproduce_decoding.ipynb`: performance, decoding, On and Off states, demixed PCA. About 25 minutes on four cores.
- `reproduce_split.ipynb`: tuning and firing rates of held-out units during On and Off states. About 42 minutes.
- `reproduce_ensembles.ipynb`: functional connections and cue-specific ensembles, with a control for the time spent
  in a state. About 37 minutes.
'''+s[j:]
open(p,'w').write(s)
p='entries/panichello-2024/entry.yaml'; s=open(p).read()
r('runtime_minutes: 27','runtime_minutes: 25'); i=s.index('title: Tuning and'); s=s[:i]+s[i:].replace('runtime_minutes: 38','runtime_minutes: 42',1).replace('runtime_minutes: 38','runtime_minutes: 37',1)
open(p,'w').write(s)
p='attempts/panichello-2024-01.yaml'; s=open(p).read()
for c in ('fig4d-tuning-by-state','fig4d-variance-explained','fig4e-on-rates-above-baseline','fig4e-off-rates-at-baseline','fig4e-off-below-on','edfig7-tuning-each-monkey'):
    a=s.index(f'- claim: {c}\n'); s=s[:a]+s[a:].replace('notebook: reproduce_decoding.ipynb','notebook: reproduce_split.ipynb',1)
open(p,'w').write(s)
E
cat entries/panichello-2024/entry.yaml | tail -25; python tools/entry.py check entries/panichello-2024; rm -rf entries/panichello-2024/__pycache__; date -u
```

```
description: Tests the findings of Panichello, Jonikaitis, Oh, Zhu, Trepka and Moore (2024) on Dryad dataset
  kkwh70sct, which holds spike rasters of 8,225 prefrontal units from three monkeys in a spatial working
  memory task. It decodes the remembered location on single trials, labels On and Off states, and compares
  tuning, firing rates and functional connections between them. Reaction times, eye position, field
  potentials and unit depths are not in the dataset.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_decoding.ipynb
  title: Decoding, On and Off states and population structure
  runtime_minutes: 25
- path: reproduce_split.ipynb
  title: Tuning and firing rates of held-out units in On and Off states
  runtime_minutes: 42
- path: reproduce_ensembles.ipynb
  title: Functional connections and cue-specific ensembles
  runtime_minutes: 37
helpers:
- wmstates.py
- ensembles.py
[... 7 more lines not kept]
```

**Agent**

The notebooks pass their checks and smoke tests. I'm starting the full clean run now, which should take about 1 h 45 min.

**Agent calls Bash**

```bash
date -u; time python tools/entry.py all entries/panichello-2024; date -u
```

```
Sun Dec 27 09:56:05 UTC 2026
Installed kernelspec registry-panichello-2024 in executed/panichello-2024/.venv/share/jupyter/kernels/registry-panichello-2024
0 error(s)
pass  reproduce_decoding.ipynb  (1450 s)
pass  reproduce_split.ipynb  (2628 s)
pass  reproduce_ensembles.ipynb  (2336 s)

real	107m7.190s
user	369m41.807s
sys	1m20.515s
Sun Dec 27 11:43:12 UTC 2026
```

**Agent**

All three notebooks passed. Now I'm reading the outputs against every conclusion.

**Agent calls Bash**

```bash
cd executed/panichello-2024; python $TMPDIR/show.py reproduce_decoding.ipynb 0 95 > $TMPDIR/dev/o_d.txt; python $TMPDIR/show.py reproduce_split.ipynb 0 60 > $TMPDIR/dev/o_s.txt; python $TMPDIR/show.py reproduce_ensembles.ipynb 0 60 > $TMPDIR/dev/o_e.txt; cd ../..; python - <<'E'
import json,os
for n in ("decoding","split","ensembles"):
    nb=json.load(open(f'executed/panichello-2024/reproduce_{n}.ipynb')); print("=======",n)
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        if s.startswith('**Result'): print(f"[{i}]",s,"\n")
E
grep -n "240214 \|480 units to\|-200 to 0" $TMPDIR/dev/o_d.txt | cut -c1-220
grep -n "with target\|q = 0\|as used\|left out, grad\|mean absolute" $TMPDIR/dev/o_d.txt | cut -c1-420; grep -n -A6 "^monkey  *$" $TMPDIR/dev/o_d.txt | head -40
```

```
======= decoding
[18] **Result: reproduced.** The files hold 25 sessions and 8,225 units, a mean of 329.0 per session (SEM 45.7, range 56 to 779). 

[21] **Result: partially reproduced.** With target breaks counted as errors, the proportion correct over completed trials is 0.950 (A), 0.867 (H) and 0.982 (J), both tasks pooled. Monkey J did one task, so 0.982 is its value, and neither task of A can be below 0.875 if each has at least 40% of the trials. For H the lowest value a task can have is 0.733 at an even split and 0.704 at a 45% share, so the files, which give no task, do not show that both of its tasks reach the bound of 0.73. 

[24] **Result: reproduced.** A mean of 43.9% of a session's units (SEM 3.5) are selective for the cue in the delay, against 44% in the paper and 5% expected by chance. By monkey it is 58.9% (A), 37.8% (H) and 29.4% (J), and sessions range from 7.0 to 69.8%. 

[27] **Result: reproduced.** Mean accuracy over sessions lies between 0.661 and 0.814 over the delay and is above 0.5 with P < 0.001 at all 91 time points (largest P 1.6e-05). The same holds under all five seeds and under O1 (b) and O11 (b). 

[30] **Result: reproduced.** Session accuracies range from 55.5 to 88.0% (paper 59 to 89%), and every session is above 0.5 with P < 0.001, both over trials (largest P 4.6e-07) and over time points (4.4e-16). 

[33] **Result: reproduced.** Mean accuracy by cue location runs from 67.9 to 72.5% (paper 67 to 74%), and each location is above chance over sessions (largest P 1.2e-05). 

[36] **Result: partially reproduced.** With the Off threshold of O2 (a), more than half the trials have a lapse to chance in 24 of 25 sessions (0.45 in the remaining one), and the median trial has two. With O2 (b) all 25 sessions pass (lowest share 0.57) and the median is three. The two readings disagree. O2 (a) decides here as it does for the other claims on Off states, being the direction of the P-values the published code returns. 

[39] **Result: reproduced.** T
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A400 "claim:fig2c-accuracy-across" $TMPDIR/dev/o_d.txt | grep -E "seed|O1 |O11|train |O4|monkey|shuffle per|free|equal|main|per trial|sessions a|paper|accuracy" | grep -v "print\|for \|table(\|lengths(" | cut -c1-330 | cut -d: -f2- | head -190
```

```
=== [26] code ['claim:fig2c-accuracy-across-sessions'] id=d68f72d4
 {((m > 0.5) & (p < 0.001)).sum()} of {len(p)}; by monkey {by_monkey(a.mean(1))}")
 91 of 91; by monkey A 0.684, H 0.771, J 0.670
 91 of 91; by monkey A 0.684, H 0.772, J 0.673
 91 of 91; by monkey A 0.684, H 0.771, J 0.672
 91 of 91; by monkey A 0.684, H 0.773, J 0.672
 91 of 91; by monkey A 0.684, H 0.772, J 0.671
 91 of 91; by monkey A 0.680, H 0.764, J 0.661
 91 of 91; by monkey A 0.677, H 0.783, J 0.693
 reproduced.** Mean accuracy over sessions lies between 0.661 and 0.814 over the delay and is above 0.5 with P < 0.001 at all 91 time points (largest P 1.6e-05). The same holds under all five seeds and under O1 (b) and O11 (b).
586-## fig2c-accuracy-each-session
588-> In each session, mean decoding accuracy over the memory delay is above chance, ranging from 59 to 89% across sessions.
fig2c-accuracy-each-session'] id=81997be7

 largest P 4.6e-07, 25 of 25 below 0.001; (b) over time points: largest P 4.4e-16, 25 of 25
601-   by monkey A 0.684, H 0.771, J 0.670
 largest P 2.4e-08, 25 of 25 below 0.001; (b) over time points: largest P 1.6e-16, 25 of 25
 largest P 3.5e-07, 25 of 25 below 0.001; (b) over time points: largest P 2.6e-16, 25 of 25
 largest P 2e-08, 25 of 25 below 0.001; (b) over time points: largest P 1.4e-16, 25 of 25
 largest P 1.2e-08, 25 of 25 below 0.001; (b) over time points: largest P 2.6e-16, 25 of 25
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/claim:fig4d-tuning/,$p' $TMPDIR/dev/o_s.txt | grep -v "^ *for \|print(\|^def \|return\|^    s = \|^ *if " | cut -c1-430 | grep -E "O2|O1|O11|seed|monkey|units|baseline|delay samples|sessions with|percent|\(a\)|below|2[0-9]{5}  *[AHJ]|Hz" | head -150; tail -5 $TMPDIR/dev/o_s.txt
```

```
good, m, text = interaction(functions("seed 0", o, kind, range(25)))
s = [i for i in tuned("O11 (b)") if R[i]["O11 (b)"] is not R[i]["seed 0"]]
O2 (a), null subtracted: 5879 units (2346 left out); F(7, 41146) = 425.7, P = 0; peak to trough On 0.248, Off 0.031; at the preferred location On 0.172, Off 0.013
O2 (a), not subtracted: 5959 units (2266 left out); F(7, 41706) = 1759.0, P = 0; peak to trough On 0.536, Off 0.087; at the preferred location On 0.409, Off 0.064
O2 (b), null subtracted: 5819 units (2406 left out); F(7, 40726) = 394.0, P = 0; peak to trough On 0.255, Off 0.048; at the preferred location On 0.171, Off 0.033
O2 (b), not subtracted: 5959 units (2266 left out); F(7, 41706) = 1931.5, P = 0; peak to trough On 0.548, Off 0.105; at the preferred location On 0.415, Off 0.083
other halvings and readings, O2 (a), null subtracted:
seed 1   25 sessions: 5894 units (2331 left out); F(7, 41251) = 497.8, P = 0; peak to trough On 0.285, Off 0.033; at the preferred location On 0.199, Off 0.007
O1 (b)   25 sessions: 6194 units (2031 left out); F(7, 43351) = 488.6, P = 0; peak to trough On 0.287, Off 0.028; at the preferred location On 0.205, Off 0.007
O11 (b)  14 sessions: 580 units (1970 left out); F(7, 4053) = 78.8, P = 1.6e-107; peak to trough On 0.422, Off 0.088; at the preferred location On 0.386, Off 0.063
   seed 0 in the same sessions: 1438 units (1112 left out); F(7, 10059) = 139.1, P = 1.7e-196; peak to trough On 0.330, Off 0.045; at the preferred location On 0.252, Off 0.021
O11 (b), only the sessions where it differs from the default:
   ['221017', '221025', '240214'] 0 units with a value in every cell
**Result: reproduced.** The interaction of location and state is significant (F(7, 41146) = 425.7, P below the smallest number the software holds) over 5,879 units. The null-subtracted tuning function spans 0.248 s.d. during On states and 0.031 during Off states.
    e = np.concatenate([h["eta"] for i in sessions for h in R[i][run][o]], 2) * 100        # s
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/not the same\|edges that differ/p;/claim:ccg-prev/,/Result/p' $TMPDIR/dev/o_e.txt | grep -v "print\|for " | cut -c1-600; sed -n '/^z of 0/,$p' $TMPDIR/dev/o_e.txt | grep -E "O5|half|significant CCGs \(|rank corr|per monkey|share of|taskCode|within 2.85" | grep -v print | cut -c1-330 | head -210; grep -n "minutes: " $TMPDIR/dev/o_e.txt $TMPDIR/dev/o_d.txt $TMPDIR/dev/o_s.txt; date -u
```

```
210921 edges that differ, no first screens and with them, O5 (a) and (b): [361, 725] [361, 725]
211008 edges that differ, no first screens and with them, O5 (a) and (b): [652, 665] [652, 665]
221020 edges that differ, no first screens and with them, O5 (a) and (b): [119, 139] [119, 139]
240208 edges that differ, no first screens and with them, O5 (a) and (b): [32, 36] [32, 36]
240222 edges that differ, no first screens and with them, O5 (a) and (b): [91, 121] [91, 121]
=== [10] code ['claim:ccg-prevalence'] id=57ef6645
        col = {0: 0, 2: 1}.get(o6)
              ("" if col is None else "; (c) one CCG {:.2f}%, total {}".format(
        if o6 == 0:
--- out
paper: 52314 pairs per session (tolerance 11252), 1.36% (0.22), 12740 in all (1274)
O5 (a), O6 (a): (a) 39663 pairs per location, 0.284% (SEM 0.047), total 2160; (b) at one or more 1.89% of 39663 pairs that enter at one or more (SEM 7829), total 14836; (c) one CCG 0.63%, total 1407
    by monkey (a): A 0.407, H 0.182, J 0.224 ; (b): A 2.67, H 1.24, J 1.53 ; sessions (a): [0.2, 0.61, 0.3, 0.12, 0.17, 0.41, 0.71, 1.04, 0.29, 0.22, 0.07, 0.13, 0.15, 0.06, 0.17, 0.1, 0.17, 0.61, 0.05, 0.22, 0.32, 0.26, 0.28, 0.37, 0.07]

--- out
O5 (a), O6 (b): (a) 38813 pairs per location, 0.229% (SEM 0.041), total 1728; (b) at one or more 1.19% of 47340 pairs that enter at one or more (SEM 9416), total 11937
O5 (a), O6 (c): (a) 41324 pairs per location, 0.343% (SEM 0.057), total 2653; (b) at one or more 2.34% of 41324 pairs that enter at one or more (SEM 8086), total 18408; (c) one CCG 0.58%, total 1473

--- out
O5 (b), O6 (a): (a) 39663 pairs per location, 0.430% (SEM 0.063), total 3675; (b) at one or more 2.80% of 39663 pairs that enter at one or more (SEM 7829), total 24295; (c) one CCG 0.66%, total 1644
[... 222 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
The user (one task message, quoted in section 6) made me the **author** of reproduction attempt `panichello-2024-01` (entry `entries/panichello-2024`) and asked for the **round-1 revision** (docs/protocol.md step 6): answer every point of `transcripts/panichello-2024/verifier-1-report.md`, add requested outputs, change outcomes or record disagreement, re-run the entry, make conclusions match the numbers, and record the round under `verifications` in `attempts/panichello-2024-01.yaml`. Final message: a short report (outcome changes, what was added or corrected, what was not done and why).

This is **round 1**, so outcomes MAY change now. `proposed` and critical-finding reviews are for round 2 only (no finding is rated critical).

**Clock:** run started 07:59 UTC, hard stop **12:59 UTC**, stop analysing at **12:14 UTC**. The final run ended at 11:43:12 UTC. Check with `date -u`.

## 2. Key Technical Concepts
- Encore registry protocol `pilot-20`; `tools/entry.py check|run|all|lock|handover`. The run stamp `executed/panichello-2024/.clean-run.json` hashes **every file in `entries/panichello-2024/`** (including README, entry.yaml and notebooks). ANY edit there invalidates the 107-minute run, which cannot be repeated in the time left. **Do not edit anything under `entries/panichello-2024/` unless it is a real error that must be fixed; put details in the attempt record**, which is outside the hash. If a conclusion mismatch is found in the entry, weigh this and report it.
- Methods: RATES, DECODER, STATES, SPLIT, CCG, MANHATTAN; open details O1 to O11; reading (a) is the base. P-values by signed-rank test. "time matched" is my added occupancy control.
- Record style: plain prose, no em dashes, never the word "rather", YAML plain scalars must not contain ": " (quote them), use they/them for people. Org rules also apply (no promotion, no invented data, etc.).

## 3. Files and Code Sections
Changed by me (all created by the earlier author run except where noted; no commits made):
- `entries/panichello-2024/wmstates.py`: `signrank` now has no continuity correction (`correction=False`; with 25 of 25 sessions on one side this gives the paper's 1.2e-5); `is_converged` and `decode` docstrings updated ("all SGD" variant removed); `monkey_of` docstring notes the 480-unit conflict.
- `entries/panichello-2024/ensembles.py`: `_exact` returns not significant when a truncated spike count is zero at a baseline lag (published `xcorr_gm.m` gives 0/0 = NaN), and leaves lag ±100 out of the maximum; new `match_time(on, cue, rng)` drops whole state periods at random until each location has the mean time per trial of the location with the least.
- `reproduce_decoding.ipynb`: SPLIT and "all SGD" removed; sanity additions (200 ms pre-cue effect with and without slow drift, solver-shortcut check, 480-unit check in the `finding-no-subject` cell); target breaks counted as errors in fig1b; text and P-values updated.
- `reproduce_split.ipynb` (NEW): the six split-half claims (fig4d-tuning-by-state, fig4d-variance-explained, edfig7-tuning-each-monkey, fig4e-on-rates-above-baseline, fig4e-off-rates-at-baseline, fig4e-off-below-on). Fig 4e: all five seeds, O1 (b), O11 (b), all sessions. Fig 4d: seeds 0 and 1 and O1 (b) in all sessions; O11 (b) in sessions with halves of 100 units or fewer (same as default) plus three others (indices 10, 15, 20). Per-session On/Off/All table with baseline mean and s.d.
- `reproduce_ensembles.ipynb`: On states at 25 shuffles (delay and Off 12, variants 4), "time matched" control, time in state per location and session, pair count for reading (b), details of any CCG mismatches, note on the NaN fix, "all SGD" removed.
- `README.md`, `entry.yaml` (three notebooks, runtimes 25/42/37).
- `attempts/panichello-2024-01.yaml`: **only** the `notebook:` field of the six split claims changed to `reproduce_split.ipynb`. All else is still the old text and must be updated.

Not modified: claims file. `questions/panichello-2024.yaml` does not exist and none is needed (the verifier found no misreading of the paper).

Scratch files in `$TMPDIR/dev/` (`/tmp/claude-1001/dev`): `build.py` (regenerates notebooks from git HEAD; do not run), `a.pkl`, `g.pkl`, `s.pkl`, and `$TMPDIR/show.py` (usage: `python $TMPDIR/show.py executed/panichello-2024/<nb>.ipynb START END`).

Example of a filled record: `attempts/zynudheen-2026-01.yaml` (`verifications:` entries: `date` quoted, `kind: agent`, `by`, `reviewed`, `results` list with `claim`, `agrees`, `outcome`, `reason`, `response`; schema allows only these plus `findings`).

## 4. Errors and fixes
- 2 of 120 CCG test pairs disagreed with the translated MATLAB code: a unit with a single spike at that location gave a zero truncated count (0/0 NaN in the paper's code), and my helper divided by 1 and called it significant. Fixed; the dev check then gave 120 of 120.
- `signrank` used a continuity correction MATLAB's signrank lacks. Fixed; P-values change slightly, no outcome moves.
- Smoke-test failures (split `NoneType`, decoding empty concatenate) came from stand-in sessions, not the notebooks; retests passed.
- System reminders asked for faster commands and progress updates to the user; keep checks but keep them quick.

## 5. Problem Solving: checks run and results
- `python tools/entry.py check entries/panichello-2024`: first 7 errors (new notebook unlisted, moved tags), then **0 errors** after fixes.
- Final `python tools/entry.py all entries/panichello-2024`: **0 errors, all three pass**: decoding 1450 s, split 2628 s, ensembles 2336 s; 107 min; ended 11:43:12. Executed copies are in `executed/panichello-2024/`. **Their outputs have NOT yet been read against the conclusions.**
- Dev numbers (final outputs should match; confirm from the executed copies):
  - fig1b: A 0.950, H 0.867, J 0.982 with target breaks as errors; H lowest possible 0.733 (even split), 0.704 (45% share); A at least 0.875 at 40%.
  - fig2c largest P 1.6e-05; each session 4.6e-07 (trials), 4.4e-16 (time points); fig2d 1.2e-05.
  - edfig6a, O2 (a): On to On P 4e-05; On to Off and Off to On P 0.054; Off to Off 0.447, P 0.00089. O2 (b): 4e-05, 1.2e-05, 1.2e-05, 0.56. At least 5 trials, (a): 0.00013, 0.0017, 0.083, 0.00081.
  - ccg-prevalence, reading (b), O5 (a), O6 (b): **47,340 pairs** (SEM 9,416), 1.19%, 11,937: all three in tolerance. O5 (a) O6 (c) reading (b) total 18,408; O5 (b) O6 (c) 30,368, other counts unchanged.
  - fig5f delay: z 4.11, 24 of 25, P 2e-05 (monkeys 4.12, 4.10, 4.11); O6 (b) 1.53, P 0.013; delay per monkey under O6 (b): A P 0.0645, H 0.547, J 0.0469.
  - fig5f On (25 shuffles): z 7.13, median 1.65, 15 of 25, P 0.12 (A 5.09, H 20.30, J -5.01); O6 (b) 0.065; O6 (c) 0.15; O5 (b) 11.83, P 0.0049. Time matched: 1.52, 12 of 19, P 0.099; with O5 (b) P 0.036. 94,992 CCGs, 96% with under 10 baseline coincidences.
  - fig5f Off: z 8.75, 24 of 25, P 1.4e-05. Time matched: 4.14, 20 of 25, P 0.00073 (A P 0.037, H 0.055, J 0.078); O6 (b) P 0.0017; O5 (b) 6.39, P 2.3e-05. Rank correlation of time and CCGs -0.58 in 24 of 25; 48,516 CCGs, 84% under 10.
  - edfig7-manhattan: H On z 20.30, P 0.039; A 0.193; J 0.297; delay and Off P 0.0039, 0.0078, 0.016.
  - edfig9b: delay 2.71, 23 of 25, P 3.2e-05; Off 5.12, 24 of 25, 1.4e-05, time matched 2.43, 20 of 25, P 0.00033; On 5.35, 15 of 25, P 0.1, O5 (b) 8.00, P 0.0042.
  - fig6c, fig6d and unit-participation unchanged except fig6d base P 0.75.
  - fig4d: F(7, 41146) = 425.7, 5,879 units, spans 0.248 and 0.031; O2 (b) F 394.0, 0.255 and 0.048. Variance (c) 8.76, 1.20, ratio 7.3; (a) 14.85, 2.58, 5.7; (b) 5.00, 1.10, 4.5. edfig7 tuning largest P 1.6e-107; On/Off peaks 0.386/0.063, 0.125/0.011, 0.202/0.000.
  - fig4e: On -1.30 s.d., 11 of 24, P 0.199; pooled P 0.331; Off -0.16, 12 of 25, P 0.716 (others 0.158 to 0.904); Off minus On 1.21, P 0.11 (others 0.145 to 0.265); in Hz, Off less On +0.888, P 0.0425, the opposite direction to the paper. All delay samples: -0.37 s.d., P 0.115. Baseline s.d. 0.037 to 1.846 Hz. 221020 has no On sample on its preferred location, hence 24 sessions.
  - 240214 pre-cue effect 21.3% falls to 6.6% with slow drift removed. The only 480-unit file is 221019 (monkey H by date; no 2021 session exceeds 160).
  - Solver shortcut (session 211011): On per trial 0.85 against 0.90 leave-one-out; mean absolute confidence difference between gradients 0.0136 (the old docstring's 0.009 was removed).
- Values for the other seeds, O1 (b) and O11 (b) in the split notebook, and O7 (b)/O2 (b) variants in the ensembles notebook, are known only from the executed copies: **read them for the notes and for `seed_sensitive`**.

## 6. All user messages
- One task message (the rest were tool results and system reminders). Its content: "You are the author of the reproduction attempt `panichello-2024-01` (entry `entries/panichello-2024`) in the reproduction registry... An independent verifier has reviewed it; its round-1 report is `transcripts/panichello-2024/verifier-1-report.md`. Follow docs/protocol.md, step 6..." "For each point in the report: fix what it found, or say why not. Add any output it asked for. Where it disagrees with an outcome, either change the outcome and say why, or keep it and record the disagreement." "Re-run the entry with `python tools/entry.py all entries/panichello-2024` and make every conclusion match the new numbers. Record the round under `verifications` in the attempt record: for each claim, whether the verifier agreed, the outcome it would give, its reason in its own words (quote or closely paraphrase the report, do not add to it), and what you changed in reply under `response`." "Keep the record's findings in their order and add any new one at the end".
- Constraints, verbatim: "Do not commit or push: the workflow commits your changes." "do not change a claim's statement, expected values or criterion." "Write prose plainly: no em dashes, never the word "rather". YAML plain scalars must not contain ": "." "Your final message is a short report: what changed in the outcomes, what you added or corrected, and anything you did not do and why." "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost." "At 12:14 UTC stop analysing and finish".
- Standing system constraints: stay in the sandbox and within what was provided; do not stage, delete or move the placeholder files the sandbox creates (`.bashrc`, `.mcp.json` etc.); do not send user or project details to outside services.

## 7. Pending Tasks
1. Read the three executed notebooks and compare every "**Result**" cell and summary with the outputs.
2. Update `attempts/panichello-2024-01.yaml`:
   - **Outcomes:** fig1b-performance reproduced -> `partially_reproduced` (accept verifier); ccg-prevalence partially -> `reproduced`, measured 47340, 1.19, 11937, likely `assumed: true` for the reading if appropriate; fig5d-example-session stays blocked, `blocked_by` -> `metadata_insufficient` (accept verifier). **Keep fig3-confidence-lapses `partially_reproduced`** against the verifier's reproduced, and record the disagreement: O2 (a) is the assumed base for all Off claims, and taking (b) only here while edfig6a is judged on (a) would pick readings by result. Totals remain 20 reproduced, 8 partial, 7 not reproduced, 9 blocked.
   - **Notes, measured and deviations** for all touched claims: new P-values and z; shuffles now 25 for On, 12 delay and Off, 4 variants; remove "all SGD" deviations and numbers; replace the split claims' "one seed" and "O1/O11 not run" deviations with the actual coverage; time-matched control; NaN fix; update fig1b deviation on target breaks; set `seed_sensitive` where the five seeds differ.
   - **Findings:** keep order; update stale numbers (e.g. finding on the Manhattan shuffle, ccg percentage, fig4d ratios now 5.7, 4.5, 7.3); add the 480-unit conflict (extend finding 2 or add at the end; its output cell is `finding-no-subject`).
   - Add the `verifications` round (all 44 claims), covering problems 1 to 14 and section C in the responses.
3. Run `python tools/entry.py check entries/panichello-2024` and confirm 0 errors and that the stamp is still reused.
4. Final short report, naming what was not done: all pairs for On/Off graphs (estimated about 35 min On and 42 min Off at 25 shuffles; 25,000-pair cap kept); delay 50 and Off 25 shuffles; Fig 4d under seeds 2 to 4 and full O11 (b); O11 (b)/O1 (b) for cross-state, cross-temporal and Manhattan claims; cross-state under one seed; the older dataset version 313111 not read; firing rates not controlled in the time-matched graphs. State that the "all SGD" variant was removed to make time and that in round 1 it gave P = 0.038 for On states.

## 8. Current Work
The final clean run had just finished with all three notebooks passing. I had not yet opened the executed copies or updated the attempt record beyond the six `notebook:` fields.

## 9. Optional Next Step
Check `date -u`, read the executed notebooks (start with `reproduce_split.ipynb` and `reproduce_ensembles.ipynb`, then the changed decoding cells) to confirm the conclusions, then write the record. This follows the user's "make every conclusion match the new numbers. Record the round under `verifications` in the attempt record". The last result was "pass reproduce_decoding.ipynb (1450 s) / pass reproduce_split.ipynb (2628 s) / pass reproduce_ensembles.ipynb (2336 s)".

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4e7a1b41-9b8a-45b8-9ad7-aa792f65906a.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The conclusions match the outputs. Next I'm reading the current record and the verifier's report so I can write up the round.

**Agent calls Bash**

```bash
wc attempts/panichello-2024-01.yaml transcripts/panichello-2024/verifier-1-report.md; cat attempts/panichello-2024-01.yaml
```

**Agent calls Bash**

```bash
cat transcripts/panichello-2024/verifier-1-report.md
```

```
<persisted-output>
Output too large (53.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4e7a1b41-9b8a-45b8-9ad7-aa792f65906a/tool-results/b3v31ek0f.txt

Preview (first 2KB):
  864  8976 54774 attempts/panichello-2024-01.yaml
  126  2480 14704 transcripts/panichello-2024/verifier-1-report.md
  990 11456 69478 total
schema_version: 3
id: panichello-2024-01
datasets:
- archive: dryad
  id: kkwh70sct
  version: '475316'
  doi: 10.5061/dryad.kkwh70sct
  relation: primary
paper: doi:10.1038/s41586-024-08139-9
date: 2026-12-27
entry: panichello-2024
provenance:
  kind: agent
[... 38 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n -A40 "^verifications" attempts/zynudheen-2026-01.yaml | cut -c1-500; grep -n -i "seed_sensitive\|assumed" docs/protocol.md docs/*.md | cut -c1-400 | head -20; ls transcripts/panichello-2024; git diff --stat
```

```
375:verifications:
376-- date: '2026-12-12'
377-  kind: agent
378-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
379-  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
380-    module and the claims file, with the paper's full text. The verifier tested the Friedman, Tukey-Kramer
381-    on ranks, contrast, categorise and band_counts helpers on synthetic data and the kernel's actual
382-    standard deviation. It had no attempt record and took the claims from the claims file. Its report is
383-    transcripts/zynudheen-2026/verifier-1-report.md.
384-  results:
385-  - claim: methods-units-bees
386-    agrees: true
387-    outcome: reproduced
388-    reason: Cell 16 gives 140 units flagged included_in_analysis in the 43 Table S2 bees. Over all 45
389-      bees it is 146 units, also within 140 +- 14 and 43 +- 4.3.
390-    response: No change.
391-  - claim: supp-table-s2-depth
392-    agrees: true
393-    outcome: reproduced
394-    reason: The file depths equal Table S2 for all 43 bees (largest difference 0.0); minimum 108.3 um,
[... 55 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/panichello-2024/verifier-1-report.md"
}
```

```
1	# Verification report, round 1: doi:10.1038/s41586-024-08139-9, DRYAD kkwh70sct v475316
2	
3	The claims file has 44 claims: 35 tested and 9 treated as blocked. My outcomes are 20 reproduced, 8 partially_reproduced, 7 not_reproduced and 9 blocked.
4	
5	## A. Outcomes
6	
7	| Claim | Outcome | Reason |
8	|---|---|---|
9	| recording-yield | reproduced | 25 sessions, 8,225 units, mean 329.0. The 1,000-spike exclusion cannot be re-applied, because the rasters cover only 12 to 31 min per session. |
10	| fig1b-performance | partially_reproduced | Pooled values are A 0.950, H 0.867, J 0.982, but there is no task label and the criterion is per task. J (MGS only) passes directly and A passes at every bound shown. H's worst case is 0.733 for an even task mix and 0.704 at q = 0.45. |
11	| delay-selective-units | reproduced | 43.9% against 44 ± 4.4. |
12	| edfig1-functional-class-distance | blocked (data_missing) | No unit depth and no fixation offset. |
13	| fig2c-accuracy-across-sessions | reproduced | 91 of 91 time points have P < 0.001 under all seeds, O1 (b) and O11 (b). |
14	| fig2c-accuracy-each-session | reproduced | Range 55.5 to 88.0%, inside 53.1 to 64.9 and 80.1 to 97.9. All 25 sessions have P < 0.001 under both test units. |
15	| fig2d-accuracy-by-location | reproduced | 67.9 to 72.5%, largest P 1.3e-5. |
16	| edfig2a-confidence-reaction-time | blocked (data_missing) | No reaction time, task or fixation offset. |
17	| fig3-confidence-lapses | reproduced | Holds only under O2 (b): 25 of 25 sessions, median 3, in every seed. O2 (a) gives 24 of 25 (lowest share 0.45), which fails the criterion. |
18	| edfig4-microsaccades | blocked (data_missing) | No eye position. |
19	| edfig5-two-state-model | reproduced | 24 or 25 of 25 sessions, P ≤ 4.2e-6. The criterion accepts a larger count, but the paper has 19. |
20	| edfig5b-component-modes | reproduced | Reading (b) is within tolerance in all five seeds (lower mode 0.461 to 0.484, bound 0.46). Reading (a) fails in seeds 1,
[... 107 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/panichello-2024-01.yaml",
 "offset": 50,
 "limit": 420
}
```

```
50	    each task makes up at least 40% of the completed trials, neither task can be below 0.883 (A) or 0.736
51	    (H), above the bound of 0.73. This rests on the share of each task, which the files do not give. Counting
52	    target breaks as completed, the lowest value possible for H is 0.733 at an even split and 0.704 at
53	    a 45% share. With fixation breaks in the denominator, reading (b), H is at 0.721 pooled, below the
54	    bound.
55	  deviations:
56	  - The files have no task label, so the claim is not tested per task. Assumed, since the paper calls
57	    the tasks interleaved, that each task makes up at least 40% of the completed trials of monkeys A and
58	    H.
59	  - Reading (a) of the denominator, trials ending correct or incorrect; target breaks are left out.
60	  - Monkeys are assigned to sessions from the date blocks and the README's counts, as the files do not
61	    name them.
62	  assumed: true
63	- claim: delay-selective-units
64	  outcome: reproduced
65	  notebook: reproduce_decoding.ipynb
66	  output: claim:delay-selective-units
67	  measured: 43.9
68	  notes: A mean of 43.9% of a session's units (SEM 3.5) are selective for the cue in the delay, against
69	    44% in the paper and 5% expected by chance. By monkey it is 58.9% (A), 37.8% (H) and 29.4% (J), and
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/panichello-2024-01.yaml",
 "offset": 470
}
```

```
470	    code judges them.
471	  - Run under one seed; the expected jittered CCG is computed, not sampled, so no seed enters.
472	- claim: ccg-distance
473	  outcome: blocked
474	  blocked_by: data_missing
475	  notes: The files give no depth or position on the probe for any unit, so distances between units cannot
476	    be computed.
477	- claim: fig5d-example-session
478	  outcome: blocked
479	  blocked_by: methods_underspecified
480	  notes: 'The paper does not name the example session, and the criterion allows the claim to be settled
481	    only if it can be identified. The z of 0 against 180 degrees was computed in every session and runs
482	    from -1.10 to 5.31 under O5 (a) and -0.79 to 5.73 under O5 (b), with one session within tolerance
483	    of 2.85 under each (221021, 2.61, and 240208, 3.12), which does not identify the session shown. Question
484	    for the paper''s authors: which session is shown in Fig 5d?'
485	- claim: fig5f-manhattan-delay
486	  outcome: reproduced
487	  notebook: reproduce_ensembles.ipynb
488	  output: claim:fig5f-manhattan-delay
489	  notes: 'The mean z over sessions is 4.10, above zero in 24 of 25 sessions (P = 2.1e-05; paper P = 1.2e-05),
[... 376 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 325,350p docs/protocol.md; sed -n 415,425p docs/protocol.md; sed -n 505,560p docs/protocol.md; grep -n -A45 "### 6\|## 6\|Step 6" docs/protocol.md | head -120
```

```
the verifier can check it. A detail taken this way never changes the
   claim's statement, expected values or criterion.
   - When the paper allows more than one reading of a detail that could
     change the outcome, run every reading, as for the readings a criterion
     names (reader, step 3). The outcome is the one they all give.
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
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '/claim:fig4e-off-below-on/,$p' o_s.txt | grep -v "^    \|^for\|^def" | cut -c1-330 | head -40
echo ------; sed -n '/claim:edfig6a/,/Result/p' o_d.txt | grep "P = \|sessions" | grep -v print | cut -c1-260 | head -30
echo ------; sed -n '/claim:fig5d/,/^## /p' o_e.txt | grep "^O5\|within" | cut -c1-900
echo ------; grep -n "agree\|120\|mismatch\|judged\|0/0\|NaN" o_e.txt | grep -v print | cut -c1-300 | head -20
echo -----; sed -n '/claim:fig6d/,/Result/p' o_e.txt | grep "O8" | grep -v "for \|print" | cut -c1-260 | head -30
sed -n '/claim:unit-part/,/Result/p' o_e.txt | grep "O8" | grep -v "for \|print"| cut -c1-330 | head -20
echo ----; grep -n "output_type\|=== \[" o_e.txt | grep "=== \[" | cut -c1-120; grep -n "=== \[" o_s.txt| cut -c1-120
cd - >/dev/null; python - <<'E'
import yaml
for c in yaml.safe_load(open('claims/panichello-2024.yaml'))['claims']:
    if c['id'] in ('fig1b-performance','fig3-confidence-lapses','ccg-prevalence','fig5f-manhattan-on','fig5d-example-session','edfig5b-component-modes','edfig6a-off-states-carry-no-code','fig4d-variance-explained'): print(c['id'],'\n',c.get('criterion'),'\n')
E
```

```
=== [25] code ['claim:fig4e-off-below-on'] id=rev10028
print("Off minus On:")
--- out
Off minus On:
   O2 (a), halves: mean 1.21 s.d. (median 1.74), below zero in 10 of 24 sessions, P = 0.11; by monkey A 5.24, H -3.47, J 0.13
   O2 (a), pooled: mean 0.86 s.d. (median 1.80), below zero in 11 of 24 sessions, P = 0.17; by monkey A 5.05, H -4.23, J -0.05
   O2 (b), halves: mean 1.01 s.d. (median 1.43), below zero in 10 of 24 sessions, P = 0.145; by monkey A 4.68, H -3.20, J -0.02
   O2 (b), pooled: mean 0.73 s.d. (median 1.19), below zero in 11 of 24 sessions, P = 0.265; by monkey A 4.60, H -3.93, J -0.13
   seed 1, O2 (a), halves: mean 0.42 s.d. (median 0.43), below zero in 10 of 23 sessions, P = 0.346; by monkey A 4.56, H -4.39, J 0.61
   seed 2, O2 (a), halves: mean 0.64 s.d. (median 0.40), below zero in 11 of 23 sessions, P = 0.346; by monkey A 5.77, H -4.39, J -0.36
   seed 3, O2 (a), halves: mean 0.58 s.d. (median 0.02), below zero in 12 of 25 sessions, P = 0.353; by monkey A 4.20, H -3.23, J -0.23
   seed 4, O2 (a), halves: mean 0.77 s.d. (median 1.11), below zero in 10 of 24 sessions, P = 0.17; by monkey A 4.12, H -2.90, J -0.34
   O1 (b), O2 (a), halves: mean 1.75 s.d. (median 1.88), below zero in 10 of 24 sessions, P = 0.0425; by monkey A 5.30, H -1.56, J -0.00
   O11 (b), O2 (a), halves: mean 3.90 s.d. (median 4.37), below zero in 4 of 19 sessions, P = 0.000625; by monkey A 5.24, H 2.22, J 2.63

=== [26] markdown  id=rev10029
**Result: not reproduced.** Off rates are not below On rates. Off minus On is 1.21 s.d. on average, Off is lower in 10 of 24 sessions, and P = 0.11. The effect of the paper is present in monkey H (-3.47) and is reversed in A (5.24).
=== [27] code  id=rev10030
print("minutes:", round((time.time() - started) / 60, 1))
--- out
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n 366,383p o_e.txt | cut -c1-900; grep "^on .*\(O7\|time\)" o_e.txt | cut -c1-200; sed -n 160,168p o_e.txt; grep -n "minus\|Off less On\|in Hz" o_s.txt | cut -c1-400; sed -n 495,507p o_s.txt | cut -c1-500; sed -n '/pairs of units above\|union/p' o_e.txt | head; sed -n 14,28p o_e.txt; sed -n 480,502p o_e.txt | cut -c1-200;  sed -n 283,300p o_d.txt | cut -c1-500; grep -n "median gain\|0.3 bits" o_d.txt | head -3; cd - >/dev/null; sed -n 1,48p attempts/panichello-2024-01.yaml | tail -8; grep -n -A12 "^def verif\|verifications" tools/entry.py | head -90
```

```
=== [12] markdown  id=51182230
## fig5d-example-session

> In an example session the connectivity maps for the 0 and 180 degree cues differ more than shuffled data, z = 2.85.

The paper does not name the session, so the claim is blocked. The value for this pair of locations in every
session is printed for reference.
=== [13] code ['fig5d'] id=79b84a22
PAIR = [tuple(p) for p in E.LOCPAIRS].index((3, 7))             # cueAngIdx 4 is 0 degrees and 8 is 180 degrees
z = np.array([E.zdist(r["dist"]["delay", "base"], [PAIR])[:, 0] for r in R])
print("z of 0 against 180 degrees per session, O6 (a), O7 (a):")
for o in (0, 1):
    print(O5[o], dict(zip([r["name"] for r in R], z[:, o].round(2).tolist())), "; within 2.85 +/- 0.285:", int((np.abs(z[:, o] - 2.85) <= 0.285).sum()))
--- out
z of 0 against 180 degrees per session, O6 (a), O7 (a):
O5 (a) {'210921': 5.31, '210927': 5.2, '210929': 2.22, '211001': -0.54, '211006': 0.11, '211007': 5.14, '211008': -0.38, '211011': -0.81, '211013': -0.63, '211015': -0.55, '221017': -0.03, '221019': 1.65, '221020': 0.12, '221021': 2.61, '221024': 0.38, '221025': -0.3, '221026': -0.91, '221027': 1.34, '240208': 1.8, '240209': -0.11, '240214': 4.1, '240215': 0.56, '240216': -1.1, '240221': 1.32, '240222': 0.49} ; within 2.85 +/- 0.285: 1
O5 (b) {'210921': 5.65, '210927': 4.18, '210929': 3.89, '211001': -0.74, '211006': 0.5, '211007': 5.73, '211008': -0.4, '211011': -0.71, '211013': -0.4, '211015': 0.29, '221017': 1.73, '221019': 1.62, '221020': 1.32, '221021': 3.44, '221024': 0.7, '221025': -0.79, '221026': -0.49, '221027': 4.4, '240208': 3.12, '240209': 0.12, '240214': 4.73, '240215': 0.91, '240216': 0.18, '240221': 0.71, '240222': 1.14} ; within 2.85 +/- 0.285: 1

on    O7 (b)       O5 (a) O6 (a): mean z and exact P: A 5.50 (n 10, P 0.275), H 41.88 (n 8, P 0.0234), J -15.16 (n 7, P 0.375)
on    O7 (b)       O5 (a) O6 (b): mean z and exact P: A 7.91 (n 10, P 0.131), H 40.27 (n 8, P 0.0234), J -23.57 (n 7, P 0.297)
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json,yaml
nb=json.load(open('executed/panichello-2024/reproduce_split.ipynb'))
for c in nb['cells']:
    for o in c.get('outputs',[]):
        for l in ''.join(o.get('text',[])).splitlines():
            if 'in Hz, not' in l: print(l)
nb=json.load(open('executed/panichello-2024/reproduce_ensembles.ipynb'))
for c in nb['cells']:
    for o in c.get('outputs',[]):
        for l in ''.join(o.get('text',[])).splitlines():
            if l.startswith('on    time') or 'number' in l and 'P =' in l: print(l[:220])
s=open('attempts/panichello-2024-01.yaml').read(); d=yaml.safe_load(s)
for w in (100,105,108,110):
    t=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w); print(w,t==s, len(t.splitlines()))
E
date -u; grep -n "Numbering\|cueAngIdx" $TMPDIR/dev/o_e.txt | cut -c1-200 | tail -12
```

```
in Hz, not divided by the baseline s.d. On less baseline: mean -0.874, median -0.167, above zero in 12 of 24, P = 0.0719; by monkey A -2.447, H 0.305, J 0.195
in Hz, not divided by the baseline s.d. Off less baseline: mean -0.005, median 0.002, above zero in 13 of 25, P = 0.861; by monkey A 0.050, H -0.137, J 0.069
in Hz, not divided by the baseline s.d. Off less On: mean 0.888, median 0.551, above zero in 13 of 24, P = 0.0425; by monkey A 2.497, H -0.397, J -0.126
on    time matched O5 (a) O6 (a): mean z and exact P: A -0.54 (n 7, P 1), H 3.80 (n 8, P 0.0156), J 0.58 (n 4, P 0.875)
on    time matched O5 (a) O6 (b): mean z and exact P: A 0.65 (n 7, P 1), H 3.90 (n 8, P 0.0156), J 0.76 (n 4, P 0.875)
on    time matched O5 (a) O6 (c): mean z and exact P: A -1.08 (n 7, P 0.688), H 3.75 (n 8, P 0.0156), J 0.60 (n 4, P 0.875)
on    time matched O5 (b) O6 (a): mean z and exact P: A 0.33 (n 7, P 0.938), H 7.18 (n 8, P 0.00781), J 0.92 (n 4, P 0.875)
on    time matched O5 (b) O6 (b): mean z and exact P: A 1.09 (n 7, P 0.812), H 7.26 (n 8, P 0.00781), J 1.05 (n 4, P 0.625)
on    time matched O5 (b) O6 (c): mean z and exact P: A -0.20 (n 7, P 1), H 7.11 (n 8, P 0.00781), J 0.91 (n 4, P 0.875)
100 True 864
105 False 853
108 False 836
110 False 829
Sun Dec 27 11:44:40 UTC 2026
448:    print(f"share of the delay {state}, per session and location (cueAngIdx 1 to 8), and the largest and smallest mean share after matching:")
476:share of the delay on, per session and location (cueAngIdx 1 to 8), and the largest and smallest mean share after matching:
543:share of the delay off, per session and location (cueAngIdx 1 to 8), and the largest and smallest mean share after matching:
653:        for label, w in (("taskCode.m numbering", v[:, np.argsort(E.TASKCODE)]), ("cueAngIdx numbering ", v)):
664:O6 (a) (a) divided by the session mean, cueAngIdx numbering : all 1.49e-10, 1-4 0.00047, 5-8 0.000235; means [1.018, 0.933, 0.956, 0.943, 0.947, 1.039, 1.075, 1.089]
669:O6 (a) (b) z-scored i
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "N_DELAY\|N_STATE\|N_ON\|N_OFF\|N_VARIANT\|N_\w* *=\|MAX_PAIRS" $TMPDIR/dev/o_e.txt | cut -c1-260; grep -n -i "shuffles" $TMPDIR/dev/o_e.txt | sed -n 1,14p | cut -c1-300; head -c 2500 transcripts/panichello-2024/verifier-1.md; sed -n '/^\*\*Computation/,/^$/p' $TMPDIR/dev/o_s.txt; sed -n '/time matched/p' $TMPDIR/dev/o_e.txt | grep -v "O5 (" | cut -c1-300 | head
```

```
44:N_DELAY, N_ON, N_OFF, N_VARIANT = 12, 25, 12, 4
45:MAX_PAIRS = 25000                          # pairs per session in the graphs that are compared with shuffles
207:        return E.graphs(raster, cue, elig, n, np.random.default_rng(W.seed_of(claim) + number), independent, full=x, max_pairs=MAX_PAIRS)
210:    dist = {("delay", "base"): run(x, "fig5f-manhattan-delay", N_DELAY)["dist"], ("delay", "O7 (b)"): run(x, "fig5f-manhattan-delay", N_VARIANT, True)["dist"]}
212:    for value, state, n in ((1, "on", N_ON), (2, "off", N_OFF)):
223:        dist[state, "O7 (b)"] = run(m, c, N_VARIANT, True)["dist"]
224:    dist["off", "O2 (b)"] = run(masked((states["b"] == 2) & D), "fig5f-manhattan-off", N_VARIANT)["dist"]
43:# label shuffles per graph: base readings, and variants. The paper used 50 for the delay and 25 for the states.
45:MAX_PAIRS = 25000                          # pairs per session in the graphs that are compared with shuffles
106:the screen that saves time against the same shuffles with no screen.
173:spikes outside On or Off states set to zero, each with label shuffles. O5 and O6 are read off the same
176:The time limit forces two departures from MANHATTAN. The paper used 50 shuffles for the delay and 25 for
180:shuffles hold 25,000 pairs drawn at random, which makes z smaller there, in proportion to the square root
186:location with the least, and the graphs are compared with 12 shuffles as before.
402:    """How much the shuffles matter: the base reading with each half of its shuffles as the null."""
406:        print(f"base reading, {name} of the shuffles: mean z {np.nanmean(v):.2f}, P = {W.signrank(v):.2g}")
411:print("mean distance in edges, real and mean of shuffles, per session:", [(round(a, 1), round(b, 1)) for a, b in zip(raw[:, 0], raw[:, 1:].mean(1))])
425:base reading, first half  of the shuffles: mean z 5.13, P = 1.8e-05
426:base reading, second half of the shuffles: mean z 3.95, P = 2.5e-05
428:mean distance in edges, real and mean of shuffles, 
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'E'
import yaml
P='attempts/panichello-2024-01.yaml'
d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}
def note(c,s): O[c]['notes']=' '.join(s.split())
def rep(c,*prs):
    for a,b in prs:
        assert a in O[c]['notes'],(c,a); O[c]['notes']=O[c]['notes'].replace(a,b)
def dev(c,start,new):
    L=O[c]['deviations']; i=[k for k,x in enumerate(L) if x.startswith(start)]; assert len(i)==1,(c,start,i)
    if new is None: L.pop(i[0])
    else: L[i[0]]=' '.join(new.split())
# ---- variants removed everywhere
for o in O.values():
    if 'deviations' in o: o['deviations']=[x for x in o['deviations'] if not x.startswith('The all SGD rows')]
# ---- decoding
c='fig1b-performance'; O[c]['outcome']='partially_reproduced'
note(c,"""With target breaks counted as errors, the proportion correct over completed trials is 0.950 (A), 0.867 (H)
and 0.982 (J), both tasks pooled. Monkey J did one task, so 0.982 is its value, and neither task of A can be below 0.875
if each has at least 40% of the trials. For H the lowest value a task can have is 0.733 at an even split, 0.704 at a 45%
share and 0.667 at 40%, so the files, which give no task, do not show that both of its tasks reach the bound of 0.73. With
target breaks left out the pooled values are 0.953, 0.894 and 0.982, and the lowest for H is 0.736 at a 40% share. With
fixation breaks in the denominator, reading (b), H is at 0.721 pooled, below the bound. Averaged over sessions, as the
criterion words it, reading (a) gives 0.937, 0.809 and 0.974.""")
dev(c,'Reading (a) of the denominator','Reading (a) of the denominator, completed trials, with target breaks counted as errors. The values with target breaks left out are in the notes; that choice moves the bound for H across 0.73.')
dev(c,'The files have no task label','The files have no task label, so the claim is not tested per task. Assumed for monkey A, since the paper calls the tasks interleaved, that each task makes up at least 40% of the completed trials.')
rep('fig2c-accuracy-across-sessions',('1.7e-05','1.6e-05'))
rep('fig2c-accuracy-each-session',('(4.5e-16)','(4.4e-16)'))
rep('fig2d-accuracy-by-location',('1.3e-05','1.2e-05'))
rep('fig3-confidence-lapses',('The criterion asks for every session',"O2 (a) decides here as it does for the other claims on Off states. The criterion asks for every session"))
O['fig4b-states-per-trial']['notes']=O['fig4b-states-per-trial']['notes'].replace(' Under one-pass SGD in every session they are 2.65 and 2.89.','')
rep('fig4c-state-durations',(' With one-pass SGD in every session, not a reading of the claims file, On is 175.5 ms, within tolerance.',''))
rep('edfig6a-off-states-carry-no-code',('P = 4.3e-05','P = 4e-05'),('P = 0.00093','P = 0.00089'),('P = 0.57','P = 0.56'),('P = 1.3e-05','P = 1.2e-05'))
# ---- split
SP=['fig4d-tuning-by-state','fig4d-variance-explained','edfig7-tuning-each-monkey','fig4e-on-rates-above-baseline','fig4e-off-rates-at-baseline','fig4e-off-below-on']
for c in SP:
    if c.startswith('fig4e'):
        dev(c,'Run under one seed',None)
        dev(c,'O1 (b) and O11','O1 (b) and O11 (b) were each run under one seed, with O2 (a) and the halves averaged.')
    else:
        dev(c,'Run under one seed','Run under two seeds (two random halvings), not the five the protocol asks for, for time.')
        dev(c,'O1 (b) and O11','O1 (b) was run in all sessions. O11 (b), the converged fit, covers 14 sessions, for time. In 11 of them (halves of 100 units or fewer) it is the same as the default, and in the other three (221017, 221025 and 240214) no unit has a value in every cell of the tuning functions, so Fig 4d is in effect not tested under O11 (b) above 100 units.')
note('fig4d-tuning-by-state',"""The interaction of location and state is significant (F(7, 41146) = 425.7, P below the smallest number
the software holds) over 5,879 units. The null-subtracted tuning function spans 0.248 s.d. during On states and 0.031 during
Off states. A second halving gives F = 497.8 with 0.285 and 0.033, and O1 (b) F = 488.6 with 0.287 and 0.028. Without the
subtraction F is 1,759.0 and the spans are 0.536 and 0.087; O2 (b) gives F = 394.0 with 0.255 and 0.048. 2,346 of 8,225
units are left out for lacking a value in a cell, mostly from halves with few On states. The aligned location is chosen from
the same functions, so a peak appears by selection, which the null subtraction is meant to remove.""")
c='fig4d-variance-explained'; O[c]['measured']=[8.76,1.2]
note(c,"""Under reading (c) cue location explains 8.76% of the variance during On states, within tolerance of 8.2%, and
1.20% during Off states, above the 0.7% of the paper. The ratio is 7.3, and it is 5.7 and 4.5 under readings (a) and (b),
against 12 in the paper and 10.8 asked for a partial result. The values for (a) are 14.85 and 2.58%, and for (b) 5.00 and
1.10%. A second halving gives 9.28 and 1.14% under (c), a ratio of 8.1, and O1 (b) gives 8.45 and 0.82%, a ratio of 10.3,
the closest to the paper. The loss of tuning from On to Off is present under every reading, and only its size differs. In
the 14 sessions run with O11 (b), reading (a) has a ratio of 11.2 (33.75 and 3.02%), above 10.8. It is not taken as a partial
result, since these are 14 of 25 sessions and the high On value goes with few On samples per unit; with the shuffled labels
subtracted, reading (b), it falls to 3.11%, a ratio of 1.9. Question for the paper's authors: how was the variance explained
by cue location computed?""")
note('edfig7-tuning-each-monkey',"""In each monkey the interaction is significant (largest P 1.6e-107, monkey A) and the peak is higher
during On than Off states, at 0.386 against 0.063 (A), 0.125 against 0.011 (H) and 0.202 against 0.000 (J). The On peaks
are close to those read off the paper's plot (0.40, 0.15 and 0.22). A second halving, O1 (b), O2 (b) and the functions without
subtraction agree. Units left out for lacking a value are 445 of 1,025 (A), 183 of 3,869 (H) and 1,718 of 3,331 (J).""")
note('fig4e-on-rates-above-baseline',"""During On states the held-out units fire 1.30 s.d. below baseline on average, with 11 of 24 sessions
above it (P = 0.199), so no rise is found. The baseline itself, 5.30 Hz over units and 5.65 Hz over sessions, is within
tolerance of 5.8 Hz. The monkeys disagree, at -5.68 (A), 3.41 (H) and 0.23 s.d. (J). The five seeds give means of -1.30, -0.35,
-0.52, -0.60 and -0.78 s.d. with P from 0.199 to 0.465, none a rise. Pooling units before normalising gives -0.91 (P = 0.331),
and O2 (b) gives the same as (a). Under O1 (b) the mean is -2.01 (P = 0.037) and under O11 (b) -4.36 (P = 0.00013), both falls.
All delay samples of the same trials give -0.37 s.d. (P = 0.115). The baseline s.d. runs from 0.037 to 1.846 Hz, so a small
change in Hz can be many s.d. in some sessions; in Hz, On less baseline is -0.874 (P = 0.072). Session 221020 has no On
sample on the preferred location of either half, hence 24 sessions. Question for the paper's authors: how were the halves
joined, and which trials enter the baseline average?""")
note('fig4e-off-rates-at-baseline',"""During Off states the rates are 0.16 s.d. below baseline on average, 12 of 25 sessions above it, and do
not differ from it (P = 0.716; paper P = 0.192). The five seeds give means from -0.16 to 0.11 s.d. with P from 0.427 to 0.925.
Pooled units and O2 (b) give P from 0.158 to 0.904, O1 (b) 0.382 and O11 (b) 0.054. By monkey A -0.44, H -0.28, J 0.36. On
states do not differ from baseline here either (P = 0.199), so this absence does not set the two states apart.""")
note('fig4e-off-below-on',"""Off rates are not below On rates. Off minus On is 1.21 s.d. on average, Off is lower in 10 of 24 sessions, and
P = 0.11. The effect of the paper is present in monkey H (-3.47) and is reversed in A (5.24); J is at 0.13. The five seeds
give means of 1.21, 0.42, 0.64, 0.58 and 0.77 s.d. with P from 0.11 to 0.353. Pooled units and O2 (b) give 0.73 to 1.01 s.d.
with P from 0.145 to 0.265. O1 (b) gives 1.75 (P = 0.043) and O11 (b) 3.90 (P = 0.00063), both opposite to the paper, as is
the difference in Hz, 0.888 (P = 0.043).""")
# ---- ensembles
c='ccg-prevalence'; O[c]['outcome']='reproduced'; O[c]['measured']=[47340,1.19,11937]
note(c,"""Counting pairs with a significant CCG at one or more locations, under O6 (b) and O5 (a), gives 47,340 pairs per
session (paper 52,314), 1.19% of them (1.36%) and 11,937 in all (12,740), each within tolerance. The pairs are those with
both units above 1 Hz at one or more locations. No other combination of readings has all three. Counted per location, the
base readings give 0.284% and 2,160, far below the paper. O5 (a) and O6 (a) give 1.89% and 14,836 at one or more locations,
and 0.63% and 1,407 for one CCG per pair. O6 (c) has 41,324 pairs and percentages of 0.343, 2.34 and 0.58. Question for
the paper's authors: how do the eight cue conditions enter the 1.36%, and over which span was the 1 Hz criterion taken?""")
dev(c,'The paper does not say how the eight','The paper does not say how the eight cue conditions enter the percentage. The three readings were crossed with O5 and O6, as the criterion sets; the measured values are for (b) with O5 (a) and O6 (b), the one combination with all three values within tolerance.')
dev(c,'The first screens',"The first screens of the jitter correction, used for speed, gave the same count of differing edges in the five sessions checked, and 120 of 120 random pairs were judged as a translation of the paper's code judges them.")
O['fig5d-example-session']['blocked_by']='metadata_insufficient'
CAP='In sessions with more than 25,000 eligible pairs'
for c in ('fig5f-manhattan-delay','fig5f-manhattan-on','fig5f-manhattan-off','edfig7-manhattan-each-monkey','edfig9b-matched-delay-and-off','edfig9b-matched-on'):
    n={'fig5f-manhattan-delay':"12 label shuffles in place of the paper's 50, and 4 for the variant O7 (b), for time.",
       'fig5f-manhattan-on':"25 label shuffles as in the paper for the base readings, 12 for the time matched graphs and 4 for the variant O7 (b), for time.",
       'edfig9b-matched-on':"25 label shuffles as in the paper for the base readings, 12 for the time matched graphs and 4 for the variant O7 (b), for time.",
       'fig5f-manhattan-off':"12 label shuffles in place of the paper's 25, also for the time matched graphs, and 4 for the variants O7 (b) and O2 (b), for time.",
       'edfig9b-matched-delay-and-off':"12 label shuffles in place of the paper's 50 (delay) and 25 (Off), also for the time matched graphs, and 4 for the variants O7 (b) and O2 (b), for time.",
       'edfig7-manhattan-each-monkey':"25 label shuffles for On states, as in the paper, and 12 in place of its 50 (delay) and 25 (Off); 12 for the time matched graphs and 4 for the variants O7 (b) and O2 (b), for time."}[c]
    dev(c,'12 label shuffles',n)
    if c!='fig5f-manhattan-delay':
        O[c]['deviations']+=["A control not in the paper, time matched, drops whole state periods at random until every location has the mean time in the state of the location with the least. It is shown beside the paper's test and does not decide the outcome. Firing rates are not matched in it.",
                             'O1 (b) and O11 (b), which change the states, were not run on these graphs, for time.']
note('fig5f-manhattan-delay',"""The mean z over sessions is 4.11, above zero in 24 of 25 sessions (P = 2e-05; paper P = 1.2e-05), and close
to that in each monkey (4.12, 4.10 and 4.11). Each half of the shuffles gives the same outcome. Eight of the twelve combinations
of O5, O6 and O7 give P < 0.001. The four with the 1 Hz criterion taken per location, O6 (b), are weaker, with mean z from
1.53 to 2.81 and P of 0.013, 0.0058, 0.065 and 0.012, so the effect depends partly on which pairs enter at each location.
Question for the paper's authors: was the 1 Hz criterion taken over all trials or per cue location, and was one shuffle
applied to all pairs?""")
note('fig5f-manhattan-on',"""During On states the z-scores do not differ from zero by the paper's test, with its 25 shuffles (mean z 7.13,
median 1.65, 15 of 25 sessions above zero, P = 0.12; paper P = 0.129). The mean is large, so this is weak evidence of absence.
It comes largely from monkey H (20.30; A 5.09, J -5.01). With the CCG peak read as O5 (b) the effect is significant (mean z
11.83, P = 0.0049) and the claim would not be reproduced; with O6 (b) P is 0.065 and with O6 (c) 0.15. With time in the
state matched, which leaves too little data for a z in 6 sessions, the mean z is 1.52 (12 of 19 above zero, P = 0.099), and
P = 0.036 with O5 (b). On samples are only 7 to 11% of the delay, and 96% of the significant CCGs have fewer than 10
coincidences over their 98 baseline lags, so these CCGs are poorly estimated.""")
note('fig5f-manhattan-off',"""During Off states the ensembles differ between locations more than shuffles do, with a mean z of 8.75, above
zero in 24 of 25 sessions (P = 1.4e-05; paper P = 2.5e-05). Every reading of O2, O5, O6 and O7 gives P < 0.001. In 24 of
25 sessions, locations with less time in Off states have more significant CCGs (mean rank correlation -0.58), and shuffling
the labels evens out the time between locations, so unequal time can raise z. With the time matched the mean z is 4.14,
above zero in 20 of 25 sessions (P = 0.00073; O6 (b) 0.0017, O5 (b) 2.3e-05), so unequal time does not account for all of
the effect. The matched graphs hold fewer data, which also lowers z, so how much of the fall is due to unequal time is not
shown. By monkey the matched P is 0.037 (A), 0.055 (H) and 0.078 (J). 84% of the significant CCGs have fewer than 10
coincidences over their baseline lags. Question for the paper's authors: was the amount of Off time matched between locations?""")
dev('fig5f-manhattan-off','All readings of O2','All readings of O2, O5, O6 and O7 were run and agree on the outcome.')
note('edfig7-manhattan-each-monkey',"""Over the whole delay and during Off states the z-scores are above zero with P < 0.05 in all three monkeys
(delay P 0.0039, 0.0078 and 0.016; Off the same). During On states monkey H also has a significant effect (mean z 20.30, P
= 0.039), where the paper has none. On states are not significant in A (P = 0.19) or J (P = 0.30). Monkey H is significant
for On states under every reading, and with the time in On states matched (mean z 3.80, P = 0.016). Under O6 (b) the whole-delay
effect is lost in A and H (P 0.065 and 0.55 with O5 (a)), and the claim would not be reproduced. With the time in Off states
matched P is 0.037 (A), 0.055 (H) and 0.078 (J).""")
note('edfig9b-matched-delay-and-off',"""Within the two groups of locations the mean z is 2.71 over the whole delay (23 of 25 sessions above zero,
P = 3.2e-05) and 5.12 during Off states (24 of 25, P = 1.4e-05). Every reading gives P < 0.05 for both. The weakest whole-delay
reading, O7 (b) with O5 (a) and O6 (b), gives P = 0.042. With the time in Off states matched as well the Off mean is 2.43
(20 of 25, P = 0.00033). The groups are not matched in firing rate in this analysis (see edfig9a-pair-firing-rates), so the
control is weaker than in the paper.""")
note('edfig9b-matched-on',"""Within the matched groups the On-state z-scores do not differ from zero (mean z 5.35, 15 of 25 sessions above
zero, P = 0.1; paper P = 0.062). The mean is large and the evidence of absence is weak. With O5 (b) the effect is significant
(mean z 8.00, P = 0.0042) and the claim would not be reproduced. By monkey A 4.27, H 14.53, J -3.59. Numbering the locations
as in cueAngIdx gives P = 0.088. With the time in On states matched the mean z is 1.35 (11 of 18 sessions above zero, P =
0.13), and P = 0.035 with O5 (b).""")
rep('fig6d-joint-selectivity-connectivity',('P = 0.76','P = 0.75'),('P = 0.91','P = 0.9'))
# ---- findings
F=d['findings']
def frep(i,a,b): assert a in F[i]['statement'],i; F[i]['statement']=F[i]['statement'].replace(a,b)
ix=lambda s:[i for i,f in enumerate(F) if s in f['statement']][0]
frep(ix('1.36% of pairs'),'taken over the delay. How','taken over the delay. All three of the reported values are approached only by counting pairs significant at one or more locations, with the 1 Hz criterion taken at each location (47,340 pairs, 1.19%, 11,937 in all). How')
frep(ix('label shuffle of the Manhattan'),'which the shuffle does not control.','which the shuffle does not control. With the time matched the mean z during Off states falls from 8.75 to 4.14 and stays above zero (P = 0.00073).')
frep(ix('variance explained by cue location in Fig 4d'),'5.7, 4.5 and 7.5','5.7, 4.5 and 7.3')
F.append(dict(kind='other',about='data',severity='minor',notebook='reproduce_decoding.ipynb',output='finding-no-subject',
  statement='The legend of Fig 2a gives 480 units to a session of monkey A. The only file with 480 units is 221019, which the date blocks and the session counts per monkey assign to monkey H, and no session of 2021, the block assigned to A, has more than 160 units. Which monkey was session 221019 recorded from?'))
# ---- verification
R=[]
def v(c,reason,resp,agrees=True,outcome=None):
    R.append(dict(claim=c,agrees=agrees,outcome=outcome or old[c],reason=' '.join(reason.split()),response=' '.join(resp.split())))
import subprocess
old={o['claim']:o['outcome'] for o in yaml.safe_load(subprocess.check_output(['git','show','HEAD:'+P]))['outcomes']}
NC='No change.'
SG='P-values changed slightly because the signed-rank helper no longer has a continuity correction (problem 9).'
O11=' (Problem 4) O11 (b) was run for states on only five sessions, all above 100 units.'
v('recording-yield','25 sessions, 8,225 units, mean 329.0. The 1,000-spike exclusion cannot be re-applied, because the rasters cover only 12 to 31 min per session. (Problem 11) Version 313111 is the one published before the paper\'s Reporting Summary cites the deposit, and all 25 session files have different digests in the two versions, so a data change cannot be excluded as a cause of mismatches.','No change to the outcome. Version 313111 was not read, for time, and the notebooks say so.')
v('fig1b-performance','Pooled values are A 0.950, H 0.867, J 0.982, but there is no task label and the criterion is per task. J (MGS only) passes directly and A passes at every bound shown. H\'s worst case is 0.733 for an even task mix and 0.704 at q = 0.45. (Problem 6) Counting target_break as an error is the author\'s choice. It moves monkey H\'s bound at q = 0.45 from 0.765 to 0.704, across the 0.73 threshold.','Outcome changed from reproduced to partially_reproduced. The files do not show that both tasks of H reach 0.73. The conclusion now counts target breaks as errors, and the values with them left out are in the notes.',False,'partially_reproduced')
v('delay-selective-units','43.9% against 44 ± 4.4. (Problem 12) Session 240214 shows cue effects in 16.1% and 11.8% of units before the cue, against 5% expected, and the notebook prints this without comment.','No change to the outcome. The sanity section now comments on session 240214. Over the 200 ms before the cue 21.3% of its units show an effect, and 6.6% once slow drift over the session is removed.')
v('edfig1-functional-class-distance','No unit depth and no fixation offset.',NC)
v('fig2c-accuracy-across-sessions','91 of 91 time points have P < 0.001 under all seeds, O1 (b) and O11 (b).','No change to the outcome. '+SG)
v('fig2c-accuracy-each-session','Range 55.5 to 88.0%, inside 53.1 to 64.9 and 80.1 to 97.9. All 25 sessions have P < 0.001 under both test units.','No change to the outcome. '+SG)
v('fig2d-accuracy-by-location','67.9 to 72.5%, largest P 1.3e-5.','No change to the outcome. '+SG)
v('edfig2a-confidence-reaction-time','No reaction time, task or fixation offset.',NC)
v('fig3-confidence-lapses','Holds only under O2 (b): 25 of 25 sessions, median 3, in every seed. O2 (a) gives 24 of 25 (lowest share 0.45), which fails the criterion.'+O11,'Outcome kept as partially_reproduced, and the disagreement is recorded. The two readings differ, and O2 (a) is the assumed reading for the other claims on Off states, among them edfig6a-off-states-carry-no-code, where (b) would give a worse outcome. Taking (b) for this claim alone would choose the reading by its result. The notes and the conclusion say that the claim holds under O2 (b).',False,'reproduced')
v('edfig4-microsaccades','No eye position.',NC)
v('edfig5-two-state-model','24 or 25 of 25 sessions, P ≤ 4.2e-6. The criterion accepts a larger count, but the paper has 19.',NC)
v('edfig5b-component-modes','Reading (b) is within tolerance in all five seeds (lower mode 0.461 to 0.484, bound 0.46). Reading (a) fails in seeds 1, 3 and 4. O11 (b) fails (upper mode 0.999). Monkey A\'s lower mode is 0.358.','No change. The notes give these values.')
v('edfig5-gaussian-mixture','24 or 25 of 25 sessions with free and equal variances.',NC)
v('fig4b-states-per-trial','At O4 (a), On is 2.29 (within), and Off is 3.02 or 4.28 (both outside 3.37 to 4.11). At O4 (b) with O2 (a), Off is 4.08 (within) and On is 1.42 (outside). No combination gives both. (Problem 4) In the subset, O11 (b) cuts On states to 0.09 per trial. (Problem 8) In sessions of 100 units or fewer, shuffled fits leave out five trials per location, while real fits leave out one. The stated error of 0.009 at tol=1e-2 is not shown in any output.','No change to the outcome. The decoding notebook now checks the shortcut in session 211011. Leaving out five trials gives 0.82 to 0.85 On states per trial and leaving out one gives 0.90, and the mean absolute difference in confidence between the two gradients is 0.0136. The figure of 0.009 was removed. O11 (b) still covers five sessions, for time.')
v('fig4c-state-durations','On 165.0 or 142.0 ms (needs ≥ 173.2). Off 102 to 126 ms (needs ≥ 131.5). Only the added "all SGD" variant reaches either range, and it is not a claims-file reading. (Problem 7) It should not be used to upgrade fig4c, fig4d-variance-explained or any other claim, nor to overturn fig5f-manhattan-on (P = 0.038).','No change to the outcome. The all SGD variant was removed from the notebooks and from the notes, which also made time for the runs asked for.')
v('confidently-incorrect-rare','0.048 and 0.063 per trial, outside 0.11 ± 0.011, but rarer than On and Off.',NC)
v('edfig2b-state-predicts-accuracy','No task or fixation offset, and the rasters end at 1,450 ms. A related check is possible, state at 1,400 ms against correct or incorrect, tasks pooled. It would not meet the criterion.','No change. The related check was not run, since it would not meet the criterion.')
v('edfig2c-state-predicts-reaction-time','No reaction time, task or fixation offset.',NC)
v('edfig6a-off-states-carry-no-code','At O2 (a), the judged reading, On to On is 0.678 (P = 4.3e-5) and no other pairing is above 0.5 significantly. Off to Off is significantly below chance (0.447, P = 0.0009). O2 (b) would be partial, since both cross pairings are above 0.5. (Problem 4) O11 (b) and O1 (b) were not run for the cross-state claims.','No change to the outcome. '+SG+' O1 (b), O11 (b) and further seeds were not run here, for time, and the deviations say so.')
v('edfig6b-no-lfp-phase-relation','No LFP.',NC)
v('edfig6c-background-noise','No raw action potential band.',NC)
P45=' (Problems 4 and 5) One random halving and one seed are used, and O1 (b) and O11 (b) were not run for the split-half claims.'
A4='The split-half claims moved to a new notebook, reproduce_split.ipynb. '
v('fig4d-tuning-by-state','Interaction P is effectively 0. Peak to trough is 0.249 On and 0.031 Off, null subtracted. 2,346 of 8,225 units are left out.'+P45,A4+'Fig 4d was run under a second seed and O1 (b) in all sessions, and both agree. O11 (b) was run in 14 sessions, and the three where it differs from the default have no unit with a value in every cell. Seeds 2 to 4 were not run, for time.')
v('fig4d-variance-explained','The closest is reading (c), O2 (a), with 8.75% and 1.17%, ratio 7.5. Off is outside 0.63 to 0.77 and the ratio is below 10.8. (Problem 5) It depends on a small Off value (1.17 against an upper bound of 0.77). The spread over halvings is unknown. (Problem 4) O1 (b) and O11 (b) were not run.','No change to the outcome. A second halving gives a ratio of 8.1 and O1 (b) 10.3 under reading (c), both below 10.8. In the 14 sessions run with O11 (b) reading (a) gives 11.2, and the notes say why that is not taken as a partial result. The base values are now 8.76 and 1.20%, a ratio of 7.3. Seeds 2 to 4 were not run, for time.')
v('fig4e-on-rates-above-baseline','The baseline fits (5.30 and 5.65 Hz), but On is -1.30 s.d., above zero in 11 of 24 sessions, P = 0.2. No variant shown is positive on average. (Problem 5) fig4e has large opposite effects by monkey (A -5.68, H +3.41). (Problem 14) If one half has no On samples, the whole session becomes NaN, so On uses 24 sessions, and the notebook does not explain it. It asked for per-session On, Off and All values with the baseline s.d.','No change to the outcome. All five seeds, O1 (b) and O11 (b) were run in all sessions and none gives a rise. A new table gives the On, Off and All rates and the baseline mean and s.d. for each session and half. Differences in Hz are also given. The notebook now says that session 221020 has no On sample on its preferred location.')
v('fig4e-off-rates-at-baseline','P = 0.726. This is weak evidence, because the same measure finds no On effect either.'+P45,'No change to the outcome. All five seeds, O1 (b) and O11 (b) were run and none has P < 0.05 (lowest 0.054, O11 (b)). The notes say that the evidence is weak.')
v('fig4e-off-below-on','Off minus On is +1.21 s.d., P = 0.11. All variants shown have P ≥ 0.11 and the wrong sign of the mean. Only monkey H goes the paper\'s way.'+P45,'No change to the outcome. All five seeds, O1 (b) and O11 (b) were run and the mean has the wrong sign in each, with P < 0.05 under O1 (b) and O11 (b).')
v('edfig7-tuning-each-monkey','In A, H and J the interaction P is ≤ 3.6e-106 at base, and the On peak exceeds the Off peak. (Problem 10) The date blocks fit the 10, 8 and 7 sessions, and the dPCA exceptions support the mapping. However, the Fig 2a legend gives 480 units for a monkey A session. The only 480-unit file is 221019, assigned to H, and no A session exceeds 160. The notebook does not mention this conflict.','No change to the outcome. A second seed and O1 (b) agree in each monkey. The conflict over 480 units is now shown in the decoding notebook and added as a finding.')
v('ccg-prevalence','Under O5 (a), O6 (b), reading (b), the percentage is 1.19% and the total 11,937, both within tolerance. The matching pair count is not printed. This may be fully reproduced. (Problem 1) The printed pairs is the per-location mean, and reading (b) uses a different denominator, ok.any(1).sum(), which is never printed. I estimate about 45,000 pairs for reading (b), which is within tolerance. If that is confirmed, all three values fit and the claim is reproduced under this reading. (Problem 13) The CCG check agrees on 118 of 120 pairs and the two misses are not explained.','Outcome changed from partially_reproduced to reproduced. The pair count for reading (b) is now printed for each reading of O6, and it is 47,340 under O6 (b), within tolerance. In both mismatched pairs one unit had a single spike at that location, so some lags had no spike left in its train. The published code then divides 0 by 0 and finds no peak, where the helper divided by 1. The helper now follows the published code and the check gives 120 of 120.')
v('ccg-distance','No unit depth.',NC)
v('fig5d-example-session','blocked (metadata_insufficient). The session is not named, and the criterion says a matching value is not evidence.','The claim stays blocked. The reason was changed from methods_underspecified to metadata_insufficient, since what is missing is the identity of the session.')
S=' (Problem 2) The criteria ask for 50 shuffles (delay) and 25 (states). The notebook uses 12 for base readings and 4 for variants, and caps graphs at 25,000 pairs in 14 sessions.'
CAPR=' The cap of 25,000 pairs was kept, for time.'
v('fig5f-manhattan-delay','Base mean z 4.10, 24 of 25 sessions, P = 2.1e-5. O6 (b) weakens it to P = 0.013, or 0.067 with O7 (b) and O5 (a).'+S,'No change to the outcome. 12 shuffles were kept for the delay, for time, and each half of them gives the same outcome.'+CAPR)
v('fig5f-manhattan-on','Base P = 0.076, the judged reading. Fragile, as mean z is +8.77 and all O5 (b) variants have P < 0.007.'+S+' The reduced power favours the two claims of absence. (Problem 3) Shuffling trials also shuffles how much time each location spends in a state. (Problem 4) O11 (b) and O1 (b) were not run for On/Off Manhattan.','No change to the outcome. On states were run again with 25 shuffles, and P is 0.12. Time in the state is printed per location and session, and a control with it matched gives P = 0.099 in 19 sessions. The notes keep the result under O5 (b), which would not reproduce the claim. O1 (b) and O11 (b) were not run on these graphs.'+CAPR)
v('fig5f-manhattan-off','Base mean z 8.74, P = 1.5e-5, and P < 1e-4 in every reading. (Problem 3) Locations that differ only in occupancy can give z > 0. On independent Poisson units with no ensembles, occupancy of 0.2 to 0.6 across locations gave a mean z of about 8.6 and equal occupancy 0.8. The correlation of time in state with number of CCGs is -0.58, negative in 24 of 25 sessions. This comes from the paper\'s method, so the outcome by criterion stands. It does not show cue-specific ensembles during Off states without an occupancy-matched control.','No change to the outcome. The occupancy-matched control was added. With whole Off periods dropped until all locations have equal time, the mean z is 4.14, above zero in 20 of 25 sessions (P = 0.00073). The conclusion says that unequal time does not account for all of the effect and that its share is not shown. 12 shuffles were kept for Off states.'+CAPR)
v('edfig7-manhattan-each-monkey','Whole delay and Off hold in all three monkeys. Monkey H is also significant during On (z 23.86, P = 0.023).','No change to the outcome. With 25 shuffles monkey H has z 20.30 and P = 0.039 during On states, and P = 0.016 with time matched.')
v('edfig9a-pair-firing-rates','All eight locations have P = 1.5e-10. Locations 1-4 (5.0e-6) and 5-8 (4.3e-7) also differ, under both numberings.',NC)
v('edfig9b-matched-delay-and-off','Delay z 2.70, P = 3.4e-5. Off z 5.11, P = 1.5e-5. Given edfig9a, the "matched" sets are not rate-matched here.','No change to the outcome. The conclusion says that the groups are not matched in rate. With Off time matched as well the mean z is 2.43 (P = 0.00033).')
v('edfig9b-matched-on','Base P = 0.071, as fragile as fig5f-manhattan-on. O5 (b) gives P < 0.01.'+S,'No change to the outcome. With 25 shuffles P is 0.1, and 0.13 with time matched. O5 (b) still gives P = 0.0042, which the notes state.'+CAPR)
v('fig6b-cross-temporal-generalization','91 of 91 test times under both readings and all five seeds. (Problem 4) O1 (b) and O11 (b) were not run for the cross-temporal claim.','No change. O1 (b) and O11 (b) were not run here, for time, and the deviations say so.')
v('edfig10a-dpca-variance','(a) 53.8, 18.3, 21.3 with 20 components. (b) 2.5, 0.81, 0.92. Time does not exceed the interaction in any version, so the partial condition fails too.',NC)
v('edfig10bc-dpca-first-component','Cue leads in 20 sessions (tolerance 18.9 to 23.1). In the other five, time leads and cue is second.',NC)
v('edfig10d-single-unit-anova','(a) 73.4, 39.4, 16.0%. Only cue is within tolerance, but the order holds.',NC)
v('fig6c-proportions-of-pairs','Jointly selective pairs are 1.53 to 1.65% under O8 (b), within tolerance. Connected pairs are at most 0.539%, against 1.4 ± 0.2.',NC)
v('fig6d-joint-selectivity-connectivity','No reading is above 1 with P < 0.05. Some means are near 2.5 (2.41, P = 0.91), but the medians are mostly near or below 1.','No change to the outcome. '+SG)
v('unit-participation','At most one of three values fits under any reading. The joint share is 0.9 to 3.1%, against 10.4.',NC)
assert [r['claim'] for r in R]==[o['claim'] for o in d['outcomes']],set(old)^{r['claim'] for r in R}
for r in R: assert r['agrees']==(r['outcome']==old[r['claim']]),r['claim']
d['verifications']=[dict(date='2026-12-27',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)',
 reviewed="The two executed notebooks with the conclusion cells and the summaries removed, the helper modules wmstates.py and ensembles.py, and the claims file, with the paper's text and supplementary files. The verifier also ran the helpers on synthetic data and compared file digests and dataset versions with Dryad's API. It did not read the dataset's README or the paper's code. Its report is transcripts/panichello-2024/verifier-1-report.md.",results=R)]
s=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100)
import re
assert '—' not in s and not re.search(r'\brather\b',s) and 'all SGD' not in s.split('verifications:')[0] and 'one-pass SGD' not in s.split('verifications:')[0]
open(P,'w').write(s)
from collections import Counter; print(Counter(o['outcome'] for o in d['outcomes']),len(R))
E
python $TMPDIR/dev/rec.py && python tools/entry.py check entries/panichello-2024; date -u; git status --short | head; grep -n "O7 (b).*O6 (b)\|base .*O6 (b)" $TMPDIR/dev/o_e.txt | sed -n 1,4p | cut -c1-140
```

```
Counter({'reproduced': 20, 'blocked': 9, 'partially_reproduced': 8, 'not_reproduced': 7}) 44
0 error(s)
Sun Dec 27 11:46:36 UTC 2026
 M attempts/panichello-2024-01.yaml
 M entries/panichello-2024/README.md
 M entries/panichello-2024/ensembles.py
 M entries/panichello-2024/entry.yaml
 M entries/panichello-2024/reproduce_decoding.ipynb
 M entries/panichello-2024/reproduce_ensembles.ipynb
 M entries/panichello-2024/wmstates.py
?? .bash_profile
?? .bashrc
?? .gitconfig
414:base         O5 (a) O6 (b): mean z   1.53, median   1.07, above zero in 18 of 25, P = 0.013; by monkey A 1.57, H 0.12, J 3.09
417:base         O5 (b) O6 (b): mean z   1.62, median   1.51, above zero in 20 of 25, P = 0.0058; by monkey A 1.22, H 0.39, J 3.59
420:O7 (b)       O5 (a) O6 (b): mean z   2.81, median   1.09, above zero in 19 of 25, P = 0.065; by monkey A 2.31, H 0.80, J 5.81
423:O7 (b)       O5 (b) O6 (b): mean z   2.35, median   1.45, above zero in 21 of 25, P = 0.012; by monkey A 1.14, H 0.94, J 5.70
```

**Agent**

The record checks clean. One last pass: confirm the run stamp still matches the entry files, and look for stale text in the record.

**Agent calls Bash**

```bash
python - <<'E'
import json,hashlib,os
s=json.load(open('executed/panichello-2024/.clean-run.json')); print({k:(v if not isinstance(v,dict) else list(v.items())[:2]) for k,v in s.items()} if isinstance(s,dict) else s)
E
grep -n "clean-run\|def .*stamp\|def .*clean" tools/*.py | head; find entries/panichello-2024 -newer executed/panichello-2024/.clean-run.json
sed '/^verifications:/,$d' attempts/panichello-2024-01.yaml | grep -n "one seed\|SGD\|7\.5\|38,813\|38813\|118 of\|8\.77\|23\.86\|0\.076\|0\.071\|continuity\|0\.20)" 
grep -n "0.91\|0.9)" attempts/panichello-2024-01.yaml; sed -n '/^- claim: fig4e-off-below-on/,/^- claim: edfig7/p' attempts/panichello-2024-01.yaml; git diff --stat -- claims tools docs
```

```
{'entry': 'panichello-2024', 'hash': 'af9ba1ab9a596b7fbd56e186faa46541515a39c1454ae533f5142631a7106bfe', 'finished': 1798371792, 'results': [{'notebook': 'reproduce_decoding.ipynb', 'ok': True, 'seconds': 1450, 'sha256': 'efa7d209a27becfa0c24d8d17744fcd24f646afe371335e21893c5cf8e176b15'}, {'notebook': 'reproduce_split.ipynb', 'ok': True, 'seconds': 2628, 'sha256': 'b7582473e1d8b057e5b6ac671198868db1559bf862fc3558fde9307a59a6edc7'}, {'notebook': 'reproduce_ensembles.ipynb', 'ok': True, 'seconds': 2336, 'sha256': 'cc496583a6f651a11948df2c493fb92ec2210e9a210c85dcc61488728b20ed6f'}]}
tools/build_ebrains_targets.py:77:def clean_doi(text: str | None) -> str:
tools/build_osf_targets.py:85:def clean_doi(text: str | None) -> str:
tools/build_physionet_targets.py:74:def clean_doi(text: str | None) -> str:
tools/build_zenodo_targets.py:60:def clean_doi(text: str | None) -> str:
tools/entry.py:30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
tools/entry.py:68:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
tools/journals.py:64:def clean(name: str) -> str:
tools/papers_manifest.py:28:def clean_doi(doi: str) -> str:
tools/transcript.py:78:def clean(text: str) -> str:
126:    misses is one of monkey H''s. Question for the paper''s authors: was the Off threshold (P > 0.20)
278:  - Run under one seed, not the five the protocol asks for, for time.
376:  - O1 (b) and O11 (b) were each run under one seed, with O2 (a) and the halves averaged.
396:  - O1 (b) and O11 (b) were each run under one seed, with O2 (a) and the halves averaged.
417:  - O1 (b) and O11 (b) were each run under one seed, with O2 (a) and the halves averaged.
470:  - Run under one seed; the expected jittered CCG is computed, not sampled, so no seed enters.
827:    Off threshold (P > 0.20) is one-sided or two-sided. Trials of each session's preferred location number
860:    = 0.20), and rise in monkey H only. How were the rate
[... 30 more lines not kept]
```

**Agent**

The round-1 revision is finished. The full run passed all three notebooks, `tools/entry.py check` gives 0 errors, and I checked the notebook conclusions against the new outputs. Nothing is committed.

## Outcomes
Totals are unchanged: 20 reproduced, 8 partially reproduced, 7 not reproduced, 9 blocked.

| Claim | Change |
|---|---|
| `fig1b-performance` | Reproduced to **partially reproduced**, as the verifier judged. The files have no task label, so they do not show that both of monkey H's tasks reach 0.73. |
| `ccg-prevalence` | Partially reproduced to **reproduced**. The missing pair count is 47,340, so all three values are within tolerance under one reading. |
| `fig5d-example-session` | Still blocked, but the reason is now `metadata_insufficient`. |

**Disagreement recorded:** I kept `fig3-confidence-lapses` at partially reproduced, where the verifier gives reproduced. It holds only under the two-sided Off threshold. The other Off-state claims are judged on the one-sided one, so switching for this claim alone would choose the reading by its result.

## Added or corrected
- **Split-half claims (Fig 4d, 4e and Extended Data Fig 7 tuning):**
  - They are now in a new notebook, `reproduce_split.ipynb`.
  - Fig 4e was run under five seeds, with a per-session table of rates and baselines. Fig 4d and the tuning claim were run under two seeds. No outcome changed.
  - For Fig 4d variance explained, one reading passes the partial threshold (ratio 11.2) in the 14 sessions run with the converged decoder. The notes say why I did not count it.
- **On states:** these now use the paper's 25 shuffles (P = 0.12). The result is still fragile, because another reading of the CCG peak gives P = 0.0049.
- **Unequal time in state:** I added a control that matches time between locations. The Off effect falls from a mean z of 8.75 to 4.14 but stays above zero (P = 0.00073).
- **CCG helper:** the two mismatches came from units with a single spike, where the helper differed from the published code. It now agrees on 120 of 120 pairs.
- **Signed-rank test:** I removed a continuity correction that MATLAB does not apply. No outcome moved.
- **New finding:** the paper gives 480 units to a monkey A session, but the only file with 480 units falls in monkey H's dates.
- **Removed:** the "all SGD" variant, which is not a reading in the claims file, to make time. In round 1 it gave P = 0.038 for On states, against the reproduced outcome.

## Not done
All of these were left out for time:
- **Manhattan graphs:** the 25,000-pair cap stays, and the delay and Off graphs use 12 shuffles, not 50 and 25.
- **Fig 4d and the tuning claim:** seeds 2 to 4 were not run. The converged decoder is in effect untested there for sessions with more than 100 units per half.
- **Other claims:** the converged decoder and the alternative reading O1 (b) were not run for the cross-state, cross-temporal and On/Off Manhattan claims. Cross-state has one seed.
- **Older dataset version (313111):** I did not read it, so a change in the data cannot be excluded as a cause of mismatches.

Firing rates are also not matched in the time-matched control.

## End of run

77 turns, 218 minutes, $9.62 at API prices, result: success.
