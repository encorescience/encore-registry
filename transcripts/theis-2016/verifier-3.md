# theis-2016 · verifier-3 · run 49214672865

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la; ls paper; wc -c *
```

```
Exit code 1
total 392
drwxr-xr-x 6 runner runner   4096 Dec 14 07:34 .
drwxr-xr-x 8 runner runner   4096 Dec 14 07:34 ..
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 14 04:46 .bash_profile
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 14 04:46 .bashrc
drwxr-xr-x 5 runner runner   4096 Dec 14 07:34 .claude
-rw-r--r-- 1 runner runner      0 Dec 14 07:34 .env
-rw-r--r-- 1 runner runner      0 Dec 14 07:34 .env.development
-rw-r--r-- 1 runner runner      0 Dec 14 07:34 .env.development.local
-rw-r--r-- 1 runner runner      0 Dec 14 07:34 .env.local
-rw-r--r-- 1 runner runner      0 Dec 14 07:34 .env.production
-rw-r--r-- 1 runner runner      0 Dec 14 07:34 .env.production.local
-rw-r--r-- 1 runner runner      0 Dec 14 07:34 .env.test
-rw-r--r-- 1 runner runner      0 Dec 14 07:34 .env.test.local
drwx------ 2 runner runner   4096 Dec 14 07:34 .git
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 14 04:46 .gitconfig
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 14 04:46 .github
-rw-r--r-- 1 runner runner      0 Dec 14 07:34 .gitmodules
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 14 04:46 .idea
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
head -40 theis-2016.yaml; echo ----; head -60 theis-2016-01.yaml; grep -n "proposed" theis-2016-01.yaml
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
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,420p theis-2016-01.yaml
```

```
apply. The data set's descriptor says it is the training subset of the paper's data, with the rest held back
    for a competition; the counts are those of that subset, and the claim cannot be reproduced from this data set.
    Spike times and binned spikes agree except in dataset 4 (8527 spike times against 8486 binned spikes; finding
    2).
  deviations:
  - Only the deposited subset of the paper's data could be counted.
- claim: fig2a-stm-best-correlation
  outcome: partially_reproduced
  notes: STM best in mean correlation on 3 of 4 datasets (reading a of open detail 1, four of the six competitors).
    Dataset 1 STM 0.499, next VP10 0.394 (one-sided Wilcoxon p = 0.00049); dataset 2 STM 0.439, YF06 0.349 (p =
    0.00018); dataset 3 YF06 0.432 above the STM's 0.428 (p = 0.61 for YF06 above the STM); dataset 4 STM 0.452,
    YF06 0.361 (p = 0.031). The PP13 reading (AR(2) or AR(1)) changes nothing. VP09 and OD13, which the paper found
    weakest on real data, are not run, so the comparison is partial in scope. Under the claim's seed and four more
    for SI08 (competitors notebook, section on seeds) the STM is best on 3 datasets every time.
  notebook: reproduce_theis_2016_competitors.ipynb
  output: claim:fig2a-stm-best-correlation
  assumed: true
  measured: 3
  deviations:
  - VP10 is fast-oopsi's MAP problem solved by OASIS (oasis-deconv 0.3.2), PP13 is its published successor (OASIS
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,800p theis-2016-01.yaml; cat round-2-report.md
```

```
severity: major
  notebook: reproduce_theis_2016.ipynb
  output: sanity
  statement: The awake dataset 5 has no ball velocity or motion annotation, which the paper uses to split moving
    from stationary periods (Figure 7f). Its files hold calcium, spikes, spike times, fps and cell_num only.
- kind: methods_unavailable
  statement: Four of the six competing algorithms can be run only as substitutes, and VP09 and OD13 not at all here.
    PP13 and YF06 were Matlab code provided privately by their authors, SI08 is the paper's own re-implementation,
    none of them published with the paper, and the hyperparameter grids searched (54 sets for VP10, 66 for YF06,
    ranges for OD13 and SI08) are not listed. The substitutes run here give SI08 and PP13 far below the paper's
    values. Which of the six would the authors release, and what were the grids?
- kind: other
  about: data
  severity: minor
  notebook: reproduce_theis_2016.ipynb
  output: sanity
  statement: In 15 of the 27 recordings of datasets 2 and 4 the cross-correlation of spikes with calcium increments
    (40 ms steps) peaks one or two steps (40 to 80 ms) before the spikes, where an indicator that rises after a
    spike would put it at 0 or after. The descriptor says nothing of the relative timing of spikes and frames. An
    offset this small does not affect the paper's 1 s windows, but it is not explained, and the shared clock is
