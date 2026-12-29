# theis-2016 · verifier-2 · run 49172867862

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper; cat round-1-report.md
```

```
total 316
drwxr-xr-x 6 runner runner   4096 Dec 14 00:11 .
drwxr-xr-x 8 runner runner   4096 Dec 14 00:11 ..
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 13 22:30 .bash_profile
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 13 22:30 .bashrc
drwxr-xr-x 5 runner runner   4096 Dec 14 00:11 .claude
-rw-r--r-- 1 runner runner      0 Dec 14 00:11 .env
-rw-r--r-- 1 runner runner      0 Dec 14 00:11 .env.development
-rw-r--r-- 1 runner runner      0 Dec 14 00:11 .env.development.local
-rw-r--r-- 1 runner runner      0 Dec 14 00:11 .env.local
-rw-r--r-- 1 runner runner      0 Dec 14 00:11 .env.production
-rw-r--r-- 1 runner runner      0 Dec 14 00:11 .env.production.local
-rw-r--r-- 1 runner runner      0 Dec 14 00:11 .env.test
-rw-r--r-- 1 runner runner      0 Dec 14 00:11 .env.test.local
drwx------ 2 runner runner   4096 Dec 14 00:11 .git
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 13 22:30 .gitconfig
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 13 22:30 .github
-rw-r--r-- 1 runner runner      0 Dec 14 00:11 .gitmodules
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 13 22:30 .idea
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 13 22:30 .mcp.json
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; cat theis-2016-01.yaml
```

```
<persisted-output>
Output too large (34.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/eafb961c-19e7-4335-8553-683d26f71a84/tool-results/bm82y9j3h.txt

Preview (first 2KB):
# Theis et al. (2016) from CRCNS cai-3

Tests the findings of [Theis et al. (2016)](https://doi.org/10.1016/j.neuron.2016.04.014),
"Benchmarking Spike Rate Inference in Population Calcium Imaging", that can be tested on
[CRCNS cai-3](https://doi.org/10.6080/K05D8PS8). The data set holds the training subset of the
paper's benchmark: 60 recordings of 50 cells with simultaneous calcium traces and spikes at 100 Hz,
in the paper's five datasets.

| Claim | Outcome |
|---|---|
| Table 1 counts and rates | Not reproduced (the data set is a subset) |
| The STM has the best correlation / information gain on each dataset | Partially reproduced (3 of 4) / Reproduced, against four of six competitors |
| Median improvement over SI08 and PP13 in correlation | Not reproduced (larger than the paper's) |
| Improvement in relative information gain | Partially reproduced (SI08 matches, PP13 does not) |
| AUC about the same as SI08 and PP13 | Not reproduced (the STM's AUC is higher) |
| An SVM on the STM features beats SI08 on 3 of 4 datasets | Partially reproduced (4 of 4) |
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 3000 theis-2016.yaml; echo; grep -n "^  - id:\|^- id:\|^    id:" theis-2016.yaml | head -40
```

```
# Claims for Theis, Berens, Froudarakis, Reimer, Roman Roson, Baden, Euler, Tolias & Bethge (2016),
# Neuron 90(3), 471-482, "Benchmarking Spike Rate Inference in Population Calcium Imaging",
# doi:10.1016/j.neuron.2016.04.014, on CRCNS data set cai-3 (doi:10.6080/K05D8PS8).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-13,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the accepted author manuscript in PubMed Central (PMC4888799, JATS XML flattened to
# text under paper/), with Summary, Introduction, Results, Discussion, Methods, the legends of
# Figures 1 to 8 and Tables 1 and 2; and the publisher's Supplemental Information (mmc1.pdf, read
# from its text): the legends of Figures S1 to S6 and the Supplementary Experimental Procedures.
# The PDF of the main paper was not supplied, so the bar heights and the significance markers of
# Figures 2 to 8 could not be read; no claim rests on a value read from a figure. The supplement
# PDF could not be rendered here, so the algorithm subsets named only in the legends of Figures
# 6, 7 and S5 ("see legend for color code") are not known (open detail 4 below).
# Figure numbering in the manuscript text is off by one for the artificial data: the Results
# cite "Fig. 7" for them, the Discussion and the legends make them Figure 8; the claims use
# Figure 8.
#
# Code: the paper links https://github.com/lucastheis/c2s (read at commit 9f12398a33a1, 2016-12-23).
# It holds the STM method: c2s/c2s.py with preprocess (robust linear detrending with a three-scale
[... 41 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "theis-2016.yaml",
 "offset": 40
}
```

```
40	# neurons, 32,385 spikes. Dataset 3, anesthetized V1, GCaMP6s, resonant scanning at 59.1 Hz, 19
41	# segments from 11 neurons (2 mice), 23,974 spikes, spontaneous activity. Dataset 4, ex vivo
42	# retina, retinal ganglion cells, OGB-1, galvo at 7.8 Hz, 9 cells, 12,488 spikes, light stimuli.
43	# Dataset 5, awake head-fixed V1 on a treadmill (Styrofoam ball), GCaMP6s, 59.1 Hz, 15 segments
44	# from 6 neurons (1 mouse), 12,413 spikes, with ball velocity used to split moving from stationary
45	# periods (threshold 0.5 cm/s, 5 s before and after). In all, 90 traces from 73 neurons. The V1
46	# OGB-1 mice saw no stimulus, gratings, or natural and phase-scrambled movies. Outside data: the
47	# GENIE data of the Svoboda lab on crcns.org (GCaMP5 9 cells, GCaMP6f 11, GCaMP6s 9), cited as
48	# Svoboda (2014) with no identifier; by its description it is CRCNS cai-1. Simulated data come
49	# from a generative model (Methods, Generation of artificial data).
50	# The data set cai-3, by its description (paper/cai-3.data-description.txt, read for that alone),
51	# holds datasets 1 to 5 as calcium traces and spike trains at 100 Hz, with spike times and, for
52	# datasets 3 and 5, the cell of each segment; it says it is a subset of the paper's data (the
53	# training set of a later competition), with the rest withheld. The description lists no ball
54	# velocity. Which claims the deposited subset can test is the author's to find.
55	#
56	# Method common to the claims, from the Methods and the code, unless a claim says otherwise.
57	# Preprocessing (Methods, Preprocessing; c2s preprocess): resample to 100 Hz, remove a linear
58	# trend by robust regression with K = 3 Gaussian scale mixture residuals, scale so the 5th
59	# percentile is 0 and the 80th is 1. STM (Methods, Supervised learning; c2s train and
[... 612 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "theis-2016-01.yaml"
}
```

```
1	schema_version: 3
2	id: theis-2016-01
3	datasets:
4	- archive: crcns
5	  id: cai-3
6	  version: unversioned
7	  doi: 10.6080/K05D8PS8
8	  relation: primary
9	paper: doi:10.1016/j.neuron.2016.04.014
10	date: 2026-12-13
11	entry: theis-2016
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 519 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dump.py <<'EOF'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"===== CELL {i} [{c['cell_type']}] id={c.get('id')} tags={c.get('metadata',{}).get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--'); print(''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--'); print(''.join(d['text/plain'])[:5000])
            if 'image/png' in d: print('[image]')
        if o.get('output_type')=='error': print('--ERR--',o.get('ename'),o.get('evalue'))
EOF
for f in reproduce_theis_2016 reproduce_theis_2016_checks reproduce_theis_2016_competitors; do python3 $TMPDIR/dump.py $f.ipynb > $TMPDIR/$f.txt; wc -l $TMPDIR/$f.txt; done
```

```
742 /tmp/claude-1001/reproduce_theis_2016.txt
207 /tmp/claude-1001/reproduce_theis_2016_checks.txt
823 /tmp/claude-1001/reproduce_theis_2016_competitors.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/reproduce_theis_2016_competitors.txt"
}
```

```
1	===== CELL 0 [markdown] id=81a7a865 tags=None
2	# Theis et al. (2016) on CRCNS cai-3: the STM against the competing algorithms
3	
4	Companion to `reproduce_theis_2016.ipynb`, whose header gives the paper, the claims file, the
5	dataset (CRCNS cai-3, version `unversioned`, the MD5 of `data.zip` checked there) and the STM
6	method. This notebook runs the competitors of Table 2 that can be run here, under the claims
7	file's reading (a) of open detail 1 (public implementations of the same methods, or the methods
8	rebuilt from the papers): VP10 (fast-oopsi's MAP problem, solved by OASIS), PP13 (its published
9	successor, the constrained deconvolution of Pnevmatikakis et al. 2016, by OASIS), YF06 and SI08
10	(rebuilt from the Methods). Every choice is cited or marked as an assumption in `competitors.py`.
11	VP09 and OD13 are not run: their only implementations are Matlab code, and the cell below shows
12	that neither Matlab nor Octave is available. The STM predictions are those of the main notebook
13	(same seeds, folds and iterations), fitted again here.
14	
15	| Claim | Tested here |
16	|---|---|
17	| fig2a-stm-best-correlation, fig2b-stm-best-information-gain | tested against VP10, PP13, YF06, SI08 (not VP09, OD13) |
18	| stm-correlation-improvement, stm-information-improvement, figs1-auc-similar | tested (SI08 and PP13 as rebuilt) |
19	| figs1-stm-svm-auc | tested, reading (b) |
20	| fig3-correlation-decays-with-bin-width, fig3-stm-best-fine-bins, fig3-vp10-fine-bins | tested |
[... 526 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/reproduce_theis_2016_competitors.txt",
 "offset": 547
}
```

```
547	    SI08 ds1  0.164  0.217  0.252  0.280  0.301  0.382  0.441  0.492  0.535  0.575  0.636  0.676  rho +1.00, 10 < 500 ms True, decreases between neighbours 0
548	    SI08 ds2  0.157  0.208  0.243  0.268  0.290  0.365  0.416  0.459  0.499  0.533  0.587  0.620  rho +1.00, 10 < 500 ms True, decreases between neighbours 0
549	    SI08 ds3  0.220  0.293  0.342  0.381  0.412  0.516  0.577  0.621  0.657  0.681  0.729  0.759  rho +1.00, 10 < 500 ms True, decreases between neighbours 0
550	    SI08 ds4  0.219  0.267  0.291  0.307  0.321  0.368  0.407  0.445  0.475  0.503  0.556  0.595  rho +1.00, 10 < 500 ms True, decreases between neighbours 0
551	    PP13 ds1  0.108  0.164  0.211  0.251  0.284  0.380  0.435  0.468  0.501  0.515  0.532  0.548  rho +1.00, 10 < 500 ms True, decreases between neighbours 0
552	    PP13 ds2  0.101  0.152  0.189  0.220  0.245  0.349  0.436  0.490  0.521  0.530  0.549  0.563  rho +1.00, 10 < 500 ms True, decreases between neighbours 0
553	    PP13 ds3  0.097  0.156  0.209  0.257  0.296  0.408  0.465  0.497  0.520  0.536  0.559  0.577  rho +1.00, 10 < 500 ms True, decreases between neighbours 0
554	    PP13 ds4  0.074  0.104  0.124  0.142  0.157  0.215  0.281  0.350  0.438  0.458  0.520  0.570  rho +1.00, 10 < 500 ms True, decreases between neighbours 0
555	    VP10 ds1  0.178  0.267  0.341  0.394  0.442  0.575  0.651  0.696  0.726  0.740  0.767  0.780  rho +1.00, 10 < 500 ms True, decreases between neighbours 0
556	    VP10 ds2  0.173  0.238  0.284  0.325  0.359  0.492  0.577  0.624  0.653  0.655  0.686  0.697  rho +1.00, 10 < 500 ms True, decreases between neighbours 0
557	    VP10 ds3  0.127  0.202  0.267  0.325  0.369  0.502  0.574  0.612  0.637  0.659  0.687  0.708  rho +1.00, 10 < 500 ms True, decreases between neighbours 0
558	    VP10 ds4  0.175  0.224  0.248  0.274  0.293  0.382  0.444  0.516  0.555  0.561  0.631  0.664  rho +1.00, 10 < 500 ms True, decreases between neighbours 0
559	    YF06 ds1  0.225  0.299  0.346  0.383  0.410  0.5
[... 265 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/reproduce_theis_2016.txt"
}
```

```
1	===== CELL 0 [markdown] id=fd285369 tags=None
2	# Theis et al. (2016) on CRCNS cai-3
3	
4	**Paper.** Theis, Berens, Froudarakis, Reimer, Román Rosón, Baden, Euler, Tolias & Bethge (2016),
5	"Benchmarking Spike Rate Inference in Population Calcium Imaging", *Neuron* 90(3), 471-482,
6	doi:10.1016/j.neuron.2016.04.014.
7	
8	**Claims file.** `claims/theis-2016.yaml`, written from the accepted author manuscript (PMC4888799)
9	and the publisher's Supplemental Information, with the code of github.com/lucastheis/c2s at commit
10	9f12398a33a1.
11	
12	**Dataset.** CRCNS cai-3 (doi:10.6080/K05D8PS8), read anonymously from the public bucket
13	`crcnsarchive`, file `cai-3/live/data.zip`, opened in place over range requests. CRCNS data sets
14	are not versioned (docs/archives/crcns.md): the version is recorded as `unversioned`. The bucket
15	holds one published copy, under `cai-3/live/` (there is no `cai-3/old/`), so that is the one
16	pinned. The MD5 of `data.zip` in the data set's `checksums.md5` is
17	`502dfa939bc242acebad573ac0231150`; the cell below computes it from the streamed bytes, so that a
18	later change of the file is detectable. The data descriptor (version 0.8, 26 Sept 2016) says the
19	data set is the training subset of the paper's data, the rest being withheld for a competition.
20	
[... 723 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/reproduce_theis_2016_checks.txt"
}
```

```
1	===== CELL 0 [markdown] id=aa24f2b3 tags=None
2	# Theis et al. (2016) on CRCNS cai-3: convergence, seeds, and the K, M grid
3	
4	Companion to `reproduce_theis_2016.ipynb` (its header gives the paper, the claims file, the dataset
5	CRCNS cai-3, version `unversioned`, and the method). This notebook holds what did not fit in that
6	notebook's time: how far the fits are from convergence, how much the random starts matter
7	(protocol, "Say how much the seed matters"), and the claim stm-insensitive-k-m on datasets 3 and 4. It
8	uses the same helper, seeds and folds.
9	===== CELL 1 [code] id=e9c8c4c8 tags=None
10	import os
11	for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
12	    os.environ[v] = "1"
13	import time, zlib
14	import numpy as np
15	from scipy.stats import wilcoxon, spearmanr
16	import spikeinf as S
17	
18	DATASET, VERSION = "cai-3", "unversioned"
19	PAPER = "theis-2016"
20	def seed_of(claim):
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; grep -n "def \|GRID\|SIG\|LAM\|C=\|n_bins\|1000" competitors.py | head -60
```

```
# Theis et al. (2016) from CRCNS cai-3

Tests the findings of [Theis et al. (2016)](https://doi.org/10.1016/j.neuron.2016.04.014),
"Benchmarking Spike Rate Inference in Population Calcium Imaging", that can be tested on
[CRCNS cai-3](https://doi.org/10.6080/K05D8PS8). The data set holds the training subset of the
paper's benchmark: 60 recordings of 50 cells with simultaneous calcium traces and spikes at 100 Hz,
in the paper's five datasets.

| Claim | Outcome |
|---|---|
| Table 1 counts and rates | Not reproduced (the data set is a subset) |
| The STM has the best correlation / information gain on each dataset | Partially reproduced (3 of 4) / Reproduced, against four of six competitors |
| Median improvement over SI08 and PP13 in correlation | Not reproduced (larger than the paper's) |
| Improvement in relative information gain | Partially reproduced (SI08 matches, PP13 does not) |
| AUC about the same as SI08 and PP13 | Not reproduced (the STM's AUC is higher) |
| An SVM on the STM features beats SI08 on 3 of 4 datasets | Partially reproduced (4 of 4) |
| Correlation falls as bins get finer | Reproduced (five algorithms) |
| The STM best at fine bins; 0.4 reached at about 17 ms | Not reproduced |
| VP10 like the STM at coarse bins, like YF06 at fine ones | Partially reproduced (3 of 4) |
| The STM is significantly better than an LNP model | Partially reproduced (3 of 4 datasets) |
[... 56 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "competitors.py"
}
```

```
1	"""The competing algorithms of Theis et al. (2016), Table 2, as far as they can be run here.
2	
3	The paper ran Matlab code for all six (Methods, "Other algorithms"): VP10, VP09 and OD13 from
4	their authors' pages, PP13 and YF06 "provided by the authors", and SI08 re-implemented by the
5	paper's authors. No Matlab or Octave can be installed in the entry's locked environment, so the
6	claims file's reading (a) of its open detail 1 is followed: public implementations of the same
7	methods, or the methods rebuilt from the papers, with grids spanning the parameters the Methods
8	name. Every choice the paper does not fix is marked "assumption" below.
9	
10	- VP10 (fast-oopsi, Vogelstein et al. 2010). The MAP problem fast-oopsi solves,
11	  max_n>=0 -1/(2 sig^2) |F - a C - b|^2 - lam dt sum(n), C_t = gam C_{t-1} + n_t,
12	  is solved exactly by OASIS (``oasis.oasis_methods.oasisAR1``, Friedrich et al. 2017, PyPI
13	  ``oasis-deconv``) with penalty sig^2 lam dt, where fast-oopsi uses an interior point method.
14	  fast-oopsi's defaults (fast_oopsi.m) give a = 1, gam = 1 - dt / 1 s, b the 5th percentile of
15	  F (0 for these traces, which are scaled so that it is) and sig = 1.4826 MAD(F). The paper's grid
16	  of 54 sets "controlling the degree of assumed observation noise and the expected number of
17	  spikes" (Methods, VP10) is taken as 6 multiples of sig (1 to 16) by 9 rates lam (0.5 to 200
18	  spikes/s); the values are an assumption (not listed in the paper). Only the product
19	  sig^2 lam enters the MAP problem, so the 54 sets give 42 distinct penalties; a first grid with
20	  multiples 0.25 to 8 put the best set at its edge on every dataset, so the grid was moved up. The set is chosen per
[... 167 more lines not kept]
```

**Agent**

**Verifier report, round 2: theis-2016-01 (CRCNS cai-3)**

### 1. Outcomes

The claims file has 24 claims and the attempt record gives 24 outcomes.

| Claim | Record | Agree? | Assumptions (`assumed: true`) |
|---|---|---|---|
| table1-datasets | not_reproduced | Yes. Main cell 10: dataset 2 rate 1.82/1.79 against 2.47, dataset 5 5.79 against 4.87. | n/a |
| fig2a-stm-best-correlation | partially_reproduced (3/4) | Yes. Competitors cell 8: YF06 0.432 against STM 0.428 on dataset 3. | Stated. Reasonable as reading (a), but VP09 and OD13 are missing, and the SI08 and PP13 substitutes are weaker than the paper's, which favours the STM. |
| fig2b-stm-best-information-gain | reproduced (4/4) | Yes, with the same caveat. Against the strongest competitor, YF06, p = 0.34 and 0.28 on datasets 3 and 4. | Stated. Same caveat as fig2a. |
| stm-correlation-improvement | not_reproduced | Yes, by the criterion. | Stated, but the assumption does not hold. Mean SI08 correlation here is 0.27–0.38 and PP13 0.14–0.28, far below the paper's, so the result measures the substitutes, not the paper. The record says so. |
| stm-information-improvement | partially_reproduced | Acceptable. The criterion defines no partial outcome. The SI08 match (6.2/7.1/7.4) sits oddly beside SI08's much larger gap in correlation. | Same as above. |
| figs1-auc-similar | not_reproduced | Yes. | Same substitute caveat. |
| figs1-stm-svm-auc | partially_reproduced (4/4) | Yes, but fragile. Dataset 3 is 0.848 against 0.846, under one seed, and reading (a) was not run. | Stated. |
| fig3-correlation-decays-with-bin-width | reproduced | Yes. The criterion counts "every algorithm run": 20/20 pairs (cell 20), plus LNP and both networks (main cells 15 and 23). | Stated (VP09 and OD13 missing). |
| fig3-stm-best-fine-bins | not_reproduced | Yes. The PP13 and SI08 crossings (117.9 and 115.1 ms) fail whatever the STM does. | Stated. The STM's own crossing (21.1 ms) could come close to 18.7 ms with a converged STM (see point 3 in section 3). |
| fig3-vp10-fine-bins | partially_reproduced (3/4) | Yes (cell 22). | Stated. The five-algorithm error bar is reasonable. With the pair error bar the 500 ms part fails on datasets 1 and 4. |
| fig4-nn-marginal-gain | reproduced | Yes (main cell 21). | Stated (three-model Loftus–Masson error bar, as in Figure 4). Reasonable. |
| fig4-stm-better-than-lnp | partially_reproduced | Yes (main cell 18). | n/a |
| stm-insensitive-k-m | blocked, too_large | **No.** Main cell 26 prints 41 min for dataset 1 and 83 min for dataset 2. The dataset 3 estimate (16 min) matched its actual run (905 s, checks cell 8). Dataset 1 was affordable, so this is blocked by choice (other). Neither reading holds on datasets 3 and 4 (checks cell 8). | n/a |
| fig5a-training-set-saturation | blocked, too_large | Yes, weakly. The printed estimate is 11.0 h (2.8 h with one start), not 17 h and 4.3 h. | n/a |
| fig5b-training-spikes-saturation | blocked, too_large | Yes. | n/a |
| fig5cd-firing-rate-independence | partially_reproduced | Acceptable. Cell 25 prints 80% (not 81%) for relative information gain, and the criterion defines no partial outcome. | Stated (VP10 hyperparameters cross-validated instead of self-inferred). |
| fig6-generalization | blocked, too_large | **No.** No output supports this. The "1768 s" cited appears nowhere; the STM leave-one-cell-out took 1071 s (competitors cell 4) and 1084 s (main cell 13). Five whole-dataset trainings at roughly 3× a dataset 2 fold are affordable. Blocked by choice (other). | n/a |
| fig7de-awake-generalization | blocked, too_large | **No**, as fig6. | n/a |
| fig7f-motion-no-impairment | blocked, data_missing | Yes (main cell 3: fields). | n/a |
| figs6-svoboda-on-par | blocked, other | Yes. | n/a |
| discussion-correlation-ceiling | reproduced | Yes (cell 28: 0.499, 0.439, 0.432, 0.452). | Stated. VP09 and OD13 would not raise the best value; reasonable. |
| fig8b-simulated-performance | blocked, not_runnable | Mostly. Cell 1 shows only that Matlab and Octave are not on PATH; no install attempt is printed. | n/a |
| fig8c-simulation-not-predictive | blocked, not_runnable | As fig8b. | n/a |
| supervised-among-best | partially_reproduced | Yes (cell 29: SI08 third by information gain, PP13 last). | Stated. |

### 2. Text against outputs

**Main notebook**
- **Cell 24** (fig4-nn), repeated in the record:
  - "10-5 network: correlation on dataset 3, p = 0.034": cell 21 prints 0.047.
  - "information gain on dataset 2, p = 0.013": cell 21 prints 0.012.
  - "5-3 … information gain on dataset 1, p = 0.034": cell 21 prints 0.0034. The 0.034 is the 5-3 correlation on dataset 1.
  - "reading (b) fails on two of the four datasets for each network and measure": cell 22 shows failures on 1, 3, 2 and 2 datasets.
  - "for example nn10 correlation, dataset 2, +0.004 against 2 SEM 0.004": cell 22 prints that case as "holds".
- **Cell 27** (Summary):
  - "about 17 h; 4.3 h with one start": cell 26 prints 11.0 h and 2.8 h.
  - "ran in 61 minutes": cell 28 prints 42.6 min.
  - "STM folds 1687 s against 1016 s": cell 13 prints 1084 s.
- **Cell 16**: "500 ms: … 0.696": cell 15 prints 0.695 (trivial).
- **Cell 0**: the table lists fig6/fig7de under "competitors notebook", where they are not run, and has two contradictory fig8b rows.
- **Cell 14**: "Of Table 2's algorithms only the STM is run" is out of date.

**Checks notebook**
- **Cell 9** (k-m), repeated in the record:
  - Dataset 4 "smallest p = 0.031": cell 8 prints 0.0156.
  - Dataset 3 "span 0.0262 (… 0.4321) against 2 SEM 0.0099": cell 8 prints 0.0256 (0.4315) and 0.0100.
  - The dataset 3 significant pairs omit (3, 4).
  - "p = 0.013": cell 8 prints 0.0107.
  - Two-sided tests leave "none on dataset 4": cell 8 shows (2, 2).
  - "64 and 128 minutes": main cell 26 prints 41 and 83.

**Competitors notebook**
- **Cell 9** (and record fig2b): dataset 2 "p = 0.015": cell 8 prints 0.011.
- **Cell 12** (and record):
  - SI08 "0.178": cell 11 prints +0.179.
  - "0.212" for AR(1): cell 11 prints 0.211.
  - "above SI08 in 49 of 51": cell 11 prints 48.
- **Cell 18** (and record): "+0.145": cell 17 prints +0.1439.
- **Cell 26** (and record): "81%": cell 25 prints 80%.
- **Cell 30** (and record): per-trace range "0.171 to 0.643": cell 28 gives a minimum of 0.169.
- **Cell 31**: "1687 s": nothing printed supports it.

**Attempt record notes** (beyond those above)
- **fig4-stm-better-than-lnp**:
  - "dataset 1 correlation p = 0.00098": main cell 18 prints 0.0015.
  - "significant under two" seeds: checks cell 6 shows three (0.047, 0.031, 0.031).
- **fig4-nn**: seed range "+0.006 to +0.014 (5-3)": checks cell 6 gives +0.0048 to +0.0134.
- **stm-information-improvement**: CI "[4.4, 11.0]": cell 14 prints [4.4, 10.9].
- **supervised-among-best**: "0.451": cell 29 prints 0.450.
- **fig5a**: "441, 441, 130 and 19 minutes … 17 h … 4.3 h": main cell 26 prints 284, 285, 81 and 11 min, 11.0 h and 2.8 h.
- **fig6/fig7de**: "1768 s": not printed anywhere.

None of these changes an outcome, except that the corrected estimates undercut the too_large blocks in section 1.

**README**: "about 61 minutes", "about 40 minutes" and "about 35 minutes": the printed run times are 42.6, 25.6 and 20.9 min.

**Round-1 reasons in the record**: the `verifications` block restates them faithfully and in substance as I gave them.

### 3. Round-1 points

| Point | Status |
|---|---|
| 1. Competitors never attempted | Largely resolved: four of six now run. VP09 and OD13 rest only on a PATH check, with no install attempt. |
| 2. Compute estimates | Fixed in the notebook (cell 26) and dataset 3 was run. The record and text still quote the old, larger figures, and dataset 1 at 41 min was affordable. |
| 3. STM under-convergence | Unresolved, but disclosed. It does not change an outcome. |
| 4. Two-condition SEM | Resolved: variant shown and the outcome marked assumed. The text miscounts it (section 2). |
| 5. k-m test direction and correction | Resolved (two-sided and Bonferroni variants). |
| 6. Lag | Resolved (discussed; minor finding). |
| 7. Dataset 4 spike times | Resolved (finding). |
| 8. LNP time | Resolved. |
| C: per-trace values | Resolved. |

**Still open and bearing on a conclusion:**
- stm-insensitive-k-m: dataset 1 is not run though affordable, so the outcome should be blocked (other).
- fig6 and fig7de: too_large has no support in the outputs.
- The wrong numbers in the conclusions, Summary, README and record listed in section 2.
- The substitute SI08 and PP13 are far weaker than the paper's. That decides stm-correlation-improvement, figs1-auc-similar and the PP13/SI08 part of fig3-stm-best-fine-bins.
- SI08 and STM+ were not run under other seeds, and figs1-stm-svm-auc rests on a 0.002 margin.

### 4. Critical findings

No finding in the attempt record is rated `critical`. The others check out:
- Finding 1 (major): main cell 6 shows it.
- Finding 2 (minor): main cell 8 shows it.
- Finding 3 (major): main cell 3 fields show it.
- Finding 5 (minor): main cell 3 lags show it; 15 of 27 recordings confirmed.
- Finding 4 has no severity, which is appropriate for `methods_unavailable`.

I agree with all these ratings.

## End of run

13 turns, 2 minutes, $1.49 at API prices, result: success.
