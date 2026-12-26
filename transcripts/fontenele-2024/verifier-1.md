# fontenele-2024 · verifier-1 · run 51924281272

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100 | xargs ls -la; ls docs docs/*
```

```
Exit code 2
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 08:52 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 08:52 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 26 09:18 ./.env
-rw-r--r-- 1 runner runner       0 Dec 26 09:18 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 26 09:18 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 26 09:18 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 26 09:18 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 26 09:18 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 26 09:18 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 26 09:18 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 08:52 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 08:52 ./.github
-rw-r--r-- 1 runner runner       0 Dec 26 09:18 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 08:52 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 08:52 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 26 09:18 ./.npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 08:52 ./.profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 08:52 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 08:52 ./.vscode
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cat fontenele-2024.yaml
```

```
<persisted-output>
Output too large (58.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/70fda8ac-2a60-451b-99bb-5ace561b3e7e/tool-results/bv05mbeow.txt

Preview (first 2KB):
# Claims for Fontenele, Sooter, Norman, Gautam & Shew (2024), Science Advances, eadj9303, on
# Figshare 25451788.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read. paper/10.1126-sciadv.adj9303.txt, the version of record from PubMed Central
# (PMC11051676), with main text, legends and Materials and Methods. That file names the supplement
# but does not hold it. The supplement (sciadv.adj9303_sm.pdf, 22 pages, md5
# a9918d40131da1dea2396a4248d808bb, Supplementary Text, Figs. S1 to S7, Table S1) and Figures 1 to 4
# were fetched in this run from the PubMed Central open access bucket
# (https://pmc-oa-opendata.s3.amazonaws.com/PMC11051676.1/) and read. They are not under paper/, so
# every quote below is from the main text, and what comes only from the supplement is marked so.
#
# Code. The paper links two deposits. (1) Figshare 24530434 version 1, one file, mhpSim.m (md5
# d06a51eb06b7ef7c26e953974cac5d10), read. It simulates the Hawkes process and returns spike times
# and unit numbers; it holds no avalanche analysis. Its local-connectivity option calls getLocCon,
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat crit.py hawkes.py
```

```
<persisted-output>
Output too large (34KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/70fda8ac-2a60-451b-99bb-5ace561b3e7e/tool-results/brqgh9d0y.txt

Preview (first 2KB):
"""Loading and measures for Fontenele et al. (2024) on Figshare 25451788 version 1.

Where each choice comes from is said beside it. "Methods" is the Materials and Methods of
doi:10.1126/sciadv.adj9303; letters in brackets are the common methods listed at the top of
claims/fontenele-2024.yaml. The paper says its analysis code is on Figshare 25451788; it is not
there, so nothing here comes from that code.
"""

import hashlib
import io
import json
import urllib.request
import zlib

import fsspec
import numpy as np
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/r.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']} ec={c.get('execution_count')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        print('--- OUT', o['output_type'], [k for k in o.get('data',{})]); print(''.join(t))
E
python3 $TMPDIR/r.py recordings_fontenele_2024.ipynb > $TMPDIR/rec.txt; python3 $TMPDIR/r.py model_fontenele_2024.ipynb > $TMPDIR/mod.txt; wc $TMPDIR/*.txt; head -c 28000 $TMPDIR/rec.txt
```

```
514   6463  42527 /tmp/claude-1001/mod.txt
  1649  17062 110406 /tmp/claude-1001/rec.txt
  2163  23525 152933 total

##### [0] markdown ec=None
# Low-dimensional criticality in motor cortex (Fontenele et al. 2024): the recordings

**Paper.** Fontenele AJ, Sooter JS, Norman VK, Gautam SH, Shew WL (2024). Low-dimensional criticality embedded in
high-dimensional awake brain dynamics. *Science Advances* 10, eadj9303. [doi:10.1126/sciadv.adj9303](https://doi.org/10.1126/sciadv.adj9303).
The claims file was written from the version of record (PMC11051676) and its supplement.

**Dataset.** [Figshare 25451788](https://doi.org/10.6084/m9.figshare.25451788.v1), version 1, the version the task pins, the only one
published, and the item the paper cites. It holds spike times and wheel speed of 11 recordings, `SPK_Rec_0` to `SPK_Rec_10`.
The paper analysed 19. The analysis code the paper says is there is not.

**The power-law fit.** The Methods do not bound the exponent. The rule they give, applied without bounds, passes exponential data
over 4 decades, so this attempt assumes the bounds of a later routine by the same authors, `plfit2023.m` (exponents 0.9 to 3.5, more than 20
events). Every fit is also made with the bounds of ref. 38, on which the paper says it built, and most with none. In the outputs: `main`
is the assumed fit (sizes continuous, durations discrete); `cont` has both continuous; `auto` treats whole-number sizes as discrete;
`ref38`, `wide` (0.9 to 5) and `literal` (no bounds) change the bounds.
[... 448 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 fontenele-2024.yaml
```

```
# Claims for Fontenele, Sooter, Norman, Gautam & Shew (2024), Science Advances, eadj9303, on
# Figshare 25451788.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read. paper/10.1126-sciadv.adj9303.txt, the version of record from PubMed Central
# (PMC11051676), with main text, legends and Materials and Methods. That file names the supplement
# but does not hold it. The supplement (sciadv.adj9303_sm.pdf, 22 pages, md5
# a9918d40131da1dea2396a4248d808bb, Supplementary Text, Figs. S1 to S7, Table S1) and Figures 1 to 4
# were fetched in this run from the PubMed Central open access bucket
# (https://pmc-oa-opendata.s3.amazonaws.com/PMC11051676.1/) and read. They are not under paper/, so
# every quote below is from the main text, and what comes only from the supplement is marked so.
#
# Code. The paper links two deposits. (1) Figshare 24530434 version 1, one file, mhpSim.m (md5
# d06a51eb06b7ef7c26e953974cac5d10), read. It simulates the Hawkes process and returns spike times
# and unit numbers; it holds no avalanche analysis. Its local-connectivity option calls getLocCon,
# which is not in the deposit. (2) The analysis code, which the paper says is on Figshare 25451788
# with the spike data. It was NOT read, because a reader may not open the dataset's files. The
# author should read it first. Where it settles a detail named as open below, it is the paper's
# code and decides the reading (docs/protocol.md, Reader, steps 2 and 3).
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 fontenele-2024.yaml | head -c 24000
```

**Agent calls Bash**

```bash
tail -c +48001 fontenele-2024.yaml
```

```
tivity-higher-dimension
  statement: In the model, spatially local connectivity makes the critical dynamics higher
    dimensional; the wider the connections, the lower the critical dimension.
  source: Results, Theory of critical dynamics confirms experimental results, paragraph 4; Fig. S7C and
    Supplementary Text, Dimensionality of critical dynamics (supplement)
  quote: we show that the model can generate higher dimensional dynamics if we implement spatially
    dependent local connectivity
  data: elsewhere
  where: Not deposited; generated by the paper's simulation code, Figshare
    doi:10.6084/m9.figshare.24530434.v1 (mhpSim.m)
  criterion: Hawkes process on a 50 x 50 lattice, each site connected with equal weight to the sites
    of a square of side 3, 5, 7 or 9 centred on it, largest eigenvalue 0.99, mu = 6 (readings of [I]), a 15 x
    15 patch analysed at 30 <ISI> and dc by [F] (Fig. S7 legend and axis). The connectivity function
    is missing from the deposit and is written from the legend. Open are the lattice edge, (a) open or
    (b) periodic, and self-connections, (c) kept or (d) left out. Reproduced when dc falls from side 3
    to side 9 without a rise between and exceeds 1 at side 3.
- id: fig4cd-variance
  statement: Population activity fluctuates with much larger variance in the critical subspace than in
    the desynchronized subspace of the same dimension just beyond it.
  source: Results, Desynchronized subspace coexists with the critical subspace, paragraph 3; Figure 4B
[... 111 more lines not kept]
```

```
nce: 1.8
    unit: recordings
  criterion: Neurons are dropped at random, PCA is run again, and the population sum rebuilt from
    the first dc PCs of the rest is compared by Pearson's correlation with that rebuilt from the
    critical subspace of all neurons, dc being the original one. The value is the mean over 100
    random subsets per recording (Fig. S3 legend). 50 ms bins and dc by [F].
- id: figs3-discard-half
  statement: Discarding half of the recorded neurons still gives a correlation above 0.8 on average
    with the original critical subspace.
  source: Results, Critical subspace is stable and distributed across the population, paragraph 5;
    Fig. S3 (supplement)
  quote: Even discarding half of the recorded neurons resulted in a correlation above 0.8, on average
  depends_on:
  - fig1k-critical-dimension
  criterion: As figs3-discard-20-percent, dropping half of the neurons. Reproduced when the mean over
    recordings of each recording's mean over 100 subsets exceeds 0.8. The case of 80% dropped, which
    the text names without a result, is reported.
- id: figs3-discard-top-loadings
  statement: Excluding the neurons with the top 2% loadings on each PC of the critical subspace still
    gives a correlation above 0.8 on average with the original.
[... 307 more lines not kept]
```

**Agent calls Bash**

```bash
cat crit.py
```

```
"""Loading and measures for Fontenele et al. (2024) on Figshare 25451788 version 1.

Where each choice comes from is said beside it. "Methods" is the Materials and Methods of
doi:10.1126/sciadv.adj9303; letters in brackets are the common methods listed at the top of
claims/fontenele-2024.yaml. The paper says its analysis code is on Figshare 25451788; it is not
there, so nothing here comes from that code.
"""

import hashlib
import io
import json
import urllib.request
import zlib

import fsspec
import numpy as np
import pandas as pd
from numba import njit
from scipy import signal, sparse

[... 531 more lines not kept]
```

**Agent calls Bash**

```bash
cat hawkes.py
```

```
"""The paper's model: a multivariate Hawkes process, for the claims on its simulations.

The paper's code, mhpSim.m (Figshare 24530434 version 1; version 2 holds the same file and adds
getLocCon.m), draws each event from the intensities of all N units, which is too slow for N = 10^4
here. The process is linear, so it is also a Poisson cluster process (Hawkes and Oakes 1974):
spontaneous spikes at a constant rate, each spike of unit j giving a Poisson number of spikes with mean
C_ij in every unit i, at delays drawn from the kernel exp(-t). `simulate` draws that, which has the
same distribution. `simulate_direct` is a port of mhpSim.m, used in the notebook to check it on a
small network.

Parameters: N = 10^4, connection probability 0.1, kernel exp(-t), mu = 6, C scaled to a largest eigenvalue L
(Results, Theory of critical dynamics confirms experimental results). mu has two readings [I]:
(a) 6 shared by all units, as mhpSim.m divides its rate argument by N; (b) 6 for each unit.
"""

import numpy as np
from numba import njit
from scipy import sparse

import crit
[... 236 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "MATERIALS AND METHODS" paper/*.txt; awk '/MATERIALS AND METHODS/{f=1} /REFERENCES|Acknowledg/{f=0} f' paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/rec.txt | head -c 28500
```

```
ed exponents, recordings by bins."""
    tau, tau_t, k = (table(q, signal, grid, fit, pct) for q in ("tau", "tau_t", slope))
    p, pt = crit.predicted(tau, tau_t, k)
    return tau, tau_t, p, pt, k
for fit in crit.FITS:
    for slope, text in (("one", "(a) single avalanches"), ("avg", "(b) mean size per duration")):
        tau, tau_t, p, pt, k = (x[50] for x in scaling("full", fit=fit, slope=slope))
        e, et = abs(p.mean() - tau.mean()) / tau.mean(), abs(pt.mean() - tau_t.mean()) / tau_t.mean()
        print(f"{fit:8s}{text:27s} tau {tau.mean():.2f} predicted {p.mean():.2f} ({e:.0%}); tau_t {tau_t.mean():.2f} predicted {pt.mean():.2f} ({et:.0%}); within 15%: {int(e <= .15) + int(et <= .15)} of 2")
tau, tau_t, p, pt, k = (x[50] for x in scaling("full"))
print("\nper recording (main fit, slope a):")
print(pd.DataFrame(dict(tau=tau, tau_pred=p, tau_t=tau_t, tau_t_pred=pt, slope=k, ratio=(tau_t - 1) / (tau - 1))).round(2).to_string())
--- OUT stream []
main    (a) single avalanches       tau 1.42 predicted 1.67 (17%); tau_t 1.85 predicted 1.54 (16%); within 15%: 0 of 2
main    (b) mean size per duration  tau 1.42 predicted 1.70 (19%); tau_t 1.85 predicted 1.51 (18%); within 15%: 0 of 2
cont    (a) single avalanches       tau 1.42 predicted 1.60 (13%); tau_t 1.77 predicted 1.54 (13%); within 15%: 2 of 2
cont    (b) mean size per duration  tau 1.42 predicted 1.63 (15%); tau_t 1.77 predicted 1.51 (14%); within 15%: 2 of 2
auto    (a) single avalanches       tau 1.46 predicted 1.67 (14%); tau_t 1.85 predicted 1.59 (14%); within 15%: 2 of 2
auto    (b) mean size per duration  tau 1.46 predicted 1.70 (16%); tau_t 1.85 predicted 1.56 (16%); within 15%: 0 of 2
ref38   (a) single avalanches       tau 1.42 predicted 1.45 (2%); tau_t 1.58 predicted 1.54 (2%); within 15%: 2 of 2
[... 393 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56501 $TMPDIR/rec.txt | head -c 28500
```

```
, 1, 5, 1, 3, 4]
absolute loadings, 2% rounded up: mean 0.740; per recording [0.85 0.88 0.61 0.61 0.84 0.93 0.44 0.89 0.93 0.85 0.31]; units dropped [8, 8, 17, 5, 16, 3, 2, 8, 2, 4, 5]
absolute loadings, 2% rounded to nearest: mean 0.782; per recording [0.85 0.88 0.61 0.61 0.88 0.93 0.83 0.89 0.93 0.89 0.31]; units dropped [8, 8, 17, 5, 13, 3, 1, 8, 2, 3, 5]
signed loadings, 2% rounded down: mean 0.834; per recording [0.92 0.94 0.61 0.75 0.87 0.96 0.83 0.92 0.95 0.86 0.57]; units dropped [5, 6, 17, 3, 14, 2, 1, 6, 1, 4, 4]
signed loadings, 2% rounded up: mean 0.726; per recording [0.88 0.88 0.56 0.55 0.83 0.93 0.44 0.9  0.93 0.78 0.31]; units dropped [7, 9, 21, 6, 19, 3, 2, 9, 2, 6, 5]
signed loadings, 2% rounded to nearest: mean 0.773; per recording [0.88 0.88 0.56 0.55 0.87 0.93 0.83 0.9  0.93 0.86 0.31]; units dropped [7, 9, 21, 6, 14, 3, 1, 9, 2, 4, 5]


##### [49] markdown ec=None
## fig2a-variance-first-five-pcs
> The variance explained by the first five PCs is relatively small for small time bins and rises above about 10 ms.

##### [50] code ec=27
pm = P[P.grid == "ms"]
var5 = pm.pivot(index="rec", columns="at", values="var5")
m = 100 * var5.mean()
print("variance explained by PCs 1 to 5, mean over recordings (%):"); print(m.round(1).to_string())
up = (m[500] - m[10]) / np.log10(50); low = (m[10] - m[3]) / np.log10(10 / 3)
print(f"rise per decade of the bin: 10 to 500 ms {up:.1f} points, 3 to 10 ms {low:.1f}; higher at 500 than at 10 ms in {(var5[500] > var5[10]).sum()} of {R} recordings")
--- OUT stream []
[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +85001 $TMPDIR/rec.txt
```

**Agent calls Bash**

```bash
head -c 28000 $TMPDIR/mod.txt
```

```
"variant, sizes of the full sum as whole numbers (discrete likelihood): exponential better in {int(q.exp_better.sum())}")
print(A[A.m == 1].assign(d=lambda x: x.pl - x.exp).pivot(index=["signal", "q"], columns="rec", values="d").round(0).to_string())
--- OUT stream []
one <ISI>, recordings of 11 better fit by the exponential (18 of 19 with tolerance 1.8 is 85% or more, so 10 of 11)
full   duration continuous  (c) both 0, (d) size 0, (e) duration 0
full   duration discrete    (c) both 0, (d) size 0, (e) duration 11
PC1-dc duration continuous  (c) both 2, (d) size 11, (e) duration 2
PC1-dc duration discrete    (c) both 11, (d) size 11, (e) duration 11
variant, sizes of the full sum as whole numbers (discrete likelihood): exponential better in 11
rec                               0         1         2        3         4         5        6         7         8         9        10
signal q                                                                                                                             
PC1-dc duration continuous  -52386.0  -36687.0  -87208.0    688.0  -58880.0  -51036.0   4328.0  -64964.0  -45504.0  -66496.0  -9604.0
       duration discrete     15236.0   12162.0   69849.0  12914.0   25624.0   12238.0  10716.0   21417.0   11070.0    9303.0   1450.0
       size                 282982.0  154378.0  761860.0  40572.0  330003.0  150769.0   4305.0  364826.0  192537.0  317874.0  44738.0
full   duration continuous  -49770.0  -31917.0  -69378.0 -26434.0  -49989.0  -49344.0 -24527.0  -63730.0  -43946.0  -65531.0  -8272.0
       duration discrete     17094.0   15661.0   80059.0  23370.0   32607.0   13411.0   3002.0   22214.0   12319.0   10089.0   2470.0
       size                 -37534.0  -21058.0   -4502.0  -6779.0  -25554.0  -38978.0 -23044.0  -51068.0  -40990.0  -68031.0  -8269.0
       size discrete         22525.0   21780.0  128372.0  37494.0   48393.0   17211.0   1876.0   26695.0    9996.0    1162.0   1583.0


[... 332 more lines not kept]
```

```
##### [0] markdown ec=None
# Low-dimensional criticality in motor cortex (Fontenele et al. 2024): the model

**Paper.** Fontenele AJ, Sooter JS, Norman VK, Gautam SH, Shew WL (2024). Low-dimensional criticality embedded in
high-dimensional awake brain dynamics. *Science Advances* 10, eadj9303. [doi:10.1126/sciadv.adj9303](https://doi.org/10.1126/sciadv.adj9303).
The claims file was written from the version of record (PMC11051676) and its supplement.

**Dataset.** [Figshare 25451788](https://doi.org/10.6084/m9.figshare.25451788.v1), version 1, the version the task pins, the only one
published, and the item the paper cites. It holds spike times and wheel speed of 11 recordings, `SPK_Rec_0` to `SPK_Rec_10`.
The paper analysed 19. The analysis code the paper says is there is not.

**The model.** The paper simulates a multivariate Hawkes process; no simulated data are deposited. The model is written here from the paper
and its code, `mhpSim.m` and `getLocCon.m` (Figshare 24530434, versions 1 and 2). The recordings are used for the number of avalanches
to match and for the comparisons. The MD5 of each data file is printed in the data check.

**The power-law fit.** The Methods do not bound the exponent. The rule they give, applied without bounds, passes exponential data
over 4 decades, so this attempt assumes the bounds of a later routine by the same authors, `plfit2023.m` (exponents 0.9 to 3.5, more than 20
events). Every fit is also made with the bounds of ref. 38, on which the paper says it built, and most with none. In the outputs: `main`
is the assumed fit (sizes continuous, durations discrete); `cont` has both continuous; `auto` treats whole-number sizes as discrete;
`ref38`, `wide` (0.9 to 5) and `literal` (no bounds) change the bounds.
[... 357 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/mod.txt
```

```
under 2 of 5 seeds, 11 of 11 recordings; duration difference 1.11 from 0.99, 1.12 from 0.9, closer to 0.99 under 5 of 5 seeds, 11 of 11 recordings
mu b main    PC1-dca size difference 1.62 from 0.99, 1.62 from 0.9, closer to 0.99 under 2 of 5 seeds, 11 of 11 recordings; duration difference 1.18 from 0.99, 1.19 from 0.9, closer to 0.99 under 5 of 5 seeds, 11 of 11 recordings

--- OUT stream []
mu b cont    full    size difference 1.53 from 0.99, 1.53 from 0.9, closer to 0.99 under 2 of 5 seeds, 11 of 11 recordings; duration difference 0.95 from 0.99, 0.94 from 0.9, closer to 0.99 under 3 of 5 seeds, 1 of 11 recordings
mu b cont    PC1-dca size difference 1.62 from 0.99, 1.62 from 0.9, closer to 0.99 under 2 of 5 seeds, 11 of 11 recordings; duration difference 0.97 from 0.99, 0.96 from 0.9, closer to 0.99 under 3 of 5 seeds, 3 of 11 recordings

--- OUT stream []
mu b ref38   full    size difference 1.40 from 0.99, 1.45 from 0.9, closer to 0.99 under 2 of 5 seeds, 11 of 11 recordings; duration difference 0.92 from 0.99, 0.95 from 0.9, closer to 0.99 under 2 of 5 seeds, 11 of 11 recordings
mu b ref38   PC1-dca size difference 1.68 from 0.99, 1.74 from 0.9, closer to 0.99 under 2 of 5 seeds, 11 of 11 recordings; duration difference 0.98 from 0.99, 1.01 from 0.9, closer to 0.99 under 2 of 5 seeds, 11 of 11 recordings

--- OUT stream []
mu b literal full    size difference 1.26 from 0.99, 1.13 from 0.9, closer to 0.99 under 1 of 5 seeds, 0 of 11 recordings; duration difference 0.93 from 0.99, 0.93 from 0.9, closer to 0.99 under 0 of 5 seeds, 2 of 11 recordings
mu b literal PC1-dca size difference 2.22 from 0.99, 2.09 from 0.9, closer to 0.99 under 1 of 5 seeds, 0 of 11 recordings; duration difference 1.00 from 0.99, 1.00 from 0.9, closer to 0.99 under 0 of 5 seeds, 3 of 11 recordings

--- OUT display_data ['image/png', 'text/plain']
<Figure size 900x360 with 2 Axes>
--- OUT stream []
plotted ranges: 0 to 5.28  [29 s]

[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for v in 1 ; do curl -s https://api.figshare.com/v2/articles/25451788/versions/$v | python3 -c "
import json,sys; d=json.load(sys.stdin); print(d['title'],d['version'],d.get('is_metadata_record')); print(d['description'][:1500]); print(d.get('related_materials'),d.get('references'))
for f in d['files']: print(f['name'],f['size'],f['computed_md5'])"; done
curl -s https://api.figshare.com/v2/articles/25451788/versions; echo
curl -s https://api.figshare.com/v2/articles/24530434 | python3 -c "
import json,sys; d=json.load(sys.stdin); print(d['title'],d['version'])
for f in d['files']: print(f['name'],f['size'],f['download_url'])"
echo; curl -s "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC11051676.1/" | tr '>' '>\n' | grep -i "11051676" | head -40
curl -sL https://raw.githubusercontent.com/jorge89/hidden-criticality-2026/007fafe/plfit2023.m | head -150
curl -s "https://api.github.com/repos/jorge89/hidden-criticality-2026/git/trees/007fafe?recursive=1" | grep path
```

**Agent calls Bash**

```bash
cat paper/*.txt | sed -n '14,113p' | cut -c1-9000 | head -c 29000
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/ext && cd $TMPDIR/ext; for i in 1 2 3 4; do curl -sL -o pl.m https://raw.githubusercontent.com/jorge89/hidden-criticality-2026/007fafe/plfit2023.m; grep -q Varnish pl.m || break; sleep 5; done; cat pl.m; curl -sL https://ndownloader.figshare.com/files/43089007; echo ------; curl -sL https://ndownloader.figshare.com/files/43109035; curl -sO https://pmc-oa-opendata.s3.amazonaws.com/PMC11051676.1/sciadv.adj9303_sm.pdf; md5sum *.pdf; which pdftotext pdftoppm; pdftotext -layout sciadv.adj9303_sm.pdf s.txt && cat s.txt
```

**Agent calls Bash**

```bash
python3 -c "import numba,numpy,scipy,fsspec,pandas;print('ok')"; python3 -c "import fitz" ; python3 -c "import pypdf"
```

Result: the fetched text is not kept.

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numba,numpy,scipy,fsspec,pandas;print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numba'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -m venv v && v/bin/pip -q install numba numpy scipy pandas fsspec pymupdf 2>&1 | tail -3
cat > sup.py <<'E'
import fitz,sys
d=fitz.open(sys.argv[1])
for i,p in enumerate(d):
    print('=== page',i+1,'images',len(p.get_images())); print(p.get_text())
    if 'Table S1' in p.get_text() or i>=len(d)-4: p.get_pixmap(dpi=130).save(f"{sys.argv[2]}/p{i+1}.png"); print('saved')
E
v/bin/python -I sup.py ext/sciadv.adj9303_sm.pdf $TMPDIR; ls *.png; echo $TMPDIR
```

```
<persisted-output>
Output too large (34.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/70fda8ac-2a60-451b-99bb-5ace561b3e7e/tool-results/bhzcoaho8.txt

Preview (first 2KB):
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
/tmp/claude-1001/v/lib/python3.13/site-packages/fitz/__init__.py:17: FutureWarning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
  warnings.warn(
=== page 1 images 0
Supplementary Materials for
Low-dimensional criticality embedded in high-dimensional awake 
brain dynamics
Antonio J. Fontenele et al.
Corresponding author: Woodrow L. Shew, [removed: an e-mail address]
Sci. Adv. 17, eadj9303 (2024)
DOI: 10.1126/sciadv.adj9303
This PDF file includes:
Supplementary Text
Figs. S1 to S7
Table S1
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1,400p' /home/runner/.claude/projects/-home-runner-work--temp-work/70fda8ac-2a60-451b-99bb-5ace561b3e7e/tool-results/bhzcoaho8.txt | sed -n '45,330p' | head -c 27000; ls $TMPDIR/*.png
```

```
which was a better fit log-normal or power-law.  With insufficient temporal coarse-graining 
(ΔT=〈𝐼𝐼𝐼𝐼𝐼𝐼〉), not surprisingly, the log-normal distribution was always a better fit than a power-law. 
With coarse-graining (ΔT=30〈𝐼𝐼𝐼𝐼𝐼𝐼〉), the avalanche distributions were better fit by log-normal 
distributions than power-laws.  However, we emphasize that we must be careful with our 
interpretations of these comparisons to log-normal.  A better fit for a log-normal distribution does 
not contradict our claim about the system being close to criticality.  To show this directly, we 
applied the same comparison of log-normal versus power-law fits to our model when it is 
operating quite close to criticality (Λ = 0.99).  We found that, very similar to the experimental 
data, the model size distributions were better fit by log-normal and duration distributions were 
better fit by power-law.  Thus, our model supports our claim that the experiments are operating 
very close to criticality. 
More generally, if a system is not operating precisely at criticality, then a power-law is not 
expected to be the better fit than a log-normal.  Even slight deviation from criticality is expected 
to result in an avalanche distribution that deviates from power law.  In practice, such deviations 
from power-law manifest with distributions with less-heavy tails, i.e. more like log-normal.  The 
amount of deviation from criticality will be closely linked with the amount of deviation from a 
power law.  For these reasons we report power-law range in the main results.  Power-law range is 
expected to decrease as a system deviates from criticality.  
Dimensionality of critical dynamics depends on connectivity of units 
In the main text Discussion, we mentioned that some previous studies have hypothesized that 
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t1.py <<'E'
import sys,os
sys.path.insert(0,sys.argv[1])
os.environ['NUMBA_CACHE_DIR']=os.environ['TMPDIR']+'/nc'
import numpy as np, crit
from scipy import stats
rng=np.random.default_rng(0)
# avalanches
print(crit.avalanches(np.array([5,1,3,4,1,2,1,9.]),theta=1.))
# brute-force fit vs plain ML
x=(1-rng.random(3000)*(1-300**-0.7))**(-1/0.7)
f=crit.fit_power_law(x);print('cont tau1.7 2.48dec',f)
# lognormal / exp false-positive ranges, several n
for n in (300,1000,3000,20000):
    r=[];q=[];g=[]
    for s in range(10):
        e=np.random.default_rng(s).exponential(100,n); r.append(crit.fit_power_law(e)['range']);q.append(crit.fit_power_law(e,bounds='ref38')['range']);g.append(crit.fit_power_law(e,grid=10)['range'])
    print('exp n',n,'authors',np.round([np.mean(r),max(r)],2),'ref38',np.round([np.mean(q),max(q)],2),'grid10',np.round([np.mean(g),max(g)],2))
# OU-like noise: range of uncorrelated Gaussian sum
for n in (50000,):
    X=rng.normal(size=n); S,T=crit.avalanches(X); print('white gaussian 8%:',len(S),crit.fit_power_law(S)['range'],crit.fit_power_law(T,True)['range'])
# PCA / counts
N=30;T=200.;ev=[];un=[]
for u in range(N):
    k=rng.poisson(3*T*(1+u%3));ev.append(rng.random(k)*T);un.append(np.full(k,u))
ts=np.concatenate(ev);un=np.concatenate(un);o=np.argsort(ts)
rec=dict(rec=0,ids=np.arange(N),unit=un[o].astype(np.int32),ts=ts[o],T=T)
c=crit.Counts(rec,.05);Z=c.Z.toarray();lam,V=np.linalg.eigh(np.cov(Z.T));V=V[:,::-1]
print('psum err',abs((Z@V[:,2:7]@V[:,2:7].T).sum(1)-c.psum(3,7)).max(),'var',abs(lam[::-1]-c.pca()[0]).max())
print(crit.critical_dimension([3,2,1.4,1.6,1.2]),crit.critical_dimension([1.2,1]))
# highpass gain
t=np.arange(20000)*.05
for fr in (.02,.1,.5,5): print('hp gain',fr,round(crit.highpass(np.sin(2*np.pi*fr*t))[5000:15000].std()*2**.5,3))
# AIC
for nm,y in (('exp',1+rng.exponential(50,2000)),('pl',(1-rng.random(2000))**-1.0),('ln',np.exp(rng.normal(3,1,2000)))):
    a=crit.aic_table(y,False);print(nm,{k:round(float(v),0) for k,v in a.items()})
g=rng.geometric(.3,5000);print('geom disc',{k:round(float(v),0) for k,v in crit.aic_table(g,True).items()},'cont',{k:round(float(v),0) for k,v in crit.aic_table(g,False).items()})
E
time $TMPDIR/v/bin/python -I $TMPDIR/t1.py $PWD
```

```
(array([5., 1.]), array([2., 1.]))
cont tau1.7 2.48dec {'range': 2.4625618635923447, 'tau': 1.7046987883468756, 'xm': 1.0002664830986812, 'xM': 290.1867511725856, 'n': 3000, 'F': 1.0}
exp n 300 authors [0.99 1.15] ref38 [1.11 1.5 ] grid10 [0.92 1.1 ]
exp n 1000 authors [0.97 1.1 ] ref38 [1.09 1.2 ] grid10 [0.84 0.91]
exp n 3000 authors [0.96 1.07] ref38 [1.1  1.23] grid10 [0.87 1.  ]
exp n 20000 authors [0.97 1.03] ref38 [1.13 1.18] grid10 [0.88 0.9 ]
white gaussian 8%: 3675 0.9744798845796678 0.7958800173440752
psum err 1.2426948359234302e-11 var 7.821521208484228e-14
(2, 4) (nan, nan)
hp gain 0.02 0.002
hp gain 0.1 0.5
hp gain 0.5 0.998
hp gain 5 1.0
exp {'n': 2000.0, 'pl': 22449.0, 'exp': 19575.0, 'ln1': 19813.0, 'ln2': 19815.0}
pl {'n': 2000.0, 'pl': 8018.0, 'exp': 13019.0, 'ln1': 8018.0, 'ln2': 8020.0}
ln {'n': 2000.0, 'pl': 20518.0, 'exp': 17717.0, 'ln1': 17530.0, 'ln2': 17532.0}
geom disc {'n': 5000.0, 'pl': 22539.0, 'exp': 20121.0, 'ln1': 20222.0, 'ln2': 20224.0} cont {'n': 5000.0, 'pl': 18007.0, 'exp': 18182.0, 'ln1': 17776.0, 'ln2': 17778.0}

real	0m3.860s
user	0m4.428s
[... 1 more lines not kept]
```

**Agent**

The helpers pass the synthetic checks so far. Table S1 can be extracted as an image, so I'm checking whether it is legible. I'm also checking the exponent bounds the notebook attributes to ref. 38.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > im.py <<'E'
import pymupdf,sys
d=pymupdf.open(sys.argv[1])
for p in (4,8,11): d[p-1].get_pixmap(dpi=170).save(f"{sys.argv[2]}/q{p}.png")
E
v/bin/python -I im.py ext/sciadv.adj9303_sm.pdf $TMPDIR
curl -s https://api.figshare.com/v2/articles/21954389/versions/1 | python3 -c "
import json,sys; d=json.load(sys.stdin); print(d['title'])
for f in d['files']: print(f['name'],f['size'],f['download_url'])" | tee ref.txt
u=$(grep -i PLfitPLrange ref.txt | awk '{print $NF}'); [ -n "$u" ] && curl -sL "$u" | head -120
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'E'
import sys,os
sys.path.insert(0,sys.argv[1]); os.environ['NUMBA_CACHE_DIR']=os.environ['TMPDIR']+'/nc'
import numpy as np, crit, hawkes
# lattice checks + eigen
for s in (3,9):
    n=hawkes.lattice_network(s,12); C=np.zeros((144,144))
    for j in range(144): C[n[1][n[0][j]:n[0][j+1]],j]=1
    print(s,hawkes.largest_eigenvalue(n),np.abs(np.linalg.eigvals(C)).max())
# mhpSim reading a rate, small net
rng=np.random.default_rng(0); net=hawkes.random_network(rng,300,.1)
t,u=hawkes.simulate(rng,net,.9,5000,mu_total=6.); print('rate',len(t)/5000,'expected ~60')
t,u=hawkes.simulate(rng,net,.9,100,mu_unit=6.); h=np.histogram(t,10,(0,100))[0]/10; print('mu_unit rate per 10',h.round(0),'expected ~',300*60)
# sample noise of the desync-skew median from printed values
d=np.array([.2,.09,.38,.34,.78,-1.14,1.7,-.77,-.88,-1.67,2.58]); print('median skew',np.median(d),'median |skew|',np.median(abs(d)),'n |.|>=.5',(abs(d)>=.5).sum())
E
$TMPDIR/v/bin/python -I $TMPDIR/t2.py $PWD
```

```
3 7.654679319797531 7.6546793210106605
9 58.33160322235075 58.33160322242272
rate 61.8218 expected ~60
mu_unit rate per 10 [18138. 18120. 18386. 18243. 18233. 18190. 17631. 18034. 18404. 18116.] expected ~ 18000
median skew 0.2 median |skew| 0.78 n |.|>=.5 7
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/q11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/q8.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/q.py <<'E'
import yaml,re,sys
t=re.sub(r'\W+','',open(sys.argv[2]).read()); c=yaml.safe_load(open(sys.argv[1]))['claims']
print(len(c))
for x in c:
    for q in (x.get('quote') or '').split('...'):
        if re.sub(r'\W+','',q) not in t: print('MISSING',x['id'],q)
E
$TMPDIR/v/bin/pip -q install pyyaml 2>/dev/null; $TMPDIR/v/bin/python -I $TMPDIR/q.py fontenele-2024.yaml paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

## A. Outcomes

Counted from the table below against the 44 ids in the claims file: 29 reproduced, 9 partially reproduced, 6 not reproduced, 0 blocked. "Main" is the notebook's assumed fit. Cell numbers are 0-based; R is the recordings notebook and M the model notebook.

| Claim | My outcome | Reason |
|---|---|---|
| recordings-and-units | not_reproduced | 11 recordings, not 19; largest has 189 units, not 247; mean 113.7 units (133.2 to 162.8 needed). Only the duration matches (40.9 min). Mice and the single/multi split are untestable (R16). |
| mean-firing-rate | not_reproduced | 1.79 and 1.74 Hz, against 2.7 to 3.3 (R18). |
| fig1c-pcs-for-95-percent | not_reproduced | 51.0%, against 40.5 to 49.5. Without rec 10 it is 49.6%, still just outside (R20). |
| fig1ef-power-law-avalanches | reproduced | Size range is at least 1.5 decades in 11 of 11, duration in 10 of 11, and similar under every bound (R22). |
| fig1g-crackling-noise | partially_reproduced | Main misses both exponents (16 to 19% off). Both pass with a continuous duration likelihood, which [D] allows, with ref. 38 bounds, and with discrete sizes under slope (a). The result turns on an open reading (R24). |
| fig1ei-five-pcs-keep-criticality | partially_reproduced | Ranges hold in 11 of 11. The law holds in 6 of 11 under main with slope (a), but in only 3, 2 and 2 under the other named readings (R26). |
| fig1ef-rest-not-power-law | not_reproduced | Main: size below 1.5 in only 4 of 11, both below in 4. It would be reproduced with ref. 38 bounds (7 of 11) or a 10-per-decade cut-off grid (6 of 11) (R28). |
| fig1j-first-pcs-carry-power-law | reproduced | PCs 1 to d stay at 1.5 or more in 11 of 11; PCs d+1 to N fall below by d = 13 in 10 of 11. Fails with no bounds (R30). |
| fig1k-critical-dimension | not_reproduced | Reading (a): largest dc 17 (11.7 to 14.3 needed), above 3 in 7 of 11. Reading (b) is undefined everywhere. Ref. 38 bounds give 4 of 11 above 3, which would be partial (R32). |
| figs1-subspace-stable | partially_reproduced | The best combination has 9 of 11 above 0.9 (500 ms, whole-recording dc); 10 are needed (R34). |
| figs1-stability-needs-coarse-graining | reproduced | Median 0.65 at 5 ms, against 0.91 and 0.97. Below 0.9 in 10 of 11, or 10 of 10 with dc found at 5 ms (R36). |
| cv-spike-count-range | not_reproduced | All three readings leave 0.315 to 0.605; recording means run 0.297 to 1.019 (R38). |
| cv-isi-range | reproduced | For the merged train, recording means are 1.02 to 1.25 and time means 1.07 to 1.27, both inside (R40). |
| figs2-unrelated-to-running | reproduced | No p below 0.0125 under main (smallest 0.33). With n = 11 the intervals are very wide, so this is weak support (R42). |
| figs3-discard-20-percent | reproduced | 10 of 11 above 0.9 with the claim's seed. Fragile: one of five seeds gives 9, and so does ref. 38's dc (R45, R92). |
| figs3-discard-half | reproduced | Marginal. The five seeds give 0.798, 0.806, 0.803, 0.800 and 0.802, mean 0.802. The claim's own seed is below 0.8 (R46). |
| figs3-discard-top-loadings | partially_reproduced | 0.840 and 0.834 rounding 2% down, 0.740 and 0.726 rounding up. The two allowed readings disagree (R48). |
| fig2a-variance-first-five-pcs | reproduced | 24.1% at 10 ms, 51.8% at 500 ms; the rise per decade is 16.3 against 1.0 points (R50). |
| fig2b-engaged-neurons | reproduced | Original counts: 5.0%, 18.6% and 40.5% at 3, 50 and 500 ms. Fails for rebuilt counts (R52). |
| fig2c-correlation-with-population-sum | reproduced | 0.520, 0.758 and 0.907 at 1, 10 and 50 ms (R54). |
| fig2d-range-needs-coarse-graining | reproduced | Highest means below 10 ms are 1.96 and 1.84; above, 3.32 and 3.46. The 1.96 is close to the limit (R56). |
| fig2d-remaining-pcs-never-two-decades | reproduced | Highest mean 1.73. Single recordings exceed 2 in 7 of 143 cases (R58). |
| fig2f-threshold-dependence | reproduced | (i) and (ii) both hold under main, cont and ref38 (R60). |
| figs4-zero-threshold-misses-power-law | reproduced | Zero is below 8% at every bin from 50 ms, for sizes and durations (R62). |
| fig2g-size-exponent | partially_reproduced | The value holds (1.52 and 1.47). The course fails: 0.30 change from 1 to 10 ms, against a 0.48 spread above 10 ms (R64). |
| fig2gj-scaling-law-above-10-ms | partially_reproduced | Main agreement above 10 ms is good (5 to 9%). Disagreement below 10 ms depends on the reading: only 8% and 11% for fixed dc, slope (a) (R66). |
| figs5-exponential-without-coarse-graining | reproduced | 11 of 11 with discrete likelihoods on the full sum, and for sizes in the critical subspace (R70). |
| figs5-power-law-with-coarse-graining | reproduced | Full sum: 11 (continuous durations) or 10 (discrete) of 11, with 10 needed. Critical subspace: 10 or 9 (R72). |
| figs5-lognormal | reproduced | With discrete durations, 11 of 11 for both at one ⟨ISI⟩ and 11 of 11 for sizes at 30. With continuous durations only 2 of 11 pass at one ⟨ISI⟩ (R74). |
| fig3gh-experiments-in-isi-units | reproduced | Size range 1.96 at one ⟨ISI⟩ and at least 2.13 from 15 up; durations also larger (R76). |
| fig3gh-isi-units-more-consistent | partially_reproduced | Smaller spread for both ranges under reading (b), larger for both under (a), the comparison of the paper's own axes (R78). |
| fig3c-model-critical-at-one | reproduced | Holds for all units with the claim's seed and 3 of 4 others. With 200 units the lag is flat from 0.85 to 0.90 (M9). |
| fig3dg-model-power-law-near-criticality | reproduced | mu (a): 5 of 5 seeds under main and ref38. mu (b) fails (M11). |
| fig3f-model-exponents-match | reproduced | mu (a), main: all three exponents inside, ratio off by 2 to 8% (slope a) or 1 to 9% (slope b) (M13). |
| fig3gh-experiments-match-near-critical-model | reproduced | mu (a): size difference 0.37 against 1.45, duration 0.20 against 1.12, in 5 of 5 seeds (M15). |
| fig3i-model-one-dimensional | reproduced | mu (a): 3.19 falls to 1.13 at 15 ⟨ISI⟩ and 3.53 to 1.15 at 30, in 5 of 5 seeds (M17). |
| figs6-model-subsampling | partially_reproduced | Spread 0.82 at 0.99, against 1.30 and 0.60, so it is not smallest. The 200-unit part holds in 5 of 5 seeds (M19). |
| figs7-local-connectivity-higher-dimension | reproduced | mu (a), main: dc falls from 18 to 34 at side 3 to 1 to 5 at side 9, in all 20 runs (M21). |
| fig4cd-variance | reproduced | 11 of 11, median ratio 30 (R82). |
| fig4d-skewness | reproduced | Medians 1.47 and 0.20. See problem 7 (R84). |
| fig4e-autocorrelation | reproduced | 0.25 s against 0.05 s; longer in 8 of 11, tied in 3 (R86). |
| fig4f-pairwise-correlations | reproduced | 11 of 11, medians 0.348 and 0.054. For absolute correlations, 8 of 11, with ties where dc = 1 (R88). |
| fig4g-wheel-speed | reproduced | The criterion is met, but trivially with the paper's filter (+0.003 and +0.001). Only the unfiltered result has substance (+0.096 and +0.037, 9 of 11) (R90). |
| tables1-previous-studies | partially_reproduced | Marked blocked, but testable. The 12 rows not shaded all have bins of 16 ms or more, but there are 12, not 10. Reading (a) gives 10 rows and includes a 3 ms bin. |

**Archive check.** Figshare 25451788 has only version 1, with 23 files: a README, 11 SPK files and 11 WS files. It holds no analysis code. The names and MD5s match those printed in R3.

**Blocked claim.** Table S1 is a clear image on page 11 of sciadv.adj9303_sm.pdf in the PMC open-access bucket (md5 matches the claims header). "Exists only as a picture" is not a reason to block it, because all 23 rows are legible.

## B. Problems

1. **[affects a conclusion] Exponent bounds (`crit.BOUNDS`, R11, R24, R28, R32).**
   - The main fit uses 0.9 to 3.5, from a routine in a 2026 repository of the authors. I confirmed those bounds in `plfit2023.m`.
   - The Methods say the fit builds on ref. 38 and that the main change was the goodness-of-fit rule. That makes ref. 38's bounds (0.7 to 2.0, confirmed in `PLfitPLrange.m`) at least as well supported.
   - Both are run, but the choice changes fig1g, fig1ef-rest and fig1k, and also figs3-discard-20-percent through dc. The conclusions should say so.

2. **[affects a conclusion] The "authors" fit is not the full `plfit2023.m` (`crit.FITS`, R14, R28).**
   - That routine uses 10 cut-offs per decade and a discrete likelihood for whole-number data, which includes full-sum sizes. Main uses 40 per decade and continuous sizes.
   - `auto` and `grid10` each change one of these, but they are never combined.
   - The finer grid follows the Methods ("all the possible pairs"). Even so, fig1ef-rest moves from 4 to 6 of 11 with `grid10`, and two size ranges sit at 1.52.

3. **[affects a conclusion] Exponents at the bounds are averaged as estimates (R64, R66).**
   - At 1 ms, several recordings have tau at or near 0.9 or 3.5, and the full sum averages exactly 3.50.
   - The course of tau in fig2g and the gaps below 10 ms in fig2gj therefore partly measure the bounds. The fig2g course changes from false to true with the `wide` bounds.

4. **[affects a conclusion] tables1-previous-studies is wrongly blocked (cell 0 of both notebooks).** See section A.

5. **[affects a conclusion] The deposit is not the paper's sample (R3, R8).**
   - Eight recordings are missing, including the 208-unit example.
   - No unit fires above 10.0007 Hz or has fewer than 100 spikes, which suggests a rate and count filter the paper does not describe.
   - This could explain the low rate and unit counts, and may affect the PC share and CV. The three failed descriptive claims are therefore not clean evidence against the paper. The notebook prints these numbers without drawing the inference.

6. **[affects a conclusion] Wheel and spike alignment is not established (R5).**
   - In all 11 recordings the wheel trace ends 18.8 to 18.9 s before the last spike. Such a constant gap could mean an offset start.
   - The check covers lags within 3 s and beyond 30 s, so it skips 19 s. Two recordings are "not established", and in some others the peak is at or near the edge of the 3 s window.
   - Peaks near zero in recs 0, 5, 6 and 10 argue for alignment, but fig4g depends on it.

7. **[does not affect a conclusion] Median skewness hides large values (R84, claims file).** The desynchronized median of 0.20 averages out opposite signs. By my calculation from the printed values, the median absolute skewness is 0.78, and 7 of 11 are at 0.5 or more. "Close to Gaussian" is not supported for most recordings, though the criterion as written passes.

8. **[does not affect a conclusion] The fig4g criterion accepts a null result (R90, claims file).** Medians of +0.003 and +0.001 satisfy it. The conclusion should rest on the unfiltered variant and say that the paper's filter removes the effect.

9. **[does not affect a conclusion] Continuous likelihood on whole-number data at one ⟨ISI⟩ (`aic_table`, R68 to R74).** The continuous duration results favour the power law by about 50,000 AIC units, which I read as an artefact of ties at the minimum. The discrete values (about 10,000 to 80,000) are closer in sign and size to Fig. S5, so I used them.

10. **[does not affect a conclusion] Dropping rec 10 is incomplete (R78).** The "without rec 10" lines still use a mean ⟨ISI⟩ of 7.49 ms, which includes rec 10 (29.8 ms).

11. **[does not affect a conclusion] Unstated choice (R48).** Signed loadings are oriented so that each PC sums to a positive value. This is the author's own rule and is not declared.

12. **[does not affect a conclusion] mu (b) is not a live alternative (M11 to M21).** `mhpSim.m` sets `muMax = muMaxN/N`, which supports reading (a). Failures under (b) should not count against the model claims.

13. **[does not affect a conclusion] Claims file.**
    - All main-text quotes match the paper, and I found no misreading.
    - The premise in recordings-and-units that "the same recordings are counted" is false for this deposit.

**Checks that passed.** On synthetic input I checked avalanche extraction, power-law recovery, PCA sums, the critical-dimension rule, the filter, AIC model selection, the lattice eigenvalues and the simulator's rates. All behaved as described. Exponential data gave about 1.0 decade under main and 1.1 under ref. 38 bounds. The halves analysis has no leakage.

## C. What I could not check

- **docs/protocol.md and docs/archives/** were not in the directory. I worked from your instructions and the claims file, including on how to treat seeds and split readings.
- **Wheel alignment.** Correlations at all lags from −30 to +30 s, plus the first wheel timestamp per recording, would settle problem 6.
- **Exponents at the bounds.** A count per bin of fits where tau equals a bound, and the fig2g and fig2gj means without them, would settle problem 3.
- **The authors' exact fit.** A run combining `auto` with the 10-per-decade grid on all recordings would settle problem 2.
- **Grid accuracy.** The all-pairs check covers one recording and 1,500 avalanches. The same check on PCs 6 to N for recs 0 and 3 (both 1.52) would show whether they stay above 1.5.
- **fig1ei margin.** Unrounded ratio and slope for rec 8, which prints as 1.70 against 1.54, would show how close the sixth recording is to the 10% limit.
- **Loading, checksums and data-derived numbers.** I did not download the data or re-run the notebooks, as instructed, so these rest on the printed outputs.

## End of run

29 turns, 3 minutes, $2.10 at API prices, result: success.