[... 443 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^- id:\|^  - id:\|id: " theis-2016.yaml | head -40; grep -n -i "open detail\|open_details\|^open" theis-2016.yaml | head
```

```
98:- id: table1-datasets
178:- id: fig2a-stm-best-correlation
194:- id: fig2b-stm-best-information-gain
204:- id: stm-correlation-improvement
253:- id: stm-information-improvement
292:- id: figs1-auc-similar
324:- id: figs1-stm-svm-auc
342:- id: fig3-correlation-decays-with-bin-width
353:- id: fig3-stm-best-fine-bins
388:- id: fig3-vp10-fine-bins
406:- id: fig4-nn-marginal-gain
422:- id: fig4-stm-better-than-lnp
433:- id: stm-insensitive-k-m
446:- id: fig5a-training-set-saturation
459:- id: fig5b-training-spikes-saturation
477:- id: fig5cd-firing-rate-independence
494:- id: fig6-generalization
510:- id: fig7de-awake-generalization
524:- id: fig7f-motion-no-impairment
558:- id: figs6-svoboda-on-par
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,97p theis-2016.yaml; sed -n 178,330p theis-2016.yaml; sed -n 433,446p theis-2016.yaml; sed -n 494,524p theis-2016.yaml; sed -n 650,800p theis-2016.yaml
```

```
# neurons, 32,385 spikes. Dataset 3, anesthetized V1, GCaMP6s, resonant scanning at 59.1 Hz, 19
# segments from 11 neurons (2 mice), 23,974 spikes, spontaneous activity. Dataset 4, ex vivo
# retina, retinal ganglion cells, OGB-1, galvo at 7.8 Hz, 9 cells, 12,488 spikes, light stimuli.
# Dataset 5, awake head-fixed V1 on a treadmill (Styrofoam ball), GCaMP6s, 59.1 Hz, 15 segments
# from 6 neurons (1 mouse), 12,413 spikes, with ball velocity used to split moving from stationary
# periods (threshold 0.5 cm/s, 5 s before and after). In all, 90 traces from 73 neurons. The V1
# OGB-1 mice saw no stimulus, gratings, or natural and phase-scrambled movies. Outside data: the
# GENIE data of the Svoboda lab on crcns.org (GCaMP5 9 cells, GCaMP6f 11, GCaMP6s 9), cited as
# Svoboda (2014) with no identifier; by its description it is CRCNS cai-1. Simulated data come
# from a generative model (Methods, Generation of artificial data).
# The data set cai-3, by its description (paper/cai-3.data-description.txt, read for that alone),
# holds datasets 1 to 5 as calcium traces and spike trains at 100 Hz, with spike times and, for
# datasets 3 and 5, the cell of each segment; it says it is a subset of the paper's data (the
# training set of a later competition), with the rest withheld. The description lists no ball
# velocity. Which claims the deposited subset can test is the author's to find.
#
# Method common to the claims, from the Methods and the code, unless a claim says otherwise.
# Preprocessing (Methods, Preprocessing; c2s preprocess): resample to 100 Hz, remove a linear
# trend by robust regression with K = 3 Gaussian scale mixture residuals, scale so the 5th
# percentile is 0 and the 80th is 1. STM (Methods, Supervised learning; c2s train and
[... 257 more lines not kept]
```

**Agent**

I've found six proposed changes in the attempt record. Next I'm reading the notebook cells behind each one.

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'EOF'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(f"=== cell {i} [{c['cell_type']}] ===")
    print(src)
    for o in c.get('outputs',[]):
        if 'text' in o: print('--out--'); print(''.join(o['text']))
        elif 'data' in o and 'text/plain' in o['data']: print('--out--'); print(''.join(o['data']['text/plain']))
        elif o.get('output_type')=='error': print('--ERR--', o['ename'], o['evalue'])
EOF
python3 $TMPDIR/dump.py reproduce_theis_2016_generalization.ipynb
```

```
<persisted-output>
Output too large (32.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/a9db7c52-f452-429e-8c06-9432b3c138df/tool-results/bcnmh7wzy.txt

Preview (first 2KB):
=== cell 0 [markdown] ===
# Theis et al. (2016) on CRCNS cai-3: generalization across datasets

Companion to `reproduce_theis_2016.ipynb`, whose header gives the paper, the claims file, the
dataset (CRCNS cai-3, version `unversioned`, the MD5 of `data.zip` checked there) and the STM
method, and to `reproduce_theis_2016_competitors.ipynb`, which runs the competitors (VP10, PP13,
YF06, SI08) within each dataset; `competitors.py` gives the source of every choice. This notebook
trains on whole datasets and tests on another.

| Claim | Tested here |
|---|---|
| fig6-generalization | tested against VP10, PP13, YF06, SI08 (open detail 4, reading b) |
| fig7de-awake-generalization | tested against VP10, PP13, YF06, SI08 (open detail 4, reading b) |
=== cell 1 [code] ===
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
[... 25 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/a9db7c52-f452-429e-8c06-9432b3c138df/tool-results/bcnmh7wzy.txt"
}
```

```
1	=== cell 0 [markdown] ===
2	# Theis et al. (2016) on CRCNS cai-3: generalization across datasets
3	
4	Companion to `reproduce_theis_2016.ipynb`, whose header gives the paper, the claims file, the
5	dataset (CRCNS cai-3, version `unversioned`, the MD5 of `data.zip` checked there) and the STM
6	method, and to `reproduce_theis_2016_competitors.ipynb`, which runs the competitors (VP10, PP13,
7	YF06, SI08) within each dataset; `competitors.py` gives the source of every choice. This notebook
8	trains on whole datasets and tests on another.
9	
10	| Claim | Tested here |
11	|---|---|
12	| fig6-generalization | tested against VP10, PP13, YF06, SI08 (open detail 4, reading b) |
13	| fig7de-awake-generalization | tested against VP10, PP13, YF06, SI08 (open detail 4, reading b) |
14	=== cell 1 [code] ===
15	import os
16	for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
17	    os.environ[v] = "1"
18	import time, zlib
19	import numpy as np
20	from scipy.stats import wilcoxon
[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py reproduce_theis_2016_competitors.ipynb > $TMPDIR/comp.txt; grep -n "=== cell\|Proposed change" $TMPDIR/comp.txt | head -80
```

```
1:=== cell 0 [markdown] ===
25:=== cell 1 [code] ===
51:=== cell 2 [code] ===
64:=== cell 3 [markdown] ===
72:=== cell 4 [code] ===
123:=== cell 5 [markdown] ===
129:=== cell 6 [code] ===
312:=== cell 7 [markdown] ===
324:=== cell 8 [code] ===
382:=== cell 9 [markdown] ===
390:=== cell 10 [markdown] ===
401:=== cell 11 [code] ===
426:=== cell 12 [markdown] ===
433:=== cell 13 [markdown] ===
443:=== cell 14 [code] ===
465:=== cell 15 [markdown] ===
469:=== cell 16 [markdown] ===
482:=== cell 17 [code] ===
504:=== cell 18 [markdown] ===
512:=== cell 19 [markdown] ===
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,130p $TMPDIR/comp.txt; sed -n 312,530p $TMPDIR/comp.txt
```

```
=== cell 0 [markdown] ===
# Theis et al. (2016) on CRCNS cai-3: the STM against the competing algorithms

Companion to `reproduce_theis_2016.ipynb`, whose header gives the paper, the claims file, the
dataset (CRCNS cai-3, version `unversioned`, the MD5 of `data.zip` checked there) and the STM
method. This notebook runs the competitors of Table 2 that can be run here, under the claims
file's reading (a) of open detail 1 (public implementations of the same methods, or the methods
rebuilt from the papers): VP10 (fast-oopsi's MAP problem, solved by OASIS), PP13 (its published
successor, the constrained deconvolution of Pnevmatikakis et al. 2016, by OASIS), YF06 and SI08
(rebuilt from the Methods). Every choice is cited or marked as an assumption in `competitors.py`.
VP09 and OD13 are not run: their only implementations are Matlab code, and the cell below shows
that neither Matlab nor Octave is available. The STM predictions are those of the main notebook
(same seeds, folds and iterations), fitted again here.

| Claim | Tested here |
|---|---|
| fig2a-stm-best-correlation, fig2b-stm-best-information-gain | tested against VP10, PP13, YF06, SI08 (not VP09, OD13) |
| stm-correlation-improvement, stm-information-improvement, figs1-auc-similar | tested (SI08 and PP13 as rebuilt) |
| figs1-stm-svm-auc | tested, reading (b) |
| fig3-correlation-decays-with-bin-width, fig3-stm-best-fine-bins, fig3-vp10-fine-bins | tested |
[... 328 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -o ".\{300\}SI08.\{300\}" 10.1016-j.neuron.2016.04.014.txt | head -20
```

```
49:and information gain for all four datasets ( Fig. 2a, b ; evaluated at 25 Hz; for statistics, see figure). The median improvement in correlation across all recordings achieved by the STM over its two closest competitors was 0.12 (0.07–0.14; median and bootstrapped 95%-confidence interval, N=75) for SI08 – the other supervised learning approach based on SVMs – and 0.1 (0.08–0.13) for PP13 – Bayesian inference in a generative model – yielding a median improvement of 33% and 32%, respectively. Similarly, the STM explained 6.8 (5.0–7.7; SI08 ) and 9.6 (8.1–12.1; PP13) percent points more marginal entr
211:Patch pipette filled with Alexa Fluor 594. Scale bar: 50 μm. c) Example cell recorded from mouse V1 under anesthesia using AOD scanner and OGB-1 as indicator. From top to bottom: Calcium fluorescence trace, spikes, spike rate in bins of 40 ms (grey), inferred spike rate using the STM model (black), SI08, PP13, VP14 and YF06. All traces were scaled independently for clarity. On the right, correlation between the inferred and the original spike rate. d) Example cell recorded from mouse V1 under anesthesia using galvanometric scanners and OGB-1 as indicator. For legend, see c). e) Example cell record
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/dump.py reproduce_theis_2016.ipynb > $TMPDIR/main.txt; python3 $TMPDIR/dump.py reproduce_theis_2016_checks.ipynb > $TMPDIR/checks.txt; grep -n "=== cell 2[5-9]\|=== cell 30" $TMPDIR/main.txt; awk '/=== cell 25 /,/=== cell 28 /' $TMPDIR/main.txt; grep -n "=== cell" $TMPDIR/checks.txt
```

```
677:=== cell 25 [markdown] ===
684:=== cell 26 [code] ===
708:=== cell 27 [markdown] ===
742:=== cell 28 [code] ===
=== cell 25 [markdown] ===
## fig5a-training-set-saturation and fig5b-training-spikes-saturation (not run)

The claims file's reading draws, for each held-out cell, random training sets of each size, ten
draws each; its readings (a) and (b) need the sizes up to 10 cells and the full leave-one-out value.
The cell estimates the cost from the STM folds timed above, taking a fit's time as proportional to
the number of training recordings.
=== cell 26 [code] ===
# Readings (a) and (b) use the training sizes up to 10 cells and the full leave-one-out value (already
# fitted above), so the sizes run are 1 to min(10, n - 1); ten draws each, four starts per STM.
total = 0.0
for d in (1, 2, 3, 4):
    cells = sorted({r["cell"] for r in D[d]}); n = len(cells)
    per_cell = np.mean([fold_time["stm"][k] for k in fold_time["stm"] if k[0] == d]) / (n - 1)
    sizes = range(1, min(10, n - 1) + 1)
    cost = sum(10 * n * size * per_cell for size in sizes)
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "STM\b.*s$\|fold\|run time\|took\|[0-9] s$" $TMPDIR/main.txt | head -40; sed -n 122,210p $TMPDIR/checks.txt; grep -n "run time" $TMPDIR/checks.txt $TMPDIR/comp.txt; tail -5 $TMPDIR/checks.txt; tail -5 $TMPDIR/main.txt; grep -n -i "60\|limit\|minute" README.md
```

```
24:cites each parameter). Fits stop after 200 L-BFGS iterations for the STM and 100 for the networks
94:loaded in 8 s
202:to expect; this attempt does not explain it. The peaks are broad (peak r 0.05 to 0.44). The STM sees
325:take the seed of `fig4-stm-better-than-lnp` plus the fold's number.
329:pred, fold_time = {}, {}
336:    fold_time[kind] = {(r[0][0][0], r[0][0][1]): r[2] for r in res}
337:    print(f"{kind}: {len(tasks)} folds in {time.time() - t:.0f} s; slowest fold {max(r[2] for r in res):.0f} s")
343:stm: 46 folds in 1708 s; slowest fold 191 s
346:lnp: 46 folds in 25 s; slowest fold 3 s
464:Masson over STM, ML-NN, LNP) on every dataset. Generators: the claim's seed plus the fold's number
465:for the (10, 5) network, plus 50 plus the fold's number for (5, 3).
475:    print(f"{name}: {len(tasks)} folds, {time.time() - t:.0f} s so far")
492:nn10: 46 folds, 1176 s so far
495:nn5: 46 folds, 1996 s so far
682:The cell estimates the cost from the STM folds timed above, taking a fit's time as proportional to
690:    per_cell = np.mean([fold_time["stm"][k] for k in fold_time["stm"] if k[0] == d]) / (n - 1)
696:km = {d: 16 * sum(v for k, v in fold_time['stm'].items() if k[0] == d) / 4 / 60 * ITER_KM / ITER for d in (1, 2, 3)}
699:      + " with 4 workers (16 times the STM folds above, scaled from", ITER, "iterations); dataset 3 is run in the checks notebook")
706:stm-insensitive-k-m: the 16-model grid at 100 iterations would take about 66 min on dataset 1, 129 min on dataset 2, 26 min on dataset 3 with 4 workers (16 times the STM folds above, scaled from 200 iterations); dataset 3 is run in the checks notebook
726:**How the analysis differs from the paper's.** The STM, LNP and networks are numpy re-implementations
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "def run_tasks\|def _task\|def _fit_task\|def loo_tasks" -A25 spikeinf.py | head -90; grep -n "def run_svm_tasks" -A30 competitors.py
```

```
385:def run_tasks(tasks, workers=4):
386-    import multiprocessing as mp
387-    from concurrent.futures import ProcessPoolExecutor
388-    # largest training sets first, so that no long fold starts last; results keep the tasks' order
389-    size = [sum(len(r["calcium"]) for d in t[0] for r in DATA[d] if (d, r["cell"]) not in t[1]) for t in tasks]
390-    order = sorted(range(len(tasks)), key=lambda i: -size[i])
391-    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
392-        done = list(ex.map(_fold_task, [tasks[i] for i in order]))
393-    out = [None] * len(tasks)
394-    for i, r in zip(order, done):
395-        out[i] = r
396-    return out
397-
398-
399:def loo_tasks(d, kind, seed, **kw):
400-    """Tasks of a leave-one-cell-out run on dataset d, fold i seeded with seed + i."""
401-    cells = sorted({r["cell"] for r in DATA[d]})
402-    return [([d], {(d, c)}, [(d, i) for i, r in enumerate(DATA[d]) if r["cell"] == c],
403-             kind, kw, seed + j, None) for j, c in enumerate(cells)]
404-
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c "^- id:" theis-2016.yaml; python3 -c "
import yaml;r=yaml.safe_load(open('theis-2016-01.yaml'));o=r['outcomes'];print(len(o));print([(x['claim'],x['outcome'],x.get('blocked_by'),x['proposed']['outcome'],x['proposed'].get('blocked_by')) for x in o if 'proposed' in x])"
```

```
24
24
[('stm-correlation-improvement', 'not_reproduced', None, 'blocked', 'methods_underspecified'), ('stm-information-improvement', 'partially_reproduced', None, 'blocked', 'methods_underspecified'), ('figs1-auc-similar', 'not_reproduced', None, 'blocked', 'methods_underspecified'), ('stm-insensitive-k-m', 'blocked', 'too_large', 'blocked', 'other'), ('fig6-generalization', 'blocked', 'too_large', 'reproduced', None), ('fig7de-awake-generalization', 'blocked', 'too_large', 'not_reproduced', None)]
```

**Agent**

**Verifier report, round 3: theis-2016-01 (CRCNS cai-3)**

The claims file has 24 claims and the attempt record gives 24 outcomes. Six of them carry a `proposed` change, and I reviewed only those six. Cell indices refer to the re-executed notebooks.

| Claim | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| stm-correlation-improvement | blocked, methods_underspecified (now not_reproduced) | Yes | — | Competitors cell 11 gives medians of +0.178 [0.133, 0.201] over SI08 and +0.248 [0.215, 0.263] over PP13, and both come from the data. Competitors cell 8 shows the two substitutes are not what the paper describes. The paper (Results, paragraph 2) calls SI08 and PP13 the STM's "two closest competitors". Here they rank fourth and fifth of five on every dataset, below YF06 and VP10. The paper's 0.12 and 33% imply an SI08 correlation of about 0.36. Here the median is about 0.29 (61% relative). So the result measures the substitutes, and PP13, YF06 and SI08 were not published with the paper. Read literally, the criterion still accepts substitutes: open detail 1, reading (a), allows public implementations, and "blocked" is reserved for when there are none. The block is therefore a judgement beyond the letter of the criterion. I accept it because the paper's own text shows the substitutes fail its description. |
| stm-information-improvement | blocked, methods_underspecified (now partially_reproduced) | Yes, with a caveat | — | Competitors cell 14 gives 6.2, 7.1 and 7.4 percent points over SI08, inside 5.0 to 7.7, and 18.5, 16.7 and 17.1 over PP13 (AR(1): 16.1 to 14.3), outside 8.1 to 12.1. The reason is the same as for stm-correlation-improvement. Caveat: the proposal blocks a claim whose SI08 half matched. That is the opposite of choosing to reach a result, but the match over SI08 cannot be taken as evidence for the paper with a substitute this weak in correlation. |
| figs1-auc-similar | blocked, methods_underspecified (now not_reproduced) | Yes | — | Competitors cell 17 gives a median AUC difference of +0.061 [0.054, 0.077] against SI08 and +0.145 [0.128, 0.166] against PP13, and neither interval includes 0. The reason is the same as for stm-correlation-improvement. The claim asserts parity with the paper's SI08 and PP13, which these substitutes cannot stand in for. |
| stm-insensitive-k-m | blocked, other (now blocked, too_large) | Yes on the label, no on the stated reason | — | **The proposal's reason quotes a number this run no longer prints.** The proposal cites dataset 1 at 41 minutes. Main cell 26 of the re-executed notebook prints 66 min for dataset 1 and 129 min for dataset 2, because its STM folds took 1708 s against 1084 s in round 2 (main cell 13). That puts dataset 1 above the 60-minute notebook limit the record cites. "Too large" is still not supported: the 16 grid models are independent and can be split across notebooks. Main cell 26's dataset 3 estimate of 26 min matched the actual run of 1425 s (checks cell 8), so the estimates are sound. The main notebook itself ran 62.7 min (cell 28), so the limit is not a hard stop. The block is therefore a choice ("other"), but the reason should give this run's figures. Checks cell 9 and the record also misquote checks cell 8: dataset 4 smallest p is 0.0312, not 0.0156; dataset 3 span is 0.0262 and 2 SEM is 0.0099; dataset 3 has two significant pairs, not three; and the two-sided variant leaves no pair on dataset 4. Neither reading holds on datasets 3 or 4 in either run. |
| fig6-generalization | reproduced (now blocked, too_large) | Yes | — | Generalization cell 7 shows the STM highest in both correlation and information gain on all four held-out datasets, dataset 3 among them, under both PP13 readings. Correlation: 0.426, 0.426, 0.387, 0.379. Information gain: 2.91, 2.33, 2.30, 3.51 bits/s. Generalization cell 6 checks out on three points: the STM and SI08 are trained only on the other datasets (`run_tasks` and `run_svm_tasks` take the training list without the held-out dataset); the VP10 and YF06 settings are chosen by mean correlation over the training datasets; and f is fitted on the held-out dataset, as the header requires. The criterion judges means, and the algorithm subset follows open detail 4, reading (b), so the outcome is assumed. Margins are thin in places: on dataset 3 the correlation lead is 0.022 against 2 SEM of 0.028 (p = 0.17), and the STM was fitted under one seed. The proposal rests on the same SI08 and PP13 substitutes it calls unfit for the three claims above, and on dataset 4 SI08 is the next best. The lead there (0.379 against 0.277) is large, so this does not change the outcome. |
| fig7de-awake-generalization | not_reproduced (now blocked, too_large) | Yes | — | Generalization cell 7: YF06 beats the STM on dataset 5 in correlation (0.376 against 0.318) and information gain (2.838 against 2.551), with one-sided Wilcoxon p = 0.002 for both. The per-trace values in cell 6 show YF06 above the STM on all 9 traces in both measures, which gives p = 1/512, the smallest possible at n = 9. YF06's setting was chosen on datasets 1 to 4, not on dataset 5, so it was not tuned toward this result. The criterion says not reproduced when a competitor is significantly above. The outcome is assumed: it rests on open detail 4 (b), the rebuilt YF06, an STM stopped at 200 iterations, and 9 traces of 4 cells against the paper's 15 of 6. |

**About the claims file (reported, not corrected).** The criteria of stm-correlation-improvement, stm-information-improvement and figs1-auc-similar say the claim is blocked "without" SI08 and PP13 implementations. Open detail 1, reading (a), meanwhile accepts substitutes, and it does not use the paper's statement that SI08 and PP13 were the STM's two closest competitors to check whether a substitute is fit. That gap is why these three outcomes need a judgement beyond the criterion.

## End of run

16 turns, 2 minutes, $1.08 at API prices, result: success.
