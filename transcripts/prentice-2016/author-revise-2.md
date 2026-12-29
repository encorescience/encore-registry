# prentice-2016 · author-revise-2 · run 52337701349

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git status --short | head; ls -la entries/prentice-2016 entries/prentice-2016/* transcripts/prentice-2016 questions paper | head -90; cat transcripts/prentice-2016/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/deeb6101-4e42-4740-b2fc-d5a8c7a001d3/tool-results/by19nvl55.txt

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
Mon Dec 28 17:07:07 UTC 2026
 M tools/build_site.py
 M tools/site_assets/app.css
 M tools/site_assets/list.js
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
-rw-r--r-- 1 runner runner 57573 Dec 28 16:49 entries/prentice-2016/1_movie_modes.ipynb
-rw-r--r-- 1 runner runner 32044 Dec 28 16:49 entries/prentice-2016/2_movie_performance.ipynb
-rw-r--r-- 1 runner runner 15697 Dec 28 16:49 entries/prentice-2016/3_number_of_modes.ipynb
-rw-r--r-- 1 runner runner  8772 Dec 28 16:49 entries/prentice-2016/4_modes_against_cells.ipynb
-rw-r--r-- 1 runner runner 29129 Dec 28 16:49 entries/prentice-2016/5_receptive_fields.ipynb
-rw-r--r-- 1 runner runner 26682 Dec 28 16:49 entries/prentice-2016/6_repeats.ipynb
-rw-r--r-- 1 runner runner  8898 Dec 28 16:49 entries/prentice-2016/7_movie_and_whole_checkerboard.ipynb
-rw-r--r-- 1 runner runner  9167 Dec 28 16:49 entries/prentice-2016/README.md
-rw-r--r-- 1 runner runner  1334 Dec 28 16:49 entries/prentice-2016/entry.yaml
[... 189 more lines not kept]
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
cat entries/prentice-2016/entry.yaml entries/prentice-2016/README.md; ls records attempts 2>/dev/null | grep -i prentice; grep -rl prentice-2016 --include=*.yaml --include=*.yml . | head; cat questions/prentice-2016.yaml questions/README.md; nproc; free -g | head -2; ls
```

```
schema_version: 1
name: prentice-2016
type: reproduction
title: Prentice et al. (2016), collective modes of the retinal population code
description: Fits the paper's tree hidden Markov model to the deposited retinal recordings and tests its
  claims on collective modes, their number, their receptive fields and their reliability over stimulus
  repeats.
license: Apache-2.0
python: "3.13"
notebooks:
- path: 1_movie_modes.ipynb
  title: Collective modes of the non-repeated movie
  runtime_minutes: 4
- path: 2_movie_performance.ipynb
  title: How well the model predicts held-out movie data
  runtime_minutes: 15
- path: 3_number_of_modes.ipynb
  title: The best number of modes for the checkerboard
  runtime_minutes: 25
- path: 4_modes_against_cells.ipynb
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/prentice-2016-01.yaml; sed -n 1,420p attempts/prentice-2016-01.yaml
```

**Agent calls Bash**

```bash
sed -n 421,1000p attempts/prentice-2016-01.yaml
```

```
1337 11988 76605 attempts/prentice-2016-01.yaml
schema_version: 3
id: prentice-2016-01
datasets:
- archive: dryad
  id: 1f1rc
  version: '1813'
  doi: 10.5061/dryad.1f1rc
  relation: primary
paper: doi:10.1371/journal.pcbi.1005148
date: 2026-12-28
entry: prentice-2016
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 401 more lines not kept]
```

```
<persisted-output>
Output too large (32.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/deeb6101-4e42-4740-b2fc-d5a8c7a001d3/tool-results/byqnxa57y.txt

Preview (first 2KB):
  - 1.21
  notes: The predicted distribution is within a factor of 2 of the measured one at 22 of the 24 counts
    seen 10 times or more, and fails at k = 22 and 23, where the ratio of model to measured falls to 0.36.
    The criterion asks for every count and has no rule for a partial outcome, and the tail is what the
    legend points to. Above the last count seen 10 times the model has 1.2e-4 and the data 4.4e-4. All
    five seeds (lowest ratio 0.26 to 0.47), the split by single bins and the fit of 75 iterations fail
    somewhere at k of 19 or more. The bulk is predicted well and the tail is underestimated, though far
    less than for shuffled cells.
  deviations:
  - Halves are made of random 10 s blocks; random single bins are shown as a variant. The paper does not
    say how bins are assigned.
  - The number of Baum-Welch iterations is not in the paper (Supplement 2.a.2 says only a fixed total
    number). 150 is used, the count stored with the authors' deposited fit of this recording; fits of
    75 iterations are shown beside it.
- claim: fig7e-low-count-words-underestimated
  outcome: reproduced
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1000,2200p attempts/prentice-2016-01.yaml; ls -R executed | head -60
```

```
40. Problem 6: the notebook gives no result at half the iterations, which the claims file requires.'
    response: No change of outcome. The grid now reaches 160 modes, and the best number at half the iterations
      is printed. The claim moved to 7_movie_and_whole_checkerboard.ipynb, to keep every notebook under
      an hour.
  - claim: fig3a-one-dominant-mode
    agrees: true
    outcome: reproduced
    reason: The largest mode is the silent one. Its weight is 2.3 times the second, and the largest other
      ratio is 1.3. It would be only partial for start 3 (1.40 against 1.44) and the deposited model (1.14)
      (NB1 [25]).
    response: No change.
  - claim: fig3b-active-modes-less-dense
    agrees: true
    outcome: reproduced
    reason: rho is 0.71 (MDS plane) and 0.82 (full space), p < 1e-11. MDS stress is high, at 0.27 (NB1
      [27]).
    response: No change.
  - claim: fig3c-entropy-increases-with-count
    agrees: true
    outcome: reproduced
[... 330 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 416,700p attempts/prentice-2016-01.yaml
```

```
outcome: not_reproduced
  notebook: 2_movie_performance.ipynb
  output: claim:fig7f-spike-count-distribution
  measured:
  - 0.36
  - 1.21
  notes: The predicted distribution is within a factor of 2 of the measured one at 22 of the 24 counts
    seen 10 times or more, and fails at k = 22 and 23, where the ratio of model to measured falls to 0.36.
    The criterion asks for every count and has no rule for a partial outcome, and the tail is what the
    legend points to. Above the last count seen 10 times the model has 1.2e-4 and the data 4.4e-4. All
    five seeds (lowest ratio 0.26 to 0.47), the split by single bins and the fit of 75 iterations fail
    somewhere at k of 19 or more. The bulk is predicted well and the tail is underestimated, though far
    less than for shuffled cells.
  deviations:
  - Halves are made of random 10 s blocks; random single bins are shown as a variant. The paper does not
    say how bins are assigned.
  - The number of Baum-Welch iterations is not in the paper (Supplement 2.a.2 says only a fixed total
    number). 150 is used, the count stored with the authors' deposited fit of this recording; fits of
    75 iterations are shown beside it.
- claim: fig7e-low-count-words-underestimated
[... 265 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 700,1012p attempts/prentice-2016-01.yaml
```

```
assumed from the supplement, which takes the variances "estimated via our fitting procedure" (3.b,
    Eq. 39) and each point of the smoothed field as "independently distributed" (3.a.1, Eq. 35). It is
    too small, as smoothed and interpolated points are not independent. A bootstrap over the mode's visits,
    not the paper's method, is shown as a second reading.
  assumed: true
- claim: fig10c-dipole-modes
  outcome: not_reproduced
  notebook: 5_receptive_fields.ipynb
  output: claim:fig10c-dipole-modes
  measured:
  - 1
  - 2
  notes: Of two dipole modes, one has an active ON and an active OFF cell with little overlap (0.11 of
    the smaller area) and the other has no active cell of either type. One of two is not most. Start 1
    has one dipole mode and it passes. With the full smoothing kernel both dipole modes pass, so the outcome
    rests on the kernel assumed. The measured values are the modes that pass and the dipole modes.
  deviations:
  - Fits run for 100 Baum-Welch iterations, the count stored with the authors' deposited fits of this
    recording, as the paper gives none.
  - The receptive field claims share one fit with M = 50 on the non-repeated data, started from the seed
[... 293 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/prentice-2016/result.json | head -60; cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); want=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(len(nb['cells']))
for i in want:
    c=nb['cells'][i]; print(f"=== [{i}] {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--- out'); print(''.join(t))
E
cd executed/prentice-2016; python3 $TMPDIR/dump.py 1_movie_modes.ipynb 0,3,4,5,6,34,35,36,37,40,41,42,43
```

```
{
 "entry": "prentice-2016",
 "python": "3.13",
 "results": [
  {
   "notebook": "1_movie_modes.ipynb",
   "ok": true,
   "seconds": 169,
   "error": null
  },
  {
   "notebook": "2_movie_performance.ipynb",
   "ok": true,
   "seconds": 503,
   "error": null
  },
  {
   "notebook": "3_number_of_modes.ipynb",
   "ok": true,
   "seconds": 1573,
[... 220 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/prentice-2016; python3 $TMPDIR/dump.py 2_movie_performance.ipynb
```

```
<persisted-output>
Output too large (38.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/deeb6101-4e42-4740-b2fc-d5a8c7a001d3/tool-results/b55f97dmu.txt

Preview (first 2KB):
=== [0] markdown 
# How well the model predicts held-out movie data (Prentice et al. 2016)

Reproduces claims of Prentice JS, Marre O, Ioffe ML, Loback AR, Tkačik G, Berry MJ II (2016), *Error-Robust Modes of the Retinal Population Code*, PLoS Computational Biology 12(11), e1005148, [doi:10.1371/journal.pcbi.1005148](https://doi.org/10.1371/journal.pcbi.1005148), on the authors' data in Dryad, [DRYAD:1f1rc](https://doi.org/10.5061/dryad.1f1rc), version 1813 (one zip file, MD5 `f34c92b51f2abcc3ff965500176ff9fc`).

The paper cites no version, and 1813 is the only one published, so it is pinned. Dryad needs a token to download, so the registry stages the file, and the helper `treehmm.py` reads it in place. The claims file `claims/prentice-2016.yaml` was written from the text of the article and its supplement. The helper's docstrings say where each parameter comes from.

| Claim | Statement | Here |
|---|---|---|
| `fig6a-hmm-beats-k-pairwise` | The HMM has a higher held-out log-likelihood than the K-pairwise maximum entropy model. | tested |
| `fig6b-hmm-matches-reliable-interactions` | The HMM is as good as the reliable interactions model (count threshold 2) in reproducing the probabilities of words that occur at least twice. | tested |
| `fig7bc-moments-reproduced` | The model reproduces held-out low-order statistics; the coefficient of determination between predicted and measured values is 0.95 for pairwise correlations and 0.80 for triplet correlations. | tested |
| `fig7-tree-improves-moments` | The tree correlations in the emission distributions improve the predicted correlations over a model with independent emissions, which gives r2 of 0.92 for pairs and 0.74 for triplets. | tested |
| `fig7d-word-probabilities` | The model accurat
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/prentice-2016; python3 $TMPDIR/dump.py 3_number_of_modes.ipynb; python3 $TMPDIR/dump.py 4_modes_against_cells.ipynb
```

```
<persisted-output>
Output too large (31.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/deeb6101-4e42-4740-b2fc-d5a8c7a001d3/tool-results/bgbgb4o7b.txt

Preview (first 2KB):
=== [0] markdown 
# The best number of modes for the checkerboard (Prentice et al. 2016)

Reproduces claims of Prentice JS, Marre O, Ioffe ML, Loback AR, Tkačik G, Berry MJ II (2016), *Error-Robust Modes of the Retinal Population Code*, PLoS Computational Biology 12(11), e1005148, [doi:10.1371/journal.pcbi.1005148](https://doi.org/10.1371/journal.pcbi.1005148), on the authors' data in Dryad, [DRYAD:1f1rc](https://doi.org/10.5061/dryad.1f1rc), version 1813 (one zip file, MD5 `f34c92b51f2abcc3ff965500176ff9fc`).

The paper cites no version, and 1813 is the only one published, so it is pinned. Dryad needs a token to download, so the registry stages the file, and the helper `treehmm.py` reads it in place. The claims file `claims/prentice-2016.yaml` was written from the text of the article and its supplement. The helper's docstrings say where each parameter comes from.

| Claim | Statement | Here |
|---|---|---|
| `fig9-checkerboard-50-modes` | The response to the white noise checkerboard (155 cells) is best described by 50 modes. | tested |
| `fig9-ln-model-6-modes` | Data simulated from linear-nonlinear models of the same cells, driven by the same checkerboard, are best described by only 6 modes, far fewer than the real data. | tested |
| `fig9-shuffled-1-mode` | When each cell's spike train is shuffled to remove all correlations, one mode fits best. | tested |

The other claims are in the entry's other notebooks.
=== [1] code []
import treehmm as th                 # first, as it limits the linear algebra to one thread
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/prentice-2016; python3 $TMPDIR/dump.py 5_receptive_fields.ipynb
```

```
<persisted-output>
Output too large (42.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/deeb6101-4e42-4740-b2fc-d5a8c7a001d3/tool-results/b9kc1jqm7.txt

Preview (first 2KB):
=== [0] markdown 
# Receptive fields of the checkerboard modes (Prentice et al. 2016)

Reproduces claims of Prentice JS, Marre O, Ioffe ML, Loback AR, Tkačik G, Berry MJ II (2016), *Error-Robust Modes of the Retinal Population Code*, PLoS Computational Biology 12(11), e1005148, [doi:10.1371/journal.pcbi.1005148](https://doi.org/10.1371/journal.pcbi.1005148), on the authors' data in Dryad, [DRYAD:1f1rc](https://doi.org/10.5061/dryad.1f1rc), version 1813 (one zip file, MD5 `f34c92b51f2abcc3ff965500176ff9fc`).

The paper cites no version, and 1813 is the only one published, so it is pinned. Dryad needs a token to download, so the registry stages the file, and the helper `treehmm.py` reads it in place. The claims file `claims/prentice-2016.yaml` was written from the text of the article and its supplement. The helper's docstrings say where each parameter comes from.

| Claim | Statement | Here |
|---|---|---|
| `cell-types-off-on` | The checkerboard recording has 122 OFF cells and 33 ON cells. | tested |
| `fig10-mode-types` | Of the 50 checkerboard modes, 24 have intersection-type, 8 union-type, 3 oriented dipole and 14 independent receptive fields, and 1 is too noisy to classify. | tested |
| `fig10-union-intersection-size` | Union modes have receptive fields 16% larger, and intersection modes 19% smaller, than the average of their contributing cells (medians), both significant. | tested |
| `fig10-radii` | The median receptive field radius is 165 um for union modes, 121 um for intersection modes, 138 um for independent modes and 143 um for cells. | tested |
| `figs4-independent-modes-match-cells` | Independent modes have receptive field sizes that do not differ from those expected from their constituent cells. | blocked |
| `fig10-mode-po
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "max_entropy_bits" -A12 entries/prentice-2016/treehmm.py; cat entries/prentice-2016/rf.py; python3 -c "
import yaml
c=yaml.safe_load(open('claims/prentice-2016.yaml'))
for x in c['claims']:
    if x['id'] in ('fig4a-dwell-times','fig9-checkerboard-50-modes','fig3c-capacity-grows-faster','rare-words-share','fig10-radii','mode-temporal-profiles-slower','fig10-mode-types','figs4-independent-modes-match-cells','fig6b-hmm-matches-reliable-interactions'): print(yaml.dump(x,sort_keys=False))
"
```

```
651:def max_entropy_bits(N, k):
652-    return (gammaln(N + 1) - gammaln(N - k + 1) - gammaln(k + 1)) / np.log(2)
653-
654-
655-def unique_words(X):
656-    """(unique words as cells x words, counts, word index of each bin)."""
657-    b = np.packbits(X, axis=0).T
658-    v = np.ascontiguousarray(b).view(np.dtype((np.void, b.shape[1]))).ravel()
659-    _, first, inv, n = np.unique(v, return_index=True, return_inverse=True, return_counts=True)
660-    return X[:, first], n, inv.ravel()
661-
662-
663-# --- running fits side by side, folds -------------------------------------------------------------------------------
"""Receptive fields of cells and modes from the checkerboard, after Supplement 3 of Prentice et al. (2016).

From the paper: the spatial part by singular value decomposition over time, smoothing with a Gaussian of 1 check standard
deviation, interpolation by 4, the 29 x 29 interpolated window on the extremal point (Supplement 3); the unconstrained
difference of Gaussians and the noise and dipole rules, 4.5 and -0.4 (3.a, Eqs. 34 to 36); the single Gaussian with
Sigma = L L^T, the radius sqrt(5.991 lambda_1) and its error from L11 and L21 (3.b, Eqs. 38 to 40); the classes at one and
two standard deviations of that error (3.c, Eqs. 41 to 43). 100 random starts for each fit (3.a, 3.b).
[... 427 more lines not kept]
```

**Agent**

I've read the report, the protocol and the record. The points are mostly wording fixes plus a few missing outputs. Next I'm reading the notebook cells they refer to.

**Agent calls Bash**

```bash
cd executed/prentice-2016; python3 $TMPDIR/dump.py 2_movie_performance.ipynb 1,2,3,4,5,6,7,8,9,10,11,12
```

```
=== [1] code []
import treehmm as th                 # first, as it limits the linear algebra to one thread
%matplotlib inline
import numpy as np
import matplotlib.pyplot as plt
from treehmm import *

rec = load_recording("unique_natural_movie")
X = th.DATA["movie"] = rec.X
N, T = X.shape
WHOLE = unique_words(X)
=== [2] markdown 
## Data check
=== [3] code ['sanity']
print(f"recording (1): {N} cells x {T} bins of 20 ms ({T * .02 / 60:.0f} min); mean count {X.sum(0).mean():.2f}, silent bins {(X.sum(0) == 0).mean():.3f}; unique words {len(WHOLE[1])}")
print("rate per cell and bin:", np.percentile(X.mean(1), [0, 25, 50, 75, 100]).round(4), "; cells that never fire:", int((X.sum(1) == 0).sum()))
--- out
recording (1): 152 cells x 90000 bins of 20 ms (30 min); mean count 3.12, silent bins 0.175; unique words 44144
rate per cell and bin: [0.0005 0.0092 0.0187 0.0276 0.0947] ; cells that never fire: 0

[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/prentice-2016; python3 $TMPDIR/dump.py 2_movie_performance.ipynb 13,14,22,23,24,25,26,27,28 | cut -c1-900; python3 $TMPDIR/dump.py 1_movie_modes.ipynb 1,2,64,65,66,67,68,69,70 2>/dev/null| cut -c1-1500
```

```
=== [13] markdown 
## Figure 7: statistics of the held-out half

One 50% split per seed, of 10 s blocks (A), and for the first seed also of single bins (B). The tree model and the model without edges are fitted to the same half with 70 modes. For the independent model's own optimum, a 2-fold cross-validation over the number of modes comes first. Pairwise moments of the models are exact (Supplement Eq. 31); triplets and P(k) come from 2 million words sampled from the model.
=== [14] code []
S7 = seed_of("fig7bc-moments-reproduced")
cv = run_jobs(cv_jobs("movie", T, [50, 70, 100, 150], 2, "blocks", S7, 150, tree=False))
Ms, L = cv_table(cv, "mix")
Lh = cv_table(cv, "hmm")[1]
M_ind = int(Ms[L.mean(0).argmax()])
print("independent emissions, test log-likelihood by number of modes: stationary mixture", dict(zip(Ms.tolist(), L.mean(0).round(3).tolist())), "; full HMM", dict(zip(Ms.tolist(), Lh.mean(0).round(3).tolist())), "; optimum used:", M_ind)

def moments_job(job):
    f = fold_ids(T, 2, np.random.default_rng(job["seed"]), job["how"])
    A, B = X[:, f == 0], X[:, f == 1]
    m = fit(A, job["M"], job["seed"] + 1, job.get("iters", 150), segments(f == 0) if job["how"] == "blocks" else None, tree=job["tree"])
    rng = np.random.default_rng(job["seed"] + 2)
    tri, Pk = 0, 0
    for _ in range(4):
        Y = m.sample(500000, rng)
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/prentice-2016; python3 $TMPDIR/dump.py 3_number_of_modes.ipynb 2,3,4,5,6,7,8,9,10
```

```
=== [2] markdown 
## Data check
=== [3] code ['sanity']
print(f"recording (4), checkerboard: {check.X.shape[0]} cells x {check.X.shape[1]} bins, {check.nonrep.sum()} of them outside the {len(check.begin)} repeats, in {segments(check.nonrep).sum()} stretches")
print(f"stimulus: {board.S.shape[0]} frames of 40 x 40 checks, values {np.unique(board.S)}, mean {board.S.mean():.4f}; non-repeated bins with {LAGS} frames before them: {len(board.bins)}")
sta = board.triggered(check.X[:, board.bins].T)
dep = np.moveaxis(load_mat("white_noise_checkerboard/aux_data/stas.mat")["all_stas"].astype(float), (3, 2), (0, 1))[:, ::-1]
dep = dep / dep.mean((1, 2, 3), keepdims=True) - 1
r = [[np.corrcoef(sta[i, 1:].ravel(), np.roll(dep[i], s, 0)[1:].ravel())[0, 1] for s in (-3, 0, 1, 4)] for i in range(len(sta))]
many = check.X[:, board.bins].sum(1) > 1000
print("clock of spikes and stimulus: correlation of the spike-triggered averages computed here with those deposited, median over the", many.sum(), "cells with 1000 spikes or more, at shifts of -3, 0, 1 and 4 frames:", np.median(np.array(r)[many], 0).round(3))
--- out
recording (4), checkerboard: 155 cells x 208665 bins, 104949 of them outside the 69 repeats, in 70 stretches

--- out
stimulus: 123909 frames of 40 x 40 checks, values [0 1], mean 0.5000; non-repeated bins with 30 frames before them: 101793

--- out
clock of spikes and stimulus: correlation of the spike-triggered averages computed here with those deposited, median over the 76 cells with 1000 spikes or more, at shifts of -3, 0, 1 and 4 frames: [0.085 0.511 0.628 0.09 ]

[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/prentice-2016; python3 $TMPDIR/dump.py 3_number_of_modes.ipynb 11,12,13;python3 $TMPDIR/dump.py 4_modes_against_cells.ipynb
```

```
=== [11] code ['claim:fig9-shuffled-1-mode']
SS = seed_of("fig9-shuffled-1-mode")
def shuffle(X, seed):
    g = np.random.default_rng(seed)
    return np.array([g.permutation(x) for x in X])
for s in range(5):
    th.DATA[f"sh{s}"] = shuffle(th.DATA["nonrep"], SS + 1000 * s + 2)
th.DATA["shw"] = shuffle(check.X, SS + 2)
jobs = [j | dict(name="non-repeated") for j in cv_jobs("sh0", Tn, [1, 2, 3, 5, 10], 10, "blocks", SS, 100, st)]
jobs += [j | dict(name="whole") for j in cv_jobs("shw", check.X.shape[1], [1, 2, 3], 10, "blocks", SS, 100)]
jobs += [j | dict(name="single bins, 2 folds") for j in cv_jobs("sh0", Tn, [1, 2, 5], 10, "bins", SS, 100, folds=[0, 1])]
for s in range(1, 5):
    jobs += [j | dict(name=f"seed +{1000 * s}") for j in cv_jobs(f"sh{s}", Tn, [1, 2, 5], 10, "blocks", SS + 1000 * s, 100, st, folds=[0, 1])]
res = run_jobs(jobs)
shuf = {n: report([r for r in res if r["name"] == n], n, n in ("whole", "non-repeated")) for n in dict.fromkeys(j["name"] for j in jobs)}
fig, ax = plt.subplots(1, 2, figsize=(9, 3), sharey=True)
for a, key, t in zip(ax, ("hmm", "mix"), ("full HMM", "stationary mixture")):
    for c, col, l in ((real, "#335c81", "data"), (ln, "#4a8f5c", "LN"), (shuf["non-repeated"], "#c0692b", "shuffled")):
        a.errorbar(*c[key], color=col, marker=".", label=l)
    a.set(xlabel="modes", title=t, ylim=(-.5, .05)); a.legend(frameon=False)
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/prentice-2016; python3 $TMPDIR/dump.py 5_receptive_fields.ipynb 1,2,3,4,5,6,7,8,9,10,11
```

```
=== [1] code []
import treehmm as th                 # first, as it limits the linear algebra to one thread
%matplotlib inline
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import mannwhitneyu, wilcoxon
import rf
from treehmm import *

rec = load_recording("white_noise_checkerboard")
cb = Checkerboard(rec)
Y = rec.X[:, cb.bins].T
sta = cb.triggered(Y)
N = len(sta)
=== [2] markdown 
## Data check
=== [3] code ['sanity']
print(f"checkerboard: {N} cells, {rec.X.shape[1]} bins, {rec.nonrep.sum()} outside the {len(rec.begin)} repeats of {np.median(rec.end - rec.begin) / 1e4:.1f} s; {len(cb.bins)} of them have {LAGS} frames before them; frames {cb.S.shape[0]}")
n = Y.sum(0)
print(f"active bins per cell in the averages: {n.min()} to {n.max()}, median {np.median(n):.0f}; cells with fewer than 100: {(n < 100).sum()}")
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/prentice-2016; python3 $TMPDIR/dump.py 5_receptive_fields.ipynb 12,13,14,15,16,17,18,19,20,21
```

```
=== [12] code ['claim:fig10-mode-types']
def classify(nm, kern, theta=2, sd="radius_sd", ratio="ratio"):
    r, s = get((nm, kern), "radius"), np.array(B[nm, kern]) if sd == "bootstrap" else get((nm, kern), sd)
    m = models[nm].m
    null = m @ get(("cells", kern), "radius") / m.sum(1)
    noise = get((nm, kern), "snr") < 4.5
    dip = ~noise & (get((nm, kern), ratio) < -0.4)
    mono = ~noise & ~dip
    inter, union = mono & (null - r > theta * s), mono & (r - null > theta * s)
    return dict(noise=noise, dipole=dip, intersection=inter, union=union, independent=mono & ~inter & ~union, mono=mono, r=r, null=null, sd=s)
kinds = ("intersection", "union", "dipole", "independent", "noise")
print("paper                               intersection 24, union 8, dipole 3, independent 14, noise 1; at one standard deviation 33, 11, 3, 2, 1")
C = {}
errors = ("formula", "bootstrap")
for err in errors:
    print(f"error of the radius by {err}:")
    for nm, kern in runs:
        for th_ in (2, 1):
            c = C[nm, kern, th_, err] = classify(nm, kern, th_, "radius_sd" if err == "formula" else err)
            print(f"  {nm:8s} kernel {kern:4s} {th_} sd:  " + ", ".join(f"{k} {c[k].sum()}" for k in kinds))
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/prentice-2016; python3 $TMPDIR/dump.py 5_receptive_fields.ipynb | awk '/^=== \[22\]/{p=1} p'; python3 $TMPDIR/dump.py 7_movie_and_whole_checkerboard.ipynb | tail -120
```

```
=== [22] markdown 
## fig10c-dipole-modes

> In the dipole modes, ON and OFF cells both have a high firing probability, and the two groups' receptive fields form separate spatial regions with little overlap.

A cell is active in a mode at 3 times its average over modes. (a) the area shared by the union of the active ON cells' one-standard-deviation ellipses and that of the OFF cells, over the smaller of the two; (b) the distance between the mean centres of the groups against the mean distance of cells to their own group's centre.
=== [23] code ['claim:fig10c-dipole-modes']
E = {k: rf.ellipse_masks(R["cells", k]) for k in ("3x3", "full")}
for nm, kern in runs:
    c = C[nm, kern, 2, "formula"]; m = models[nm].m; ctr = get(("cells", kern), "mean")
    if not c["dipole"].any():
        print(f"{nm:8s} {kern:4s} no dipole mode")
    for i in np.flatnonzero(c["dipole"]):
        act = m[i] / m.mean(0) >= 3
        on, off = act & (ext > 0), act & (ext < 0)
        line = f"{nm:8s} {kern:4s} mode {i:2d} (ratio {get((nm, kern), 'ratio')[i]:.2f}): active ON {on.sum()}, OFF {off.sum()}, highest firing probability ON {m[i][ext > 0].max():.2f}, OFF {m[i][ext < 0].max():.2f}"
        if on.any() and off.any():
            A, B = E[kern][on].any(0), E[kern][off].any(0)
            ca, cb_ = ctr[on].mean(0), ctr[off].mean(0)
            own = np.r_[np.linalg.norm(ctr[on] - ca, axis=1), np.linalg.norm(ctr[off] - cb_, axis=1)].mean()
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; pdftotext -layout paper/*s001.pdf $TMPDIR/s.txt; grep -n -i "independently\|(35)\|(39)\|variances for\|noise variance" $TMPDIR/s.txt; grep -n "3.a.1\|Noise modes" $TMPDIR/s.txt; grep -n "Problem\|problem\|^| 2\|^| 8\|^2\.\|^8\.\|disclos\|small-pop\|enumerat" transcripts/prentice-2016/verifier-1-report.md | cut -c1-700; grep -n "assumed\|findings\|agrees\|proposed\|README" tools/entry.py | head -60; ls schemas; grep -n '"assumed"\|"findings"' -A12 schemas/attempt*.json | head -90; grep -rln "round: 2\|findings:$" attempts | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  tail -c 1500 attempts/prentice-2016-01.yaml; for f in $(ls attempts/*.yaml | tail -200); do python3 - $f <<'E'
import sys,yaml
d=yaml.safe_load(open(sys.argv[1]))
v=d.get('verifications') or []
if len(v)>=2 and v[1].get('findings') and d['provenance'].get('agent',{}).get('protocol')=='pilot-20':
    print(sys.argv[1]); print(yaml.dump({k:(x if k!='results' else x[:2]) for k,x in v[1].items()},sort_keys=False)[:2500])
E
done | head -90; grep -n "def report" -A25 entries/prentice-2016/treehmm.py
```

```
on: 'Partition 0.175, chance 0.148, p = 3e-34 (NB6 [19]). Problem 9: the partition''s mode probabilities
      correlate only 0.32 with the true weights (largest difference 0.066), where the paper says they
      are "extremely close". The notebook prints this without comment.'
    response: No change of outcome. The notebook now shows and explains the mismatch (the silent word
      is more probable than any mode), and a question to the authors was added to the findings.
  - claim: mode-entropy-rate
    agrees: true
    outcome: reproduced
    reason: (a) 1.94 and (c) 1.92 bits/s per neuron. The true entropy rate (b) is 0.67 (NB1 [55]).
    response: No change.
  - claim: figs2-modes-against-cells
    agrees: true
    outcome: not_reproduced
    reason: 'The slope is −0.317 (full HMM) or −0.100 (mixture) (NB4 [5]). Problem 5: the run is reduced
      to 5 sizes, 2 repetitions and 100 iterations; the grid stops at 75, the optimum for 30 cells; the
      other recordings with at least 150 cells were not run. Problem 6: the notebook gives no result at
      half the iterations, which the claims file requires.'
    response: No change of outcome. The sets of 30 and 60 cells now run to 130 modes, where the best for
      30 cells is 100, inside the grid. The slopes are -0.48 and -0.18. Results at 50 iterations and a
      reduced run of the two other recordings were added, with no slope above 0. Thirteen sizes, ten repetitions
[... 159 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 366,402p schemas/attempt.schema.json; sed -n 440,508p schemas/attempt.schema.json; sed -n 405,470p tools/entry.py; grep -n "README" -r tools/entry.py | head; python3 -c "
import importlib
for m in ('pypdf','fitz','pdfminer','PyPDF2','pdfplumber'):
    try: importlib.import_module(m); print(m)
    except Exception as e: pass"; which mutool qpdf gs uv; python3 -c "import numpy,nbformat,yaml;print('ok')"; env | grep -i -n "dryad\|stag" ; grep -n "ARCHIVE" entries/prentice-2016/treehmm.py | head
```

```
"notes"
              ]
            }
          },
          {
            "if": {
              "properties": {
                "assumed": {
                  "const": true
                }
              },
              "required": [
                "assumed"
              ]
            },
            "then": {
              "required": [
                "deviations"
              ],
              "properties": {
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 60,110p transcripts/prentice-2016/verifier-1-report.md; cat > $TMPDIR/srcs.sh <<'E'
E
for k in 1 2 3 4 5 6 7; do f=$(ls entries/prentice-2016/${k}_*.ipynb); python3 - $f <<'E'
import json,sys
nb=json.load(open(sys.argv[1]));raw=open(sys.argv[1]).read()
print(sys.argv[1],nb['nbformat_minor'],repr(raw[:40]),raw.endswith('\n'), type(nb['cells'][0]['source']), nb['cells'][0].keys(), json.dumps(nb,indent=1,ensure_ascii=False)+'\n'==raw)
E
done; python3 $TMPDIR/dump.py executed/prentice-2016/1_movie_modes.ipynb 74,75,76,77,78 2>/dev/null; grep -n "Eq. 35\|every bin\|copy" -r entries/prentice-2016 | cut -c1-200
```

```
- The data are present, so the block comes from statistical power, not missing data.
- A partial test is possible: at 8 to 10 sd there are 8 to 15 independent modes, but NB5 prints no signed-rank test for them.

## B. Problems

1. **[affects a conclusion]** `rf.characterize`, radius error. The variance MSE·(JᵀJ)⁻¹ treats smoothed, 4x-interpolated pixels as independent.
   - In my synthetic test the true scatter of the radius was 7.3 µm, where the function reported 0.6 µm.
   - The 2 sd class boundary is therefore too narrow, which inflates intersection and empties independent.
   - NB5 [9] shows that at 10 sd the counts are 26 / 7 / 2 / 15 / 0, all within tolerance.
   - The supplement says only "estimated via our fitting procedure". The assumption is stated, but its bias is not. It bears on fig10-mode-types, figs4, and the size and radii claims.
2. **[affects a conclusion]** NB3 [7]. The first-listed whole-recording reading was run on one of ten folds, and its best M is the top of the grid (130), so the optimum is not located. The notebook does disclose that repeats leak between training and test folds.
3. **[affects a conclusion]** NB3 [9]. The grid has no point between 20 and 30, and 20 and 30 differ by only 0.0004 under the full HMM. The "less than half of 60" test turns on this.
4. **[does not affect a conclusion]** NB3 [5]. The criterion requires a grid reaching above 152; it stops at 100. The curves fall steadily past 40.
5. **[does not affect a conclusion]** NB4 [5]. The run is reduced:
   - It uses 5 sizes and 2 repetitions, not 13 and 10, and 100 iterations where the movie file states 150.
   - The grid stops at 75, which is the optimum for 30 cells. Extending it could only make the full-HMM slope more negative.
   - The other recordings with at least 150 cells, which the criterion also names, were not run.
6. **[does not affect a conclusion, as far as shown]** NB2, NB3, NB4 and NB5 give no result at half the iterations, which the claims file requires. NB1
[... 92 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1005148.supp-pcbi.1005148.s001.pdf",
 "pages": "14-20"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls -la /tmp/dryad/1f1rc/1813; uv run --no-project --with pypdf python -c "
import pypdf,glob,re
r=pypdf.PdfReader(glob.glob('paper/*s001.pdf')[0]); t='\n'.join(p.extract_text() for p in r.pages)
for k in ('independently','fitting procedure'):
    for m in re.finditer(k,t): print('-----',k); print(t[max(0,m.start()-900):m.start()+600])
" 2>&1 | tail -90
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "add_parser\|add_argument\|uv\b.*run\|\"uv\"\|nbclient\|nbconvert" tools/entry.py | head -40
cat > $TMPDIR/code_edits.py <<'E'
import json,glob,os
B='entries/prentice-2016/'
def edit(nb,pairs):
    p=B+nb; d=json.load(open(p))
    for old,new in pairs:
        hit=0
        for c in d['cells']:
            s=''.join(c['source'])
            if old in s:
                hit+=s.count(old); c['source']=s.replace(old,new).splitlines(True)
        assert hit==1,(nb,hit,old)
    open(p,'w').write(json.dumps(d,indent=1,ensure_ascii=False)+'\n')
edit('1_movie_modes.ipynb',[
 ('''      f"lowest {min(match):.3f}; with''','''      f"lowest {min(match):.3f} (a cell with {len(trains[int(np.argmin(match))])} spikes in the file); cells below 0.95: {(np.array(match) < .95).sum()} of {len(match)}; with'''),
 ('''_ = table(f, "maximum entropy against mode entropy")\n''','''_ = table(f, "maximum entropy against mode entropy")\nprint("modes with an average count below 1:", {n: int((k < 1).sum()) for n, k in kbar.items()})\n'''),
])
edit('2_movie_performance.ipynb',[
 ('''    for h, v in show(q, ("HMM", "RI", "KP")):\n''','''    for h, v in show(q, ("HMM", "HMM75", "RI", "KP")):\n'''),
 ('''median HMM minus RI {np.median(v['HMM'] - v['RI']):.4f}")\n''','''median HMM minus RI {np.median(v['HMM'] - v['RI']):.4f}")
        print(f"         at 75 iterations: HMM median not below the lowest RI value: {np.median(v['HMM75']) >= v['RI'].min()}; above the RI median: {np.median(v['HMM75']) > np.median(v['RI'])}; median HMM minus RI {np.median(v['HMM75'] - v['RI']):.4f}")\n'''),
])
edit('3_number_of_modes.ipynb',[('n, n in ("whole", "non-repeated"))','n, True)')])
edit('4_modes_against_cells.ipynb',[('[20, 40, 75, 130], 2,','[5, 10, 20, 30, 40, 75, 130], 2,')])
edit('5_receptive_fields.ipynb',[
 ('''for k in (4, 6, 8, 10):
    c = classify("start 0", "3x3", k); print(f"start 0, 3x3, {k} sd: " + ", ".join(f"{q} {c[q].sum()}" for q in kinds))\n''',
  '''paper = dict(intersection=(24, 2.4), union=(8, 1), dipole=(3, 1), independent=(14, 1.4), noise=(1, 1))      # value and tolerance
for k in (4, 6, 8, 10, 12, 15):
    c = classify("start 0", "3x3", k); print(f"start 0, 3x3, {k} sd: " + ", ".join(f"{q} {c[q].sum()}" for q in kinds) + f"; all five within tolerance: {all(abs(c[q].sum() - v) <= t for q, (v, t) in paper.items())}")\n'''),
 ('''    p = {}
    for k, side in''','''    p = {}
    u, i, d, ce = (med(c["r"][c[k]]) for k in ("union", "intersection", "independent")), None, None, None
    for k, side in'''),
])
E
echo
```

```
41:Requires `uv` on PATH, and `pyyaml`, `jsonschema` and `nbformat` to run this
67:HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
538:    r = subprocess.run(["uv", "pip", "compile", "--quiet", "--generate-hashes", "--python-version", version,
648:    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
650:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
651:                ["uv", "pip", "install", "--quiet", "--python", str(python),
663:            [str(python), "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute",
735:    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
736:    parser.add_argument("entry", type=Path, nargs="+",
738:    parser.add_argument("--output-dir", type=Path, help="where executed notebooks go")
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
742:    parser.add_argument("--fresh", action="store_true",
744:    parser.add_argument("--python", help="lock: the Python version to lock for (default: the entry's); "
746:    parser.add_argument("--before", type=Path, help="upgrade-python: the executed notebooks to compare with "
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/code_edits.py'; s=open(p).read()
a=s.index(" ('''    p = {}\n"); 
s=s[:a]+''' (\'\'\'    p = {}
    for k, side in\'\'\',\'\'\'    p = {}
    cell = np.median(get(("cells", kern), "radius"))
    mr = [med(c["r"][c["union"]]), cell, med(c["r"][c["independent"]]), med(c["r"][c["intersection"]])]
    order = "cannot be judged, a class is empty" if np.isnan(mr).any() else "holds" if all(a > b for a, b in zip(mr, mr[1:])) else "fails"
    for k, side in\'\'\'),
 ("cells {np.median(get(('cells', kern), 'radius')):.0f}\\")", "cells {cell:.0f}; order union, cells, independent, intersection {order}\\")"),
 (\'\'\'for k in (4, 6, 8, 10):
    sizes(\'\'\',\'\'\'for k in (4, 6, 8, 10, 12, 15):
    sizes(\'\'\'),
 (\'\'\'td = np.array([rf.time_measures\'\'\',\'\'\'print("largest difference between the temporal profiles under the two smoothing kernels (cells, start 0):", max(np.abs(get((q, "3x3"), "time") - get((q, "full"), "time")).max() for q in ("cells", "start 0")))
td = np.array([rf.time_measures\'\'\'),
])
'''
open(p,'w').write(s)
E
python3 $TMPDIR/code_edits.py && git diff --stat entries && python3 -c "
import json,glob,ast
for f in glob.glob('entries/prentice-2016/*.ipynb'):
    for c in json.load(open(f))['cells']:
        if c['cell_type']=='code': ast.parse(''.join(c['source']).replace('%matplotlib inline',''))"
sed -n 630,732p tools/entry.py
```

```
entries/prentice-2016/1_movie_modes.ipynb         |  3 ++-
 entries/prentice-2016/2_movie_performance.ipynb   |  3 ++-
 entries/prentice-2016/3_number_of_modes.ipynb     |  2 +-
 entries/prentice-2016/4_modes_against_cells.ipynb |  2 +-
 entries/prentice-2016/5_receptive_fields.ipynb    | 13 +++++++++----
 5 files changed, 15 insertions(+), 8 deletions(-)
        return None


def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
    if stamp:
        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
        for r in stamp["results"]:
            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
        return 0
    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd  W=$TMPDIR/scratch; mkdir -p $W/e $W/o; cp entries/prentice-2016/* $W/e/
uv venv --quiet --clear --python 3.13 $W/v && uv pip install --quiet --python $W/v/bin/python -r entries/prentice-2016/requirements.lock.txt ipykernel nbconvert && $W/v/bin/python -m ipykernel install --prefix $W/v --name scratch
cd $W/e; for n in 1_movie_modes 5_receptive_fields 4_modes_against_cells 2_movie_performance; do s=$(date +%s); JUPYTER_PATH=$W/v/share/jupyter timeout 3000 $W/v/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3000 --ExecutePreprocessor.kernel_name=scratch --output-dir $W/o --output $n.ipynb $n.ipynb 2>&1 | tail -3; echo $n $(( $(date +%s)-s )) s; done; date -u
```

```
Installed kernelspec scratch in /tmp/claude-1001/scratch/v/share/jupyter/kernels/scratch
[NbConvertApp] Converting notebook 1_movie_modes.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 205606 bytes to /tmp/claude-1001/scratch/o/1_movie_modes.ipynb
1_movie_modes 133 s
[NbConvertApp] Converting notebook 5_receptive_fields.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 143793 bytes to /tmp/claude-1001/scratch/o/5_receptive_fields.ipynb
5_receptive_fields 341 s
[NbConvertApp] Converting notebook 4_modes_against_cells.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 49781 bytes to /tmp/claude-1001/scratch/o/4_modes_against_cells.ipynb
4_modes_against_cells 450 s
[NbConvertApp] Converting notebook 2_movie_performance.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 147350 bytes to /tmp/claude-1001/scratch/o/2_movie_performance.ipynb
2_movie_performance 383 s
Mon Dec 28 17:30:59 UTC 2026
Sh
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/scratch/o; D="python3 $TMPDIR/dump.py"; $D 1_movie_modes.ipynb 5,36 | grep -A40 -e '--- out'; echo =====NB2; $D 2_movie_performance.ipynb 11 | grep -A40 -e '--- out'; echo ====NB4; $D 4_modes_against_cells.ipynb 7 | grep -A40 -e '--- out'; $D 4_modes_against_cells.ipynb 5 | grep slope; echo ===NB5; $D 5_receptive_fields.ipynb 12 | grep "3x3, .* sd:"; $D 5_receptive_fields.ipynb 15 | awk '/--- out/{p=1} p'; $D 5_receptive_fields.ipynb 26 | grep "largest diff"
```

```
--- out
presentations listed (samples): [(1, 24001793), (25253590, 49255381)] | shift between the copies: 25260090 samples; between the listed starts: 25253589
spikes in each: 387205 386891
spikes of the second presentation within 1 sample (0.1 ms) of a spike of the same cell in the first: median over cells 0.9922, lowest 0.795 (a cell with 262 spikes in the file); cells below 0.95: 7 of 152; with the second moved by 0.5 s, median 0.0000, highest 0.002
deposited word counts: sum 180001 for 90001 bins fitted; words counted once 1 , twice 40091

=== [36] code ['claim:fig3c-capacity-grows-faster']
def f(n, q):
    S, mx = q.entropy_bits(), max_entropy_bits(N, kbar[n])
    a, b = spearmanr(kbar[n], mx / S), spearmanr(kbar[n], mx - S)
    hi, lo = kbar[n] > np.median(kbar[n]), kbar[n] <= np.median(kbar[n])
    act = kbar[n] >= 1
    c = spearmanr(kbar[n][act], (mx / S)[act])
    return {"(a) rho": a[0], "p": a[1], "(b) rho": b[0], "p ": b[1], "ratio, low half": np.median((mx / S)[lo]), "high half": np.median((mx / S)[hi]), "(a), <k> >= 1": c[0], " p": c[1]}
_ = table(f, "maximum entropy against mode entropy")
print("modes with an average count below 1:", {n: int((k < 1).sum()) for n, k in kbar.items()})
fig, ax = plt.subplots(1, 2, figsize=(9, 2.8))
S, mx = main.entropy_bits(), max_entropy_bits(N, kbar["start 0"])
ax[0].plot(kbar["start 0"], S, "o", ms=4, color="#335c81", label="mode"); x = np.linspace(.2, kbar["start 0"].max(), 100); ax[0].plot(x, max_entropy_bits(N, x), "--", color="#777", label="maximum"); ax[0].legend(frameon=False)
ax[0].set(xlabel="average spike count", ylabel="entropy (bits)"); ax[1].plot(kbar["start 0"], mx / S, "o", ms=4, color="#335c81"); ax[1].set(xlabel="average spike count", ylabel="maximum / mode entropy"); plt.show()
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "matches its constraints\|matches\b.*constraints" -r entries/prentice-2016 attempts/prentice-2016-01.yaml | cut -c1-250; grep -n "Eq. 35" -B3 -A3 attempts/prentice-2016-01.yaml | head -12; nproc; date -u
```

```
entries/prentice-2016/2_movie_performance.ipynb:193:    "**Result: not reproduced.** The HMM's test log-likelihood is below that of the K-pairwise model in all 10 splits (median difference -0.013 nats per bin of about -13.06). The K-pairwise fit matc
entries/prentice-2016/2_movie_performance.ipynb:532:    "- The K-pairwise fit is assumed, as the paper describes none. It is gradient ascent on the likelihood with persistent Gibbs chains, normalized by the frequency of the silent word in samples. It
attempts/prentice-2016-01.yaml:320:    difference -0.013 nats per bin of about -13.06). The K-pairwise fit matches its constraints before
594-    paper gives no kernel size, so this is assumed, and both are shown.
595-  - The error of the radius uses the variances of an ordinary least-squares fit, MSE (J'J)^-1. This is
596-    assumed from the supplement, which takes the variances "estimated via our fitting procedure" (3.b,
597:    Eq. 39) and each point of the smoothed field as "independently distributed" (3.a.1, Eq. 35). It is
598-    too small, as smoothed and interpolated points are not independent. A bootstrap over the mode's visits,
599-    not the paper's method, is shown as a second reading.
600-  assumed: true
--
621-    paper gives no kernel size, so this is assumed, and both are shown.
622-  - The error of the radius uses the variances of an ordinary least-squares fit, MSE (J'J)^-1. This is
623-    assumed from the supplement, which takes the variances "estimated via our fitting procedure" (3.b,
624:    Eq. 39) and each point of the smoothed field as "independently distributed" (3.a.1, Eq. 35). It is
4
Mon Dec 28 17:31:05 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/scratch/e; grep -n "def run_jobs" -A14 treehmm.py; python3 - <<'E'
import json,os
def cells(f,idx): 
    d=json.load(open(f))['cells']; return [''.join(d[i]['source']).replace('%matplotlib inline','import matplotlib; matplotlib.use("Agg")') for i in idx]
q=cells('5_receptive_fields.ipynb',[1,8,12,15])
a=q[1]
a=a.replace('for j in range(5)]','for j in range(1)]').replace('jobs.append(dict(name="whole"','0 and jobs.append(dict(name="whole"').replace('models["50 iter"] = models["start 0"].snap[50]\n','').replace('("3x3", "full")','("3x3",)').replace('    jobs += [dict(name=("deposited"','    0 and [dict(name=("deposited"')
a=a.replace('run_jobs(jobs)','run_jobs(jobs, workers=2)').replace('run_jobs(jobs, rf.characterize)','run_jobs(jobs, rf.characterize, workers=2)')
defs=q[2][:q[2].index('kinds =')]
siz=q[3][:q[3].index('for err in errors')]
t='\nimport matplotlib\n'+q[0]+'\nbtas=None\n'+a+'\nB={}\n'+defs+siz+'''
kinds = ("intersection", "union", "dipole", "independent", "noise")
for k in (2,8,9,10,11,12,16,22,30):
    c=classify("start 0","3x3",k); print(k,[int(c[q].sum()) for q in kinds]); sizes("start 0","3x3",c,"")
    x=c["independent"]; print("p", wilcoxon(c["r"][x],c["null"][x]).pvalue)
'''
open('q5.py','w').write(t)
q=cells('3_number_of_modes.ipynb',[1,3,11]); s=q[2]; s=s[:s.index('fig, ax')]
s=s.replace('res = run_jobs(jobs)','jobs=[j for j in jobs if j["name"] not in ("whole","non-repeated")]\nres = run_jobs(jobs, workers=2)')
open('q3.py','w').write(q[0]+'\nth.DATA["nonrep"] = check.X[:, check.nonrep]; st = segments(check.nonrep); Tn = len(st)\n'+s)
E
P=$TMPDIR/scratch/v/bin/python; (time timeout 900 $P q5.py) >q5.log 2>&1 & (time timeout 900 $P q3.py) >q3.log 2>&1 & wait; cat q5.log q3.log; date -u
```

```
727:def run_jobs(jobs, func=fit_job, workers=4):
728-    """Run the jobs in processes, the longest first, and return the results in the order given."""
729-    order = sorted(range(len(jobs)), key=lambda i: -(jobs[i].get("M", 1) if isinstance(jobs[i], dict) else 0))
730-    with ProcessPoolExecutor(workers, initializer=_one_thread) as ex:
731-        res = list(ex.map(func, [jobs[i] for i in order]))
732-    out = [None] * len(jobs)
733-    for i, r in zip(order, res):
734-        out[i] = r
735-    return out
736-
737-
738-def cv_jobs(data, T, Ms, k, how, seed, iters, start=None, folds=None, ids=None, **more):
739-    """The jobs of one k-fold cross-validation over Ms (the same folds and start for every M). ids: the fold of each bin,
740-    when it is not one of the two of fold_ids."""
741-    f = fold_ids(T, k, np.random.default_rng(seed), how) if ids is None else ids
bins per mode, start 0: [  596   757   771   815   837   865   890   932   947   983  1042  1110
  1133  1174  1215  1220  1239  1320  1338  1357  1386  1418  1434  1453
  1563  1567  1640  1657  1695  1733  1777  1817  1909  1920  2011  2080
  2230  2316  2317  2354  2383  2501  2532  2874  2982  3467  3643  6186
  7348 11059]
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
raw=open('attempts/prentice-2016-01.yaml').read(); d=yaml.safe_load(raw)
for w in (98,100,102,104,105,108,110):
    print(w, yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==raw)
E
cat > $TMPDIR/text_edits.py <<'E'
import json,os
src=open(os.environ['TMPDIR']+'/code_edits.py').read()
exec(src[:src.index("edit('1_movie")])
edit('1_movie_modes.ipynb',[
 ("The two stretches hold the same spikes to within one sample (0.1 ms), which no retina produces.","For the median cell 99.2% of the spikes of the second stretch lie within one sample (0.1 ms) of a spike in the first, and for the lowest cell, which has few spikes, 79.5%. No retina repeats itself so closely."),
 ("Their deposited word counts are twice the counts in those 30 minutes.","Their deposited word counts are twice the counts in those 30 minutes for every word but one: the sum is 180,001 for 90,001 bins, and one word is counted once."),
 ("The authors' deposited fit gives a weak but significant rise of the ratio (0.29, p = 0.017), so the result sits near the threshold.","The authors' deposited fit gives a weak but significant rise of the ratio (0.29, p = 0.017). The weak rise comes from the few modes with an average count below 1 (6 of 70 here). Among the modes with an average count of 1 or more there is none: the correlation is -0.02 (p = 0.85), at most 0.10 over the five starts, and 0.10 (p = 0.42) in the deposited fit."),
 ("lie within 0.1 ms of those in the first for a median of 99.2% over cells, at one shift for all cells.","lie within 0.1 ms of those in the first for a median of 99.2% over cells (lowest cell 79.5%), at one shift for all cells."),
 ("The deposited word counts count every bin twice (their sum is 180,001 for 90,001 bins).","The deposited word counts count almost every bin twice (their sum is 180,001 for 90,001 bins)."),
 ("they hold 44.5% of the time bins, above the 38% and its tolerance of 3.8. No combination of readings brings the mass into tolerance.","they hold 44.5% of the time bins, above the 38% and its tolerance of 3.8. No combination of readings brings the mass into tolerance. The criterion has no rule for a partial outcome. It is called partial because one of the two expected values is met and the other is not."),
])
edit('2_movie_performance.ipynb',[
 ("The K-pairwise fit matches its constraints before it is compared.","The K-pairwise fit matches the means and pairs it is constrained to within the sampling error. The distribution of the spike count, its third constraint, is matched less well, with a largest log ratio of 0.06 to 0.27 over the splits."),
 ("over words seen twice in the training half the HMM is lower (-2.476 against a lowest -2.473).","over words seen twice in the training half the HMM is lower (-2.476 against a lowest -2.473). The HMM at 75 iterations gives the same answer under each reading (-3.014 over words seen twice in the test half)."),
 ("It matches its constraints on the training half within the sampling error (means 0.6, pairs 0.5 of it).","It matches the means and pairs of the training half within the sampling error (0.6 and 0.5 of it). The spike-count distribution is off by up to 0.27 in log ratio."),
])
edit('3_number_of_modes.ipynb',[
 ("Single folds of four other divisions peak between 60 and 85. The outcome rests on the choice of data, folds and likelihood.","Single folds of four other divisions peak at 85, 70, 85 and 70 for the full HMM and at 85, 70, 60 and 60 for the mixture, so two of the four and one of the four are outside. The outcome rests on the choice of data, folds and likelihood, and it is fragile. The passage that supports the non-repeated data is about Figure 11, so it does not prove that Figure 9 used them."),
 ("The curve is flat from 20 to 30.","The outcome is marginal: 20, 25 and 30 modes differ by less than 0.001 under the full HMM."),
 ("One mode is best in all of them.","One mode is best in every fold of all of them."),
])
edit('4_modes_against_cells.ipynb',[
 ("The best number of modes falls with the number of cells, with a slope of -0.48 modes per cell for the full HMM and -0.18 for the mixture, where the paper has 0.63.","The best number of modes does not grow with the number of cells. The slope is -0.48 modes per cell for the full HMM and -0.18 for the mixture, where the paper has 0.63. The fall is clear for the full HMM, in both repetitions (-0.45 and -0.52). For the mixture it rests on one set of 30 cells: the repetitions give -0.40 and 0.03."),
 ("in one repetition on a coarse grid, no slope is above 0 (-0.46 and -0.17 for the checkerboard, -0.92 and 0.00 for the movie with repeats).","in one repetition on a coarse grid from 5 to 130 modes, no slope is above 0 (-0.38 and -0.17 for the checkerboard, -0.83 and -0.08 for the movie with repeats). With 90 and 150 cells the best there is 20 or 30 modes, inside the grid. For 30 cells of the movie with repeats the full HMM has its best at 130, the end of the grid, so that slope could be steeper."),
 ("(three sizes, four numbers of modes, one repetition, 20 minutes of data)","(three sizes, seven numbers of modes, one repetition, 20 minutes of data)"),
])
E5='''and elsewhere takes each point of the smoothed field as "independently distributed according to a normal distribution with the same noise variance" (Supplement 3.a.1, Eq. 35). The variances used here to decide, MSE (J'J)^-1, follow that text.'''
edit('5_receptive_fields.ipynb',[
 (E5,'''and does not say how the variances were computed. The ones used here to decide, MSE (J'J)^-1, are those an ordinary least-squares fit gives, and are assumed. The test for noise modes takes the noise variance as the mean squared error if the points are "independently distributed according to a normal distribution with the same noise variance" (Supplement 3.a.1, Eq. 35). That is a condition in another test, so it supports the choice only weakly.'''),
 ("for k in (4, 6, 8, 10, 12, 15):\n    c = classify","for k in (4, 6, 8, 10, 12, 16, 22, 30):                                      # 2 sd of an error k / 2 times the formula's\n    c = classify"),
 ("for k in (4, 6, 8, 10, 12, 15):\n    sizes(","for k in (4, 6, 8, 10, 12, 16, 22, 30):\n    sizes("),
 ('print(f"start 0, 3x3, {k} sd: " +','print(f"start 0, 3x3, {k} sd (2 sd of an error {k / 2:g} times the formula\'s): " +'),
 ("With that error the counts are 27 intersection, 3 union, 2 dipole, 18 independent and 0 noise, so more modes count as independent, as in the paper, but the outcome is the same.",
  "With that error the counts are 27 intersection, 3 union, 2 dipole, 18 independent and 0 noise, so more modes count as independent, as in the paper, but the outcome is the same. The size of the error decides how many counts match. At a bound of 10 sd of the formula's error, which is the paper's 2 sd with an error 5 times larger, the counts are 26, 7, 2, 15 and 0. All five are then within tolerance, and the claim would be fully reproduced. At 8 sd (33, 7, 2, 8, 0) and at 12 sd (21, 7, 2, 20, 0) they are not. The bootstrap error of these modes is about 6 times the formula's (median ratio 5.8), which is 12 sd. At the 11 to 15 times of the known fields (22 and 30 sd) nearly all modes are independent (38 and 44)."),
 ("Union modes are too large, and independent modes come out larger than cells, so neither the values nor the full order holds.","The cell median is within tolerance, and the three medians of modes are not. Independent modes come out larger than cells, so the order fails too. It fails in starts 1 to 3 as well, and cannot be judged in start 4, which has no independent mode."),
 ("With the bootstrap error the medians are 250, 141, 166 (18 modes) and 153, and the outcome is the same.","With the bootstrap error the medians are 250, 141, 166 (18 modes) and 153, the order fails in all five starts, and the outcome is the same. With bounds of 16 sd of the formula's error or more, the order of the medians is the paper's, though not the values, and the outcome would be partial."),
 ("so that under it the claim would not be reproduced.","so that under it the claim would not be reproduced. With bounds of 4 to 16 sd of the formula's error the union modes keep p below 0.01 (7 or 8 modes) and the outcome stays partial. At 22 sd, 4 union modes are left (p = 0.06)."),
 ("With the formula's error taken 6, 8 or 10 times, 6, 8 and 15 modes are independent, with p = 0.16, 0.25 and 0.01.","With bounds of 6, 8, 10 and 12 sd of the formula's error (3 to 6 times the error at 2 sd), 6, 8, 15 and 20 modes are independent, with p = 0.16, 0.25, 0.005 and 0.0003. From 10 sd on the claim would not be reproduced. The block therefore rests on the assumed error of the radius, as the outcomes above do."),
 ("independent {100 * (med(ratio[c['independent']]) - 1):+.1f}% (p {p['independent']:.2f}, n","independent {100 * (med(ratio[c['independent']]) - 1):+.1f}% (p {p['independent']:.2g}, n"),
 ("| `figs4-independent-modes-match-cells` | Blocked |","| `figs4-independent-modes-match-cells` | Blocked (rests on an assumption) |"),
 ("| `mode-temporal-profiles-slower` | Reproduced (rests on an assumption) (depends on the seed) |","| `mode-temporal-profiles-slower` | Reproduced (depends on the seed) |"),
 ("No mode profile has a second extremum above 0.4 of the first, and 6% of cell profiles do.","No mode profile has a second extremum above 0.4 of the first, and 6% of cell profiles do. The temporal profiles are taken before any smoothing, so the assumed kernel does not enter this outcome."),
 ("- The error of the radius uses the variances of an ordinary least-squares fit, which follows the paper's text (Supplement 3.a.1, Eq. 35, and 3.b, Eq. 39) and is assumed.","- The error of the radius uses the variances of an ordinary least-squares fit. This is assumed: the paper says only \"estimated via our fitting procedure\" (Supplement 3.b, Eq. 39)."),
])
p=B+'rf.py'; s=open(p).read()
a=s.index("derivatives of Eq. 40 are taken"); b=s.index("`bootstrap` gives")
s=s[:a]+'''derivatives of Eq. 40 are taken numerically. The parameter variances are those of the least-squares fit, MSE (J'J)^-1.
This is an assumption: the paper says only "estimated via our fitting procedure" (3.b, after Eq. 39) and fits by ordinary
least squares. Its Eq. 35 (3.a.1) equates the noise variance with the MSE if the points of the field are independent, but
as a condition in the test for noise modes, so it is weaker support. The points are not independent after the smoothing
and the interpolation, so this error is several times too small. '''+s[b:]
open(p,'w').write(s)
E
python3 $TMPDIR/text_edits.py && git diff entries/prentice-2016/rf.py
```

```
98 False
100 True
102 False
104 False
105 False
108 False
110 False
diff --git a/entries/prentice-2016/rf.py b/entries/prentice-2016/rf.py
index bf181c76..ab8b1968 100644
--- a/entries/prentice-2016/rf.py
+++ b/entries/prentice-2016/rf.py
@@ -8,10 +8,11 @@ two standard deviations of that error (3.c, Eqs. 41 to 43). 100 random starts fo
 
 Not the paper's: the difference of Gaussians is minimized by Levenberg-Marquardt from 100 random starts, where the paper used
 a genetic algorithm; both look for the least-squares minimum. The interpolation is a cubic spline, a standard choice. The
-derivatives of Eq. 40 are taken numerically. The parameter variances are those of the least-squares fit,
-MSE (J'J)^-1, as the paper says "estimated via our fitting procedure" (3.b, after Eq. 39) and fits by ordinary least squares,
-and as it takes the points of a smoothed field as independent with one noise variance (3.a.1, Eq. 35). The points are
-not independent after the smoothing and the interpolation, so this error is several times too small. `bootstrap` gives
+derivatives of Eq. 40 are taken numerically. The parameter variances are those of the least-squares fit, MSE (J'J)^-1.
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/readme.py <<'E'
import yaml
p='entries/prentice-2016/README.md'; L=open(p).read()
r=yaml.safe_load(open('attempts/prentice-2016-01.yaml')); c={x['id']:x['statement'] for x in yaml.safe_load(open('claims/prentice-2016.yaml'))['claims']}
N={'reproduced':'Reproduced','partially_reproduced':'Partially reproduced','not_reproduced':'Not reproduced','blocked':'Blocked'}
marked=[o['claim'] for o in r['outcomes'] if o.get('assumed') and o['claim']!='mode-temporal-profiles-slower']+['figs4-independent-modes-match-cells']
for o in r['outcomes']:
    old=f"| {' '.join(c[o['claim']].split())} | {N[o['outcome']]} |"
    assert L.count(old)==1,old
    if o['claim'] in marked: L=L.replace(old,old[:-2]+' (assumption) |')
a="A failure to reproduce here may be"
L=L.replace(a,'''"(assumption)" marks an outcome that rests on a choice the paper leaves open. The record says what was assumed, and
what other choices give.

- **50 modes for the checkerboard** is the most fragile. It is reproduced (60 modes, within 30 to 70) on the non-repeated
  stimulation with folds of 10 s blocks. Other readings fall outside: 20 modes with folds of single bins and the full HMM, 200
  (the end of the grid) on the whole recording with ordinary folds, and 100 with its repeats kept together and the mixture
  likelihood. So do two of four further seeds.
- **6 modes for the LN data** is partial with folds of blocks (25 and 20 modes). It would be reproduced with folds of single bins and the full HMM.
- **The types, sizes, radii and polarity of the mode receptive fields, and the blocked claim on independent modes**, rest on how the
  error of a radius is computed and on the size of the smoothing kernel. **The dipole modes** rest on the kernel.
- **The comparison with the K-pairwise model** rests on how that model is fitted.

'''+a,1)
open(p,'w').write(L); print(len(marked))
E
python3 $TMPDIR/readme.py; grep -c "(assumption) |" entries/prentice-2016/README.md
python3 tools/entry.py check entries/prentice-2016; grep -n "runtime" entries/prentice-2016/entry.yaml; date -u
```

```
9
9
0 error(s)
13:  runtime_minutes: 4
16:  runtime_minutes: 15
19:  runtime_minutes: 25
22:  runtime_minutes: 15
25:  runtime_minutes: 10
28:  runtime_minutes: 15
31:  runtime_minutes: 20
Mon Dec 28 17:34:20 UTC 2026
```

**Agent**

The checks pass. The run takes about an hour and each notebook already uses all four cores, so running them side by side would only overload the machine. I'll write the record while it runs.

**Agent calls Bash**

```bash
cd  python3 tools/entry.py all entries/prentice-2016 2>&1 | tail -20; date -u
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/record.py <<'E'
import yaml
P='attempts/prentice-2016-01.yaml'; d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}
def note(c,old,new):
    assert O[c]['notes'].count(old)==1,(c,old); O[c]['notes']=O[c]['notes'].replace(old,new)
def dev(old,new,n):
    k=0
    for o in d['outcomes']:
        for i,x in enumerate(o.get('deviations',[])):
            if old in x: o['deviations'][i]=x.replace(old,new); k+=1
    assert k==n,(old,k)
note('fig3c-capacity-grows-faster',"so the result sits near the threshold. The effect has the paper's sign and is close to significance, so this is a weak failure.",
 "so the test over all modes sits near the threshold. The weak rise comes from the few modes with an average count below 1 (6 of 70). Among the modes with an average count of 1 or more there is none, with a correlation of -0.02 (p = 0.85), at most 0.10 over the five starts.")
note('fig4a-dwell-times',"The paper's numbers come from another formula.","The paper's numbers probably come from another formula.")
note('rare-words-share',"No combination of readings brings the mass into tolerance.","No combination of readings brings the mass into tolerance. The criterion has no rule for a partial outcome. This is called partial because one of its two expected values is met and the other is not, where fig7f-spike-count-distribution has a single rule and fails it.")
note('fig6a-hmm-beats-k-pairwise',"The K-pairwise fit matches its constraints before it is compared.","The K-pairwise fit matches the means and pairs it is constrained to within the sampling error, but the spike-count distribution, its third constraint, only to a largest log ratio of 0.06 to 0.27 over the splits.")
dev("It matches its constraints on the training half within the sampling error (means 0.6, pairs 0.5 of it).","It matches the means and pairs of the training half within the sampling error (0.6 and 0.5 of it). The spike-count distribution is off by up to 0.27 in log ratio.",1)
note('fig6b-hmm-matches-reliable-interactions',"(-2.476 against a lowest -2.473).","(-2.476 against a lowest -2.473). The HMM at 75 iterations gives the same answer under each reading (-3.014 over words seen twice in the test half).")
note('fig9-checkerboard-50-modes',"They give 70 to 85 (full HMM) and 60 to 85 (mixture), so some are outside 30 to 70.","They give 85, 70, 85 and 70 (full HMM) and 85, 70, 60 and 60 (mixture), so two of four and one of four are outside 30 to 70. The outcome is fragile.")
dev("(Collective modes are robust to noise, paragraph 2). The whole","(Collective modes are robust to noise, paragraph 2). The passage is about Figure 11, so it supports the choice for Figure 9 but does not prove it. The whole",1)
note('fig9-ln-model-6-modes',"The curve is flat from 20 to 30.","The outcome is marginal, as 20, 25 and 30 modes differ by less than 0.001 under the full HMM.")
note('fig9-shuffled-1-mode',"The printed table also gives the whole recording and four more seeds of two folds each. One mode is best in every fold, for both likelihoods, on the whole recording too, with folds of single bins, at half the iterations, and under all five seeds.",
 "It is also best in every fold, for both likelihoods, on the whole recording (10 folds), with folds of single bins (2 folds) and under the four further seeds (2 folds each), and at half the iterations on average over the folds.")
note('figs2-modes-against-cells',"The best number of modes falls with the number of cells, with a slope of -0.48 modes per cell for the full HMM and -0.18 for the mixture, where the paper has 0.63.","The best number of modes does not grow with the number of cells. The slope is -0.48 modes per cell for the full HMM and -0.18 for the mixture, where the paper has 0.63.")
note('figs2-modes-against-cells',"-0.40 and 0.03 (mixture).","-0.40 and 0.03 (mixture), so the fall is clear for the full HMM only, and for the mixture rests on one set of 30 cells.")
note('figs2-modes-against-cells',"have no slope above 0 (-0.46 and -0.17; -0.92 and 0.00).","have no slope above 0 (full HMM and mixture, -0.38 and -0.17 for the checkerboard, -0.83 and -0.08 for the movie with repeats). With 90 and 150 cells the best there is 20 or 30 modes, inside a grid of 5 to 130.")
dev("three sizes, four numbers of modes, one repetition","three sizes, seven numbers of modes, one repetition",1)
note('fig10-mode-types',"At 10 times the formula's error they would be 26, 7, 2, 15 and 0.",
 "The size of the error decides how many counts match. At a bound of 10 sd of the formula's error, which is the paper's 2 sd with an error 5 times larger, the counts are 26, 7, 2, 15 and 0, all within tolerance, and the claim would be fully reproduced. At 8 sd (33, 7, 2, 8, 0) and at 12 sd (21, 7, 2, 20, 0) they are not. The bootstrap error is about 6 times the formula's (12 sd). At the 11 and 15 times of the known fields (22 and 30 sd) 38 and 44 modes are independent.")
note('fig10-union-intersection-size',"and under that reading the claim would not be reproduced.","and under that reading the claim would not be reproduced. With bounds of 4 to 16 sd of the formula's error it stays partial, and at 22 sd, with 4 union modes, their p is 0.06.")
note('fig10-radii',"Union modes are too large, and independent modes come out larger than cells, so neither the values nor the full order holds.","The cell median is within tolerance and the three medians of modes are not. Independent modes come out larger than cells, so the order fails too.")
note('fig10-radii',"The order fails in all five starts, and with the full kernel.","The order also fails in starts 1 to 3 and with the full kernel, and cannot be judged in start 4, which has no independent mode.")
note('fig10-radii',"(18 independent modes), and the outcome is the same.","(18 independent modes), the order fails in all five starts, and the outcome is the same. With bounds of 16 sd of the formula's error or more, which is an error at least 8 times larger, the order holds and the outcome would be partial.")
note('figs4-independent-modes-match-cells',"With 6, 8 and 10 times the formula's error 6, 8 and 15 modes are independent, with p = 0.16, 0.25 and 0.01.",
 "With bounds of 6, 8, 10 and 12 sd of the formula's error (3 to 6 times the error at 2 sd) 6, 8, 15 and 20 modes are independent, with p = 0.16, 0.25, 0.005 and 0.0003, and from 10 sd on the claim would not be reproduced. The block rests on the assumed error of the radius, like the outcomes of fig10-mode-types and its neighbours. The record's `assumed` mark is not allowed on a blocked outcome, so it is stated here.")
dev('This is assumed from the supplement, which takes the variances "estimated via our fitting procedure" (3.b, Eq. 39) and each point of the smoothed field as "independently distributed" (3.a.1, Eq. 35). It is too small,',
 'This is assumed. The supplement says only that the variances are "estimated via our fitting procedure" (3.b, Eq. 39). It takes points as "independently distributed" with one noise variance (3.a.1, Eq. 35) only as a condition in the test for noise modes, which is weaker support. The error is too small,',5)
t=O['mode-temporal-profiles-slower']; del t['assumed']
n=len(t['deviations']); t['deviations']=[x for x in t['deviations'] if 'fspecial' not in x]; assert len(t['deviations'])==n-1
t['notes']+=" The temporal profiles are taken before any smoothing, so the assumed kernel does not enter."
f=d['findings'][0]
for a,b in (("for a median of 99.2% over cells, at one","for a median of 99.2% over cells (lowest cell 79.5%), at one"),("count every bin twice","count almost every bin twice")):
    assert a in f['statement']; f['statement']=f['statement'].replace(a,b)
R1={r['claim']:r for r in d['verifications'][0]['results']}
for c,a,b in (('fig9-checkerboard-50-modes','so the optimum is not located.','so the optimum is not located. The notebook does disclose that repeats leak between training and test folds.'),
              ('fig6a-hmm-beats-k-pairwise','about 0.6 sampling errors.','about 0.6 sampling errors. In my 8-cell test its probabilities summed to 1.003, too small to explain a 0.013 nat gap.')):
    assert R1[c]['reason'].count(a)==1,c; R1[c]['reason']=R1[c]['reason'].replace(a,b)
I="I agree with all 47 stated outcomes."
rad=" The assumption (radius error by the formula; 3x3 kernel) is reasonable as a reading of the supplement. The error is shown to be too small. Eq. 35 is a conditional statement in the noise-mode test, not about the radius error, so it is weaker support than Eq. 39."
eq=" The deviation now says that Eq. 35 is a condition in another test."
V={
'fig3c-capacity-grows-faster':(I+" Overstated: \"The effect has the paper's sign and is close to significance, so this is a weak failure.\" The correlation for modes with an average count of 1 or more is −0.02 (p = 0.85) for start 0 and at most 0.10 over the five starts. The weak rise therefore comes from the modes with an average count below 1. Neither the note nor NB1 [37] says so.","No change of outcome. The sentence was removed, and the note and the notebook now say where the weak rise comes from. The number of modes with an average count below 1 (6 of 70) was added to the output."),
'fig4a-dwell-times':(I+" Overstated: \"The paper's numbers come from another formula.\" The outputs show only a match on the deposited fit (19.8 to 76.7 ms). NB1 [43] correctly says \"probably\". It would be partial if p/(1 − p) were accepted as a reading. The claims file does not list p/(1 − p), which is a gap and no plain misreading.","No change of outcome. The note now says \"probably\". The question to a reader, asked after round 1, stands."),
'rare-words-share':(I+" The criterion has no partial rule, and the note does not say so. For fig7f the same absence is given as the reason for not reproduced. The difference can be defended, since one of two expected values passes here, but it should be stated.","No change of outcome. The note and the notebook now state it, with the difference from fig7f."),
'fig6a-hmm-beats-k-pairwise':(I+" The assumed K-pairwise fitting algorithm is reasonable. The order holds from 100 to 1600 steps in two splits (NB2 [8]). \"Matches its constraints\" covers means and pairs. The spike-count distribution, also a constraint, is off by up to 0.27 in log ratio (NB2 [5]), and this is not mentioned.","No change of outcome. The note, the deviation and the notebook now say that the means and pairs are matched and give the error of the spike-count distribution."),
'fig6b-hmm-matches-reliable-interactions':(I+" Not supported: \"fits of 75 iterations are shown beside it.\" NB2 [11] prints no 75-iteration result for this claim. The values are computed in [5] but never shown.","No change of outcome. The result at 75 iterations was added and gives the same answer under each reading."),
'fig7f-spike-count-distribution':("Agree. All seven tree fits fail at k ≥ 19 (NB2 [23]).","No change."),
'fig9-checkerboard-50-modes':("I now agree, but only on the stated assumption. The quoted passage ties the 50-mode checkerboard model to a fit on \"the non-repeated data\". It is about Figure 11, so it supports the choice for Figure 9 but does not prove it. On that reading both likelihoods peak at 60 over ten folds (NB3 [5]). The result is fragile. These readings fall outside 30 to 70: single-bin folds with the full HMM (20); ordinary folds on the whole recording (200, the edge of the grid); repeats kept together, with the mixture (100); two of the four further seeds with the full HMM (85), and one with the mixture (85). The README shows \"Reproduced\" with no sign that it rests on an assumption and that other readings fail. The claims file says the choice of data \"is not said\" and does not mention the Figure 11 passage.","No change of outcome. The note, the notebook and the README now say that the outcome is fragile and list the readings that fail, and the deviation says that the passage is about Figure 11. The gap in the claims file was put to a reader in questions/prentice-2016.yaml."),
'fig9-ln-model-6-modes':("Agree. The best M is 25 and 20, against 60 for the data, over ten folds (NB3 [8]). It is marginal: 20, 25 and 30 differ by less than 0.001 under the full HMM, and two of four further seeds give 30. It sits at the \"less than half\" boundary.","No change of outcome. The note and the notebook now call it marginal and give this difference."),
'fig9-shuffled-1-mode':(I+" Overstated: \"One mode is best in every fold … with folds of single bins … and under all five seeds.\" Per-fold results are printed only for the non-repeated and whole data (NB3 [11]). The others show averages only.","No change of outcome. The results per fold are now printed for every variant, and one mode is best in each."),
'figs2-modes-against-cells':(I+" The slope of \"0.00\" for the movie with repeats is offered as evidence of no growth, but all three sizes peak at 20 modes, the lowest point of the grid (NB4 [7]), so that slope is uninformative. The best M for 150 cells sits at the same floor in all four fits of these two recordings. \"The best number of modes falls with the number of cells\" is weak for the mixture. It rests on one 30-cell set, and the second repetition has a slope of +0.03 (NB4 [5]). Sizes, repetitions and iterations are still reduced.","No change of outcome. The grid of the two other recordings now has 5, 10 and 30 modes as well. The best for 90 and 150 cells is 20 or 30, inside it, and no slope is above 0. The conclusion now says that the number does not grow, and that the fall is clear for the full HMM only. Thirteen sizes, ten repetitions and 150 iterations were not run, for time."),
'fig10-mode-types':(I+rad+" At 10 times the formula's error, all five counts are within tolerance (26, 7, 2, 15, 0), and the claim would be fully reproduced. The record gives the counts without saying this. The known-field test puts the error at 11 to 15 times too small, although the bootstrap on the real modes gives about 6 times.","No change of outcome. The note and the notebook now say this. They also correct how the attempt had put it. The bound is 10 sd of the formula's error, which is the paper's 2 sd with an error 5 times larger, not 10 times. Bounds of 12, 16, 22 and 30 sd were added. At those that match the bootstrap (12) and the known fields (22 to 30) the counts are not all within tolerance."+eq),
'fig10-union-intersection-size':(I+rad+" It depends on the size of the radius error, and ranges from partial to not reproduced.","No change of outcome. The result under wider bounds was added to the note and the notebook."+eq),
'fig10-radii':(I+rad+" Not supported: \"The order fails in all five starts.\" Start 4 has no independent mode under the deciding error, and its median is `nan` (NB5 [15]). The order cannot be judged there. It does fail in all five starts under the bootstrap error. Also not supported: \"neither the values nor the full order holds.\" The cell median (153 µm) is within tolerance. Three of the four values fail.","No change of outcome. Both sentences were corrected, and the cell now prints for each fit whether the order holds. The added bounds show that the order holds from 16 sd of the formula's error on, where the outcome would be partial, and this is stated."+eq),
'figs4-independent-modes-match-cells':(I+" I still agree with blocked. It is blocked only because the formula's error leaves 4 independent modes. It rests on the same assumption as its neighbours but is not marked. It would be reproduced under the bootstrap. At 10 times the formula's error it would not be reproduced (p = 0.01).","No change of outcome. The record's format does not allow the `assumed` mark on a blocked outcome, so the note, the notebook and the README say that it rests on the assumption. The bound is given as 10 sd, an error 5 times larger, and 12 sd was added (p = 0.0003)."+eq),
'fig10-mode-polarity':(I+rad,"No change of outcome."+eq),
'fig10c-dipole-modes':(I+" The 3x3 kernel is a reasonable assumption. The outcome depends on it, and this is stated. It would be reproduced with the full kernel.","No change."),
'mode-temporal-profiles-slower':(I+" The flag looks wrong. `rf.separable` takes the temporal profile before any smoothing, so the kernel does not enter this outcome.","No change of outcome. The mark and the deviation on the kernel were removed. The notebook now prints that the profiles are identical under the two kernels."),
}
res=[]
for o in d['outcomes']:
    r,s=V.pop(o['claim'],(I,"No change.")); res.append(dict(claim=o['claim'],agrees=True,outcome=o['outcome'],reason=r,response=s))
assert not V,V
d['verifications'].append(dict(date='2026-12-28',kind='agent',by=d['verifications'][0]['by'],
 reviewed="Round 2. The seven executed notebooks after the first revision, with their conclusions and summaries, the helper modules, the claims file, the README and this record, with the paper under paper/. The verifier did not re-run anything or download the data. Its report is transcripts/prentice-2016/verifier-2-report.md. NB1 to NB7 are the notebooks and [n] is the cell index in the versions it read.",
 results=res,
 findings=[dict(finding=1,agrees=True,reason="Shown by the outputs: yes, in NB1 [5]. The cell prints 387,205 and 386,891 spikes, a median of 99.22% of spikes within 0.1 ms, using one shift for all cells, a median of 0.0000 and a maximum of 0.002 when the second presentation is moved by 0.5 s, and word counts summing to 180,001 for 90,001 bins. Corrections to the statement: add the lowest cell (79.5%), and change \"every bin twice\" to \"almost every bin\". `critical` is right. One recording is deposited as two. The description says the movie \"was presented twice\", and nothing in the files says the second is a copy. The copy is also offset by 0.65 s from its listed start, which helps to hide it. Pooling the two would double-count the data, and comparing them would give false reproducibility. The description does say that only one presentation was used for analysis, which limits the harm but does not reveal the copy.",
  response="Both corrections were made, in the record and in the notebook. The cell now also prints that the lowest cell has 262 spikes and that 7 of 152 cells are below 95%.")]))
open(P,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
q='questions/prentice-2016.yaml'; s=open(q).read(); assert s.endswith('\n')
s+='''- claim: fig9-checkerboard-50-modes
  asked: 2026-12-28
  question: The criterion says that whether the data are the non-repeated stimulation only or the whole
    recording "is not said", and lists the whole recording first. Should it cite the passage below, which
    describes the 50-mode checkerboard model as a fit to the non-repeated data, and list that reading first?
  passage: Results, Collective modes are robust to noise, paragraph 2 ("the white noise checkerboard stimulus
    analyzed above (155 cells, 50 modes, 69 repeats)" and "We fit the model to the non-repeated data"). The
    passage is about Figure 11, so it supports the reading for Figure 9 but does not prove it.
  why: The verifier of round 2 raised it as a gap in the claims file, not as a plain misreading. The outcome
    depends on it. On the non-repeated data both likelihoods are best at 60 modes over ten folds, which is
    reproduced. On the whole recording the likelihood still rises at 200 modes with ordinary folds, and with
    the repeats kept together the best is 70 (full HMM) or 100 (mixture).
'''
open(q,'w').write(s)
E
cp attempts/prentice-2016-01.yaml $TMPDIR/rec.bak; python3 $TMPDIR/record.py && python3 tools/entry.py check entries/prentice-2016; git diff --stat; grep -n "white noise checkerboard stimulus" -A3 paper/*.txt | cut -c1-900; grep -c "We fit the model to the non-repeated data" paper/*.txt; grep -nP "—|\brather\b" attempts/prentice-2016-01.yaml questions/prentice-2016.yaml entries/prentice-2016/README.md entries/prentice-2016/*.ipynb entries/prentice-2016/rf.py
```

```
Installed kernelspec registry-prentice-2016 in executed/prentice-2016/.venv/share/jupyter/kernels/registry-prentice-2016
0 error(s)
pass  1_movie_modes.ipynb  (129 s)
pass  2_movie_performance.ipynb  (404 s)
pass  3_number_of_modes.ipynb  (1382 s)
pass  4_modes_against_cells.ipynb  (454 s)
pass  5_receptive_fields.ipynb  (354 s)
pass  6_repeats.ipynb  (674 s)
pass  7_movie_and_whole_checkerboard.ipynb  (837 s)
Mon Dec 28 18:45:13 UTC 2026
```

Result: not kept, because it reads the paper's text.

**Agent**

The run passed. Now I'll compare the fresh outputs with every number I changed.

**Agent calls Bash**

```bash
cd  X=executed/prentice-2016; D="python3 $TMPDIR/dump.py"
echo "--- unchanged-vs-scratch outputs"; python3 - <<'E'
import json,os
S=os.environ['TMPDIR']+'/scratch/o/'
for f in ('1_movie_modes','2_movie_performance','4_modes_against_cells','5_receptive_fields'):
    g=lambda p:[''.join(''.join(o.get('text','')) for o in c.get('outputs',[])) for c in json.load(open(p))['cells']]
    a,b=g(S+f+'.ipynb'),g('executed/prentice-2016/'+f+'.ipynb'); print(f,[i for i,(x,y) in enumerate(zip(a,b)) if x!=y])
E
$D $X/5_receptive_fields.ipynb 12 | grep "^start 0, 3x3, .*sd"; $D $X/5_receptive_fields.ipynb 15 | grep "^  start 0  3x3, "; $D $X/5_receptive_fields.ipynb 26 | tail -4
$D $X/3_number_of_modes.ipynb 5,8,11 | grep "best M" | cut -c1-330
$D $X/6_repeats.ipynb | grep -i "^\*\*Result" | cut -c1-420; $D $X/7_movie_and_whole_checkerboard.ipynb 5,8 | grep "best M" | cut -c1-60
```

```
--- unchanged-vs-scratch outputs
1_movie_modes []
2_movie_performance []
4_modes_against_cells []
5_receptive_fields [12, 15]
start 0, 3x3, 2 sd, with the L22 term in the error: intersection 36, union 8, dipole 2, independent 4, noise 0
start 0, 3x3, 4 sd (2 sd of an error 2 times the formula's): intersection 35, union 8, dipole 2, independent 5, noise 0; all five within tolerance: False
start 0, 3x3, 6 sd (2 sd of an error 3 times the formula's): intersection 34, union 8, dipole 2, independent 6, noise 0; all five within tolerance: False
start 0, 3x3, 8 sd (2 sd of an error 4 times the formula's): intersection 33, union 7, dipole 2, independent 8, noise 0; all five within tolerance: False
start 0, 3x3, 10 sd (2 sd of an error 5 times the formula's): intersection 26, union 7, dipole 2, independent 15, noise 0; all five within tolerance: True
start 0, 3x3, 12 sd (2 sd of an error 6 times the formula's): intersection 21, union 7, dipole 2, independent 20, noise 0; all five within tolerance: False
start 0, 3x3, 16 sd (2 sd of an error 8 times the formula's): intersection 17, union 7, dipole 2, independent 24, noise 0; all five within tolerance: False
start 0, 3x3, 22 sd (2 sd of an error 11 times the formula's): intersection 6, union 4, dipole 2, independent 38, noise 0; all five within tolerance: False
start 0, 3x3, 30 sd (2 sd of an error 15 times the formula's): intersection 2, union 2, dipole 2, independent 44, noise 0; all five within tolerance: False
  start 0  3x3, 4 sd       union +37.9% (p 3.9e-03, n 8), intersection -12.4% (p 2.9e-11, n 35), independent -0.6% (p 0.31, n 5); all monopole modes -9.8% | radii (um): union 250, intersection 145, independent 166, cells 153; order union, cells, independent, intersection fails
  start 0  3x3, 6 sd       union +37.9% (p 3.9e-03, n 8), intersection -12.4% (p 5.8e-11, n 34), independent -2.1% (p 0.16, n 6); all monopole modes -9.8% | radii (um): union 250, intersection 144, independent 166, cells 153; order union, cells
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 tools/entry.py all entries/prentice-2016 | tail -9; git show HEAD:attempts/prentice-2016-01.yaml > $TMPDIR/old.yaml; python3 - <<'E'
import yaml,os
from collections import Counter
a=yaml.safe_load(open(os.environ['TMPDIR']+'/old.yaml')); b=yaml.safe_load(open('attempts/prentice-2016-01.yaml'))
print([ (x['claim']) for x,y in zip(a['outcomes'],b['outcomes']) if (x['outcome'],x.get('measured'))!=(y['outcome'],y.get('measured'))], Counter(o['outcome'] for o in b['outcomes']), sum(bool(o.get('assumed')) for o in b['outcomes']), [len(v['results']) for v in b['verifications']])
E
git status --short | grep -v '^??'; date -u
```

```
0 error(s)
pass  1_movie_modes.ipynb  (129 s, reused)
pass  2_movie_performance.ipynb  (404 s, reused)
pass  3_number_of_modes.ipynb  (1382 s, reused)
pass  4_modes_against_cells.ipynb  (454 s, reused)
pass  5_receptive_fields.ipynb  (354 s, reused)
pass  6_repeats.ipynb  (674 s, reused)
pass  7_movie_and_whole_checkerboard.ipynb  (837 s, reused)
reused the executed copies of 2026-12-28 18:45 UTC: nothing the run reads has changed since (hash 5a769fd5b223). Nothing was executed and no environment was built; --fresh runs it again.
[] Counter({'reproduced': 30, 'not_reproduced': 8, 'partially_reproduced': 8, 'blocked': 1}) 8 [47, 47]
 M attempts/prentice-2016-01.yaml
 M entries/prentice-2016/1_movie_modes.ipynb
 M entries/prentice-2016/2_movie_performance.ipynb
 M entries/prentice-2016/3_number_of_modes.ipynb
 M entries/prentice-2016/4_modes_against_cells.ipynb
 M entries/prentice-2016/5_receptive_fields.ipynb
 M entries/prentice-2016/README.md
 M entries/prentice-2016/rf.py
 M questions/prentice-2016.yaml
 M tools/build_site.py
[... 3 more lines not kept]
```

**Agent**

The round-2 revision is finished. No outcome changed and none is proposed for change, so no third verification round is needed. The totals stay at 30 reproduced, 8 partially reproduced, 8 not reproduced and 1 blocked. All seven notebooks ran again and passed (about 70 minutes), and I checked every changed conclusion against the new outputs. The entry's checks give 0 errors.

**Outputs added**
- **fig6b:** the result at 75 iterations. It agrees under every reading.
- **fig9-shuffled:** results per fold for every variant. One mode is best in every fold.
- **figs2:** 5, 10 and 30 modes added to the grid for the two other recordings. The best for 90 and 150 cells is now inside the grid, and no slope is above 0.
- **Receptive fields:** results at more sizes of the radius error, and whether the order of the radii holds in each fit.
- **Smaller checks:**
  - The temporal profiles do not depend on the smoothing kernel.
  - 6 of 70 modes have an average count below 1 (fig3c).
  - The lowest-matching cell in the copied movie has 262 spikes.

**Corrections**
- **Unsupported sentences:** I fixed all ten the verifier listed and filled the four omissions. The README now marks outcomes that rest on an assumption and says the 50-mode result is fragile.
- **An error of mine that the report repeated:** "10 times the formula's error" should be 5 times, because the paper's rule is already 2 standard deviations. At 5 times, all five mode-type counts match the paper. At about 6 times, which is what the bootstrap gives, they do not.
- **New from the added results:** with an error at least 8 times larger, `fig10-radii` would be partially reproduced. The notes say so, and the paper's formula still decides.
- **Assumption flag:** removed from `mode-temporal-profiles-slower`, as the verifier advised.
- **Critical finding 1:** the verifier agreed with the rating. I made both of its wording corrections.
- **Round-1 reasons:** I restored the two points in the author's favour that had been left out.

**Question for a reader:** I added one on `fig9-checkerboard-50-modes`, about the Figure 11 passage that the claims file does not mention. The verifier called this a gap, not a misreading.

**Not done**
- `figs4-independent-modes-match-cells` has no `assumed` mark, because the record format does not allow one on a blocked outcome. The notes, notebook and README say it in words.
- The full `figs2` design (13 sizes, 10 repetitions, 150 iterations) was not run, for time.

Nothing was committed. The changes to `tools/build_site.py` and `tools/site_assets/` were there before this run, and I did not touch them.

## End of run

41 turns, 99 minutes, $4.49 at API prices, result: success.
