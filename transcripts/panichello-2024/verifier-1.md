# panichello-2024 · verifier-1 · run 52066868766

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '/\.' | head -100 | xargs ls -la; python3 -c "import numpy,scipy,sklearn;print('ok')"
```

```
Exit code 1
-rw-r--r-- 1 runner runner   17957 Dec 27 07:42 ./ensembles.py
-rw-r--r-- 1 runner runner   65475 Dec 27 07:42 ./panichello-2024.yaml
-rw-r--r-- 1 runner runner   53088 Dec 27 07:48 ./paper/10.1038-s41586-024-08139-9.supp1.pdf
-rw-r--r-- 1 runner runner 3955347 Dec 27 07:48 ./paper/10.1038-s41586-024-08139-9.supp2.pdf
-rw-r--r-- 1 runner runner  201886 Dec 27 07:48 ./paper/10.1038-s41586-024-08139-9.txt
-rw-r--r-- 1 runner runner  128484 Dec 27 07:42 ./reproduce_decoding.ipynb
-rw-r--r-- 1 runner runner   88423 Dec 27 07:42 ./reproduce_ensembles.ipynb
-rw-r--r-- 1 runner runner   38893 Dec 27 07:42 ./wmstates.py
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy,sklearn;print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cat panichello-2024.yaml
```

```
<persisted-output>
Output too large (63.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/c6dd6c93-44bd-4a05-b541-e3a4e7f31aa7/tool-results/bl7hsxusm.txt

Preview (first 2KB):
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
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat wmstates.py
```

**Agent calls Bash**

```bash
cat ensembles.py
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

```
<persisted-output>
Output too large (38KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/c6dd6c93-44bd-4a05-b541-e3a4e7f31aa7/tool-results/bjcexluzm.txt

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

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        print('--- OUT', list(o.get('data',{}).keys())); print(t)
E
python3 $TMPDIR/d.py reproduce_decoding.ipynb > $TMPDIR/dec.txt; python3 $TMPDIR/d.py reproduce_ensembles.ipynb > $TMPDIR/ens.txt; wc $TMPDIR/*.txt paper/*.txt; head -c 45000 $TMPDIR/dec.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 29000 panichello-2024.yaml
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
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 panichello-2024.yaml | head -c 29000
```

```
ate (On 1, Off 0) immediately
    after fixation offset, with cue location and task as co-regressors; coefficients are averaged over
    a monkey's sessions, with a bootstrap over sessions (Extended Data Fig 2c legend). O2 and O9 are
    open. Trials are the correct ones (Data preprocessing). Reproduced when the mean coefficient is
    negative and the 95% bootstrap interval is below zero in all three monkeys; partially reproduced
    when that holds in two. Read off the plot in Peer Review File Fig R5, the coefficients are about
    -37 (A), -15 (H) and -12 ms (J).
- id: edfig6a-off-states-carry-no-code
  statement: Decoders trained on Off states do not decode held-out Off states above chance; only
    decoders trained and tested on On states do.
  source: Results, Coordinated, intermittent rate-coding of memoranda, paragraph 1; Extended Data Fig.
    6a; Peer Review File, page 18
  quote: classifiers trained only on Off states and tested on held-out Off states did not perform
    reliably above chance (Extended Data Fig. 6a ), suggesting that Off states reflect time periods
    with no reliable information
  criterion: As DECODER, with only trials labelled Off (or On) at a time point entering the training
    set or held out as test; test confidence averaged over 500 to 1,400 ms, per session (Classification
    of cue location, cross-state). The test is not named for this panel; SIGN-RANK over sessions
    against 0.5, the paper's test for other session means, is used. The finding for Off is a claim of
    absence. Reproduced when training and testing on On is significantly above 0.5 and the other three
[... 462 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 panichello-2024.yaml
```

**Agent calls Bash**

```bash
head -c 29000 wmstates.py
```

```
an average of 1.4 ± 0.2% of neuronal pairs exhibited significant CCGs to
    that cue location during memory delay
  depends_on:
  - ccg-prevalence
  expected:
  - quantity: pairs jointly selective for a given cue location
    value: 1.47
    tolerance: 0.4
    unit: percent
  - quantity: pairs with a significant CCG for a given cue location
    value: 1.4
    tolerance: 0.2
    unit: percent
  criterion: A unit is selective when a one-way ANOVA of its rate from 0 to 400 ms after cue on cue
    location has P < 0.05, and it prefers the location of its greatest mean rate; a pair is jointly
    selective when both prefer the same location (Joint selectivity). Percentages are per location,
    averaged over the eight and over sessions. Reproduced when both are within tolerance, partially
    reproduced when one is, under one reading of O5, O6 and O8, the last read here for pairs, (a) all
    pairs of the session or (b) pairs of units above 1 Hz.
- id: fig6d-joint-selectivity-connectivity
[... 75 more lines not kept]
```

```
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

DATASET, VERSION = "kkwh70sct", "475316"
DATA = str(Path("/tmp") / "dryad" / DATASET / VERSION)            # where the registry stages the pinned version
PAPER = "panichello-2024"
[... 723 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 wmstates.py
```

```
r sum is greatest. z: trials x delay samples x units;
    on, off: trials x delay samples. Returns aligned functions, and the same less the mean of `null`
    functions with cue labels shuffled across trials, aligned the same way; units x 8 x (On, Off)."""
    sums = np.stack([np.einsum("ts,tsu->tu", m.astype(np.float32), z) for m in (on, off)], 2)
    n = np.stack([on.sum(1), off.sum(1)], 1).astype(float)

    def curves(c):
        S = np.stack([sums[c == k].sum(0) for k in range(1, 9)])
        N = np.stack([n[c == k].sum(0) for k in range(1, 9)])
        with np.errstate(invalid="ignore", divide="ignore"):
            f = (S / N[:, None]).transpose(1, 0, 2)
        best = np.argmax(np.nan_to_num(f.sum(2), nan=-np.inf), 1)
        shift = (best[:, None] + np.arange(8)) % 8
        return np.take_along_axis(f, shift[:, :, None], 1)
    true = curves(cue)
    zero = np.mean([curves(rng.permutation(cue)) for _ in range(null)], 0)
    return true, true - zero


def rm_anova(f):
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/dec.txt
```

```
##### [0] markdown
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

**What the dataset holds.** Per session: 1 ms spike rasters from 500 ms before to 1,450 ms after the cue for
every sorted unit, the cue location, whether the trial was correct, and its stop condition. It holds no task
label, fixation offset, reaction time, eye position, LFP, action potential band or unit depth.

[... 491 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/dec.txt | head -c 29500
```

```
l, and incorrect trials were rare.

The files do not say which task a trial belongs to, so the tasks are pooled. Monkey J did MGS only, so its value is the claim's. For A and H the cell prints the lowest value either task can have given the pooled one, for an even mix of the interleaved tasks and for uneven ones.

##### [17] code
t = info.assign(wrong=info.incorrect + info.target_break)
t["a: completed"] = t.correct / (t.correct + t.wrong)
t["a, target_break left out"] = t.correct / (t.correct + t.incorrect)
t["b: with fixation breaks"] = t.correct / (t.correct + t.wrong + t.fix_break)
cols = ["a: completed", "a, target_break left out", "b: with fixation breaks"]
print("proportion correct, both tasks pooled; mean over each monkey's sessions, then the lowest session")
print(t.groupby("monkey")[cols].mean().round(3).to_string())
print(t.groupby("monkey")[cols].min().round(3).to_string())
print("\nIf a share q of the completed trials belongs to one task, that task's proportion correct is at least 1 - (1 - pooled) / q:")
for q in (0.5, 0.45, 0.4):
    low = 1 - (1 - t[cols]) / q
    print(f"  q = {q}:", low.groupby(t.monkey).mean().round(3).to_dict("index"))
--- OUT []
proportion correct, both tasks pooled; mean over each monkey's sessions, then the lowest session
        a: completed  a, target_break left out  b: with fixation breaks
[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 $TMPDIR/dec.txt | head -c 34500 | head -c 29500
```

```
trials; On   818, mean 2.92, median 3; Off  1100, mean 3.93, median 4
every fifth session, base   O2 (a), all SGD:   280 trials; On   818, mean 2.92, median 3; Off   764, mean 2.73, median 3
monkey A                    O2 (a):   658 trials; On  1516, mean 2.30, median 2; Off  2039, mean 3.10, median 3
monkey A                    O2 (b):   658 trials; On  1516, mean 2.30, median 2; Off  2820, mean 4.29, median 4
monkey A                    O2 (a), all SGD:   658 trials; On  2081, mean 3.16, median 3; Off  1836, mean 2.79, median 3
monkey H                    O2 (a):   492 trials; On  1342, mean 2.73, median 3; Off  1286, mean 2.61, median 2
monkey H                    O2 (b):   492 trials; On  1342, mean 2.73, median 3; Off  1868, mean 3.80, median 4
monkey H                    O2 (a), all SGD:   492 trials; On  1342, mean 2.73, median 3; Off  1286, mean 2.61, median 2
monkey J                    O2 (a):   430 trials; On   759, mean 1.77, median 2; Off  1447, mean 3.37, median 3
monkey J                    O2 (b):   430 trials; On   759, mean 1.77, median 2; Off  2076, mean 4.83, median 5
monkey J                    O2 (a), all SGD:   430 trials; On   759, mean 1.77, median 2; Off  1447, mean 3.37, median 3
sessions of 100 units or less O2 (a):   342 trials; On   457, mean 1.34, median 1; Off  1298, mean 3.80, median 4
sessions of 100 units or less O2 (b):   342 trials; On   457, mean 1.34, median 1; Off  1917, mean 5.61, median 6
sessions of 100 units or less O2 (a), all SGD:   342 trials; On  1022, mean 2.99, median 3; Off  1095, mean 3.20, median 3
sessions above 100 units    O2 (a):  1238 trials; On  3160, mean 2.55, median 2; Off  3474, mean 2.81, median 3
sessions above 100 units    O2 (b):  1238 trials; On  3160, mean 2.55, median 2; Off  4847, mean 3.92, median 4
sessions above 100 units    O2 (a), all SGD:  1238 trials; On  3160, mean 2.55, median 2; Off  3474, mean 2.81, median 3


##### [36] markdown
[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88501 $TMPDIR/dec.txt; echo; echo =======ENS; head -c 22000 $TMPDIR/ens.txt
```

```
m].mean(0).round(1).tolist(), "(b)", b[MONKEY == m].mean(0).round(2).tolist())
--- OUT []
share of variance (%): cue, time, interaction; paper 29.3, 9.3, 4.5
(a) of trial-averaged variance, 20 components: [53.8, 18.3, 21.3]; order cue > time > interaction in 7 of 25 sessions
(b) with single-trial noise in the denominator, 20 components: [2.5, 0.81, 0.92]
    monkey A (a) [64.1, 12.4, 24.5] (b) [3.75, 0.75, 1.29]
    monkey H (a) [47.4, 21.0, 19.2] (b) [1.78, 0.78, 0.71]
    monkey J (a) [46.5, 23.4, 19.2] (b) [1.54, 0.95, 0.63]
(a) of trial-averaged variance, all components: [53.8, 18.5, 30.1]; order cue > time > interaction in 1 of 25 sessions
(b) with single-trial noise in the denominator, all components: [2.5, 0.82, 1.24]
    monkey A (a) [64.1, 12.6, 28.8] (b) [3.75, 0.76, 1.5]
    monkey H (a) [47.4, 21.3, 31.7] (b) [1.78, 0.79, 1.15]
    monkey J (a) [46.5, 23.7, 30.1] (b) [1.54, 0.95, 0.96]


##### [58] markdown
## edfig10bc-dpca-first-component

> In 21 of 25 sessions the leading dPCA component carries the cue in a time-invariant way; in the other 4 it is a cue-invariant ramp and the second component carries the cue.

[... 454 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +22001 $TMPDIR/ens.txt | head -c 29500
```

**Agent calls Bash**

```bash
tail -c +51501 $TMPDIR/ens.txt
```

```
lse np.nan
                print(f"{reading:7s} {O5[o5]} {O6[o6]}: mean z {np.nanmean(v):6.2f}, median {np.nanmedian(v):6.2f}, above zero in {(v > 0).sum()} of {n}, P = {p:.2g}; by monkey {by_monkey(v)}")
def halves(state, which=slice(None)):
    """How much the shuffles matter: the base reading with each half of its shuffles as the null."""
    for name, k in (("first half ", slice(1, 7)), ("second half", slice(7, 13))):
        v = np.array([E.zdist(np.concatenate([r["dist"][state, "base"][:1], r["dist"][state, "base"][k]]), which)[0, 0] for r in R])
        print(f"base reading, {name} of the shuffles: mean z {np.nanmean(v):.2f}, P = {W.signrank(v):.2g}")
report("delay")
halves("delay")
print("z per session, base reading:", zs("delay", "base")[:, 0, 0].round(2).tolist())
raw = np.array([r["dist"]["delay", "base"][:, :, 0, 0].mean(1) for r in R])
print("mean distance in edges, real and mean of shuffles, per session:", [(round(a, 1), round(b, 1)) for a, b in zip(raw[:, 0], raw[:, 1:].mean(1))])
--- OUT []
base    O5 (a) O6 (a): mean z   4.10, median   3.78, above zero in 24 of 25, P = 2.1e-05; by monkey A 4.12, H 4.08, J 4.11
base    O5 (a) O6 (b): mean z   1.53, median   1.07, above zero in 18 of 25, P = 0.013; by monkey A 1.57, H 0.12, J 3.09
base    O5 (a) O6 (c): mean z   3.73, median   3.11, above zero in 23 of 25, P = 5.4e-05; by monkey A 4.40, H 3.94, J 2.53
base    O5 (b) O6 (a): mean z   5.65, median   4.96, above zero in 23 of 25, P = 1.9e-05; by monkey A 6.24, H 5.24, J 5.28
base    O5 (b) O6 (b): mean z   1.62, median   1.51, above zero in 20 of 25, P = 0.0061; by monkey A 1.22, H 0.39, J 3.59
base    O5 (b) O6 (c): mean z   5.39, median   4.86, above zero in 24 of 25, P = 1.5e-05; by monkey A 5.84, H 6.07, J 3.96
O7 (b)  O5 (a) O6 (a): mean z   4.71, median   4.66, above zero in 24 of 25, P = 3e-05; by monkey A 4.79, H 4.17, J 5.20
[... 297 more lines not kept]
```

```
5, P = 0.15; by monkey A 5.39, H 30.93, J -7.95
O7 (b)  O5 (b) O6 (a): mean z  22.64, median   7.70, above zero in 19 of 25, P = 0.0047; by monkey A 17.82, H 48.57, J -0.10
O7 (b)  O5 (b) O6 (b): mean z  21.31, median   7.46, above zero in 19 of 25, P = 0.0037; by monkey A 13.81, H 47.30, J 2.30
O7 (b)  O5 (b) O6 (c): mean z  22.75, median   7.14, above zero in 18 of 25, P = 0.0071; by monkey A 16.80, H 50.21, J -0.13
all SGD O5 (a) O6 (a): mean z   7.62, median   2.44, above zero in 15 of 25, P = 0.044; by monkey A 6.54, H 16.86, J -1.38
all SGD O5 (a) O6 (b): mean z   7.00, median   3.24, above zero in 15 of 25, P = 0.041; by monkey A 6.79, H 14.52, J -1.30
all SGD O5 (a) O6 (c): mean z   7.26, median   2.54, above zero in 15 of 25, P = 0.063; by monkey A 6.07, H 16.63, J -1.75
all SGD O5 (b) O6 (a): mean z  12.27, median   3.09, above zero in 18 of 25, P = 0.0043; by monkey A 13.16, H 20.82, J 1.24
all SGD O5 (b) O6 (b): mean z  11.16, median   3.62, above zero in 17 of 25, P = 0.004; by monkey A 11.42, H 19.42, J 1.36
all SGD O5 (b) O6 (c): mean z  11.69, median   2.82, above zero in 17 of 25, P = 0.0061; by monkey A 11.47, H 21.22, J 1.10
base reading, first half  of the shuffles: mean z 7.16, P = 0.085
base reading, second half of the shuffles: mean z 10.06, P = 0.067

locations 1-4 and 5-8 as cueAngIdx numbers them:
base    O5 (a) O6 (a): mean z   6.70, median   0.61, above zero in 16 of 25, P = 0.08; by monkey A 4.58, H 16.85, J -1.87
base    O5 (a) O6 (b): mean z   6.11, median   0.81, above zero in 15 of 25, P = 0.076; by monkey A 4.85, H 14.64, J -1.84
base    O5 (a) O6 (c): mean z   6.78, median   0.61, above zero in 15 of 25, P = 0.14; by monkey A 4.22, H 17.88, J -2.25
base    O5 (b) O6 (a): mean z   9.03, median   1.66, above zero in 17 of 25, P = 0.0091; by monkey A 7.70, H 19.11, J -0.61
base    O5 (b) O6 (b): mean z   8.47, median   2.17, above zero in 19 of 25, P = 0.0051; by monkey A 7.82, H 17.11, J -0.47
base    O5 (b) O6 (c): mean z   9.00, me
[... 213 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -nE "^(Data preproc|Classification|Labell|Tuning|Population|CCG|Manhattan|Mixture|Joint|Firing-rate|Functional|Statistics|Methods|Demixed|Single-neuron|Data avail|Code avail)" *.txt; grep -n -i "fitclinear\|boxcar\|subsampl\|held out\|1,000 spikes\|Dryad" *.txt | cut -c1-300
```

```
135:Firing-rate estimates for each unit and time point relative to cue onset were z -scored across trials before classification. We used linear classifiers to quantify the amount of information on the location of the cue in populations of simultaneously recorded units. We held out each trial for test one by one, training a logistic regression classifier (as implemented by fitclinear.m in MATLAB) to predict cue location using the population vector of firing rates. Specifically, classifiers were trained to discriminate the same cue location as the test trial from the opposite cue location, using the applicable subset of trials from the training set. Data were subsampled during training to equalize trial counts for the two conditions. A unique classifier was trained and tested for each time point relative to cue onset. ‘Classification accuracy’ reflects the proportion of correctly classified test trials (Fig. 2c ); ‘classifier confidence’ is the non-thresholded value of the logistic function corresponding to the probability assigned by the classifier to the correct label at test (Fig. 3 ).
263:Mixture modeling of behavior. (A) Histogram of confidence values during memory delay time points (one cue location) from three example sessions. Dashed line shows the best fitting beta distribution. Solid line shows the best fitting mixture of two beta distributions. Purple and yellow lines show the individual component distributions for the two-state model. (B) Histogram showing average proportion-weighted component modes (bootstrap). (C) Cross-validated model comparison results for 2-state vs 1-state fits for all sessions (N = 25). The 2-state model outperforms the 1-state (p = 0.009, chi-squared). Light circles show individual session scores; dark circle shows mean across sessions; black line shows equivalent model performance.
362:Statistics
414:Population characteristics
461:Methods
700:CCG). Otherwise you may end up shifting a high CCG in one condition to the same ‘tail’ le
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for u in "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.kkwh70sct" "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.kkwh70sct/versions" "https://datadryad.org/api/v2/versions/475316/files?per_page=100"; do echo "== $u"; curl -sS -m 60 "$u" | head -c 12000; echo; done
```

```
<persisted-output>
Output too large (33.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/c6dd6c93-44bd-4a05-b541-e3a4e7f31aa7/tool-results/bkfg7e9xw.txt

Preview (first 2KB):
== https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.kkwh70sct
{"_links":{"self":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.kkwh70sct"},"stash:versions":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.kkwh70sct/versions"},"stash:version":{"href":"/api/v2/versions/475316"},"stash:download":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.kkwh70sct/download"},"curies":[{"name":"stash","href":"https://github.com/datadryad/dryad-app/blob/main/documentation/apis/link_relations.md#{rel}","templated":"true"}]},"identifier":"doi:10.5061/dryad.kkwh70sct","id":138209,"storageSize":151817822,"relatedPublicationISSN":"0028-0836","title":"Intermittent rate coding and cue-specific neuronal ensembles support working memory","authors":[{"firstName":"Matthew F.","lastName":"Panichello","email":"[removed: an e-mail address]","affiliation":"Stanford University","affiliationROR":"https://ror.org/00f54p054","affiliations":[{"organization":"Stanford University","identifier":"https://ror.org/00f54p054"}],"orcid":"0000-0003-0270-782X"},{"firstName":"Donatas","lastName":"Jonikaitis","email":"[removed: an e-mail address]","affiliation":"Stanford University","affiliationROR":"https://ror.org/00f54p054","affiliations":[{"organization":"Stanford University","identifier":"https://ror.org/00f54p054"}]},{"firstName":"Jin","lastName":"Oh","email":"[removed: an e-mail address]","affiliation":"Stanford University","affiliationROR":"https://ror.org/00f54p054","affiliations":[{"organization":"Stanford University","identifier":"https://ror.org/00f54p054"}]},{"firstName":"Shude","lastName":"Zhu","email":"[removed: an e-mail address]","affiliation":"Stanford University","affiliationROR":"https://ror.org/00f54p054","affiliations":[{"organization":"Stanford University","identifier":"https://ror.org/00f54p054"}]
[... 3 more lines not kept]
```

**Agent**

Notebook and claims file are read; next I'm checking the Methods passages and the archive's file list and README metadata.

**Agent calls Bash**

```bash
sed -n 20,120p paper/10.1038-s41586-024-08139-9.txt | cut -c1-6000 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 120,205p paper/10.1038-s41586-024-08139-9.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/api.py <<'E'
import json,urllib.request,re,html
def g(u): return json.load(urllib.request.urlopen(u,timeout=60))
b="https://datadryad.org/api/v2"
d=g(b+"/datasets/doi%3A10.5061%2Fdryad.kkwh70sct")
for k in ("abstract","methods","usageNotes","versionNumber","versionStatus","publicationDate","lastModificationDate","changedFields","relatedWorks"):
    print(k,":",re.sub(r"<[^>]+>"," ",html.unescape(str(d.get(k))))[:5000])
v=g(b+"/datasets/doi%3A10.5061%2Fdryad.kkwh70sct/versions")
for x in v["_embedded"]["stash:versions"]:
    i=x["_links"]["self"]["href"]; print(i,x.get("versionNumber"),x.get("publicationDate"),x.get("versionStatus"),x.get("versionChanges"))
for i in (475316,313111):
    f=g(b+f"/versions/{i}/files?per_page=100"); print(i,f.get("total"))
    for x in f["_embedded"]["stash:files"]: print(x["path"],x["size"],x.get("status"),(x.get("digest") or "")[:16],x["_links"]["self"]["href"],x.get("description"))
E
python3 -I $TMPDIR/api.py
```

```
abstract :  Persistent, memorandum-specific neuronal spiking activity has long been hypothesized to underlie working memory. However, emerging evidence suggests a possible role for ‘activity-silent’, synaptic mechanisms. This issue remains controversial because evidence for either view has largely relied on datasets that fail to capture single-trial population dynamics or on indirect measures of neuronal spiking. We addressed this by examining the dynamics of mnemonic information on single trials obtained from large, local populations of lateral prefrontal neurons recorded simultaneously in monkeys performing a working memory task.  Here, we show that mnemonic information does not persist in the spiking activity of neuronal populations during memory delays, but instead alternates between coordinated ‘On’ and ‘Off’ states. At the level of single neurons, Off states are driven both by a loss of selectivity for memoranda and a return of firing rates to spontaneous levels. Further exploiting the large-scale recordings, we show that mnemonic information is available in the patterns of functional connections among neuronal ensembles during Off states. Our results suggest that intermittent periods of memoranda-specific spiking coexist with synaptic mechanisms to support working memory.  
methods :   Subjects  
 Three adult male rhesus monkeys ( Macaca mulatta ) participated in the experiment. Monkey A, H, and J weighed 11, 14, and 12 kg, respectively. All surgical and experimental procedures were approved by the Stanford University Institutional Animal Care and Use Committee and were in accordance with the policies and procedures of the National Institutes of Health. 
  Behavioral task                           
 Stimuli were presented on a VIEWPixx3D monitor positioned at a viewing distance of 60 cm using Psychtoolbox and MATLAB (MathWorks). Eye position was monitored at 1kHz using an Eyelink 1000 eye-tracking system (SR Research). On each trial, the animals were presente
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import re,json,urllib.request
s=open(__import__('sys').argv[1]).read(); d=open(__import__('sys').argv[2]).read()
u=[int(x) for x in re.findall(r"units, (\d+) pairs, minutes",s)]
print(len(u),sum(u),sum(u)/len(u))
h=dict(re.findall(r"(\d{6}\.mat) ([0-9a-f]{64})",d))
f=json.load(urllib.request.urlopen("https://datadryad.org/api/v2/versions/475316/files?per_page=100",timeout=60))["_embedded"]["stash:files"]
print("sha match",sum(h.get(x["path"])==x["digest"] for x in f),"of",len(h))
rows=re.findall(r"^ (\d{6}) +([AHJ]) +(\d+) +(\d+) +(\d+) +(\d+)",s.replace("\n","\n"),re.M)
# table row: name monkey trials units bins ... O6a units ... pairs
P=[]
for l in s.splitlines():
    m=re.match(r"^ (\d{6}) +[AHJ] ",l)
    if m:
        t=l.split(); P.append((t[0],float(t[-4]),float(t[-3]),float(t[-2]),float(t[-1])))
print(len(P))
# lower bound for pairs eligible anywhere under O6(b)
import statistics as st
for p,x in zip(P,u): print(p[0],p[1],p[2],p[3],x, round(x/p[4],2))
E
python3 -I $TMPDIR/c.py $TMPDIR/ens.txt $TMPDIR/dec.txt; python3 -m pip --version; pip download numpy 2>&1 | tail -1
```

**Agent calls Bash**

```bash
P=paper/10.1038-s41586-024-08139-9.txt; grep -n -i "480 \|monkey A\|1,653\|preferred\|29\.3\|67%\|0\.66\|10 sessions\|N = 10" $P | cut -c1-400 | tail -40; sed -n 205,330p $P | cut -c1-1800 | grep -i "extended data\|fig\|CCG\|Manhattan\|state" | head -60
```

```
25 1194327 47773.08
sha match 25 of 25
25
210921 5356.0 4913.62 5356.0 6095 0.67
210927 2415.0 2308.25 2701.0 3561 0.73
210929 3160.0 3171.75 3321.0 3810 0.57
211001 2278.0 2197.12 2415.0 2830 0.51
211006 435.0 476.88 528.0 651 0.41
211007 2556.0 2680.0 3321.0 4266 0.59
211008 741.0 703.88 820.0 859 0.56
211011 1176.0 1171.62 1326.0 1577 0.4
211013 3486.0 3244.25 3403.0 4468 0.35
211015 1830.0 1722.5 1891.0 2309 0.63
221017 35511.0 34003.62 36856.0 38984 0.83
221019 69006.0 66856.75 72771.0 77981 0.68
221020 11026.0 10570.25 11026.0 11761 0.71
221021 113050.0 111001.75 114003.0 128799 0.75
221024 107880.0 105300.62 113050.0 135968 0.53
221025 77421.0 77705.38 83845.0 93917 0.62
221026 43660.0 44162.5 48516.0 56661 0.57
[... 10 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls *.whl && rm -f numpy-*.whl; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy numba scikit-learn 2>&1 | tail -2
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, wmstates as W, ensembles as E
from scipy import stats
rng=np.random.default_rng(0)
# signrank
x=np.arange(1,26.)
r=25*26/4; sd=np.sqrt(25*26*51/24)
print("signrank all-positive n=25: helper",W.signrank(x),"no continuity corr",2*stats.norm.sf(r/sd))
# CCG reference (own direct translation)
def ref(a,b):
    def jit(z):
        z=z.astype(float);p=z.mean(0);t=p.reshape(36,25).sum(1);t[t==0]=1e-9
        return p*np.repeat(z.reshape(len(z),36,25).sum(2)/t,25,axis=1)
    def xc(p,q):
        o=[]
        for l in range(-100,101):
            u,v=(p[:,:900+l],q[:,-l:]) if l<=0 else (p[:,l:],q[:,:900-l])
            d=np.sqrt(u.sum()*v.sum()); o.append((u*v).sum()/d if d>0 else 0)
        return np.array(o)
    c=xc(a.astype(float),b.astype(float))-xc(jit(a),jit(b))
    base=np.r_[c[1:50],c[151:200]];near=c[90:111]
    if near.argmax()==10 or not near.max()>base.mean()+7*base.std(ddof=1): return 0
    return 3 if near.max()==c.max() else 1
def make(ntr,nu,rate,frac):
    x=(rng.random((ntr,900,nu))<rate/1000).astype(np.uint8)
    for k in range(0,nu-1,4):           # coupled pairs, 3 ms lag
        src=np.roll(x[:,:,k],3,1)&(rng.random((ntr,900))<.15); src[:,:3]=0; x[:,:,k+1]|=src
    full=x.copy()
    if frac<1:
        m=np.zeros((ntr,900),bool)
        for i in range(ntr):
            for s in rng.integers(0,900,max(1,int(frac*900/150))): m[i,s:s+150]=1
        x=x*m[:,:,None].astype(np.uint8)
    return x,full
for name,rate,frac in (("dense",12,1),("Off-like 40%",8,.5),("On-like 10%",8,.12)):
    x,full=make(8*50,24,rate,frac); cue=np.repeat(np.arange(1,9),50)
    el=E.eligible(full,cue); el[:,1]=el[:,0]
    g=E.graphs(x,cue,el,0,np.random.default_rng(1),full=full)
    tab={}
    for u in range(len(g["pj"])):
        for c in range(8):
            a=x[cue==c+1]; q=(int(g["sig"][u,c]),ref(a[:,:,g["pj"][u]],a[:,:,g["pk"][u]])); tab[q]=tab.get(q,0)+1
    print(name,"(helper, direct): count",tab)
    d=[E.graphs(x,cue,el,12,np.random.default_rng(1),full=full,first=a,screen=b)["dist"][:,:,:,0].sum(1) for a,b in ((0.,0.),(3.5,4.))]
    print("   edges real / shuffle mean, unscreened",d[0][0],d[0][1:].mean(0).round(1)," screened",d[1][0],d[1][1:].mean(0).round(1))
# decoder null and signal, label-shuffle calibration
for nu in (60,200):
    z=W.zscore(rng.normal(size=(240,40,nu)).astype(np.float32)); cue=np.repeat(np.arange(1,9),30)
    o=W.decode(z,cue,5,50); lab,_=W.label_states(o)
    print("noise",nu,"acc",(o[:,0]>.5).mean().round(3),"On frac",(lab==1).mean().round(4),"Off",(lab==2).mean().round(3),"null SD",o[:,1:].std().round(3),"conf",o[:,0].mean().round(3))
from sklearn.linear_model import LogisticRegression
nu=60;z=rng.normal(size=(240,2,nu)).astype(np.float32);cue=np.repeat(np.arange(1,9),30);z[cue==1]+=.3;z=W.zscore(z)
o=W.decode(z,cue,5,solver="converged")[:,0]
rows=np.flatnonzero((cue==1)|(cue==5));e=[]
for i in rows[:30]:
    tr=rows[rows!=i]; n=len(tr)-1
    # unbalanced by one trial; approximate
    m=LogisticRegression(C=1.0,tol=1e-8,max_iter=5000).fit(z[tr,0],cue[tr]==1); e.append(m.predict_proba(z[[i],0])[0,1])
print("converged vs sklearn corr",np.corrcoef(e,o[rows[:30],0])[0,1],"mean abs diff",np.abs(np.array(e)-o[rows[:30],0]).mean())
# rm_anova against statsmodels-free check: null calibration
p=[W.rm_anova(rng.normal(size=(50,8,2))+rng.normal(size=(50,1,1)))[3] for _ in range(1000)]; print("rm_anova null FPR",np.mean(np.array(p)<.05))
r=rng.normal(size=(100,10,400)); p=W.cue_time_anova(r,np.tile(np.arange(1,9),13)[:100]); print("cue_time_anova null FPR",(p<.05).mean(1))
# occupancy artefact: independent Poisson units, no ensembles, Off occupancy differs by location
zs=[]
for s in range(12):
    x=(rng.random((400,900,40))<10/1000).astype(np.uint8); cue=np.repeat(np.arange(1,9),50); full=x.copy()
    occ=np.linspace(.2,.6,8)[rng.permutation(8)]
    m=np.zeros((400,900),bool)
    for i in range(400):
        for b in range(9): m[i,b*100:b*100+100]=rng.random()<occ[cue[i]-1]
    x=x*m[:,:,None].astype(np.uint8); el=E.eligible(full,cue)
    zs.append(E.zdist(E.graphs(x,cue,el,12,np.random.default_rng(s),full=full)["dist"])[0,0])
print("occupancy-only synthetic z",np.round(zs,1),"P",W.signrank(zs,exact=True))
E
time $TMPDIR/v/bin/python $TMPDIR/t.py $PWD; grep -c "^- id:" panichello-2024.yaml; rm -rf __pycache__; ls
```

```
numpy-2.5.5-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
/tmp/claude-1001/v/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:1556: FutureWarning: 'C' was deprecated in version 1.10 and will be removed in 1.14. Use alpha instead. Note that setting the new parameter alpha=1/C gives the same results as the old C. You can avoid this warning by setting alpha and leaving C to its default.
  warnings.warn(depr_msg, FutureWarning)
/tmp/claude-1001/v/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:1556: FutureWarning: 'C' was deprecated in version 1.10 and will be removed in 1.14. Use alpha instead. Note that setting the new parameter alpha=1/C gives the same results as the old C. You can avoid this warning by setting alpha and leaving C to its default.
  warnings.warn(depr_msg, FutureWarning)
/tmp/claude-1001/v/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:1556: FutureWarning: 'C' was deprecated in version 1.10 and will be removed in 1.14. Use alpha instead. Note that setting the new parameter alpha=1/C gives the same results as the old C. You can avoid this warning by setting alpha and leaving C to its default.
  warnings.warn(depr_msg, FutureWarning)
/tmp/claude-1001/v/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:1556: FutureWarning: 'C' was deprecated in version 1.10 and will be removed in 1.14. Use alpha instead. Note that setting the new parameter alpha=1/C gives the same results as the old C. You can avoid this warning by setting alpha and leaving C to its default.
  warnings.warn(depr_msg, FutureWarning)
/tmp/claude-1001/v/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:1556: FutureWarning: 'C' was deprecated in version 1.10 and will be removed in 1.14. Use alpha instead. Note that setting the new parameter alpha=1/C gives the same
[... 82 more lines not kept]
```

**Agent**

The occupancy result needs a control, so I'm running equal and milder occupancy differences in parallel.

**Agent calls Bash**

```bash
cat > $TMPDIR/o.py <<'E'
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,sys.argv[1])
import numpy as np, wmstates as W, ensembles as E
lo,hi=float(sys.argv[2]),float(sys.argv[3]); zs=[]
rng=np.random.default_rng(3)
for s in range(8):
    x=(rng.random((400,900,40))<.01).astype(np.uint8); cue=np.repeat(np.arange(1,9),50); full=x.copy()
    occ=np.linspace(lo,hi,8)[rng.permutation(8)]
    m=np.repeat(rng.random((400,9))<occ[cue-1][:,None],100,1)
    x=x*m[:,:,None].astype(np.uint8)
    zs.append(E.zdist(E.graphs(x,cue,E.eligible(full,cue),12,np.random.default_rng(s),full=full)["dist"])[0,0])
print("occupancy",lo,hi,"z",np.round(zs,1),"mean",np.mean(zs).round(2),"P",round(W.signrank(zs,exact=True),4))
E
export NUMBA_NUM_THREADS=1
for a in ".4 .4" ".35 .45" ".3 .5"; do timeout 170 $TMPDIR/v/bin/python $TMPDIR/o.py $PWD $a & done; wait
grep -c "blocked" $TMPDIR/dec.txt; ls
```

```
occupancy 0.3 0.5 z [-0.8  4.9  3.4  3.3  0.1  1.3  7.2  8.4] mean 3.49 P 0.0234
occupancy 0.35 0.45 z [-4.5  2.5  5.7 -1.4 -0.7  8.   2.  -1.3] mean 1.3 P 0.4609
occupancy 0.4 0.4 z [-1.3  1.9  1.3  0.5 -1.   3.1 -0.3  2.2] mean 0.8 P 0.1953
4
bunfig.toml
ensembles.py
node_modules
package-lock.json
package.json
panichello-2024.yaml
paper
pnpm-lock.yaml
reproduce_decoding.ipynb
reproduce_ensembles.ipynb
scripts
wmstates.py
yarn.lock
```

**Agent**

# Verification report, round 1: doi:10.1038/s41586-024-08139-9, DRYAD kkwh70sct v475316

The claims file has 44 claims: 35 tested and 9 treated as blocked. My outcomes are 20 reproduced, 8 partially_reproduced, 7 not_reproduced and 9 blocked.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| recording-yield | reproduced | 25 sessions, 8,225 units, mean 329.0. The 1,000-spike exclusion cannot be re-applied, because the rasters cover only 12 to 31 min per session. |
| fig1b-performance | partially_reproduced | Pooled values are A 0.950, H 0.867, J 0.982, but there is no task label and the criterion is per task. J (MGS only) passes directly and A passes at every bound shown. H's worst case is 0.733 for an even task mix and 0.704 at q = 0.45. |
| delay-selective-units | reproduced | 43.9% against 44 ± 4.4. |
| edfig1-functional-class-distance | blocked (data_missing) | No unit depth and no fixation offset. |
| fig2c-accuracy-across-sessions | reproduced | 91 of 91 time points have P < 0.001 under all seeds, O1 (b) and O11 (b). |
| fig2c-accuracy-each-session | reproduced | Range 55.5 to 88.0%, inside 53.1 to 64.9 and 80.1 to 97.9. All 25 sessions have P < 0.001 under both test units. |
| fig2d-accuracy-by-location | reproduced | 67.9 to 72.5%, largest P 1.3e-5. |
| edfig2a-confidence-reaction-time | blocked (data_missing) | No reaction time, task or fixation offset. |
| fig3-confidence-lapses | reproduced | Holds only under O2 (b): 25 of 25 sessions, median 3, in every seed. O2 (a) gives 24 of 25 (lowest share 0.45), which fails the criterion. |
| edfig4-microsaccades | blocked (data_missing) | No eye position. |
| edfig5-two-state-model | reproduced | 24 or 25 of 25 sessions, P ≤ 4.2e-6. The criterion accepts a larger count, but the paper has 19. |
| edfig5b-component-modes | reproduced | Reading (b) is within tolerance in all five seeds (lower mode 0.461 to 0.484, bound 0.46). Reading (a) fails in seeds 1, 3 and 4. O11 (b) fails (upper mode 0.999). Monkey A's lower mode is 0.358. |
| edfig5-gaussian-mixture | reproduced | 24 or 25 of 25 sessions with free and equal variances. |
| fig4b-states-per-trial | partially_reproduced | At O4 (a), On is 2.29 (within), and Off is 3.02 or 4.28 (both outside 3.37 to 4.11). At O4 (b) with O2 (a), Off is 4.08 (within) and On is 1.42 (outside). No combination gives both. |
| fig4c-state-durations | not_reproduced | On 165.0 or 142.0 ms (needs ≥ 173.2). Off 102 to 126 ms (needs ≥ 131.5). Only the added "all SGD" variant reaches either range, and it is not a claims-file reading. |
| confidently-incorrect-rare | partially_reproduced | 0.048 and 0.063 per trial, outside 0.11 ± 0.011, but rarer than On and Off. |
| edfig2b-state-predicts-accuracy | blocked (data_missing) | No task or fixation offset, and the rasters end at 1,450 ms. |
| edfig2c-state-predicts-reaction-time | blocked (data_missing) | No reaction time, task or fixation offset. |
| edfig6a-off-states-carry-no-code | reproduced | At O2 (a), the judged reading, On to On is 0.678 (P = 4.3e-5) and no other pairing is above 0.5 significantly. Off to Off is significantly below chance (0.447, P = 0.0009). O2 (b) would be partial, since both cross pairings are above 0.5. |
| edfig6b-no-lfp-phase-relation | blocked (data_missing) | No LFP. |
| edfig6c-background-noise | blocked (data_missing) | No raw action potential band. |
| fig4d-tuning-by-state | reproduced | Interaction P is effectively 0. Peak to trough is 0.249 On and 0.031 Off, null subtracted. 2,346 of 8,225 units are left out. |
| fig4d-variance-explained | not_reproduced | The closest is reading (c), O2 (a): 8.75% and 1.17%, ratio 7.5. Off is outside 0.63 to 0.77 and the ratio is below 10.8. |
| fig4e-on-rates-above-baseline | not_reproduced | The baseline fits (5.30 and 5.65 Hz), but On is -1.30 s.d., above zero in 11 of 24 sessions, P = 0.2. No variant shown is positive on average. |
| fig4e-off-rates-at-baseline | reproduced | P = 0.726. This is weak evidence, because the same measure finds no On effect either. |
| fig4e-off-below-on | not_reproduced | Off minus On is +1.21 s.d., P = 0.11. All variants shown have P ≥ 0.11 and the wrong sign of the mean. Only monkey H goes the paper's way. |
| edfig7-tuning-each-monkey | reproduced | In A, H and J the interaction P is ≤ 3.6e-106 at base, and the On peak exceeds the Off peak. |
| ccg-prevalence | partially_reproduced | Under O5 (a), O6 (b), reading (b), the percentage is 1.19% and the total 11,937, both within tolerance. The matching pair count is not printed. This may be fully reproduced (problem 1). |
| ccg-distance | blocked (data_missing) | No unit depth. |
| fig5d-example-session | blocked (metadata_insufficient) | The session is not named, and the criterion says a matching value is not evidence. |
| fig5f-manhattan-delay | reproduced | Base mean z 4.10, 24 of 25 sessions, P = 2.1e-5. O6 (b) weakens it to P = 0.013, or 0.067 with O7 (b) and O5 (a). |
| fig5f-manhattan-on | reproduced | Base P = 0.076, the judged reading. Fragile: mean z is +8.77, and all O5 (b) variants have P < 0.007 (problem 2). |
| fig5f-manhattan-off | reproduced | Base mean z 8.74, P = 1.5e-5, and P < 1e-4 in every reading. See problem 3 on what it shows. |
| edfig7-manhattan-each-monkey | partially_reproduced | Whole delay and Off hold in all three monkeys. Monkey H is also significant during On (z 23.86, P = 0.023). |
| edfig9a-pair-firing-rates | partially_reproduced | All eight locations: P = 1.5e-10. Locations 1-4 (5.0e-6) and 5-8 (4.3e-7) also differ, under both numberings. |
| edfig9b-matched-delay-and-off | reproduced | Delay z 2.70, P = 3.4e-5. Off z 5.11, P = 1.5e-5. Given edfig9a, the "matched" sets are not rate-matched here. |
| edfig9b-matched-on | reproduced | Base P = 0.071, as fragile as fig5f-manhattan-on. O5 (b) gives P < 0.01. |
| fig6b-cross-temporal-generalization | reproduced | 91 of 91 test times under both readings and all five seeds. |
| edfig10a-dpca-variance | not_reproduced | (a) 53.8, 18.3, 21.3 with 20 components. (b) 2.5, 0.81, 0.92. Time does not exceed the interaction in any version, so the partial condition fails too. |
| edfig10bc-dpca-first-component | reproduced | Cue leads in 20 sessions (tolerance 18.9 to 23.1). In the other five, time leads and cue is second. |
| edfig10d-single-unit-anova | partially_reproduced | (a) 73.4, 39.4, 16.0%. Only cue is within tolerance, but the order holds. |
| fig6c-proportions-of-pairs | partially_reproduced | Jointly selective pairs are 1.53 to 1.65% under O8 (b), within tolerance. Connected pairs are at most 0.539%, against 1.4 ± 0.2. |
| fig6d-joint-selectivity-connectivity | not_reproduced | No reading is above 1 with P < 0.05. Some means are near 2.5 (2.41, P = 0.91), but the medians are mostly near or below 1. |
| unit-participation | not_reproduced | At most one of three values fits under any reading. The joint share is 0.9 to 3.1%, against 10.4. |

## B. Problems

1. **[affects a conclusion]** *Ensembles cell 9, ccg-prevalence.*
   - The printed "pairs" is the per-location mean (`ok.sum(0).mean()`). Reading (b) uses a different denominator, `ok.any(1).sum()`, which is never printed.
   - For O5 (a), O6 (b), the cell shows 38,813 pairs, outside 41,062 to 63,566.
   - The union of pairs over all O6 readings averages 47,773 per session (cell 7 output). I estimate about 45,000 pairs for reading (b), which is within tolerance.
   - If that is confirmed, all three values fit and the claim is reproduced under this reading.

2. **[affects a conclusion]** *Ensembles cells 1, 6 and 7: `N_DELAY`, `N_STATE`, `N_VARIANT`, `MAX_PAIRS`.*
   - The criteria ask for 50 shuffles (delay) and 25 (states). The notebook uses 12 for base readings and 4 for variants, and caps graphs at 25,000 pairs in 14 sessions.
   - The notebook states this. The reduced power favours the two claims of absence (fig5f-manhattan-on, edfig9b-matched-on), whose base P-values are 0.076 and 0.071.
   - A z from 4 shuffles is very unstable (means of 15 to 66), so the O7 (b) and O2 (b) rows are weak tests.

3. **[affects a conclusion]** *Ensembles cells 15 and 17, On and Off Manhattan distance.*
   - Shuffling trials also shuffles how much time each location spends in a state. Locations that differ only in occupancy can therefore give z > 0.
   - I ran `E.graphs` on independent Poisson units with no ensembles:

     | Occupancy across locations | Mean z | P |
     |---|---|---|
     | 0.2 to 0.6 | about 8.6 (12 of 12 above zero) | 0.0005 |
     | 0.3 to 0.5 | 3.5 | 0.023 |
     | 0.35 to 0.45 | 1.3 | 0.46 |
     | equal (0.4) | 0.8 | 0.20 |

   - The notebook's own output points the same way for Off: the correlation of time in state with number of CCGs is -0.58, negative in 24 of 25 sessions, and 84% of significant CCGs rest on fewer than 10 baseline coincidences.
   - This comes from the paper's method, so the outcome by criterion stands. It does not show cue-specific ensembles during Off states without an occupancy-matched control.

4. **[affects a conclusion]** *Decoding cell 13 and ensembles cell 7, missing readings.*
   - The header opens O11 for every claim that uses DECODER. O11 (b) was run for states on only five sessions, all above 100 units.
   - It was not run at all for SPLIT (fig4d, fig4e, edfig7 tuning), cross-state, cross-temporal or On/Off Manhattan claims. O1 (b) was not run for these either.
   - In the subset, O11 (b) cuts On states to 0.09 per trial, so it could change these outcomes.

5. **[affects a conclusion]** *Decoding cell 13, SPLIT.* One random halving and one seed are used, although other decoder claims use five. fig4d-variance-explained depends on a small Off value (1.17 against an upper bound of 0.77), and fig4e has large opposite effects by monkey (A -5.68, H +3.41). The spread over halvings is unknown.

6. **[affects a conclusion]** *Decoding cell 17.* fig1b is judged per task, but only a bound is available. Counting `target_break` as an error is the author's choice. It moves monkey H's bound at q = 0.45 from 0.765 to 0.704, across the 0.73 threshold.

7. **[does not affect a conclusion]** *Added "all SGD" variant (decoding cell 13, `is_converged`).* It is not a reading of O11 and is labelled as an addition. It should not be used to upgrade fig4c, fig4d-variance-explained (ratio 13.4) or any other claim, nor to overturn fig5f-manhattan-on (P = 0.038).

8. **[does not affect a conclusion]** *`decode`, `group=5`.* In sessions of 100 units or fewer, shuffled fits leave out five trials per location, while real fits leave out one. The stated error of 0.009 at `tol=1e-2` is not shown in any output.

9. **[does not affect a conclusion]** *`signrank`.* The docstring says MATLAB's approximation has a continuity correction. The paper's 1.2e-5 for 25 of 25 sessions matches the uncorrected formula (1.23e-5); the helper gives 1.31e-5. The effect on P is too small to move any outcome.

10. **[does not affect a conclusion]** *`monkey_of`.* The date blocks fit the 10, 8 and 7 sessions, and the dPCA exceptions support the mapping. However, the Fig 2a legend gives 480 units for a monkey A session. The only 480-unit file is 221019, assigned to H, and no A session exceeds 160. The notebook does not mention this conflict.

11. **[does not affect a conclusion]** *Dataset version.* Version 313111 (2024-08-27) is the one published before the paper's Reporting Summary cites the deposit; 475316 dates from 2026-11-23. All 25 session files have different digests in the two versions. The notebook says it did not read the older one, so a data change cannot be excluded as a cause of mismatches.

12. **[does not affect a conclusion]** *Decoding cell 6.* Session 240214 shows cue effects in 16.1% and 11.8% of units before the cue, against 5% expected. The notebook prints this without comment.

13. **[does not affect a conclusion]** *Ensembles cell 5.* The CCG check agrees on 118 of 120 pairs and the two misses are not explained. It covers unmasked rasters only. My synthetic test filled part of that gap: helper and direct translation agreed on all 6,624 pair-by-location cases, including On-like and Off-like masking, and screened and unscreened edge counts were nearly identical.

14. **[does not affect a conclusion]** *Decoding cell 47, `population`.* If one half has no On samples, the whole session becomes NaN, so On uses 24 sessions. The notebook prints the 24 but does not explain it.

**Claims file against the paper.** I found no misreading that changes a test. Three thresholds are the file's own and are labelled so: 0.73 in fig1b, and "more than half" and "at least two" in fig3.

**Other checks that passed**
- All 25 SHA-256 digests printed in the notebook match Dryad's file list.
- On pure noise, the decoder gave accuracy of about 0.50, and On states covered 0.2% of samples or fewer.
- The two ANOVA helpers gave false positive rates of 4 to 5%.
- The converged solver tracked scikit-learn (r = 0.98; my comparison sets differed by one training trial).
- I found no leakage of test trials into training. The z-score across all trials is the paper's method.

**Blocked claims, archive check.** The Dryad API lists 25 `.mat` files and a README for each version, and nothing else. The notebook's variable listing shows six variables: `cueAng`, `cueAngIdx`, `isCorr`, `spks`, `stopCondition` and `tc`. All nine blocks hold. For edfig2b-state-predicts-accuracy, a related check is possible: state at 1,400 ms against correct or incorrect, tasks pooled. It would not meet the criterion.

## C. What I could not check

1. **Pair count for ccg-prevalence reading (b).** Print `ok.any(1).sum()` per session, averaged, for each O6 reading.
2. **On and Off Manhattan at the paper's settings.** Print z with 25 shuffles and all pairs, at least for the base reading.
3. **Occupancy artefact in the real data.** Print time in state per location and session, and z after matching occupancy across the two locations compared.
4. **Stability of SPLIT claims.** Print fig4d and fig4e values for five random halvings, and under O1 (b) and O11 (b).
5. **Why fig4e fails.** The "All" rate is computed in `population` but never printed. Per-session On, Off and All values with the baseline s.d. would show whether a few small-s.d. sessions drive the result.
6. **The two CCG mismatches.** Print the pair, location, both codes and the peak in s.d. units.
7. **README content.** I did not download it, so the README statements quoted in the notebook (sessions per monkey, cue codes) are unverified.
8. **The paper's code.** The repository is not among my materials, so I checked the CCG and state helpers against the Methods and the claims file only.

## End of run

26 turns, 9 minutes, $2.32 at API prices, result: success.
