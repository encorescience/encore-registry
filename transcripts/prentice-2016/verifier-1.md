# prentice-2016 · verifier-1 · run 52262994777

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100; wc -c paper/*; find . -name '*claims*' -type f | xargs cat; cat docs/archives/*ryad* 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat prentice-2016.yaml; cat treehmm.py rf.py; ls -la *.ipynb
```

```
<persisted-output>
Output too large (122.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/9de85ec6-823a-43c5-b6a6-3a9112920ad5/tool-results/bv6hygys3.txt

Preview (first 2KB):
# Claims for Prentice, Marre, Ioffe, Loback, Tkacik & Berry (2016), PLoS Comput Biol 12(11)
# e1005148, on Dryad dataset doi:10.5061/dryad.1f1rc.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, from PubMed Central (PMC5113862, JATS XML flattened), main text
# and Methods, and the supplement (S1 Text, pcbi.1005148.s001.pdf, 18 pages, with Figures S1 to S4
# and Table 1), read from text extracted from its PDF and, for Figures S2 and S4, the page images.
# The main figures themselves were not available, only their legends, so nothing here is read off a
# main figure. A publisher correction exists (10.1371/journal.pcbi.1005855); it says the
# article was republished to correct the dimensions of Figures 2, 3, 7 and 9, a typesetting error.
#
# Code: the paper links none (Data Availability names only the Dryad deposit), the Dryad page lists
# none, and a web search found none. Every method below is from the Methods, legends or supplement.
#
# Data the paper used. Spike trains of larval tiger salamander retinal ganglion cells on a
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | cut -c1-6000 | head -c 100000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 30000 prentice-2016.yaml | tail -c 28200
```

**Agent calls Bash**

```bash
head -c 60000 prentice-2016.yaml | tail -c 30000
```

```
do.
- id: rare-words-share
  statement: Words occurring once make up 90% of the unique words observed and 38% of the probability
    mass.
  source: Results, The model accurately captures the statistics, paragraph 4
  quote: words occurring once each accounted for 90% of the unique observed words, and 38% of the
    probability mass
  expected:
  - quantity: share of unique words that occur once
    value: 90
    tolerance: 9
    unit: '%'
  - quantity: share of probability mass in words that occur once
    value: 38
    tolerance: 3.8
    unit: '%'
  criterion: In recording (1), the 152-cell non-repeated natural movie, binary words in 20 ms bins.
    The data counted can be read as (a) the whole recording or (b) the 50% test half used for Figure
    7. The mass is the share of time bins holding such words, over (i) all bins or (ii) all bins but
    the silent ones. Reproduced when both values are within tolerance under one combination.
[... 449 more lines not kept]
```

```
, the Figure 11A legend as 10 s;
#   (4) binary white noise checkerboard, 40 x 40 checks of 55 um, updated every frame at 60 Hz, 155
#       cells (122 OFF, 33 ON), 69 repeats of 30 s (Figures 9 to 11; 50 modes).
# In (3) and (4) the repeats come at randomly chosen intervals within long non-repeated stimulation.
# Recordings last about 1 hour (Discussion). Claims on receptive fields and on the LN model also
# need the checkerboard sequence and its alignment to the spikes. The Dryad description says the
# deposit holds spike times for these stimuli.
#
# COMMON MODEL FIT, used by every claim that says "the common fit":
#   - Spikes in 20 ms bins, 1 when a cell fires at least once (Methods, Model specification).
#   - Hidden Markov model with M modes, a stationary M x M transition matrix, and for each mode a
#     tree-structured emission distribution over cells (Methods, Model specification).
#   - Baum-Welch; tree edges by Kruskal's maximum spanning tree on the pairwise mutual information
#     in each mode; start from uniform transitions, uniform initial distribution, no edges, and
#     mode means drawn uniformly from [0.45, 0.55] (Supplement 2.b). Edge regularization eta = 0.002
#     by Supplement Eq. 27 (Methods, Model fitting).
#   - Stationary mode weights w solve w(a) = sum over b of P(a|b) w(b). The stationary mixture of the
#     emission distributions with these weights gives word probabilities (Methods).
#   - The mode in each bin is the Viterbi path (Methods; Supplement 2.f).
#   - M is fixed at the number the paper gives for the recording (70, 100, 30 or 50), so that a claim
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l prentice-2016.yaml treehmm.py rf.py; tail -c +60001 prentice-2016.yaml | head -c 29000
```

```
1059 prentice-2016.yaml
  1040 treehmm.py
   169 rf.py
  2268 total
 average exceeds the word average in every bin of count
    from 1 up and rises with count (Spearman correlation above 0; the paper gives no test);
    partially when it is higher but does not rise. The silent mode is shown apart.
- id: fig11d-hamming-distance
  statement: The average Hamming distance between words at the same time on different repeats exceeds
    the spike count and increases with activity.
  source: Results, Collective modes are robust to noise, paragraph 6; Figure 11D
  quote: population responses were quite noisy, with Hamming distance exceeding spike count k and
    increasing with activity level
  criterion: Recording (2), 73 repeats, 20 ms words. The Hamming distance between the words of all
    pairs of repeats at each time bin of the clip, averaged over pairs (Figure 11D legend). The spike
    count a pair is filed under is not given; it is read as (a) the mean of the two words' counts,
    (b) the count of one word of the pair, each taken in turn, or (c) the count averaged over repeats
    at that time. Reproduced when, under one reading, the average distance rises with count and exceeds
    it over most of the observed range (more than half of the count values); partially when it rises
    but does not exceed the count. The range over which it exceeds the count is reported. Under (a)
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
cat treehmm.py | head -c 29500
```

```
"""Loading of DRYAD:1f1rc (version 1813) and the tree hidden Markov model of Prentice et al. (2016).

Where the parameters come from:

- 20 ms bins, a word bit is 1 when a cell fires at least once: Methods, Model specification (claims file, common fit).
- Tree emission distributions, Baum-Welch, Kruskal's maximum spanning tree on the pairwise mutual information, uniform
  initial transitions and initial distribution, no initial edges, mode means drawn from U[0.45, 0.55]: Supplement 2.b.
- Edge regularization eta = 0.002 by Supplement Eq. 27 (Methods, Model fitting).
- Number of Baum-Welch iterations: the paper gives none ("a fixed total number", Supplement 2.a.2 and 2.b). The deposited
  files state it, in `hmm_fit.training_iterations`: 150 for the non-repeated movie, 100 for the other three.
- Stationary weights w = sum_b P(a|b) w(b): Methods, Model specification.
- Viterbi path: Methods; Supplement 2.f.
- Several stretches of time (blocks, the non-repeated parts): each stretch starts from the initial distribution, which is
  the average over the stretches. The paper does not discuss this; a standard choice for several sequences.
- Numerics: probabilities are floored at 1e-100. The iterations of the fit run in single precision (_estep_fast);
  posteriors, held-out likelihoods and word probabilities are computed in double precision (_estep). In the forward and backward passes, terms with a normalized weight
  below 1e-14 are skipped (and the step is done again in full whenever the kept mass falls below 1e-2), and values
  below 1e-60 are set to zero. A numerical choice that cannot change a result.
"""

[... 733 more lines not kept]
```

**Agent calls Bash**

```bash
cat treehmm.py | tail -c +29501 | head -c 29500; echo; echo =====RF; head -c 5000 rf.py
```

```
"""Average stimulus (+1 / -1) at each lag before the bins: W is bins x units; returns units x LAGS x 40 x 40."""
        nF = len(self.S)
        C = np.zeros((nF, W.shape[1]), np.float32)
        np.add.at(C, self.frame, W.astype(np.float32))
        out = np.zeros((W.shape[1], LAGS, 1600), np.float32)
        for a in range(0, nF, 10000):
            S = self.S[a:a + 10000].astype(np.float32) * 2 - 1
            for l in range(LAGS):
                c = C[a + l:a + 10000 + l]
                out[:, l] += c.T @ S[:len(c)]
        out /= np.maximum(W.sum(0), 1)[:, None, None]
        return out.reshape(-1, LAGS, 40, 40).transpose(0, 1, 3, 2)              # [row, col]


def ln_model(cb, sta, spikes):
    """LN model of Methods, Linear-nonlinear modeling: the STA within 7 x 7 checks of its peak, logistic nonlinearity,
    gain and threshold by maximum likelihood (Newton). spikes: bins of cb x cells. Returns spike probabilities."""
    P = np.empty(spikes.shape, np.float32)
    par = np.empty((spikes.shape[1], 2))
    for i in range(spikes.shape[1]):
[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +5001 rf.py; ls -la *.ipynb; sed -n '/## Methods/,$p' paper/*.txt | head -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/nb.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n#### [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT:', ''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT:',''.join(d['text/plain'])[:6000])
            if 'image/png' in d: print('--IMG')
        elif 'ename' in o: print('--ERR',o['ename'],o['evalue'])
E
for n in 1 2 3 4 5 6; do python3 $TMPDIR/nb.py ${n}_*.ipynb > $TMPDIR/n$n.txt; wc -c $TMPDIR/n$n.txt; done; head -c 29000 $TMPDIR/n1.txt
```

```
67639 /tmp/claude-1001/n1.txt
28969 /tmp/claude-1001/n2.txt
17426 /tmp/claude-1001/n3.txt
6639 /tmp/claude-1001/n4.txt
26078 /tmp/claude-1001/n5.txt
29745 /tmp/claude-1001/n6.txt

#### [0] markdown
# Collective modes of the non-repeated movie (Prentice et al. 2016)

Reproduces claims of Prentice JS, Marre O, Ioffe ML, Loback AR, Tkačik G, Berry MJ II (2016), *Error-Robust Modes of the Retinal Population Code*, PLoS Computational Biology 12(11), e1005148, [doi:10.1371/journal.pcbi.1005148](https://doi.org/10.1371/journal.pcbi.1005148), on the authors' data in Dryad, [DRYAD:1f1rc](https://doi.org/10.5061/dryad.1f1rc), version 1813 (one zip file, MD5 `f34c92b51f2abcc3ff965500176ff9fc`).

The paper cites no version, and 1813 is the only one published, so it is pinned. Dryad needs a token to download, so the registry stages the file, and the helper `treehmm.py` reads it in place. The claims file `claims/prentice-2016.yaml` was written from the text of the article and its supplement. The helper's docstrings say where each parameter comes from.

| Claim | Statement | Here |
|---|---|---|
| `fig1-synchronous-bouts` | The population response to the non-repeated natural movie (152 cells) consists of rapidly fluctuating groups of about 10 neurons spiking together, interspersed with periods of relative quiescence. | tested |
| `fig1c-sharp-modes-at-high-count` | Periods of high population spike count generally correspond to well-defined modes (posterior probability of one mode near 1), while the posterior is smeared across several modes when the population is more quiescent. | tested |
| `fig3a-one-dominant-mode` | One mode has a much higher probability than the others, the one with the highest emission probability for the all-silent state; the remaining modes have roughly similar probability. | tested |
| `fig3b-active-modes-less-dense` | Modes with higher average spike count pack response space less densely than low-activity modes. | tested |
[... 375 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/n2.txt
```

```
#### [0] markdown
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
| `fig7f-spike-count-distribution` | The model accurately predicts the held-out distribution of the population spike count, including its tail. | teste
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/n3.txt
```

```
#### [0] markdown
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

#### [1] code
import treehmm as th                 # first, as it limits the linear algebra to one thread
%matplotlib inline
import time
[... 219 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/n4.txt|head -c 29000
```

```
#### [0] markdown
# Number of modes against number of cells (Prentice et al. 2016)

Reproduces claims of Prentice JS, Marre O, Ioffe ML, Loback AR, Tkačik G, Berry MJ II (2016), *Error-Robust Modes of the Retinal Population Code*, PLoS Computational Biology 12(11), e1005148, [doi:10.1371/journal.pcbi.1005148](https://doi.org/10.1371/journal.pcbi.1005148), on the authors' data in Dryad, [DRYAD:1f1rc](https://doi.org/10.5061/dryad.1f1rc), version 1813 (one zip file, MD5 `f34c92b51f2abcc3ff965500176ff9fc`).

The paper cites no version, and 1813 is the only one published, so it is pinned. Dryad needs a token to download, so the registry stages the file, and the helper `treehmm.py` reads it in place. The claims file `claims/prentice-2016.yaml` was written from the text of the article and its supplement. The helper's docstrings say where each parameter comes from.

| Claim | Statement | Here |
|---|---|---|
| `figs2-modes-against-cells` | The optimal number of modes grows approximately linearly with the number of cells, with a slope below one (0.63 modes per cell). | tested |

The other claims are in the entry's other notebooks.

#### [1] code
import treehmm as th                 # first, as it limits the linear algebra to one thread
%matplotlib inline
import numpy as np
import matplotlib.pyplot as plt
from treehmm import *

[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/n5.txt
```

```
#### [0] markdown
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
| `fig10-mode-polarity` | Intersection modes are predominantly OFF; union modes occur with both polarities, 6 OFF and 2 ON. | tested |
| `fig10c-dipole-modes` | In the dipole modes, ON and OFF cells both have a high firing probability, and the two gr
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/n6.txt
```

```
#### [0] markdown
# Reliability of modes over stimulus repeats (Prentice et al. 2016)

Reproduces claims of Prentice JS, Marre O, Ioffe ML, Loback AR, Tkačik G, Berry MJ II (2016), *Error-Robust Modes of the Retinal Population Code*, PLoS Computational Biology 12(11), e1005148, [doi:10.1371/journal.pcbi.1005148](https://doi.org/10.1371/journal.pcbi.1005148), on the authors' data in Dryad, [DRYAD:1f1rc](https://doi.org/10.5061/dryad.1f1rc), version 1813 (one zip file, MD5 `f34c92b51f2abcc3ff965500176ff9fc`).

The paper cites no version, and 1813 is the only one published, so it is pinned. Dryad needs a token to download, so the registry stages the file, and the helper `treehmm.py` reads it in place. The claims file `claims/prentice-2016.yaml` was written from the text of the article and its supplement. The helper's docstrings say where each parameter comes from.

| Claim | Statement | Here |
|---|---|---|
| `fig11b-information-efficiency` | The median information efficiency of modes over repeats is 0.57 for the natural movie, 0.60 for the moving bar and 0.44 for white noise, and is above 0.80 for some modes. | tested |
| `fig11-modes-exceed-cells` | For the natural movie, modes are more informative than single cells, with a median efficiency of 0.57 against 0.41 and a best value of 0.81 against 0.68. | tested |
| `fig11c-words-unreliable` | The reproducibility of individual words falls with spike count and is at its minimum possible level by a count of 5. | tested |
| `fig11c-modes-reliable` | Mode reproducibility is substantially higher than that of words and increases slightly with activity level. | tested |
| `fig11d-hamming-distance` | The average Hamming distance between words at the same time on different repeats exceeds the spike count and increases with activity. | tested |
| `fig11a-reproducibility-drops` | Mode reproducibility over repeats is generally high but drops during quiescence (no more than two cells spiking) and during transitions between modes. | 
[... 329 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28900 $TMPDIR/n1.txt | head -c 29500
```

```
gest against the rest (w1/w2 must exceed every other adjacent ratio, or 2)")
fig, ax = plt.subplots(figsize=(6, 2.6))
for n, c in (("start 0", "#335c81"), ("deposited", "#c0692b")):
    ax.semilogy(np.sort(models[n].w)[::-1], ".-", color=c, label=n)
ax.set(xlabel="mode rank", ylabel="weight"); ax.legend(frameon=False); plt.show()
--OUT: mode weights: the largest against the rest (w1/w2 must exceed every other adjacent ratio, or 2)
             largest  silent mode       same  rank of silent         w1         w2      w1/w2  largest other ratio   w2/w_min  Q1(silent)  Qmax(silent)
start 0           24           24       True               1     0.0868     0.0378        2.3                  1.3        6.1       0.736         0.736
start 1           47           47       True               1     0.0696     0.0388       1.79                 1.49       5.91       0.706         0.706
start 2           40           40       True               1     0.0676     0.0428       1.58                 1.49       6.41       0.733         0.733
start 3           40           40       True               1       0.07     0.0501        1.4                 1.44        8.6       0.739         0.739
start 4            7            7       True               1     0.0919     0.0335       2.74                 1.27       5.01       0.732         0.732
75 iter           24           24       True               1     0.0793     0.0371       2.13                 1.16       6.17        0.74          0.74
half              24           24       True               1      0.109     0.0467       2.34                 1.28       13.2       0.723         0.723
deposited         52           52       True               1     0.0543     0.0478       1.14                 1.54        7.9       0.708         0.708

--OUT: <Figure size 600x260 with 1 Axes>
--IMG

#### [26] markdown
[... 375 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58400 $TMPDIR/n1.txt; tail -c 700 $TMPDIR/n6.txt; which pdftotext; python3 -c "import numba,scipy,sklearn;print('ok')"; python3 -c "import fitz" ; python3 -c "import pypdf"
```

```
Exit code 1
ian {np.median(r0):.2f}, "
                  f"share above the largest shuffled {(r0 > v.max()).mean():.2f} | all pairs: shuffled {np.median(D[low]):.2f}, real {np.median(Dm['start 0', c][low]):.2f}")
--OUT: seed +0 bins  pooled words per mode: median 330 (real 420) | nearest: shuffled median 0.68, max 1.01; real median 2.34, share above the largest shuffled 1.00 | all pairs: shuffled 1.01, real 3.50
seed +0 bins  mean   words per mode: median 330 (real 420) | nearest: shuffled median 0.74, max 1.15; real median 2.38, share above the largest shuffled 1.00 | all pairs: shuffled 1.02, real 3.48
seed +0 words pooled words per mode: median 420 (real 420) | nearest: shuffled median 0.78, max 1.31; real median 2.34, share above the largest shuffled 1.00 | all pairs: shuffled 1.00, real 3.50
seed +0 words mean   words per mode: median 420 (real 420) | nearest: shuffled median 0.79, max 1.37; real median 2.38, share above the largest shuffled 1.00 | all pairs: shuffled 1.00, real 3.48
seed +1000 bins  pooled words per mode: median 338 (real 420) | nearest: shuffled median 0.69, max 0.94; real median 2.34, share above the largest shuffled 1.00 | all pairs: shuffled 1.02, real 3.50
seed +1000 words pooled words per mode: median 420 (real 420) | nearest: shuffled median 0.76, max 1.20; real median 2.34, share above the largest shuffled 1.00 | all pairs: shuffled 1.00, real 3.50
seed +2000 bins  pooled words per mode: median 328 (real 420) | nearest: shuffled median 0.71, max 0.96; real median 2.34, share above the largest shuffled 1.00 | all pairs: shuffled 1.03, real 3.50
seed +2000 words pooled words per mode: median 420 (real 420) | nearest: shuffled median 0.78, max 1.22; real median 2.34, share above the largest shuffled 1.00 | all pairs: shuffled 0.99, real 3.50
seed +3000 bins  pooled words per mode: median 333 (real 420) | nearest: shuffled median 0.69, max 0.94; real median 2.34, share above the largest shuffled 1.00 | all pairs: shuffled 1.02, real 3.50
s
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "" paper/*.txt | sed -n '18,75p' | cut -c1-9000 | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent**

The notebooks and the claims file are read. Next I'm checking the remaining Results text, then the supplement, the archive metadata and the helper functions.

**Agent calls Bash**

```bash
sed -n '76,175p' paper/*.txt | cut -c1-7000 | head -c 29800
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '76,175p' paper/*.txt | cut -c1-7000 | tail -c +29800 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/v && cd $TMPDIR && python3 -m venv v 2>&1 | tail -1; v/bin/pip -q install numba numpy scipy threadpoolctl pypdf matplotlib 2>&1 | tail -3; v/bin/python -c "import numba,scipy,pypdf;print('ok')"; curl -s -m 60 "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.1f1rc" | head -c 5000; echo; curl -s -m 60 "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.1f1rc/versions" | head -c 4000
```

Result: the fetched text is not kept.

**Agent**

The archive lists one version (1813), as the notebook says. Now the supplement and the file list.

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python -I -c "
import pypdf
r=pypdf.PdfReader('paper/10.1371-journal.pcbi.1005148.supp-pcbi.1005148.s001.pdf')
print('\n'.join(f'=== p{i+1}\n'+p.extract_text() for i,p in enumerate(r.pages)))" > $TMPDIR/s.txt; wc -c $TMPDIR/s.txt; head -c 29000 $TMPDIR/s.txt; curl -s "https://datadryad.org/api/v2/versions/1813/files" | head -c 1500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/s.txt | head -c 28000; curl -s "https://datadryad.org/api/v2/versions/1813/files" | head -c 1500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
s=open(os.environ.get('TMPDIR','/tmp/claude-1001')+'/s.txt').read()
a=s.index('=== p3'); b=s.index('=== p6'); print(s[a:b])
E
```

```
=== p3
Supplementary Information 3
§1.b. Supplementary Figure 2. Relation between number of modes and cells.
Figure S2. Number of modes as a function of number of cells. We generated
random subsets of 30, 40,..., 150 cells such that each subset was contained within the
next larger subset (i.e., a random 30-cell subset was chosen, then 10 random additional
cells were adjoined to generate the 40-cell subset, and so on). For each subset, we ﬁt
the model and identiﬁed the optimal number of modes by maximizing the test likelihood
in 2-fold cross-validation, as described in the main text. We repeated this procedure 10
times, with diﬀerent randomly-generated cell subsets. Dots = average number of modes
over the 10 repetitions, error bars = ±1 standard deviation. Line = best linear ﬁt. The
scaling of mode number with cell number is approximately linear with a small slope (less
than unity).
=== p4
Supplementary Information 4
§2. Supplemental Experimental Procedures
§2.a. Fitting a simpliﬁed model. Before describing the full methodology of ﬁtting the
hidden Markov model described in the main text, we will ﬁrst build intuition by presenting
a simpler, special case of the full model. This model is a mixture model (so time bins are
statistically independent, unlike in the hidden Markov model) with independent emission
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
s=open(os.environ.get('TMPDIR','/tmp/claude-1001')+'/s.txt').read()
a=s.index('=== p6'); b=s.index('=== p15'); print(s[a:b][:27000])
E
```

```
=== p6
Supplementary Information 6
simplify the calculation of these quantities by application of Bayes’ rule, giving:
P1(α,t) ≡P (αt|{σ}T 0 ) = F (α,t)B(α,t)/Z1(t) (6)
P2(α,β,t) ≡P (αt,βt−1 |{σ}T 0 ) = F (β,t− 1)B(α,t)Qα({σ}t)T (β →α)/Z2(t) (7)
Here, we have introduced the forward and backward ﬁltering distributions F (α,t) and
B(α,t):
F (α,t) ≡P (αt,{σ}t 0) (8)
B(α,t) ≡P ({σ}T t+1 |αt) (9)
And Z1(t), Z2(t) are simply normalizing constants. The E-step thus reduces to calculation
of the forward and backward functions. Further use of Bayes’ rule yields iterative equations
for these quantities:
F (α,t) = Qα({σi(t)})
modes∑
β
T (β →α)F (β,t− 1) (10)
B(α,t) =
modes∑
β
Qβ({σi(t + 1)})T (α→β)B(β,t + 1) (11)
[... 401 more lines not kept]
```

**Agent**

The supplement and the single-file listing match what the notebooks cite. Last step: testing the helper functions on synthetic inputs.

**Agent calls Bash**

```bash
cd  cp treehmm.py rf.py $TMPDIR/v/ ; cat > $TMPDIR/v/t.py <<'E'
import itertools, numpy as np, treehmm as th, rf
from treehmm import *
rng=np.random.default_rng(1)
N,M=8,3
W=np.array(list(itertools.product([0,1],repeat=N)),bool).T
# generate correlated clustered data
means=rng.uniform(.03,.6,(M,N)); A=np.full((M,M),.1)+.7*np.eye(M)
T=20000; z=[0]
for t in range(T-1): z.append(rng.choice(M,p=A[z[-1]]))
z=np.array(z); X=rng.random((N,T))<means[z].T
X[1]^= (X[0]&(rng.random(T)<.5))
m=fit(X,M,3,80)
print("mixture sums to",np.exp(m.log_word(W)).sum(),"each mode",np.exp(m.log_emission(W)).sum(0))
Q=np.exp(m.log_emission(W)); print("entropy err",np.abs(-(Q*np.log2(Q)).sum(0)-m.entropy_bits()).max())
print("diag",np.sort(np.diag(m.A)),"trace monotone",np.diff(m.trace).min())
mean,S=m.moments(); P=np.exp(m.log_word(W)); print("moment err",np.abs(mean-W@P).max(),np.abs(np.triu((W*P)@W.T-S,1)).max())
Y=m.sample(400000,rng); print("sample mean err",np.abs(Y.mean(1)-mean).max(), "pair err",np.abs(np.triu((Y.astype(float)@Y.T)/4e5-S,1)).max())
# brute hmm on 6 bins
x=X[:,:6]; L=np.exp(m.log_emission(x)); best=(-1,None); tot=0
tot2=0
for s in itertools.product(range(M),repeat=6):
    p=m.w0[s[0]]*L[0,s[0]]; q=m.w[s[0]]*L[0,s[0]]
    for t in range(1,6): p*=m.A[s[t-1],s[t]]*L[t,s[t]]; q*=m.A[s[t-1],s[t]]*L[t,s[t]]
    tot+=p; tot2+=q
    if p>best[0]: best=(p,s)
print("ll",np.log(tot)/6,m.posterior(x)[0],"heldout",np.log(tot2)/6,m.hmm_loglik(x),"viterbi",best[1],m.viterbi(x))
# K-pairwise normalisation on small N
A_,B_=X[:,:10000],X[:,10000:]
K=fit_kpairwise(A_,5,400,10000)
lp=kpairwise_logp(K,W); print("KP sum of probabilities",np.exp(lp).sum())
kl=lambda lp:(np.exp(lp)*0).sum()
U,n,_=unique_words(B_); print("KP test ll",(n/n.sum()*kpairwise_logp(K,U)).sum(),"HMM",(n/n.sum()*fit(A_,3,1,80).log_word(U)).sum(), "emp ent",(n/n.sum()*np.log(n/n.sum())).sum())
R=ReliableInteractions(A_,2); Ua,na,_=unique_words(A_); k=na>=2; print("RI on reliable words err",np.abs(R.logp(Ua[:,k])-np.log(na[k]/na.sum())).max())
# dprime
a=rng.normal(0,1,(5,4000)); b=rng.normal(0,1,(5,4000)); b[0]+=2; print("d' (2):",dprime_matrix([a,b])[0,1],dprime_matrix([a,b],"mean","ridge")[0,1])
print("eff: perfect",efficiency(np.array([[1.,0,0,1]])),"flat",efficiency(np.array([[.3]*4])))
ids=rng.integers(0,6,(7,60)); sym,nn,aa,bb,cc,fa,fb=reproducibility(ids)
s=0; v=[];c=[]
for r in range(7):
    for t in range(60):
        if ids[r,t]==s: v.append(np.mean([(ids[q,max(0,t-4):t+5]==s).any() for q in range(7)]))
print("repro",aa[0],np.mean(v))
# rf: Gaussian of known size
yy,xx=np.mgrid[:40,:40]; sg=1.4; sp=-np.exp(-((xx-20)**2+(yy-17)**2)/2/sg**2)
tt=np.exp(-(np.arange(30)-8)**2/18.); K3=tt[:,None,None]*sp+rng.normal(0,.01,(30,40,40))
for kern in("3x3","full"):
    o=rf.characterize(dict(name=0,K=K3,seed=1,starts=10,dog=True,kernel=kern)); print(kern,"radius",o["radius"],"expected full",np.sqrt(5.991*(sg**2+1))*55,"sd",o["radius_sd"],"pol",o["polarity"],"snr",o["snr"],"ratio",o["ratio"],"mean",o["mean"])
# random partition: silent word exceeding all capacities
w=np.r_[.074,np.full(99,.926/99)]; p=np.r_[.075,rng.dirichlet(np.ones(20000)*.05)*.925]; z=random_partition(p,w,rng); occ=np.bincount(z,p,100); print("partition corr",np.corrcoef(occ,w)[0,1],"max diff",abs(occ-w).max())
# scatter of radius estimates against reported sd
rs=[];sd=[]
for i in range(30):
    o=rf.characterize(dict(name=0,K=tt[:,None,None]*sp*.05+rng.normal(0,.01,(30,40,40)),seed=i,starts=5)); rs.append(o["radius"]);sd.append(o["radius_sd"])
print("true scatter of radius over noise draws",np.std(rs),"reported sd",np.median(sd),"mean",np.mean(rs))
E
cd $TMPDIR/v && bin/python t.py
```

```
mixture sums to 1.0 each mode [1. 1. 1.]
entropy err 2.6645352591003757e-15
diag [0.79989668 0.80342445 0.80418835] trace monotone -1.4667551440084026e-07
moment err 1.1102230246251565e-16 8.326672684688674e-17
sample mean err 0.0009616517510899203 pair err 0.0012174427942401866
ll -5.129503201843793 -5.129503201843793 heldout -5.257407477129651 -5.257407477129652 viterbi (2, 2, 2, 1, 1, 1) [2 2 2 1 1 1]
KP sum of probabilities 1.0028908756978963
KP test ll -4.880951484893587 HMM -4.875873500062686 emp ent -4.8624091235826015
RI on reliable words err 5.329070518200751e-15
d' (2): 1.9790201038275692 1.9790201037043034
eff: perfect [1.] flat [0.]
repro 0.76734693877551 0.76734693877551
3x3 radius 216.0785330420875 expected full 231.61047903754266 sd 0.017157945658121888 pol -1.0 snr 853.4113742157411 ratio 0.0 mean [20.00034091 16.9947847 ]
full radius 232.48498529698006 expected full 231.61047903754266 sd 0.008095830909881647 pol -1.0 snr 2077.1854698252655 ratio 0.0 mean [20.00072306 16.99496052]
partition corr 0.08913262129522154 max diff 0.06564646464646465
true scatter of radius over noise draws 7.30229442859763 reported sd 0.617058568543535 mean 222.0147680438702
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -c '^- id:' prentice-2016.yaml; grep '^- id:' prentice-2016.yaml
```

```
47
- id: fig1-synchronous-bouts
- id: fig1c-sharp-modes-at-high-count
- id: fig2d-number-of-modes
- id: fig3a-one-dominant-mode
- id: fig3b-active-modes-less-dense
- id: fig3c-entropy-increases-with-count
- id: fig3c-capacity-grows-faster
- id: fig4a-self-transition
- id: fig4a-dwell-times
- id: fig4c-transition-entropy
- id: fig4c-no-strong-sequences
- id: fig5b-cells-per-mode
- id: fig5c-modes-per-cell
- id: fig6a-hmm-beats-k-pairwise
- id: fig6b-hmm-matches-reliable-interactions
- id: fig7bc-moments-reproduced
- id: fig7-tree-improves-moments
- id: fig7d-word-probabilities
- id: fig7f-spike-count-distribution
[... 28 more lines not kept]
```

**Agent**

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
| fig4a-dwell-times | not_reproduced | (a) gives 43.8 to 103 ms and (b) 45.4 to 148 ms, so both ends are out under both readings (NB1 [35]). See problem 11. |
| fig4c-transition-entropy | reproduced | The medians are 2.09 and 4.04 bits (NB1 [37]). |
| fig4c-no-strong-sequences | not_reproduced | Four modes fall below the box-plot bound on the off-diagonal entropy, so even the partial rule fails. The lowest is still 3.02 bits (about 8 modes). Start 3 and the deposited model have none below that bound (NB1 [39]). |
| fig5b-cells-per-mode | reproduced | Reading (a): mean 12.8, 58.6% of modes with ≤10 cells, 21.4% with >20, skew 1.72 (NB1 [41]). |
| fig5c-modes-per-cell | reproduced | The mean is 5.91. The skew of −0.59 is smaller in size than 1.72 (NB1 [41]). |
| fig6a-hmm-beats-k-pairwise | not_reproduced | The HMM is lower in 10 of 10 block splits (median −0.0127 nats per bin) and 4 of 4 bin splits (NB2 [7]). |
| fig6b-hmm-matches-reliable-interactions | reproduced | Under (a) the HMM median −3.013 is above the lowest RI value −3.039, and (c) also passes. (b) fails, and the HMM median is below the RI median under every reading (NB2 [9]). |
| fig7bc-moments-reproduced | reproduced | Only the binned readings pass: (b,i) gives 0.996 and 0.879, and (b,ii) with raw triplets gives 0.938 and 0.768. The first-listed pair-by-pair reading gives 0.890 for pairs but 0.487 for triplets (NB2 [13]). |
| fig7-tree-improves-moments | reproduced | Under (b,ii) with raw triplets, independent emissions give 0.899 and 0.693, against 0.938 and 0.768 for the tree. Both are in tolerance and lower. Seed +4000 misses on triplets (0.630). Under (b,i) the triplet direction reverses (NB2 [13]). |
| fig7d-word-probabilities | reproduced | 83.8% (a) and 89.9% (b) of words are inside the interval, r = 0.904, median ratio 0.74. Words with 4 to 5 counts are underestimated (0.57) (NB2 [15]). |
| fig7f-spike-count-distribution | not_reproduced | The model is within a factor of 2 at 22 of 24 values of k. The tail is underestimated (down to 0.36), and every one of the six fits fails somewhere at k ≥ 19 (NB2 [17]). |
| fig7e-low-count-words-underestimated | reproduced | All three parts hold: 6.7e-9 against 2.2e-5; biases −7.4e-4 and −1.0e-3; 99.7% / 93.1% of words inside the synthetic range (NB2 [19]). |
| rare-words-share | partially_reproduced | The share of unique words is 90.8% and passes. The mass is 44.5% (all bins) or 54.0% (non-silent), against 38 ± 3.8, and no reading passes. The criterion has no partial rule; this is my judgement (NB1 [51]). |
| figs1-zipf | partially_reproduced | Least squares on the whole recording gives −0.923, within 10% but outside the interval. Some half-data fits give −0.98, but the criterion does not list halves (NB1 [53]). |
| fig8c-nearest-neighbour-dprime | reproduced | The smallest d' is 1.58, and 81% of modes exceed 2. This is stable over all options and starts (NB1 [43]). |
| fig8c-dprime-increases-with-count | reproduced | rho = 0.66, p = 5e-10 (NB1 [45]). |
| fig8d-all-pairs-dprime | reproduced | The central 90% is 2.50 to 4.88, and the median 3.50 is above 2.34. The central 95% (to 5.18) fails (NB1 [47]). |
| fig8-shuffled-modes-overlap | reproduced | The shuffled nearest-neighbour medians are 0.68 to 0.80 against 2.34. All real modes exceed the largest shuffled value under both shuffles (NB1 [49]). |
| fig9-checkerboard-50-modes | partially_reproduced | The non-repeated data give a best M of 60 over 10 folds, which is in range. The first-listed whole recording gives 130, the edge of its grid, on one fold. The criterion does not say one reading suffices (NB3 [7]). |
| fig9-ln-model-6-modes | partially_reproduced | The LN optimum is 20 (mixture) or 30 (full HMM), against 60 for the data. The mixture is below half; the full HMM is exactly half. Neither is within 3 to 9 (NB3 [9]). |
| fig9-shuffled-1-mode | reproduced | M = 1 is best in every fold, for both likelihoods and both data readings (NB3 [11]). |
| cell-types-off-on | reproduced | Rule (a) gives exactly 122 OFF and 33 ON; rule (b) gives 129 and 26 (NB5 [5]). |
| fig10-mode-types | partially_reproduced | Counts are 36 / 8 / 2 / 4 / 0 against 24 / 8 / 3 / 14 / 1. All three types occur and intersection is the most common, in every fit (NB5 [9]). See problem 1. |
| fig10-union-intersection-size | partially_reproduced | Union is +37.9% (p = 3.9e-3) and intersection −12.2% (p = 1.5e-11), so both medians are out. The tests are close to circular because the classes are defined by the sign. All monopole modes: −9.8% (NB5 [11]). |
| fig10-radii | not_reproduced | Union 250, intersection 145, independent 169, cells 153 µm. Only cells are in tolerance. Independent is larger than cells, so the partial rule's order also fails (NB5 [11]). |
| figs4-independent-modes-match-cells | blocked (other) | p = 0.62, but only 4 modes are independent. With n = 4 the smallest possible two-sided p is 0.125, so the test cannot reject. The literal criterion (p > 0.05) would pass with no evidential value (NB5 [11]). |
| fig10-mode-polarity | partially_reproduced | 35 of 36 intersection modes are OFF. Union modes are 3 OFF and 5 ON (2 and 6 under rule b), against 6 and 2 (NB5 [13]). |
| fig10c-dipole-modes | not_reproduced | One of two dipole modes has active cells of both types, with one cell each; the other has none. That is not "most". It varies with the start, and start 1 would pass (NB5 [15]). |
| mode-temporal-profiles-slower | reproduced | Width is 179 against 145 ms (p = 2.5e-3), and delay is equal at 150 ms. Start 3 fails (delay 133 ms). No start-0 mode is biphasic by the 0.4 rule (NB5 [17]). |
| fig11b-information-efficiency | partially_reproduced | Medians are 0.559, 0.595 and 0.533. White noise is lowest but outside 0.44 ± 0.044. Two bar modes exceed 0.80 (NB6 [7]). |
| fig11-modes-exceed-cells | partially_reproduced | Modes are 0.559 and 0.690; cells are 0.416 and 0.676. The best mode is below 0.729. Starts 2 and 4 would pass in full (NB6 [9]). |
| fig11c-words-unreliable | reproduced | Reading (a) falls from 0.120 at k = 1 to 0.0143 at k = 5, with a minimum of 0.0137 (NB6 [11]). |
| fig11c-modes-reliable | reproduced | Reading (a)(ii): modes are above words in every bin from 1 to 20, rho = 1.00. The rise is not significant under (c) (NB6 [11]). |
| fig11d-hamming-distance | reproduced | Distance exceeds the count at 92% (a), 72% (b) and 100% (c) of count values, and rises with count (NB6 [13]). |
| fig11a-reproducibility-drops | reproduced | (a) 0.500 quiescent against 0.655; 0.490 transition against 0.749. (b) agrees, as do all starts (NB6 [15]). |
| fig11e-shuffled-means | reproduced | The median is 0.360, p = 2e-30. All five permutations are in range (NB6 [17]). |
| fig11e-random-partition | reproduced | Partition 0.175, chance 0.148, p = 3e-34 (NB6 [19]). |
| mode-entropy-rate | reproduced | (a) 1.94 and (c) 1.92 bits/s per neuron. The true entropy rate (b) is 0.67 (NB1 [55]). |
| figs2-modes-against-cells | not_reproduced | The slope is −0.317 (full HMM) or −0.100 (mixture) (NB4 [5]). |

**Blocked claim, checked at the archive.**
- The API lists one version (1813) with one file, and its MD5 matches the notebook's.
- By the notebook's account, the deposited checkerboard model has 115 cells, not 155, and matches the recording at no offset. The authors' own mode and cell radii therefore cannot be paired.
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
6. **[does not affect a conclusion, as far as shown]** NB2, NB3, NB4 and NB5 give no result at half the iterations, which the claims file requires. NB1 and NB6 do.
7. **[does not affect a conclusion]** NB3 [7], [9], [11]. Single-bin folds (reading B) were not run for the Figure 9 claims, and this is not stated.
8. **[does not affect a conclusion]** `fit_kpairwise`. The algorithm is the author's own, stated as an assumption. It fits its constraints to within about 0.6 sampling errors. In my 8-cell test its probabilities summed to 1.003, too small to explain a 0.013 nat gap. The smallest single-split gap (0.0023) is within its normalization error (about 0.005), but the other evidence is consistent.
9. **[does not affect a conclusion]** NB6 [19]. The partition's mode probabilities correlate only 0.32 with the true weights (largest difference 0.066), where the paper says they are "extremely close". My simulation gives the same when the silent word exceeds every mode's capacity and is placed at random. The notebook prints this without comment.
10. **[does not affect a conclusion]** `rf.window`. The 3x3 kernel, used as the main reading, truncates a 1-check Gaussian and biases radii low (216 against 232 µm in my test). The full kernel was also run and changes no outcome except fig10c, where both dipole modes would pass under (a).
11. **[does not affect a conclusion]** Claims file, fig4a-dwell-times. The formula 20·p/(1−p), which is not a listed reading, gives 19.8 to 76.7 ms on the deposited model, matching the paper's 20 and 77. The paper's number probably uses it, so the readings may be incomplete. With the notebook's own fit it gives 23.8 to 83.2 ms, so only the maximum would pass.
12. **[does not affect a conclusion]** `load_recording`. Repeats are cut on a global 20 ms grid, so onsets can be misaligned by up to one bin. The deposited mode sequences span the whole recording in the same way.
13. **[does not affect a conclusion]** NB3 [3]. The spike-triggered averages match the deposited ones best at a one-frame shift (0.628 against 0.511). The offset applies equally to cells and modes.

**Helper functions that passed on synthetic input:**
- **Model:** normalization, entropy, moments, sampling, forward likelihood and Viterbi (against brute-force enumeration).
- **Measures:** reliable interactions, d', efficiency and reproducibility.

I found no hard-coded results. Apart from the disclosed repeat leakage in problem 2, I found no training/test leakage.

## C. What I could not check

- **The data itself.** I did not download it, so the file problems in NB1 [5] to [17] rest on the printed output.
- **The main figures.** Only their legends are in `paper/`.
- **figs4 with usable power.** Signed-rank tests and median differences at 4 to 10 sd, or with a radius error from resampling (for example, bootstrapping the mode's time bins), would have allowed a judgement.
- **Whether the K-pairwise result depends on convergence.** Test likelihood at two or more step counts would show it.
- **Whether the LN optimum is below half.** Grid points at 25 and between 50 and 70, on all folds, would settle it.
- **The whole-recording optimum.** A grid beyond 130 on all ten folds, or folds that keep the repeats together, would locate it.
- **Why white-noise efficiency is 0.53 and not 0.44.** The deposited checkerboard model does not match the recording, so the authors' fit cannot be compared.
- **Half-iteration sensitivity** in NB2 to NB5. A row at half the iterations for each would do.

## End of run

28 turns, 4 minutes, $2.35 at API prices, result: success.
