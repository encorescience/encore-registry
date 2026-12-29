# prentice-2016 · author-revise-1 · run 52287841768

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/prentice-2016/verifier-1-report.md; ls -la entries/prentice-2016 entries/prentice-2016/* paper transcripts/prentice-2016 questions | head -100
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c5016cf1-0fe7-415c-a402-83532d854eab/tool-results/bxiop900p.txt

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
Mon Dec 28 12:01:34 UTC 2026
# Verifier report, round 1: Prentice et al. 2016, DRYAD:1f1rc v1813

My outcomes for the 47 claims in the claims file are 29 reproduced, 9 partially_reproduced, 8 not_reproduced and 1 blocked. NB1 to NB6 are the six notebooks, and [n] is the cell index. Unless I say otherwise, values are from "start 0", the claim's own seed.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1-synchronous-bouts | reproduced | There are 152 cells. Reading (a) gives a median k of 5.0, exactly on the lower bound of 5 to 15; reading (b) gives 4.0 and fails. Quiescent bins (54.6%) and bouts occur in all six stretches (NB1 [21]). This is a marginal pass. |
| fig1c-sharp-modes-at-high-count | reproduced | The median maximum posterior is 0.999 (k≥10) and 0.975 (k>2), against 0.795 (k≤2). All fits agree (NB1 [23]). |
| fig2d-number-of-modes | reproduced | The best M is 40 (full HMM) or 30 (mixture) under both fold types, inside 30 to 100. M = 70 is clearly worse than the optimum (−0.046 / −0.036), and 30 is on the edge (NB3 [5]). |
| fig3a-one-dominant-mode | reproduced | The largest mode is the silent one. Its weight is 2.3 times the second, and the largest other ratio is 1.3. It would be only partial for start 3 (1.40 against 1.44) and the deposited model (1.14) (NB1 [25]). |
| fig3b-active-modes-less-dense | reproduced | rho is 0.71 (MDS plane) and 0.82 (full space), p < 1e-11. MDS stress is high, at 0.27 (NB1 [27]). |
| fig3c-entropy-increases-with-count | reproduced | rho = 0.988, p = 4e-57 (NB1 [29]). |
| fig3c-capacity-grows-faster | not_reproduced | The deciding reading (a) gives rho = 0.20, p = 0.096, and all five starts have p > 0.05. Reading (b) holds. The half-data fit and the deposited model do reach p < 0.02 (NB1 [31]). |
| fig4a-self-transition | reproduced | The median is 0.701, and the diagonal is largest for 70 of 70 modes (NB1 [33]). |
| fig4a-dwell-times | not_reproduced | (a) gives 43.8 to 103 ms and (b) 45.4 to 148 ms, so both 
[... 184 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c5016cf1-0fe7-415c-a402-83532d854eab/tool-results/bxiop900p.txt",
 "allow_large": true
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
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/prentice-2016/README.md entries/prentice-2016/entry.yaml entries/prentice-2016/requirements.in; ls attempts/ | grep prentice; ls transcripts/prentice-2016 questions/prentice-2016.yaml claims/prentice-2016* ; cat questions/prentice-2016.yaml; git log --oneline | head; nproc; free -g; df -h .; git diff --stat
```

```
# Prentice et al. (2016) from DRYAD:1f1rc

Tests the findings of [Prentice et al. (2016)](https://doi.org/10.1371/journal.pcbi.1005148) on the
authors' recordings of salamander retinal ganglion cells in
[DRYAD:1f1rc](https://doi.org/10.5061/dryad.1f1rc), version 1813. The hidden Markov model with tree
emission distributions is written from the paper's methods and fitted anew.

| Claim | Outcome |
|---|---|
| The population response to the non-repeated natural movie (152 cells) consists of rapidly fluctuating groups of about 10 neurons spiking together, interspersed with periods of relative quiescence. | Reproduced |
| Periods of high population spike count generally correspond to well-defined modes (posterior probability of one mode near 1), while the posterior is smeared across several modes when the population is more quiescent. | Reproduced |
| One mode has a much higher probability than the others, the one with the highest emission probability for the all-silent state; the remaining modes have roughly similar probability. | Reproduced |
| Modes with higher average spike count pack response space less densely than low-activity modes. | Reproduced |
| The entropy of a mode's emission distribution increases with the mode's average population spike count. | Reproduced |
| The maximum possible entropy at a given spike count increases faster with spike count than the entropy per mode. | Not reproduced |
| The transition matrix is dominated by its diagonal; the median probability of staying in the same mode on the next 20 ms step is 0.70. | Reproduced |
| The average dwell time in a mode ranges from 20 ms to 77 ms across modes. | Not reproduced |
| The transition entropy is about 2 bits (about 4 accessible modes) for the full matrix and about 4 bits (about 16 modes) when the diagonal is removed and the rest renormalized. | Reproduced |
| The transition entropy is roughly constant across modes, with no modes of exceptionally low value, so no strong sequences of modes ar
[... 122 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/prentice-2016-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: prentice-2016-01
3	datasets:
4	- archive: dryad
5	  id: 1f1rc
6	  version: '1813'
7	  doi: 10.5061/dryad.1f1rc
8	  relation: primary
9	paper: doi:10.1371/journal.pcbi.1005148
10	date: 2026-12-28
11	entry: prentice-2016
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 873 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/prentice-2016.yaml",
 "allow_large": true
}
```

```
1	# Claims for Prentice, Marre, Ioffe, Loback, Tkacik & Berry (2016), PLoS Comput Biol 12(11)
2	# e1005148, on Dryad dataset doi:10.5061/dryad.1f1rc.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, from PubMed Central (PMC5113862, JATS XML flattened), main text
7	# and Methods, and the supplement (S1 Text, pcbi.1005148.s001.pdf, 18 pages, with Figures S1 to S4
8	# and Table 1), read from text extracted from its PDF and, for Figures S2 and S4, the page images.
9	# The main figures themselves were not available, only their legends, so nothing here is read off a
10	# main figure. A publisher correction exists (10.1371/journal.pcbi.1005855); it says the
11	# article was republished to correct the dimensions of Figures 2, 3, 7 and 9, a typesetting error.
12	#
13	# Code: the paper links none (Data Availability names only the Dryad deposit), the Dryad page lists
14	# none, and a web search found none. Every method below is from the Methods, legends or supplement.
15	#
16	# Data the paper used. Spike trains of larval tiger salamander retinal ganglion cells on a
17	# 252-electrode array, spike-sorted. Four recordings are described:
18	#   (1) natural movie, non-repeated, 152 cells (Figures 1 to 8, S1; 70 modes). A 7 minute movie was
19	#       looped with a different pixel centered on the recording area each time, so that the retinal
20	#       input was effectively non-repeated (Methods, Visual stimulation);
[... 1040 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/prentice-2016/treehmm.py",
 "allow_large": true
}
```

```
1	"""Loading of DRYAD:1f1rc (version 1813) and the tree hidden Markov model of Prentice et al. (2016).
2	
3	Where the parameters come from:
4	
5	- 20 ms bins, a word bit is 1 when a cell fires at least once: Methods, Model specification (claims file, common fit).
6	- Tree emission distributions, Baum-Welch, Kruskal's maximum spanning tree on the pairwise mutual information, uniform
7	  initial transitions and initial distribution, no initial edges, mode means drawn from U[0.45, 0.55]: Supplement 2.b.
8	- Edge regularization eta = 0.002 by Supplement Eq. 27 (Methods, Model fitting).
9	- Number of Baum-Welch iterations: the paper gives none ("a fixed total number", Supplement 2.a.2 and 2.b). The deposited
10	  files state it, in `hmm_fit.training_iterations`: 150 for the non-repeated movie, 100 for the other three.
11	- Stationary weights w = sum_b P(a|b) w(b): Methods, Model specification.
12	- Viterbi path: Methods; Supplement 2.f.
13	- Several stretches of time (blocks, the non-repeated parts): each stretch starts from the initial distribution, which is
14	  the average over the stretches. The paper does not discuss this; a standard choice for several sequences.
15	- Numerics: probabilities are floored at 1e-100. The iterations of the fit run in single precision (_estep_fast);
16	  posteriors, held-out likelihoods and word probabilities are computed in double precision (_estep). In the forward and backward passes, terms with a normalized weight
17	  below 1e-14 are skipped (and the step is done again in full whenever the kept mass falls below 1e-2), and values
18	  below 1e-60 are set to zero. A numerical choice that cannot change a result.
19	"""
20	
[... 1021 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/prentice-2016/rf.py; ls -la executed/prentice-2016 executed/prentice-2016/* 2>&1 | head -40; cat transcripts/prentice-2016/author-report.md
```

```
"""Receptive fields of cells and modes from the checkerboard, after Supplement 3 of Prentice et al. (2016).

From the paper: the spatial part by singular value decomposition over time, smoothing with a Gaussian of 1 check standard
deviation, interpolation by 4, the 29 x 29 interpolated window on the extremal point (Supplement 3); the unconstrained
difference of Gaussians and the noise and dipole rules, 4.5 and -0.4 (3.a, Eqs. 34 to 36); the single Gaussian with
Sigma = L L^T, the radius sqrt(5.991 lambda_1) and its error from L11 and L21 (3.b, Eqs. 38 to 40); the classes at one and
two standard deviations of that error (3.c, Eqs. 41 to 43). 100 random starts for each fit (3.a, 3.b).

Not the paper's: the difference of Gaussians is minimized by Levenberg-Marquardt from 100 random starts, where the paper used
a genetic algorithm; both look for the least-squares minimum. The interpolation is a cubic spline, a standard choice. The
derivatives of Eq. 40 are taken numerically. The parameter variances are those of the least-squares fit,
MSE (J'J)^-1, a standard choice as the paper only says "estimated via our fitting procedure".
"""

import numpy as np
from scipy.ndimage import gaussian_filter, zoom
from scipy.optimize import least_squares

UM = 55.0                                    # a check on the retina (Methods, Visual stimulation)
HALF = 14                                    # 29 x 29 window
[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"=== [{i}] {c['cell_type']} id={c.get('id')} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        print('--- out:',''.join(t))
E
ls -la /tmp/dryad/1f1rc/1813; for n in 3 4 5; do python3 $TMPDIR/dump.py executed/prentice-2016/${n}_*.ipynb; done > $TMPDIR/d345.txt; for n in 2; do python3 $TMPDIR/dump.py executed/prentice-2016/${n}_*.ipynb; done > $TMPDIR/d2.txt; wc -c $TMPDIR/d*.txt; cat executed/prentice-2016/.clean-run.json executed/prentice-2016/result.json
```

```
total 85484
drwxr-xr-x 2 runner runner     4096 Dec 28 04:46 .
drwxr-xr-x 3 runner runner     4096 Dec 28 11:44 ..
-rw-r--r-- 1 runner runner 87524253 Dec 28 04:46 error_robust_mode_data.zip
33885 /tmp/claude-1001/d2.txt
58751 /tmp/claude-1001/d345.txt
92636 total
{
 "entry": "prentice-2016",
 "hash": "e8439bc166a2505ba6c479bafab36acdd6e6b6eff52d45b36704e70443ff170d",
 "finished": 1798456656,
 "results": [
  {
   "notebook": "1_movie_modes.ipynb",
   "ok": true,
   "seconds": 421,
   "sha256": "baa01139b9628cef89479893fd6e115d37058c7f4298102adbe523553629d08f"
  },
  {
   "notebook": "2_movie_performance.ipynb",
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
echo $TMPDIR; cp $TMPDIR/dump.py $TMPDIR/d.py; python3 $TMPDIR/dump.py executed/prentice-2016/3_number_of_modes.ipynb
```

```
/tmp/claude-1001
=== [0] markdown id=3-000 
# The best number of modes (Prentice et al. 2016)

Reproduces claims of Prentice JS, Marre O, Ioffe ML, Loback AR, Tkačik G, Berry MJ II (2016), *Error-Robust Modes of the Retinal Population Code*, PLoS Computational Biology 12(11), e1005148, [doi:10.1371/journal.pcbi.1005148](https://doi.org/10.1371/journal.pcbi.1005148), on the authors' data in Dryad, [DRYAD:1f1rc](https://doi.org/10.5061/dryad.1f1rc), version 1813 (one zip file, MD5 `f34c92b51f2abcc3ff965500176ff9fc`).

The paper cites no version, and 1813 is the only one published, so it is pinned. Dryad needs a token to download, so the registry stages the file, and the helper `treehmm.py` reads it in place. The claims file `claims/prentice-2016.yaml` was written from the text of the article and its supplement. The helper's docstrings say where each parameter comes from.

| Claim | Statement | Here |
|---|---|---|
| `fig2d-number-of-modes` | For the non-repeated natural movie, 70 modes maximize the 2-fold cross-validated likelihood, fewer than the 152 cells; the optimum is shallow, over roughly 30 to 100 modes. | tested |
| `fig9-checkerboard-50-modes` | The response to the white noise checkerboard (155 cells) is best described by 50 modes. | tested |
| `fig9-ln-model-6-modes` | Data simulated from linear-nonlinear models of the same cells, driven by the same checkerboard, are best described by only 6 modes, far fewer than the real data. | tested |
| `fig9-shuffled-1-mode` | When each cell's spike train is shuffled to remove all correlations, one mode fits best. | tested |

The other claims are in the entry's other notebooks.
=== [1] code id=3-001 []
import treehmm as th                 # first, as it limits the linear algebra to one thread
%matplotlib inline
import time
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/prentice-2016/4_modes_against_cells.ipynb; python3 $TMPDIR/dump.py executed/prentice-2016/2_movie_performance.ipynb
```

```
<persisted-output>
Output too large (40.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c5016cf1-0fe7-415c-a402-83532d854eab/tool-results/b9l02v2wn.txt

Preview (first 2KB):
=== [0] markdown id=4-000 
# Number of modes against number of cells (Prentice et al. 2016)

Reproduces claims of Prentice JS, Marre O, Ioffe ML, Loback AR, Tkačik G, Berry MJ II (2016), *Error-Robust Modes of the Retinal Population Code*, PLoS Computational Biology 12(11), e1005148, [doi:10.1371/journal.pcbi.1005148](https://doi.org/10.1371/journal.pcbi.1005148), on the authors' data in Dryad, [DRYAD:1f1rc](https://doi.org/10.5061/dryad.1f1rc), version 1813 (one zip file, MD5 `f34c92b51f2abcc3ff965500176ff9fc`).

The paper cites no version, and 1813 is the only one published, so it is pinned. Dryad needs a token to download, so the registry stages the file, and the helper `treehmm.py` reads it in place. The claims file `claims/prentice-2016.yaml` was written from the text of the article and its supplement. The helper's docstrings say where each parameter comes from.

| Claim | Statement | Here |
|---|---|---|
| `figs2-modes-against-cells` | The optimal number of modes grows approximately linearly with the number of cells, with a slope below one (0.63 modes per cell). | tested |

The other claims are in the entry's other notebooks.
=== [1] code id=4-001 []
import treehmm as th                 # first, as it limits the linear algebra to one thread
%matplotlib inline
import numpy as np
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/prentice-2016/5_receptive_fields.ipynb
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c5016cf1-0fe7-415c-a402-83532d854eab/tool-results/b2b5v5izu.txt

Preview (first 2KB):
=== [0] markdown id=5-000 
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
| `fig1
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/prentice-2016/1_movie_modes.ipynb > $TMPDIR/n1.txt; python3 $TMPDIR/dump.py executed/prentice-2016/6_repeats.ipynb > $TMPDIR/n6.txt; wc $TMPDIR/n1.txt $TMPDIR/n6.txt; head -c 28000 $TMPDIR/n1.txt
```

```
912  11298  78089 /tmp/claude-1001/n1.txt
   364   5152  33277 /tmp/claude-1001/n6.txt
  1276  16450 111366 total
=== [0] markdown id=1-000 
# Collective modes of the non-repeated movie (Prentice et al. 2016)

Reproduces claims of Prentice JS, Marre O, Ioffe ML, Loback AR, Tkačik G, Berry MJ II (2016), *Error-Robust Modes of the Retinal Population Code*, PLoS Computational Biology 12(11), e1005148, [doi:10.1371/journal.pcbi.1005148](https://doi.org/10.1371/journal.pcbi.1005148), on the authors' data in Dryad, [DRYAD:1f1rc](https://doi.org/10.5061/dryad.1f1rc), version 1813 (one zip file, MD5 `f34c92b51f2abcc3ff965500176ff9fc`).

The paper cites no version, and 1813 is the only one published, so it is pinned. Dryad needs a token to download, so the registry stages the file, and the helper `treehmm.py` reads it in place. The claims file `claims/prentice-2016.yaml` was written from the text of the article and its supplement. The helper's docstrings say where each parameter comes from.

| Claim | Statement | Here |
|---|---|---|
| `fig1-synchronous-bouts` | The population response to the non-repeated natural movie (152 cells) consists of rapidly fluctuating groups of about 10 neurons spiking together, interspersed with periods of relative quiescence. | tested |
| `fig1c-sharp-modes-at-high-count` | Periods of high population spike count generally correspond to well-defined modes (posterior probability of one mode near 1), while the posterior is smeared across several modes when the population is more quiescent. | tested |
| `fig3a-one-dominant-mode` | One mode has a much higher probability than the others, the one with the highest emission probability for the all-silent state; the remaining modes have roughly similar probability. | tested |
| `fig3b-active-modes-less-dense` | Modes with higher average spike count pack response space less densely than low-activity modes. | tested |
| `fig3c-entropy-increases-with-count` | The entropy of a mode's emission distribution inc
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 26000 $TMPDIR/d2.txt
```

```
=== [0] markdown id=2-000 
# How well the model predicts held-out movie data (Prentice et al. 2016)

Reproduces claims of Prentice JS, Marre O, Ioffe ML, Loback AR, Tkačik G, Berry MJ II (2016), *Error-Robust Modes of the Retinal Population Code*, PLoS Computational Biology 12(11), e1005148, [doi:10.1371/journal.pcbi.1005148](https://doi.org/10.1371/journal.pcbi.1005148), on the authors' data in Dryad, [DRYAD:1f1rc](https://doi.org/10.5061/dryad.1f1rc), version 1813 (one zip file, MD5 `f34c92b51f2abcc3ff965500176ff9fc`).

The paper cites no version, and 1813 is the only one published, so it is pinned. Dryad needs a token to download, so the registry stages the file, and the helper `treehmm.py` reads it in place. The claims file `claims/prentice-2016.yaml` was written from the text of the article and its supplement. The helper's docstrings say where each parameter comes from.

| Claim | Statement | Here |
|---|---|---|
| `fig6a-hmm-beats-k-pairwise` | The HMM has a higher held-out log-likelihood than the K-pairwise maximum entropy model. | tested |
| `fig6b-hmm-matches-reliable-interactions` | The HMM is as good as the reliable interactions model (count threshold 2) in reproducing the probabilities of words that occur at least twice. | tested |
| `fig7bc-moments-reproduced` | The model reproduces held-out low-order statistics; the coefficient of determination between predicted and measured values is 0.95 for pairwise correlations and 0.80 for triplet correlations. | tested |
| `fig7-tree-improves-moments` | The tree correlations in the emission distributions improve the predicted correlations over a model with independent emissions, which gives r2 of 0.92 for pairs and 0.74 for triplets. | tested |
| `fig7d-word-probabilities` | The model accurately predicts the held-out probabilities of individual population words. | tested |
| `fig7f-spike-count-distribution` | The model accurately predicts the held-out distribution of the population spike count, including its tail
[... 297 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +26000 $TMPDIR/d2.txt; python3 $TMPDIR/dump.py executed/prentice-2016/4_modes_against_cells.ipynb | tail -n +25
```

```
main["Pk"][:40:4]); print("shuffled: ", sh[:40:4])
with np.errstate(divide="ignore"):
    fig, ax = plt.subplots(figsize=(5, 3)); ax.semilogy(np.where(pk > 0, pk, np.nan), "o", ms=4, color="#335c81", label="test half"); ax.semilogy(np.where(main["Pk"] > 0, main["Pk"], np.nan), color="#c0692b", label="model"); ax.semilogy(np.where(sh > 0, sh, np.nan), "--", color="#777", label="cells shuffled"); ax.set(xlabel="k", ylabel="P(k)", xlim=(0, 60)); ax.legend(frameon=False); plt.show()
print("measured k above 60 (outside the axes):", int((B.sum(0) > 60).sum()), "bins")
--- out: seed +0 blocks: k seen 10 times or more: 24 values up to 23; model / measured 0.36 to 1.21, within a factor of 2 at 22 of them, lowest k outside 22; above the last of them: model 1.2e-04, measured 4.4e-04
seed +1000 blocks: k seen 10 times or more: 24 values up to 23; model / measured 0.44 to 1.05, within a factor of 2 at 23 of them, lowest k outside 23; above the last of them: model 1.9e-04, measured 3.8e-04
seed +2000 blocks: k seen 10 times or more: 23 values up to 22; model / measured 0.32 to 1.17, within a factor of 2 at 20 of them, lowest k outside 20; above the last of them: model 1.4e-04, measured 6.4e-04
seed +3000 blocks: k seen 10 times or more: 24 values up to 23; model / measured 0.47 to 1.21, within a factor of 2 at 23 of them, lowest k outside 23; above the last of them: model 2.3e-04, measured 4.7e-04
seed +4000 blocks: k seen 10 times or more: 24 values up to 23; model / measured 0.26 to 1.11, within a factor of 2 at 20 of them, lowest k outside 19; above the last of them: model 7.7e-05, measured 6.2e-04
seed +0 bins  : k seen 10 times or more: 23 values up to 22; model / measured 0.29 to 1.14, within a factor of 2 at 21 of them, lowest k outside 21; above the last of them: model 1.6e-04, measured 6.2e-04
k:         [0, 4, 8, 12, 16, 20, 24, 28, 32, 36]
measured:  [1.69688889e-01 9.12000000e-02 2.74000000e-02 8.02222222e-03
 2.20000000e-03 4.66666667e-04 8.88888889e-05 4.44444444e-0
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/prentice-2016/5_receptive_fields.ipynb | tail -n +28
```

**Agent calls Bash**

```bash
tail -c +28000 $TMPDIR/n1.txt | head -c 28000
```

```
rec = load_recording("white_noise_checkerboard")
cb = Checkerboard(rec)
Y = rec.X[:, cb.bins].T
sta = cb.triggered(Y)
N = len(sta)
=== [2] markdown id=5-002 
## Data check
=== [3] code id=5-003 ['sanity']
print(f"checkerboard: {N} cells, {rec.X.shape[1]} bins, {rec.nonrep.sum()} outside the {len(rec.begin)} repeats of {np.median(rec.end - rec.begin) / 1e4:.1f} s; {len(cb.bins)} of them have {LAGS} frames before them; frames {cb.S.shape[0]}")
n = Y.sum(0)
print(f"active bins per cell in the averages: {n.min()} to {n.max()}, median {np.median(n):.0f}; cells with fewer than 100: {(n < 100).sum()}")
stas = load_mat("white_noise_checkerboard/aux_data/stas.mat")["all_stas"]
btas = np.moveaxis(load_mat("white_noise_checkerboard/aux_data/hmm_btas.mat")["btas"].astype(float), 3, 1)
print("deposited averages: spike-triggered", stas.shape, stas.dtype, "(sums over stimuli); mode-triggered", btas.shape, "; summed over modes, frames", round(2 * btas.mean((1, 2, 3)).sum()), "against", len(cb.S), "deposited")
btas = btas / btas.mean((1, 2, 3), keepdims=True) - 1
lag = np.array([np.unravel_index(np.abs(k).argmax(), k.shape)[0] for k in sta])
print("lag of the largest value of each cell's average (frames before the bin):", np.bincount(lag))
--- out: checkerboard: 155 cells, 208665 bins, 104949 outside the 69 repeats of 30.0 s; 101793 of them have 30 frames before them; frames 123909
active bins per cell in the averages: 14 to 14809, median 940; cells with fewer than 100: 7
deposited averages: spike-triggered (40, 40, 30, 155) uint16 (sums over stimuli); mode-triggered (50, 30, 40, 40) ; summed over modes, frames 123905 against 123909 deposited
[... 277 more lines not kept]
```

```
k>=10": (p[k_ >= 10] > .9).mean(), "share>0.9, k<=2": (p[k_ <= 2] > .9).mean()}
_ = table(f, "median over bins of the maximum posterior")
--- out: median over bins of the maximum posterior
               k>=10        k>2       k<=2      k=1,2        k=0  share>0.9, k>=10  share>0.9, k<=2
start 0        0.999      0.975      0.795      0.843      0.697             0.914            0.356
start 1        0.999      0.971      0.782      0.839      0.662              0.89            0.335
start 2        0.999      0.973       0.79      0.842       0.68              0.89            0.344
start 3        0.999      0.973      0.785      0.839      0.684             0.907             0.34
start 4        0.999      0.974      0.803      0.843      0.721             0.902            0.359
75 iter        0.999      0.973      0.771      0.833      0.658             0.906            0.327
half               1      0.991       0.85      0.885      0.766             0.966            0.412
deposited      0.999      0.975      0.766      0.844      0.608             0.908            0.321

=== [25] markdown id=1-025 
**Result: reproduced.** The median of the largest posterior is 0.999 in bins with 10 or more spiking cells and 0.975 above two, against 0.795 in quiescent bins and 0.697 in silent ones. The five starts give the same picture (0.999, 0.971 to 0.975, 0.782 to 0.803).
=== [26] markdown id=1-026 
## fig3a-one-dominant-mode

> One mode has a much higher probability than the others, the one with the highest emission probability for the all-silent state; the remaining modes have roughly similar probability.
=== [27] code id=1-027 ['claim:fig3a-one-dominant-mode']
[... 313 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56000 $TMPDIR/n1.txt
```

```
median 2.70, largest 4.98; modes at 1.35 or more 1.00, 1.5 or more 1.00, above 2 0.94
deposited  ('pooled', 'pinv', 0)      smallest 1.74, median 2.36, largest 3.09; modes at 1.35 or more 1.00, 1.5 or more 1.00, above 2 0.86
deposited  ('mean', 'pinv', 0)        smallest 1.79, median 2.38, largest 3.12; modes at 1.35 or more 1.00, 1.5 or more 1.00, above 2 0.91

=== [56] markdown id=1-056 
**Result: reproduced.** The smallest nearest-neighbour d' is 1.58, the median 2.34, and 81% of modes are above 2. The five starts have smallest values of 1.58 to 1.85, and neither the standard deviation used nor the treatment of singular covariances matters.
=== [57] markdown id=1-057 
## fig8c-dprime-increases-with-count

> Nearest-neighbour discriminability increases slightly with the mode's average spike count.
=== [58] code id=1-058 ['claim:fig8c-dprime-increases-with-count']
for (n, c), v in nn.items():
    a = spearmanr(kbar[n], v)
    print(f"{n:10s} {str(c):26s} Spearman {a[0]:.2f}, p = {a[1]:.1e}; slope {np.polyfit(kbar[n], v, 1)[0]:.3f} d' per spike")
--- out: start 0    ('pooled', 'pinv', 0)      Spearman 0.66, p = 4.9e-10; slope 0.101 d' per spike
start 0    ('mean', 'pinv', 0)        Spearman 0.66, p = 4.6e-10; slope 0.093 d' per spike
start 0    ('pooled', 'ridge', 0.001) Spearman 0.66, p = 4.9e-10; slope 0.101 d' per spike
start 0    ('pooled', 'ridge', 0.1)   Spearman 0.66, p = 6.0e-10; slope 0.099 d' per spike
start 0    ('mean', 'ridge', 0.1)     Spearman 0.66, p = 7.3e-10; slope 0.091 d' per spike
start 1    ('pooled', 'pinv', 0)      Spearman 0.63, p = 3.8e-09; slope 0.094 d' per spike
[... 222 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/n6.txt | tail -n +25
```

```
from scipy.stats import mannwhitneyu, spearmanr
from treehmm import *

names = {"natural movie": ("repeated_natural_movie", 100), "moving bar": ("randomly_moving_bar", 30), "white noise": ("white_noise_checkerboard", 50)}
rec = {k: load_recording(v[0]) for k, v in names.items()}
med = lambda x: float(np.nanmedian(x))
=== [2] markdown id=6-002 
## Data check

That the listed repeats are aligned with the spikes is shown by the reproducibility of the population count: the correlation of the average count over odd repeats with that over even ones, as listed and with each repeat moved by a different random amount.
=== [3] code id=6-003 ['sanity']
for k, r in rec.items():
    c = r.X.sum(0)[r.rep_bins]
    g = np.random.default_rng(0)
    cs = np.array([np.roll(x, g.integers(100, r.n_rep_bins - 100)) for x in c])
    f = lambda c: np.corrcoef(c[::2].mean(0), c[1::2].mean(0))[0, 1]
    print(f"{k}: {r.X.shape[0]} cells, {len(r.rep_bins)} repeats of {r.n_rep_bins * .02:.1f} s, non-repeated {r.nonrep.sum() * .02 / 60:.1f} min in {segments(r.nonrep).sum()} stretches; mean count {r.X.sum(0).mean():.2f}; odd against even repeats r = {f(c):.3f}, moved {f(cs):.3f}")
--- out: natural movie: 170 cells, 73 repeats of 60.1 s, non-repeated 74.6 min in 74 stretches; mean count 4.57; odd against even repeats r = 0.988, moved 0.003
moving bar: 140 cells, 108 repeats of 60.1 s, non-repeated 102.4 min in 122 stretches; mean count 2.64; odd against even repeats r = 0.981, moved -0.033
white noise: 155 cells, 69 repeats of 30.0 s, non-repeated 35.0 min in 70 stretches; mean count 2.37; odd against even repeats r = 0.989, moved -0.022
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29000 $TMPDIR/n6.txt; pdftotext -layout paper/*.pdf $TMPDIR/supp.txt; grep -n -i -E "estimated via|error prop|root mean|smooth|ellipse|genetic|fitting proc" $TMPDIR/supp.txt; date -u; git status --short; ls schema* tools; grep -n -A25 verifications schema/*attempt* | head -80; ls -t attempts | head -3; grep -l "pilot-20" attempts/*.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls executed/prentice-2016/.venv/bin | head -30; grep -n "add_argument\|def " tools/entry.py | head -90; python3 -c "import pypdf" ; python3 -c "import fitz"; ls questions | head -3; head -50 questions/berg-2020.yaml; python3 - <<'E'
import json;s=json.load(open('schemas/attempt.schema.json'))
def f(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k in('verifications',): print(p,k,json.dumps(v,indent=1))
            f(v,p+'/'+k)
f(s)
E
```

```
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
debugpy-adapter
f2py
fonttools
ipython
ipython3
jsonschema
jupyter
jupyter-dejavu
jupyter-execute
jupyter-kernel
[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/time1.py <<'E'
import sys,time
sys.path.insert(0,'entries/prentice-2016')
import treehmm as th
from treehmm import *
th._one_thread()
c=load_recording("white_noise_checkerboard")
X=c.X[:,c.nonrep]; st=segments(c.nonrep)
fit(X[:,:2000],10,1,2,st[:2000])
for M in (25,60,130):
    t=time.time(); fit(X,M,1,5,st); print(M,(time.time()-t)/5,'s/iter on',X.shape[1],flush=True)
E
executed/prentice-2016/.venv/bin/python $TMPDIR/time1.py; date -u
```

**Agent calls Bash**

```bash
grep -n -i -E "partition|extremely close|standard deviation of 1 checker|dwell" paper/*.txt | cut -c1-900 | head -20; for a in attempts/arbabi-2023-01.yaml attempts/bakker-2025-01.yaml; do grep -n -A40 "^verifications" $a | cut -c1-300; done
```

```
25 0.11070222854614258 s/iter on 104949
60 0.25477046966552735 s/iter on 104949
130 0.7673613071441651 s/iter on 104949
Mon Dec 28 12:02:55 UTC 2026
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1005148.supp-pcbi.1005148.s001.pdf",
 "pages": "12-18"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 297,303p paper/*.txt; grep -n -i "white noise\|checkerboard" paper/*.txt | cut -c1-600 | tail -8; sed -n 596,690p tools/entry.py; grep -l "round 1\|by: verifier" attempts/*.yaml | head -3; for a in $(grep -l "^verifications" attempts/*.yaml | tail -2); do grep -n -A25 "^verifications" $a; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  uv venv -q $TMPDIR/pv && uv pip install -q --python $TMPDIR/pv/bin/python pypdf && $TMPDIR/pv/bin/python -c "
import pypdf,sys
r=pypdf.PdfReader('paper/10.1371-journal.pcbi.1005148.supp-pcbi.1005148.s001.pdf')
for i,p in enumerate(r.pages):
    if i>=9 or i<2: print('---',i+1); print(p.extract_text())
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 182,475p tools/entry.py | grep -n "tag\|output\|assumed\|README\|summary" | head -60
cat > $TMPDIR/time2.py <<'E'
import sys,time
sys.path.insert(0,'entries/prentice-2016')
import treehmm as th
from treehmm import *
th._one_thread()
m=load_recording("unique_natural_movie"); X=m.X
S6=seed_of("fig6a-hmm-beats-k-pairwise"); f=fold_ids(90000,2,np.random.default_rng(S6),"blocks"); A=X[:,f==0];B=X[:,f==1]
fit_kpairwise(A[:,:3000],1,8,500)
U,n,_=unique_words(B);fq=n/n.sum()
for steps in (100,400):
    t=time.time();K=fit_kpairwise(A,S6+200,steps,10000);print(steps,time.time()-t,'s',(fq*kpairwise_logp(K,U)).sum(),K['logp0'],flush=True)
c=load_recording("white_noise_checkerboard")
fit(c.X,130,1,1); 
for M in (50,130,200):
    t=time.time(); fit(c.X,M,1,3); print(M,(time.time()-t)/3,'s/iter whole',flush=True)
E
executed/prentice-2016/.venv/bin/python $TMPDIR/time2.py; date -u
```

```
56:        if any(c.cell_type == "code" and (c.get("outputs") or c.get("execution_count")) for c in nb.cells):
57:            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
58:        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
59:            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
194:                                    f"to the notebook and the README, and remove it from `findings`")
206:            # The code that shows a finding: a tagged cell of one of the entry's notebooks, as for an outcome. From
208:            shown, tag = f.get("notebook"), f.get("output")
209:            if bool(shown) != bool(tag):
211:                                    f"(`notebook` and `output`)")
214:                report.error(where, f"finding {n}: it is {f['severity']}; name the notebook and the tagged cell whose "
215:                                    f"output shows it (`notebook`, `output`)")
220:                elif shown in present and tag:
222:                    if not any(tag in c.metadata.get("tags", []) for c in cells):
223:                        report.error(where, f"finding {n}: no cell tagged {tag!r} in {shown}")
278:                             "and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)")
286:            tag = outcome.get("output")
287:            if notebook in present and tag:
289:                if not any(tag in c.metadata.get("tags", []) for c in nb.cells):
290:                    report.error(path.relative_to(ROOT), f"no cell tagged {tag!r} in {notebook}")
100 5.573671340942383 s -12.873657073145363 -1.8166466007360047
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/time3.py <<'E'
import sys,time
sys.path.insert(0,'entries/prentice-2016')
import treehmm as th
from treehmm import *
c=load_recording("white_noise_checkerboard")
th.DATA["n"]=c.X[:,c.nonrep]; st=segments(c.nonrep)
def j(q):
    t=time.time(); m=fit(th.DATA["n"],q["M"],1,16,st); t1=time.time()-t
    t=time.time(); m.hmm_loglik(th.DATA["n"],st); return round(t1/16,3), round(time.time()-t,2)
for w in (1,4):
    t=time.time(); r=run_jobs([dict(M=60)]*w+[dict(M=130)]*0,j,w); print(w,r,round(time.time()-t,1),flush=True)
E
executed/prentice-2016/.venv/bin/python $TMPDIR/time3.py; lscpu | grep -E "Model name|Thread|Core"
```

**Agent calls Bash**

```bash
cat claims/README.md 2>/dev/null | head -5; cat questions/README.md; head -30 questions/dana-2016.yaml; sed -n 330,400p tools/entry.py; wc -l attempts/prentice-2016-01.yaml; python3 -c "import yaml,ruamel" ; python3 -c "import nbformat;print('nbf')"
```

```
1 [(0.222, 1.79)] 5.4
4 [(0.418, 0.28), (0.426, 0.27), (0.429, 0.21), (0.429, 0.26)] 7.2
Model name:                              AMD EPYC 9V74 80-Core Processor
Thread(s) per core:                      2
Core(s) per socket:                      2
```

```
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
# Questions from attempt dana-2016-01 (author revision after verifier round 1, 2026-11-13) about the
# claims file claims/dana-2016.yaml. Asked under docs/protocol.md, Author, step 1.6, and "Hand over
# for verification". The attempt tested or blocked the claims as the file has them.
dataset: crcns:cai-2
paper: doi:10.7554/elife.12727
questions:
- claim: culture-jrcamp1-dynamic-range
  asked: 2026-11-13
  question: The claim is marked `data` set to `dataset` and so is blocked as data missing, and the header says
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/prof.py <<'E'
import sys,time
sys.path.insert(0,'entries/prentice-2016')
import treehmm as th
from treehmm import *
from treehmm import _log_emission,_estep_fast,_start,_trees
th._one_thread()
c=load_recording("white_noise_checkerboard")
X=c.X[:,c.nonrep]; st=segments(c.nonrep)
for M in (20,60):
    m=fit(X,M,1,12,st); p,i=csr(X)
    for _ in range(2):
        t=time.time(); lq=_log_emission(p,i,m.G,m.h,m.par,m.J); a=time.time()-t
        t=time.time(); r=_estep_fast(lq,m.A,m.w0,st,p,i,len(X),True); b=time.time()-t
        t=time.time(); r0=_estep_fast(lq,m.A,m.w0,st,p[:1].repeat(len(p)),i,len(X),False); b0=time.time()-t
        C=r[6]/r[3][:,None,None]; mm=np.clip(r[5]/r[3][:,None],1e-100,1-1e-10)
        t=time.time(); _trees(mm,C,.002,True); d=time.time()-t
    print(M,'emission',round(a,3),'estep',round(b,3),'estep without sums',round(b0,3),'trees',round(d,3))
E
executed/prentice-2016/.venv/bin/python $TMPDIR/prof.py
```

```
20 emission 0.012 estep 0.064 estep without sums 0.046 trees 0.002
60 emission 0.018 estep 0.197 estep without sums 0.115 trees 0.004
```

**Agent calls Bash**

```bash
cp entries/prentice-2016/treehmm.py $TMPDIR/treehmm_old.py
python3 - <<'E'
p='entries/prentice-2016/treehmm.py'
s=open(p).read()
old=s[s.index("    S1 = np.zeros((M, N))\n    S2 = np.zeros((M if want_pairs else 1, N, N))\n    for t in range(T):\n        for m in range(M):\n            p = post[t, m]\n            if p > 1e-8:"):s.index("    return ll / T, post, xi, w, n0, S1, S2\n\n\n@njit(cache=True)\ndef _find")]
new='''    S1 = np.zeros((M, N))
    S2 = np.zeros((M if want_pairs else 1, N, N))
    postT = post.T.copy()                                          # mode by mode, so that one mode's sums stay in the cache
    for m in range(M):
        for t in range(T):
            p = postT[m, t]
            if p > 1e-8:
                for q in range(ptr[t], ptr[t + 1]):
                    i = idx[q]
                    S1[m, i] += p
                    if want_pairs:
                        for r2 in range(ptr[t], q):
                            S2[m, i, idx[r2]] += p
'''
s=s.replace(old,new); open(p,'w').write(s)
E
cat > $TMPDIR/cmp.py <<'E'
import sys,time
sys.path.insert(0,'entries/prentice-2016'); sys.path.insert(1,sys.argv[1])
import treehmm as new, treehmm_old as old, numpy as np
new._one_thread()
c=new.load_recording("white_noise_checkerboard"); X=c.X[:,c.nonrep]; st=new.segments(c.nonrep)
for M in (20,60):
    for f in (new,old): f.fit(X[:,:3000],5,1,2,st[:3000])
    t=time.time(); a=new.fit(X,M,1,12,st); ta=time.time()-t
    t=time.time(); b=old.fit(X,M,1,12,st); tb=time.time()-t
    print(M,round(ta,2),round(tb,2),'identical',np.array_equal(a.m,b.m),np.array_equal(a.A,b.A),np.array_equal(a.Cedge,b.Cedge),np.array_equal(a.trace,b.trace))
E
executed/prentice-2016/.venv/bin/python $TMPDIR/cmp.py $TMPDIR; executed/prentice-2016/.venv/bin/python $TMPDIR/time3.py
```

```
20 1.09 0.98 identical True True True True
60 3.06 2.79 identical True True True True
1 [(0.256, 1.96)] 6.1
4 [(0.422, 0.17), (0.422, 0.17), (0.409, 0.19), (0.399, 0.24)] 7.0
```

**Agent**

The swap gives identical results but no speed-up, so I'm reverting it and trimming the grids instead. The whole clean run has to fit within one two-hour command. Now I'm writing the helper changes.

**Agent calls Bash**

```bash
cp $TMPDIR/treehmm_old.py entries/prentice-2016/treehmm.py
python3 - <<'E'
p='entries/prentice-2016/treehmm.py'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep('''    m = fit(Xa, job["M"], job["seed"], job["iters"], sa, tree=job.get("tree", True), snapshots=job.get("snapshots", ()))
''','''    half = job["iters"] // 2                               # the claims file asks for the result at half the iterations
    m = fit(Xa, job["M"], job["seed"], job["iters"], sa, tree=job.get("tree", True), snapshots=(half, *job.get("snapshots", ())))
''')
rep('''        out["hmm"], out["mix"] = m.hmm_loglik(Xb, sb), m.log_word(Xb).mean()
''','''        for q, end in ((m, ""), (m.snap[half], "_half")):
            out["hmm" + end], out["mix" + end] = q.hmm_loglik(Xb, sb), q.log_word(Xb).mean()
''')
rep('''def fit_job(job):
''','''def fold_ids_repeats(rec, k, rng):
    """Folds of a recording with repeats that keep the repeats together: the clip is cut in k equal pieces, each given
    to one fold in all its repeats, and the non-repeated bins are assigned in 10 s blocks. No test word then has its
    other repeats in the training data. Not in the paper; a control for the leak of ordinary folds."""
    f = fold_ids(len(rec.nonrep), k, rng, "blocks")
    piece = rng.permutation(k)[np.arange(rec.n_rep_bins) * k // rec.n_rep_bins]
    for a, b in zip(rec.all_begin // BIN, rec.all_end // BIN + 1):
        b = min(b, len(f))
        f[a:b] = piece[np.minimum(np.arange(b - a), rec.n_rep_bins - 1)]
    return f


def fit_job(job):
''')
rep('''def cv_jobs(data, T, Ms, k, how, seed, iters, start=None, folds=None, **more):
    """The jobs of one k-fold cross-validation over Ms (the same folds and start for every M)."""
    f = fold_ids(T, k, np.random.default_rng(seed), how)
''','''def cv_jobs(data, T, Ms, k, how, seed, iters, start=None, folds=None, ids=None, **more):
    """The jobs of one k-fold cross-validation over Ms (the same folds and start for every M). ids: the fold of each bin,
    when it is not one of the two of fold_ids."""
    f = fold_ids(T, k, np.random.default_rng(seed), how) if ids is None else ids
''')
rep('''def cv_table(res, key):
''','''def report(res, label, sd=False, half=True):
    """Print the average over folds of the test log-likelihood less its maximum over M, for both likelihoods, and the
    best M at half the iterations. Returns, for each likelihood, (Ms, average, standard deviation over folds)."""
    out = {}
    for key, nm in (("hmm", "(a) full HMM"), ("mix", "(b) mixture ")):
        Ms, L = cv_table(res, key)
        D = L - L.max(1, keepdims=True)
        m, s = D.mean(0), D.std(0)
        best = m.argmax()
        plateau = Ms[m >= m[best] - max(s[best], 1e-12)]
        h = cv_table(res, key + "_half")[1]
        print(f"{label:22s} {nm}: best M {Ms[best]:3d} | " + "  ".join(f"{a}: {b:.4f}" for a, b in zip(Ms, m))
              + (f" | per fold {Ms[L.argmax(1)]} | within 1 sd ({s[best]:.4f}): {plateau.min()} to {plateau.max()}" if sd else "")
              + (f" | at half the iterations: {Ms[(h - h.max(1, keepdims=True)).mean(0).argmax()]}" if half else ""))
        out[key] = (Ms, m, s)
    return out


def cv_table(res, key):
''')
rep('''    def triggered(self, W):
''','''    def filtered(self, k, t):
        """The stimulus (+1 / -1) filtered in time by t (one weight per lag) before each of the bins k: len(k) x 1600.
        Its average over a mode's bins is the spatial part of the mode's average for that temporal profile."""
        Z = np.zeros((len(k), 1600), np.float32)
        for l in range(LAGS):
            Z += np.float32(t[l]) * (self.S[self.frame[k] - l].astype(np.float32) * 2 - 1)
        return Z

    def triggered(self, W):
''')
rep('''    their energy''' if False else '''    r.nonrep = np.ones(n, bool)
''','''    r.nonrep = np.ones(n, bool)
''')
rep('''def segments(mask):
''','''def aligned_repeats(r):
    """repeats x cells x bins, binned from each repeat's own first sample. In r.rep_bins the repeats are cut from one
    20 ms grid over the whole recording, so that their onsets can differ by up to one bin."""
    return np.array([words(r.trains, b, r.n_rep_bins) for b in r.begin[:len(r.rep_bins)]])


def segments(mask):
''')
open(p,'w').write(s)

p='entries/prentice-2016/rf.py'
s=open(p).read()
rep('''MSE (J'J)^-1, a standard choice as the paper only says "estimated via our fitting procedure".
"""
''','''MSE (J'J)^-1, as the paper says "estimated via our fitting procedure" (3.b, after Eq. 39) and fits by ordinary least squares,
and as it takes the points of a smoothed field as independent with one noise variance (3.a.1, Eq. 35). The points are
not independent after the smoothing and the interpolation, so this error is several times too small. `bootstrap` gives
the sampling error of the radius without that assumption; it is not the paper's method and is shown as a second reading.
"""
''')
s+='''

def bootstrap(job):
    """Standard deviation of a mode's radius over resamples of the mode's visits (runs of consecutive bins), drawn with
    replacement. The temporal profile is held at that of the whole average. job: name, board, k (positions of the mode's bins in
    board.bins), time, seed, n (resamples), kernel."""
    import treehmm as th
    k, kern = job["k"], job.get("kernel", "3x3")
    board = th.DATA[job["board"]]
    Z = board.filtered(k, job["time"])
    cut = np.flatnonzero(np.r_[True, np.diff(board.bins[k]) > 1])
    S, n = np.add.reduceat(Z, cut, axis=0), np.diff(np.r_[cut, len(k)])
    rng = np.random.default_rng(job["seed"])
    r = []
    for _ in range(job["n"]):
        w = np.bincount(rng.integers(len(cut), size=len(cut)), minlength=len(cut)).astype(np.float32)
        x = (w @ S / (w @ n)).reshape(40, 40, order="F")
        r.append(_quick_radius(x, kern, rng))
    return dict(name=job["name"], radii=np.array(r), visits=len(cut))


def _quick_radius(space, kernel, rng, starts=3):
    """Radius (um) of the single Gaussian fitted to one spatial field."""
    w = window(space, kernel)[0]
    ok = np.isfinite(w)
    p = _fit(w[ok], xx[ok], yy[ok], 1, starts, rng)[0]
    return _radius(*p[3:6]) / 4 * UM


def error_check(job):
    """Known fields (a Gaussian of `sigma` checks and height 1) with independent noise of sd `noise` on each check, put
    through the analysis `n` times. Returns the radii and the errors that characterize gives for them."""
    rng = np.random.default_rng(job["seed"])
    r, c = np.mgrid[0:40, 0:40]
    out = []
    for i in range(job["n"]):
        x = np.exp(-((r - 20) ** 2 + (c - 20) ** 2) / 2 / job["sigma"] ** 2) + rng.normal(0, job["noise"], (40, 40))
        q = characterize(dict(name=i, K=np.outer([0.0, 1.0, 0.5], x.ravel()).reshape(3, 40, 40), seed=i, starts=3, kernel=job["kernel"]))
        out.append((q["radius"], q["radius_sd"]))
    return np.array(out).T
'''
open(p,'w').write(s)
E
git diff --stat
cat > $TMPDIR/t_rf.py <<'E'
import sys,time
sys.path.insert(0,'entries/prentice-2016')
import treehmm as th, rf
from treehmm import *
th._one_thread()
rec=load_recording("white_noise_checkerboard"); cb=th.DATA["b"]=Checkerboard(rec)
Y=rec.X[:,cb.bins].T
# use a cell's active bins as a stand-in for a mode
o=np.argsort(-Y.sum(0))[40]; k=np.flatnonzero(Y[:,o]); K=cb.triggered(Y[:,[o]])[0]
t,x=rf.separable(K); z=cb.filtered(k,t).mean(0).reshape(40,40,order="F")
print("filtered mean equals the spatial part:", np.abs(z-x).max(), np.abs(x).max(), len(k))
q=rf.characterize(dict(name=0,K=K,seed=1,starts=10))
s=time.time(); b=rf.bootstrap(dict(name=0,board="b",k=k,time=t,seed=1,n=40)); print(q["radius"],q["radius_sd"],b["radii"].mean(),b["radii"].std(),b["visits"],time.time()-s)
s=time.time(); e=rf.error_check(dict(seed=1,n=30,sigma=1.2,noise=.05,kernel="3x3")); print("synthetic scatter",e[0].std(),"reported",np.median(e[1]),time.time()-s)
f=fold_ids_repeats(rec,10,np.random.default_rng(0)); print(np.bincount(f), all((f[rec.rep_bins]==f[rec.rep_bins[0]]).all(0)[1:-1]))
E
executed/prentice-2016/.venv/bin/python $TMPDIR/t_rf.py
```

```
entries/prentice-2016/rf.py      |  45 ++-
 entries/prentice-2016/treehmm.py |  57 +++-
 tools/build_site.py              | 645 ++++++++++++++++++++++++++++-----------
 tools/site_assets/app.css        |  38 ++-
 tools/site_assets/list.js        |  31 +-
 5 files changed, 611 insertions(+), 205 deletions(-)
filtered mean equals the spatial part: 1.7881393e-07 0.7396975 1972
151.7704173698749 1.0010204040055564 150.31049856698326 3.5747277414094594 1633 0.4864068031311035
synthetic scatter 4.371490007142506 reported 0.41543087986740435 0.22930431365966797
[21937 22153 20790 18432 20478 22576 21211 20329 18444 22315] True
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
import nbformat, copy
D='entries/prentice-2016/'
def load(n): return nbformat.read(D+n,4)
def save(nb,n): nbformat.write(nb,D+n)
def cell(nb,i): return next(c for c in nb.cells if c.get('id')==i)
def idx(nb,i): return next(k for k,c in enumerate(nb.cells) if c.get('id')==i)
def rep(c,a,b,n=1):
    assert c.source.count(a)==n,(c.id,c.source.count(a),a); c.source=c.source.replace(a,b)
def code(id,src,tags=None):
    c=nbformat.v4.new_code_cell(src); c.id=id; c.metadata['tags']=tags or []; return c
def md(id,src):
    c=nbformat.v4.new_markdown_cell(src); c.id=id; return c

# ---------------- 3: Figure 9, and 7: the movie and the whole checkerboard recording
nb=load('3_number_of_modes.ipynb'); n7=copy.deepcopy(nb)
fig2=[cell(nb,f'3-00{k}') for k in (4,5,6)]
nb.cells=[c for c in nb.cells if c.id not in('3-004','3-005','3-006')]
c=cell(nb,'3-001'); rep(c,'movie = load_recording("unique_natural_movie")\n','')
c=cell(nb,'3-003'); rep(c,'print(f"recording (1), non-repeated movie: {movie.X.shape[0]} cells x {movie.X.shape[1]} bins")\n','')
c=cell(nb,'3-008')
c.source='''th.DATA["nonrep"] = check.X[:, check.nonrep]
S9 = seed_of("fig9-checkerboard-50-modes"); st = segments(check.nonrep); Tn = len(st)
grid = [1, 20, 40, 50, 55, 60, 65, 70, 85]
real = report(run_jobs(cv_jobs("nonrep", Tn, grid, 10, "blocks", S9, 100, st)), "non-repeated", True)
report(run_jobs(cv_jobs("nonrep", Tn, [40, 50, 60, 70, 85], 10, "bins", S9, 100, folds=[0, 1])), "single bins, 2 folds", True)
more = []
for s in range(1, 5):
    more += [j | dict(name=f"seed +{1000 * s}") for j in cv_jobs("nonrep", Tn, [40, 60, 70, 85], 10, "blocks", S9 + 1000 * s, 100, st, folds=[0])]
more = run_jobs(more)
print("one fold of a new division for each further seed:")
for s in range(1, 5):
    report([r for r in more if r["name"] == f"seed +{1000 * s}"], f"seed +{1000 * s}")
print(f"[{(time.time() - clock) / 60:.0f} min]")'''
c=cell(nb,'3-011')
rep(c,'[1, 3, 6, 10, 15, 20, 30, 50], 10, "blocks", SL, 100, stl)), "LN", True)','[1, 3, 6, 10, 15, 20, 25, 30, 50], 10, "blocks", SL, 100, stl)), "LN", True)\nreport(run_jobs(cv_jobs("LN0", len(stl), [6, 15, 20, 25, 30], 10, "bins", SL, 100, folds=[0, 1])), "LN, single bins, 2 folds", True)\nfor key, nm in (("hmm", "full HMM"), ("mix", "mixture")):\n    a, b = (int(q[key][0][q[key][1].argmax()]) for q in (ln, real))\n    print(f"{nm}: best M for the LN data {a}, for the real data {b}; less than half of it: {a < b / 2}")')
c=cell(nb,'3-014')
rep(c,'for s in range(1, 5):\n    jobs +=','jobs += [j | dict(name="single bins, 2 folds") for j in cv_jobs("sh0", Tn, [1, 2, 5], 10, "bins", SS, 100, folds=[0, 1])]\nfor s in range(1, 5):\n    jobs +=')
save(nb,'3_number_of_modes.ipynb')

n7.cells=[c for c in n7.cells if c.id in('3-000','3-001','3-002','3-003','3-004','3-005','3-006','3-016')]
for k,c in enumerate(n7.cells): c.id='7'+c.id[1:]
rep(cell(n7,'7-001'),'board = Checkerboard(check)\n','')
cell(n7,'7-003').source='''print(f"recording (1), non-repeated movie: {movie.X.shape[0]} cells x {movie.X.shape[1]} bins")
print(f"recording (4), checkerboard: {check.X.shape[0]} cells x {check.X.shape[1]} bins, {(~check.nonrep).sum()} of them in the {len(check.begin)} repeats of {check.n_rep_bins} bins")'''
c=cell(n7,'7-005')
i0=c.source.index('def report('); i1=c.source.index('curves = ')
c.source=c.source[:i0]+c.source[i1:]
rep(c,'[10, 20, 30, 40, 50, 60, 70, 100], 2, "blocks", S, 150)','[10, 20, 30, 40, 50, 60, 70, 100, 160], 2, "blocks", S, 150)')
rep(c,'blocks, seed +{1000 * s}") for j','blocks, seed +{1000 * s}") for j')
new=[md('7-007','''## The checkerboard's whole recording (fig9-checkerboard-50-modes, the reading listed first)

The outcome of `fig9-checkerboard-50-modes` is in `3_number_of_modes.ipynb`, on the non-repeated stimulation. The whole recording repeats one 30 s clip 69 times. With ordinary folds each test word of the clip has up to 68 other repeats in the training data. It is run here with (1) ordinary folds of 10 s blocks, one of ten, on a grid up to 200 modes, and (2) folds that keep the repeats together: the clip is cut in ten pieces, and all repeats of a piece go to the same fold. Four of these ten folds are run, for time.'''),
code('7-008','''th.DATA["whole"] = check.X
S9 = seed_of("fig9-checkerboard-50-modes"); Tw = check.X.shape[1]
report(run_jobs(cv_jobs("whole", Tw, [50, 70, 100, 130, 200], 10, "blocks", S9, 100, folds=[0])), "(1) ordinary, 1 fold", True)
ids = fold_ids_repeats(check, 10, np.random.default_rng(S9 + 2))
print("repeats kept together: bins per fold", np.bincount(ids), "; every repeat has the same fold at the same clip time in", f"{(ids[check.rep_bins] == ids[check.rep_bins[0]]).all(0).mean():.3f}", "of the clip")
together = run_jobs(cv_jobs("whole", Tw, [30, 50, 70, 100, 130], 10, "blocks", S9, 100, folds=[0, 1, 2, 3], ids=ids))
report(together, "(2) together, 4 folds", True)
print(f"[{(time.time() - clock) / 60:.0f} min]")''',['whole-recording']),
md('7-009','CONCLUSION')]
k=idx(n7,'7-006')+1; n7.cells[k:k]=new
save(n7,'7_movie_and_whole_checkerboard.ipynb')

# ---------------- 4
nb=load('4_modes_against_cells.ipynb'); c=cell(nb,'4-005')
rep(c,'sizes, grid, reps = [30, 60, 90, 120, 150], [5, 10, 20, 30, 40, 55, 75], 2','sizes, grid, reps = [30, 60, 90, 120, 150], [5, 10, 20, 30, 40, 55, 75], 2\nwide = grid + [100, 130]                              # the small sets, whose likelihood is still flat at 75 modes')
rep(c,'T, grid, 2, "blocks"','T, wide if n <= 90 else grid, 2, "blocks"')
rep(c,'print(f"  repetition {r}, {n:3d} cells: best M {Ms[m.argmax()]:3d} | " + "  ".join(f"{a}: {b:.4f}" for a, b in zip(Ms, m - m.max())))','h = cv_table([q for q in res if q["name"] == (r, n)], key + "_half")[1].mean(0); H[r, i] = Ms[h.argmax()]\n            print(f"  repetition {r}, {n:3d} cells: best M {Ms[m.argmax()]:3d} | " + "  ".join(f"{a}: {b:.4f}" for a, b in zip(Ms, m - m.max())) + f" | at 50 iterations: {Ms[h.argmax()]}")')
rep(c,'    B = np.zeros((reps, len(sizes)))\n','    B, H = np.zeros((2, reps, len(sizes)))\n')
rep(c,'for b in B]}")','for b in B]}; slope at 50 iterations {np.polyfit(sizes, H.mean(0), 1)[0]:.3f}")')
new=[md('4-008','''### The other recordings with at least 150 cells

The criterion also names these. For time, one repetition with three sizes and a coarse grid: the checkerboard (155 cells) and the movie with repeats (170 cells), each on its non-repeated part, the latter on its first 90,000 bins.'''),
code('4-009','''for name in ("white_noise_checkerboard", "repeated_natural_movie"):
    q = load_recording(name); t = np.flatnonzero(q.nonrep)[:90000]
    th.DATA[name] = q.X[:, t]; st = np.r_[True, np.diff(t) > 1]
    order = np.random.default_rng(S).permutation(len(q.X)); jobs = []
    for n in (30, 90, 150):
        jobs += [j | dict(name=n, cells=np.sort(order[:n])) for j in cv_jobs(name, len(t), [20, 40, 75, 130], 2, "blocks", S + 1, 100, st)]
    out = run_jobs(jobs)
    for key, nm in (("hmm", "full HMM"), ("mix", "stationary mixture")):
        y = []
        for n in (30, 90, 150):
            Ms, L = cv_table([r for r in out if r["name"] == n], key); m = L.mean(0); y.append(Ms[m.argmax()])
            print(f"{name}, {nm}, {n:3d} cells: best M {y[-1]:3d} | " + "  ".join(f"{a}: {b:.4f}" for a, b in zip(Ms, m - m.max())))
        print(f"  slope {np.polyfit((30, 90, 150), y, 1)[0]:.3f} modes per cell")''',['other-recordings'])]
k=idx(nb,'4-005')+1; nb.cells[k:k]=new
save(nb,'4_modes_against_cells.ipynb')

# ---------------- 2
nb=load('2_movie_performance.ipynb'); c=cell(nb,'2-005')
rep(c,'150, segments(f == 0) if how == "blocks" else None)','150, segments(f == 0) if how == "blocks" else None, snapshots=(75,))')
rep(c,'(("HMM", m.log_word(U)), ("KP"','(("HMM", m.log_word(U)), ("HMM75", m.snap[75].log_word(U)), ("KP"')
c=cell(nb,'2-007')
rep(c,'show("all", ("HMM", "KP"))','show("all", ("HMM", "HMM75", "KP"))')
c.source+='''
    d = v["HMM75"] - v["KP"]
    print(f"         HMM at 75 iterations minus K-pairwise: median {np.median(d):.4f}, {d.min():.4f} to {d.max():.4f}; HMM higher in {(d > 0).sum()} of {len(d)} splits")'''
new=code('2-028','''# does the order depend on how far the K-pairwise fit has run? Three of the splits, 100 to 1600 steps (400 above)
def steps_job(job):
    s, n_steps = job["split"], job["steps"]
    f = fold_ids(T, 2, np.random.default_rng(S6 + s), "blocks"); A, B = X[:, f == 0], X[:, f == 1]
    K = fit_kpairwise(A, S6 + 200 + s, n_steps, 10000)
    (Ub, nb, _), (Ua, na, _) = unique_words(B), unique_words(A)
    mt, pt, Pt = K["target"]; iu = np.triu_indices(N, 1)
    return dict(test=(nb / nb.sum() * kpairwise_logp(K, Ub)).sum(), train=(na / na.sum() * kpairwise_logp(K, Ua)).sum(), means=np.sqrt(np.mean((K["mean"] - mt) ** 2 / (mt / A.shape[1]))),
                pairs=np.sqrt(np.mean((K["pair"][iu] - pt[iu]) ** 2 / (pt[iu] / A.shape[1]))), err=K["p0"].std() / np.sqrt(20) / np.exp(K["logp0"]))
grid = [(s, n) for s in range(3) for n in (100, 200, 400, 800, 1600)]
conv = dict(zip(grid, run_jobs([dict(split=s, steps=n, M=n) for s, n in grid], steps_job)))
for (s, n), r in conv.items():
    h = next(q["HMM", "all"] for q in splits if q["how"] == "blocks" and q["split"] == s)
    print(f"split {s}, {n:4d} steps: test {r['test']:.4f}, HMM minus K-pairwise {h - r['test']:+.4f}; training {r['train']:.4f}; constraint errors: means {r['means']:.2f}, pairs {r['pairs']:.2f}; error of the normalization {r['err']:.4f} nats")''',['kpairwise-convergence'])
nb.cells.insert(idx(nb,'2-007')+1,new)
c=cell(nb,'2-013')
rep(c,'m = fit(A, job["M"], job["seed"] + 1, 150,','m = fit(A, job["M"], job["seed"] + 1, job.get("iters", 150),')
rep(c,'dict(mean=(mean, s / n), Pk=Pk / 2e6)','dict(iters=job.get("iters", 150), mean=(mean, s / n), Pk=Pk / 2e6)')
rep(c,'mom = run_jobs(jobs, moments_job, workers=4)\nmain = mom[0]','jobs += [dict(seed=S7, how="blocks", tree=t, M=70, iters=75, keep=t) for t in (True, False)]\nmom = run_jobs(jobs, moments_job, workers=4)\nmain, at75 = mom[0], mom[-2]\nlabel = lambda r: f"+{r[\'seed\'] - S7}" + ("" if r["iters"] == 150 else ", 75 iter")')
c=cell(nb,'2-015')
rep(c,'print("seed   split','print("seed          split')
rep(c,'''print(f"+{r['seed'] - S7:<5d} {r['how']:6s}''','''print(f"{label(r):13s} {r['how']:6s}''')
rep(c,'''print(f"  +{r['seed'] - S7} {r['how']}: pairs''','''print(f"  {label(r)} {r['how']}: pairs''')
c=cell(nb,'2-019')
c.source+='''
lp75 = at75["model"].log_word(U[:, z]); p75 = np.exp(lp75)
print(f"at 75 iterations: inside (a) {((c >= binom.ppf(.025, nB, p75)) & (c <= binom.ppf(.975, nB, p75))).mean():.3f}; Pearson {np.corrcoef(lp75, np.log(c))[0, 1]:.3f}; median ratio {np.exp(np.median(lp75 - np.log(c / nB))):.3f}")'''
c=cell(nb,'2-022'); rep(c,'''print(f"seed +{r['seed'] - S7} {r['how']:6s}:''','''print(f"seed {label(r)} {r['how']:6s}:''')
c=cell(nb,'2-025'); rep(c,"if r['tree'] and r['how'] == 'blocks'","if r['tree'] and r['how'] == 'blocks' and r['iters'] == 150",2)
c.source+='''
l75 = at75["model"].log_word(U[:, one])
print(f"at 75 iterations: (1) median model probability of words seen once {np.exp(np.median(l75)):.2e}; (2) pairs {at75['pair'][4]:.2e}, triplets {at75['triplet'][4]:.2e}")'''
save(nb,'2_movie_performance.ipynb')

# ---------------- 5
nb=load('5_receptive_fields.ipynb'); c=cell(nb,'5-008')
rep(c,'models = {r["name"]: r["model"] for r in run_jobs(jobs)}\nmta, used = {}, {}','models = {r["name"]: r["model"] for r in run_jobs(jobs)}\nmodels["50 iter"] = models["start 0"].snap[50]\nmta, used, vit = {}, {}, {}')
rep(c,'    v = m.viterbi(rec.X)[cb.bins]\n','    v = vit[nm] = m.viterbi(rec.X)[cb.bins]\n')
new=[md('5-027','''### The error of the radius

The classes rest on the error of each mode's radius. The paper propagates "the variances for L11 and L21, respectively, estimated via our fitting procedure" (Supplement 3.b, Eq. 39), from an ordinary least-squares fit, and elsewhere takes each point of the smoothed field as "independently distributed according to a normal distribution with the same noise variance" (Supplement 3.a.1, Eq. 35). The variances used here to decide, MSE (J'J)^-1, follow that text. After smoothing and fourfold interpolation neighbouring points are not independent, so this error is too small. The next cell shows by how much on known fields, and computes a second error that does not assume it: the standard deviation of the radius when the mode's visits are drawn again with replacement (100 times, 50 for the further starts). It is not the paper's method, and every result below is given under both.'''),
code('5-028','''for sig, noise in ((1.2, .05), (1.2, .1), (1.6, .05)):
    for kern in ("3x3", "full"):
        r_, s_ = rf.error_check(dict(seed=S + 9, n=200, sigma=sig, noise=noise, kernel=kern))
        print(f"known field, sd {sig} checks, noise {noise} of the peak, kernel {kern:4s}: radius {np.median(r_):.0f} um (without smoothing {np.sqrt(5.991) * sig * rf.UM:.0f}), true scatter {r_.std():.1f} um, error by the formula {np.median(s_):.2f} um")
th.DATA["board"] = cb
runs = [(nm, kern) for kern in ("3x3", "full") for nm in models if (nm, kern) in R]
jobs = [dict(name=(nm, kern, i), board="board", k=np.flatnonzero(vit[nm] == i), time=R[nm, kern][i]["time"], seed=S + 1000 + i, n=100 if (nm, kern) == ("start 0", "3x3") else 50, kernel=kern) for nm, kern in runs for i in range(50)]
B = {}
for r in run_jobs(jobs, rf.bootstrap):
    B.setdefault(r["name"][:2], []).append(r["radii"].std())
for q in runs:
    b, f = np.array(B[q]), get(q, "radius_sd")
    print(f"{q[0]:8s} {q[1]:4s}: error of the mode radius (um), median: formula {np.median(f):.2f}, bootstrap {np.median(b):.2f} (quartiles {np.percentile(b, 25):.2f} to {np.percentile(b, 75):.2f}); median ratio {np.median(b / f):.1f}")''',['radius-error'])]
k=idx(nb,'5-008')+1; nb.cells[k:k]=new
c=cell(nb,'5-010')
rep(c,'r, s = get((nm, kern), "radius"), get((nm, kern), sd)','r, s = get((nm, kern), "radius"), np.array(B[nm, kern]) if sd == "bootstrap" else get((nm, kern), sd)')
rep(c,'runs = [(nm, kern) for kern in ("3x3", "full") for nm in models if (nm, kern) in R]\n','')
a=c.source.index('C = {}\n'); b=c.source.index('c = classify("start 0", "3x3", 2, "radius_sd3")')
c.source=c.source[:a]+'''C = {}
errors = ("formula", "bootstrap")
for err in errors:
    print(f"error of the radius by {err}:")
    for nm, kern in runs:
        for th_ in (2, 1):
            c = C[nm, kern, th_, err] = classify(nm, kern, th_, "radius_sd" if err == "formula" else err)
            print(f"  {nm:8s} kernel {kern:4s} {th_} sd:  " + ", ".join(f"{k} {c[k].sum()}" for k in kinds))
'''+c.source[b:]
rep(c,'c = C["start 0", "3x3", 2]','c = C["start 0", "3x3", 2, "formula"]')
c=cell(nb,'5-013')
a=c.source.index('for nm, kern in runs:'); b=c.source.index('print("quartiles of the cell radius')
body=c.source[a:b]
body=body.replace('for nm, kern in runs:\n    c = C[nm, kern, 2]; ratio','def sizes(nm, kern, c, lab):\n    ratio').replace('print(f"{nm:8s} {kern:4s} union','print(f"{lab:26s} union')
c.source=c.source[:a]+body+'''for err in errors:
    print(f"error of the radius by {err}, 2 sd:")
    for nm, kern in runs:
        sizes(nm, kern, C[nm, kern, 2, err], f"  {nm:8s} {kern:4s}")
print("the formula's error with wider bounds (the paper uses 1 and 2 sd):")
for k in (4, 6, 8, 10):
    sizes("start 0", "3x3", classify("start 0", "3x3", k), f"  start 0  3x3, {k} sd")
'''+c.source[b:]
c=cell(nb,'5-018')
rep(c,'for nm, kern in runs:\n    c = C[nm, kern, 2]; a, b','for err, nm, kern in [(e, *q) for e in errors for q in runs]:\n    c = C[nm, kern, 2, err]; a, b')
rep(c,'print(f"{nm:8s} {kern:4s} rule (a)','print(f"{err:9s} {nm:8s} {kern:4s} rule (a)')
c=cell(nb,'5-021'); rep(c,'c = C[nm, kern, 2]; m','c = C[nm, kern, 2, "formula"]; m')
save(nb,'5_receptive_fields.ipynb')

# ---------------- 6
nb=load('6_repeats.ipynb')
new=[md('6-029','''### Do the repeats' onsets matter?

The repeats above are cut from one 20 ms grid over the whole recording, so that onsets can differ by up to one bin between repeats. Here each repeat is binned from its own first sample, and the Viterbi path is found for each repeat alone.'''),
code('6-030','''for k, r in rec.items():
    Z = aligned_repeats(r); off = (r.begin % BIN) / 10
    m = models[k, 0]; v = np.array([m.viterbi(z) for z in Z])
    E, c = efficiency(np.array([(v == a).mean(0) for a in range(m.M)])), efficiency(Z.mean(0))
    print(f"{k:14s} onset within its bin {off.min():.1f} to {off.max():.1f} ms | aligned: modes, median {med(E):.3f}, best {np.nanmax(E):.3f}, above 0.80: {(E > .8).sum()}; cells, median {med(c):.3f}, best {np.nanmax(c):.3f} | one grid: modes {med(eff[k, 0]):.3f}, cells {med(single[k]):.3f}")''',['aligned-repeats'])]
k=idx(nb,'6-010')+1; nb.cells[k:k]=new
c=cell(nb,'6-026'); c.source+='''
pw = np.sort(probs["(a) frequency, whole recording"])[::-1]
print(f"most probable words: {pw[:4].round(4)}; largest true weights (capacities): {np.sort(m.w)[::-1][:4].round(4)}; words more probable than every mode's weight: {(pw > m.w.max()).sum()}")
big = np.argmax(probs["(a) frequency, whole recording"]); rest = np.delete(np.arange(100), z[big]); print(f"without the mode that holds the most probable word: correlation {np.corrcoef(occ[rest], m.w[rest])[0, 1]:.4f}, largest difference {abs(occ - m.w)[rest].max():.4f}")'''
save(nb,'6_repeats.ipynb')
E
cp -r entries/prentice-2016 $TMPDIR/entry_backup; python3 $TMPDIR/edit1.py && for f in entries/prentice-2016/*.ipynb; do python3 - $f <<'E'
import sys,json,ast
nb=json.load(open(sys.argv[1]))
for c in nb['cells']:
    if c['cell_type']=='code':
        s=''.join(c['source']); s='\n'.join(l for l in s.split('\n') if not l.startswith('%'))
        ast.parse(s)
        assert not c['outputs']
print(sys.argv[1],'ok',len(nb['cells']))
E
done; date -u
```

```
entries/prentice-2016/1_movie_modes.ipynb ok 76
entries/prentice-2016/2_movie_performance.ipynb ok 29
entries/prentice-2016/3_number_of_modes.ipynb ok 14
entries/prentice-2016/4_modes_against_cells.ipynb ok 10
entries/prentice-2016/5_receptive_fields.ipynb ok 29
entries/prentice-2016/6_repeats.ipynb ok 31
entries/prentice-2016/7_movie_and_whole_checkerboard.ipynb ok 11
Mon Dec 28 12:08:37 UTC 2026
```

**Agent**

Now I'm running the new parts once, before the final run, so that the conclusions can be written from real numbers. The receptive-field notebook is first, since the radius question matters most.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cat > $TMPDIR/runnb.py <<'E'
# run a notebook's code cells in order as a script, printing the outputs
import sys,json,os,time
nbp=sys.argv[1]; os.chdir('entries/prentice-2016'); sys.path.insert(0,'.')
import matplotlib; matplotlib.use('Agg')
g={'__name__':'__main__'}
for c in json.load(open(nbp))['cells']:
    if c['cell_type']!='code': continue
    s='\n'.join(l for l in ''.join(c['source']).split('\n') if not l.startswith('%'))
    print('=====',c['id'],time.strftime('%H:%M:%S'),flush=True)
    exec(compile(s,c['id'],'exec'),g)
E
PY=$PWD/executed/prentice-2016/.venv/bin/python
$PY $TMPDIR/runnb.py 5_receptive_fields.ipynb > $TMPDIR/dev/n5.txt 2>&1; date -u; tail -n +12 $TMPDIR/dev/n5.txt
```

```
Mon Dec 28 12:16:54 UTC 2026
bins per mode, start 0: [  596   757   771   815   837   865   890   932   947   983  1042  1110
  1133  1174  1215  1220  1239  1320  1338  1357  1386  1418  1434  1453
  1563  1567  1640  1657  1695  1733  1777  1817  1909  1920  2011  2080
  2230  2316  2317  2354  2383  2501  2532  2874  2982  3467  3643  6186
  7348 11059]
share of random starts that reach the best fit (within 1% of its error), median: single Gaussian 1.0 , difference of Gaussians 0.55
cells whose fitted centre lies more than 3 checks from the extremal point: 1
===== 5-028 12:14:37
known field, sd 1.2 checks, noise 0.05 of the peak, kernel 3x3 : radius 197 um (without smoothing 162), true scatter 4.5 um, error by the formula 0.41 um
known field, sd 1.2 checks, noise 0.05 of the peak, kernel full: radius 215 um (without smoothing 162), true scatter 4.7 um, error by the formula 0.33 um
known field, sd 1.2 checks, noise 0.1 of the peak, kernel 3x3 : radius 202 um (without smoothing 162), true scatter 9.5 um, error by the formula 0.81 um
known field, sd 1.2 checks, noise 0.1 of the peak, kernel full: radius 219 um (without smoothing 162), true scatter 9.7 um, error by the formula 0.68 um
known field, sd 1.6 checks, noise 0.05 of the peak, kernel 3x3 : radius 243 um (without smoothing 215), true scatter 4.3 um, error by the formula 0.35 um
known field, sd 1.6 checks, noise 0.05 of the peak, kernel full: radius 258 um (without smoothing 215), true scatter 4.1 um, error by the formula 0.28 um
start 0  3x3 : error of the mode radius (um), median: formula 1.46, bootstrap 8.26 (quartiles 5.21 to 13.57); median ratio 5.8
start 1  3x3 : error of the mode radius (um), median: formula 1.62, bootstrap 6.78 (quartiles 4.78 to 10.59); median ratio 4.4
start 2  3x3 : error of the mode radius (um), median: formula 1.64, bootstrap 6.84 (quartiles 4.85 to 11.49); median ratio 5.3
start 3  3x3 : error of the mode radius (um), median: formula 1.55, bootstrap 6.52 (quartiles 5.02 to 12.58)
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev3.py <<'E'
import sys,time
sys.path.insert(0,'entries/prentice-2016')
import treehmm as th
from treehmm import *
check=load_recording("white_noise_checkerboard"); part=sys.argv[1]
th.DATA["nonrep"]=check.X[:,check.nonrep]; st=segments(check.nonrep); Tn=len(st)
S9=seed_of("fig9-checkerboard-50-modes"); t=time.time()
def raw(res):
    for k in ("hmm","mix","hmm_half","mix_half"):
        Ms,L=cv_table(res,k); print("  raw",k,dict(zip(Ms.tolist(),L.mean(0).round(5).tolist())),"per fold best",Ms[L.argmax(1)])
if part=="real":
    r=run_jobs(cv_jobs("nonrep",Tn,[50,55,60,65,70],10,"blocks",S9,100,st)); report(r,"real",True); raw(r)
    r=run_jobs(cv_jobs("nonrep",Tn,[40,50,60,70,85],10,"bins",S9,100,folds=[0,1])); report(r,"real bins",True)
if part=="ln":
    board=Checkerboard(check); sta=board.triggered(check.X[:,board.bins].T); Y=check.X[:,board.bins].T
    P,par=ln_model(board,sta,Y); SL=seed_of("fig9-ln-model-6-modes"); mask=np.zeros(check.X.shape[1],bool); mask[board.bins]=True; stl=segments(mask)
    th.DATA["LN0"]=(np.random.default_rng(SL+2).random(P.shape)<P).T
    r=run_jobs(cv_jobs("LN0",len(stl),[15,20,25,30],10,"blocks",SL,100,stl)); report(r,"LN",True); raw(r)
    r=run_jobs(cv_jobs("LN0",len(stl),[6,15,20,25,30],10,"bins",SL,100,folds=[0,1])); report(r,"LN bins",True)
    SS=seed_of("fig9-shuffled-1-mode"); g=np.random.default_rng(SS+2); th.DATA["sh0"]=np.array([g.permutation(x) for x in th.DATA["nonrep"]])
    r=run_jobs(cv_jobs("sh0",Tn,[1,2,5],10,"bins",SS,100,folds=[0,1])); report(r,"shuffled bins",True)
if part=="whole":
    th.DATA["whole"]=check.X; Tw=check.X.shape[1]
    ids=fold_ids_repeats(check,10,np.random.default_rng(S9+2))
    r=run_jobs(cv_jobs("whole",Tw,[30,50,70,100,130],10,"blocks",S9,100,folds=[0,1,2,3],ids=ids)); report(r,"together",True); raw(r)
if part=="leak":
    th.DATA["whole"]=check.X; Tw=check.X.shape[1]
    r=run_jobs(cv_jobs("whole",Tw,[100,130,200],10,"blocks",S9,100,folds=[0])); report(r,"leak",True)
    m=th.DATA["movie"]=load_recording("unique_natural_movie").X; S=seed_of("fig2d-number-of-modes")
    r=run_jobs(cv_jobs("movie",90000,[30,40,70,100,160],2,"blocks",S,150)); report(r,"movie",True)
print(round(time.time()-t),'s')
E
$PWD/executed/prentice-2016/.venv/bin/python $TMPDIR/dev3.py ln; date -u
```

**Agent calls Bash**

```bash
$PWD/executed/prentice-2016/.venv/bin/python $TMPDIR/dev3.py leak; date -u
```

**Agent calls Bash**

```bash
$PWD/executed/prentice-2016/.venv/bin/python $TMPDIR/dev3.py whole; date -u
```

**Agent calls Bash**

```bash
$PWD/executed/prentice-2016/.venv/bin/python $TMPDIR/dev3.py real; date -u
```

```
LN                     (a) full HMM: best M  25 | 15: -0.0127  20: -0.0027  25: -0.0019  30: -0.0023 | per fold [30 20 20 25 25 30 20 30 30 25] | within 1 sd (0.0016): 20 to 30 | at half the iterations: 30
LN                     (b) mixture : best M  20 | 15: -0.0015  20: -0.0009  25: -0.0011  30: -0.0029 | per fold [15 20 20 20 20 15 15 25 25 25] | within 1 sd (0.0011): 15 to 25 | at half the iterations: 25
  raw hmm {15: -10.6154, 20: -10.60544, 25: -10.60462, 30: -10.60506} per fold best [30 20 20 25 25 30 20 30 30 25]
  raw mix {15: -10.81325, 20: -10.81266, 25: -10.81281, 30: -10.81466} per fold best [15 20 20 20 20 15 15 25 25 25]
  raw hmm_half {15: -10.6298, 20: -10.62068, 25: -10.61596, 30: -10.61497} per fold best [30 30 30 30 30 25 20 30 30 25]
  raw mix_half {15: -10.81665, 20: -10.81578, 25: -10.81533, 30: -10.816} per fold best [20 20 20 30 30 25 20 20 25 25]
LN bins                (a) full HMM: best M   6 | 6: 0.0000  15: -0.0060  20: -0.0142  25: -0.0218  30: -0.0275 | per fold [6 6] | within 1 sd (0.0000): 6 to 6 | at half the iterations: 6
LN bins                (b) mixture : best M  20 | 6: -0.0131  15: -0.0020  20: 0.0000  25: -0.0022  30: -0.0025 | per fold [20 20] | within 1 sd (0.0000): 20 to 20 | at half the iterations: 30
shuffled bins          (a) full HMM: best M   1 | 1: 0.0000  2: -0.0018  5: -0.0053 | per fold [1 1] | within 1 sd (0.0000): 1 to 1 | at half the iterations: 1
shuffled bins          (b) mixture : best M   1 | 1: 0.0000  2: -0.0018  5: -0.0053 | per fold [1 1] | within 1 sd (0.0000): 1 to 1 | at half the iterations: 1
192 s
Mon Dec 28 12:20:25 UTC 2026
```

```
leak                   (a) full HMM: best M 200 | 100: -0.1053  130: -0.0603  200: 0.0000 | per fold [200] | within 1 sd (0.0000): 200 to 200 | at half the iterations: 200
leak                   (b) mixture : best M 200 | 100: -0.0211  130: -0.0050  200: 0.0000 | per fold [200] | within 1 sd (0.0000): 200 to 200 | at half the iterations: 200
movie                  (a) full HMM: best M  40 | 30: -0.0152  40: 0.0000  70: -0.0453  100: -0.1325  160: -0.3058 | per fold [40 40] | within 1 sd (0.0000): 40 to 40 | at half the iterations: 40
movie                  (b) mixture : best M  30 | 30: 0.0000  40: -0.0009  70: -0.0360  100: -0.0936  160: -0.1957 | per fold [30 30] | within 1 sd (0.0000): 30 to 30 | at half the iterations: 40
306 s
Mon Dec 28 12:25:32 UTC 2026
```

```
together               (a) full HMM: best M  70 | 30: -0.0581  50: -0.0211  70: -0.0117  100: -0.0130  130: -0.0127 | per fold [ 50  50 130 100] | within 1 sd (0.0056): 70 to 130 | at half the iterations: 130
together               (b) mixture : best M 100 | 30: -0.0203  50: -0.0102  70: -0.0068  100: -0.0046  130: -0.0064 | per fold [ 50  50 130 100] | within 1 sd (0.0033): 70 to 130 | at half the iterations: 130
  raw hmm {30: -9.67066, 50: -9.63369, 70: -9.62424, 100: -9.6256, 130: -9.62529} per fold best [ 50  50 130 100]
  raw mix {30: -10.2036, 50: -10.19353, 70: -10.19011, 100: -10.18788, 130: -10.18969} per fold best [ 50  50 130 100]
  raw hmm_half {30: -9.6802, 50: -9.63054, 70: -9.61897, 100: -9.61361, 130: -9.603} per fold best [130  50 130 130]
  raw mix_half {30: -10.20983, 50: -10.19475, 70: -10.18996, 100: -10.18605, 130: -10.1854} per fold best [ 30  50 130 130]
484 s
Mon Dec 28 12:33:37 UTC 2026
```

```
real                   (a) full HMM: best M  60 | 50: -0.0223  55: -0.0157  60: -0.0035  65: -0.0117  70: -0.0038 | per fold [70 60 60 70 60 60 70 70 60 55] | within 1 sd (0.0051): 60 to 70 | at half the iterations: 70
real                   (b) mixture : best M  60 | 50: -0.0075  55: -0.0106  60: -0.0035  65: -0.0088  70: -0.0039 | per fold [70 65 60 70 55 60 65 65 60 55] | within 1 sd (0.0062): 50 to 70 | at half the iterations: 60
  raw hmm {50: -9.18812, 55: -9.18157, 60: -9.16939, 65: -9.1776, 70: -9.16962} per fold best [70 60 60 70 60 60 70 70 60 55]
  raw mix {50: -9.78149, 55: -9.78464, 60: -9.77754, 65: -9.78275, 70: -9.77794} per fold best [70 65 60 70 55 60 65 65 60 55]
  raw hmm_half {50: -9.19557, 55: -9.18154, 60: -9.17371, 65: -9.17793, 70: -9.17022} per fold best [65 70 65 60 70 70 70 55 70 55]
  raw mix_half {50: -9.78246, 55: -9.78005, 60: -9.77674, 65: -9.78094, 70: -9.7778} per fold best [65 65 65 70 50 60 70 55 70 55]
real bins              (a) full HMM: best M  40 | 40: -0.0028  50: -0.0046  60: -0.0239  70: -0.0348  85: -0.0594 | per fold [40 50] | within 1 sd (0.0028): 40 to 50 | at half the iterations: 40
real bins              (b) mixture : best M  70 | 40: -0.0196  50: -0.0072  60: -0.0037  70: -0.0015  85: -0.0122 | per fold [70 60] | within 1 sd (0.0015): 70 to 70 | at half the iterations: 70
485 s
Mon Dec 28 12:41:43 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev3b.py <<'E'
import sys,time
exec(open(sys.argv[2]).read().split('if part=="real"')[0])
def go(name,ids,Ms,n,how,seed,start=None,folds=None,sd=True):
    r=run_jobs(cv_jobs(name,ids,Ms,n,how,seed,100,start,folds=folds)); report(r,name+" "+how,sd); raw(r)
if part=="lnb":
    board=Checkerboard(check); sta=board.triggered(check.X[:,board.bins].T); Y=check.X[:,board.bins].T
    P,par=ln_model(board,sta,Y); SL=seed_of("fig9-ln-model-6-modes"); mask=np.zeros(check.X.shape[1],bool); mask[board.bins]=True; stl=segments(mask); L=len(stl)
    for s in range(5): th.DATA[f"LN{s}"]=(np.random.default_rng(SL+1000*s+2).random(P.shape)<P).T
    go("LN0",L,[1,3,6,10,15,20,25,30],10,"bins",SL)
    go("LN0",L,[25,50],10,"blocks",SL,stl)
    for s in range(1,5): go(f"LN{s}",L,[15,20,25,30],10,"blocks",SL+1000*s,stl,[0],False)
if part=="realb":
    go("nonrep",Tn,[20,30,40,50,60,70,85],10,"bins",S9,None,[0,1,2])
    go("nonrep",Tn,[40,60,85],10,"blocks",S9,st)
print(round(time.time()-t),'s')
E
PY=$PWD/executed/prentice-2016/.venv/bin/python
$PY $TMPDIR/dev3b.py lnb $TMPDIR/dev3.py; date -u
```

**Agent calls Bash**

```bash
PY=$PWD/executed/prentice-2016/.venv/bin/python; $PY $TMPDIR/dev3b.py realb $TMPDIR/dev3.py; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/edit1.py').read().split('# ---------------- 3:')[0])
nb=load('4_modes_against_cells.ipynb'); c=cell(nb,'4-005')
rep(c,'wide if n <= 90 else grid','wide if n <= 60 else grid')
c=cell(nb,'4-009'); rep(c,'[:90000]','[:60000]'); 
c=cell(nb,'4-008'); rep(c,'each on its non-repeated part, the latter on its first 90,000 bins.','each on the first 60,000 bins (20 minutes) of its non-repeated part.')
save(nb,'4_modes_against_cells.ipynb')
nb=load('2_movie_performance.ipynb'); c=cell(nb,'2-028')
rep(c,'for s in range(3) for n in (100','for s in range(2) for n in (100'); rep(c,'Three of the splits','Two of the splits')
save(nb,'2_movie_performance.ipynb')
nb=load('3_number_of_modes.ipynb'); c=cell(nb,'3-008')
rep(c,'report(run_jobs(cv_jobs("nonrep", Tn, [40, 50, 60, 70, 85], 10, "bins", S9, 100, folds=[0, 1])), "single bins, 2 folds", True)','real_bins = report(run_jobs(cv_jobs("nonrep", Tn, [20, 30, 40, 50, 60, 70, 85], 10, "bins", S9, 100, folds=[0, 1, 2])), "single bins, 3 folds", True)')
c=cell(nb,'3-011')
rep(c,'report(run_jobs(cv_jobs("LN0", len(stl), [6, 15, 20, 25, 30], 10, "bins", SL, 100, folds=[0, 1])), "LN, single bins, 2 folds", True)','ln_bins = report(run_jobs(cv_jobs("LN0", len(stl), [1, 3, 6, 10, 15, 20, 25, 30], 10, "bins", SL, 100)), "LN, single bins", True)')
i=c.source.index('for key, nm in (("hmm"'); j=c.source.index('more = []')
c.source=c.source[:i]+'''for how, l_, r_ in (("blocks", ln, real), ("single bins", ln_bins, real_bins)):
    for key, nm in (("hmm", "full HMM"), ("mix", "mixture")):
        a, b = (int(q[key][0][q[key][1].argmax()]) for q in (l_, r_))
        print(f"folds of {how}, {nm}: best M for the LN data {a}, for the real data {b}; less than half of it: {a < b / 2}; within 3 to 9: {3 <= a <= 9}")
'''+c.source[j:]
rep(c,'[6, 10, 15, 20, 30], 10, "blocks", SL + 1000 * s','[6, 10, 15, 20, 25, 30], 10, "blocks", SL + 1000 * s')
save(nb,'3_number_of_modes.ipynb')
nb=load('7_movie_and_whole_checkerboard.ipynb'); c=cell(nb,'7-008'); rep(c,'[50, 70, 100, 130, 200]','[50, 100, 130, 200]')
save(nb,'7_movie_and_whole_checkerboard.ipynb')
E
python3 $TMPDIR/edit2.py; $PWD/executed/prentice-2016/.venv/bin/python $TMPDIR/runnb.py 4_modes_against_cells.ipynb 2>&1 | tail -n +6; date -u
```

```
LN0 bins               (a) full HMM: best M   6 | 1: -0.0620  3: -0.0088  6: -0.0007  10: -0.0026  15: -0.0079  20: -0.0141  25: -0.0198  30: -0.0267 | per fold [ 6 10  6 10  6 10  6  6  6 10] | within 1 sd (0.0010): 6 to 6 | at half the iterations: 6
LN0 bins               (b) mixture : best M  20 | 1: -0.1255  3: -0.0354  6: -0.0135  10: -0.0053  15: -0.0013  20: -0.0000  25: -0.0013  30: -0.0018 | per fold [20 20 20 25 30 20 25 20 20 20] | within 1 sd (0.0000): 20 to 20 | at half the iterations: 30
  raw hmm {1: -10.93775, 3: -10.88461, 6: -10.87648, 10: -10.87842, 15: -10.88365, 20: -10.88987, 25: -10.89559, 30: -10.90253} per fold best [ 6 10  6 10  6 10  6  6  6 10]
  raw mix {1: -10.93775, 3: -10.84761, 6: -10.82571, 10: -10.81751, 15: -10.81356, 20: -10.81224, 25: -10.81355, 30: -10.81398} per fold best [20 20 20 25 30 20 25 20 20 20]
  raw hmm_half {1: -10.93775, 3: -10.88626, 6: -10.87601, 10: -10.87609, 15: -10.88013, 20: -10.88164, 25: -10.8853, 30: -10.88559} per fold best [10 10 10 15  6 10 10  6 10 10]
  raw mix_half {1: -10.93775, 3: -10.84875, 6: -10.82732, 10: -10.82017, 15: -10.81703, 20: -10.81568, 25: -10.81605, 30: -10.81518} per fold best [20 30 20 20 30 25 30 20 20 25]
LN0 blocks             (a) full HMM: best M  25 | 25: 0.0000  50: -0.0166 | per fold [25 25 25 25 25 25 25 25 25 25] | within 1 sd (0.0000): 25 to 25 | at half the iterations: 50
LN0 blocks             (b) mixture : best M  25 | 25: 0.0000  50: -0.0097 | per fold [25 25 25 25 25 25 25 25 25 25] | within 1 sd (0.0000): 25 to 25 | at half the iterations: 25
  raw hmm {25: -10.60462, 50: -10.62125} per fold best [25 25 25 25 25 25 25 25 25 25]
  raw mix {25: -10.81281, 50: -10.82249} per fold best [25 25 25 25 25 25 25 25 25 25]
  raw hmm_half {25: -10.61596, 50: -10.61553} per fold best [25 25 50 50 25 25 50 50 25 25]
  raw mix_half {25: -10.81533, 50: -10.82053} per fold best [25 25 50 25 25 25 25 25 25 25]
LN1 blocks             (a) full HMM: best M  30 | 15: -0.0184  20: -0.01
[... 25 more lines not kept]
```

```
nonrep bins            (a) full HMM: best M  20 | 20: 0.0000  30: -0.0046  40: -0.0224  50: -0.0340  60: -0.0438  70: -0.0546  85: -0.0809 | per fold [20 20 20] | within 1 sd (0.0000): 20 to 20 | at half the iterations: 30
nonrep bins            (b) mixture : best M  70 | 20: -0.0394  30: -0.0194  40: -0.0151  50: -0.0130  60: -0.0025  70: -0.0021  85: -0.0108 | per fold [70 60 60] | within 1 sd (0.0015): 60 to 70 | at half the iterations: 70
  raw hmm {20: -9.91521, 30: -9.91977, 40: -9.93758, 50: -9.94925, 60: -9.95903, 70: -9.96983, 85: -9.99613} per fold best [20 20 20]
  raw mix {20: -9.74356, 30: -9.7236, 40: -9.71928, 50: -9.71724, 60: -9.70665, 70: -9.70632, 85: -9.71497} per fold best [70 60 60]
  raw hmm_half {20: -9.916, 30: -9.91452, 40: -9.92627, 50: -9.9379, 60: -9.94117, 70: -9.9517, 85: -9.9775} per fold best [20 30 20]
  raw mix_half {20: -9.74924, 30: -9.72632, 40: -9.72233, 50: -9.71849, 60: -9.70772, 70: -9.70444, 85: -9.71244} per fold best [70 70 70]
nonrep blocks          (a) full HMM: best M  60 | 40: -0.0332  60: -0.0017  85: -0.0074 | per fold [85 60 60 85 60 60 60 60 60 60] | within 1 sd (0.0034): 60 to 60 | at half the iterations: 85
nonrep blocks          (b) mixture : best M  60 | 40: -0.0059  60: -0.0026  85: -0.0083 | per fold [40 60 60 85 60 60 60 60 60 60] | within 1 sd (0.0052): 40 to 60 | at half the iterations: 60
  raw hmm {40: -9.20094, 60: -9.16939, 85: -9.17509} per fold best [85 60 60 85 60 60 60 60 60 60]
  raw mix {40: -9.7808, 60: -9.77754, 85: -9.78325} per fold best [40 60 60 85 60 60 60 60 60 60]
  raw hmm_half {40: -9.2167, 60: -9.17371, 85: -9.17125} per fold best [85 85 85 60 85 60 85 85 60 60]
  raw mix_half {40: -9.78499, 60: -9.77674, 85: -9.78191} per fold best [85 60 60 60 60 60 85 60 60 60]
387 s
Mon Dec 28 12:54:49 UTC 2026
```

```
repetition 0,  30 cells: best M 100 | 5: -0.1053  10: -0.0766  20: -0.0347  30: -0.0205  40: -0.0193  55: -0.0112  75: -0.0036  100: 0.0000  130: -0.0009 | at 50 iterations: 130
  repetition 0,  60 cells: best M  55 | 5: -0.2496  10: -0.1317  20: -0.0483  30: -0.0136  40: -0.0082  55: 0.0000  75: -0.0059  100: -0.0130  130: -0.0262 | at 50 iterations: 100
  repetition 0,  90 cells: best M  40 | 5: -0.3590  10: -0.1911  20: -0.0589  30: -0.0181  40: 0.0000  55: -0.0038  75: -0.0266 | at 50 iterations: 55
  repetition 0, 120 cells: best M  40 | 5: -0.4792  10: -0.2387  20: -0.0765  30: -0.0202  40: 0.0000  55: -0.0159  75: -0.0399 | at 50 iterations: 40
  repetition 0, 150 cells: best M  40 | 5: -0.5580  10: -0.2909  20: -0.0888  30: -0.0230  40: 0.0000  55: -0.0087  75: -0.0573 | at 50 iterations: 40
  repetition 1,  30 cells: best M 100 | 5: -0.1183  10: -0.0674  20: -0.0286  30: -0.0160  40: -0.0086  55: -0.0046  75: -0.0027  100: 0.0000  130: -0.0009 | at 50 iterations: 100
  repetition 1,  60 cells: best M  75 | 5: -0.2441  10: -0.1145  20: -0.0604  30: -0.0236  40: -0.0082  55: -0.0000  75: 0.0000  100: -0.0065  130: -0.0258 | at 50 iterations: 75
  repetition 1,  90 cells: best M  55 | 5: -0.3551  10: -0.1913  20: -0.0658  30: -0.0114  40: -0.0033  55: 0.0000  75: -0.0323 | at 50 iterations: 55
  repetition 1, 120 cells: best M  40 | 5: -0.4450  10: -0.2202  20: -0.0755  30: -0.0053  40: 0.0000  55: -0.0049  75: -0.0458 | at 50 iterations: 55
  repetition 1, 150 cells: best M  40 | 5: -0.5621  10: -0.2922  20: -0.0947  30: -0.0192  40: 0.0000  55: -0.0211  75: -0.0719 | at 50 iterations: 40
  averages {30: 100.0, 60: 65.0, 90: 47.5, 120: 40.0, 150: 40.0}; line: slope -0.483 modes per cell, intercept 102.0; correlation -0.904; slope of each repetition [-0.45, -0.517]; slope at 50 iterations -0.633
stationary mixture
  repetition 0,  30 cells: best M 100 | 5: -0.0097  10: -0.0066  20: -0.0021  30: -0.0011  40: -0.0005  55: -0.0010  75: -0.0003  100: 0.0000  130: 
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev2.py <<'E'
import sys,json,time
R='entries/prentice-2016'; sys.path.insert(0,R)
import matplotlib; matplotlib.use('Agg')
import os; os.chdir(R)
def cells(n): return {c['id']:'\n'.join(l for l in ''.join(c['source']).split('\n') if not l.startswith('%')) for c in json.load(open(n))['cells'] if c['cell_type']=='code'}
g={'__name__':'__main__'}; t=time.time()
if sys.argv[1]=='2':
    c=cells('2_movie_performance.ipynb'); exec(c['2-001'],g)
    s=c['2-005'].split('splits = run_jobs')[0].replace('150, segments(f == 0)','150, segments(f == 0)'); exec(s,g)
    exec('''
def hj(s):
    f = fold_ids(T, 2, np.random.default_rng(S6 + s["split"]), "blocks"); m = fit(X[:, f == 0], 70, S6 + 100 + s["split"], 150, segments(f == 0), snapshots=(75,)); U, n, _ = unique_words(X[:, f == 1]); fq = n / n.sum()
    return dict(how="blocks", split=s["split"]) | {("HMM","all"): (fq*m.log_word(U)).sum(), ("HMM75","all"): (fq*m.snap[75].log_word(U)).sum()}
splits = run_jobs([dict(split=s) for s in range(10)], hj)
print("HMM", np.median([r["HMM","all"] for r in splits]), "HMM75", np.median([r["HMM75","all"] for r in splits]), "75 minus 150", [round(r["HMM75","all"]-r["HMM","all"],4) for r in splits])
''',g)
    exec(c['2-028'],g); print(time.time()-t,flush=True)
    s=c['2-013']; a=s.index('def moments_job'); b=s.index('jobs = [dict(seed=S7 + 1000')
    exec('S7 = seed_of("fig7bc-moments-reproduced")\n'+s[a:b]+'''
jobs = [dict(seed=S7, how="blocks", tree=t, M=70, iters=i, keep=t) for i in (150, 75) for t in (True, False)]
mom = run_jobs(jobs, moments_job); main, at75 = mom[0], mom[2]
label = lambda r: f"+{r['seed'] - S7}" + ("" if r["iters"] == 150 else ", 75 iter")
''',g)
    exec(c['2-015'],g); 
    s=c['2-019']; exec(s,g); exec(c['2-022'],g); exec(c['2-025'],g)
else:
    c=cells('6_repeats.ipynb'); exec(c['6-001'],g); s=c['6-005'].replace('range(5)','range(1)'); exec(s,g)
    exec('''eff,single={},{}
for (k,j),m in models.items():
    eff[k,j]=efficiency(mode_rates(path[k,j],rec[k].rep_bins,m.M))
for k,r in rec.items(): single[k]=efficiency(np.array([x[r.rep_bins].mean(0) for x in r.X]))
''',g)
    exec(c['6-030'],g)
    exec('k="natural movie"; r=rec[k]; true=eff[k,0]; U,n_u,inv=unique_words(r.X); ids=inv[r.rep_bins]',g)
    exec(c['6-026'],g)
print(round(time.time()-t),'s')
E
$PWD/executed/prentice-2016/.venv/bin/python $TMPDIR/dev2.py 2; date -u
```

**Agent calls Bash**

```bash
$PWD/executed/prentice-2016/.venv/bin/python $TMPDIR/dev2.py 6; date -u
```

```
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/queues.py", line 262, in _feed
    obj = _ForkingPickler.dumps(obj)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/reduction.py", line 51, in dumps
    cls(buf, protocol).dump(obj)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^
_pickle.PicklingError: Can't pickle <function hj at 0x7f1dfaa0c860>: attribute lookup hj on __main__ failed
"""

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/tmp/claude-1001/dev2.py", line 10, in <module>
        exec('''
        ~~~~^^^^
    def hj(s):
    ^^^^^^^^^^
    ...<3 lines>...
[... 28 more lines not kept]
```

```
natural movie log-likelihood per bin, rise over the last 50 iterations: [0.0229]
moving bar log-likelihood per bin, rise over the last 50 iterations: [0.0432]
white noise log-likelihood per bin, rise over the last 50 iterations: [0.0231]
natural movie  onset within its bin 0.1 to 19.0 ms | aligned: modes, median 0.562, best 0.690, above 0.80: 0; cells, median 0.420, best 0.677 | one grid: modes 0.559, cells 0.416
moving bar     onset within its bin 0.0 to 19.4 ms | aligned: modes, median 0.601, best 0.828, above 0.80: 2; cells, median 0.355, best 0.773 | one grid: modes 0.595, cells 0.355
white noise    onset within its bin 0.1 to 19.9 ms | aligned: modes, median 0.533, best 0.702, above 0.80: 0; cells, median 0.507, best 0.697 | one grid: modes 0.533, cells 0.504
seed +0: chance 0.148; (a) frequency, whole recording 0.175 (p 3e-34, never active 0); (a) frequency, repeated part 0.177 (p 3e-34, never active 0); (b) model 0.166 (p 3e-34, never active 0);
seed +1000: chance 0.147; (a) frequency, whole recording 0.173 (p 3e-34, never active 0); (a) frequency, repeated part 0.177 (p 3e-34, never active 0); (b) model 0.165 (p 3e-34, never active 0);
seed +2000: chance 0.149; (a) frequency, whole recording 0.174 (p 3e-34, never active 0); (a) frequency, repeated part 0.179 (p 3e-34, never active 0); (b) model 0.163 (p 3e-34, never active 0);
seed +3000: chance 0.147; (a) frequency, whole recording 0.175 (p 3e-34, never active 0); (a) frequency, repeated part 0.172 (p 3e-34, never active 0); (b) model 0.165 (p 3e-34, never active 0);
seed +4000: chance 0.146; (a) frequency, whole recording 0.171 (p 3e-34, never active 0); (a) frequency, repeated part 0.172 (p 3e-34, never active 0); (b) model 0.162 (p 3e-34, never active 0);
mode probabilities of the partition against the true weights: correlation 0.3170, largest difference 0.0655
most probable words: [0.075  0.0071 0.0052 0.0044]; largest true weights (capacities): [0.0375 0.0303 0.0271 0.0192]; words more probable than ev
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i "s/^g={'__name__':'__main__'}; t=/g=globals(); t0=/; s/time.time()-t,flush/time.time()-t0,flush/; s/round(time.time()-t)/round(time.time()-t0)/" $TMPDIR/dev2.py; $PWD/executed/prentice-2016/.venv/bin/python $TMPDIR/dev2.py 2; date -u
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/dev3b.py <<'E'
if part=="b10": go("nonrep",Tn,[10,15,20],10,"bins",S9,None,[0,1,2])
E
$PWD/executed/prentice-2016/.venv/bin/python $TMPDIR/dev3b.py b10 $TMPDIR/dev3.py; grep -n -i "non-repeated\|cross-valid" paper/*.txt | cut -c1-1200 | head; cat paper/*.txt | grep -n -A3 "Model fitting" | cut -c1-2500
```

```
HMM -13.063654712301979 HMM75 -13.06301635162047 75 minus 150 [np.float64(0.0008), np.float64(-0.0005), np.float64(0.002), np.float64(0.0001), np.float64(0.0003), np.float64(-0.0002), np.float64(0.0065), np.float64(0.0004), np.float64(0.0009), np.float64(0.0014)]
split 0,  100 steps: test -12.8737, HMM minus K-pairwise -0.0246; training -12.9780; constraint errors: means 0.81, pairs 0.69; error of the normalization 0.0052 nats
split 0,  200 steps: test -12.8795, HMM minus K-pairwise -0.0188; training -12.9644; constraint errors: means 0.71, pairs 0.59; error of the normalization 0.0045 nats
split 0,  400 steps: test -12.8856, HMM minus K-pairwise -0.0127; training -12.9620; constraint errors: means 0.59, pairs 0.53; error of the normalization 0.0053 nats
split 0,  800 steps: test -12.8862, HMM minus K-pairwise -0.0120; training -12.9587; constraint errors: means 0.54, pairs 0.51; error of the normalization 0.0060 nats
split 0, 1600 steps: test -12.8852, HMM minus K-pairwise -0.0131; training -12.9565; constraint errors: means 0.51, pairs 0.54; error of the normalization 0.0054 nats
split 1,  100 steps: test -13.1720, HMM minus K-pairwise -0.0189; training -12.6953; constraint errors: means 0.66, pairs 0.62; error of the normalization 0.0044 nats
split 1,  200 steps: test -13.1767, HMM minus K-pairwise -0.0143; training -12.6778; constraint errors: means 0.59, pairs 0.57; error of the normalization 0.0041 nats
split 1,  400 steps: test -13.1886, HMM minus K-pairwise -0.0023; training -12.6809; constraint errors: means 0.58, pairs 0.52; error of the normalization 0.0039 nats
split 1,  800 steps: test -13.1898, HMM minus K-pairwise -0.0011; training -12.6768; constraint errors: means 0.45, pairs 0.48; error of the normalization 0.0061 nats
split 1, 1600 steps: test -13.1832, HMM minus K-pairwise -0.0077; training -12.6687; constraint errors: means 0.52, pairs 0.66; error of the normalization 0.0055 nats
174.10656881332397
seed          split  model   M   | pairs (a,i) 
[... 27 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i "s/exec(\(.*\),g); exec(c\['2-022'\],g); exec(c\['2-025'\],g)/exec(\1,ns); exec(c['2-022'],ns); exec(c['2-025'],ns)/; s/\bg=globals()/ns=g=globals()/" $TMPDIR/dev2.py
sed -i "s/^    exec(c\['2-028'\],g); print.*$//" $TMPDIR/dev2.py
sed -i "s/for s in range(10)\], hj/for s in range(1)], hj/; s/exec(c\['2-015'\],g)/exec(c['2-015'],ns)/" $TMPDIR/dev2.py
$PWD/executed/prentice-2016/.venv/bin/python $TMPDIR/dev2.py 2 | tail -22; date -u; cat entries/prentice-2016/entry.yaml | tail -12
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/dev2.py", line 25, in <module>
    s=c['2-019']; exec(s,ns); exec(c['2-022'],ns); exec(c['2-025'],ns)
                                   ~^^^^^^^^^
IndexError: only integers, slices (`:`), ellipsis (`...`), numpy.newaxis (`None`) and integer or boolean arrays are valid indices
seed          split  model   M   | pairs (a,i) (a,ii) (b,i) (b,ii) | triplets (a,i) (a,ii) (b,i) (b,ii) | raw triplets (a,i) (a,ii) (b,i) (b,ii)
+0            blocks tree    70 | 0.890  0.873  0.996  0.938 | 0.487  0.464  0.879  0.602 | 0.691  0.663  0.913  0.768
+0            blocks indep   70 | 0.840  0.807  0.990  0.899 | 0.457  0.417  0.908  0.535 | 0.646  0.592  0.932  0.693
+0, 75 iter   blocks tree    70 | 0.890  0.873  0.996  0.938 | 0.486  0.464  0.880  0.601 | 0.691  0.663  0.913  0.767
+0, 75 iter   blocks indep   70 | 0.838  0.806  0.990  0.899 | 0.453  0.414  0.908  0.532 | 0.645  0.591  0.932  0.693
mean firing, start 0: correlation of predicted and measured 0.99522 ; range 0.0003 to 0.0962

mean of predicted minus measured correlation (measured mean):
  +0 blocks: pairs -7.37e-04 (1.50e-02), triplets -1.01e-03 (4.01e-03), raw triplets -2.65e-06 (1.13e-05)
  +0, 75 iter blocks: pairs -7.64e-04 (1.50e-02), triplets -9.67e-04 (4.01e-03), raw triplets -2.54e-06 (1.13e-05)
firing probability plotted: measured 0.0003 to 0.0962 ; model 0.0006 to 0.0934
pairwise correlation plotted: measured -0.0174 to 0.1702 ; model -0.0092 to 0.1371
triplet correlation plotted: measured -0.033 to 0.4125 ; model -0.0085 to 0.2286
words with 4 or more counts 655; (a) inside the binomial interval 0.838
(b) inside the band of synthetic data 0.899
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i "s/s=c\['2-019'\]; exec(s,ns); exec(c\['2-022'\],ns); exec(c\['2-025'\],ns)/CC=c; exec(CC['2-019'],ns); exec(CC['2-022'],ns); exec(CC['2-025'],ns)/" $TMPDIR/dev2.py; $PWD/executed/prentice-2016/.venv/bin/python $TMPDIR/dev2.py 2 | tail -30 | cut -c1-420; date -u
```

```
words with 4 or more counts 655; (a) inside the binomial interval 0.838
(b) inside the band of synthetic data 0.899
log model probability against log frequency: Pearson 0.904, Spearman 0.815; median ratio model / frequency 0.742 (quartiles 0.48 to 1.00)
  counts 4 to 5: 301 words, inside (a) 0.83, median ratio 0.57
  counts 6 to 9: 156 words, inside (a) 0.85, median ratio 0.68
  counts 10 to 29: 105 words, inside (a) 0.82, median ratio 0.83
  counts 30 to 577: 93 words, inside (a) 0.85, median ratio 1.00
silent word: model 0.1841, measured 0.1697
at 75 iterations: inside (a) 0.843; Pearson 0.904; median ratio 0.741
seed +0 blocks: k seen 10 times or more: 24 values up to 23; model / measured 0.36 to 1.21, within a factor of 2 at 22 of them, lowest k outside 22; above the last of them: model 1.2e-04, measured 4.4e-04
seed +0, 75 iter blocks: k seen 10 times or more: 24 values up to 23; model / measured 0.33 to 1.22, within a factor of 2 at 22 of them, lowest k outside 22; above the last of them: model 1.1e-04, measured 4.4e-04
k:         [0, 4, 8, 12, 16, 20, 24, 28, 32, 36]
measured:  [1.69688889e-01 9.12000000e-02 2.74000000e-02 8.02222222e-03
 2.20000000e-03 4.66666667e-04 8.88888889e-05 4.44444444e-05
 0.00000000e+00 0.00000000e+00]
model:     [1.839665e-01 8.811950e-02 2.586550e-02 7.601500e-03 1.887500e-03
 3.605000e-04 5.650000e-05 4.000000e-06 0.000000e+00 0.000000e+00]
shuffled:  [4.20888889e-02 1.79488889e-01 9.95555556e-03 2.22222222e-05
 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00
 0.00000000e+00 0.00000000e+00]
[... 11 more lines not kept]
```

**Agent**

I have all the numbers I need. I'm writing the conclusions, summaries, README and `entry.yaml` before the final run, because any later edit would invalidate the executed copies.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit3.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/edit1.py').read().split('# ---------------- 3:')[0])
import re
# ---- 1
nb=load('1_movie_modes.ipynb')
def sub(nb,a,b,n=1):
    k=[c for c in nb.cells if a in c.source]; assert len(k)==n,(len(k),a)
    for c in k: c.source=c.source.replace(a,b)
sub(nb,"outside 20 to 77 ms at both ends. The paper's numbers come from another formula. With p / (1 - p) times 20 ms, which leaves out the first bin, the deposited fit gives 19.8 to 76.7 ms.",
 "outside 20 to 77 ms at both ends. The paper's numbers probably come from another formula, which the claims file does not list. With p / (1 - p) times 20 ms, which leaves out the first bin, the authors' deposited fit gives 19.8 to 76.7 ms, and the fit made here 23.8 to 83.2 ms, of which only the longest would be within tolerance.")
save(nb,'1_movie_modes.ipynb')
# ---- 2
nb=load('2_movie_performance.ipynb')
sub(nb,"The K-pairwise fit matches its constraints before it is compared. The two models are within 0.1% of each other, and the order rests on an algorithm the paper does not describe.",
 "The K-pairwise fit matches its constraints before it is compared. The two models are within 0.1% of each other, and the order rests on an algorithm the paper does not describe. In the two splits run with 100 to 1600 steps the HMM is lower at every number of steps, by 0.001 to 0.025, and a shorter K-pairwise fit does better on the test half, not worse. The smallest gaps, 0.001 and 0.002 in split 1, are below the error of the K-pairwise normalization (0.004 to 0.006), so that split alone does not decide. The HMM at 75 iterations is as close to the K-pairwise model as at 150.")
sub(nb,"triplets 0.487 (0.691 for the raw moment), outside.","triplets 0.487 (0.691 for the raw moment), outside. A fit of 75 iterations gives the same to within 0.002.")
sub(nb,"Squared correlation in bins gives the other order for triplets (0.908 against 0.879).","Squared correlation in bins gives the other order for triplets (0.908 against 0.879). Fits of 75 iterations give 0.899 and 0.693 against 0.938 and 0.767.")
sub(nb,"and the median ratio of model to frequency is 0.74, within a factor of 2.","and the median ratio of model to frequency is 0.74, within a factor of 2. Words with 4 or 5 counts are underestimated more, with a median ratio of 0.57. A fit of 75 iterations gives the same picture (84.3%, 0.904 and 0.74).")
c=cell(nb,'2-023'); c.source="**Result: not reproduced.** The predicted distribution is within a factor of 2 of the measured one at 22 of the 24 counts seen 10 times or more, but not at the last two, k = 22 and 23, where the ratio of model to measured falls to 0.36. The criterion asks for every count, and the tail is what the legend points to. Above the last count seen 10 times the model has 1.2e-4 and the data 4.4e-4. All five seeds, the split by single bins and the fit of 75 iterations fall below 0.5 somewhere at k of 19 or more. The bulk is predicted well and the tail is underestimated, though far less than for shuffled cells."
sub(nb,"lie inside the range of synthetic data.","lie inside the range of synthetic data. Parts 1 and 2 are the same for a fit of 75 iterations.")
sub(nb,"| `fig7f-spike-count-distribution` | Partially reproduced |","| `fig7f-spike-count-distribution` | Not reproduced |")
sub(nb,"a fit of 75 iterations is shown beside it.","fits of 75 iterations are shown beside it.")
save(nb,'2_movie_performance.ipynb')
# ---- 3
nb=load('3_number_of_modes.ipynb')
c=cell(nb,'3-000')
c.source=c.source.replace('# The best number of modes (','# The best number of modes for the checkerboard (')
c.source='\n'.join(l for l in c.source.split('\n') if 'fig2d-number-of-modes' not in l)
sub(nb,"The whole recording, read first, repeats one 30 s clip 69 times, so that every fold's test data have near copies in its training data. It is run on one of the ten folds, for time. The non-repeated stimulation is run on all ten.",
"The paper does not say which data were used. The non-repeated stimulation decides, as an assumption: the Results call the recording with repeats \"the white noise checkerboard stimulus analyzed above (155 cells, 50 modes, 69 repeats)\" and say \"We fit the model to the non-repeated data\" (Collective modes are robust to noise, paragraph 2). The whole recording is in `7_movie_and_whole_checkerboard.ipynb`. Folds are (A) 10 s blocks, which decide because they keep the order of time that the model describes, and (B) single bins, on three of the ten folds.")
c=cell(nb,'3-008'); rep(c,'[20, 30, 40, 50, 60, 70, 85], 10, "bins"','[10, 20, 30, 40, 50, 60, 70, 85], 10, "bins"')
cell(nb,'3-009').source="**Result: reproduced.** On the non-repeated stimulation, over 10 folds of blocks, both likelihoods are largest at 60 modes, within 30 to 70, and 70 is nearly as good. At half the iterations the best are 70 and 60. Single folds of four other divisions peak between 60 and 85. The outcome rests on the choice of data, folds and likelihood. With folds of single bins the mixture has its best at 70 and the full HMM at 20, which is outside. On the whole recording (notebook 7) only the full HMM with the repeats kept together, at 70, is inside."
cell(nb,'3-012').source="**Result: partially reproduced.** Six modes are not the best for the simulated data with folds of blocks. The best number is 25 for the full HMM and 20 for the mixture, less than half of the real data's 60 but outside 3 to 9. The curve is flat from 20 to 30. In single folds under four further seeds the full HMM has its best at 20 to 30 and the mixture at 15 to 25. Where it is 30, it is not less than half of 60. With folds of single bins the full HMM has its best at exactly 6 modes, the paper's number, against 20 for the real data, and the mixture at 20 against 70. That reading reproduces this claim, but not the 50 modes of the real data. No reading gives both of the paper's numbers."
sub(nb,"The printed table also gives the whole recording and four more seeds of two folds each.","The printed table also gives folds of single bins, the whole recording and four more seeds of two folds each. One mode is best in all of them.")
c=cell(nb,'3-016')
sub(nb,"| `fig2d-number-of-modes` | Reproduced |\n","")
sub(nb,"| `fig9-ln-model-6-modes` | Not reproduced (rests on an assumption) |","| `fig9-ln-model-6-modes` | Partially reproduced (rests on an assumption) (depends on the seed) |")
i=c.source.index('- The number of Baum-Welch'); j=c.source.index('- Permutation of single bins')
c.source=c.source[:i]+'''- Fits run for 100 Baum-Welch iterations, the count stored with the authors' deposited fits of this recording, as the paper gives none. The best number of modes at 50 iterations is printed beside it.
- The non-repeated stimulation is adopted as an assumption, as the paper describes the 50-mode fit of this recording as a fit to the non-repeated data. The whole recording is in notebook 7.
- Folds of 10 s blocks are adopted as an assumption, as single bins break the order of time that the full HMM likelihood describes. Single bins are run on three folds of the real data and all ten of the LN data.
- The full HMM and the stationary mixture are both shown. With folds of blocks they give the same outcomes.
- The filter has 30 frames of 60 Hz (500 ms), the length of the authors' deposited spike-triggered averages. Each 20 ms bin takes the frames shown before its end.
- The averages computed here match the deposited ones best one frame (17 ms) apart. The offset is the same for every cell and mode, so it moves no comparison between them.
- Only the non-repeated part can be used for the LN model, as the frames of the repeats are not deposited.
'''+c.source[j:]
save(nb,'3_number_of_modes.ipynb')
# ---- 7
nb=load('7_movie_and_whole_checkerboard.ipynb')
c=cell(nb,'7-000'); c.source=c.source.replace('# The best number of modes (','# The number of modes for the movie and for the whole checkerboard recording (')
c.source='\n'.join(l for l in c.source.split('\n') if not l.startswith('| `fig9')).replace('The other claims are in',"The second section gives the whole-recording reading of `fig9-checkerboard-50-modes`, which is tested in `3_number_of_modes.ipynb`.\n\nThe other claims are in")
cell(nb,'7-006').source="**Result: reproduced.** The test likelihood is largest at 40 modes for the full HMM and at 30 for the stationary mixture, inside 30 to 100 and below the 152 cells, with folds of blocks and of single bins. It falls steadily above that, up to 160 modes. Four more seeds give 40 for the full HMM and 30 to 40 for the mixture. The optimum is lower than the paper's 70, which is worse than the best by 0.046 (full HMM) and 0.036 (mixture) nats per bin."
cell(nb,'7-009').source="On the whole recording with ordinary folds the likelihood still rises at 200 modes, the end of the grid, because the test words of the clip have their other repeats in the training data. With the repeats kept together the curve is flat from 70 to 130 modes. The best is 70 for the full HMM, the upper limit of the criterion, and 100 for the mixture, and the four folds peak at 50, 50, 130 and 100. At half the iterations both are best at 130. This reading does not give a clear number, and the outcome of the claim is taken from the non-repeated stimulation (notebook 3)."
c=cell(nb,'7-016'); c.source='''## Summary

| Claim | Outcome |
|---|---|
| `fig2d-number-of-modes` | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Differences from the paper's method, and details taken from elsewhere:

- The number of Baum-Welch iterations is not in the paper (Supplement 2.a.2 says only a fixed total number). 150 is used for the movie and 100 for the checkerboard, the counts stored with the authors' deposited fits. The best number of modes at half of them is printed beside it.
- The grid of modes and the folds are not in the paper. Folds are random 10 s blocks, with random single bins as a variant.
- Folds that keep the repeats together are not in the paper. They are a control for the leak between training and test data.

The problems found in the dataset are shown in `1_movie_modes.ipynb`.'''
save(nb,'7_movie_and_whole_checkerboard.ipynb')
# ---- 4
nb=load('4_modes_against_cells.ipynb')
sub(nb,"For time, five sizes and two repetitions, with 100 iterations, where the paper has thirteen sizes and ten repetitions.","For time, five sizes and two repetitions, where the paper has thirteen sizes and ten repetitions, and 100 iterations, where the authors' deposited fit of this recording has 150. The sets of 30 and 60 cells are run up to 130 modes.")
for i in ('4-006',):
    k=idx(nb,i); c=nb.cells.pop(k); nb.cells.insert(idx(nb,'4-009')+1,c)
cell(nb,'4-006').source="**Result: not reproduced.** The best number of modes falls with the number of cells, with a slope of -0.48 modes per cell for the full HMM and -0.18 for the mixture, where the paper has 0.63. At half the iterations the slopes are -0.63 and -0.23. The likelihood of small sets is very flat. For 30 cells the full HMM has its best at 100 modes, inside the grid. In the two other recordings with 150 cells or more, in one repetition on a coarse grid, no slope is above 0 (-0.46 and -0.17 for the checkerboard, -0.92 and 0.00 for the movie with repeats)."
sub(nb,"- Reduced for time to five sizes (30, 60, 90, 120, 150 cells), two repetitions and 100 iterations, where the legend has steps of 10 cells and 10 repetitions.","- Reduced for time to five sizes (30, 60, 90, 120, 150 cells), two repetitions and 100 iterations, where the legend has steps of 10 cells and 10 repetitions and the deposited fit has 150 iterations.")
sub(nb,"The other recordings were not run, for time.","The two others with at least 150 cells were run in a reduced form (three sizes, four numbers of modes, one repetition, 20 minutes of data).")
save(nb,'4_modes_against_cells.ipynb')
# ---- 5
nb=load('5_receptive_fields.ipynb')
sub(nb,"but too many modes count as different from their cells. The five starts give 33 to 36 intersection modes.","but too many modes count as different from their cells. The five starts give 33 to 36 intersection modes. The error of the radius by the paper's formula (median 1.5 um) is too small: on known fields the true scatter is about 11 to 15 times the formula's error, and drawing the mode's visits again gives 8.3 um. With that error the counts are 27 intersection, 3 union, 2 dipole, 18 independent and 0 noise, so more modes count as independent, as in the paper, but the outcome is the same.")
sub(nb,"but the medians, 16% and 19% there, are out of tolerance.","but the medians, 16% and 19% there, are out of tolerance. The classes are defined by the sign of this difference, so the tests say little by themselves; over all monopole modes the median is -9.8%. With the bootstrap error only 3 union modes are left, 42.1% larger (p = 0.12), and 27 intersection modes, 13.5% smaller, so that under it the claim would not be reproduced.")
sub(nb,"The independent median rests on 4 modes.","The independent median rests on 4 modes. With the bootstrap error the medians are 250, 141, 166 (18 modes) and 153, and the outcome is the same.")
cell(nb,'5-016').source="**Result: blocked.** By the paper's formula for the error only 4 modes are classed as independent, and with fewer than 6 pairs a two-sided signed-rank test cannot give p below 0.05 (the smallest possible is 0.125 with 4), so it could not fail. The median difference is -0.3% (p = 0.62). With the bootstrap error, which is not the paper's method, 18 modes are independent and do not differ from their cells (-2.6%, p = 0.87; p from 0.32 to 0.87 over the five starts), as the paper says. With the formula's error taken 6, 8 or 10 times, 6, 8 and 15 modes are independent, with p = 0.16, 0.25 and 0.01."
sub(nb,"but 3 are OFF and 5 ON where the paper has 6 and 2.","but 3 are OFF and 5 ON where the paper has 6 and 2. With the bootstrap error 26 of 27 intersection modes are OFF, and 1 union mode is OFF and 2 ON.")
sub(nb,"One of two is not most.","One of two is not most. With the full smoothing kernel both dipole modes have active cells of both types and pass, so the outcome rests on the kernel. It also depends on the start.")
sub(nb,"- The Gaussian of 1 check standard deviation is cut to 3 x 3 checks, the default size of MATLAB's fspecial and closest to the paper's median cell radius (153 um against 143; 169 um with a full kernel). The paper gives no kernel size, so this is assumed, and both are shown.",
"- The Gaussian of 1 check standard deviation is cut to 3 x 3 checks, the default size of MATLAB's fspecial and closest to the paper's median cell radius (153 um against 143; 169 um with a full kernel). The paper gives no kernel size, so this is assumed, and both are shown. The smaller kernel gives smaller radii, for modes and cells alike. Only the outcome of `fig10c-dipole-modes` changes with it.\n- The error of the radius uses the variances of an ordinary least-squares fit, which follows the paper's text (Supplement 3.a.1, Eq. 35, and 3.b, Eq. 39) and is assumed. It treats smoothed and interpolated points as independent and is several times too small. A bootstrap over the mode's visits is shown as a second reading.\n- The averages computed here match the deposited ones best one frame (17 ms) apart. The offset is the same for cells and modes.\n- The model at 50 iterations is shown beside the one at 100.")
save(nb,'5_receptive_fields.ipynb')
# ---- 6
nb=load('6_repeats.ipynb')
sub(nb,"White noise is still the lowest, and two modes of the bar exceed 0.80 (best 0.825).","White noise is still the lowest, and two modes of the bar exceed 0.80 (best 0.825). Binning each repeat from its own onset does not change this (0.562, 0.601 and 0.533, in the cell on onsets below).")
sub(nb,"Five partitions give 0.171 to 0.175.","Five partitions give 0.171 to 0.175. The mode probabilities of the partition do not come out \"extremely close\" to the true ones, as the paper says of its own (Methods, Random partition). They correlate at 0.32, because the silent word (0.075 of the bins) is more probable than any mode (largest 0.0375), fits in none, and goes to a random mode by the paper's rule. Without that mode the correlation is 0.84.")
sub(nb,"- The repeat claims share one fit per recording","- Repeats are cut from one 20 ms grid over the whole recording, so onsets differ by up to one bin. Repeats binned from their own onset are shown as a check.\n- The repeat claims share one fit per recording")
save(nb,'6_repeats.ipynb')
# ---- README, entry.yaml
p=D+'README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("including its tail. | Partially reproduced |","including its tail. | Not reproduced |")
r("far fewer than the real data. | Not reproduced |","far fewer than the real data. | Partially reproduced |")
i=s.index('- `1_movie_modes.ipynb`')
s=s[:i]+'''- `1_movie_modes.ipynb`: collective modes of the non-repeated movie, about 5 minutes.
- `2_movie_performance.ipynb`: how well the model predicts held-out movie data, about 15 minutes.
- `3_number_of_modes.ipynb`: the best number of modes for the checkerboard, about 25 minutes.
- `4_modes_against_cells.ipynb`: number of modes against number of cells, about 15 minutes.
- `5_receptive_fields.ipynb`: receptive fields of the checkerboard modes, about 8 minutes.
- `6_repeats.ipynb`: reliability of modes over stimulus repeats, about 15 minutes.
- `7_movie_and_whole_checkerboard.ipynb`: the best number of modes for the movie, and for the whole
  checkerboard recording with its repeats, about 20 minutes.
- `treehmm.py`: loading, the model and the measures. `rf.py`: receptive fields.
'''
open(p,'w').write(s)
p=D+'entry.yaml'; s=open(p).read()
r("title: The best number of modes\n  runtime_minutes: 20","title: The best number of modes for the checkerboard\n  runtime_minutes: 25")
r("title: How well the model predicts held-out movie data\n  runtime_minutes: 20","title: How well the model predicts held-out movie data\n  runtime_minutes: 15")
r("title: Number of modes against number of cells\n  runtime_minutes: 10","title: Number of modes against number of cells\n  runtime_minutes: 15")
r("title: Reliability of modes over stimulus repeats\n  runtime_minutes: 13\n","title: Reliability of modes over stimulus repeats\n  runtime_minutes: 15\n- path: 7_movie_and_whole_checkerboard.ipynb\n  title: The best number of modes for the movie and the whole checkerboard recording\n  runtime_minutes: 20\n")
open(p,'w').write(s)
E
cp -r entries/prentice-2016 $TMPDIR/entry_code; python3 $TMPDIR/edit3.py && grep -rn -i "—\|\brather\b" entries/prentice-2016/ | grep -v lock | head; grep -n "end of the bin\|before its start\|side=" entries/prentice-2016/treehmm.py; sed -i 's/print(f"\[{(time/print(f"[{(time/' entries/prentice-2016/3_number_of_modes.ipynb; python3 tools/entry.py check entries/prentice-2016 | tail -8; rm -rf entries/prentice-2016/__pycache__; date -u
```

```
778:    index of the last frame shown before the end of the bin."""
785:        f = np.searchsorted(self.peak, (bins + 1) * BIN, side="right") - 1
error: attempts/prentice-2016-01.yaml: no cell tagged 'claim:fig2d-number-of-modes' in 3_number_of_modes.ipynb
1 error(s)
Mon Dec 28 13:13:52 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='attempts/prentice-2016-01.yaml'; s=open(p).read()
i=s.index('- claim: fig2d-number-of-modes'); j=s.index('- claim:',i+5)
s=s[:i]+s[i:j].replace('3_number_of_modes.ipynb','7_movie_and_whole_checkerboard.ipynb')+s[j:]
open(p,'w').write(s)
E
date -u; python3 tools/entry.py all entries/prentice-2016 2>&1 | tail -20; date -u
```

```
Mon Dec 28 13:14:02 UTC 2026
Installed kernelspec registry-prentice-2016 in executed/prentice-2016/.venv/share/jupyter/kernels/registry-prentice-2016
0 error(s)
pass  1_movie_modes.ipynb  (167 s)
pass  2_movie_performance.ipynb  (503 s)
pass  3_number_of_modes.ipynb  (1583 s)
pass  4_modes_against_cells.ipynb  (538 s)
pass  5_receptive_fields.ipynb  (513 s)
pass  6_repeats.ipynb  (798 s)
pass  7_movie_and_whole_checkerboard.ipynb  (1066 s)
Mon Dec 28 14:40:26 UTC 2026
```

**Agent**

All seven notebooks passed in 86 minutes. Next I'm checking the new outputs against the conclusions I wrote beforehand.

**Agent calls Bash**

```bash
cd executed/prentice-2016; python3 $TMPDIR/dump.py 3_number_of_modes.ipynb | grep -E "best M|less than half|^\[|--- out: \[" | cut -c1-420; echo =====7; python3 $TMPDIR/dump.py 7_movie_and_whole_checkerboard.ipynb | grep -E "best M|repeats kept|^\[" | cut -c1-420; echo ====4; python3 $TMPDIR/dump.py 4_modes_against_cells.ipynb | grep -E "slope [-0-9]"
```

```
--- out: non-repeated           (a) full HMM: best M  60 | 1: -1.3715  20: -0.1412  40: -0.0357  50: -0.0229  55: -0.0164  60: -0.0042  65: -0.0124  70: -0.0044  85: -0.0099 | per fold [85 60 60 70 60 60 70 70 60 55] | within 1 sd (0.0051): 60 to 70 | at half the iterations: 70
non-repeated           (b) mixture : best M  60 | 1: -0.7637  20: -0.0427  40: -0.0078  50: -0.0085  55: -0.0117  60: -0.0046  65: -0.0098  70: -0.0050  85: -0.0103 | per fold [40 65 60 70 55 60 65 65 60 55] | within 1 sd (0.0066): 40 to 85 | at half the iterations: 60
--- out: single bins, 3 folds   (a) full HMM: best M  20 | 10: -0.0210  20: 0.0000  30: -0.0046  40: -0.0224  50: -0.0340  60: -0.0438  70: -0.0546  85: -0.0809 | per fold [20 20 20] | within 1 sd (0.0000): 20 to 20 | at half the iterations: 30
single bins, 3 folds   (b) mixture : best M  70 | 10: -0.0972  20: -0.0394  30: -0.0194  40: -0.0151  50: -0.0130  60: -0.0025  70: -0.0021  85: -0.0108 | per fold [70 60 60] | within 1 sd (0.0015): 60 to 70 | at half the iterations: 70
seed +1000             (a) full HMM: best M  85 | 40: -0.0468  60: -0.0140  70: -0.0207  85: 0.0000 | at half the iterations: 85
seed +1000             (b) mixture : best M  85 | 40: -0.0088  60: -0.0085  70: -0.0113  85: 0.0000 | at half the iterations: 85
seed +2000             (a) full HMM: best M  70 | 40: -0.0577  60: -0.0241  70: 0.0000  85: -0.0151 | at half the iterations: 70
seed +2000             (b) mixture : best M  70 | 40: -0.0209  60: -0.0220  70: 0.0000  85: -0.0072 | at half the iterations: 70
seed +3000             (a) full HMM: best M  85 | 40: -0.0258  60: -0.0022  70: -0.0162  85: 0.0000 | at half the iterations: 85
seed +3000             (b) mixture : best M  60 | 40: -0.0088  60: 0.0000  70: -0.0077  85: -0.0042 | at half the iterations: 85
seed +4000             (a) full HMM: best M  70 | 40: -0.0378  60: -0.0066  70: 0.0000  85: -0.0045 | at half the iterations: 70
seed +4000             (b) mixture : best M  60 | 40: -0.0104  60:
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/prentice-2016; python3 $TMPDIR/dump.py 2_movie_performance.ipynb | grep -E "minus K-pairwise|75 iter|^split|HMM75|within a factor of 2 at" | cut -c1-330; echo ===5; python3 $TMPDIR/dump.py 5_receptive_fields.ipynb > $TMPDIR/f5.txt; for t in "bootstrap start 0" "median: formula" "true scatter" "3x3, 6 sd " "3x3, 10 sd "; do grep -F "$t" $TMPDIR/f5.txt | head -9 | cut -c1-260; done; grep -A4 "by bootstrap, 2 sd" $TMPDIR/f5.txt | cut -c1-330; grep -A2 "by bootstrap:" $TMPDIR/f5.txt; echo; cmp <(sed -n '/5-010/,/5-024/p' $TMPDIR/dev/n5.txt | grep "start 0" ) <(grep "start 0" $TMPDIR/f5.txt | grep -v "^print\|^for\|^start 0 *(a) delay" ) | head -2; echo ===6; python3 $TMPDIR/dump.py 6_repeats.ipynb | grep -E "onset within|most probable words|without the mode|correlation 0.3"; echo ==1; python3 $TMPDIR/dump.py 1_movie_modes.ipynb > $TMPDIR/n1b.txt; diff $TMPDIR/n1.txt $TMPDIR/n1b.txt | head; python3 $TMPDIR/dump.py 6_repeats.ipynb | diff $TMPDIR/n6.txt - | grep "^<" | head; python3 $TMPDIR/dump.py 2_movie_performance.ipynb | diff $TMPDIR/d2.txt - | grep "^<" | cut -c1-200| head -60
```

```
/bin/bash: line 1: cd: executed/prentice-2016: No such file or directory
    for nm, lp in (("HMM", m.log_word(U)), ("HMM75", m.snap[75].log_word(U)), ("KP", kpairwise_logp(K, U)), ("RI", R.logp(U))):
splits = run_jobs([dict(how=h, split=s, M=70) for h, k in (("blocks", 10), ("bins", 4)) for s in range(k)], split_job)
for h, v in show("all", ("HMM", "HMM75", "KP")):
    print(f"         HMM minus K-pairwise: median {np.median(d):.4f}, {d.min():.4f} to {d.max():.4f}; HMM higher in {(d > 0).sum()} of {len(d)} splits")
    d = v["HMM75"] - v["KP"]
    print(f"         HMM at 75 iterations minus K-pairwise: median {np.median(d):.4f}, {d.min():.4f} to {d.max():.4f}; HMM higher in {(d > 0).sum()} of {len(d)} splits")
  blocks HMM median -13.0637 (-13.1909 to -12.8754); HMM75 median -13.0630 (-13.1914 to -12.8750); KP median -13.0441 (-13.1886 to -12.8712)
         HMM minus K-pairwise: median -0.0127, -0.0302 to -0.0023; HMM higher in 0 of 10 splits
         HMM at 75 iterations minus K-pairwise: median -0.0118, -0.0304 to -0.0020; HMM higher in 0 of 10 splits
  bins   HMM median -13.0760 (-13.1119 to -12.9970); HMM75 median -13.0735 (-13.1102 to -12.9947); KP median -13.0493 (-13.0870 to -12.9738)
         HMM minus K-pairwise: median -0.0257, -0.0269 to -0.0232; HMM higher in 0 of 4 splits
         HMM at 75 iterations minus K-pairwise: median -0.0237, -0.0242 to -0.0209; HMM higher in 0 of 4 splits
    print(f"split {s}, {n:4d} steps: test {r['test']:.4f}, HMM minus K-pairwise {h - r['test']:+.4f}; training {r['train']:.4f}; constraint errors: means {r['means']:.2f}, pairs {r['pairs']:.2f}; error of the normalization {r['err']:.4f} nats")
--- out: split 0,  100 steps: test -12.8737, HMM minus K-pairwise -0.0246; training -12.9780; constraint errors: means 0.81, pairs 0.69; error of the normalization 0.0052 nats
split 0,  200 steps: test -12.8795, HMM minus K-pairwise -0.0188; training -12.9644; constraint errors: means 0.71, pairs 0.59; error of the normalization 0.004
[... 151 more lines not kept]
```

**Agent**

Every number quoted in the conclusions matches the final run. Now I'm writing the record: outcomes, notes, deviations, findings and the verification round, plus the reader question.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rec.py <<'E'
import yaml,re
P='attempts/prentice-2016-01.yaml'
raw=open(P).read(); d=yaml.safe_load(raw)
dump=lambda x: yaml.dump(x,sort_keys=False,width=105,allow_unicode=True)
print('round trip identical:',dump(d)==raw)
O={o['claim']:o for o in d['outcomes']}
before={k:o['outcome'] for k,o in O.items()}
def note(c,a,b):
    assert O[c]['notes'].count(a)==1,(c,a); O[c]['notes']=O[c]['notes'].replace(a,b)
def add(c,t): O[c]['notes']=O[c]['notes'].rstrip()+' '+t
def dev(c,start,new):
    L=O[c]['deviations']; k=[i for i,x in enumerate(L) if x.startswith(start)]; assert len(k)==1,(c,start,k); L[k[0]]=new
def flag(o,k,v):
    o.pop(k,None); o[k]=v

# 1
add('fig4a-dwell-times',"On the fit made here that formula gives 23.8 to 83.2 ms, so that only the longest would be within tolerance and the outcome would be partial. The claims file does not list it, and a reader is asked whether it should (questions/prentice-2016.yaml).")
# 2
note('fig6a-hmm-beats-k-pairwise'," A less converged fit would score lower."," In two splits run with 100 to 1600 steps the HMM is lower at every number of steps, by 0.001 to 0.025, and the shorter fits score higher on the test half, not lower. In one of them the smallest gaps (0.001 and 0.002) are below the error of the normalization (0.004 to 0.006). The HMM at 75 iterations gives the same order in all splits.")
half2="A fit of 75 iterations gives the same result."
for c in ('fig7bc-moments-reproduced','fig7d-word-probabilities'): add(c,half2)
add('fig7d-word-probabilities',"Words with 4 or 5 counts are underestimated more (median ratio 0.57).")
add('fig7-tree-improves-moments',"Fits of 75 iterations give 0.899 and 0.693 against 0.938 and 0.767.")
add('fig7e-low-count-words-underestimated',"The first two parts are the same for a fit of 75 iterations.")
o=O['fig7f-spike-count-distribution']; o['outcome']='not_reproduced'
o['notes']="The predicted distribution is within a factor of 2 of the measured one at 22 of the 24 counts seen 10 times or more, and fails at k = 22 and 23, where the ratio of model to measured falls to 0.36. The criterion asks for every count and has no rule for a partial outcome, and the tail is what the legend points to. Above the last count seen 10 times the model has 1.2e-4 and the data 4.4e-4. All five seeds (lowest ratio 0.26 to 0.47), the split by single bins and the fit of 75 iterations fail somewhere at k of 19 or more. The bulk is predicted well and the tail is underestimated, though far less than for shuffled cells."
for c,x in O.items():
    if x.get('notebook')=='2_movie_performance.ipynb':
        for i,t in enumerate(x.get('deviations',[])): x['deviations'][i]=t.replace('a fit of 75 iterations is shown beside it.','fits of 75 iterations are shown beside it.')
# 3, 7
add('fig2d-number-of-modes',"The likelihood falls steadily above the best, up to the end of the grid at 160 modes. At 75 iterations the best are 50 (full HMM) and 40 (mixture).")
o=O['fig9-checkerboard-50-modes']; o['measured']=60
o['notes']="On the non-repeated stimulation, over 10 folds of blocks, both likelihoods are largest at 60 modes, within 30 to 70, with 70 nearly as good. At half the iterations the best are 70 and 60. The outcome is the one of the adopted reading, and others differ. With folds of single bins (three folds) the mixture has its best at 70 and the full HMM at 20, outside. On the whole recording with ordinary folds the likelihood still rises at 200 modes, the edge of the grid, because repeats of the test data are in the training data. With the repeats kept together (four of ten folds) the curve is flat from 70 to 130, with the best at 70 for the full HMM and 100 for the mixture. The four further seeds are one fold each, for time. They give 70 to 85 (full HMM) and 60 to 85 (mixture), so some are outside 30 to 70. The question for the authors is which data, folds and likelihood Figure 9 used."
dev('fig9-checkerboard-50-modes','The non-repeated stimulation',"The non-repeated stimulation is adopted as an assumption. The Results call the recording with repeats \"the white noise checkerboard stimulus analyzed above (155 cells, 50 modes, 69 repeats)\" and say \"We fit the model to the non-repeated data\" (Collective modes are robust to noise, paragraph 2). The whole recording, which the claims file lists first, is in 7_movie_and_whole_checkerboard.ipynb, on one ordinary fold and on four folds that keep the repeats together.")
o['deviations'].append("Folds of 10 s blocks are adopted as an assumption, as the paper does not say how folds are formed and single bins break the order of time that the full HMM likelihood describes. Single bins are run on three folds.")
o=O['fig9-ln-model-6-modes']; o['outcome']='partially_reproduced'; o['measured']=[25,20]
o['notes']="With folds of blocks the best number of modes for the simulated data is 25 for the full HMM and 20 for the mixture, less than half of the real data's 60 but outside 3 to 9, so the outcome is partial. The curve is flat from 20 to 30. Single folds under the four other seeds give 30, 25, 30 and 20 for the full HMM and 25, 15, 25 and 20 for the mixture. Where the full HMM gives 30, that is not less than half of 60, and the claim would not be reproduced. With folds of single bins (all ten) the full HMM has its best at 6 modes, the paper's number, against 20 for the real data, and the mixture at 20 against 70. That reading reproduces this claim but not the 50 modes of the real data, and no reading gives both of the paper's numbers. The first run had no point between 20 and 30 and gave 30 for the full HMM, hence the earlier outcome of not reproduced."
dev('fig9-ln-model-6-modes','The filter has 30',"The filter has 30 frames of 60 Hz (500 ms), the length of the authors' deposited spike-triggered averages. Each 20 ms bin takes the frames shown before its end.")
dev('fig9-ln-model-6-modes','The likelihood that',"Folds of 10 s blocks are adopted as an assumption, as the paper does not say how folds are formed. Under them the full HMM and the mixture give the same outcome. With folds of single bins and the full HMM the claim would be reproduced.")
flag(o,'seed_sensitive',True)
note('fig9-shuffled-1-mode',"on the whole recording too, and under all five seeds.","on the whole recording too, with folds of single bins, at half the iterations, and under all five seeds.")
# 4
o=O['figs2-modes-against-cells']; o['measured']=[-0.483,-0.183]
o['notes']="The best number of modes falls with the number of cells, with a slope of -0.48 modes per cell for the full HMM and -0.18 for the mixture, where the paper has 0.63. At half the iterations the slopes are -0.63 and -0.23. The likelihood of small sets is very flat, and for 30 cells the full HMM's best is at 100 modes, inside the grid. The slopes of the two repetitions are -0.45 and -0.52 (full HMM), -0.40 and 0.03 (mixture). The two other recordings with 150 cells or more, run in a reduced form, have no slope above 0 (-0.46 and -0.17; -0.92 and 0.00). The five-seed rule was not applied; the repetitions are the only spread."
o['deviations']=["Reduced for time to five sizes (30, 60, 90, 120, 150 cells), two repetitions and 100 iterations, where the legend has steps of 10 cells and 10 repetitions and the authors' deposited fit of this recording has 150 iterations.",
 "The recording is not named; the 152-cell movie is used, the claims file's first reading. The two others with at least 150 cells were run with three sizes, four numbers of modes, one repetition and 20 minutes of data."]
# 5
err="The error of the radius uses the variances of an ordinary least-squares fit, MSE (J'J)^-1. This is assumed from the supplement, which takes the variances \"estimated via our fitting procedure\" (3.b, Eq. 39) and each point of the smoothed field as \"independently distributed\" (3.a.1, Eq. 35). It is too small, as smoothed and interpolated points are not independent. A bootstrap over the mode's visits, not the paper's method, is shown as a second reading."
for c in ('fig10-mode-types','fig10-union-intersection-size','fig10-radii','figs4-independent-modes-match-cells','fig10-mode-polarity'): O[c]['deviations'].append(err)
note('fig10-mode-types',"The radius errors by propagation are small here (median 1.5 um). At 10 standard deviations the counts would be 26, 7, 2 and 15, near the paper's, which suggests a different scale of the error.","The paper's formula for the error of the radius gives a median of 1.5 um, which is too small. On known fields the true scatter is 11 to 15 times the formula's error, and a bootstrap over each mode's visits gives 8.3 um. With the bootstrap error the counts are 27, 3, 2, 18 and 0, and the outcome is the same, in all five starts. At 10 times the formula's error they would be 26, 7, 2, 15 and 0.")
add('fig10-union-intersection-size',"The classes are defined by the sign of this difference, so the tests say little by themselves; over all monopole modes the median is -9.8%. With the bootstrap error only 3 union modes are left (42.1% larger, p = 0.12) and 27 intersection modes (13.5% smaller, p = 7.5e-9), and under that reading the claim would not be reproduced.")
add('fig10-radii',"With the bootstrap error the medians are 250, 141 and 166 um (18 independent modes), and the outcome is the same.")
O['figs4-independent-modes-match-cells']['notes']="By the paper's formula for the error only 4 modes are classed as independent, and with fewer than 6 pairs a two-sided signed-rank test cannot give p below 0.05 (the smallest possible is 0.125 with 4), so it could not fail. The median difference is -0.3% (p = 0.62). Too few units for the claim's own test. With the bootstrap error, which is not the paper's method, 18 modes are independent and do not differ from their cells (-2.6%, p = 0.87; p from 0.32 to 0.87 over the five starts), which agrees with the paper. With 6, 8 and 10 times the formula's error 6, 8 and 15 modes are independent, with p = 0.16, 0.25 and 0.01."
add('fig10-mode-polarity',"With the bootstrap error 26 of 27 intersection modes are OFF, and 1 union mode is OFF and 2 are ON.")
note('fig10c-dipole-modes',"With the full kernel both dipole modes pass.","With the full smoothing kernel both dipole modes pass, so the outcome rests on the kernel assumed.")
# 6
add('fig11b-information-efficiency',"With each repeat binned from its own onset the medians are 0.562, 0.601 and 0.533.")
add('fig11-modes-exceed-cells',"With each repeat binned from its own onset the values are 0.562 and 0.690 for modes and 0.420 and 0.677 for cells.")
al="Repeats are cut from one 20 ms grid over the whole recording, so onsets differ by up to one bin between repeats."
for c in ('fig11b-information-efficiency','fig11-modes-exceed-cells'): O[c]['deviations'].append(al)
add('fig11e-random-partition',"The mode probabilities of the partition correlate at only 0.32 with the true ones, where the paper calls its own \"extremely close\" (Methods, Random partition). The silent word (0.075 of the bins) is more probable than any mode (largest 0.0375), so by the paper's rule it goes to a random mode. Without that mode the correlation is 0.84.")

# findings: order kept, new one at the end
F=d['findings']
f=next(x for x in F if x['statement'].startswith('Which data did the cross-validation')); f['statement']="Which data did the cross-validation of Figure 9 use, the whole recording or the non-repeated part, how were the folds formed (blocks of time or single bins), and which likelihood was used, that of the sequence or of the stationary mixture? The best number of modes depends on all three. With single bins and the sequence likelihood the LN data give the paper's 6, but the real data give 20."
f=next(x for x in F if x['statement'].startswith('How large was the smoothing kernel')); f['statement']="How large was the smoothing kernel of the receptive fields, and how was the root mean squared error scaled in the error of the radii (Supplement 3)? With the formulas as printed, few modes count as independent (4 of 50). The formulas take neighbouring points as independent, which they are not after smoothing and interpolation, and on known fields the error comes out 11 to 15 times too small."
F.append(dict(kind='methods_unavailable',about='paper',statement="How was the silent word assigned in the random partition (Methods, Random partition)? The text says that the words left over when no mode has room had tiny probabilities. In the repeated movie the silent word is more probable (0.075) than any mode of the fit made here (largest 0.0375), so the rule as printed sends it to a random mode, and the mode probabilities are not close to the true ones."))

# verification
rep=open('transcripts/prentice-2016/verifier-1-report.md').read()
rows=re.findall(r'^\| ([a-z0-9-]+) \| (reproduced|partially_reproduced|not_reproduced|blocked)(?: \(other\))? \| (.+?) \|$',rep,re.M)
assert len(rows)==47 and {r[0] for r in rows}==set(O),len(rows)
extra={
'fig10-mode-types':"Problem 1: the variance MSE (J'J)^-1 treats smoothed, 4x-interpolated pixels as independent. In a synthetic test the true scatter of the radius was 7.3 um, where the function reported 0.6 um. The 2 sd class boundary is therefore too narrow, which inflates intersection and empties independent. At 10 sd the counts are 26 / 7 / 2 / 15 / 0, all within tolerance. The assumption is stated, but its bias is not.",
'fig9-checkerboard-50-modes':"Problem 2: the first-listed whole-recording reading was run on one of ten folds, and its best M is the top of the grid, so the optimum is not located. Problem 7: single-bin folds were not run for the Figure 9 claims, and this is not stated.",
'fig9-ln-model-6-modes':"Problem 3: the grid has no point between 20 and 30, and 20 and 30 differ by only 0.0004 under the full HMM. The \"less than half of 60\" test turns on this.",
'fig2d-number-of-modes':"Problem 4: the criterion requires a grid reaching above 152; it stops at 100. The curves fall steadily past 40.",
'figs2-modes-against-cells':"Problem 5: the run is reduced to 5 sizes, 2 repetitions and 100 iterations; the grid stops at 75, the optimum for 30 cells; the other recordings with at least 150 cells were not run.",
'fig6a-hmm-beats-k-pairwise':"Problem 8: the algorithm is the author's own, stated as an assumption. It fits its constraints to within about 0.6 sampling errors. The smallest single-split gap (0.0023) is within its normalization error (about 0.005), but the other evidence is consistent. Whether the result depends on convergence could not be checked.",
'fig11e-random-partition':"Problem 9: the partition's mode probabilities correlate only 0.32 with the true weights (largest difference 0.066), where the paper says they are \"extremely close\". The notebook prints this without comment.",
'fig4a-dwell-times':"Problem 11: the formula 20 p/(1-p), which is not a listed reading, gives 19.8 to 76.7 ms on the deposited model, matching the paper's 20 and 77. The paper's number probably uses it, so the readings may be incomplete. With the notebook's own fit it gives 23.8 to 83.2 ms, so only the maximum would pass.",
'fig10c-dipole-modes':"Problem 10: the 3x3 kernel truncates a 1-check Gaussian and biases radii low. The full kernel changes no outcome except this one, where both dipole modes would pass under (a).",
'fig11b-information-efficiency':"Problem 12: repeats are cut on a global 20 ms grid, so onsets can be misaligned by up to one bin.",
'mode-temporal-profiles-slower':"Problem 13: the spike-triggered averages match the deposited ones best at a one-frame shift (0.628 against 0.511). The offset applies equally to cells and modes.",
'figs4-independent-modes-match-cells':"A partial test is possible: at 8 to 10 sd there are 8 to 15 independent modes, but the notebook prints no signed-rank test for them.",
}
resp={
'fig7f-spike-count-distribution':"Changed from partially reproduced to not reproduced. The criterion has one rule, a factor of 2 at every count, and every fit fails it in the tail that the legend points to. A result at 75 iterations was added and fails too.",
'fig9-checkerboard-50-modes':"Kept as reproduced, resting on an assumption, and the disagreement is recorded. The paper describes the 50-mode fit of this recording as a fit to the non-repeated data, and there both likelihoods agree over ten folds; the notes and the notebook now give this reason. The whole recording was run further, in a new notebook. With ordinary folds its likelihood still rises at 200 modes. With the repeats kept together (four folds) it is flat from 70 to 130, best at 70 (full HMM) and 100 (mixture). Points at 55 and 65 modes, half the iterations and three folds of single bins were added. With single bins the full HMM has its best at 20, outside the range, and the mixture at 70. The notes say that other readings differ.",
'fig9-ln-model-6-modes':"Changed from not reproduced to partially reproduced. A point at 25 modes was added on all ten folds and is the best for the full HMM, less than half of 60. Two of the four further seeds give 30, so the outcome is marked as depending on the seed. Folds of single bins were added and give the paper's 6 modes with the full HMM; this is stated in the notes and in the question to the authors.",
'fig2d-number-of-modes':"No change of outcome. The grid now reaches 160 modes, and the best number at half the iterations is printed. The claim moved to 7_movie_and_whole_checkerboard.ipynb, to keep every notebook under an hour.",
'figs2-modes-against-cells':"No change of outcome. The sets of 30 and 60 cells now run to 130 modes, where the best for 30 cells is 100, inside the grid. The slopes are -0.48 and -0.18. Results at 50 iterations and a reduced run of the two other recordings were added, with no slope above 0. Thirteen sizes, ten repetitions and 150 iterations were not run, for time.",
'fig6a-hmm-beats-k-pairwise':"No change of outcome. Two splits were run with 100 to 1600 steps. The HMM is lower at each, though in one split by less than the normalization error at two of them. The earlier note that a less converged fit would score lower was wrong and is corrected. The HMM at 75 iterations was added.",
'fig11e-random-partition':"No change of outcome. The notebook now shows and explains the mismatch (the silent word is more probable than any mode), and a question to the authors was added to the findings.",
'fig4a-dwell-times':"No change of outcome. The notebook now gives the formula's result on the fit made here, and a question for a reader was added to questions/prentice-2016.yaml.",
'fig10-mode-types':"No change of outcome. The formula follows the paper's text (Supplement 3.a.1 and 3.b), so it still decides, and is now marked as an assumption that is several times too small, with a test on known fields. A bootstrap over each mode's visits was added as a second reading for every claim that uses the classes. It gives 27 / 3 / 2 / 18 / 0, also partial.",
'fig10-union-intersection-size':"No change of outcome. The notebook now says that the classes make the tests nearly circular and gives the result with the bootstrap error, under which only 3 union modes are left (p = 0.12) and the claim would not be reproduced.",
'fig10-radii':"No change of outcome. The medians with the bootstrap error were added and give the same outcome.",
'figs4-independent-modes-match-cells':"Kept as blocked, as the error by the paper's formula decides for all these claims. Signed-rank tests at 4, 6, 8 and 10 sd and with the bootstrap error were added. The latter has 18 independent modes and p = 0.87, and would reproduce the claim.",
'fig10-mode-polarity':"No change of outcome. The counts with the bootstrap error were added.",
'fig10c-dipole-modes':"No change of outcome. The notes and the notebook now say that the outcome rests on the kernel.",
'fig11b-information-efficiency':"No change of outcome. Repeats binned from their own onset were added and give 0.562, 0.601 and 0.533. Why white noise is not at 0.44 stays open, as the deposited fit does not match the recording.",
'fig11-modes-exceed-cells':"No change of outcome. Repeats binned from their own onset were added and give the same result.",
'mode-temporal-profiles-slower':"No change of outcome. The one-frame offset is now stated in the notebook, and the model at 50 iterations was added (width 164 against 145 ms, p = 0.024).",
'cell-types-off-on':"No change.",
'fig9-shuffled-1-mode':"No change of outcome. Folds of single bins and half the iterations were added; one mode is best in all.",
}
for c in ('fig7bc-moments-reproduced','fig7-tree-improves-moments','fig7d-word-probabilities','fig7e-low-count-words-underestimated'):
    resp[c]="No change of outcome. The result at 75 iterations was added (the report's problem 6) and agrees."
res=[]
for c,o,r in rows:
    x=dict(claim=c,agrees=before[c]==o,outcome=o,reason=r.strip()+(' '+extra[c] if c in extra else ''),response=resp.get(c,"No change."))
    res.append(x)
print('disagree:',[x['claim'] for x in res if not x['agrees']])
d['verifications']=[dict(date='2026-12-28',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)',
 reviewed="The first run's six executed notebooks with the conclusion cells and the summaries removed, the helper modules and the claims file, with the paper under paper/. The verifier did not see the stated outcomes, so `agrees` compares its outcome with the one the record held then. Its report is transcripts/prentice-2016/verifier-1-report.md.",results=res)]
s=dump(d); assert '—' not in s; open(P,'w').write(s)
from collections import Counter; print(Counter(o['outcome'] for o in d['outcomes'])); print(re.findall(r'.*\brather\b.*',s,re.I))
E
cp attempts/prentice-2016-01.yaml $TMPDIR/rec_before.yaml; python3 $TMPDIR/rec.py
cat > questions/prentice-2016.yaml <<'E'
# Questions from attempt prentice-2016-01 (author revision after verifier round 1, 2026-12-28) about the
# claims file claims/prentice-2016.yaml. Asked under docs/protocol.md, Author, step 1.6, and "Hand over
# for verification". The attempt tested the claim as the file has it.
dataset: dryad:1f1rc
paper: doi:10.1371/journal.pcbi.1005148
questions:
- claim: fig4a-dwell-times
  asked: 2026-12-28
  question: The criterion reads the average dwell time as (a) 20 ms / (1 - p) or (b) the mean length of a mode's
    runs in the Viterbi path. In 20 ms bins both are at least 20 ms, and reach the paper's shortest value of
    20 ms only when a mode is never kept for a second bin, which hardly fits a matrix "dominated by the
    diagonal elements". Should the criterion also list (c) 20 ms x p / (1 - p), the expected time in the mode
    after its first bin?
  passage: Results, Qualitative structure of the model, paragraph 5 ("This matrix was dominated by the diagonal
    elements ... The median probability of remaining in the same mode on a subsequent time step was 0.70.
    The average dwell time spent in the same mode ranged from 20 ms to 77 ms.").
  why: The verifier of round 1 raised it (report, problem 11). On the authors' deposited model (c) gives 19.8 to
    76.7 ms, the paper's range, where (a) gives 39.8 to 96.7 ms. On the attempt's own fit (a) and (b) are out
    of tolerance at both ends, and (c) gives 23.8 to 83.2 ms, of which only the longest is within tolerance.
    With (c) listed the outcome would change from not reproduced to partially reproduced.
E
grep -rn "questions/" tools/*.py | head -5; python3 tools/entry.py check entries/prentice-2016 | tail; python3 tools/entry.py handover entries/prentice-2016 | tail -3; python3 tools/entry.py run entries/prentice-2016 | tail -2; git diff --stat; git status --short | grep -v "^??"; git status --short questions entries attempts; date -u
```

Result: not kept, because it reads the paper's text.

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the author of reproduction attempt `prentice-2016-01` (entry `entries/prentice-2016`) in the encore registry (repo root ` shell cwd is now `executed/prentice-2016`, so use absolute paths or cd back). The task is **author-revise-1**: answer the round-1 verifier report `transcripts/prentice-2016/verifier-1-report.md`, following docs/protocol.md step 6. User's instructions:
- For each point in the report: fix it, or say why not. Add any output asked for. Where the verifier disagrees with an outcome, change it and say why, or keep it and record the disagreement.
- Re-run with `python tools/entry.py all entries/prentice-2016` and make every conclusion match the new numbers.
- Record the round under `verifications` in the attempt record: for **each claim** (all 47): whether the verifier agreed, the outcome it would give, its reason in its own words (quote or closely paraphrase the report, add nothing), and what I changed under `response`. (Round 2 only: `findings` review of critical findings; not needed now. In round 1 outcomes may change.)
- Keep the record's findings in their order; add new ones at the end.
- Do not change any claim's statement, expected values or criterion. Take missing method details from the paper with cited passages. Where the verifier reports a place where the claims file misreads the paper, add it to `questions/prentice-2016.yaml`, do not change the claim.
- Unreasonable assumption: revise it, or block as `methods_underspecified` if no choice is defensible.
- Prose plain: **no em dashes, never the word "rather"**. YAML plain scalars must not contain ": ".
- **Do not commit or push**: the workflow commits.
- Run every command in the foreground and wait for it to finish; time long ones on a subset first.
- Time: run started 11:44 UTC, killed 16:44 UTC; at **15:59 UTC stop analysing and finish**. Check `date -u`.
- Final message: short report of what changed in the outcomes, what I added or corrected, and anything not done and why.

**Constraints (verbatim where security relevant):** "You must treat information you learn about the user and their project as private. Never include the user's name, project, email address or other personal details in requests to outside services... unless the user explicitly asks". "Do NOT attempt to set `dangerouslyDisableSandbox: true` unless" the user asks or there is evidence of sandbox-caused failure. "Never stage, commit, delete, move, git-ignore or force past a placeholder" (sandbox placeholders such as `.mcp.json`, `.bashrc`, `.vscode`, `.gitconfig`, `.idea`, `.profile`, `.ripgreprc`, `.zshrc`, `.zprofile`, `.bash_profile`, `scripts`). "For temporary files, always use the `$TMPDIR` environment variable." Use they/them for people whose pronouns are not stated.

## 2. Key Technical Concepts
Tree-emission HMM (Baum-Welch, 20 ms bins, eta .002), k-fold CV with folds of (A) 10 s blocks or (B) single bins; test likelihood (a) full HMM or (b) stationary mixture; LN-model simulation; mode receptive fields (SVD, smoothing, single-Gaussian radius, error propagation Eq. 39); bootstrap over a mode's visits; K-pairwise maximum entropy; reproducibility/efficiency over repeats. `entry_hash` covers every file in `entries/prentice-2016/` (notebooks including markdown, README.md, entry.yaml, helpers), so **any edit there forces a new ~86 min run**. The attempt record, `questions/` and `transcripts/` are not in the hash. Notebooks are committed without outputs.

## 3. Files and Code Sections
**Edited in `entries/prentice-2016/` (all my entry's files):**
- `treehmm.py`: `fit_job` also returns `hmm_half`, `mix_half` (half iterations); new `fold_ids_repeats` (folds that keep repeats together), `report` (moved from a notebook, prints best M at half the iterations), `aligned_repeats`, `Checkerboard.filtered`; `cv_jobs(..., ids=None)`. A loop swap for speed was tried, bit-identical but not faster, and reverted.
- `rf.py`: docstring states the radius error's basis (Supplement 3.b Eq. 39, 3.a.1 Eq. 35) and bias; new `bootstrap`, `_quick_radius`, `error_check`.
- `1_movie_modes.ipynb`: dwell-time text only.
- `2_movie_performance.ipynb`: HMM at 75 iterations, K-pairwise convergence cell (tag `kpairwise-convergence`), 75-iteration moments/words/P(k); fig7f conclusion now "not reproduced".
- `3_number_of_modes.ipynb`: now Figure 9 only (fig2d and whole-recording moved out); grid points 55 and 65, LN 25, single-bin folds.
- `4_modes_against_cells.ipynb`: grids to 130 for 30 and 60 cells, half iterations, other two recordings (tag `other-recordings`).
- `5_receptive_fields.ipynb`: radius-error cell (tag `radius-error`), every result under formula and bootstrap, 50-iteration model, signed-rank tests at 4 to 10 sd.
- `6_repeats.ipynb`: aligned-onset check (tag `aligned-repeats`), partition mass explanation.
- `7_movie_and_whole_checkerboard.ipynb` (new): fig2d claim (tag `claim:fig2d-number-of-modes`) and the whole-checkerboard reading (tag `whole-recording`).
- `README.md` (outcomes, notebook list), `entry.yaml` (notebook 7, titles, runtimes).

**`attempts/prentice-2016-01.yaml`**: so far only fig2d's `notebook` changed to `7_movie_and_whole_checkerboard.ipynb`. Everything else in the record is still the pre-revision text (892 lines, schema_version 3, 47 outcomes, 13 findings, no `verifications` yet). yaml (PyYAML) is available in system python3; ruamel is not. File is in safe_dump style, width about 105, sort_keys False.

**To create: `questions/prentice-2016.yaml`**. Format as in `questions/dana-2016.yaml`: header comment, then `dataset: dryad:1f1rc`, `paper: doi:10.1371/journal.pcbi.1005148`, `questions:` list with `claim`, `asked: 2026-12-28`, `question`, `passage`, `why`.

`verifications` schema: list of `{date, kind: agent, by, reviewed, results: [{claim, agrees, outcome, reason, response}]}`; no other keys allowed (optional `findings` only in round 2). Example `by`: "Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)"; `reviewed`: executed notebooks with conclusions and summary removed, helper modules, claims file, with paper; it also queried the Dryad API and tested helpers on synthetic input; report is `transcripts/prentice-2016/verifier-1-report.md`.

**Not mine, never touched:** pre-existing uncommitted changes to `tools/build_site.py`, `tools/site_assets/app.css`, `tools/site_assets/list.js`; sandbox placeholder dotfiles and `scripts`. I changed nothing that I did not create apart from this attempt's own files.
Scratch in `$TMPDIR` (/tmp/claude-1001): `dump.py` (prints a notebook with outputs), `entry_backup`, `entry_code`, dev scripts, `n1.txt`, `n6.txt`, `d2.txt` (old outputs), a pypdf venv `pv`.

## 4. Errors and fixes
- pdftotext/pdftoppm missing: installed pypdf in a `$TMPDIR` venv and read the supplement.
- Dev-only script failures (pickling a function defined under exec; variables `g` and `c` overwritten by notebook code): fixed in the scratch script; the notebooks were not affected.
- Record errors found, still to correct: (i) fig6a note says "A less converged fit would score lower": wrong, shorter K-pairwise fits score higher on the test half; (ii) fig9-ln deviation says "Each 20 ms bin takes the frames before its start": the code uses frames shown before the bin's **end**.
- Repeated system notes in the conversation asked for slow commands to be made faster (split independent parts, about a minute for check scripts) without skipping checks or overloading the machine.

## 5. Problem Solving / checks run and results
**Final clean run** `python3 tools/entry.py all entries/prentice-2016`, 13:14 to 14:40 UTC: check 0 errors; all 7 notebooks **passed** (167, 503, 1583, 538, 513, 798, 1066 s), executed copies in `executed/prentice-2016/`. I then compared outputs of notebooks 2 to 7 with the conclusions written beforehand by grep: no mismatch found in what I viewed. Notebook 1 against its old output: only the first lines of the diff were viewed (stream chunking only). `check` must be run again after the record is edited; `handover` not yet run on the new copies.

**Outcome decisions:**
- `fig7f-spike-count-distribution`: partially → **not_reproduced** (agree with verifier; criterion's only test fails, in the tail the legend highlights, in all seeds). Measured .36 and 1.21; 22 of 24 counts within factor 2; k = 22, 23 fail; 75 iterations .33 to 1.22, same.
- `fig9-ln-model-6-modes`: not_reproduced → **partially_reproduced**, assumed true, **seed_sensitive true** (agree with verifier). Measured 25 (full HMM), 20 (mixture) against 60 real. Further seeds, single folds: HMM 30, 25, 30, 20; mixture 25, 15, 25, 20 (30 is not less than half of 60). Half iterations: LN 30/25, real 70/60. Single-bin folds (10 folds): HMM exactly 6 (against 20 real), mixture 20 (against 70); that reading reproduces this claim but not the real data's 50. Remove the old "by mixture would be partial" and "60 and 70 tied" text.
- `fig9-checkerboard-50-modes`: **kept reproduced** (verifier said partially); assumed, seed_sensitive. Record the disagreement: 60 for both likelihoods over 10 block folds (60: -.0042, 70: -.0044), half iterations 70/60; further seeds 85, 70, 85, 70 (HMM), 85, 70, 60, 60 (mixture). Justification: Results call it "the white noise checkerboard stimulus analyzed above (155 cells, 50 modes, 69 repeats)" and say "We fit the model to the non-repeated data". Criterion has no partial rule. Other readings: single bins (3 folds) HMM 20 (outside), mixture 70; whole recording ordinary folds 200 (grid edge, leak); repeats kept together (4 folds) HMM 70, mixture 100, flat 70 to 130, folds peak 50, 50, 130, 100, half iterations 130.
- All other outcomes unchanged and agree with the verifier. New totals: **30 reproduced, 8 partially, 8 not, 1 blocked** (verifier: 29/9/8/1); recount from the record.

**Other new numbers for notes/responses:**
- fig2d: 40/30; grid now to 160 (-.306/-.196); half iterations 50/40 for blocks, 40/30 bins; 70 worse by .046/.036.
- figs2: slopes -0.483 (HMM), -0.183 (mixture), per repetition -.45/-.517 and -.4/.033; at 50 iterations -.633/-.233; 30 cells' best 100 modes, inside the grid (to 130 for 30 and 60 cells); checkerboard -.458/-.167; movie with repeats -.917/0.000 (3 sizes, 4 grid points, 1 repetition, 20 min). `measured` should become -0.483, -0.183.
- fig6a: HMM at 75 iterations minus K-pairwise median -.0118, 0 of 10 splits higher; two splits at 100 to 1600 steps: HMM lower at all, by .001 to .025; split 1 gaps .0011 and .0023 below normalization error .004 to .006.
- fig7bc/fig7-tree/fig7d/fig7e at 75 iterations: same (.996/.879→.880; .899/.693 against .938/.767; 84.3%, .904, .741; 6.75e-9, -7.6e-4, -9.7e-4).
- Radius error: formula median 1.46 um, bootstrap 8.26 (4.4 to 6.5 times); on known fields true scatter 4.1 to 9.7 um against .28 to .81 (11 to 15 times). Rule fixed before seeing results: the paper's formula decides (assumption, text of Eq. 35 and 39), bootstrap is a second reading.
  - fig10-mode-types: bootstrap 27/3/2/18/0, still partial. 50 iterations 31/12/3/4/0.
  - fig10-union-intersection-size: bootstrap union +42.1% (p .12, n 3), intersection -13.5% (n 27): would be not_reproduced; all monopole -9.8%.
  - fig10-radii: bootstrap 250/141/166/153, same outcome.
  - figs4: stays blocked; bootstrap n 18, -2.6%, p .87 (.32 to .87 over starts), would be reproduced; formula at 4/6/8/10 sd: n 5/6/8/15, p .31/.16/.25/.01.
  - fig10-mode-polarity: bootstrap 26 of 27 OFF, union 1 OFF 2 ON, still partial.
  - fig10c: with the full kernel both dipole modes pass; depends on kernel and start.
- fig11b/fig11-modes: repeats aligned to own onset: modes .562/.601/.533, cells .420/.355/.507; no change. White-noise .53 against .44 stays unexplained.
- fig11e-random-partition: mass correlation .32 because the silent word (.075) exceeds every mode's weight (max .0375); .84 without that mode.
- fig4a-dwell: p/(1-p) gives 19.8 to 76.7 on the deposited fit, 23.8 to 83.2 here (only the maximum in tolerance).
- One-frame STA shift (.628 against .511) stated; applies equally to cells and modes.

## 6. All user messages
- The original task message (section 1), with the system context: verifier report revision, protocol step 6, no commit/push, time limits, prose and YAML rules, final short report.
- The present request for a text-only summary. No other user messages; interleaved reminders about task tools and slow commands were system notes.

## 7. Pending Tasks
1. Update `attempts/prentice-2016-01.yaml`: outcomes, measured, notes, deviations, flags as in section 5; correct the two errors in section 4; deviations mentioning "a fit of 75 iterations is shown beside it" stay true; add deviations for the radius-error assumption (fig10 claims, figs4), block folds and non-repeated data (Figure 9), K-pairwise convergence; update figs2 deviations; update the paper findings on Figure 9 (data, likelihood **and folds**) and on the radius error (question to authors) without reordering; add any new finding only at the end.
2. Add `verifications` round 1 with all 47 claims (agrees true for all except fig7f, fig9-checkerboard, fig9-ln against the round-1 outcomes), quoting table A and problems B, with responses.
3. Create `questions/prentice-2016.yaml` for fig4a-dwell-times: the listed readings (a), (b) cannot give 20 ms unless p = 0; should 20·p/(1-p) be a reading? Passage: Results, Qualitative structure of the model, paragraph 5, "The average dwell time spent in the same mode ranged from 20 ms to 77 ms." Say in that claim's notes that it is asked.
4. Run `python3 tools/entry.py check entries/prentice-2016` and `python3 tools/entry.py handover entries/prentice-2016` from the repo root; check for em dashes and "rather"; confirm `run`/`all` reuses the copies (do not edit the entry's files); `git status` to confirm only intended files changed.
5. Final short report, including what was not done: full 13 sizes × 10 repetitions for figs2, whole recording on all ten folds, white-noise efficiency gap unexplained, main figures unavailable.

## 8. Current Work
I had just finished comparing the final run's outputs with the pre-written conclusions (last clock reading 14:40 UTC after the run). They match in everything checked. The entry's files are final; what remains is the record, the questions file, checks and the report.

## 9. Optional Next Step
Check `date -u`, `cd  then write a Python script that loads the record with PyYAML, applies the updates, adds `verifications` and dumps it, and create the questions file. This follows the user's request: "Record the round under `verifications` in the attempt record: for each claim, whether the verifier agreed, the outcome it would give, its reason in its own words ... and what you changed in reply under `response`."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c5016cf1-0fe7-415c-a402-83532d854eab.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
cat transcripts/prentice-2016/verifier-1-report.md
```

```
# Verifier report, round 1: Prentice et al. 2016, DRYAD:1f1rc v1813

My outcomes for the 47 claims in the claims file are 29 reproduced, 9 partially_reproduced, 8 not_reproduced and 1 blocked. NB1 to NB6 are the six notebooks, and [n] is the cell index. Unless I say otherwise, values are from "start 0", the claim's own seed.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1-synchronous-bouts | reproduced | There are 152 cells. Reading (a) gives a median k of 5.0, exactly on the lower bound of 5 to 15; reading (b) gives 4.0 and fails. Quiescent bins (54.6%) and bouts occur in all six stretches (NB1 [21]). This is a marginal pass. |
| fig1c-sharp-modes-at-high-count | reproduced | The median maximum posterior is 0.999 (k≥10) and 0.975 (k>2), against 0.795 (k≤2). All fits agree (NB1 [23]). |
| fig2d-number-of-modes | reproduced | The best M is 40 (full HMM) or 30 (mixture) under both fold types, inside 30 to 100. M = 70 is clearly worse than the optimum (−0.046 / −0.036), and 30 is on the edge (NB3 [5]). |
| fig3a-one-dominant-mode | reproduced | The largest mode is the silent one. Its weight is 2.3 times the second, and the largest other ratio is 1.3. It would be only partial for start 3 (1.40 against 1.44) and the deposited model (1.14) (NB1 [25]). |
| fig3b-active-modes-less-dense | reproduced | rho is 0.71 (MDS plane) and 0.82 (full space), p < 1e-11. MDS stress is high, at 0.27 (NB1 [27]). |
| fig3c-entropy-increases-with-count | reproduced | rho = 0.988, p = 4e-57 (NB1 [29]). |
| fig3c-capacity-grows-faster | not_reproduced | The deciding reading (a) gives rho = 0.20, p = 0.096, and all five starts have p > 0.05. Reading (b) holds. The half-data fit and the deposited model do reach p < 0.02 (NB1 [31]). |
| fig4a-self-transition | reproduced | The median is 0.701, and the diagonal is largest for 70 of 70 modes (NB1 [33]). |
| fig4a-dwell-times | not_reproduced | (a) gives 43.8 to 103 ms and (b) 45.4 to 148 ms, so both ends are out under both readi
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
git show HEAD:attempts/prentice-2016-01.yaml > $TMPDIR/h.yaml; python3 - <<'E'
import yaml,os,difflib
r=open(os.environ['TMPDIR']+'/h.yaml').read(); s=yaml.dump(yaml.safe_load(r),sort_keys=False,width=105,allow_unicode=True)
print(''.join(list(difflib.unified_diff(r.splitlines(1),s.splitlines(1),n=0))[:40]))
for w in (80,90,95,100,105,110,120,4096):
    for u in (True,False):
        s=yaml.dump(yaml.safe_load(r),sort_keys=False,width=w,allow_unicode=u)
        print(w,u,sum(1 for x in difflib.unified_diff(r.splitlines(),s.splitlines(),n=0)))
E
git diff HEAD --stat -- attempts
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/prentice-2016-01.yaml'))
for o in d['outcomes']:
    print('##',{k:v for k,v in o.items() if k not in('notes','deviations')}); print('N:',o.get('notes'))
    for x in o.get('deviations',[]): print(' D:',x)
print({k:v for k,v in d.items() if k not in('outcomes','verifications')})
E
```

```
--- 
+++ 
@@ -31,4 +31,4 @@
-  notes: The median count is 5.0 over bins with more than two cells spiking, the lower edge of the 5 to
-    15 the criterion accepts, and the median peak of a bout is 4.0, outside it. 54.6% of bins are quiescent
-    (17.5% silent), and bouts and quiescence occur in every 5 minute part. One reading is enough for the
-    criterion, but the typical group is nearer 5 cells than 10; about 10% of bouts peak at 10 or more.
+  notes: The median count is 5.0 over bins with more than two cells spiking, the lower edge of the 5 to 15
+    the criterion accepts, and the median peak of a bout is 4.0, outside it. 54.6% of bins are quiescent (17.5%
+    silent), and bouts and quiescence occur in every 5 minute part. One reading is enough for the criterion,
+    but the typical group is nearer 5 cells than 10; about 10% of bouts peak at 10 or more.
@@ -43,9 +43,9 @@
-  notes: The median of the largest posterior is 0.999 in bins with 10 or more spiking cells and 0.975
-    above two, against 0.795 in quiescent bins and 0.697 in silent ones. The five starts give the same
-    picture (0.999, 0.971 to 0.975, 0.782 to 0.803).
-  deviations:
-  - The number of Baum-Welch iterations is not in the paper (Supplement 2.a.2 says only a fixed total
-    number). 150 is used, the count stored with the authors' deposited fit of this recording; a fit of
-    75 iterations is shown beside it.
-  - All claims on the common fit share one fit, started from the seed of fig1c-sharp-modes-at-high-count,
[... 39 more lines not kept]
```

```
<persisted-output>
Output too large (52.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c5016cf1-0fe7-415c-a402-83532d854eab/tool-results/bniqog790.txt

Preview (first 2KB):
## {'claim': 'fig1-synchronous-bouts', 'outcome': 'reproduced', 'notebook': '1_movie_modes.ipynb', 'output': 'claim:fig1-synchronous-bouts', 'measured': [5.0, 4.0]}
N: The median count is 5.0 over bins with more than two cells spiking, the lower edge of the 5 to 15 the criterion accepts, and the median peak of a bout is 4.0, outside it. 54.6% of bins are quiescent (17.5% silent), and bouts and quiescence occur in every 5 minute part. One reading is enough for the criterion, but the typical group is nearer 5 cells than 10; about 10% of bouts peak at 10 or more.
## {'claim': 'fig1c-sharp-modes-at-high-count', 'outcome': 'reproduced', 'notebook': '1_movie_modes.ipynb', 'output': 'claim:fig1c-sharp-modes-at-high-count', 'measured': [0.999, 0.975, 0.795]}
N: The median of the largest posterior is 0.999 in bins with 10 or more spiking cells and 0.975 above two, against 0.795 in quiescent bins and 0.697 in silent ones. The five starts give the same picture (0.999, 0.971 to 0.975, 0.782 to 0.803).
 D: The number of Baum-Welch iterations is not in the paper (Supplement 2.a.2 says only a fixed total number). 150 is used, the count stored with the authors' deposited fit of this recording; a fit of 75 iterations is shown beside it.
 D: All claims on the common fit share one fit, started from the seed of fig1c-sharp-modes-at-high-count, with four more starts at plus 1000 to 4000, so that they describe the same model.
## {'claim': 'fig3a-one-dominant-mode', 'outcome': 'reproduced', 'notebook': '1_movie_modes.ipynb', 'output': 'claim:fig3a-one-dominant-mode', 'measured': [2.3, 1.3], 'seed_sensitive': True}
N: The mode with the largest weight is the one with the highest probability of silence, and it is 2.3 times the second largest, where no other two 
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
grep -nE "—|\b[Rr]ather\b" entries/prentice-2016/* questions/prentice-2016.yaml attempts/prentice-2016-01.yaml | cut -c1-200; ls executed/prentice-2016 $TMPDIR; for n in 1 2 3 4 5 6 7; do f=$(ls executed/prentice-2016/$n*.ipynb); python3 $TMPDIR/dump.py $f > $TMPDIR/o$n.txt; wc $TMPDIR/o$n.txt; done; grep -nE "164|0\.024" $TMPDIR/o5.txt $TMPDIR/o6.txt $TMPDIR/o1.txt | cut -c1-250 | head -20; grep -nE "0\.57|1\.2e-0?4|4\.4e-0?4" $TMPDIR/o2.txt | cut -c1-250
```

```
grep: entries/prentice-2016/__pycache__: Is a directory
/tmp/claude-1001:
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
__pycache__
bash-edit-diff
cmp.py
d.py
d2.txt
d345.txt
dev
dev2.py
dev3.py
dev3b.py
dump.py
edit1.py
edit2.py
edit3.py
entry_backup
entry_code
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec2.py <<'E'
import yaml
P='attempts/prentice-2016-01.yaml'; d=yaml.safe_load(open(P))
R={r['claim']:r for r in d['verifications'][0]['results']}
def ex(c,t):
    if t not in R[c]['reason']: R[c]['reason']+=' '+t
for c in ('fig10-union-intersection-size','fig10-radii','figs4-independent-modes-match-cells'):
    ex(c,'Problem 1 (the radius error treats smoothed, interpolated pixels as independent) bears on this claim.')
six='Problem 6: the notebook gives no result at half the iterations, which the claims file requires.'
for c in ('fig7bc-moments-reproduced','fig7-tree-improves-moments','fig7d-word-probabilities','fig7e-low-count-words-underestimated','fig7f-spike-count-distribution','fig2d-number-of-modes','figs2-modes-against-cells','fig9-checkerboard-50-modes','fig9-ln-model-6-modes','fig9-shuffled-1-mode','mode-temporal-profiles-slower','fig10-mode-types'): ex(c,six)
for c in ('fig9-ln-model-6-modes','fig9-shuffled-1-mode'): ex(c,'Problem 7: single-bin folds were not run for the Figure 9 claims, and this is not stated.')
open(P,'w').write(yaml.dump(d,sort_keys=False,width=100,allow_unicode=True))
new={o['claim']:o for o in d['outcomes']}; import os
old={o['claim']:o for o in yaml.safe_load(open(os.environ['TMPDIR']+'/h.yaml'))['outcomes']}
for c,o in new.items():
    if o!=old[c]:
        print('##',{k:v for k,v in o.items() if k not in('notes','deviations')});print(o['notes'])
        for x in o.get('deviations',[]):
            if x not in old[c].get('deviations',[]) or 'fig9' in c or 'figs2' in c: print('  D',x)
for f in d['findings']: print('F',f)
for k,v in d.items():
    if k not in('outcomes','findings','verifications'): print(k,':',v)
E
python3 $TMPDIR/rec2.py > $TMPDIR/rv.txt; head -c 24000 $TMPDIR/rv.txt
```

```
## {'claim': 'fig4a-dwell-times', 'outcome': 'not_reproduced', 'notebook': '1_movie_modes.ipynb', 'output': 'claim:fig4a-dwell-times', 'measured': [43.8, 103]}
Average dwell times run from 43.8 to 103 ms as 20 ms / (1 - p), and from 45.4 to 148 ms in the Viterbi path, outside 20 to 77 ms at both ends. The paper's numbers come from another formula. With p / (1 - p) times 20 ms, which leaves out the first bin, the deposited fit gives 19.8 to 76.7 ms. The shortest dwell time possible in 20 ms bins is 20 ms, and that needs a self-transition of 0. The question for the authors is whether p / (1 - p) was used. On the fit made here that formula gives 23.8 to 83.2 ms, so that only the longest would be within tolerance and the outcome would be partial. The claims file does not list it, and a reader is asked whether it should (questions/prentice-2016.yaml).
## {'claim': 'fig6a-hmm-beats-k-pairwise', 'outcome': 'not_reproduced', 'notebook': '2_movie_performance.ipynb', 'output': 'claim:fig6a-hmm-beats-k-pairwise', 'measured': -0.0127, 'assumed': True}
The HMM's test log-likelihood is below that of the K-pairwise model in all 10 splits (median difference -0.013 nats per bin of about -13.06). The K-pairwise fit matches its constraints before it is compared. The two models are within 0.1% of each other, and the order rests on an algorithm the paper does not describe. With random single bins as halves (4 splits, for time) the difference is larger, -0.026. The question for the authors is how their K-pairwise model was fitted, stopped and normalized. In two splits run with 100 to 1600 steps the HMM is lower at every number of steps, by 0.001 to 0.025, and the shorter fits score higher on the test half, not lower. In one of them the smallest gaps (0.001 and 0.002) are below the error of the normalization (0.004 to 0.006). The HMM at 75 iterations gives the same order in all splits.
  D The number of Baum-Welch iterations is not in the paper (Supplement 2.a.2 says only a fixed total nu
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 $TMPDIR/rv.txt; git diff --stat -- attempts
```

```
osited sequence in 70% of bins; for the bar 78%.', 'notebook': '1_movie_modes.ipynb', 'output': 'finding-mode-sequence', 'versions': ['1813']}
F {'kind': 'format_error', 'about': 'data', 'severity': 'minor', 'statement': "In the repeated movie's fit the fields data_frequency and model_probability hold each other's values. 68 of 100 log-likelihood values there, and 8 of 100 in the checkerboard fit, are not a number, and 11 spike trains of the repeated movie are not in time order.", 'notebook': '1_movie_modes.ipynb', 'output': 'finding-swapped-fields', 'versions': ['1813']}
F {'kind': 'metadata_insufficient', 'about': 'data', 'severity': 'minor', 'statement': 'The moving bar lists 238 repeats, of which 108 last 60 s and 130 last 6 s. The paper has 108 repeats, and nothing in the files says what the 6 s ones are.', 'notebook': '1_movie_modes.ipynb', 'output': 'finding-bar-repeats', 'versions': ['1813']}
F {'kind': 'data_missing', 'about': 'data', 'severity': 'major', 'statement': 'The checkerboard frames cover the 34.4 minutes of non-repeated stimulation only. No frames are deposited for the 69 repeats, half of the 69.6 minute recording, so receptive fields and linear-nonlinear models cannot use them.', 'notebook': '1_movie_modes.ipynb', 'output': 'finding-checkerboard-frames', 'versions': ['1813']}
F {'kind': 'metadata_insufficient', 'about': 'data', 'severity': 'minor', 'statement': 'The spikes used for the movie fit start 600 s into the first presentation, which the files do not say. The description gives the looped clip as 10 minutes long, the paper as 7.', 'notebook': '1_movie_modes.ipynb', 'output': 'finding-fit-window', 'versions': ['1813']}
F {'kind': 'methods_unavailable', 'about': 'paper', 'statement': "How is the average dwell time computed (Results, Figure 4)? The paper's range of 20 to 77 ms is matched by p / (1 - p) times 20 ms on the deposited fit (19.8 to 76.7), which leaves out the first bin. The mean length of a stay is 20 ms / (1 - p)."}
F {'kind': '
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
grep -nE "Result|Slope|slope" $TMPDIR/o4.txt | cut -c1-900; grep -nE "Result|best" $TMPDIR/o3.txt $TMPDIR/o7.txt | cut -c1-1100
```

```
10:| `figs2-modes-against-cells` | The optimal number of modes grows approximately linearly with the number of cells, with a slope below one (0.63 modes per cell). | tested |
31:> The optimal number of modes grows approximately linearly with the number of cells, with a slope below one (0.63 modes per cell).
55:    print(f"  averages {dict(zip(sizes, y.tolist()))}; line: slope {p[0]:.3f} modes per cell, intercept {p[1]:.1f}; correlation {np.corrcoef(sizes, y)[0, 1]:.3f}; slope of each repetition {[round(float(np.polyfit(sizes, b, 1)[0]), 3) for b in B]}; slope at 50 iterations {np.polyfit(sizes, H.mean(0), 1)[0]:.3f}")
72:  averages {30: 100.0, 60: 65.0, 90: 47.5, 120: 40.0, 150: 40.0}; line: slope -0.483 modes per cell, intercept 102.0; correlation -0.904; slope of each repetition [-0.45, -0.517]; slope at 50 iterations -0.633
84:  averages {30: 65.0, 60: 35.0, 90: 35.0, 120: 30.0, 150: 40.0}; line: slope -0.183 modes per cell, intercept 57.5; correlation -0.627; slope of each repetition [-0.4, 0.033]; slope at 50 iterations -0.233
104:        print(f"  slope {np.polyfit((30, 90, 150), y, 1)[0]:.3f} modes per cell")
108:  slope -0.458 modes per cell
112:  slope -0.167 modes per cell
117:  slope -0.917 modes per cell
121:  slope -0.000 modes per cell
124:**Result: not reproduced.** The best number of modes falls with the number of cells, with a slope of -0.48 modes per cell for the full HMM and -0.18 for the mixture, where the paper has 0.63. At half the iterations the slopes are -0.63 and -0.23. The likelihood of small sets is very flat. For 30 cells the full HMM has its best at 100 modes, inside the grid. In the two other recordings with 150 cells or more, in one repetition on a coarse grid, no slope is above 0 (-0.46 and -0.17 for the checkerboard, -0.92 and 0.00 for the movie with repeats).
/tmp/claude-1001/o3.txt:2:# The best number of modes for the checkerboard (Prentice et al. 2016)
/tmp/claude-1001/o3.txt:10:| `fig9-checkerboard-50-modes` | The response to th
[... 74 more lines not kept]
```

**Agent**

The text agrees with the outputs. I've edited the record again since the last check, so I'm running the final checks once more.

**Agent calls Bash**

```bash
python3 tools/entry.py check entries/prentice-2016 | tail -3; python3 tools/entry.py handover entries/prentice-2016 | tail -1; python3 tools/entry.py all entries/prentice-2016 | tail -4
python3 - <<'E'
import yaml,subprocess,collections
d=yaml.safe_load(open('attempts/prentice-2016-01.yaml')); h=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/prentice-2016-01.yaml']))
R=d['verifications'][0]['results']; O={o['claim']:o['outcome'] for o in d['outcomes']}
print(len(R),collections.Counter(O.values()),collections.Counter(r['outcome'] for r in R),[r['claim'] for r in R if r['outcome']!=O[r['claim']]])
print([(a['claim'],a['outcome'],b['outcome']) for a,b in zip(h['outcomes'],d['outcomes']) if a['outcome']!=b['outcome']])
print(len(h['findings']),len(d['findings']),[i for i,f in enumerate(h['findings']) if f!=d['findings'][i]])
yaml.safe_load(open('questions/prentice-2016.yaml'))
E
grep -nwiE "rather" attempts/prentice-2016-01.yaml questions/prentice-2016.yaml entries/prentice-2016/*.*; grep -n "—" attempts/prentice-2016-01.yaml questions/prentice-2016.yaml entries/prentice-2016/*.*; git diff --stat -- claims; git diff --cached --stat; git log --oneline -1; date -u
```

```
0 error(s)
wrote executed/prentice-2016/handover
pass  5_receptive_fields.ipynb  (513 s, reused)
pass  6_repeats.ipynb  (798 s, reused)
pass  7_movie_and_whole_checkerboard.ipynb  (1066 s, reused)
reused the executed copies of 2026-12-28 14:40 UTC: nothing the run reads has changed since (hash 3edcc6cadd96). Nothing was executed and no environment was built; --fresh runs it again.
47 Counter({'reproduced': 30, 'not_reproduced': 8, 'partially_reproduced': 8, 'blocked': 1}) Counter({'reproduced': 29, 'partially_reproduced': 9, 'not_reproduced': 8, 'blocked': 1}) ['fig9-checkerboard-50-modes']
[('fig7f-spike-count-distribution', 'partially_reproduced', 'not_reproduced'), ('fig9-ln-model-6-modes', 'not_reproduced', 'partially_reproduced')]
14 15 [9, 10]
aa0f2fa5 Agent run on prentice-2016: verifier-1 (success)
Mon Dec 28 14:44:25 UTC 2026
```

**Agent**

The revision for `prentice-2016-01` is done, and nothing is committed or pushed. The final `entry.py all` run passed all seven notebooks, finishing at 14:40 UTC, and `check` gives 0 errors. The conclusions and the record match the new numbers.

## Outcomes
The totals are now 30 reproduced, 8 partially reproduced, 8 not reproduced and 1 blocked. The verifier had 29, 9, 8 and 1.

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig7f-spike-count-distribution` | partially | **not reproduced** | I agree with the verifier. The criterion's only test fails in the tail, at k = 22 and 23. |
| `fig9-ln-model-6-modes` | not reproduced | **partially reproduced** | I agree with the verifier. With a grid point at 25 modes, the best is 25 (full HMM) or 20 (mixture), against 60 for the real data. Two of four further seeds give 30, so it is marked seed-sensitive. |
| `fig9-checkerboard-50-modes` | reproduced | **reproduced (kept)** | The verifier says partially, and the disagreement is recorded. The paper describes this as a fit to the non-repeated data, where both likelihoods are best at 60 modes. Some other readings fall outside the range, and the notes say so. |

## Added
- **Figure 9 and Figure 2d:** I added finer and wider grids, folds of single bins, and folds that keep repeats together. Figure 2d and the whole-recording analysis are now in a new notebook 7.
- **Half the iterations:** these results are now in notebooks 2 to 5 and 7.
- **Receptive field radii:** the paper's error formula comes out 11 to 15 times too small on known fields. It still decides the outcomes, with a bootstrap shown beside it. The bootstrap would change two claims:
  - `figs4-independent-modes-match-cells` would go from blocked to reproduced.
  - `fig10-union-intersection-size` would go from partially to not reproduced.
- **Smaller checks:** these cover K-pairwise convergence, two more recordings for Figure S2, repeats aligned to their own onset, and the random partition mismatch.
- **Record:** all 47 claims have a round-1 verification entry. Two findings were extended, and one new one was added at the end.
- **Question for a reader:** `questions/prentice-2016.yaml` asks whether the dwell-time criterion should also list 20 ms × p/(1 − p).

## Corrected
- The Figure 6a note wrongly said a less converged K-pairwise fit would score lower.
- The note on the LN filter wrongly described which frames each bin uses.

## Not done
- **Figure S2 at full size:** I ran 5 sizes and 2 repetitions, not 13 and 10, to save time.
- **Whole checkerboard recording on all ten folds:** I ran one ordinary fold and four with repeats kept together. The best number of modes there is still not located: one is at the edge of the grid, the other is flat from 70 to 130.
- **White-noise efficiency:** 0.53 against the paper's 0.44 stays unexplained, because the deposited fit does not match the recording.
- **Main figures:** only their legends are available, so nothing was compared with the plots.

`tools/build_site.py` and two files in `tools/site_assets/` also show uncommitted changes. They are not part of this revision and I did not touch them, so check that the workflow should commit them.

## End of run

62 turns, 163 minutes, $8.91 at API prices, result: success.
